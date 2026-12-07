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
    return {"action":"created","repository":{"full_name":b.REPO,"id":b.REPO_ID,"owner":{"id":b.ORG_ID}},"issue":{"number":23,"id":b.ISSUE_ID,"state":"open"},"comment":{"id":9,"author_association":"MEMBER","user":USER,"body":body},"sender":USER}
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
        if path=="issues/23":return {"state":"open","id":b.ISSUE_ID}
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

    def test_org_member_not_owner_rejected(self):
        e=event("/tmt check "+SHA); e["comment"]["user"]={"id":1,"login":"other-member","type":"User"}; e["sender"]=e["comment"]["user"]
        with self.assertRaises(b.Refused):b.validate_event(e)
    def test_wrong_repo_or_org_or_issue_id(self):
        for field, value in (("id",1),("owner",{"id":1})):
            e=event("/tmt check "+SHA);e["repository"][field]=value
            with self.assertRaises(b.Refused):b.validate_event(e)
        e=event("/tmt check "+SHA);e["issue"]["id"]=1
        with self.assertRaises(b.Refused):b.validate_event(e)

    def test_legacy_issue_url_requires_exact_current_issue_id(self):
        e=event("/tmt check "+SHA)
        class Transferred(Fake):
            def __call__(self,path,method="GET",body=None):
                result=super().__call__(path,method,body)
                if path=="issues/comments/9":
                    result["issue_url"]="https://api.github.com/repos/heatwaveqc/Too-Much-Tech-Modpack/issues/23"
                    result["author_association"]="COLLABORATOR"
                return result
        f=Transferred(e)
        self.assertEqual(b.execute(f,e,NOW)["status"],"CHECK-PASS")
        class WrongIssue(Transferred):
            def __call__(self,path,method="GET",body=None):
                result=super().__call__(path,method,body)
                if path=="issues/23":result["id"]=1
                return result
        with self.assertRaises(b.Refused):b.execute(WrongIssue(e),e,NOW)
    def test_live_comment_edit_and_wrong_author_refused(self):
        e=event("/tmt check "+SHA)
        for field,value in (("body","different"),("updated_at","later"),("user",{"id":1,"login":"other","type":"User"}),("issue_url","https://api.github.com/repos/other/project/issues/23")):
            class Altered(Fake):
                def __call__(self,path,method="GET",body=None):
                    result=super().__call__(path,method,body)
                    if path=="issues/comments/9":result[field]=value
                    return result
            f=Altered(e)
            with self.assertRaises(b.Refused):b.execute(f,e,NOW)
            self.assertEqual(f.posts,[])
