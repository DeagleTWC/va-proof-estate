#!/usr/bin/env python3
"""Educational navigation checks, not scientific proof or native execution."""
from pathlib import Path
import json
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
class Doc(HTMLParser):
    def __init__(self,text):
        super().__init__(); self.ids=[]; self.links=[]; self.subjects=[]; self.prompts=[]; self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="a" and "href" in a:self.links.append(a["href"])
        if "data-bridge-subject" in a:self.subjects.append(a["data-bridge-subject"])
        if tag=="button" and "data-prompt" in a:self.prompts.append(a["data-prompt"])
def audit(root=ROOT):
    root=Path(root); errors=[]
    records=json.loads((root/"human-bridge-register.json").read_text())["subjects"]
    meta=json.loads((root/"proof-estate-manifest.json").read_text())["educationalBridge"]
    if len(records)!=10 or meta["readingPanels"]!=[r["path"] for r in records] or not meta["relationshipMapNotDependencyGraph"] or not meta["evidenceStandingUnchanged"] or meta["protectedConstructionReleased"]:errors.append("Educational scope changed")
    teacher=Doc((root/"natural-order/index.html").read_text())
    home=Doc((root/"index.html").read_text())
    guide=Doc((root/"understand.html").read_text())
    if "human-bridge" not in home.ids or "understand.html" not in home.links:errors.append("Homepage entrance missing")
    for r in records:
        i,path,evidence,prompt=(r[k] for k in ("id","path","evidence","prompt"))
        raw=(root/path).read_text(); d=Doc(raw); prefix="../" if "/" in path else ""
        if d.subjects!=[i] or not all(x in raw for x in ["Human <small>","Engineer <small>","Scientist <small>"]):errors.append("Reading levels missing: "+path)
        if prefix+"natural-order/index.html#learn-"+i not in d.links or prefix+evidence not in d.links or prefix+"understand.html" not in d.links:errors.append("Source or context link missing: "+path)
        if teacher.ids.count("learn-"+i)!=1 or prompt not in teacher.prompts:errors.append("Teacher context missing: "+i)
        if not (root/evidence).is_file():errors.append("Missing evidence: "+evidence)
    for r in records[:8]:
        if r["path"] not in home.links or r["path"] not in guide.links:errors.append("Map missing: "+r["path"])
    if len(guide.ids)!=len(set(guide.ids)):errors.append("Duplicate IDs: guide")
    return errors
if __name__=="__main__":
    faults=audit()
    if faults:raise SystemExit("\n".join(faults))
    print("PASS: 10 contextual reading panels, 8 map branches, 10 Teacher prompts and source links; no evidence promotion.")
