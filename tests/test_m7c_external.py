from unittest import TestCase
from fractions import Fraction as R
from pathlib import Path
import json
from sympy import cyclotomic_poly, factorint, n_order, totient, primerange
from sigmagraph import m7c_external as z


class External(TestCase):
    def test_record(self):
        expected=json.loads((Path(__file__).resolve().parents[1]/
                             "notes/m7c-7.json").read_text())
        self.assertEqual(z.record(),expected)

    def test_nonprimitive(self):
        for base in (3,13,37,61):
            for k in range(2,18):
                if base==3 and k%2==0:
                    continue
                bad=1
                val=int(cyclotomic_poly(k,base))
                for p,a in factorint(val).items():
                    if n_order(base,p)!=k:
                        bad*=p**a
                self.assertEqual(k%bad,0)
                self.assertGreater(2*val,base**int(totient(k)))

    def test_moment(self):
        self.assertEqual(z.external_moment_bound([7,7],[11]),4+27)
        with self.assertRaises(ValueError):
            z.external_moment_bound([11],[])
        for q in primerange(5,1000):
            if q%3!=2:
                continue
            res=z.external_moment_bound([], [q])
            self.assertLess((res-1)**3,(q*q+q+1)**2)
            self.assertGreaterEqual(res**3,(q*q+q+1)**2)

    def test_floor(self):
        for start in (2,13):
            floor=z.phi_floor(start,1000)
            for n in range(2,1000):
                if min(factorint(n))>=start:
                    self.assertGreaterEqual(R(int(totient(n)),n),floor)
