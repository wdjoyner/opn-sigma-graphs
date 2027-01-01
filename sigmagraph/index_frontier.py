"""M7b.16: role trees for prime indices above 241 under H=2.

Standard library only. For each listed odd prime d the tree shows that d
cannot divide f+1, where f is the exponent of 3 in an odd perfect number
with exactly two nonspecial exponents at least four. The data file holds
prime factors of (3^d-1)/2, the extra trial primes and a primality
certificate for every prime above 10^10.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod
from pathlib import Path
import json

DATA = Path(__file__).resolve().parents[1] / "notes" / "m7b-16-certificates.json"
TRIAL = 10**10


def require(ok):
    if not ok:
        raise ValueError("certificate failed")


@cache
def data():
    raw = json.loads(DATA.read_text())
    rows = {int(d): tuple(v) for d, v in raw["rows"].items()}
    orders = {int(p): (b, tuple(fs)) for p, (b, fs) in raw["orders"].items()}
    return rows, tuple(raw["extra"]), orders


def certify(n, seen=None):
    """Trial division below TRIAL, otherwise an element of order n-1."""
    seen = set() if seen is None else seen
    if n in seen:
        return
    orders = data()[2]
    if n not in orders:
        require(2 <= n < TRIAL and all(n % i for i in range(2, isqrt(n)+1)))
    else:
        base, fs = orders[n]
        require(prod(fs) == n-1 and pow(base, n-1, n) == 1)
        for q in set(fs):
            require(pow(base, (n-1)//q, n) != 1)
            certify(q, seen)
    seen.add(n)


@cache
def pool():
    rows, extra, _ = data()
    small = [p for p in range(5, 100000, 2)
             if all(p % i for i in range(3, isqrt(p)+1, 2))]
    seen = set()
    for p in extra:
        require(p >= 100000)
        certify(p, seen)
    for labels in rows.values():
        for p in labels:
            certify(p, seen)
    return tuple(small) + tuple(sorted(set(extra)))


@cache
def factors(m):
    """Known prime factors of m other than 2 and 3. The cofactor is unused."""
    out = Counter()
    for q in pool():
        while m % q == 0:
            out[q] += 1
            m //= q
    return out


def tree(d, labels):
    """Exhaust the roles of the tracked labels when d divides f+1.

    Each label is high (one position, exponent at least four, nothing
    forced), special (one position, q = 1 mod 4, forces (q+1)/2) or
    ordinary (exponent two, forces q^2+q+1). The other high prime is 3.
    A branch closes on more than two inputs at a certainly ordinary label
    or on a lower abundancy product above two. Returns leaf counts.
    """
    stats = Counter()
    base = Fraction(3**d-1, 2*3**(d-1))

    def walk(c, high, special, role):
        stats["nodes"] += 1
        lower = base
        for q, v in c.items():
            r = role.get(q)
            fixed = r == "ordinary" or (r is None and high
                                        and (special or q % 4 == 3))
            if fixed and v > 2:
                stats["capacity"] += 1
                return
            if r == "high":
                lower *= Fraction((q**5-1)//(q-1), q**4)
            elif r == "ordinary" or (r is None and (special or q % 4 == 3)):
                lower *= Fraction(q*q+q+1, q*q)
            else:
                lower *= Fraction(q+1, q)
        if lower > 2:
            stats["abundance"] += 1
            return
        todo = [q for q in c if q not in role]
        if not todo:
            stats["open"] += 1
            return
        q = min(todo)
        if not high:
            walk(c, q, special, {**role, q: "high"})
        if not special and q % 4 == 1:
            walk(c + factors((q+1)//2), high, q, {**role, q: "special"})
        if c[q] <= 2:
            walk(c + factors(q*q+q+1), high, special, {**role, q: "ordinary"})

    walk(Counter(labels), 0, 0, {})
    return dict(stats)


def record():
    rows, extra, orders = data()
    pool()
    trees = {}
    for d, labels in sorted(rows.items()):
        require(d > 241 and d % 2 and all(d % i for i in range(3, isqrt(d)+1, 2)))
        m = (3**d-1)//2
        require(len(set(labels)) == len(labels) and all(m % p == 0 for p in labels))
        trees[str(d)] = tree(d, labels)
        require(not trees[str(d)].get("open"))
    return {"scope": "H=2; each listed prime d does not divide f+1",
            "extra": len(extra), "certificates": len(orders), "trees": trees}


if __name__ == "__main__":
    print(json.dumps(record(), indent=2, sort_keys=True))
