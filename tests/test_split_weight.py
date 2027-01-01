from collections import Counter
import json
from pathlib import Path
from unittest import TestCase

from sigmagraph.split_weight import down, primes, scan, screen


class SplitWeight(TestCase):
    def test_replay(self):
        data = Path(__file__).resolve().parents[1]/"notes/m7b-11-scan.json"
        self.assertEqual(scan(), json.loads(data.read_text()))

    def test_peak(self):
        self.assertEqual(scan(631)["twice_weight"], 1047)
        self.assertEqual(down(631, primes(631)), ([307, 433], False))

    def test_repeated(self):
        self.assertEqual(down(67, primes(67)), ([7,7,31], False))

    def test_rising(self):
        self.assertEqual(down(37, primes(37)), ([7], True))

    def test_independent_valuation(self):
        ps = primes(1000)
        for q in ps:
            if q % 3 != 1:
                continue
            expected = Counter()
            for t in ps:
                if t >= q or t == 3:
                    continue
                power = t
                while (q*q+q+1) % power == 0:
                    expected[t] += 1
                    power *= t
            self.assertEqual(expected, Counter(down(q, ps)[0]))

    def test_spacing_by_residues(self):
        split = [q for q in primes(2000) if q % 3 == 1]
        hits = 0
        for t in split:
            feeds = [q for q in split if (q*q+q+1) % t == 0]
            if any(q < t for q in feeds):
                self.assertFalse(any(t < q <= 2*t for q in feeds))
                hits += 1
        self.assertGreater(hits, 0)

    def test_count_cut(self):
        self.assertEqual(screen(40,[601]), dict(status="excluded",reason="weight",
                                                threshold=7,lower=4960,upper=3606))
        self.assertEqual(screen(34,[601])["status"], "unresolved")

    def test_threshold(self):
        high = [q for q in primes(601) if q % 3 == 1 and q > 400][-8:]
        low = [q for q in primes(100) if q % 3 == 1]
        case = screen(8+len(low), low+[601], high)
        self.assertGreater(case["threshold"], 400)
        self.assertLess(sum(high+low), 6*sum(low+[601]))

    def test_enhanced(self):
        self.assertEqual(screen(2,[601],[577,601])["status"], "unresolved")
        self.assertEqual(screen(2,[601],rising=[577,601])["status"], "excluded")

    def test_superset_and_duplicates(self):
        self.assertEqual(screen(40,[601,601]),screen(40,[601]))
        self.assertEqual(screen(40,[601,607])["status"], "unresolved")

    def test_input(self):
        with self.assertRaises(ValueError):
            screen(10,[11])
        self.assertEqual(screen(-1,[])["reason"], "count")
