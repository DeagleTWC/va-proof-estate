#!/usr/bin/env python3
"""Automatically inventory public release manifests and check declared byte custody.

This is publication QA, not mathematical proof or native execution. The
existing specialized replay workflows remain authoritative for their scopes.
Unknown manifest formats fail closed until a documented handler is added.
"""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from verify_recent_publications import read_bytes, read_json, git_blob, check_digest, check_record, RECORDS, check_checksums, require

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "PUBLIC_RELEASE_MANIFEST.json"
# Earlier archive-oriented manifests have distinct, explicit scope handlers.
# No generic fallback permits an unrecognized schema or missing carrier.
ARCHIVE_ROUTES = {
    "research/navier-stokes": (".github/workflows/navier-public-evidence.yml", "archive-specific source/replay checks"),
    "research/yang-mills": (".github/workflows/remaining-math-public-evidence.yml", "archive-specific source/replay checks"),
}
REQUIRED_LEGACY = {
    "research/admissibility-debt-geometry", "research/grid-k1",
    "research/consequence-signature-calculus", "research/hodge",
    "research/perfect-cuboid", *ARCHIVE_ROUTES,
}
REQUIRED_ENGINEERING = {
    "proofs/digital-currency", "publications/global-discovery",
    "publications/native-silicon", "publications/systemic-resilience",
    "publications/the-shift",
}

def digest_entry(root, path, entry):
    require(isinstance(entry, dict), "Unrecognized digest entry: " + path)
    data = read_bytes(root, path)
    hashes = 0
    for key, algorithm in (("git_blob_sha1", "git"), ("sha256", "sha256")):
        if key in entry:
            check_digest(data, entry[key], algorithm, path)
            hashes += 1
    require(hashes > 0, "No declared digest: " + path)
    if "bytes" in entry:
        require(len(data) == entry["bytes"], "Byte count mismatch: " + path)

def classify(root, directory, m):
    files = m.get("files")
    if isinstance(files, list) and files and all(isinstance(x, dict) for x in files):
        paths = [x["path"] for x in files]
        require(len(paths) == len(set(paths)), "Duplicate paths: " + directory)
        for entry in files:
            digest_entry(root, entry["path"], entry)
        if directory.startswith("research/") and m.get("schema") == "va-public-mathematical-release/v1":
            require({directory + "/PROOF.md", directory + "/PUBLIC_SUMMARY.md",
                     directory + "/receipt.json"} <= set(paths) and
                    any(directory + "/verify." + ext in paths for ext in ("mjs", "py")),
                    "Incomplete mathematical carrier: " + directory)
            check_checksums(root, directory)
        return "declared carrier digest check", len(paths)
    if directory == "research/scb-k1":
        check_record(root, "scb-k1")
        return "SCB-specific inventory, verifier and receipt hashes", len(files)
    if directory in ("research/admissibility-debt-geometry", "research/grid-k1"):
        require(isinstance(files, dict) and files, "Missing archive inventory: " + directory)
        for name, entry in files.items():
            digest_entry(root, directory + "/" + name, entry)
        return "archive and document digest check", len(files)
    if directory == "research/consequence-signature-calculus":
        digest_entry(root, m["source_pdf"], {"sha256": m["source_sha256"], "bytes": m["source_bytes"]})
        return "original PDF custody", 1
    if directory == "research/hodge":
        digest_entry(root, m["pdf"], {"sha256": m["pdf_sha256"]})
        read_bytes(root, ".github/workflows/hodge-public-evidence.yml")
        return "original PDF custody; specialized Hodge workflow", 1
    if directory == "research/perfect-cuboid":
        a = m["archive"]
        digest_entry(root, directory + "/" + a["filename"], a)
        return "original complete archive custody", 1
    if directory in ARCHIVE_ROUTES:
        workflow, scope = ARCHIVE_ROUTES[directory]
        require(isinstance(files, dict) and files, "Missing specialized archive inventory: " + directory)
        read_bytes(root, workflow)
        return scope + " (specialized workflow retained; no generic replay claimed)", 0
    raise ValueError("Unclassified publication manifest: " + directory + " — add explicit coverage")

def discover(root):
    result = {}
    for folder in ("research", "publications", "proofs"):
        for p in sorted((root / folder).rglob(MANIFEST)):
            relative = p.relative_to(root).as_posix()
            directory = p.parent.relative_to(root).as_posix()
            require(directory not in result, "Duplicate publication: " + directory)
            result[directory] = classify(root, directory, read_json(root, relative))
    expected = REQUIRED_LEGACY | REQUIRED_ENGINEERING | {"research/" + x for x in RECORDS}
    require(expected <= set(result), "Missing established releases: " + ", ".join(sorted(expected - set(result))))
    return result

class Controls(unittest.TestCase):
    def test_new_manifest_digest_and_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "fixture.txt").write_bytes(b"original")
            m = {"files": [{"path": "fixture.txt", "git_blob_sha1": git_blob(b"original"),
                            "sha256": hashlib.sha256(b"original").hexdigest(), "bytes": 8}]}
            self.assertEqual(classify(root, "publications/new-fixture", m)[1], 1)
            (root / "fixture.txt").write_bytes(b"modified")
            with self.assertRaises(ValueError):
                classify(root, "publications/new-fixture", m)
    def test_unknown_and_digestless_manifest_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                classify(root, "research/unknown", {"files": {"something": {}}})
            (root / "fixture.txt").write_bytes(b"original")
            with self.assertRaises(ValueError):
                classify(root, "publications/new-fixture", {"files": [{"path": "fixture.txt"}]})
    def test_missing_established_release_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                discover(Path(tmp))

if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
    require(result.wasSuccessful(), "Publication coverage negative control failed")
    inventory = discover(ROOT)
    for path, (scope, count) in sorted(inventory.items()):
        print(f"PASS {path}: {scope}; {count} directly digest-checked carriers")
    print(f"PUBLICATION COVERAGE: {len(inventory)} release manifests classified; "
          f"{sum(n for _, n in inventory.values())} declared carrier entries directly digest-checked")
    print("Scope: publication custody and coverage only. Specialized replay/qualification runs are separate.")
