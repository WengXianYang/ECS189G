import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
import experiment as e
from overnight import OvernightWorkflow, choose_persona
from drive_checkpoints import DriveCheckpointStore
from test_checkpoints import FakeDrive


class OvernightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.remote = FakeDrive()
        self.loads = []
        self.calls = []
        self.messages = {}

    def loader(self, base, split, pair_limit, persona_limit, include_control):
        if split == 'test':
            # The immutable selection must be remotely present before any test data is read.
            self.assertTrue(any(f['meta']['name'] == 'selection.json' for f in self.remote.files.values()))
        self.loads.append(split)
        pairs, personas, spec = e.load_inputs(base, split, 2, persona_limit, include_control)
        return pairs, personas, spec

    def workflow(self, suffix='cache'):
        w = OvernightWorkflow(BASE, Path(self.temp.name)/suffix, ['project'],
            {'do_sample':False,'seed':42,'max_new_tokens':8,'max_input_tokens':1024},
            lambda parts: DriveCheckpointStore(self.remote,parts),
            input_loader=self.loader, checkpoint_every=5).prepare()
        truth={p['test_id']:p['true_winner'] for p in w.dev['pairs']}
        for t in w.dev['tasks']:
            # p02 and control have perfect dev accuracy; other personas have zero.
            choice=truth[t['pair_id']]
            if t['persona_id'] not in ('p02','control'):
                choice='B' if choice=='A' else 'A'
            self.messages[e.canonical(t['messages'])]=str(t['order'].index(choice)+1)
        return w

    def predict(self, messages):
        self.calls.append(messages)
        return {'raw_output':self.messages.get(e.canonical(messages),'1')}

    def test_complete_pipeline_selects_persona_not_control_then_tests_all_pairs(self):
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            result=w.run(self.predict)
        self.assertEqual(result['stage'],'complete')
        self.assertEqual(result['selected_persona_id'],'p02')
        self.assertEqual((result['dev_successful_calls'],result['test_successful_calls']),(32,8))
        self.assertEqual([p['id'] for p in w.test['personas']],['p02','control'])
        self.assertEqual(len(self.calls),40)
        self.assertEqual(self.loads,['dev','test'])
        for stage in (w.dev,w.test):
            names={f['name'] for f in self.remote.children(stage['store'].root)}
            self.assertTrue({'summary.json','summary.csv','pair_predictions.csv','selection.json'}<=names)

    def test_cap_across_stages_and_fresh_runtime_resumes_test_only(self):
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            result=w.run(self.predict,max_new_calls=20)
            self.assertEqual(result['stage'],'dev')
            self.assertIsNone(w.selection)
            self.assertNotIn('test',self.loads)
            result=w.run(self.predict,max_new_calls=16)
            self.assertEqual(result['stage'],'test')
            self.assertEqual(result['test_successful_calls'],4)
            before=len(self.calls)
            fresh=self.workflow('fresh_cache')
            result=fresh.run(self.predict)
            self.assertEqual(len(self.calls)-before,4)
            self.assertEqual(result['stage'],'complete')
            # Fully complete reruns need neither model calls nor a predictor.
            before=len(self.calls)
            result=fresh.run(None)
            self.assertEqual(result['stage'],'complete')
            self.assertEqual(len(self.calls),before)

    def test_unresolved_dev_errors_block_selection_and_test(self):
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            with self.assertRaisesRegex(RuntimeError,'retries are exhausted'):
                w.run(lambda messages:{'raw_output':'invalid'})
        self.assertIsNone(w.selection)
        self.assertNotIn('test',self.loads)
        self.assertEqual(len(w.records(w.dev)),96)

    def test_parse_errors_retried_automatically_before_selection(self):
        seen=set()
        def predict(messages):
            key=e.canonical(messages)
            if key not in seen:
                seen.add(key)
                return {'raw_output':'invalid'}
            return self.predict(messages)
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            result=w.run(predict)
        self.assertEqual(result['stage'],'complete')
        self.assertEqual(len(w.records(w.dev)),64)
        self.assertEqual(len(w.records(w.test)),16)

    def test_selection_ties_use_persona_id_and_partial_scores_rejected(self):
        report={'complete':True,'remaining_calls':0,'groups':[
            {'group':p,'partial_run':False,'complete_pairs':2,'expected_pairs':2,'accuracy':score}
            for p,score in [('p02',0.5),('p01',0.5),('control',1.0),('persona_ensemble',1.0)]]}
        personas=[{'id':p,'kind':kind} for p,kind in [('p02','persona'),('control','control'),('p01','persona')]]
        selection=choose_persona(report,personas,'example-dev')
        self.assertEqual(selection['selected_persona']['id'],'p01')
        self.assertEqual(len(selection['ranking']),2)
        report['complete']=False
        with self.assertRaisesRegex(ValueError,'every development'):
            choose_persona(report,personas,'example-dev')

    def test_selection_upload_failure_prevents_test_loading(self):
        create=self.remote.create_file
        def fail_selection(parent,name,data):
            if name=='selection.json':
                raise OSError('selection not saved')
            return create(parent,name,data)
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            with patch.object(self.remote,'create_file',side_effect=fail_selection):
                with self.assertRaisesRegex(OSError,'selection not saved'):
                    w.run(self.predict)
        self.assertTrue(w.complete(w.dev))
        self.assertNotIn('test',self.loads)

    def test_interrupt_during_test_keeps_selection_and_dev_completion(self):
        test_calls=[]
        def interrupt(messages):
            if e.canonical(messages) not in self.messages:
                test_calls.append(1)
                if len(test_calls)==4:
                    raise KeyboardInterrupt('disconnect in test')
            return self.predict(messages)
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            with self.assertRaises(KeyboardInterrupt):
                w.run(interrupt)
            choice=w.selection
            fresh=self.workflow('fresh')
            self.assertEqual(fresh.selection,choice)
            before=len(self.calls)
            result=fresh.run(self.predict)
        self.assertEqual(len(self.calls)-before,5)
        self.assertEqual(result['stage'],'complete')

    def test_test_manifest_records_frozen_selection(self):
        with contextlib.redirect_stdout(io.StringIO()):
            w=self.workflow()
            w.run(self.predict)
        manifest=json.loads((w.test['run_dir']/'manifest.json').read_text())
        self.assertEqual(manifest['protocol']['selection_sha256'],e.digest(w.selection))
        changed={**w.selection,'dev_run_id':'another-dev'}
        self.assertNotEqual(e.digest(changed),manifest['protocol']['selection_sha256'])


if __name__=='__main__':
    unittest.main()
