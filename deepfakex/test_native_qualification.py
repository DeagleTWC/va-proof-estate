"""Qualification-instrument negative tests; no native math or source required."""
import io
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch
import native_qualification as q

def archive(*items):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for name, contents in items:
            z.writestr(name, contents)
    return out.getvalue()

class QualificationTests(unittest.TestCase):
    def test_unpinned_artifact_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"wrong.zip"; p.write_bytes(b"not native")
            with self.assertRaises(ValueError):
                q.checked_bytes(p)

    def test_single_byte_change_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"artifact"; p.write_bytes(b"original")
            with patch.object(q, "PIN", q.sha(b"original")):
                self.assertEqual(q.checked_bytes(p), b"original")
                p.write_bytes(b"Original")
                with self.assertRaises(ValueError):
                    q.checked_bytes(p)

    def test_traversal_and_wrong_root_refused(self):
        for name in ("../escape", "/absolute", q.ROOT+"/../escape", "outside/file"):
            with self.subTest(name=name), tempfile.TemporaryDirectory() as d:
                with self.assertRaises(ValueError):
                    q.extract(archive((name,b"x")), d)
                self.assertEqual(list(Path(d).iterdir()), [])

    def test_source_tree_detects_mutation(self):
        with tempfile.TemporaryDirectory() as d:
            root=q.extract(archive((q.ROOT+"/source.txt",b"original")),d)
            before=q.tree_digest(root)
            (root/"source.txt").write_bytes(b"changed")
            self.assertNotEqual(q.tree_digest(root),before)

    def test_exit_zero_without_expected_count_is_failure(self):
        with tempfile.TemporaryDirectory() as d:
            result=q.run_suite([q.sys.executable,"-c","print('OK')"],d,71,Path(d),"false-pass")
            self.assertEqual(result["status"],"FAIL")
            self.assertIsNone(result["executed_tests"])

    def test_malformed_suite_count_is_failure(self):
        with tempfile.TemporaryDirectory() as d:
            result=q.run_suite([q.sys.executable,"-c","print('Ran 1 test in 0.001s\\nOK')"],d,71,Path(d),"short-suite")
            self.assertEqual(result["status"],"FAIL")
            self.assertEqual(result["executed_tests"],1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
