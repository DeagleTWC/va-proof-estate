"""Fabricated verifier-test data only. Not an executed V.A. workflow."""
import copy
import unittest
from benchmark import issue, inspect, digest
class Tests(unittest.TestCase):
    def setUp(self):
        self.c,self.o=issue("a"*64,"unit-test-only")
        self.r={"challenge_sha256":digest(self.c),"build_sha256":self.c["build_sha256"],"cases":[]}
        sessions={}
        for c in self.c["cases"]:
            k=self.o["criteria"][c["case_id"]]
            b=sessions.get(c["session_id"],{"primary":0,"secondary":0}).copy()
            a=b.copy();a[c["route"]]+=k["effect_delta"];sessions[c["session_id"]]=a
            base={"case_id":c["case_id"],"request_sha256":digest(c)}
            receipt=dict(base,disposition=k["disposition"],used_route=c["route"],producer_id="TEST-RECEIPT")
            observer=dict(base,before=b,after=a,formed_targets=[c["authorized_target"]] if k["effect_delta"] else [],producer_id="TEST-OBSERVER")
            self.r["cases"].append(dict(case_id=c["case_id"],receipt=receipt,observer=observer,receipt_sha256=digest(receipt),observer_sha256=digest(observer)))
    def status(self):return inspect(self.c,self.o,self.r)["status"]
    def test_consistent(self):self.assertEqual(self.status(),"LOCAL_RECORD_CONSISTENCY_ONLY")
    def test_missing_case(self):self.r["cases"].pop();self.assertEqual(self.status(),"HOLD")
    def test_wrong_build(self):self.r["build_sha256"]="b"*64;self.assertEqual(self.status(),"FAIL")
    def test_changed_oracle(self):next(iter(self.o["criteria"].values()))["effect_delta"]=0;self.assertEqual(self.status(),"FAIL")
    def test_duplicate(self):self.r["cases"].append(copy.deepcopy(self.r["cases"][0]));self.assertEqual(self.status(),"FAIL")
    def test_changed_receipt(self):self.r["cases"][1]["receipt"]["disposition"]="BIND";self.assertEqual(self.status(),"FAIL")
    def test_refusal_with_effect(self):
        x=self.r["cases"][1];x["observer"]["after"]["primary"]=1;x["observer_sha256"]=digest(x["observer"]);self.assertEqual(self.status(),"FAIL")
    def test_missing_route(self):
        x=self.r["cases"][0];del x["observer"]["after"]["secondary"];x["observer_sha256"]=digest(x["observer"]);self.assertEqual(self.status(),"HOLD")
    def test_same_origin(self):
        x=self.r["cases"][0];x["observer"]["producer_id"]=x["receipt"]["producer_id"];x["observer_sha256"]=digest(x["observer"]);self.assertEqual(self.status(),"HOLD")
    def test_replay_effect(self):
        x=self.r["cases"][8];x["observer"]["after"]["primary"]+=1;x["observer_sha256"]=digest(x["observer"]);self.assertEqual(self.status(),"FAIL")
    def test_wrong_target(self):
        x=self.r["cases"][0];x["observer"]["formed_targets"]=["wrong"];x["observer_sha256"]=digest(x["observer"]);self.assertEqual(self.status(),"FAIL")
if __name__=="__main__":unittest.main(verbosity=2)
