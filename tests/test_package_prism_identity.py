import sys, tempfile, unittest, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from package_prism import main
class PackageIdentity(unittest.TestCase):
    def test_current_organization_immutable_installer(self):
        # Minimal synthetic zip of expected bootstrap size, not executable code.
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); bootstrap=root/"bootstrap.jar"
            with zipfile.ZipFile(bootstrap,"w") as z:
                z.writestr("fixture",b"")
                z.comment=b"x"*100
            # ZIP comments are limited to 65535 bytes; use a stored member instead.
            with zipfile.ZipFile(bootstrap,"w") as z:z.writestr("fixture",b"")
            overhead=bootstrap.stat().st_size
            with zipfile.ZipFile(bootstrap,"w") as z:z.writestr("fixture",b"x"*(98989-overhead))
            self.assertEqual(bootstrap.stat().st_size,98989)
            target=root/"out"; sha="a"*40
            main(bootstrap,target,sha)
            cfg=(target/"instance.cfg").read_text()
            self.assertIn("https://raw.githubusercontent.com/Tyr-Development/Too-Much-Tech-Modpack/"+sha+"/pack.toml",cfg)
            self.assertNotIn("heatwaveqc/Too-Much-Tech-Modpack",cfg)
