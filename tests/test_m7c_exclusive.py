import json
import unittest
from pathlib import Path
from math import gcd
from sympy import factorint, primerange
from sigmagraph import m7c_exclusive as a


class Exclusive(unittest.TestCase):
    def test_blocks(self):
        for n in range(9,501,2):
            ell=min(factorint(n))
            if ell==n:
                continue
            d,l=a.split(n,int(ell))
            s=(3**d-1)//2
            z=sum(3**(i*d) for i in range(l))
            self.assertEqual(s*z,(3**n-1)//2)
            self.assertEqual(gcd(s,z),1)
            self.assertLess(s*s,z)
            if d>=8:
                self.assertGreater(s,12*n+1)

    def test_bad_blocks(self):
        for n,l in [(9,9),(15,5),(10,2),(17,17),(27,5)]:
            with self.assertRaises(ValueError):
                a.split(n,l)

    def test_arcs(self):
        a.verify(a.ARCS)
        with self.assertRaises(ArithmeticError):
            a.verify(a.ARCS[:-1])
        with self.assertRaises(ArithmeticError):
            a.verify(a.ARCS[:4]+[(13,797161,11)]+a.ARCS[5:])

    def test_classes(self):
        for d in primerange(59,300):
            residues=[k for k in range(1,12) if (1+k*d)%12==11]
            self.assertIn(residues,([2],[10]))
            for p in factorint((3**d-1)//2,limit=500):
                if p<10**6 and a.prime(int(p)):
                    self.assertEqual(p%d,1)
                    self.assertIn(p%12,(1,11))

    def test_record(self):
        data=json.loads((Path(__file__).resolve().parents[1]/
                         "notes/m7c-8.json").read_text())
        self.assertEqual(a.record(),data)
