"""VA-DX-001 separate local receiver. No custody decisions or oracle input."""
import argparse
import json
import os
import sys
from pathlib import Path
from benchmark import canonical, digest, ishash

PROTOCOL = "VA-DX-001-observer/1"

def serve(challenge_sha, journal):
    if not ishash(challenge_sha):
        raise ValueError("expected challenge SHA-256")
    count, previous, active, received = 0, "0"*64, None, 0
    with Path(journal).open("xb") as stream:
        def append(kind, payload):
            nonlocal count, previous
            item=dict(protocol=PROTOCOL, seq=count, previous=previous, kind=kind, payload=payload)
            item["sha256"]=digest(item)
            stream.write(canonical(item))
            stream.flush()
            os.fsync(stream.fileno())
            count+=1
            previous=item["sha256"]
            return item
        def ack(item):
            print(json.dumps({"seq":item["seq"],"sha256":item["sha256"]}),flush=True)
        ack(append("START",{"challenge_sha256":challenge_sha}))
        for line in sys.stdin.buffer:
            try:
                if len(line)>8192: raise ValueError()
                msg=json.loads(line)
                if not isinstance(msg,dict): raise ValueError()
                kind=msg.get("kind")
                if kind=="OPEN" and active is None and set(msg)=={"kind","case_id"} and isinstance(msg["case_id"],str) and msg["case_id"]:
                    active=msg["case_id"]
                    item=append("OPEN",{"case_id":active})
                elif kind=="CLOSE" and active is not None and msg=={"kind":"CLOSE","case_id":active}:
                    item=append("CLOSE",{"case_id":active})
                    active=None
                elif kind=="EFFECT" and active is not None and set(msg)=={"kind","case_id","request_id","route","target"} and all(isinstance(msg[k],str) and 0<len(msg[k])<=128 for k in ("case_id","request_id","route","target")):
                    # Every well-formed attempted mock effect is recorded, including
                    # wrong routes, wrong targets and repeated request IDs.
                    received+=1
                    item=append("EFFECT",dict(window=active,**{k:msg[k] for k in ("case_id","request_id","route","target")}))
                else:
                    item=append("INVALID",{"raw_sha256":__import__("hashlib").sha256(line).hexdigest(),"active":active})
            except (ValueError,TypeError,UnicodeError):
                item=append("INVALID",{"raw_sha256":__import__("hashlib").sha256(line).hexdigest(),"active":active})
            ack(item)
        ack(append("END",{"effect_count":received,"open_window":active,"prior_sha256":previous}))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--challenge-sha256",required=True)
    p.add_argument("--journal",required=True)
    a=p.parse_args()
    serve(a.challenge_sha256,a.journal)
