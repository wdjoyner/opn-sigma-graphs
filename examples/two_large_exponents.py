"""Check the finite implication H=2 and f>=8 => f>=240. Run from repo root
with python -m examples.two_large_exponents. No large interval sieve needed.
"""
from fractions import Fraction as F
from math import prod

from sigmagraph import restricted_h2_layers as tree
from sigmagraph import restricted_h2_sieve as first
from sigmagraph import restricted_h2_extended as second
from sigmagraph import restricted_h2_uniform as third
from sigmagraph import restricted_h2_recursive as fourth


def require(condition, subject):
    if not condition:
        raise ValueError(subject)


def check():
    # The layer routines verify prime witnesses, divisibility and branch coverage.
    first.proof43()
    rows = {}
    for d in first.DIVISORS:
        labels = tree.LAYERS[d]
        if d == 43:
            labels = (431, 380808546861411923)
        require(((3**d-1)//2) % prod(labels) == 0, d)
        require(d == 43 or all(map(tree.prime, labels)), d)
        rows[d] = tree.replay(labels)
    for group, indices in [(second.layers(), second.UNIFORM),
                           (third.layers(), third.UNIFORM),
                           (fourth.layers(), fourth.LAYERS)]:
        for d in indices:
            rows[d] = group[str(d)]
    require(len(rows) == 57 and not any(row["live"] for row in rows.values()), "layers")
    left = [n for n in range(9, 242, 2) if all(n % d for d in rows)]
    require(left == [13, 71, 103, 241], "coverage")
    print("Excluded divisors:", *sorted(rows))
    print("Remaining indices:", *left)

    # second.layers() has checked the five alternatives, fourth.layers()
    # has certified the additional trial divisors used below.
    for d in left[:-1]:
        layer = (3**d-1)//2
        for p, r in second.ROLES[d]:
            require(layer in (p, r) and r >= 619 and (not p or p > 1500), d)
            small = []
            for s in fourth.primes(1500):
                if s in (p, r):
                    continue
                trial = tree.replay([layer], seed=s, p=p, r=r,
                                    factor_witnesses=fourth.supplemented)
                if trial["live"]:
                    small.append(s)
            require(small == ([1093] if r == 398581 else []), (d, small))
            if not p:
                for q in fourth.primes(1500):
                    if q == r or q % 4 != 1:
                        continue
                    trial = tree.replay([layer], p=q, r=r,
                                        factor_witnesses=fourth.supplemented)
                    if not trial["live"]:
                        continue
                    # q = 2 mod 3. Neither 3 nor an ordinary prime supplies it.
                    require(q % 3 == 2 and pow(3, (q-1)//2, q) == q-1, q)
                    odd = q-1
                    while odd % 2 == 0:
                        odd //= 2
                    if pow(r, odd, q) == 1:
                        require(r % q == 1, q)
                        # q divides a+1. Drop the input from 3 for this test.
                        value = (r**q-1)//(r-1)
                        labels, _ = fourth.supplemented(value)
                        require(not tree.replay(labels, p=q, r=r,
                                                factor_witnesses=fourth.supplemented)["live"], q)
            print("d, p (0 free), r, small ordinary:", d, p, r, small)

    x, y, z = F(1, 24), F(1, 38), F(1501, 1500**2)
    total = 208*z + 2*F(1501, 1500)**2*(1/(1-x)/(1-y)-1-x-y)
    base = F(3, 2)*F(619, 618)*F(1501, 1500)*F(1093, 1092)
    require(0 < total < 1 and base/(1-total) < F(1763, 1000), "product")
    print("Upper bound:", base/(1-total))


if __name__ == "__main__":
    check()
