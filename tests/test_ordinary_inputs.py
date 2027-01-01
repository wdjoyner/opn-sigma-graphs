import json
from math import gcd, isqrt
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from sigmagraph import ordinary_inputs as m


class OrdinaryInputs(TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1]/"notes/m7b-15-record.json"
        self.assertEqual(path.read_text(),json.dumps(m.record(),sort_keys=True,indent=2)+"\n")

    def test_scan(self):
        hits = {(ix,j):t for ix,j,t in m.gap()["hits"]}
        self.assertEqual(len(hits),30)
        for ix,r in enumerate(m.ROOTS):
            for j in range(1,1647,2):
                q = r+j*m.M
                self.assertEqual(m.F(q)%m.M,0)
                if pow(2,q,q)==2:
                    self.assertEqual(m.F(q)%hits[ix,j],0)
                else:
                    self.assertNotIn((ix,j),hits)

    def test_two_roles(self):
        self.assertEqual(m.F(40177)%7,0)
        self.assertEqual((40177+1)//2,20089)
        self.assertEqual(m.F(20089)%79,0)

    def test_order_tamper(self):
        with patch.dict(m.CHAIN,{m.A:(1,m.CHAIN[m.A][1])}):
            with self.assertRaises(ValueError):
                m.gap()

    def test_classes(self):
        survivors = [t for t in range(1,51871,6)
                     if gcd(t,5*7*13*19)==1 and gcd(m.F(t),7*13*19)==1]
        self.assertEqual(len(survivors),2560)
        self.assertEqual(m.gap()["classes"],len(survivors))

    def test_small_layers(self):
        for p in [7,13,19,31,37,43,61,67,73]:
            w = units = 0
            for q in range(1,10000,2):
                y = m.F(q)
                if y%p:
                    continue
                w += q
                while y%p==0:
                    y //= p
                    units += 1
                self.assertGreaterEqual(m.packing(w,p),units)

    def test_shift(self):
        w = count = 0
        for w in m.prefix():
            self.assertEqual(m.shifted(w-1),count)
            count += 1
            self.assertEqual(m.shifted(w),count)
        for j in range(m.TAIL,m.TAIL+34,2):
            for r in m.ROOTS:
                w += j*m.M+r
                self.assertEqual(m.shifted(w-1),count)
                count += 1
                self.assertEqual(m.shifted(w),count)

    def test_weight_case(self):
        self.assertEqual(m.bounds(10**6*m.M)["H_M"],103)
        self.assertEqual(m.bounds(1647*m.M)["H_M"],0)
        self.assertEqual(m.bounds(0),dict(H_M=0,J=0,K=0))

    def test_p_to_K(self):
        for w in [100,1000,30000,1000000]:
            result = m.bounds(w)
            for p in (3217,4001,6433,6437,100003,10000019):
                if p <= m.F(w):
                    units = m.packing(w,p)
                    self.assertLessEqual(units,result["J"])
                    self.assertLessEqual(p**units,m.M**result["K"])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            m.bounds(-1)

    def test_small_weight_K(self):
        # Referee finding: at W=245000 fifteen inputs at 3217 are allowed.
        result = m.bounds(245000)
        self.assertEqual(result["J"], 15)
        self.assertLessEqual(3217**result["J"], m.M**result["K"])

