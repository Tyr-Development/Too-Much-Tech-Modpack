import json
import tomllib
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
        root=Path(__file__).resolve().parents[1]
        register=json.loads((root/"manifest/mods.json").read_text())["mods"]
        approved=[m["packwiz_file"] for m in register if m["status"]=="pinned"]
        index=tomllib.loads((root/"index.toml").read_text())["files"]
        indexed=[e["file"] for e in index if e.get("metafile") and e["file"].startswith("mods/")]
        self.assertTrue(approved,"No approved pins")
        self.assertCountEqual(approved,indexed,"Pinned register and effective mod index differ")
        # Exercise the real assembly reader, but derive expected identities independently.
        expected=[tomllib.loads((root/p).read_text())["filename"] for p in approved]
        actual=[m["filename"] for m,_ in pins(root)]
        self.assertCountEqual(expected,actual,"Assembly reader omits or adds a pinned JAR")
