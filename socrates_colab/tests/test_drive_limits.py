import contextlib
import io
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from drive_checkpoints import GoogleDriveTransport, DriveCheckpointStore
from test_checkpoints import FakeDrive


class Response(dict):
    def __init__(self, status, headers=None):
        super().__init__(headers or {})
        self.status = status


class HttpFailure(Exception):
    def __init__(self, status, reason='', headers=None):
        self.resp = Response(status, headers)
        self.content = json.dumps({'error': {'errors': [{'reason': reason}]}}).encode()


class Request:
    def __init__(self, outcomes):
        self.outcomes = list(outcomes)
        self.calls = 0

    def execute(self, num_retries):
        assert num_retries == 0
        self.calls += 1
        result = self.outcomes.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


class Clock:
    def __init__(self):
        self.now = 0
        self.waits = []

    def sleep(self, seconds):
        self.waits.append(seconds)
        self.now += seconds


class DriveLimitTests(unittest.TestCase):
    def transport(self, **kwargs):
        self.clock = Clock()
        return GoogleDriveTransport(None, sleep=self.clock.sleep,
            monotonic=lambda: self.clock.now, jitter=lambda: 0, **kwargs)

    def test_403_rate_limit_uses_slow_exponential_backoff(self):
        transport = self.transport(min_interval=0)
        request = Request([HttpFailure(403,'rateLimitExceeded')]*5 + [{'ok':True}])
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(transport.execute(request),{'ok':True})
        self.assertEqual(self.clock.waits,[5,10,20,40,60])

    def test_permission_denial_does_not_retry(self):
        transport = self.transport()
        request = Request([HttpFailure(403,'insufficientPermissions')])
        with self.assertRaises(HttpFailure):
            transport.execute(request)
        self.assertEqual(self.clock.waits,[])

    def test_retry_after_header_and_429(self):
        transport = self.transport(min_interval=0)
        request = Request([HttpFailure(429,headers={'retry-after':'45'}),{}])
        with contextlib.redirect_stdout(io.StringIO()):
            transport.execute(request)
        self.assertEqual(self.clock.waits,[45])

    def test_retry_count_is_bounded(self):
        transport = self.transport(max_retries=2,min_interval=0)
        request = Request([HttpFailure(403,'userRateLimitExceeded')]*3)
        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(HttpFailure):
                transport.execute(request)
        self.assertEqual(request.calls,3)
        self.assertEqual(self.clock.waits,[5,10])

    def test_ambiguous_create_not_retried_but_explicit_throttle_is(self):
        transport = self.transport(min_interval=0)
        with self.assertRaises(OSError):
            transport.execute(Request([OSError('lost response')]),safe_retry=False)
        self.assertEqual(self.clock.waits,[])
        with contextlib.redirect_stdout(io.StringIO()):
            transport.execute(Request([HttpFailure(403,'rateLimitExceeded'),{}]),safe_retry=False)
        self.assertEqual(self.clock.waits,[5])

    def test_requests_are_paced(self):
        transport = self.transport(min_interval=0.5)
        for _ in range(3):
            transport.execute(Request([{}]))
        self.assertEqual(self.clock.waits,[0.5,0.5])

    def test_checkpoint_folder_listed_once_for_many_uploads(self):
        remote = FakeDrive()
        store = DriveCheckpointStore(remote,['project'])
        parent = store.folder(store.root,'checkpoints')
        with patch.object(remote,'children',wraps=remote.children) as listings:
            for i in range(30):
                store.put(parent,f'batch-{i}.jsonl',str(i).encode())
            self.assertEqual(listings.call_count,1)
        self.assertEqual(len(remote.children(parent)),30)


if __name__=='__main__':
    unittest.main()
