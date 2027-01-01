from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from pathlib import Path
from unittest import TestCase

from sigmagraph import weighted_abundancy as m


class Weighted(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = m.sums(100000)
        cls.data = m.record()

    def test_record(self):
        path = Path(__file__).resolve().parents[1]/"notes/m7b-12-arithmetic-record.json"
        self.assertEqual(m.canonical(), path.read_text())

    def test_independent_sums(self):
        # Strip the largest prime last in the multiplicative recurrence.
        largest = [0]*100001
        for p in range(2,len(largest)):
            if not largest[p]:
                for j in range(p,len(largest),p):
                    largest[j] = p
        weights = [0,m.SCALE]
        total = m.SCALE
        for j in range(2,len(largest)):
            p = largest[j]
            r = 3 if p % 3 == 1 else 1
            weights.append(0 if j % (p*p) == 0 else weights[j//p]*r//(p-r))
            total += weights[-1]
            self.assertEqual(total,self.w[j])

    def test_decimal_integrals(self):
        with localcontext() as ctx:
            ctx.prec = 60
            for key, res in self.data.items():
                a = D(m.Y)
                for d, weight, ceiling in res["rows"]:
                    g = D(weight)/10**18*(D(616)/619)**2
                    b = a*9/8
                    integral = ((b/a).ln()+(1/a-1/b)*(2*d*g+int(key)*d*d-m.Y))/g
                    self.assertLessEqual(integral,D(ceiling)/10**18)
                    a = b

    def test_thresholds(self):
        for k,cap,blocks in [(1,615000000,50),(2,440000000,47)]:
            self.assertLess(m.envelope(self.w,k,blocks,cap)[2],2)
            self.assertGreater(m.envelope(self.w,k,blocks,cap+5000000)[2],2)

    def test_no_silent_upgrade(self):
        self.assertGreater(m.envelope(self.w,2,50,615000000)[2],2)

    def test_cut(self):
        for key, res in self.data.items():
            d,w,x,z = res["cut"]
            g = F(w,10**18)*F(616,619)**2*F(2,3)
            def count(v):
                return 2*d+(F(v,3)+1+int(key)*d*d)/g
            direct = x*(res["cap"]+1)-z*count(z)-(x-z)*(count(x)+count(z))/2
            self.assertEqual(direct,m.cut(self.w,int(key),res["cap"]+1,d,x,z))
            self.assertEqual(direct//6,res["root_floor"])

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            m.check_inputs(b"{}",b"{}")
        with self.assertRaises(ValueError):
            m.envelope(self.w,0,47,1)
        with self.assertRaises(ValueError):
            m.exp_upper(F(1))

    def test_rounding(self):
        self.assertEqual(m.ceil_scaled(F(1,3)),333333333333333334)
        self.assertEqual(m.ceil_scaled(F(1,2)),500000000000000000)
