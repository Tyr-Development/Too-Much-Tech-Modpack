import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from download_pinned_mods import artifact_request,SafeRedirect

class TestCurseAuth(unittest.TestCase):
    def test_cf_key(self):
        req=artifact_request("https://edge.forgecdn.net/files/1/001/example.jar","fixture")
        self.assertEqual(req.get_header("X-api-key"),"fixture")
    def test_modrinth_no_key(self):
        req=artifact_request("https://cdn.modrinth.com/data/test.jar","fixture")
        self.assertIsNone(req.get_header("X-api-key"))
    def test_missing(self):
        with self.assertRaises(ValueError):artifact_request("https://edge.forgecdn.net/files/1/001/example.jar")
    def test_cross_host_redirect(self):
        req=artifact_request("https://edge.forgecdn.net/files/1/001/example.jar","fixture")
        r=SafeRedirect().redirect_request(req,None,302,"",{},"https://cdn.modrinth.com/data/test.jar")
        self.assertIsNone(r.get_header("X-api-key"))
        with self.assertRaises(ValueError):SafeRedirect().redirect_request(req,None,302,"",{},"https://example.com/file.jar")
