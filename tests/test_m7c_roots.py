import json
import unittest
from collections import Counter
from itertools import combinations
from math import prod
from pathlib import Path

from sympy import factorint, primerange

from sigmagraph.m7c_roots import components, primitive, record


class RootTests(unittest.TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1]/'notes'/'m7c-10.json'
        self.assertEqual(record(), json.loads(path.read_text()))

    def test_orientation(self):
        self.assertEqual(primitive([11,23]), 19*79)
        self.assertEqual(primitive([11,53]), 49*19*409)
        self.assertEqual(components([11,23])["pairs"], [(23,11,7)])
        self.assertEqual(components([11,53])["pairs"], [])

    def test_ramification(self):
        self.assertEqual(primitive([7]),19)
        self.assertEqual(primitive([7,13]),19*61)

    def test_repeated(self):
        self.assertEqual(primitive([313]),181**2)
        self.assertEqual(components([313])['counts'],{2:1})

    def test_reject(self):
        for bad in ([3],[5,5],[9]):
            with self.assertRaises(ValueError):
                components(bad)

    def test_subsets(self):
        for size in range(1,6):
            for src in combinations(primerange(5,42), size):
                data = components(src)
                roots = Counter()
                total = 0
                for p in src:
                    for r,v in factorint(p*p+p+1).items():
                        if r!=3:
                            total += v
                            roots[r] += v if 2*(p%r)<r else -v
                self.assertEqual(primitive(src),prod(r**abs(v) for r,v in roots.items()))
                self.assertEqual(Counter(r for _,r in data['residual']),
                                 Counter({r:abs(v) for r,v in roots.items() if v}))
                counts = data["counts"]
                self.assertNotIn(0, counts)
                self.assertEqual(counts.get(1,0),
                    2*len(src)-total+2*data["cycles"]+
                    sum((d-2)*n for d,n in counts.items() if d>=3))

    def test_cycle(self):
        data = components(list(primerange(5,500)))
        self.assertGreater(data["cycles"],0)
