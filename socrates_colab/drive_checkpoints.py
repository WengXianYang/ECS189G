"""Upload closed files through Drive's API; mounted-Drive writeback is not used.

Imports Google libraries only when constructing GoogleDriveTransport in Colab.
The transport boundary allows offline failure/recovery tests without credentials.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import random
import time

FOLDER = "application/vnd.google-apps.folder"


def md5(data):
    return hashlib.md5(data).hexdigest()


class GoogleDriveTransport:
    def __init__(self, service, max_retries=8, min_interval=0.5,
                 sleep=time.sleep, monotonic=time.monotonic, jitter=random.random):
        self.service = service
        self.max_retries = max_retries
        self.min_interval = min_interval
        self.sleep, self.monotonic, self.jitter = sleep, monotonic, jitter
        self.last_request = None

    def execute(self, request, safe_retry=True):
        """Pace calls and retry throttling with bounded exponential backoff.

        Ambiguous create failures are NOT blindly retried: the store checks for
        an already-created file first. Explicit quota rejections can be retried.
        """
        for attempt in range(self.max_retries + 1):
            if self.last_request is not None:
                wait = self.min_interval - (self.monotonic() - self.last_request)
                if wait > 0:
                    self.sleep(wait)
            self.last_request = self.monotonic()
            try:
                return request.execute(num_retries=0)
            except Exception as exc:
                response = getattr(exc, "resp", None)
                status = getattr(response, "status", None)
                try:
                    detail = json.loads(getattr(exc, "content", b"{}"))
                    reasons = {item.get("reason") for item in detail.get("error", {}).get("errors", [])}
                except (ValueError, TypeError, AttributeError):
                    reasons = set()
                throttled = status == 429 or (status == 403 and bool(reasons & {
                    "rateLimitExceeded", "userRateLimitExceeded", "sharingRateLimitExceeded"}))
                transient = status in (500, 502, 503, 504) or isinstance(exc, (OSError, TimeoutError))
                if attempt == self.max_retries or not (throttled or (safe_retry and transient)):
                    raise
                delay = min(60.0, 5.0 * 2**attempt + self.jitter())
                try:
                    retry_after = float(response.get("retry-after", 0)) if response is not None else 0
                    delay = max(delay, retry_after)
                except (ValueError, TypeError, AttributeError):
                    pass
                print(f"Drive {'rate limit' if throttled else 'temporary error'}: waiting {delay:.1f}s "
                      f"before retry {attempt + 1}/{self.max_retries}. Confirmed checkpoints are preserved.")
                self.sleep(delay)

    def children(self, parent):
        items, token = [], None
        while True:
            result = self.execute(self.service.files().list(
                q=f"'{parent}' in parents and trashed = false", pageSize=1000,
                pageToken=token,
                fields="nextPageToken,files(id,name,mimeType,size,md5Checksum)"))
            items.extend(result.get("files", []))
            token = result.get("nextPageToken")
            if not token:
                return items

    def create_folder(self, parent, name):
        return self.execute(self.service.files().create(
            body={"name": name, "parents": [parent], "mimeType": FOLDER},
            fields="id,name,mimeType"), safe_retry=False)

    def create_file(self, parent, name, data):
        from googleapiclient.http import MediaIoBaseUpload
        media = MediaIoBaseUpload(io.BytesIO(data), mimetype="application/octet-stream", resumable=False)
        return self.execute(self.service.files().create(
            body={"name": name, "parents": [parent]}, media_body=media,
            fields="id,name,size,md5Checksum"), safe_retry=False)

    def update_file(self, file_id, data):
        from googleapiclient.http import MediaIoBaseUpload
        media = MediaIoBaseUpload(io.BytesIO(data), mimetype="application/octet-stream", resumable=False)
        return self.execute(self.service.files().update(fileId=file_id, media_body=media,
            fields="id,name,size,md5Checksum"))

    def download(self, file_id):
        return self.execute(self.service.files().get_media(fileId=file_id))


class DriveCheckpointStore:
    def __init__(self, transport, relative_parts):
        self.transport = transport
        self.folders = {}
        self.directory_cache = {}
        parent = "root"
        for name in relative_parts:
            parent = self.folder(parent, name)
        self.root = parent

    def children(self, parent, refresh=False):
        if refresh or parent not in self.directory_cache:
            self.directory_cache[parent] = self.transport.children(parent)
        return self.directory_cache[parent]

    def remember(self, parent, item):
        self.directory_cache[parent] = [f for f in self.children(parent) if f["id"] != item["id"]] + [item]

    def folder(self, parent, name):
        key = (parent, name)
        if key in self.folders:
            return self.folders[key]
        matches = [f for f in self.children(parent) if f["name"] == name]
        if len(matches) > 1 or (matches and matches[0].get("mimeType") != FOLDER):
            raise RuntimeError(f"Ambiguous Drive folder {name!r}; resolve duplicate names before running.")
        item = matches[0] if matches else self.transport.create_folder(parent, name)
        self.remember(parent, item)
        self.folders[key] = item["id"]
        return item["id"]

    @staticmethod
    def verify(item, data):
        if item.get("md5Checksum") != md5(data) or int(item.get("size", -1)) != len(data):
            raise IOError("Drive did not confirm the uploaded bytes/checksum; stopping inference.")

    def put(self, parent, name, data, mutable=False):
        matches = [f for f in self.children(parent) if f["name"] == name]
        if len(matches) > 1:
            raise RuntimeError(f"Duplicate Drive filename {name!r}; resolve before continuing.")
        if matches:
            item = matches[0]
            if item.get("md5Checksum") == md5(data) and int(item.get("size", -1)) == len(data):
                return item
            if not mutable:
                raise IOError(f"Existing immutable Drive file differs: {name}")
            item = self.transport.update_file(item["id"], data)
        else:
            try:
                item = self.transport.create_file(parent, name, data)
            except Exception:
                # The upload may have completed before the response was lost.
                found = [f for f in self.children(parent, refresh=True) if f["name"] == name]
                if len(found) != 1:
                    raise
                item = found[0]
        self.verify(item, data)
        self.remember(parent, item)
        return item

    def ensure_manifest(self, path):
        data = Path(path).read_bytes()
        matches = [f for f in self.children(self.root) if f["name"] == "manifest.json"]
        if matches:
            if len(matches) != 1:
                raise RuntimeError("Duplicate Drive manifests")
            saved = json.loads(self.transport.download(matches[0]["id"]))
            current = json.loads(data)
            if any(saved.get(k) != current.get(k) for k in ("run_id", "protocol")):
                raise ValueError("Drive manifest mismatch; refusing to mix results")
        else:
            self.put(self.root, "manifest.json", data)

    def preflight(self):
        data = b'{"storage":"closed-checkpoints-v2","check":"upload-and-download"}\n'
        item = self.put(self.root, "storage-check.json", data)
        if self.transport.download(item["id"]) != data:
            raise IOError("Drive upload/download preflight failed; do not start inference")
        print("Drive checkpoint upload and download verified.")

    def restore(self, local_run):
        local_run = Path(local_run)
        for subdir in ("journals", "checkpoints"):
            parent = self.folder(self.root, subdir)
            names = set()
            for item in self.children(parent, refresh=True):
                name = item["name"]
                if not name.endswith(".jsonl"):
                    continue
                if name in names or "/" in name or "\\" in name:
                    raise ValueError("Duplicate or unsafe checkpoint filename")
                names.add(name)
                path = local_run / subdir / name
                path.parent.mkdir(parents=True, exist_ok=True)
                if path.exists() and md5(path.read_bytes()) == item.get("md5Checksum"):
                    continue
                data = self.transport.download(item["id"])
                self.verify(item, data)
                if subdir == "checkpoints" and path.exists() and path.read_bytes() != data:
                    raise IOError(f"Immutable local/remote checkpoint mismatch: {name}")
                tmp = path.with_suffix(".download")
                tmp.write_bytes(data)
                os.replace(tmp, path)

    def publish(self, path):
        path = Path(path)
        parent = self.folder(self.root, "checkpoints")
        return self.put(parent, path.name, path.read_bytes())

    def publish_pending(self, local_run):
        for path in sorted((Path(local_run) / "checkpoints").glob("*.jsonl")):
            self.publish(path)

    def export(self, local_run):
        local_run = Path(local_run)
        for name in ("summary.json", "summary.csv", "pair_predictions.csv"):
            path = local_run / name
            if path.exists():
                self.put(self.root, name, path.read_bytes(), mutable=True)

    def environment(self, path):
        path = Path(path)
        parent = self.folder(self.root, "environments")
        self.put(parent, path.name, path.read_bytes())


def authenticate_transport():
    from google.colab import auth
    import google.auth
    import httplib2
    from google_auth_httplib2 import AuthorizedHttp
    from googleapiclient.discovery import build
    auth.authenticate_user()
    credentials, _ = google.auth.default()
    # httplib2 accepts timeouts on the transport, not on individual requests.
    http = AuthorizedHttp(credentials, http=httplib2.Http(timeout=120))
    service = build("drive", "v3", http=http, cache_discovery=False)
    return GoogleDriveTransport(service)


def connect(relative_parts):
    return DriveCheckpointStore(authenticate_transport(), relative_parts)
