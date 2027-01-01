import json
from pathlib import Path
from unittest import TestCase
from sigmagraph import index103 as m


class Index103(TestCase):
    def test_record(self):
        path = Path(__file__).resolve().parents[1]/"notes/m7b-13-record.json"
        self.assertEqual(m.record(),json.loads(path.read_text()))

    def test_bad_divisor(self):
        with self.assertRaises(ArithmeticError):
            m.fixed(1129)

    def test_inputs(self):
        def valuation(n):
            v = 0
            while n % 7 == 0:
                n //= 7
                v += 1
            return v
        self.assertEqual([valuation(t*t+t+1) for t in (m.Q,1129)],[2,1])

    def test_direct_geometric(self):
        for b in [3,m.M]:
            pairs = m.restrictions(b)
            for k,q in pairs:
                self.assertTrue(m.prime(q))
                self.assertTrue(5 <= q <= 1500 and q not in (619,1093))
                self.assertEqual(((b**k-1)//(b-1)) % q,0)
                self.assertFalse(any(k % d == 0 for d,_ in pairs if k != d))

    def test_open(self):
        self.assertNotIn(5,dict(m.restrictions(m.M)))
        self.assertNotIn(103,dict(m.restrictions(3)))
        self.assertEqual(dict(m.restrictions(m.M))[103],103)

    def test_sensitivity(self):
        for k,j,cap in [(2,48,485000000),(1,51,685000000)]:
            self.assertLess(m.envelope(k,j,cap)["upper_ceiling"],2*10**18)
            self.assertGreater(m.envelope(k,j,cap+5000000)["upper_ceiling"],2*10**18)
