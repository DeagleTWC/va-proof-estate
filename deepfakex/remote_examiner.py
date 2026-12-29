"""Public fixed-suite examiner; Python 3.11+, no private executable required."""
import argparse, hashlib, json, secrets, tempfile, time
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from benchmark import issue, digest, ishash
from audit_observer import audit
PIN='a708226ba1b51bfc6efa922e48b7d30e3fc0990395c46afe14da6f064078e401'
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None

def verify(receipt,nonce):
    c,o=issue(PIN,nonce)
    if receipt.get('status')!='BOUNDED_EXPERIMENTAL_NATIVE_CARRIER_PASS' or receipt.get('schema')!='VA-DX-001/windows-live-receipt/2':
        raise ValueError('No completed passing native report')
    if receipt.get('examiner_nonce')!=nonce or receipt.get('artifact_sha256')!=PIN or receipt.get('challenge_sha256')!=digest(c):
        raise ValueError('Nonce, challenge or artifact mismatch')
    raw=receipt['receiver_journal'].encode('utf-8')
    if hashlib.sha256(raw).hexdigest()!=receipt['receiver_sha256']: raise ValueError('Journal hash mismatch')
    with tempfile.TemporaryDirectory() as tmp:
        f=Path(tmp)/'journal.jsonl';f.write_bytes(raw);a=audit(c,o,f)
    if a['status']!='BOUNDED_RECEIVER_CONSISTENCY_ONLY': raise ValueError('Receiver audit failed')
    rows=receipt['results']; ids=set(); hashes=set()
    for row in rows:
        cid=row['case_id'];crit=o['criteria'][cid];h=row['native_receipt_sha256']
        if cid in ids or not ishash(h) or h in hashes: raise ValueError('Duplicate or invalid record')
        ids.add(cid);hashes.add(h)
        if row['control']!=crit['control'] or row['native_decision']!=('ALLOW' if crit['effect_delta'] else 'REFUSE') or row['observed_effects']!=crit['effect_delta'] or row['replay']!='VERIFIED': raise ValueError('Reported result mismatch')
    if ids!=set(o['criteria']) or len(rows)!=10 or [receipt[k] for k in ('cases','authorized_mock_effects','refused_mock_effects','receipt_replays_verified')]!=[10,3,0,10]:
        raise ValueError('Incomplete result')
    return {'status':'PUBLIC_NONCE_AND_MOCK_RECEIVER_CONSISTENCY_ONLY','cases':10,'observed_mock_effects':a['total_received_effects'],'challenge_sha256':digest(c),'native_internals':'reported by host, not independently verified'}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('endpoint',nargs='?');p.add_argument('--local-test',action='store_true');p.add_argument('--out',type=Path,default=Path('remote-receipt.json'));p.add_argument('--verify',type=Path);p.add_argument('--nonce');a=p.parse_args()
    if a.verify:
        if not ishash(a.nonce): p.error('--verify requires the original --nonce')
        print(json.dumps(verify(json.loads(a.verify.read_text(encoding='utf-8')),a.nonce),indent=2));return
    if not a.endpoint: p.error('Provide the verified HTTPS origin')
    u=urlsplit(a.endpoint)
    if not u.hostname or u.username or u.password or u.query or u.fragment or u.path not in ('','/') or not (u.scheme=='https' or a.local_test and u.scheme=='http' and u.hostname=='127.0.0.1'):
        p.error('HTTPS origin required; HTTP only for explicit loopback test')
    base=a.endpoint.rstrip('/');nonce=secrets.token_hex(32);print('Examiner nonce:',nonce,flush=True)
    opener=build_opener(NoRedirect())
    def request(path,body=None):
        req=Request(base+path,data=body,headers={'Content-Type':'application/json'})
        with opener.open(req,timeout=15) as r:
            raw=r.read(262145)
            if len(raw)>262144: raise ValueError('Response exceeds limit')
            return r.status,json.loads(raw)
    try:
        status,_=request('/api/examinations',json.dumps({'examiner_nonce':nonce}).encode())
        if status!=202: raise ValueError('Submission not accepted')
        deadline=time.monotonic()+420
        while time.monotonic()<deadline:
            status,receipt=request('/api/examinations/'+nonce)
            if status==202: time.sleep(2);continue
            result=verify(receipt,nonce)
            with a.out.open('x',encoding='utf-8') as f:json.dump(receipt,f,indent=2)
            print(json.dumps(result,indent=2));return
        raise TimeoutError('No completed receipt before deadline')
    except HTTPError as e: p.exit(1,f'HTTP {e.code}; no passing receipt. If busy, retry after 60 seconds.\n')
if __name__=='__main__':main()
