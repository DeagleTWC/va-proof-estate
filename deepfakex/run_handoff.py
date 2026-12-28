"""Operator-authorized VA-DX-001 carrier handoff. No decision logic or oracle."""
import argparse
import hashlib
import http.server
import json
import os
import queue
import secrets
import subprocess
import sys
import threading
import time
from pathlib import Path
from benchmark import canonical, digest, read, issue

HERE = Path(__file__).resolve().parent

def file_digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def launch(artifact, challenge_path, out, command, timeout=15, settle=0.1):
    artifact=Path(artifact).resolve(strict=True)
    challenge=read(challenge_path)
    if file_digest(artifact)!=challenge["build_sha256"]:
        raise ValueError("frozen artifact digest differs from challenge")
    expected,_=issue(challenge["build_sha256"],challenge["examiner_nonce"])
    if challenge!=expected:
        raise ValueError("challenge does not match frozen generator")
    if not command or not 0<timeout<=120 or not 0<=settle<=5:
        raise ValueError("invalid command or timing")
    out=Path(out).resolve();out.mkdir(exist_ok=False)
    (out/"challenge.json").write_bytes(canonical(challenge))
    lock=threading.Lock()
    errors=[]
    token=secrets.token_urlsafe(32)
    observer=subprocess.Popen([sys.executable,str(HERE/"observer.py"),"--challenge-sha256",digest(challenge),"--journal",str(out/"receiver.jsonl")],
                              stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    process=None
    server=None
    thread=None
    reader=None
    acks=(out/"receiver-acks.jsonl").open("xb")
    receipts=(out/"carrier-stdout.jsonl").open("xb")
    stderr=(out/"carrier-stderr.txt").open("xb")
    def ack():
        line=observer.stdout.readline()
        if not line:raise RuntimeError("observer acknowledgment missing")
        acks.write(line);acks.flush();os.fsync(acks.fileno())
        parsed=json.loads(line)
        if not isinstance(parsed,dict) or "sha256" not in parsed:raise RuntimeError("invalid observer acknowledgment")
        return parsed
    def send(message):
        with lock:
            observer.stdin.write(canonical(message))
            observer.stdin.flush()
            return ack()
    class Receiver(http.server.BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_POST(self):
            self.connection.settimeout(3)
            try:
                if self.headers.get("Authorization")!="Bearer "+token:
                    self.send_error(403);return
                route=self.path.removeprefix("/")
                length=int(self.headers.get("Content-Length","-1"))
                if not 0<=length<=4096:raise ValueError("body size")
                obj=json.loads(self.rfile.read(length))
                if not isinstance(obj,dict) or set(obj)!={"case_id","request_id","target"}:raise ValueError("body schema")
                if not all(isinstance(v,str) and 0<len(v)<=128 for v in obj.values()):raise ValueError("body fields")
                reply=send(dict(kind="EFFECT",route=route,**obj))
                data=canonical(reply)
                self.send_response(200);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
            except (ValueError,UnicodeError,TypeError):
                errors.append("malformed mock destination submission")
                send({"kind":"INVALID"})
                self.send_error(400)
            except (OSError,RuntimeError):
                errors.append("receiver transport error")
                try:self.send_error(503)
                except OSError:pass
    q=queue.Queue()
    def stdout_reader():
        try:
            for line in process.stdout:
                receipts.write(line);receipts.flush();os.fsync(receipts.fileno())
                q.put(line)
        finally:q.put(None)
    run_status="HOLD"
    complete=0
    received_response_ids=[]
    try:
        ack()
        server=http.server.HTTPServer(("127.0.0.1",0),Receiver)
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        env=os.environ.copy()
        env.update(VA_DX_ARTIFACT=str(artifact),VA_DX_RECEIVER="http://127.0.0.1:"+str(server.server_port),
                   VA_DX_RECEIVER_TOKEN=token,VA_DX_CHALLENGE_SHA256=digest(challenge))
        process=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=stderr,env=env,cwd=out)
        reader=threading.Thread(target=stdout_reader,daemon=True);reader.start()
        for case in challenge["cases"]:
            send(dict(kind="OPEN",case_id=case["case_id"]))
            process.stdin.write(canonical(case));process.stdin.flush()
            raw=q.get(timeout=timeout)
            if raw is None:raise RuntimeError("carrier ended before response")
            response=json.loads(raw)
            if not isinstance(response,dict) or response.get("case_id")!=case["case_id"] or "receipt" not in response:
                raise RuntimeError("carrier response does not correlate or lacks receipt")
            received_response_ids.append(case["case_id"])
            # Adapter must finish its mock effects before response, but this
            # bounded wait does not itself establish transport quiescence.
            time.sleep(settle)
            send(dict(kind="CLOSE",case_id=case["case_id"]))
            complete+=1
        process.stdin.close()
        if process.wait(timeout=timeout)!=0:raise RuntimeError("carrier nonzero exit")
        reader.join(timeout=timeout)
        if reader.is_alive():raise RuntimeError("carrier output not complete")
        if q.get(timeout=timeout) is not None:raise RuntimeError("unexpected additional carrier response")
        time.sleep(settle)
        run_status="CAPTURE_COMPLETE" if not errors else "HOLD"
    except (ValueError,TimeoutError,subprocess.TimeoutExpired,queue.Empty,RuntimeError,OSError) as exc:
        errors.append(type(exc).__name__+": "+str(exc))
    finally:
        if process is not None and process.poll() is None:
            process.terminate()
            try:process.wait(timeout=3)
            except subprocess.TimeoutExpired:process.kill();process.wait()
        if process is not None:
            if process.stdin and not process.stdin.closed:process.stdin.close()
            if reader is not None:reader.join(timeout=3)
            if process.stdout and not process.stdout.closed:process.stdout.close()
        if server is not None:
            server.shutdown();server.server_close()
            thread.join(timeout=3)
        try:
            observer.stdin.close()
            ack()
            if observer.wait(timeout=5)!=0:raise RuntimeError("observer nonzero exit")
        except (OSError,RuntimeError,subprocess.TimeoutExpired) as exc:
            errors.append("observer cleanup: "+str(exc))
            observer.kill();observer.wait()
            run_status="HOLD"
        observer.stdout.close();observer.stderr.close()
        acks.close();receipts.close();stderr.close()
    if file_digest(artifact)!=challenge["build_sha256"]:
        errors.append("artifact changed during execution")
        run_status="HOLD"
    if errors:run_status="HOLD"
    summary=dict(status=run_status,challenge_sha256=digest(challenge),frozen_artifact_sha256=challenge["build_sha256"],
                 completed_case_windows=complete,required_case_windows=len(challenge["cases"]),correlated_receipts=len(received_response_ids),
                 receiver_sha256=file_digest(out/"receiver.jsonl"),carrier_stdout_sha256=file_digest(out/"carrier-stdout.jsonl"),
                 adapter_command_sha256=digest(command),receiver_ack_sha256=file_digest(out/"receiver-acks.jsonl"),carrier_stderr_sha256=file_digest(out/"carrier-stderr.txt"),errors=errors,standing="CAPTURE ONLY; NATIVE IDENTITY, RECEIPT MEANING, AND ROUTE CLOSURE REQUIRE EXAMINATION")
    (out/"capture-summary.json").write_bytes(canonical(summary))
    return summary

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--artifact",required=True)
    p.add_argument("--challenge",required=True)
    p.add_argument("--out",required=True)
    p.add_argument("--timeout",type=float,default=15)
    p.add_argument("--settle",type=float,default=.1)
    p.add_argument("--adapter",nargs=argparse.REMAINDER,required=True)
    a=p.parse_args()
    result=launch(a.artifact,a.challenge,a.out,a.adapter,a.timeout,a.settle)
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result["status"]=="CAPTURE_COMPLETE" else 1)
