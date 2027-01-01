import json
from pathlib import Path
import unittest
from unittest.mock import patch

from sigmagraph import index_frontier as m

NOTES = Path(__file__).resolve().parents[1] / "notes"
PRIMES = [251, 257, 263, 269, 271, 277, 281, 283, 293, 307, 311, 313, 317,
          331, 337, 347, 349, 353, 359, 367, 373]


class IndexFrontier(unittest.TestCase):
    def test_record(self):
        text = (NOTES / "m7b-16-record.json").read_text()
        self.assertEqual(text, json.dumps(m.record(), indent=2, sort_keys=True)+"\n")

    def test_rows_are_every_prime_in_range(self):
        rows = m.data()[0]
        self.assertEqual(sorted(rows), PRIMES)
        self.assertEqual(PRIMES, [d for d in range(243, 379, 2)
                                  if all(d % i for i in range(3, 20, 2))])

    def test_labels_divide(self):
        for d, labels in m.data()[0].items():
            for p in labels:
                self.assertEqual(pow(3, d, 2*p), 1)

    def test_no_open_leaf(self):
        for d, labels in m.data()[0].items():
            self.assertNotIn("open", m.tree(d, labels))

    def test_known_open_indices_stay_open(self):
        # 13 and 103 survive every earlier sieve. A sound tree cannot close them
        # from the single prime (3^d-1)/2.
        for d in (13, 103):
            self.assertGreater(m.tree(d, [(3**d-1)//2]).get("open", 0), 0)

    def test_single_label_leaves_high_branch_open(self):
        self.assertEqual(m.tree(251, [503]).get("open"), 1)

    def test_certificate_tamper(self):
        rows, extra, orders = m.data()
        p = max(orders)
        base, fs = orders[p]
        with patch.dict(orders, {p: (base, fs[:-1] + (fs[-1]+2,))}):
            with self.assertRaises(ValueError):
                m.certify(p)

    def test_composite_rejected(self):
        with self.assertRaises(ValueError):
            m.certify(100003*100019)
        with self.assertRaises(ValueError):
            m.certify(91)


if __name__ == "__main__":
    unittest.main()
