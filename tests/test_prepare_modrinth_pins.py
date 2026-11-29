import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from prepare_modrinth_pins import resolve

class PinTests(unittest.TestCase):
    def setUp(self):
        self.row = {"id":"sample", "name":"Sample", "project_id":"ABCDEFGH", "version_id":"12345678", "version":"1.0", "release_channel":"release"}
        self.data = {"id":"12345678", "project_id":"ABCDEFGH", "version_number":"1.0", "version_type":"release", "game_versions":["1.21.1"], "loaders":["neoforge"], "files":[{"primary":True, "filename":"sample.jar", "url":"https://cdn.modrinth.com/data/ABCDEFGH/versions/12345678/sample.jar", "hashes":{"sha1":"a"*40}}]}
    def test_exact_pin(self):
        content, filename = resolve(self.row, self.data, "1.21.1", "neoforge")
        self.assertEqual(filename, "sample.jar")
        self.assertIn(b'version = "12345678"', content)
    def test_wrong_loader(self):
        with self.assertRaises(ValueError):
            resolve(self.row, self.data, "1.21.1", "fabric")
    def test_bad_hash(self):
        self.data["files"][0]["hashes"]["sha1"] = "bad"
        with self.assertRaises(ValueError):
            resolve(self.row, self.data, "1.21.1", "neoforge")
    def test_wrong_origin(self):
        self.data["files"][0]["url"] = "https://example.com/sample.jar"
        with self.assertRaises(ValueError):
            resolve(self.row, self.data, "1.21.1", "neoforge")
    def test_wrong_project(self):
        self.data["project_id"] = "ZZZZZZZZ"
        with self.assertRaises(ValueError):
            resolve(self.row, self.data, "1.21.1", "neoforge")
