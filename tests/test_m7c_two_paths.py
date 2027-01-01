import json
from fractions import Fraction as R
from pathlib import Path
from unittest import TestCase

from sympy import factorint, primerange

from sigmagraph import m7c_two_paths as t
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.restricted import build_restrained_model


class TwoPaths(TestCase):
    def test_independent_closure(self):
        # Rebuild all forced non-Euler split descendants on the two cycles.
        for path in t.CYCLES:
            for start in path:
                seen, bad, todo = set(), set(), [start]
                while todo:
                    p = todo.pop()
                    if p in seen:
                        continue
                    seen.add(p)
                    factors = factorint((p*p+p+1)//3)
                    if sum(factors.values()) > 1:
                        bad.add(p)
                    todo.extend(int(q) for q in factors if q in path)
                self.assertEqual(set(path),seen)
                self.assertEqual(len(bad),2)

    def test_bad_arcs(self):
        for path in ((7,19,127,31,331), (43,631,307,43), (13,61)):
            with self.assertRaises(ValueError):
                t.exclusions((path,),())
        with self.assertRaises(ValueError):
            t.exclusions(t.CYCLES,((29,67),))
        with self.assertRaises(ValueError):
            t.exclusions(t.CYCLES,((37,7),))
        with self.assertRaises(ArithmeticError):
            from unittest.mock import patch
            with patch.object(t,"FEEDERS",t.FEEDERS[:-1]):
                t.record()

    def test_lower_bounds(self):
        banned,_ = t.exclusions(t.CYCLES,t.FEEDERS)
        for p,r in t.FEEDERS:
            self.assertIn(r,factorint(p*p+p+1))
        for residue,answer in [(1,[13,37]),(2,[41,47,59,71,83])]:
            self.assertEqual([p for p in primerange(5,100)
                              if p%3==residue and p not in banned][:len(answer)],answer)

    def test_tail(self):
        # The prime image case needs a separate slot outside the a >= 3 tail.
        self.assertEqual(t.F(59),3541)
        self.assertTrue(t.prime(3541))
        self.assertEqual(len(t.record()["parents"]),2*2+1)
        for a in (13,37):
            x = (a*a+a+1)//3
            for j in range(10):
                self.assertGreater(2*(x-a-1),x)
                self.assertGreaterEqual(x,60*20**j)
                a,x = x,(x*x+x+1)//3
        for j in range(100):
            self.assertLess((45*13**j+1)**2,13**(3+2*j))

    def test_record(self):
        data = json.loads((Path(__file__).resolve().parents[1]/
                           "notes/m7c-4.json").read_text())
        self.assertEqual(json.loads(json.dumps(t.record())),data)
        h = R(3,2)*R(13,12)*R(37,36)*R(41,40)*R(47,46)*R(59,58)*R(71,70)*R(83,82)
        loss = (R(3,61)+R(3,469))/(1-R(1,20)) + R(1,45)/(1-R(1,13))
        self.assertEqual(h/(1-loss),R(data["upper"]))
        self.assertLess(R(data["upper"]),R(2))

    def test_scope(self):
        with self.assertRaises(ValueError):
            t.cut(petrosian_problem(typed=True)[0])
        for flag in (False,True):
            m = build_restrained_model(published_bound=flag)
            c = t.cut(m)
            self.assertEqual(c.rhs,2)
            self.assertEqual(c.relation,">=")
            self.assertEqual({m.variables[i]:v for i,v in c.coefficients},
                             {"ch:C1":1,"ch:D1":1})
