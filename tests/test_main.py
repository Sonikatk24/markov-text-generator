import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import *


class MainTest(unittest.TestCase):
    def test_basic(self):
        self.assertTrue(generate("a b", 5) == "a b")


if __name__ == "__main__":
    unittest.main()
