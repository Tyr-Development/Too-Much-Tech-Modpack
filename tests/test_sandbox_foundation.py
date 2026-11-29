import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from audit_target_metadata import source_identity
from download_pinned_mods import check_url,pins

class SandboxFoundation(unittest.TestCase):
    def test_cf_exact(self):
        self.assertEqual(source_identity("https://www.curseforge.com/minecraft/mc-mods/actually-additions/files/8281896"),("curseforge","actually-additions","8281896"))
    def test_mr_exact(self):
        self.assertEqual(source_identity("https://modrinth.com/mod/foo/version/12345678"),("modrinth","foo","12345678"))
    def test_origin_guard(self):
        for url in ("http://cdn.modrinth.com/a","https://example.com/a","https://user@cdn.modrinth.com/a"):
            with self.assertRaises(ValueError): check_url(url)
    def test_active_pins(self):
        self.assertGreaterEqual(len(list(pins(Path(__file__).resolve().parents[1]))),2)
