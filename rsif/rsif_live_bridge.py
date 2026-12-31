#!/usr/bin/env python3
"""RSIF public-safe synthetic examination bridge. No changes to native RSIF source.
Only binds 127.0.0.1; expose externally solely through an operator-controlled HTTPS tunnel.
No image uploads, arbitrary commands, patient data, or user-specified filesystem paths.
"""
import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DEFAULT_APP = Path("/opt/va-medical/RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS/app")
DEFAULT_PY = Path("/opt/va-medical/venv/bin/python")
DEFAULT_RUNS = Path("/tmp/rsif-live-examination-runs")
KNOWN_FIXTURE_SHA256 = "6007542b1ea0bb2cc7cf04bb51232f4447b837049e7397a091397b97a442b4e1"
ORIGIN = "https://deagletwc.github.io"
lock = threading.Lock()
run_index = {}
started = int(time.time())

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def fixture_at(path):
    path = Path(path).resolve()
    if not path.is_file() or path.suffix.lower() != ".png":
        raise RuntimeError("Synthetic PNG fixture not found")
    if path.stat().st_size > 2_000_000:
        raise RuntimeError("Fixture exceeds 2 MB synthetic-only limit")
    digest = sha256(path.read_bytes())
    if digest != KNOWN_FIXTURE_SHA256:
        raise RuntimeError("Fixture hash differs from RSIF-SYNTHETIC-001; refusing execution")
    return path

def locate_fixture(root, named):
    if named:
        return fixture_at(named)
    checked = 0
    for path in root.rglob("sample.png"):
        checked += 1
        if checked > 500:
            break
        try:
            return fixture_at(path)
        except RuntimeError:
            continue
    raise RuntimeError("No hash-matching sample.png found. Pass --fixture /full/path/to/sample.png")

def public_json(path):
    """Return original synthetic receipt for independent verification, size bounded."""
    if not path.is_file() or path.stat().st_size > 256_000:
        return None
    return json.loads(path.read_text(encoding="utf-8"))

def execute(settings):
    run_id = "RSIF-LIVE-" + time.strftime("%Y%m%dT%H%M%SZ", time.gmtime()) + "-" + secrets.token_hex(4)
    out = settings.runs / run_id
    out.mkdir(parents=True, exist_ok=False)
    os.chmod(out, 0o700)
    command = [
        str(settings.python), "-c",
        "import sys; from rsif.cli import main; sys.exit(main())",
        "run-full", str(settings.fixture),
        "--source-id", "RSIF-SYNTHETIC-001",
        "--null-count", "20", "--alpha", "0.05",
        "--out", str(out)
    ]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(settings.app / "src") + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    outcome = subprocess.run(command, cwd=str(settings.app), env=env, capture_output=True,
                             text=True, timeout=240, check=False)
    records = {}
    file_hashes = {}
    for filename in ("receipt.json", "standing_record.json", "witness_manifest.json"):
        matches = sorted(out.rglob(filename))
        if len(matches) == 1:
            payload = matches[0].read_bytes()
            if len(payload) <= 256_000:
                file_hashes[filename] = sha256(payload)
                if filename != "witness_manifest.json":
                    try:
                        records[filename] = public_json(matches[0])
                    except (ValueError, UnicodeError):
                        pass
    result = {
        "status": "completed" if outcome.returncode == 0 and "receipt.json" in file_hashes else "unresolved",
        "run_id": run_id,
        "fixture_id": "RSIF-SYNTHETIC-001",
        "fixture_sha256": KNOWN_FIXTURE_SHA256,
        "native_exit_code": outcome.returncode,
        "artifact_sha256": file_hashes,
        "receipt": records.get("receipt.json"),
        "standing_record": records.get("standing_record.json"),
        "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "verification_note": "Native output, not independently reproduced. Compare artifact SHA256 with bytes on server."
    }
    # Never publish subprocess stdout/stderr; it may reveal proprietary information or paths.
    (out / "public_live_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    run_index[run_id] = result
    return result

class Handler(BaseHTTPRequestHandler):
    server_version = "RSIF-PublicSafe-Bridge/0.1"
    def log_message(self, format, *args):
        return
    def send(self, status, value):
        raw = json.dumps(value, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", ORIGIN)
        self.send_header("Vary", "Origin")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)
    def origin_ok(self):
        return self.headers.get("Origin") in (None, ORIGIN)
    def authorized(self):
        supplied = self.headers.get("Authorization", "")
        return hmac.compare_digest(supplied, "Bearer " + self.server.token)
    def do_OPTIONS(self):
        if not self.origin_ok():
            self.send(403, {"error":"origin_refused"})
            return
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", ORIGIN)
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")
        self.send_header("Access-Control-Max-Age", "600")
        self.end_headers()
    def do_GET(self):
        if not self.origin_ok():
            return self.send(403, {"error":"origin_refused"})
        if self.path == "/health":
            return self.send(200, {"status":"bridge_online","mode":"synthetic_only",
                                   "native_execution_verified":False,"started_unix":started})
        if not self.authorized():
            return self.send(401, {"error":"unauthorized"})
        if self.path == "/api/examinations":
            return self.send(200, {"runs":list(run_index)})
        if self.path.startswith("/api/examinations/"):
            run_id = self.path.split("/")[-1]
            if run_id in run_index:
                return self.send(200, run_index[run_id])
            return self.send(404, {"error":"run_not_found_in_this_session"})
        return self.send(404, {"error":"not_found"})
    def do_POST(self):
        if not self.origin_ok():
            return self.send(403, {"error":"origin_refused"})
        if not self.authorized():
            return self.send(401, {"error":"unauthorized"})
        if self.path != "/api/examinations":
            return self.send(404, {"error":"not_found"})
        try:
            size = int(self.headers.get("Content-Length", "-1"))
        except ValueError:
            return self.send(400, {"error":"invalid_request_size"})
        if size < 0 or size > 256:
            return self.send(413, {"error":"request_too_large"})
        try:
            data = json.loads(self.rfile.read(size))
        except (ValueError, UnicodeError):
            return self.send(400, {"error":"invalid_json"})
        if data != {"fixture_id":"RSIF-SYNTHETIC-001"}:
            return self.send(400, {"error":"only_preapproved_synthetic_fixture"})
        if not lock.acquire(blocking=False):
            return self.send(409, {"error":"examination_in_progress"})
        try:
            try:
                result = execute(self.server.settings)
                return self.send(200, result)
            except subprocess.TimeoutExpired:
                return self.send(504, {"error":"native_execution_timeout_no_success_claim"})
            except Exception as ex:
                # Whitelist error type only; avoid leaking proprietary paths/log contents.
                return self.send(500, {"error":"native_execution_unresolved","exception_type":type(ex).__name__})
        finally:
            lock.release()

def main():
    parser = argparse.ArgumentParser(description="RSIF bounded synthetic live bridge")
    parser.add_argument("--app", type=Path, default=DEFAULT_APP)
    parser.add_argument("--python", type=Path, default=DEFAULT_PY)
    parser.add_argument("--fixture", type=Path)
    parser.add_argument("--runs", type=Path, default=DEFAULT_RUNS)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    args.app = args.app.resolve()
    if not (args.app / "src" / "rsif" / "cli.py").is_file():
        parser.error("native RSIF source not found at app/src/rsif/cli.py")
    if not args.python.is_file():
        parser.error("native RSIF Python not found")
    try:
        args.fixture = locate_fixture(Path("/opt/va-medical"), args.fixture)
    except RuntimeError as error:
        parser.error(str(error))
    args.runs.mkdir(parents=True, exist_ok=True)
    os.chmod(args.runs, 0o700)
    token = secrets.token_urlsafe(32)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.token = token
    server.settings = args
    print("RSIF bridge listening on http://127.0.0.1:%d" % args.port, flush=True)
    print("RSIF fixture verified: RSIF-SYNTHETIC-001 SHA256 %s" % KNOWN_FIXTURE_SHA256, flush=True)
    print("RSIF temporary access token (keep private): " + token, flush=True)
    print("Bridge bound to localhost only; HTTPS tunnel must be operator-controlled.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
