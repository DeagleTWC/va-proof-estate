# Direct invocation of archived test functions; not pytest harness.
import hashlib,importlib.util,inspect,json,os,sys,tempfile,traceback,zipfile
from pathlib import Path
archive=Path(sys.argv[1]).resolve()
output=Path(sys.argv[2]).resolve()
if hashlib.sha256(archive.read_bytes()).hexdigest() != "1931cf5b4910d3546b5a6332efbf69d3beca4bae5f25fa420d947dc5ede1faf1": raise ValueError("Exact authorized RSIF archive required")
with tempfile.TemporaryDirectory(prefix="rsif-regression-") as t:
 root=Path(t)
 with zipfile.ZipFile(archive) as z:
  for member in z.infolist():
   if not (root/member.filename).resolve().is_relative_to(root):raise ValueError("unsafe member")
  z.extractall(root)
 app=root/"RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS"/"app";sys.path.insert(0,str(app/"src"));os.chdir(app)
 results=[]
 for f in sorted((app/"tests").glob("test_*.py")):
  try:
   spec=importlib.util.spec_from_file_location(f.stem,f);mod=importlib.util.module_from_spec(spec);sys.modules[f.stem]=mod;spec.loader.exec_module(mod)
  except Exception:
   results.append({"name":f.name,"status":"IMPORT_ERROR"});traceback.print_exc();continue
  for name,fn in inspect.getmembers(mod,inspect.isfunction):
   if not name.startswith("test_") or fn.__module__!=mod.__name__:continue
   try:
    with tempfile.TemporaryDirectory() as fixture:
     sig=list(inspect.signature(fn).parameters)
     if sig==["tmp_path"]:fn(Path(fixture))
     elif not sig:fn()
     else:raise RuntimeError("unsupported fixture: "+str(sig))
    results.append({"name":f"{f.stem}.{name}","status":"PASS"})
   except BaseException:
    results.append({"name":f"{f.stem}.{name}","status":"FAIL"});traceback.print_exc()
 summary={"method":"direct invocation of unmodified archived test functions; temporary Path fixture supplied; pytest unavailable, no pytest run","count":len(results),"passed":sum(r["status"]=="PASS" for r in results),"failed":sum(r["status"]!="PASS" for r in results),"results":results}
 output.write_text(json.dumps(summary,indent=2)+"\n")
 print({k:v for k,v in summary.items() if k!="results"})
