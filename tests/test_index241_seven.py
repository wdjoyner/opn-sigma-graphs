"""Standalone arithmetic checks for the high-7 lemma. Run without -O."""
from fractions import Fraction
from math import isqrt, prod

A = 553788718707122198751861425724478919
Q = 36490245061
R = 208513


def test_seven():
    # Prove A prime by successive order checks.
    links = {A: [769, 2619499501161329], 2619499501161329: [24475813847]}
    edges = [(A,Q), (Q,36919), (36919,R), (R,43**2), (43,631),
             (631,307), (307,43), (23,79), (79,43), (631,433),
             (433,37), (137,37), (137,73), (37,67), (67,31),
             (31,331), (331,5233), (5233,42073), (42073,19)]
    primes = {Q,R,36919,43,631,307,23,79,433,37,137,73,67,31,331,
              5233,42073,19,769,24475813847}
    for p in primes:
        assert p > 1 and all(p % i for i in range(2, isqrt(p)+1))
    from math import gcd
    for n in reversed(links):
        assert set(links[n]) <= primes
        assert prod(set(links[n])) > isqrt(n)
        assert pow(2,n-1,n) == 1
        for q in links[n]:
            assert (n-1) % q == 0
            assert gcd(pow(2,(n-1)//q,n)-1,n) == 1
        primes.add(n)
    assert (3**241-1) % (2*A) == 0
    assert all(p % 4 == 3 for p in (A,36919,43,631,307))
    assert (Q+1) % (2*23) == (R+1) % (2*137) == 0
    for u,v in edges:
        assert u in primes and (v in primes or v == 43**2)
        assert (u*u+u+1) % v == 0
    for extra in (23,73):
        ratio = Fraction(9841,6561)*Fraction(2801,2401)*prod(
            Fraction(t*t+t+1,t*t) for t in (19,31,37,67,extra))
        assert ratio > 2
        print(extra, ratio, float(ratio))


if __name__ == "__main__":
    test_seven()
