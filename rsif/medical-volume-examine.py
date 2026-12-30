#!/usr/bin/env python3
"""RSIF-MED-002: bounded synthetic volume research, never clinical use.
Requires Python 3.11+, numpy, Pillow, jsonschema, and exact owner-authorized
RSIF archive. Optional pydicom checks synthetic pixel/geometry serialization.
The volumetric adapter invokes the unchanged 2D reference carrier on every
axial slice; it is NOT a native 3D resolver or diagnostic system.
"""
import argparse, concurrent.futures, hashlib, json, os, platform, subprocess, sys, tempfile, zipfile
from pathlib import Path
from collections import Counter
from importlib.metadata import version
import numpy as np
from PIL import Image

ARCHIVE = "1931cf5b4910d3546b5a6332efbf69d3beca4bae5f25fa420d947dc5ede1faf1"
BASELINE = "99985384321cb6b17d21794d7a626384b881a4dbe0dae50f5a0876d2ac039cd3"
ORIGINAL = "2c8608fb696af4e2ac324df9a25d40976a864044a10470fcad1feee02af48fdb"
SHAPE = (12,40,40)  # z,y,x
CASES = ("structured","noise","stripe","shuffled_null")
NULL_COUNT = 50
THRESHOLD = 128
REGULAR = ("metric_results.json","control_results.json","null_values.json","standing_record.json","dual_path_verification.json")

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def digest(a): return hashlib.sha256(np.ascontiguousarray(a).tobytes()).hexdigest()
def read(p): return json.loads(Path(p).read_text())
def write(p,obj): Path(p).write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
def require(condition,message):
    if not condition: raise RuntimeError(message)
def files(run):
    return {str(p.relative_to(run)):sha(p) for f in ("witnesses","library/witnesses") for p in sorted((run/f).glob("*.png"))}
def authenticate_baseline(report,runs):
    require(sha(report)==BASELINE,"baseline report digest mismatch")
    j=read(report)
    expected={folder+"/"+w["file"]:w["sha256"] for field,folder in (("witnesses","witnesses"),("library_witnesses","library/witnesses")) for w in j[field]}
    require(len(expected)==27,"baseline witness inventory invalid")
    for run in runs:
        require(files(run)==expected,"baseline witness divergence")
        require(read(run/"control_results.json")==j["controls"],"baseline controls diverged")
        require(read(run/"standing_record.json")==j["runs"][0]["standing"],"baseline standing diverged")
        require(read(run/"dual_path_verification.json")==j["dual_path"],"baseline dual path diverged")
        a=read(run/"self_audit.json")
        require(a["passed"] and len(a["findings"])==19,"baseline audit diverged")
    for k in REGULAR:
        require(read(runs[0]/k)==read(runs[1]/k),"baseline repeat divergence: "+k)
    return {"published_report_sha256":BASELINE,"runs_checked":2,"witnesses_per_run":27,"unique_witness_digests":len(set(expected.values())),"controls_standing_dual_path_match":True,"metrics_and_null_arrays_match_between_runs":True}

def make_cases():
    z,y,x=np.indices(SHAPE)
    mask=(((z-5.5)/4.5)**2+((y-17)/10)**2+((x-22)/8)**2)<=1
    rng=np.random.default_rng(20261230)
    base=(600+3*y+2*x+7*z+mask*2400).astype(np.uint16)
    noisy=np.clip(base.astype(np.int32)+rng.integers(-420,421,size=SHAPE),0,4095).astype(np.uint16)
    stripe=np.clip(base.astype(np.int32)+((x>=4)&(x<=6))*2200,0,4095).astype(np.uint16)
    shuffled=base.ravel().copy(); rng.shuffle(shuffled); shuffled=shuffled.reshape(SHAPE)
    return {c:(a,mask if c!="shuffled_null" else np.zeros(SHAPE,dtype=bool)) for c,a in zip(CASES,(base,noisy,stripe,shuffled))}

def quantize(a): return ((a.astype(np.uint32)*255+2047)//4095).astype(np.uint8)
def metrics(pred,truth):
    tp=int(np.count_nonzero(pred&truth)); fp=int(np.count_nonzero(pred&~truth))
    tn=int(np.count_nonzero(~pred&~truth)); fn=int(np.count_nonzero(~pred&truth))
    return dict(tp=tp,fp=fp,tn=tn,fn=fn,dice=2*tp/(2*tp+fp+fn) if (tp+fn)>0 else None,
                false_positive_fraction=fp/(fp+tn) if fp+tn else None,
                sensitivity=tp/(tp+fn) if tp+fn else None)

def dicom_check(a,out):
    try:
        import pydicom
        from pydicom.dataset import FileDataset,FileMetaDataset
        from pydicom.uid import ExplicitVRLittleEndian, SecondaryCaptureImageStorage
    except ImportError:
        return {"status":"NOT_RUN","reason":"pydicom missing"}
    # Secondary Capture serialization fixtures only; modality tags do not
    # imply acquisition, clinical DICOM IOD conformance, or modality physics.
    result={}
    for m,modality in enumerate(("CT","MR","PT"),1):
        slices=[]
        for z in range(a.shape[0]):
            uid=f"1.2.826.0.1.3680043.10.987.{m}.{z+1}"
            meta=FileMetaDataset()
            meta.MediaStorageSOPClassUID=SecondaryCaptureImageStorage
            meta.MediaStorageSOPInstanceUID=uid
            meta.TransferSyntaxUID=ExplicitVRLittleEndian
            ds=FileDataset(None,{},file_meta=meta,preamble=b"\0"*128)
            ds.SOPClassUID=SecondaryCaptureImageStorage;ds.SOPInstanceUID=uid
            ds.Modality=modality;ds.Rows=a.shape[1];ds.Columns=a.shape[2]
            ds.SamplesPerPixel=1;ds.PhotometricInterpretation="MONOCHROME2"
            ds.BitsAllocated=16;ds.BitsStored=12;ds.HighBit=11;ds.PixelRepresentation=0
            ds.PixelSpacing=["0.8","0.8"];ds.SliceThickness="2.5"
            ds.ImageOrientationPatient=["1","0","0","0","1","0"]
            ds.ImagePositionPatient=["0","0",str(z*2.5)]
            ds.InstanceNumber=z+1
            ds.PixelData=a[z].astype("<u2").tobytes()
            p=out/f"fixture-{modality}-{z:02}.dcm";ds.save_as(p,enforce_file_format=True)
            slices.append(p)
        restored=[];positions=[]
        for p in reversed(slices):
            d=pydicom.dcmread(p)
            require(list(map(float,d.PixelSpacing))==[0.8,0.8] and list(map(float,d.ImageOrientationPatient))==[1,0,0,0,1,0],"geometry mismatch")
            positions.append(float(d.ImagePositionPatient[2]));restored.append(d.pixel_array)
        arr=np.stack([restored[i] for i in np.argsort(positions)])
        require(np.array_equal(arr,a),"DICOM roundtrip mismatch")
        require(sorted(positions)==[z*2.5 for z in range(a.shape[0])],"slice position mismatch")
        result[modality]={"slices":len(slices),"exact_voxels":int(a.size),"geometry_match":True}
    return {"status":"PASS","library":pydicom.__version__,"fixtures":result,
            "scope":"synthetic Secondary Capture pixel and geometry serialization only; not clinical DICOM compatibility"}

def run_one(app,out,case,z,input_path,repetition):
    target=out/f"r{repetition}"/case/f"z{z:02}"
    env=dict(os.environ,PYTHONPATH=str(app/"src"),OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
    cmd=[sys.executable,"-m","rsif.cli","run-full",str(input_path),"--source-id",f"MED002-{case}-{z:02}","--null-count",str(NULL_COUNT),"--alpha","0.05","--out",str(target)]
    p=subprocess.run(cmd,cwd=app,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if p.returncode: raise RuntimeError(f"{case}/{z}/r{repetition}: "+p.stdout[-2000:])
    require(read(target/"self_audit.json")["passed"],"internal audit failed")
    s=read(target/"source_manifest.json")
    require(s["sha256"]==sha(input_path) and (s["width_pixels"],s["height_pixels"])==(40,40),"source binding failed")
    return target

def carrier_versions(app):
    env=dict(os.environ,PYTHONPATH=str(app/"src"),OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",MKL_NUM_THREADS="1")
    cmd=[sys.executable,"-c","import json,platform; from importlib.metadata import version; print(json.dumps({k:version(k) for k in ('numpy','Pillow','jsonschema')} | {'python':platform.python_version()}))"]
    return json.loads(subprocess.check_output(cmd,cwd=app,env=env,text=True))

def compare_reference(reference, observed):
    """Compare published slice outcomes, not per-execution receipt identity."""
    for key in ("carrier","protocol"):
        require(reference[key]==observed[key],"reference divergence: "+key)
    for case in CASES:
        a,b=reference["cases"][case],observed["cases"][case]
        for key in a:
            if key=="slices_records":
                require(len(a[key])==len(b[key]),"reference slice count mismatch")
                for x,y in zip(a[key],b[key]):
                    require({k:v for k,v in x.items() if k!="receipt_digests"}=={k:v for k,v in y.items() if k!="receipt_digests"},"reference slice divergence")
            else: require(a[key]==b[key],"reference case divergence: "+case+"/"+key)
    return True

def execute(args):
    require(sha(args.archive)==ARCHIVE,"exact authorized archive required")
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
    baseline=None
    if args.baseline_report:
        require(args.baseline_runs is not None,"two baseline run directories required")
        baseline=authenticate_baseline(args.baseline_report,args.baseline_runs)
        # Negative checks: corrupt witness expectation or missing input must be refused.
        try: authenticate_baseline(args.baseline_report,[args.baseline_runs[0],out])
        except RuntimeError: baseline["missing_witness_inventory_refused"]=True
        else: raise RuntimeError("missing inventory accepted")
    original=None
    if args.original:
        require(sha(args.original)==ORIGINAL,"original volume mismatch")
        a=np.load(args.original,allow_pickle=False)
        require(a.shape==(128,128,64) and np.isfinite(a).all(),"original volume invalid")
        p=out/"original-exact.npy";np.save(p,a,allow_pickle=False)
        loaded=np.load(p,allow_pickle=False)
        require(digest(a)==digest(loaded) and a.dtype==loaded.dtype,"original lossless roundtrip failed")
        original={"sha256":ORIGINAL,"shape":list(a.shape),"dtype":str(a.dtype),"exact_voxels":int(a.size),"all_slices_preserved":True,"scope":"lossless numerical custody only, not RSIF volumetric inference"}
    cases=make_cases();inputs=out/"inputs";inputs.mkdir(); jobs=[]
    assessments={}
    for case,(a,truth) in cases.items():
        p=inputs/case;p.mkdir()
        np.save(p/"source.npy",a,allow_pickle=False);np.save(p/"truth.npy",truth,allow_pickle=False)
        require(np.array_equal(np.load(p/"source.npy",allow_pickle=False),a),"native integer loss")
        q=quantize(a)
        restored=np.rint(q.astype(np.float64)*4095/255).astype(np.uint16)
        maxerr=int(np.max(np.abs(a.astype(np.int32)-restored.astype(np.int32))))
        require(maxerr<=8,"quantization exceeded bound")
        for z in range(SHAPE[0]):
            ip=p/f"z{z:02}.png";Image.fromarray(q[z]).save(ip)
            require(np.array_equal(np.asarray(Image.open(ip)),q[z]),"PNG pixels changed")
            for r in (1,2):jobs.append((case,z,ip,r))
        assessments[case]={"source_raw_sha256":digest(a),"truth_raw_sha256":digest(truth),"source_voxels":int(a.size),"truth_voxels":int(truth.sum()),"native_precision_retained":True,"max_8bit_projection_error_source_levels":maxerr,"intensity_baseline":metrics(q>=THRESHOLD,truth)}
    dcm=out/"dicom";dcm.mkdir()
    dicom=dicom_check(cases["structured"][0],dcm)
    with tempfile.TemporaryDirectory(prefix="rsif-med002-") as tmp:
        root=Path(tmp)
        with zipfile.ZipFile(args.archive) as z:
            for member in z.infolist():
                require((root/member.filename).resolve().is_relative_to(root),"unsafe archive path")
            z.extractall(root)
        app=root/"RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS"/"app"
        carrier_env=carrier_versions(app)
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            fs=[pool.submit(run_one,app,out,*job) for job in jobs]
            for i,f in enumerate(concurrent.futures.as_completed(fs),1):
                f.result()
                if i%12==0: print(f"{i}/{len(jobs)} slice executions complete",flush=True)
    for case,(_,truth) in cases.items():
        records=[];score=[];standings=Counter();sep=0;match=0
        for z in range(SHAPE[0]):
            a=out/"r1"/case/f"z{z:02}";b=out/"r2"/case/f"z{z:02}"
            x,y=files(a),files(b)
            require(len(x)==27 and x==y,"witness replay mismatch")
            for k in REGULAR:require(read(a/k)==read(b/k),"replay mismatch: "+k)
            require(read(a/"dual_path_verification.json")["passed"],"dual path failure")
            c=read(a/"control_results.json");s=read(a/"standing_record.json")
            standings[s["principal"]]+=1;sep+=int(c["separated"]);match+=len(x)
            score.append(np.asarray(Image.open(a/"witnesses/WIT-COMMON_FIELD.png").convert("L")))
            records.append({"z":z,"input_png_sha256":sha(inputs/case/f"z{z:02}.png"),"witness_sha256":x,"controls":c,"standing":s,
                            "receipt_digests":[(r/"receipt.sha256").read_text().strip().split()[0] for r in (a,b)]})
        score=np.stack(score)
        np.save(out/f"{case}-common-field.npy",score,allow_pickle=False)
        assessments[case].update({"slices":len(records),"matching_witness_files":match,"null_separated_slices":sep,"standing_counts":dict(standings),"common_field_fixed_threshold":metrics(score>=THRESHOLD,truth),"slices_records":records})
    j={"schema":"VA-RSIF-MED-EXAM-2","examination":"RSIF-MED-002","carrier":{"release":"RSIF v2.9.0","archive_sha256":ARCHIVE,"modified":False,"native_NEW_K_authenticated":False},
       "environment":{"python":platform.python_version(),"numpy":np.__version__,"pillow":version("Pillow"),"jsonschema":version("jsonschema")},
       "carrier_environment":carrier_env,
       "protocol":{"shape_zyx":list(SHAPE),"seed":20261230,"cases":list(CASES),"slice_count":SHAPE[0],"repetitions":2,"null_count_cli":NULL_COUNT,"alpha_per_slice":0.05,"fixed_threshold_8bit":THRESHOLD,
                   "comparison":"thresholded common-field witness versus thresholded input intensity, exploratory proxy only; no threshold fitting; per-slice p-values unadjusted, no volume-level discovery claim"},
       "prior_baseline":baseline,"original_volume_custody":original,"dicom_serialization":dicom,"cases":assessments,
       "scope":{"clinical_data":False,"clinical_efficacy":False,"independent_reproduction":False,"native_3d_resolution":False,"production_approval":False,"full_prior_regression_rerun":False}}
    if args.verify_reference:
        require(compare_reference(read(args.verify_reference),j),"reference mismatch")
        j["published_reference_matched"]=True
    write(out/"RSIF-MED-002.json",j)
    print("Completed",len(jobs),"actual reference slice runs; public-safe results:",out/"RSIF-MED-002.json",flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--workers",type=int,default=4);p.add_argument("--baseline-report",type=Path)
    p.add_argument("--baseline-runs",nargs=2,type=Path);p.add_argument("--original",type=Path)
    p.add_argument("--verify-reference",type=Path,help="Published RSIF-MED-002.json to compare, excluding run-specific receipt digests")
    execute(p.parse_args())
