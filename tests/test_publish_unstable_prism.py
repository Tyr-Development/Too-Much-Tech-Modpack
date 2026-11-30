import hashlib, json, os, sys, tempfile, unittest, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import publish_unstable_prism as p
class Tests(unittest.TestCase):
    def test_bad_archive(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/"bad.zip"
            with zipfile.ZipFile(path,"w") as z:z.writestr("unexpected.jar",b"x")
            with self.assertRaises(RuntimeError):p.validate_zip(path,"a"*40,1,1)
    def test_invalid_run(self):
        with self.assertRaises(RuntimeError):p.read_run("oops")
    def test_label(self):
        self.assertEqual(p.label_identity({"label":"QA run 123 attempt 1 snapshot "+"a"*40}),(123,1,"a"*40))
        with self.assertRaises(RuntimeError):p.label_identity({"label":"missing"})
