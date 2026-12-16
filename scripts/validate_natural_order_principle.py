#!/usr/bin/env python3
"""Editorial interpretation integrity only; no scientific or dependency proof."""
import json
from pathlib import Path
import tempfile
import shutil
import unittest

ROOT = Path(__file__).resolve().parents[1]
REGISTER = "publications/natural-order/DISCOVERY-AND-NATURAL-ORDER-REGISTER.json"
PAGE = "natural-order-principle.html"
CONTRACT = "publications/natural-order/NATURAL-ORDER-MACHINE-SEMANTIC-CONTRACT.json"
TITLE = "The Order of Discovery Is Not the Natural Order"
SHORT = "Discovery reveals order. It does not create it."
RULE = "Do not infer foundational relationships or engineering dependencies from discovery chronology, publication numbering, presentation order, or an explanatory sequence. Do not infer discovery chronology from a dependency graph. Refer to the applicable original controlling source."
PAGES = ["index.html","foundation.html","the-shift.html","mathematics.html","natural-order/index.html","end-to-end.html","research-publication.html","source-reading.html","reviewer-route.html","research-directory.html","partner-review.html","discover.html"]

def validate(root):
    errors = []
    def require(ok, message):
        if not ok:
            errors.append(message)
    def read(path):
        return (root / path).read_text(encoding="utf-8")
    try:
        reg = json.loads(read(REGISTER))
        contract = json.loads(read(CONTRACT))
        manifest = json.loads(read("proof-estate-manifest.json"))
        require(reg["statement"]["title"] == TITLE and reg["statement"]["paragraphs"] == ["The sequence in which humanity discovers, formalizes and expresses a governing relationship does not determine its foundational order.","Historical records preserve the order of discovery. The Natural Order establishes the governing relationships themselves.","Discovery reveals order. It does not create it."] and reg["statement"]["author"] == "Terry Allen Snyder", "Canonical statement drift")
        require(reg["recognition"]["short"] == SHORT and reg["governing_rule"] == RULE, "Interpretation drift")
        require(set(reg["interpretation"]) == {"discovery_chronology", "foundational_relationship", "engineering_dependency"}, "Three distinct orders required")
        require(reg["dependency_confirmation"]["confirmed_new_edges"] == [] and reg["dependency_confirmation"]["existing_lineage_preserved"] is True and "SOURCE CONFIRMATION REQUIRED" in reg["dependency_confirmation"]["status"], "Unconfirmed dependency promotion")
        require(all(reg[key] is True for key in ("original_records_unchanged", "evidence_standing_unchanged", "native_engineering_unchanged")), "Custody ceiling changed")
        require(contract["lineage"] == ["True Zero","Elements Basin","Universal Resolving Kernel","Lawful Continuation","Consequence Custody","Proof Surface","The Shift"], "Existing lineage sequence changed")
        require(contract["lineage_interpretation"]["authority"] == REGISTER and contract["lineage_interpretation"]["rule"] == RULE, "Machine reference mismatch")
        require(manifest["naturalOrderFoundationalPrinciple"]["register"] == REGISTER, "Manifest reference missing")
        require(reg["reference_page"] == PAGE, "Wrong public reference page")
        require([x["path"] for x in reg["reference_points"]] == PAGES, "Missing reference point")
        page = read(PAGE)
        for line in [TITLE, *reg["statement"]["paragraphs"], RULE, REGISTER]:
            require(line in page, "Public canonical text missing: " + line)
        for item in reg["reference_points"]:
            p = item["path"]
            html = read(p)
            link = ('../' if p.startswith('natural-order/') else '') + PAGE
            require('class="va-principle-footer"' in html and 'href="' + link + '"' in html and SHORT in html, "Missing public footer reference: " + p)
            if item["placement"] != "public navigation":
                require('class="va-natural-principle"' in html, "Missing editorial placement: " + p)
        require(TITLE in read("foundation.html"), "Complete foundation statement absent")
        require("SOURCE CONFIRMATION REQUIRED" in read(REGISTER), "Dependency review boundary missing")
    except (OSError, KeyError, ValueError, TypeError) as exc:
        errors.append("Unreadable lineage reference: " + str(exc))
    return errors

class Controls(unittest.TestCase):
    def test_actual(self):
        self.assertEqual(validate(ROOT), [])
    def test_rejects_forged_dependency_and_missing_reference(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for p in [REGISTER, PAGE, CONTRACT, "proof-estate-manifest.json", *PAGES]:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / p, root / p)
            reg = json.loads((root / REGISTER).read_text(encoding="utf-8"))
            reg["dependency_confirmation"]["confirmed_new_edges"] = [{"from":"unconfirmed","to":"unconfirmed"}]
            (root / REGISTER).write_text(json.dumps(reg), encoding="utf-8")
            self.assertTrue(any("Unconfirmed dependency" in x for x in validate(root)))
            (root / "index.html").write_text("<main>missing reference</main>", encoding="utf-8")
            self.assertTrue(any("Missing public footer" in x for x in validate(root)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
