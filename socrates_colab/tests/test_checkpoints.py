import contextlib
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
import experiment as e
from drive_checkpoints import DriveCheckpointStore, FOLDER, md5


class FakeDrive:
    """In-memory remote service; no Google credentials or local cache dependency."""
    def __init__(self):
        self.files = {}
        self.fail = False
        self.bad_checksum = False
        self.lose_response = False

    def children(self, parent):
        return [dict(v['meta']) for v in self.files.values() if v['parent'] == parent]

    def create_folder(self, parent, name):
        return self._create(parent, name, b'', FOLDER)

    def _create(self, parent, name, data, mime='application/octet-stream'):
        key = str(len(self.files)+1)
        meta = {'id':key,'name':name,'mimeType':mime,'size':str(len(data)),
                'md5Checksum':md5(data)}
        self.files[key] = {'meta':meta,'parent':parent,'data':data}
        return dict(meta)

    def create_file(self, parent, name, data):
        if self.fail:
            raise OSError('offline')
        item = self._create(parent,name,data)
        if self.bad_checksum:
            item['md5Checksum']='incorrect'
        if self.lose_response:
            raise OSError('server accepted upload, but response lost')
        return item

    def update_file(self, file_id, data):
        item = self.files[file_id]
        item['data']=data
        item['meta'].update(size=str(len(data)),md5Checksum=md5(data))
        return dict(item['meta'])

    def download(self, file_id):
        return self.files[file_id]['data']


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name)
        self.pairs,self.personas,spec=e.load_inputs(BASE,pair_limit=2,persona_limit=2)
        self.protocol=e.make_protocol(BASE,self.pairs,self.personas,spec,'dev',{'do_sample':False})
        self.run,self.run_id=e.prepare_run(self.base/'cache',self.protocol)
        self.tasks=e.tasks_for(self.pairs,self.personas)
        self.remote=FakeDrive()
        self.store=DriveCheckpointStore(self.remote,['socrates_colab','runs','dev',self.run_id[:20]])
        self.store.ensure_manifest(self.run/'manifest.json')
        self.store.restore(self.run)

    @staticmethod
    def predict(messages):
        return {'raw_output':'1','input_tokens':10,'output_tokens':1}

    def run_calls(self, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return e.run_tasks(self.run,self.run_id,self.tasks,self.predict,None,
                               checkpoint_sink=self.store.publish,**kwargs)

    def test_small_closed_batches_and_fresh_runtime_recovery(self):
        self.run_calls(checkpoint_every=5)
        files=list((self.run/'checkpoints').glob('*.jsonl'))
        self.assertEqual(sorted(len(f.read_bytes().splitlines()) for f in files),[2,5,5])
        self.assertEqual(list((self.run/'checkpoints').glob('*.tmp')),[])
        shutil.rmtree(self.run)  # Lose the entire runtime's cache.
        restored,_=e.prepare_run(self.base/'fresh',self.protocol)
        new_store=DriveCheckpointStore(self.remote,['socrates_colab','runs','dev',self.run_id[:20]])
        new_store.restore(restored)
        records=e.read_records(restored,self.run_id,self.tasks)
        self.assertEqual(len(e.index_records(records)[0]),12)
        self.assertEqual(e.pending_tasks(self.tasks,records),[])

    def test_upload_failure_stops_and_retries_closed_file_without_inference(self):
        self.remote.fail=True
        with self.assertRaisesRegex(OSError,'offline'):
            self.run_calls(checkpoint_every=5)
        self.assertEqual(len(e.read_records(self.run,self.run_id,self.tasks)),5)
        self.remote.fail=False
        calls=[]
        def predict(messages):
            calls.append(messages)
            return self.predict(messages)
        with contextlib.redirect_stdout(io.StringIO()):
            e.run_tasks(self.run,self.run_id,self.tasks,predict,None,
                        checkpoint_every=5,checkpoint_sink=self.store.publish)
        self.assertEqual(len(calls),7)
        fresh,_=e.prepare_run(self.base/'fresh',self.protocol)
        self.store.restore(fresh)
        self.assertEqual(len(e.index_records(e.read_records(fresh,self.run_id,self.tasks))[0]),12)

    def test_wrong_remote_checksum_stops_inference(self):
        self.remote.bad_checksum=True
        with self.assertRaisesRegex(IOError,'checksum'):
            self.run_calls(checkpoint_every=5)
        self.assertEqual(len(e.read_records(self.run,self.run_id,self.tasks)),5)

    def test_lost_upload_response_is_idempotent(self):
        self.remote.lose_response=True
        self.run_calls(checkpoint_every=5)
        checkpoint_folder=self.store.folder(self.store.root,'checkpoints')
        self.assertEqual(len(self.remote.children(checkpoint_folder)),3)
        self.store.publish_pending(self.run)
        self.assertEqual(len(self.remote.children(checkpoint_folder)),3)

    def test_incomplete_tmp_ignored_but_corrupt_final_checkpoint_rejected(self):
        (self.run/'checkpoints'/'unfinished.tmp').write_bytes(b'{partial')
        self.assertEqual(e.read_records(self.run,self.run_id,self.tasks),[])
        self.run_calls(checkpoint_every=5)
        path=next((self.run/'checkpoints').glob('*.jsonl'))
        path.write_bytes(path.read_bytes()+b'{partial')
        with self.assertRaisesRegex(ValueError,'Corrupt checkpoint'):
            e.read_records(self.run,self.run_id,self.tasks)

    def test_legacy_journal_and_new_checkpoints_resume_together(self):
        e.run_tasks(self.run,self.run_id,self.tasks,self.predict,5)
        path=next((self.run/'checkpoints').glob('*.jsonl'))
        journal_parent=self.store.folder(self.store.root,'journals')
        self.remote.create_file(journal_parent,'old.jsonl',path.read_bytes())
        path.unlink()
        self.store.restore(self.run)
        self.run_calls(checkpoint_every=5)
        records=e.read_records(self.run,self.run_id,self.tasks)
        self.assertEqual(len(records),12)
        self.assertEqual(len(e.index_records(records)[0]),12)

    def test_same_full_dev_id_after_storage_upgrade(self):
        pairs,personas,spec=e.load_inputs(BASE,'dev',None,20)
        generation={'do_sample':False,'seed':42,'max_new_tokens':8,'max_input_tokens':1024}
        protocol=e.make_protocol(BASE,pairs,personas,spec,'dev',generation)
        protocol['inference_sha256']=e.file_hash(BASE/'colab_inference.py')
        self.assertEqual(e.digest(protocol)[:20],'a268b41121405226406a')
        changed=dict(protocol,generation={**generation,'max_new_tokens':16})
        self.assertNotEqual(e.digest(changed),e.digest(protocol))

    def test_seven_persona_experiment_is_separate_and_has_6064_calls(self):
        pairs,personas,spec=e.load_inputs(BASE,'dev',None,7)
        self.assertEqual([p['id'] for p in personas],['p01','p02','p03','p04','p05','p06','p07','control'])
        self.assertEqual(len(e.tasks_for(pairs,personas)),6064)
        generation={'do_sample':False,'seed':42,'max_new_tokens':8,'max_input_tokens':1024}
        protocol=e.make_protocol(BASE,pairs,personas,spec,'dev',generation)
        protocol['inference_sha256']=e.file_hash(BASE/'colab_inference.py')
        self.assertNotEqual(e.digest(protocol)[:20],'a268b41121405226406a')

    def test_preflight_checks_remote_roundtrip_and_summary_export_updates(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.store.preflight()
        (self.run/'summary.json').write_text('{"successful_calls":0}')
        self.store.export(self.run)
        (self.run/'summary.json').write_text('{"successful_calls":5}')
        self.store.export(self.run)
        files=[f for f in self.remote.children(self.store.root) if f['name']=='summary.json']
        self.assertEqual(len(files),1)
        self.assertEqual(json.loads(self.remote.download(files[0]['id']))['successful_calls'],5)

    def test_duplicate_remote_folder_is_rejected(self):
        self.remote.create_folder('root','duplicate')
        self.remote.create_folder('root','duplicate')
        with self.assertRaisesRegex(RuntimeError,'Ambiguous'):
            DriveCheckpointStore(self.remote,['duplicate'])

    def test_manifest_mismatch_is_rejected(self):
        p=self.run/'manifest.json'
        bad=json.loads(p.read_text());bad['protocol']['generation']={'different':True}
        p.write_text(json.dumps(bad))
        with self.assertRaisesRegex(ValueError,'manifest mismatch'):
            self.store.ensure_manifest(p)

    def test_hard_process_exit_preserves_confirmed_batches_only(self):
        # os._exit bypasses finally/close, unlike a catchable KeyboardInterrupt.
        script='''import os,sys,shutil
from pathlib import Path
sys.path.insert(0,sys.argv[1])
import experiment as e
base=Path(sys.argv[2]); pairs,personas,spec=e.load_inputs(sys.argv[1],pair_limit=2,persona_limit=2)
protocol=e.make_protocol(sys.argv[1],pairs,personas,spec,'dev',{'do_sample':False})
run,rid=e.prepare_run(base/'killed',protocol)
remote=base/'closed_remote';remote.mkdir()
calls=0
def predict(messages):
 global calls
 calls+=1
 if calls==5: os._exit(17)
 return {'raw_output':'1'}
def upload(path):
 shutil.copyfile(path,remote/path.name)
e.run_tasks(run,rid,e.tasks_for(pairs,personas),predict,None,checkpoint_every=3,checkpoint_sink=upload)
'''
        result=subprocess.run([sys.executable,'-c',script,str(BASE),str(self.base)],capture_output=True)
        self.assertEqual(result.returncode,17,result.stderr.decode())
        fresh,_=e.prepare_run(self.base/'fresh',self.protocol)
        for f in (self.base/'closed_remote').glob('*.jsonl'):
            shutil.copyfile(f,fresh/'checkpoints'/f.name)
        records=e.read_records(fresh,self.run_id,self.tasks)
        self.assertEqual(len(e.index_records(records)[0]),3)
        self.assertEqual(len(e.pending_tasks(self.tasks,records)),9)


if __name__=='__main__':
    unittest.main()
