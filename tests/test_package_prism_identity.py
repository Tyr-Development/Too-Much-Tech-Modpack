import json, sys, tempfile, tomllib, unittest, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from package_prism import main
class PackageIdentity(unittest.TestCase):
    def test_current_organization_immutable_installer(self):
        # Minimal synthetic zip of expected bootstrap size, not executable code.
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); bootstrap=root/"bootstrap.jar"
            with zipfile.ZipFile(bootstrap,"w") as z:z.writestr("fixture",b"")
            overhead=bootstrap.stat().st_size
            with zipfile.ZipFile(bootstrap,"w") as z:z.writestr("fixture",b"x"*(98989-overhead))
            self.assertEqual(bootstrap.stat().st_size,98989)
            target=root/"out"; sha="a"*40
            main(bootstrap,target,sha)
            cfg=(target/"instance.cfg").read_text()
            self.assertIn("https://raw.githubusercontent.com/Tyr-Development/Too-Much-Tech-Modpack/"+sha+"/pack.toml",cfg)
            self.assertNotIn("heatwaveqc/Too-Much-Tech-Modpack",cfg)

            pack_root=Path(__file__).resolve().parents[1]
            index=tomllib.loads((pack_root/"index.toml").read_text())["files"]
            expected=[]
            for entry in index:
                if not entry.get("metafile") or not entry["file"].startswith("mods/"):
                    continue
                pin=tomllib.loads((pack_root/entry["file"]).read_text())
                if pin["side"] in {"client","both"}:
                    expected.append((pin["filename"],pin["side"],pin["download"]["hash-format"],pin["download"]["hash"]))
            manifest=json.loads((target/"BUILD-MANIFEST.json").read_text())
            self.assertEqual(manifest["source_commit"],sha)
            self.assertCountEqual(expected,[(p["filename"],p["side"],p["hash_format"],p["hash"]) for p in manifest["client_pins"]])
            self.assertFalse(manifest["client_tested"])
            self.assertFalse(manifest["stable"])
