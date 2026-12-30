"""Synthetic metadata-only regression fixtures; no physical proof or apparatus."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from physical_packet_preflight import check, REQUIRED_CARRIERS, digest

ROOT = Path(__file__).resolve().parent.parent
REGISTER = json.loads((ROOT / "kcd/KCD-PROOF-REGISTER.json").read_text())

def fixture(identifier="KCD-PH-01"):
    return {
        "schema": "DEAGLE-PHYSICAL-REVIEW-1",
        "physical_class": identifier,
        "artifact": {"id": "synthetic-metadata", "version": "1", "scope": "unit test",
                     "sha256": "a" * 64, "frozen": True},
        "release": {"custodian_approved": True, "contains_protected_construction": False,
                    "contains_confidential_customer_data": False},
        "evidence": {**{name: "fixture:" + name for name in REQUIRED_CARRIERS},
                     "domain_specific_accounting_ref": "fixture:accounting",
                     "independent_reproduction_ref": "fixture:reproduction"},
        "asserted_independent_reproduction": False,
    }

class PhysicalMetadataTests(unittest.TestCase):
    def expect(self, packet, status):
        result = check(packet)
        self.assertEqual(result["status"], status)
        self.assertEqual(result["record_sha256"], digest(packet))
        self.assertTrue(result["metadata_only"])
        for name in ("native_VA_proof_established", "physical_outcome_verified",
                     "independent_reproduction_verified"):
            self.assertIs(result[name], False)
        return result

    def test_register_ids_and_exact_titles(self):
        for claim in REGISTER["claims"]:
            with self.subTest(identifier=claim["id"]):
                result=self.expect(fixture(claim["id"]), "METADATA_PRESENT_UNVERIFIED")
                self.assertEqual(result["physical_class"], claim["id"])
                self.assertEqual(result["class_name"], claim["title"])

    def test_legacy_ids_preserved(self):
        titles = ["Protected interior and exterior relations", "Independent actuator termination",
                  "Acoustic and vibration propagation", "Thermal and composite burden"]
        for i, title in enumerate(titles, 1):
            identifier=f"PH-{i:02}"
            with self.subTest(identifier=identifier):
                r=self.expect(fixture(identifier), "METADATA_PRESENT_UNVERIFIED")
                self.assertEqual(r["physical_class"],identifier)
                self.assertEqual(r["class_name"],title)

    def test_malformed_json_identifier_types(self):
        for v in ([], ["PH-01"], {}, {"id":"KCD-PH-01"}, 1, 1.2, True, False, None):
            with self.subTest(value=v):
                r=self.expect(fixture(v),"METADATA_INCOMPLETE")
                self.assertIsNone(r["physical_class"])
                self.assertIsNone(r["class_name"])

    def test_unknown_id(self):
        for v in ("KCD-PH-05","PH-00","", " KCD-PH-01 "):
            with self.subTest(value=v):
                self.expect(fixture(v),"METADATA_INCOMPLETE")

    def test_missing_id(self):
        p=fixture(); del p["physical_class"]
        self.expect(p,"METADATA_INCOMPLETE")

    def test_unverified_references_remain_unverified(self):
        self.expect(fixture(), "METADATA_PRESENT_UNVERIFIED")

    def test_reused_references_remain_unverified(self):
        p=fixture(); p["evidence"]={k:"fixture:shared" for k in p["evidence"]}
        self.expect(p, "METADATA_PRESENT_UNVERIFIED")

    def test_missing_calibration(self):
        p=fixture(); del p["evidence"]["calibration_ref"]
        self.expect(p, "METADATA_INCOMPLETE")

    def test_release_approval_required(self):
        p=fixture(); del p["release"]["custodian_approved"]
        self.expect(p, "WITHHOLD_PUBLICATION")

    def test_protected_construction_blocked(self):
        p=fixture(); p["release"]["contains_protected_construction"]=True
        self.expect(p, "WITHHOLD_PUBLICATION")

    def test_confidential_data_blocked(self):
        p=fixture(); p["release"]["contains_confidential_customer_data"]=True
        self.expect(p, "WITHHOLD_PUBLICATION")

    def test_bad_artifact_hash(self):
        p=fixture(); p["artifact"]["sha256"]="invalid"
        self.expect(p, "METADATA_INCOMPLETE")

    def test_unfrozen_artifact(self):
        p=fixture(); p["artifact"]["frozen"]=False
        self.expect(p, "METADATA_INCOMPLETE")

    def test_accounting_required_both_families(self):
        for identifier in ("PH-03","PH-04","KCD-PH-03","KCD-PH-04"):
            with self.subTest(identifier=identifier):
                p=fixture(identifier); del p["evidence"]["domain_specific_accounting_ref"]
                self.expect(p,"METADATA_INCOMPLETE")

    def test_asserted_reproduction_missing_reference(self):
        p=fixture(); p["asserted_independent_reproduction"]=True
        del p["evidence"]["independent_reproduction_ref"]
        self.expect(p,"METADATA_INCOMPLETE")

    def test_asserted_reproduction_ref_is_not_verification(self):
        p=fixture(); p["asserted_independent_reproduction"]=True
        self.expect(p,"METADATA_PRESENT_UNVERIFIED")

    def test_blank_packet_blocked(self):
        p=json.loads((ROOT/"examiner/physical_packet_blank.json").read_text())
        self.assertGreater(len(self.expect(p,"WITHHOLD_PUBLICATION")["issues"]),5)

    def test_malformed_id_cli_emits_json_and_nonzero(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"packet.json";path.write_text(json.dumps(fixture(["KCD-PH-01"])))
            proc=subprocess.run([sys.executable,str(ROOT/"examiner/physical_packet_preflight.py"),str(path)],
                                text=True,capture_output=True)
            self.assertEqual(proc.returncode,1)
            self.assertEqual(json.loads(proc.stdout)["status"],"METADATA_INCOMPLETE")
            self.assertEqual(proc.stderr,"")

    def test_release_block_overrides_malformed_identifier(self):
        p=fixture([]);p["release"]["custodian_approved"]=False
        self.expect(p,"WITHHOLD_PUBLICATION")

if __name__=="__main__":
    unittest.main(verbosity=2)
