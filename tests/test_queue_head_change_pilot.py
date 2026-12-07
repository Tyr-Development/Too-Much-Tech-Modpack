"""Temporary #42 negative queue fixture; never intended for integration."""
import os
import unittest


class QueueHeadChangePilot(unittest.TestCase):
    def test_merge_group_is_rejected(self):
        self.assertNotEqual(os.environ.get("GITHUB_EVENT_NAME"), "merge_group", "TMT #42 intentional head-change containment fixture (unapproved successor)")
