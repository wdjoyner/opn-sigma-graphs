import json
from collections import Counter
from pathlib import Path
import unittest
from unittest.mock import patch

from sigmagraph import index241 as m


class Index241(unittest.TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1] / "notes/index241.json"
        self.assertEqual(path.read_text(), json.dumps(m.record(), indent=2, sort_keys=True)+"\n")

    def test_scope(self):
        rows = m.record()["trees"]
        self.assertEqual(sorted(map(int, rows)), [0,3,5,7,11,13,17,19,23,29,31,37,41])
        self.assertEqual(sum(map(Counter, rows.values()), Counter()),
                         Counter(nodes=243, capacity=10, abundance=36))

    def test_prime_proof_tamper(self):
        with patch.dict(m.CHAIN, {m.B: (1, [3])}):
            with self.assertRaises(ValueError):
                m.record()

    def test_bad_witness(self):
        self.assertFalse(m.witness(m.B, 1, m.C, 1))
        self.assertFalse(m.witness(m.A, -1, 769, 1))

    def test_unresolved(self):
        self.assertEqual(m.tree(43), {"nodes": 1, "open": 1})

    def test_loss_of_evidence(self):
        with patch.object(m, "factors", return_value=Counter()):
            with self.assertRaises(ValueError):
                m.record()

    def test_multiplicities(self):
        self.assertEqual(m.factors(3*7**3*19**2), {7: 3, 19: 2})
        self.assertEqual(m.factors(m.A**2+m.A+1)[7], 3)
        self.assertEqual(m.factors(m.B**2+m.B+1)[7], 1)
