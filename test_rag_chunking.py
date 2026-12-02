import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rag_chunking as m
class T(unittest.TestCase):
    def test_has_winner(self):
        got = m.compare("Refunds take five days. Shipping is free.", "refund days", 12)
        self.assertIn(got["winner"], {"fixed", "sentence", "tie"})
        self.assertGreaterEqual(got["sentence"], 1)
    def test_bad_size(self):
        with self.assertRaises(ValueError):
            m.compare("Refunds take five days.", "refund", 3)
    def test_blank(self):
        with self.assertRaises(ValueError):
            m.compare(" ", "refund", 12)
