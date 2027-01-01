import json
from fractions import Fraction as R
from pathlib import Path
from unittest import TestCase

from sympy import primerange

from sigmagraph.m7c_capacity import T, cut, record
from sigmagraph.restricted import abstract_point, build_restrained_model
from sigmagraph.petrosian import petrosian_problem


class Capacity(TestCase):
    def test_scope(self):
        with self.assertRaises(ValueError):
            cut(petrosian_problem(typed=True)[0])

    def test_ray(self):
        for imported in (False,True):
            m = build_restrained_model(published_bound=imported)
            row = cut(m)
            v = m.vector(abstract_point(m,10**30))
            self.assertEqual(sum(a*v[i] for i,a in row.coefficients)-row.rhs,-1)
            self.assertEqual({m.variables[i] for i,a in row.coefficients},
                             {"ch:C1","ch:D1"})

    def test_tail(self):
        p = 13
        for b in range(1,12):
            r = T(p)
            self.assertEqual(r%12,1)
            self.assertGreater(r,3*p)
            self.assertGreater(r*r,2*3**b)
            self.assertGreaterEqual(r-p-1,47)
            self.assertGreater(r-p-1,r//2)
            p = r

    def test_plus(self):
        for q in primerange(11,300):
            if q%12 == 11:
                for E in primerange(13,500):
                    if E%12==1 and (q*q+q+1)%E==0:
                        self.assertEqual(pow(E,(q-1)//2,q),1)
                        for m in range(1,40,2):
                            self.assertNotEqual(pow(E,m,q),q-1)

    def test_arithmetic(self):
        result = record()
        self.assertEqual(result,json.loads(
            (Path(__file__).resolve().parents[1]/"notes/m7c-3.json").read_text()))
        head = R(3,2)*R(13,12)*R(11,10)*R(23,22)*R(61,60)*R(47,46)
        self.assertEqual(R(result["upper"]),head*R(1260,1252))
        self.assertLess(R(result["upper"]),R(197,100))
