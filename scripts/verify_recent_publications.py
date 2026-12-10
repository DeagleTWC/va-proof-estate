#!/usr/bin/env python3
"""Public publication custody and exact replay. Never rewrite evidence or receipts."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RECORDS = (
    "cross-domain-resolution",
    "lawful-continuance",
    "cross-domain-contradiction",
    "basin-transfer-conservation",
    "consequence-formation-uniqueness",
    "dimensional-invariant-continuity",
    "scb-k1",
    "boundary-of-knowing",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_bytes(root, relative):
    require(isinstance(relative, str) and relative and
            not Path(relative).is_absolute() and
            ".." not in Path(relative).parts, "Unsafe path: " + str(relative))
    path = root / relative
    require(path.resolve().is_relative_to(root.resolve()) and path.is_file()
            and not path.is_symlink(), "Missing or unsafe carrier: " + relative)
    return path.read_bytes()


def read_json(root, relative):
    return json.loads(read_bytes(root, relative))


def git_blob(data):
    return hashlib.sha1(("blob %d" % len(data)).encode() + b"\0" + data).hexdigest()


def check_digest(data, expected, algorithm, label):
    actual = git_blob(data) if algorithm == "git" else hashlib.sha256(data).hexdigest()
    require(actual == expected, f"{label}: {algorithm} mismatch {actual} != {expected}")


def check_bound_files(root, manifest, required):
    entries = manifest["files"]
    require(isinstance(entries, list) and entries, "Empty file manifest")
    paths = set()
    for entry in entries:
        require(isinstance(entry, dict), "Expected hash-bound manifest entry")
        path = entry["path"]
        require(path not in paths, "Duplicate carrier: " + path)
        paths.add(path)
        check_digest(read_bytes(root, path), entry["git_blob_sha1"], "git", path)
    require(set(required) <= paths, "Required carrier missing from manifest")
    return len(paths)


def check_digital_currency(root):
    directory = "proofs/digital-currency/"
    manifest = read_json(root, directory + "PUBLIC_RELEASE_MANIFEST.json")
    require(manifest["standing"] == "HISTORICAL_SOURCE_REPORTED",
            "Digital currency evidence standing changed")
    for flag in ("new_execution", "original_test_logs_attached",
                 "independent_reproduction", "production_currency",
                 "protected_construction_disclosed", "evidence_promoted"):
        require(manifest[flag] is False, "Unexpected promotion: " + flag)
    require(manifest["historical_milestone"]["source_private"] is True,
            "Original source custody changed")
    check_bound_files(root, manifest, ["digital-currency.html",
                      directory + "HISTORICAL-TESTNET-RECORD.md"])
    for path in ("the-shift.html", manifest["navigation"]):
        require(b'href="digital-currency.html"' in read_bytes(root, path),
                "Missing digital currency navigation: " + path)


def check_global_discovery(root):
    directory = "publications/global-discovery"
    m = read_json(root, directory + "/PUBLIC_RELEASE_MANIFEST.json")
    check_bound_files(root, m, ["global-discovery.html", "global-discovery.css",
                      "global-discovery.js", directory + "/README.md"])
    require(m["languages"] == ["en", "es", "fr", "pt"], "Exhibition languages")
    for flag in ("evidence_promoted", "protected_source_disclosed",
                 "native_execution", "physical_validation"):
        require(m[flag] is False, "Exhibition scope changed: " + flag)
    exhibits = m["exhibits"]
    require(len(exhibits) == 10 and len({e["id"] for e in exhibits}) == 10,
            "Exhibition count or duplicate ID")
    page = read_bytes(root, "global-discovery.html")
    for exhibit in exhibits:
        require(('id="' + exhibit["id"] + '"').encode() in page, "Missing exhibit")
        for role in ("record_page", "proof", "receipt"):
            path = exhibit[role]
            read_bytes(root, path)
            require(('href="' + path + '"').encode() in page, "Missing evidence link")
    for path in ("index.html", "discover.html", "research-publication.html"):
        require(b'href="global-discovery.html"' in read_bytes(root, path),
                "Missing exhibition navigation: " + path)
    subprocess.run(["node", "--check", str(root / "global-discovery.js")], check=True)
    subprocess.run(["node", str(root / "global-discovery.js")], check=True, timeout=60)
    print("PASS global discovery exhibition custody, models and translations", flush=True)


def check_home(root):
    manifest = read_json(root, "proof-estate-manifest.json")
    check_digest(read_bytes(root, "index.html"), manifest["currentSiteIndexSHA256"],
                 "sha256", "current homepage")


def check_checksums(root, directory):
    relative = directory + "/SHA256SUMS"
    if not (root / relative).exists():
        return 0
    checked = set()
    for line in read_bytes(root, relative).decode("utf-8").splitlines():
        m = re.fullmatch(r"([0-9a-f]{64}) [ *](.+)", line)
        require(m is not None, "Invalid checksum line: " + relative)
        digest, name = m.groups()
        require(name not in checked, "Duplicate checksum: " + name)
        checked.add(name)
        check_digest(read_bytes(root, directory + "/" + name), digest, "sha256",
                     directory + "/" + name)
    require(bool(checked), "Empty checksum register: " + relative)
    return len(checked)


def check_record(root, name):
    directory = "research/" + name
    m = read_json(root, directory + "/PUBLIC_RELEASE_MANIFEST.json")
    verifier = directory + ("/verify.py" if name in ("scb-k1", "boundary-of-knowing")
                            else "/verify.mjs")
    receipt = directory + "/receipt.json"
    proof = directory + "/PROOF.md"
    required = (verifier, receipt, proof, directory + "/PUBLIC_SUMMARY.md")
    if name == "scb-k1":
        paths = m["files"]
        require(isinstance(paths, list) and all(isinstance(p, str) for p in paths)
                and len(paths) == len(set(paths)) and set(required) <= set(paths),
                "SCB-K1 incomplete file inventory")
        for path in paths:
            read_bytes(root, path)
        check_digest(read_bytes(root, verifier), m["public_verifier_sha256"], "sha256", verifier)
        check_digest(read_bytes(root, receipt), m["public_receipt_sha256"], "sha256", receipt)
    else:
        check_bound_files(root, m, required)
    check_checksums(root, directory)
    return verifier, receipt


def replay(root, verifier, receipt):
    command = [sys.executable, "-B", str(root / verifier)] if verifier.endswith(".py") else [
        "node", str(root / verifier)]
    env = dict(os.environ)
    env.pop("PYTHONOPTIMIZE", None)
    env.pop("NODE_OPTIONS", None)
    completed = subprocess.run(command, cwd=(root / verifier).parent,
                               env=env, capture_output=True, check=True, timeout=300)
    expected = read_bytes(root, receipt)
    require(completed.stdout == expected, "Replay differs from archived receipt: " + receipt)
    json.loads(completed.stdout)
    print("PASS exact replay:", receipt, flush=True)


class NegativeControls(unittest.TestCase):
    def test_altered_carrier_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "proof.md").write_bytes(b"original")
            m = {"files": [{"path": "proof.md", "git_blob_sha1": git_blob(b"original")}]}
            self.assertEqual(check_bound_files(root, m, ["proof.md"]), 1)
            (root / "proof.md").write_bytes(b"altered")
            with self.assertRaises(ValueError):
                check_bound_files(root, m, ["proof.md"])

    def test_missing_and_omitted_carrier_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            m = {"files": [{"path": "proof.md", "git_blob_sha1": git_blob(b"original")}]}
            with self.assertRaises(ValueError):
                check_bound_files(root, m, ["proof.md"])
            (root / "proof.md").write_bytes(b"original")
            with self.assertRaises(ValueError):
                check_bound_files(root, m, ["receipt.json"])

    def test_escape_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                read_bytes(Path(tmp), "../outside")

    def test_wrong_digest_refused(self):
        with self.assertRaises(ValueError):
            check_digest(b"original", "0" * 64, "sha256", "fixture")


def main():
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(NegativeControls))
    require(result.wasSuccessful(), "Negative-control failure")
    check_home(ROOT)
    check_global_discovery(ROOT)
    check_digital_currency(ROOT)
    print("PASS digital currency derivative custody and navigation", flush=True)
    check_bound_files(ROOT, read_json(ROOT, "publications/the-shift/PUBLIC_RELEASE_MANIFEST.json"),
                      ["the-shift.html", "publications/the-shift/ARTICLE.md",
                       "publications/the-shift/THE-LAW-OF-DESTINY.md",
                       "publications/the-shift/flagship-cover.svg"])
    pairs = [check_record(ROOT, name) for name in RECORDS]
    print("PASS homepage, flagship and eight research publication custody checks", flush=True)
    for verifier, receipt in pairs:
        replay(ROOT, verifier, receipt)


if __name__ == "__main__":
    main()
