"""RSIF-MED-001 public reproduction harness. Synthetic source only.
Requires the owner-authorized RSIF v2.9.0 archive and original synthetic NPY.
No resolver source is included; no clinical use or patient data.
Python 3.11+, numpy, Pillow, jsonschema.
"""
import argparse, hashlib, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path
import numpy as np
from PIL import Image

ARCHIVE = "1931cf5b4910d3546b5a6332efbf69d3beca4bae5f25fa420d947dc5ede1faf1"
SOURCE = "2c8608fb696af4e2ac324df9a25d40976a864044a10470fcad1feee02af48fdb"
SLICE = "fdd40f7793c66d5076c3916c9b852ce1c8d18e90695f06bc5f9ffdfdd2fe07fe"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--volume", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if sha(args.archive) != ARCHIVE or sha(args.volume) != SOURCE:
        parser.error("Only the exact authorized archive and archived synthetic volume are accepted.")
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=False)
    volume = np.load(args.volume, allow_pickle=False)
    assert volume.shape == (128, 128, 64) and np.isfinite(volume).all()
    s = volume[:, :, 32].astype(np.float64)
    image = np.rint((s-s.min())*255/(s.max()-s.min())).astype("uint8")
    png = out / "phantom-slice.png"
    Image.fromarray(image).save(png)
    if sha(png) != SLICE:
        raise RuntimeError("PNG bytes differ from recorded input; inspect encoder versions.")
    with tempfile.TemporaryDirectory(prefix="rsif-med-") as tmp:
        root = Path(tmp)
        with zipfile.ZipFile(args.archive) as z:
            for entry in z.infolist():
                if not (root / entry.filename).resolve().is_relative_to(root):
                    raise ValueError("Unsafe archive member")
            z.extractall(root)
        app = root / "RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS" / "app"
        env = dict(os.environ, PYTHONPATH=str(app / "src"))
        for name in ("run1", "run2"):
            target = out / name
            subprocess.run([sys.executable, "-m", "rsif.cli", "run-full", str(png),
                            "--source-id", "MED-SYN-001", "--null-count", "250", "--alpha", "0.05",
                            "--out", str(target)], cwd=app, env=env, check=True)
            subprocess.run([sys.executable, "-m", "rsif.cli", "audit-run", str(target)],
                            cwd=app, env=env, check=True)
    read = lambda path: json.loads(path.read_text())
    a,b = out/"run1",out/"run2"
    checks = {}
    for folder, count in (("witnesses",12),("library/witnesses",15)):
        files = sorted((a/folder).glob("*.png"))
        matches = sum((b/folder/x.name).is_file() and sha(x)==sha(b/folder/x.name) for x in files)
        checks[folder] = {"expected":count,"found":len(files),"matching":matches}
        assert len(files)==count==matches
    for key in ("metric_results.json","control_results.json","null_values.json","standing_record.json"):
        assert read(a/key)==read(b/key)
    for r in (a,b):
        assert read(r/"self_audit.json")["passed"]
    standing = read(a/"standing_record.json")
    controls = read(a/"control_results.json")
    assert standing["principal"]=="REPLAYABLE" and not controls["separated"]
    print(json.dumps({"witness_replay":checks,"standing":standing,"controls":controls,"clinical_use":False},indent=2))

if __name__ == "__main__":
    run()
