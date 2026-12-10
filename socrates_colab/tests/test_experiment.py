import ast
import json
from pathlib import Path
import sys
import tempfile
import unittest
import warnings

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
import experiment as e


class ExperimentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.pairs, self.personas, spec = e.load_inputs(BASE, pair_limit=2, persona_limit=2)
        self.protocol = e.make_protocol(BASE, self.pairs, self.personas, spec, 'dev', {'do_sample': False})
        self.run_dir, self.run_id = e.prepare_run(self.temp.name, self.protocol)
        self.tasks = e.tasks_for(self.pairs, self.personas)

    @staticmethod
    def predict(messages):
        return {'raw_output': '1', 'input_tokens': 42, 'output_tokens': 1}

    def test_input_inventory_and_test_lock(self):
        dev,_,_ = e.load_inputs(BASE, 'dev', None, 20)
        full,_,_ = e.load_inputs(BASE, 'dev_full', None, 20)
        test,_,spec = e.load_inputs(BASE, 'test', None, 20)
        self.assertEqual((len(dev),len(full),len(test)),(379,386,1543))
        self.assertFalse({p['test_id'] for p in full} & {p['test_id'] for p in test})
        self.assertEqual(spec['sha256'],'cf4bad68874fb42c7f01dfb87651fa95b0dc57fc17ec058286141a846a8417d3')

    def test_prompt_allows_only_headlines_and_persona(self):
        pair = dict(self.pairs[0], true_winner='SECRET_LABEL', ctr_A='SECRET_CTR', excerpt='SECRET_EXCERPT')
        msg = e.messages_for(pair, self.personas[0], 'BA')[1]['content']
        for marker in ('SECRET_LABEL','SECRET_CTR','SECRET_EXCERPT'):
            self.assertNotIn(marker,msg)
        self.assertIn(json.dumps(pair['headline_B'], ensure_ascii=False)[1:-1],msg)
        self.assertNotIn('demographic profile',e.messages_for(pair,self.personas[-1],'AB')[1]['content'])

    def test_choice_mapping_and_strict_parser(self):
        self.assertEqual(e.parse_choice('1','AB'),'A')
        self.assertEqual(e.parse_choice(' 1. ','BA'),'B')
        self.assertEqual(e.parse_choice('2','BA'),'A')
        for raw in ('I choose 1','1 or 2','12','', 'headline 2'):
            self.assertIsNone(e.parse_choice(raw,'AB'))

    def test_resume_skips_completed_calls(self):
        first = e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,5)
        self.assertEqual(len(e.index_records(first)[0]),5)
        called=[]
        def track(messages):
            called.append(messages)
            return self.predict(messages)
        result=e.run_tasks(self.run_dir,self.run_id,self.tasks,track,None)
        self.assertEqual(len(called),7)
        self.assertEqual(len(e.index_records(result)[0]),12)
        e.run_tasks(self.run_dir,self.run_id,self.tasks,track,None)
        self.assertEqual(len(called),7)

    def test_keyboard_interrupt_saves_and_resumes(self):
        calls=[]
        def interrupt(messages):
            calls.append(1)
            if len(calls)==4:
                raise KeyboardInterrupt('test disconnect')
            return self.predict(messages)
        with self.assertRaises(KeyboardInterrupt):
            e.run_tasks(self.run_dir,self.run_id,self.tasks,interrupt,None)
        records=e.read_records(self.run_dir,self.run_id,self.tasks)
        self.assertEqual(len(e.index_records(records)[0]),3)
        self.assertEqual(records[-1]['status'],'error')
        records=e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,None)
        self.assertEqual(len(e.index_records(records)[0]),12)

    def test_torn_tail_is_retried_in_new_journal(self):
        e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,2)
        checkpoint=next((self.run_dir/'checkpoints').glob('*.jsonl'))
        path=self.run_dir/'journals'/'legacy.jsonl'
        checkpoint.rename(path)
        with path.open('ab') as f: f.write(b'{"key":"truncated')
        before=path.read_bytes()
        with warnings.catch_warnings(record=True) as caught:
            records=e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,None)
        self.assertTrue(caught)
        self.assertEqual(path.read_bytes(),before)
        self.assertEqual(len(e.index_records(records)[0]),12)

    def test_corrupt_interior_is_not_silently_dropped(self):
        e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,2)
        checkpoint=next((self.run_dir/'checkpoints').glob('*.jsonl'))
        path=self.run_dir/'journals'/'legacy.jsonl'
        checkpoint.rename(path)
        path.write_bytes(b'BROKEN\n'+path.read_bytes())
        with self.assertRaisesRegex(ValueError,'Corrupt interior'):
            e.read_records(self.run_dir,self.run_id,self.tasks)

    def test_checksum_tampering_is_detected(self):
        e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,2)
        checkpoint=next((self.run_dir/'checkpoints').glob('*.jsonl'))
        path=self.run_dir/'journals'/'legacy.jsonl'
        checkpoint.rename(path)
        lines=path.read_text().splitlines()
        row=json.loads(lines[0]); row['raw_output']='2'
        path.write_text(json.dumps(row)+'\n'+lines[1]+'\n')
        with self.assertRaisesRegex(ValueError,'Corrupt interior'):
            e.read_records(self.run_dir,self.run_id,self.tasks)

    def test_parse_errors_are_bounded_but_not_successes(self):
        bad=lambda messages: {'raw_output':'I prefer the first'}
        for _ in range(3):
            records=e.run_tasks(self.run_dir,self.run_id,self.tasks,bad,None)
        self.assertEqual(len(e.index_records(records)[0]),0)
        self.assertEqual(e.pending_tasks(self.tasks,records,3),[])
        self.assertEqual(len(e.pending_tasks(self.tasks,records,4)),12)

    def test_partial_pairs_are_excluded_and_control_is_separate(self):
        e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,5)
        report=e.summarize_run(self.run_dir,self.run_id,self.pairs,self.personas,self.tasks)
        groups={g['group']:g for g in report['groups']}
        self.assertFalse(report['complete'])
        self.assertEqual(groups['persona_ensemble']['complete_pairs'],1)
        self.assertEqual(groups['control']['complete_pairs'],0)
        self.assertEqual(groups['persona_ensemble']['ties'],1)  # choosing displayed 1 maps to A then B
        self.assertEqual(groups['persona_ensemble']['tie_adjusted_accuracy'],0.5)

    def test_settings_change_isolates_runs(self):
        changed=dict(self.protocol,generation={'do_sample':False,'max_new_tokens':16})
        new_dir,_=e.prepare_run(self.temp.name,changed)
        self.assertNotEqual(new_dir,self.run_dir)
        same_dir,_=e.prepare_run(self.temp.name,self.protocol)
        self.assertEqual(same_dir,self.run_dir)

    def test_manifest_tampering_is_rejected(self):
        e.atomic_json(self.run_dir/'manifest.json',{'run_id':self.run_id,'protocol':{}})
        with self.assertRaisesRegex(ValueError,'Manifest mismatch'):
            e.prepare_run(self.temp.name,self.protocol)

    def test_conflicting_duplicates_are_rejected(self):
        records=e.run_tasks(self.run_dir,self.run_id,self.tasks,self.predict,1)
        other=dict(records[0],choice='B')
        with self.assertRaisesRegex(ValueError,'Conflicting'):
            e.index_records(records+[other])

    def test_notebook_cells_parse_and_no_saved_outputs(self):
        book=json.loads((BASE/'Socrates_14B_Upworthy_Personas.ipynb').read_text(encoding='utf-8'))
        self.assertEqual(book['nbformat'],4)
        for cell in book['cells']:
            if cell['cell_type']=='code':
                ast.parse(''.join(cell['source']))
                self.assertEqual(cell['outputs'],[])
        for filename in ('experiment.py','colab_inference.py'):
            ast.parse((BASE/filename).read_text(encoding='utf-8'))


if __name__=='__main__':
    unittest.main()
