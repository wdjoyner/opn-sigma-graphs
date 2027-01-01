from unittest import TestCase
from pathlib import Path
import json
from sigmagraph import index103_bounds as b


class Bounds(TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1]/"notes/m7b-14-record.json"
        self.assertEqual(json.loads(path.read_text()),b.record())

    def test_powers(self):
        for base in (3,3217,b.M):
            for j in range(1,13):
                self.assertEqual(b.fl(base,base**j-1),j-1)
                self.assertEqual(b.fl(base,base**j),j)

    def test_odd_classes(self):
        v = b.gap_certificate()
        self.assertEqual(v["fermat_failures"],147)
        self.assertEqual([row[1:] for row in v["absent_hits"]],
                         [[121,19],[141,7],[145,13]])
        for r in v["roots"]:
            for j in range(1,151,2):
                q = r+j*b.M
                self.assertTrue(pow(2,q,q)!=2 or
                                any(b.F(q)%l==0 for l in (7,13,19)))

    def test_lift(self):
        a,c = b.gap_certificate()["roots"]
        j,k = b.gap_certificate()["lift_digits"]
        x,y = a+j*b.M,c+k*b.M
        self.assertEqual(x+y,b.M**2-1)
        self.assertEqual(x*y%b.M**2,1)
        self.assertGreater(min(x,y),302*b.M)

    def test_gap(self):
        self.assertEqual(b.by_weight(b.GAP-1)["nonsplit"]["a"],2)
        self.assertEqual(b.by_weight(b.GAP)["nonsplit"]["a"],5)

    def test_m_boundary(self):
        for i in (1,2,3):
            n=103*b.M**i
            self.assertEqual(b.nonsplit(n,0)["m"],i+1)
            self.assertEqual(b.nonsplit(n-10000,0)["m"],i)

    def test_split_cap(self):
        for n in (102,500,10**12,10**90):
            for H,J in ((0,0),(103,7),(8,10**20)):
                u=b.split(n,H,J,100)["f"]-n
                limit=n+103*H+8+7*J
                self.assertLessEqual(7*3**u,limit+u)
                self.assertGreater(7*3**(u+1),limit+u+1)

    def test_nonsplit_scalar(self):
        for n in (102,10**12,103*b.M**2):
            for H in (0,1,10,500):
                u=b.nonsplit(n,H)["f"]-n+1
                self.assertGreaterEqual(3**u,b.M**(H+1+b.fl(b.M,(n+u+1)//103)))

    def test_negatives(self):
        with self.assertRaises(ValueError):
            b.by_weight(-1)
        with self.assertRaises(ValueError):
            b.split(10,-1,0,1)
