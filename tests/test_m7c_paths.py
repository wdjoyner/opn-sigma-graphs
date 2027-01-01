import json
from pathlib import Path
from unittest import TestCase
from sympy import primerange, isprime
from sigmagraph import m7c_paths as m


class TestPaths(TestCase):
    def test_cover(self):
        self.assertEqual(m.paths([61,19,13,7,127,5419,31]),
                         [[7,19,127,5419],[13,61],[31]])
        for bad in ([7,7],[4],[11],[3]):
            with self.assertRaises(ValueError):
                m.paths(bad)

    def test_collisions(self):
        self.assertEqual(m.collisions(37,1),[(13,61,47)])
        for E in primerange(5,100):
            if E%4 != 1:
                continue
            for a in (1,2):
                d = E**a
                brute = []
                images = {m.F(p)//3:p for p in primerange(7,10*E+100)
                          if p%3==1 and p!=E}
                for q in primerange(5,2*d):
                    r,b = divmod(m.F(q),d)
                    if not b and q%3==2 and r in images and r!=E and isprime(r):
                        brute.append((images[r],r,q))
                self.assertEqual(m.collisions(E,a),sorted(brute))
                self.assertLessEqual(len(brute),2)

    def test_cost(self):
        slots = sorted([v for a in range(1,201)
                        for v in ([2*a]*2+([a]*2 if a%2 else []))])
        for n in range(401):
            self.assertEqual(m.energy(n),(sum(slots[:n])+1)//2)
            self.assertGreaterEqual(8*m.energy(n),n*n)

    def test_ray(self):
        model = m.build_restrained_model()
        for k in (4,6,8,20,22,24,10**30):
            v = m.relabel(model,k)
            self.assertTrue(model.is_feasible(v))
            self.assertEqual(m.slack(model,v),6-k)
            self.assertEqual(m.slack(model,v,("B2","C2")),8-k)
            self.assertEqual(m.slack(model,v,("B2",)),4+k)
            self.assertEqual(m.deficit(model,v),m.energy(k-2)-2*k)

    def test_record(self):
        self.assertEqual(m.record(), json.loads(
            (Path(__file__).resolve().parents[1]/"notes/m7c-2.json").read_text()))
