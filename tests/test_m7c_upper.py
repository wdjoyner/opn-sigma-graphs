import json
from pathlib import Path
from unittest import TestCase
from fractions import Fraction as R
from sigmagraph import m7c_upper as u


class Upper(TestCase):
    def test_boundary(self):
        for m in (0,1,10**19,10**50):
            n=u.bound(m)-u.OFFSET
            self.assertLessEqual(27**3*89**2*n**5,(2500*m)**3)
            self.assertGreater(27**3*89**2*(n+1)**5,(2500*m)**3)
        self.assertLess(u.bound(10**19),u.K)
        with self.assertRaises(ValueError):
            u.bound(-1)

    def test_pair(self):
        for i in range(2000,3001):
            x=R(i,6000)
            credit=R(33,1000) if x>=R(7,20) else 0
            cost=u.upper(x)+u.upper(R(334,1000)/x)/2-credit
            self.assertLess(cost,R(982,1000))

    def test_ray(self):
        from sigmagraph.m7c_paths import deficit
        m=u.build_restrained_model()
        for k in (8,10**12,10**50):
            v=u.point(m,k)
            self.assertTrue(m.is_feasible(v))
            self.assertFalse(m.phantom_sinks(v))
            self.assertEqual(deficit(m,v),0)

    def test_record(self):
        record=json.loads((Path(__file__).resolve().parents[1]/
                           "notes/m7c-6.json").read_text())
        self.assertEqual(record,dict(constants=u.constants(),ray=u.direction()))
