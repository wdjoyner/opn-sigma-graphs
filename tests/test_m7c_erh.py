import json
import unittest
from math import gcd

from sigmagraph import m7c_erh as E


class TestM7cErh(unittest.TestCase):
    def test_selberg_identity(self):
        # sum lam_d1 lam_d2 h([d1,d2]) = 1/G with signed weights
        for D in (30, 100, 400):
            ds, G, lam = E.weights(D)
            dens = {d: g/h for d, g, h, _ in ds}      # 2^omega/phi
            sign = {d: (-1)**len(ps)*la for (d, _, _, ps), la in zip(ds, lam)}

            def h(m):
                out = 1.0
                for p in E.split_primes(D):
                    if m % p == 0:
                        out *= 2/(p-1)
                return out
            q = sum(sign[a]*sign[b]*h(a*b//gcd(a, b)) for a in sign for b in sign)
            self.assertAlmostEqual(q, 1/G, places=12)
            self.assertAlmostEqual(dens[1], 1.0)
            self.assertLessEqual(max(lam), 1+1e-12)

    def test_li(self):
        self.assertAlmostEqual(E.li(10**11)/4118066400.6216, 1, places=10)

    def test_sieve_bound_on_primes(self):
        # primes in (10^5, 10^6] whose t^2+t+1 has no split factor <= 100
        n = 10**6
        mask = bytearray([1])*(n+1)
        mask[0] = mask[1] = 0
        for i in range(2, 1001):
            if mask[i]:
                mask[i*i::i] = bytes(len(mask[i*i::i]))
        for p in E.split_primes(100):
            a = next(pow(g, (p-1)//3, p) for g in range(2, p)
                     if pow(g, (p-1)//3, p) != 1)
            for r in (a, p-1-a):
                mask[r::p] = bytes(len(mask[r::p]))
        count = sum(mask[10**5+1:])
        self.assertLess(count, (E.li(n)-E.li(10**5))/E.table(100)["G"])

    def test_record(self):
        rec = E.record()
        self.assertEqual(rec, json.loads((E.NOTES/"m7c-5-erh.json").read_text()))
        K = {row["case"]: float(row["K"]) for row in rec["rows"]}
        self.assertGreater(K["ERH (Ernvall-Hytonen--Palojarvi)"], 1e13)
        self.assertGreater(K["no remainder up to sqrt(x)"], 1e17)


if __name__ == "__main__":
    unittest.main()
