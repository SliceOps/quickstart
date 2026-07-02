"""Functional evidence for SL-001 (P6, category: functional).

CI runs this suite; its result is what the 'unit-tests' check in the
evidence record attests to.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from hello import greet


class TestGreet(unittest.TestCase):
    def test_greets_by_name(self):
        self.assertIn("Ada", greet("Ada"))

    def test_mentions_evidence(self):
        self.assertIn("evidence", greet("Ada"))


if __name__ == "__main__":
    unittest.main()
