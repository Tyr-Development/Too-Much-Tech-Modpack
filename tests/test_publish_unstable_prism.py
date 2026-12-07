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

from unittest.mock import patch
class ReconciliationTests(unittest.TestCase):
    def test_skips_smoke_only_and_selects_latest_prism(self):
        def run(i):return {'id':i,'status':'completed','conclusion':'success','event':'workflow_dispatch','head_branch':'test/full-integration','run_attempt':1,'path':'.github/workflows/sandbox-smoke.yml'}
        def fake(path,*args):
            if 'workflows/' in path:return {'workflow_runs':[run(4),run(3),run(2)]}
            return {'jobs':[{'name':'smoke','conclusion':'success','steps':[{'name':'Upload direct-import Prism instance','conclusion':'skipped' if '/4/' in path else 'success'}]}]}
        with patch.object(p,'api',side_effect=fake):self.assertEqual(p.latest_prism_run(),'3')
    def test_fixed_digest_mismatch_refused(self):
        asset={'name':p.FIXED,'label':'QA run 1 attempt 1 snapshot '+'a'*40,'state':'uploaded','digest':'sha256:'+'b'*64}
        with patch.object(p,'release_or_none',return_value={'assets':[asset]}):
            with self.assertRaises(RuntimeError):p.verify_fixed('1',1,'a'*40,'sha256:'+'c'*64,False)

    def test_legacy_installer_identity_is_exact(self):
        snap=p.LEGACY_SNAPSHOTS[46449899296]
        self.assertEqual(p.installer_repo(46449899296,snap),p.LEGACY_REPO)
        self.assertEqual(p.installer_repo(46449899297,snap),p.REPO)
        self.assertEqual(p.installer_repo(46449899296,"a"*40),p.REPO)
