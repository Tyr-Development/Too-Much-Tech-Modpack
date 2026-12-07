"""Source path policy regression tests (offline)."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_integration import safe_path


class SourcePathSafetyTests(unittest.TestCase):
    def test_unsafe_source_paths_are_rejected(self):
        for path in ("/absolute", "../escape", "src/../escape", "src/*", "src\\file", "src//file", "", None):
            with self.subTest(path=path):
                self.assertFalse(safe_path(path))

    def test_valid_source_paths_are_accepted(self):
        for path in ("src", "src/example.py", "config/example.json"):
            with self.subTest(path=path):
                self.assertTrue(safe_path(path))

    def test_non_string_and_dot_paths_are_rejected(self):
        for path in (0, False, [], {}, ".", "src/./file", "src/.."):
            with self.subTest(path=path):
                self.assertFalse(safe_path(path))
