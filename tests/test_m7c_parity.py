import json
from math import isqrt
from pathlib import Path
from unittest import TestCase

from sympy import factorint, primerange
from sigmagraph import m7c_parity as p


def F(x):
    return x*x+x+1


def G(x):
    return x**4+x**3+F(x)


class Parity(TestCase):
    def test_quartic(self):
        for t in primerange(5,1000):
            if t%3==1:
                self.assertEqual(G(t)%12,5)
                self.assertTrue(any(q%12 in (5,7) for q in factorint(G(t))))

    def test_ordinary(self):
        for s in primerange(5,5000):
            factors = factorint(F(s))
            k = sum(v for l,v in factors.items() if l%12==7)
            self.assertEqual(k%2,int(s%12 in (5,7)))

    def test_disjoint(self):
        for q in primerange(3,50000):
            for m in (G(q),3*G(q)):
                x=(isqrt(4*m-3)-1)//2
                self.assertLess(F(x),m)
                self.assertLess(m,F(x+1))
        self.assertEqual(F(2*8**2-8-2),3*G(8))

    def test_largest_factor_warning(self):
        self.assertEqual(G(3),121)
        self.assertEqual([max(factorint(G(q))) for q in (24979,44491)],
                         [363731,363731])

    def test_m61(self):
        for free,coefficient in [(False,32),(True,20)]:
            model = p.petrosian_problem(three_free=free,typed=True)[0]
            for k in (1,2,10**20):
                point = p.typed_point(model,k)
                self.assertTrue(model.is_feasible(point))
                self.assertEqual(min(p.slacks(model,point).values()),-coefficient*k)

    def test_nl_gate(self):
        m = p.build_restrained_model()
        u = p.abstract_point(m,8)
        self.assertNotIn(p.ELEVEN,p.slacks(m,u))
        self.assertGreaterEqual(min(p.slacks(m,u).values()),0)
        self.assertEqual(p.slacks(m,u,accept_nl=True)[p.ELEVEN],-8)
        with self.assertRaises(ValueError):
            p.rows(m,accept_nl=1)

    def test_moved(self):
        for published in (False,True):
            m=p.build_restrained_model(published_bound=published)
            for k in (23000000000,10**40):
                v=p.moved(m,k)
                self.assertTrue(m.is_feasible(v))
                self.assertFalse(m.phantom_sinks(v))
                self.assertGreaterEqual(min(p.slacks(m,v,accept_nl=True).values()),0)
                self.assertEqual(p.check_direction(m,v,p.moved(m,k+2)),{})

    def test_record(self):
        self.assertEqual(p.record(),json.loads(
            (Path(__file__).resolve().parents[1]/"notes/m7c-1.json").read_text()))
