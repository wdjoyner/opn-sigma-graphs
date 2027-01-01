from decimal import Decimal as D, localcontext
import json
from math import isqrt
from pathlib import Path
import subprocess
import tempfile
from unittest import TestCase

from sigmagraph import high103_tail as h


def prime(n):
    return n > 1 and all(n % j for j in range(2,isqrt(n)+1))


def slow(end):
    # Independent small run using trial division, no root progressions.
    retained = set(map(int,h.seeds().split()))
    absent = [q for q in range(5,1501) if prime(q) and q not in (619,1093)]
    candidates = set()
    targets = set(retained)
    for s in range(100001,end+1,2):
        if not prime(s):
            continue
        m = s*s+s+1
        if s % 3 == 1:
            m //= 3
        allowed = True
        for d in range(7,100001,6):
            if d*d > m:
                break
            if m % d == 0:
                if d not in retained:
                    allowed = False
                    break
                while m % d == 0:
                    m //= d
        if m > 1 and m <= 100000 and m not in retained:
            allowed = False
        if allowed:
            candidates.add(s)
        if s%3 == 1 and (allowed or (s%4 == 1 and all((s+1)%u for u in absent))):
            targets.add(s)
    product = h.SCALE
    kept = units = 0
    for s in sorted(candidates):
        m = (s*s+s+1)//(3 if s%3==1 else 1)
        for t in targets:
            while m%t == 0:
                m //= t
        if m == 1:
            units += 1
        elif m <= end or pow(2,m-1,m) != 1:
            continue
        elif not (all((m*m+m+1)%u for u in absent)
                  or (m%4 == 1 and all((m+1)%u for u in absent))):
            continue
        kept += 1
        product += (product+s-2)//(s-1)
    return [end,len(candidates),kept,units,product]


class High103(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.exe = str(Path(cls.temp.name)/"run")
        subprocess.run(["g++","-std=c++17","-O3",str(h.ROOT/"sigmagraph/high103.cpp"),
                        "-o",cls.exe],check=True)
        cls.data = json.loads((h.ROOT/"notes/high103-record.json").read_text())

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_independent(self):
        for y in (111111,120000):
            self.assertEqual(h.run(self.exe,y),slow(y))

    def test_reference(self):
        self.assertEqual(h.run(self.exe,10**8),
                         [10**8,890748,241700,5605,1022702839214004794])

    def test_seeds(self):
        data = list(map(int,h.seeds().split()))
        self.assertEqual(len(set(data)),322)
        self.assertTrue(all(t<=100000 and t%3==1 and prime(t) for t in data))

    def test_tail(self):
        self.assertEqual(h.record(h.FINITE),self.data)

    def test_tamper(self):
        with self.assertRaises(ArithmeticError):
            h.record(h.FINITE[:-1]+[10**18])

    def test_independent_weights(self):
        maximum = max(b["rows"][-1][0] for b in self.data["bounds"].values())
        largest = [0]*(maximum+1)
        for p in range(2,maximum+1):
            if largest[p]==0:
                for i in range(p,maximum+1,p):
                    largest[i]=p
        vals = [0,h.SCALE]
        for j in range(2,maximum+1):
            p=largest[j]
            rho=3 if p%3==1 else 1
            vals.append(0 if j%(p*p)==0 else vals[j//p]*rho//(p-rho))
        for i in range(1,len(vals)):
            vals[i]+=vals[i-1]
        for b in self.data["bounds"].values():
            for d,w,_ in b["rows"]:
                self.assertEqual(w,vals[d])

    def test_decimal(self):
        with localcontext() as ctx:
            ctx.prec=70
            for name,b in self.data["bounds"].items():
                k=1 if name=="large_sieve" else 2
                a=D(h.Y)
                v=D(0)
                for d,w,c in b["rows"]:
                    g=D(w)/10**18*3214/3217
                    z=a*9/8
                    cost=((z/a).ln()+(1/a-1/z)*(2*d*g+k*d*d-h.Y))/g
                    self.assertLessEqual(cost,D(c)/10**18)
                    v+=cost
                    a=z
                u=D('0.000000457')+(1+1/D(h.Y))*(v+2*b["cap"]/a)
                base=D('1.5')*h.M/(h.M-1)*3217/3216*D('1.031441850772983347')*D('1.029534399049267753')
                self.assertLess(base*u.exp(),D(b["upper_ceiling"])/10**18)
                self.assertLess(b["upper_ceiling"],2*h.SCALE)

    def test_open(self):
        w=h.weights()
        for k,b,n in [(1,71,179),(2,66,116)]:
            self.assertGreater(h.envelope(w,h.FINITE[-1],k,b,n*10**9)["upper_ceiling"],
                               2*h.SCALE)
