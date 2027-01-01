import json
from pathlib import Path
import unittest

from sigmagraph import m7c_balance as m


class Balance(unittest.TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1] / "notes/m7c-balance.json"
        self.assertEqual(path.read_text(),
                         json.dumps(m.record(), indent=2, sort_keys=True)+"\n")

    def test_ordinary_components_are_invisible(self):
        for q in (5, 7, 11, 13, 1000003):
            self.assertEqual(m.local(q, 2), 1)
            self.assertEqual(pow(q, 2, 3), 1)

    def test_exponent_four_flips_only_at_split_primes(self):
        self.assertEqual(m.local(7, 4), 2)
        self.assertEqual(m.local(5, 4), 1)

    def test_h1_euler_exponents(self):
        # 3 high, every other nonspecial prime ordinary, Euler prime 1 mod 3.
        allowed = [e for e in range(1, 50, 4) if m.balanced([(13, e), (7, 2), (5, 2)])]
        self.assertEqual(allowed, [1, 5, 13, 17, 25, 37, 41, 49])

    def test_two_high_split_case(self):
        # r and p split, 3 not dividing (a+1)(e+1): a+e = 1 modulo 3.
        for a in range(4, 40, 2):
            for e in range(1, 40, 4):
                if (a+1) % 3 and (e+1) % 3:
                    self.assertEqual(m.balanced([(7, a), (13, e)]), (a+e) % 3 == 1)

    def test_nonsplit_euler(self):
        # p = 5: (p+1)' = 2, so with r split the condition is (a+1)'((e+1)/2)' = 2.
        self.assertTrue(m.balanced([(7, 4), (5, 1)]))
        self.assertFalse(m.balanced([(7, 6), (5, 1)]))

    def test_coincidences(self):
        self.assertEqual(m.coincidences(), [[1, 5, 2], [3, 118, 8]])

    def test_units(self):
        self.assertEqual([m.units_sharp(n) for n in range(7)], [0, 1, 1, 2, 3, 5, 7])
        self.assertTrue(all(m.units_sharp(n) >= m.units_m7c2(n) for n in range(200)))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            m.balanced([(3, 2)])
        with self.assertRaises(ValueError):
            m.free3(0)


if __name__ == "__main__":
    unittest.main()
