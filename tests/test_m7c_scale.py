from fractions import Fraction as R
from math import gcd, prod
from pathlib import Path
from unittest import TestCase
import json
from sympy import factorint

from sigmagraph import m7c_scale as s


def weight(d):
    factors=factorint(d)
    if any(v>1 for v in factors.values()):
        return R(0)
    return prod(1/s.loss([p])-1 for p in factors)


class Scale(TestCase):
    def test_record(self):
        data=json.loads((Path(__file__).resolve().parents[1]/
                         'notes/m7c-9.json').read_text())
        self.assertEqual(data,dict(numerical=s.numerical(),uniform=s.uniform()))

    def test_sieve(self):
        exact=sum(weight(d) for d in range(1,6001))
        floor=R(s.sums(6000)[-1],s.S)
        self.assertLessEqual(floor,exact)
        self.assertLess(exact-floor,R(1,10**10))

    def test_deletion(self):
        w=[weight(d) for d in range(1,301)]
        for j in [1,2,3,6,7,12,15,23,2*3*7*13,30*31*37]:
            retained=sum(x for d,x in enumerate(w,1) if gcd(j,d)==1)
            self.assertGreaterEqual(retained,sum(w)*s.loss(factorint(j)))

    def test_orders(self):
        for x in [3,13,37,61]:
            for j in range(2,20):
                for p in s.primerange(5,151):
                    if pow(x,j,p)!=1:
                        continue
                    d=next(i for i in range(1,j+1) if pow(x,i,p)==1)
                    if d==j:
                        self.assertEqual((p-1)%j,0)

    def test_uniform_thresholds(self):
        for L in [27,28,30,40,100]:
            exp=s.exp_bounds(R(3*L,5))[0]
            self.assertLess(10*L*R(13,6)*(1+L)*(1+3*L)/exp,R(15,100))
