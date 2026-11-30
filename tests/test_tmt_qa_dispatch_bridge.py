import datetime as dt
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import tmt_qa_dispatch_bridge as b

SHA="a"*40
NONCE="b"*32
NOW=dt.datetime(2026,11,28,tzinfo=dt.timezone.utc)
USER={"id":b.OWNER_ID,"login":b.OWNER,"type":"User"}
def event(body):
    return {"action":"created","repository":{"full_name":b.REPO,"owner":USER},"issue":{"number":23,"state":"open"},"comment":{"id":9,"author_association":"OWNER","user":USER,"body":body},"sender":USER}
class Fake:
    def __init__(self,e,sha=SHA,green=True):
        self.e=e; self.sha=sha; self.green=green; self.posts=[]; self.used=set()
    def __call__(self,path,method="GET",body=None):
        if method=="POST":
            if path=="git/refs":
                if body["ref"] in self.used: raise b.Refused("replay")
                self.used.add(body["ref"])
            self.posts.append((path,body)); return {}
        if path=="issues/comments/9":
            return {**self.e["comment"],"updated_at":NOW.isoformat(),"created_at":NOW.isoformat(),"issue_url":f"https://api.github.com/repos/{b.REPO}/issues/23"}
        if path=="issues/23":return {"state":"open"}
        if path.startswith("git/ref/heads/"):return {"object":{"sha":self.sha}}
        if path.startswith("actions/runs/1/jobs"):
            return {"jobs":[{"name":"Verify bootstrap / metadata","conclusion":"success","steps":[{"name":n,"conclusion":"success"} for n in ("Repository CI — packwiz/mod index","Integration Preflight — local schema/source ownership, read-only","Repository and preflight unit tests")]}]}
        if path.startswith("actions/runs?"):
            if "event=push" in path:
                return {"workflow_runs":[{"path":b.BOOTSTRAP,"head_sha":SHA,"head_branch":b.BRANCH,"event":"push","run_number":1,"id":1,"status":"completed","conclusion":"success" if self.green else "failure"}]}
            return {"workflow_runs":[]}
        raise AssertionError(path)
class Tests(unittest.TestCase):
    def test_check_read_only(self):
        e=event("/tmt check "+SHA); f=Fake(e)
        self.assertEqual(b.execute(f,e,NOW)["status"],"CHECK-PASS")
        self.assertEqual(f.posts,[])
    def test_smoke_one_shot(self):
        e=event("/tmt smoke "+SHA+" "+NONCE); f=Fake(e)
        self.assertTrue(b.execute(f,e,NOW)["dispatched"])
        self.assertEqual(f.posts[1][1]["inputs"]["request_nonce"],NONCE)
        with self.assertRaises(b.Refused):b.execute(f,e,NOW)
        self.assertEqual(len(f.posts),2)
    def test_prism_explicit(self):
        e=event('/tmt prism '+SHA+' '+NONCE); f=Fake(e)
        self.assertTrue(b.execute(f,e,NOW)['dispatched'])
        self.assertEqual(f.posts[1][1]['inputs']['package_prism'],'true')
    def test_stale_or_red(self):
        e=event("/tmt smoke "+SHA+" "+NONCE)
        for f in (Fake(e,sha="c"*40),Fake(e,green=False)):
            with self.assertRaises(b.Refused):b.execute(f,e,NOW)
            self.assertFalse(f.posts)
    def test_wrong_actor_and_command(self):
        e=event("/tmt check "+SHA);e["sender"]={"id":1}
        with self.assertRaises(b.Refused):b.validate_event(e)
        with self.assertRaises(b.Refused):b.parse("/tmt prism "+SHA+" invalid")
        with self.assertRaises(b.Refused):b.parse("/tmt smoke "+SHA+" "+NONCE+"; echo bad")
