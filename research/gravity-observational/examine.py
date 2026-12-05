#!/usr/bin/env python3
"""Public numerical examiner only. No native kernel, hardware, or protected operators."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import statistics
import sys
import zipfile

VERSION = "SPARC-OBS-001-v1"
ZIP_MD5 = "e4c8b92766026770ed35e5889064e12b"
CAT_MD5 = "6181df386bfc05868a3700c196e800da"
KPC = 3.0856775814913673e19
A0 = 1.2e-10
SEED = "VA-SPARC-OBS-001-v1"
FIELDS = ["galaxy", "radius_kpc", "distance_mpc", "inclination_deg",
          "quality", "vgas_kms", "vdisk_kms", "vbul_kms", "split"]

def need(condition, message):
    if not condition:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def canonical(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, allow_nan=False)+"\n").encode()

def write_new(path, data):
    with Path(path).open("xb") as f:
        f.write(data)

def source(path, expected, limit):
    p = Path(path)
    need(p.stat().st_size <= limit, "source exceeds size limit")
    data = p.read_bytes()
    need(hashlib.md5(data).hexdigest() == expected, "published source checksum mismatch: "+p.name)
    return data

def finite(*values):
    return all(math.isfinite(v) for v in values)

def catalog(raw):
    result = {}
    for line in raw.decode("ascii").splitlines():
        # SPARC Table 1 contains 18 data fields followed by references.
        # The archived copy may not preserve fixed-width spacing.
        fields = line.split()
        if len(fields) != 19:
            continue
        try:
            name = fields[0]
            hubble_type = int(fields[1])
            distance = float(fields[2])
            inc = float(fields[5])
            q = int(fields[17])
            numeric = list(map(float, fields[2:18]))
        except ValueError:
            continue
        need(name not in result and finite(*numeric) and 0 <= hubble_type <= 11 and
             distance > 0 and 0 <= inc <= 90 and q in (1,2,3), "invalid catalog record")
        result[name] = (distance, inc, q)
    need(len(result) == 175, "expected 175 distinct catalog galaxies")
    return result

def split(name):
    return "holdout" if int(digest((SEED+":"+name).encode())[:8],16)%5 == 0 else "development"

def rowkey(name, radius):
    return (name, format(radius, ".12g"))

def read_rows(zraw, craw):
    cat = catalog(craw)
    rows, seen, galaxies = [], set(), set()
    with zipfile.ZipFile(io.BytesIO(zraw)) as z:
        members = [x for x in z.infolist() if not x.is_dir() and
                   x.filename.endswith("_rotmod.dat")]
        need(len(members) == 175, "expected 175 mass-model files")
        need(sum(x.file_size for x in members) <= 20_000_000, "uncompressed source too large")
        for member in sorted(members, key=lambda x:x.filename):
            name = Path(member.filename).name[:-len("_rotmod.dat")]
            need(name in cat and name not in galaxies, "unknown or duplicate galaxy")
            galaxies.add(name)
            d, inc, q = cat[name]
            for line in z.read(member).decode("ascii").splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                need(len(parts) == 8, "unexpected mass-model row")
                r, obs, err, gas, disk, bul, _, _ = map(float, parts)
                need(finite(r, obs, err, gas, disk, bul) and r > 0, "invalid numeric row")
                key = rowkey(name,r)
                need(key not in seen, "duplicate galaxy/radius")
                seen.add(key)
                if q == 3 or inc < 30:
                    continue
                rows.append(dict(galaxy=name, radius_kpc=key[1], distance_mpc=d,
                    inclination_deg=inc, quality=q, vgas_kms=gas, vdisk_kms=disk,
                    vbul_kms=bul, split=split(name), vobs_kms=obs, error_kms=err))
    need(galaxies == set(cat) and rows, "incomplete data")
    return sorted(rows,key=lambda r:(r["galaxy"],float(r["radius_kpc"])))

def input_csv(rows):
    s = io.StringIO(newline="")
    writer = csv.DictWriter(s,fieldnames=FIELDS,extrasaction="ignore",lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return s.getvalue().encode()

def prepare(zip_path, catalog_path):
    z = source(zip_path, ZIP_MD5, 2_000_000)
    c = source(catalog_path, CAT_MD5, 1_000_000)
    rows = read_rows(z,c)
    inputs = input_csv(rows)
    manifest = dict(protocol=VERSION, archive_sha256=digest(z), catalog_sha256=digest(c),
                    input_sha256=digest(inputs), rows=len(rows),
                    galaxies=len({r["galaxy"] for r in rows}),
                    holdout_galaxies=len({r["galaxy"] for r in rows if r["split"]=="holdout"}),
                    split_seed=SEED, quality_cut="Q in {1,2}; inclination >= 30 deg",
                    evaluation_cut="positive observed speed and error; fractional error <= 0.10; positive baryonic squared speed",
                    stellar_mass_to_light_disk=0.5, stellar_mass_to_light_bulge=0.7,
                    rar_acceleration_m_s2=A0, status="PUBLIC_DATA_RETROSPECTIVE")
    return rows, inputs, manifest

def baseline(row):
    signed = lambda v: v*abs(v)
    b2 = signed(row["vgas_kms"])+0.5*signed(row["vdisk_kms"])+0.7*signed(row["vbul_kms"])
    if b2 <= 0:
        return None
    r = float(row["radius_kpc"])*KPC
    a = b2*1e6/r
    rar = math.sqrt(a/(-math.expm1(-math.sqrt(a/A0)))*r)/1000
    return math.sqrt(b2),rar

def predictions(raw, rows):
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8")))
    need(reader.fieldnames == ["galaxy","radius_kpc","predicted_kms"], "wrong prediction columns")
    expected = {(r["galaxy"],r["radius_kpc"]) for r in rows}
    result = {}
    for r in reader:
        need(None not in r and all(v is not None for v in r.values()), "malformed prediction")
        key = (r["galaxy"],r["radius_kpc"])
        v = float(r["predicted_kms"])
        need(key in expected and key not in result and finite(v) and v >= 0,
             "unknown, duplicate or invalid prediction")
        result[key] = v
    need(set(result) == expected,"prediction coverage must be exact; no silent omissions")
    return result

def commitment(raw, manifest, predraw):
    obj = json.loads(raw)
    need(isinstance(obj,dict) and set(obj)=={
        "protocol","input_sha256","predictions_sha256","release_build_id",
        "fit_scope","parameter_count","declaration"}, "wrong commitment schema")
    need(obj["protocol"]==VERSION and obj["input_sha256"]==manifest["input_sha256"] and
         obj["predictions_sha256"]==digest(predraw), "commitment mismatch")
    need(isinstance(obj["release_build_id"],str) and re.fullmatch(r"[A-Za-z0-9_.-]{1,100}",obj["release_build_id"]),
         "use a release-cleared opaque build ID")
    need(obj["fit_scope"] in ("none","development_galaxies_only","previously_public_data"),
         "declare fit scope")
    need(type(obj["parameter_count"]) is int and obj["parameter_count"] >= 0, "invalid parameter count")
    need(obj["declaration"]=="DECLARED_NATIVE_OUTPUT_NOT_AUTHENTICATED", "wrong declaration")
    return obj

def metrics(records, models):
    bygal = {}
    for row in records:
        bygal.setdefault(row["galaxy"], []).append(row)
    result = {}
    for m in models:
        errors = [r[m]-r["observed_kms"] for r in records]
        if not errors:
            result[m] = None
            continue
        grmse = [math.sqrt(statistics.mean((r[m]-r["observed_kms"])**2 for r in group))
                 for group in bygal.values()]
        result[m] = dict(point_rmse_kms=math.sqrt(statistics.mean(e*e for e in errors)),
                         point_mae_kms=statistics.mean(abs(e) for e in errors),
                         mean_galaxy_rmse_kms=statistics.mean(grmse),
                         median_galaxy_rmse_kms=statistics.median(grmse),
                         mean_squared_normalized_residual=statistics.mean(
                             ((r[m]-r["observed_kms"])/r["error_kms"])**2 for r in records))
    return result

def evaluate(rows, manifest, pred=None):
    result, excluded = [], {"nonpositive_observed_or_error":0,
                            "fractional_error_gt_10_percent":0,"nonpositive_baryonic_speed_squared":0}
    for row in rows:
        obs,err = row["vobs_kms"],row["error_kms"]
        if obs<=0 or err<=0:
            excluded["nonpositive_observed_or_error"]+=1
            continue
        if err/obs>0.10:
            excluded["fractional_error_gt_10_percent"]+=1
            continue
        base = baseline(row)
        if base is None:
            excluded["nonpositive_baryonic_speed_squared"]+=1
            continue
        r = dict(galaxy=row["galaxy"], radius_kpc=row["radius_kpc"],split=row["split"],
                 observed_kms=obs,error_kms=err,baryonic_newtonian_kms=base[0],published_rar_kms=base[1])
        if pred is not None:
            r["submitted_prediction_kms"]=pred[(r["galaxy"],r["radius_kpc"])]
        result.append(r)
    models = ["baryonic_newtonian_kms","published_rar_kms"]
    if pred is not None:
        models.append("submitted_prediction_kms")
    groups = {}
    for group in ("development","holdout","all"):
        subset = [r for r in result if group=="all" or r["split"]==group]
        groups[group] = dict(points=len(subset),galaxies=len({r["galaxy"] for r in subset}),
                             metrics=metrics(subset,models))
    need(groups["holdout"]["galaxies"]>0 and groups["development"]["galaxies"]>0,"empty evaluated split")
    return dict(protocol=VERSION,manifest=manifest,
                status="REFERENCE_ONLY_NATIVE_PREDICTIONS_NOT_SUPPLIED" if pred is None
                else "DECLARED_PREDICTIONS_SCORED_NOT_NATIVE_AUTHENTICATION",
                primary_metric="holdout mean galaxy RMSE (km/s; lower is better)",
                excluded=excluded,groups=groups,point_results=result,
                limitations=["Public historical outcomes are not blinded.",
                  "RAR was developed using SPARC; this reference is not a prospective independent fit.",
                  "Quoted speed errors only; distance, inclination, stellar mass-to-light and correlated systematics not marginalized.",
                  "No dark-halo fit in this edition; no universal gravity inference.",
                  "A digest is integrity evidence, not proof of chronology, author identity or native execution."])

def selftest():
    import unittest
    class Checks(unittest.TestCase):
        def sample(self):
            names = [next("G"+str(i) for i in range(100) if split("G"+str(i))==group)
                     for group in ("development","holdout")]
            return [dict(galaxy=n,radius_kpc="2",split=split(n),distance_mpc=5,
                         inclination_deg=60,quality=1,vgas_kms=-3,vdisk_kms=20,vbul_kms=0,
                         vobs_kms=30,error_kms=2) for n in names]
        def test_signed_baryons(self):
            self.assertAlmostEqual(baseline(self.sample()[0])[0],math.sqrt(191))
        def test_rar_positive(self):
            b,r=baseline(self.sample()[0])
            self.assertGreater(r,b)
        def test_galaxy_split(self):
            self.assertEqual(split("NGC3198"),split("NGC3198"))
        def test_no_observations_in_export(self):
            s=input_csv(self.sample()).decode()
            self.assertNotIn("vobs",s)
            self.assertNotIn("error_kms",s)
        def test_no_native_claim(self):
            a=evaluate(self.sample(),{})
            self.assertEqual(a["status"],"REFERENCE_ONLY_NATIVE_PREDICTIONS_NOT_SUPPLIED")
        def test_zero_error_for_exact_prediction(self):
            rows=self.sample()
            pred={(r["galaxy"],r["radius_kpc"]):30 for r in rows}
            a=evaluate(rows,{},pred)
            self.assertEqual(a["groups"]["holdout"]["metrics"]["submitted_prediction_kms"]["point_rmse_kms"],0)
        def test_incomplete_and_nonfinite_refused(self):
            rows=self.sample()
            for value in ("30","nan"):
                data=("galaxy,radius_kpc,predicted_kms\n"+rows[0]["galaxy"]+",2,"+value+"\n").encode()
                with self.assertRaises(ValueError): predictions(data,rows)
        def test_duplicate_refused(self):
            rows=self.sample()
            line=rows[0]["galaxy"]+",2,30\n"
            with self.assertRaises(ValueError):
                predictions(("galaxy,radius_kpc,predicted_kms\n"+line+line).encode(),rows)
        def test_bad_commitment_refused(self):
            with self.assertRaises(ValueError): commitment(b"{}",{},b"")
        def test_empty_score_refused(self):
            rows=self.sample()
            for r in rows: r["error_kms"]=30
            with self.assertRaises(ValueError): evaluate(rows,{})
    run=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Checks))
    return 0 if run.wasSuccessful() else 1

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("selftest")
    for command in ("prepare","evaluate"):
        a=sub.add_parser(command)
        a.add_argument("--rotmod",required=True)
        a.add_argument("--catalog",required=True)
        a.add_argument("--out",required=True,help="new output directory")
        if command=="evaluate":
            a.add_argument("--predictions")
            a.add_argument("--commitment")
    a=p.parse_args()
    if a.command=="selftest": return selftest()
    rows,inputs,manifest=prepare(a.rotmod,a.catalog)
    pred=None
    if a.command=="evaluate":
        need(bool(a.predictions)==bool(a.commitment),"predictions and commitment must be supplied together")
        if a.predictions:
            need(Path(a.predictions).stat().st_size<=2_000_000 and
                 Path(a.commitment).stat().st_size<=10_000,"submission too large")
            raw=Path(a.predictions).read_bytes()
            meta=commitment(Path(a.commitment).read_bytes(),manifest,raw)
            pred=predictions(raw,rows)
        report=evaluate(rows,manifest,pred)
        if pred is not None: report["declared_commitment"]=meta
    out=Path(a.out)
    out.mkdir(parents=True,exist_ok=False)
    write_new(out/"inputs.csv",inputs)
    write_new(out/"manifest.json",canonical(manifest))
    if a.command=="evaluate":
        data=canonical(report)
        write_new(out/"report.json",data)
        write_new(out/"report.sha256",(digest(data)+"  report.json\n").encode())
        print(report["status"])
        print(json.dumps(report["groups"]["holdout"],indent=2))
    else: print("PUBLIC_INPUTS_PREPARED_NO_NATIVE_EXECUTION")
    return 0

if __name__=="__main__":
    try: sys.exit(main())
    except (ValueError,OSError,zipfile.BadZipFile,KeyError,UnicodeError) as exc:
        print("REFUSED:",exc,file=sys.stderr)
        sys.exit(2)
