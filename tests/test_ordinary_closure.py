from unittest import TestCase
from math import prod
from sigmagraph.ordinary_closure import audit, descend, factor, sigma


class Closure(TestCase):
    def test_two_smaller(self):
        self.assertEqual([q for q in (5,7,11,13,17) if sigma(q,2)%19 == 0], [7,11])

    def test_increasing_paths(self):
        seen = {}
        for q in range(7, 20000, 6):
            if factor(q, 20000) != {q: 1}:
                continue
            larger = [t for t, v in factor(sigma(q,2)//3, 20000).items()
                      for _ in range(v) if t > q]
            self.assertLessEqual(len(larger), 1)
            for t in larger:
                self.assertNotIn(t, seen)
                seen[t] = q
        self.assertEqual(seen[19], 7)

    def test_descending(self):
        self.assertEqual(descend([5419], {3,7,13}),
                         [31,37,43,79,139,181,313,1009,5419])

    def test_stop_exceptional(self):
        self.assertEqual(descend([313], {3,181,7}), [313])

    def test_multiplicity(self):
        self.assertEqual(factor(sigma(313,2), 1000), {3:1,181:2})

    def test_count(self):
        self.assertEqual(audit(4,17,4,5,1), dict(
            T=[11], roots=[7,19,88741], needed=3,
            S=[7,13,19,61,24889,88741], status="excluded", reason="split count"))
        self.assertEqual(sigma(88741,2), prod([3,7,13,19,61,24889]))

    def test_nonsplit(self):
        self.assertEqual(audit(4,7,4,5,1)["reason"], "nonsplit")

    def test_budget(self):
        self.assertEqual(audit(4,17,4,5,1,limit=5), {"status":"unresolved"})

    def test_invalid(self):
        for r in (3,5,25):
            with self.assertRaises(ValueError):
                audit(4,r,4,5,1)

    def test_upward_target(self):
        result = audit(6,17,4,13,1)
        self.assertEqual(result["needed"], len(result["S"]))
        self.assertIn(19, result["S"])
        self.assertNotIn(127, result["S"])
        self.assertEqual(sigma(19,2), 3*127)
        self.assertEqual(result["reason"], "balance")
