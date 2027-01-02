import json
from math import isqrt
from pathlib import Path
import unittest

from sigmagraph import m7c_chain as m


class ChainTests(unittest.TestCase):
    def test_record(self):
        file = Path(__file__).resolve().parents[1]/"notes"/"m7c-11.json"
        self.assertEqual(json.loads(json.dumps(m.record())), json.loads(file.read_text()))

    def test_support(self):
        for n,count in [(100000,41),(100003,42),(200000,608),(1000000,4884)]:
            self.assertEqual(m.support(n,block=4001),count)

    def test_ranges(self):
        for x in [99999,10**10]:
            with self.assertRaises(ValueError):
                m.support(x)

    def test_direct_weights(self):
        # Direct enumeration of forbidden residues at small primes.
        # Build squarefree weights in descending prime order.
        for b,d,reference in m.angular()[0]:
            w=[0]*(m.D+1)
            w[1]=m.S
            for p in reversed(m.primes(m.D)):
                if p==3:
                    continue
                if p<=4000:
                    inv=pow(d,-1,p)
                    values=[(a*a+a*b+b*b)*inv%p for a in range(p)]
                    v=sum(x==0 or (x*x+x+1)%p==0 for x in values)
                else:
                    v=2 if p%3==1 else 0
                for i in range(1,m.D//p+1):
                    if i%p:
                        w[p*i]=w[i]*v//(p-v)
            self.assertLess(abs(sum(w)-reference),10**7)

    def test_conservative_integral(self):
        # Use weaker weights and outward rounded interval lengths.
        h=68*10**9
        total=0
        for i in range(1,341):
            n=0
            for b,d,g in [(1,1,724),(1,3,848),(2,3,1917)]:
                if 30000*b*b>=d*i*i:
                    continue
                width=isqrt(d*h*h)+1-isqrt(3*(100*b*h)**2)//i+b
                n+=(4 if d==1 else 2)*((width//3+2+2*22000**2)*100//g)
            total+=max(0,16200000000-n)
        self.assertGreater(total,50*h)

    def test_top_inputs(self):
        # At T below 3t/2 the only two distinct possible sources
        # are the two complementary smaller roots.
        for t in m.primes(800):
            if t%3!=1:
                continue
            T=(3*t-2)//2
            possible=[p for p in m.primes(T) if p>=5 and (p*p+p+1)%t==0]
            for p in possible:
                self.assertNotEqual((p*p+p+1)%(t*t),0)
            if len(possible)>=2:
                self.assertEqual(len(possible),2)
                self.assertEqual(sum(possible),t-1)
                q=next(p for p in possible if p%3==2)
                self.assertGreater((q*q+q+1)//t,1)
