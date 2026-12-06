"""One-time exact adoption verification; remove before integration."""
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

class AdoptionValidation(unittest.TestCase):
    def test_pinned_generator(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        config = json.loads((root / ".github/native-clean.json").read_text())
        policy = json.loads((root / ".github/integration-policy.json").read_text())
        pin = "a00a43feebb70cbabb9a544fbe4663f147b72efe"
        self.assertEqual(config["tooling_sha"], pin)
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run(["git", "init", "-q", directory], check=True)
            subprocess.run(["git", "-C", directory, "fetch", "--depth=1",
                            "https://github.com/heatwaveqc/Tyr-Development-Standards.git", pin],
                           check=True, timeout=90)
            subprocess.run(["git", "-C", directory, "checkout", "--detach", "FETCH_HEAD"], check=True)
            self.assertEqual(subprocess.check_output(["git", "-C", directory, "rev-parse", "HEAD"],
                                                      text=True).strip(), pin)
            sys.path.insert(0, str(pathlib.Path(directory) / "scripts"))
            from provision_native_integration import render
            bundle = render(config, policy, {}, (root / "docs/repository-settings.md").read_text(),
                            {"quick-checks.yml": "Quick checks"}, pin)
            for path, expected in bundle.items():
                actual = (root / path).read_text()
                if path.endswith(".json"):
                    self.assertEqual(json.loads(actual), json.loads(expected), path)
                else:
                    self.assertEqual(actual, expected, path)
            print("PASS: pinned generator; exact consumer config, policy and caller")
