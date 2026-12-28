"""VA-DX-001 source qualification: public runner, private authorized artifact.

This executes only the pinned private NEW K source archive's existing tests.
It is not an identity adapter, custody decision engine, or deployment command.
"""
import argparse
import hashlib
import json
import os
import platform
import re
import stat
import subprocess
import sys
import tempfile
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from benchmark import canonical, digest

PIN = "0f5501db9404c07e022ef1917a5a888c48b80cf612cf77b3cf1990771193a7a1"
ROOT = "VERITA_NATIVE_NEW_K_ONLY_v0_6"
SUITES = (("verifier", "test_benchmark.py", 11),
          ("observer", "test_observer.py", 10),
          ("transport", "test_handoff.py", 6),
          ("qualification", "test_native_qualification.py", 6))
HERE = Path(__file__).resolve().parent

def sha(data):
    return hashlib.sha256(data).hexdigest()

def checked_bytes(path):
    # Read once: the exact bytes verified are the bytes extracted.
    data = Path(path).read_bytes()
    if sha(data) != PIN:
        raise ValueError("unrecognized or modified native archive")
    return data

def extract(data, destination):
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        members = archive.infolist()
        seen = set()
        for item in members:
            p = PurePosixPath(item.filename)
            mode = item.external_attr >> 16
            if (p.is_absolute() or ".." in p.parts or not p.parts
                    or p.parts[0] != ROOT or "\\" in item.filename
                    or p in seen or stat.S_ISLNK(mode)):
                raise ValueError("unsafe or duplicate archive member")
            seen.add(p)
        if archive.testzip() is not None:
            raise ValueError("archive integrity failure")
        archive.extractall(destination)
    return Path(destination) / ROOT

def tree_digest(root):
    # Hash paths and exact file bytes, not modification times.
    entries = [[p.relative_to(root).as_posix(), sha(p.read_bytes())]
               for p in sorted(root.rglob("*")) if p.is_file()]
    return digest(entries)

def run_suite(command, cwd, expected, evidence, name):
    start = time.monotonic_ns()
    try:
        env = {"PATH": os.defpath, "PYTHONDONTWRITEBYTECODE": "1",
               "PYTHONNOUSERSITE": "1", "LC_ALL": "C.UTF-8",
               "HOME": str(evidence)}
        result = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                                timeout=60, check=False)
        raw = result.stdout + result.stderr
        matches = re.findall(rb"^Ran (\d+) tests? in ", raw, re.M)
        count = int(matches[-1]) if matches else None
        passed = result.returncode == 0 and count == expected and bool(re.search(rb"^OK\s*$", raw, re.M))
        status = "PASS" if passed else "FAIL"
        code = result.returncode
    except subprocess.TimeoutExpired as error:
        raw = (error.stdout or b"") + (error.stderr or b"")
        count, status, code = None, "HOLD_TIMEOUT", None
    elapsed = time.monotonic_ns() - start
    # Exact test output is private by default: failed tests can expose source.
    (evidence / (name + ".txt")).write_bytes(raw)
    return {"name": name, "expected_tests": expected, "executed_tests": count,
            "status": status, "exit_code": code, "elapsed_ns": elapsed,
            "transcript_sha256": sha(raw)}

def qualify(archive, output, repeats=3):
    if not 1 <= repeats <= 5:
        raise ValueError("repeats must be between 1 and 5")
    data = checked_bytes(archive)
    output = Path(output).resolve()
    output.mkdir(mode=0o700, exist_ok=False)
    with tempfile.TemporaryDirectory() as temp:
        tests = []
        # Verify the original byte-identity gate with actual changed bytes.
        mutated = Path(temp) / "modified.zip"
        modified = bytearray(data)
        modified[-1] ^= 1
        mutated.write_bytes(modified)
        try:
            checked_bytes(mutated)
            tamper = "FAIL"
        except ValueError:
            tamper = "PASS"
        for i in range(repeats):
            fresh = Path(temp) / ("run-" + str(i+1))
            fresh.mkdir()
            root = extract(data, fresh)
            before = tree_digest(root)
            run = run_suite([sys.executable, "-B", "-m", "unittest",
                             "discover", "-s", "tests", "-q"], root, 71,
                            output, "native-" + str(i+1))
            after = tree_digest(root)
            run.update(source_tree_sha256=before, source_tree_unchanged=before==after)
            if before != after:
                run["status"] = "FAIL"
            tests.append(run)
        instruments = [
            run_suite([sys.executable, "-B", str(HERE/file)], HERE, count,
                      output, name) for name,file,count in SUITES]
    native_pass = (tamper == "PASS" and all(t["status"] == "PASS" for t in tests)
                   and len({t["source_tree_sha256"] for t in tests}) == 1)
    instrument_pass = all(t["status"] == "PASS" for t in instruments)
    # The recovered mathematical artifact has no authenticated digital
    # identity-to-consequence seam. No implicit mapping or guessed decisions.
    report = {
        "schema": "VA-DX-001/native-source-qualification/1",
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "machine": platform.machine(),
        "archive_sha256": PIN, "archive_bytes": len(data),
        "modified_archive_rejection": tamper,
        "native_source": {"status": "PASS" if native_pass else "FAIL",
                          "scope": "original finite mathematical carrier suite",
                          "runs": tests},
        "examiner_instruments": {"status": "PASS" if instrument_pass else "FAIL",
                                 "runs": instruments},
        "identity_formation": {"status": "HOLD", "executed_cases": 0,
                               "required_cases": 10,
                               "reason": "authenticated native identity-to-effect seam not established"},
        "receiver_observation": "NOT RUN AGAINST NATIVE IDENTITY CARRIER",
        "external_independent_reproduction": "NOT ESTABLISHED",
        "deployment": "NOT AUTHORIZED BY THIS REPORT",
        "overall": "HOLD" if native_pass and instrument_pass else "FAIL",
    }
    (output / "qualification.json").write_bytes(canonical(report))
    (output / "qualification.sha256").write_text(digest(report) + "  qualification.json\n")
    return report

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--repeats", type=int, default=3)
    a = p.parse_args()
    try:
        report = qualify(a.archive, a.out, a.repeats)
    except (ValueError, OSError, zipfile.BadZipFile) as error:
        p.exit(2, f"qualification rejected: {error}\n")
    print(json.dumps(report, indent=2))
    # Nonzero is deliberate until native identity qualification exists.
    raise SystemExit(1)
