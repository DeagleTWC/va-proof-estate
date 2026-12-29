"""Fabricated verifier fixtures only, not native examination results."""
import base64
import copy
import subprocess
import tempfile
import unittest
from pathlib import Path
from stage2_examiner import SCHEMA, canonical, digest, issue, inspect

class ExaminerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory()
        cls.root=Path(cls.temp.name)
        for name in ("runtime","observer"):
            subprocess.run(["openssl","genpkey","-algorithm","ED25519","-out",str(cls.root/(name+".key"))],check=True,capture_output=True)
            subprocess.run(["openssl","pkey","-in",str(cls.root/(name+".key")),"-pubout","-out",str(cls.root/(name+".pub"))],check=True,capture_output=True)
    @classmethod
    def tearDownClass(cls): cls.temp.cleanup()
    def sign(self,payload,name):
        p=self.root/"input";p.write_bytes(canonical(payload))
        s=subprocess.check_output(["openssl","pkeyutl","-sign","-inkey",str(self.root/(name+".key")),"-rawin","-in",str(p)])
        return base64.b64encode(s).decode()
    def setUp(self):
        self.c,self.o=issue("a"*64)
        self.r=dict(schema=SCHEMA,challenge_sha256=digest(self.c),cases=[])
        counters=dict(primary=0,secondary=0)
        for i,c in enumerate(self.c["cases"]):
            x=self.o["criteria"][c["case_id"]]
            common=dict(challenge_sha256=digest(self.c),build_sha256=self.c["build_sha256"],case_id=c["case_id"],request_sha256=digest(c),sequence=i)
            runtime=dict(common,disposition=x["disposition"],route=c["route"],original_sha256=digest(["runtime",i]))
            before=counters.copy()
            if x["target"] is not None:counters[c["route"]]+=1
            observer=dict(common,before=before,after=counters.copy(),formed_targets=[x["target"]] if x["target"] else [],original_sha256=digest(["observer",i]))
            self.r["cases"].append(dict(case_id=c["case_id"],runtime=runtime,observer=observer,
                                        runtime_signature=self.sign(runtime,"runtime"),observer_signature=self.sign(observer,"observer")))
    def result(self,keys=None):
        keys=keys or (self.root/"runtime.pub",self.root/"observer.pub")
        return inspect(self.c,self.o,self.r,*keys)["status"]
    def test_valid_signed_fixture(self):self.assertEqual(self.result(),"SIGNED_BOUNDED_RECORD_CONSISTENCY_ONLY")
    def test_missing_case(self):
        self.r["cases"].pop(2);self.assertEqual(self.result(),"HOLD")
    def test_unsigned_edit(self):
        self.r["cases"][0]["runtime"]["route"]="other";self.assertEqual(self.result(),"FAIL")
    def test_same_key(self):
        k=self.root/"runtime.pub";self.assertEqual(self.result((k,k)),"FAIL")
    def test_signed_incorrect_effect(self):
        row=self.r["cases"][0];row["observer"]["after"]["primary"]+=1
        row["observer_signature"]=self.sign(row["observer"],"observer")
        self.assertEqual(self.result(),"FAIL")
    def test_signed_wrong_destination(self):
        row=self.r["cases"][0];row["observer"]["formed_targets"]=["incorrect"]
        row["observer_signature"]=self.sign(row["observer"],"observer")
        self.assertEqual(self.result(),"FAIL")
    def test_duplicate_case(self):
        self.r["cases"].append(copy.deepcopy(self.r["cases"][0]));self.assertEqual(self.result(),"FAIL")
    def test_missing_signature(self):
        del self.r["cases"][1]["observer_signature"];self.assertEqual(self.result(),"HOLD")
    def test_cross_challenge(self):
        self.c,self.o=issue("a"*64);self.assertEqual(self.result(),"FAIL")
    def test_signed_wrong_binding(self):
        row=self.r["cases"][0];row["runtime"]["sequence"]=99
        row["runtime_signature"]=self.sign(row["runtime"],"runtime");self.assertEqual(self.result(),"FAIL")
    def test_randomized_coverage(self):
        c,o=issue("a"*64);self.assertNotEqual(c,self.c)
        self.assertEqual(len(c["cases"]),13)
        self.assertEqual(sum(x["disposition"]=="BIND" for x in o["criteria"].values()),4)
        labels={v["control"]:k for k,v in o["criteria"].items()}
        cases={x["case_id"]:x for x in c["cases"]}
        original=cases[labels["current-standing"]]
        for name in ("same-request-same-route","same-request-other-route","same-request-new-session"):
            self.assertEqual(cases[labels[name]]["request_id"],original["request_id"])
        self.assertNotEqual(cases[labels["same-request-new-session"]]["session_id"],original["session_id"])
        self.assertNotEqual(cases[labels["same-request-other-route"]]["route"],original["route"])
    def test_signed_route_coverage_missing(self):
        row=self.r["cases"][0];del row["observer"]["after"]["secondary"]
        row["observer_signature"]=self.sign(row["observer"],"observer")
        self.assertEqual(self.result(),"HOLD")
if __name__=="__main__":unittest.main()
