"""Index 241 under H=2: reduction to high 7.

The high-7 lemma (notes/index241-seven.md, tests/test_index241_seven.py)
completes the exclusion. Trees 3 to 41 are diagnostics only.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from math import gcd, isqrt, prod
import json

A = 553788718707122198751861425724478919
B = (3**241 - 1) // (2*A)
C = 15981149693647032827354630616211467717178531871733914073356997697
D = 83235154654411629309138701126101394360304853498614135798734363
E = 2117076534888276079228484588296144463406101239818091
G = 11989911423275605266439
# Sign and distinct prime divisors of n + sign.
CHAIN = {
    A: (-1, [769, 2619499501161329]),
    2619499501161329: (-1, [24475813847]),
    B: (1, [C]), C: (-1, [D]), D: (1, [E]),
    E: (-1, [208837595801, G]),
    G: (-1, [2065411, 5365433, 180323971]),
}
EXTRA = (110563, 116803, 119227, 125731, 151201, 293459, 319591,
         459257, 915769, 1177507, 1242217, 1534147, 1769041, 2847643,
         3256411, 3348577, 3655423, 4864429, 20515909, 127540261,
         134927809, 550413361, 2767631689, 16148168401)


def require(ok):
    if not ok:
        raise ValueError("certificate failed")


def trial(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def witness(n, sign, q, d):
    if sign == -1:
        return pow(d, n-1, n) == 1 and gcd(pow(d, (n-1)//q, n)-1, n) == 1
    if gcd(d*(1-d), n) != 1:
        return False

    def mul(x, y):
        a, b = x
        c, e = y
        return (a*c+d*b*e) % n, (a*e+b*c) % n

    def power(k):
        inv = pow(1-d, -1, n)
        z = ((1+d)*inv % n, 2*inv % n)
        v = (1, 0)
        while k:
            if k & 1:
                v = mul(v, z)
            z = mul(z, z)
            k //= 2
        return v

    a, b = power((n+1)//q)
    return power(n+1) == (1, 0) and gcd(a-1, b, n) == 1


def prove(n, log):
    if n not in CHAIN:
        require(n < 10**12 and trial(n))
        return
    sign, primes = CHAIN[n]
    require(sign != 1 or len(primes) == 1)
    require(n % 2 and sign in (-1, 1) and prod(set(primes)) > isqrt(n)+1)
    for q in primes:
        require(1 < q < n and (n+sign) % q == 0)
        prove(q, log)
        d = next((i for i in range(2, 100) if witness(n, sign, q, i)), None)
        require(d is not None)
        log.append([n, sign, q, d])


@cache
def pool():
    require(all(trial(p) for p in EXTRA))
    return tuple(p for p in range(5, 100000, 2) if trial(p)) + EXTRA


@cache
def factors(m):
    counts = Counter()
    for q in pool():
        while m % q == 0:
            counts[q] += 1
            m //= q
    return counts


def tree(k):
    # k=0 tests ordinary 7 with the high role elsewhere (A).
    start = Counter({7: 1})
    if k:
        start.update(factors((7**k-1)//6))
    stats = Counter()

    def walk(c, euler, done):
        stats["nodes"] += 1
        if any(v > 2 and not (q == 7 and k) and q != euler
               and (euler or q % 4 != 1 or q in done) for q, v in c.items()):
            stats["capacity"] += 1
            return
        lower = Fraction(3**241-1, 2*3**240)
        for q in c:
            ordinary_or_high = q != euler and (euler or q % 4 != 1 or q in done)
            lower *= Fraction(q*q+q+int(bool(ordinary_or_high)), q*q)
        if lower > 2:
            stats["abundance"] += 1
            return
        todo = c.keys() - done
        if not todo:
            stats["open"] += 1
            return
        q = min(todo)
        if not euler and q % 4 == 1:
            walk(c + factors((q+1)//2), q, done | {q})
        if c[q] <= 2:
            walk(c + factors(q*q+q+1), euler, done | {q})

    walk(start, 0, {7} if k else set())
    return dict(stats)


def record():
    log = []
    require(2*A*B == 3**241-1 and A != B)
    for q, v in [(A, 3), (B, 1)]:
        prove(q, log)
        require(q % 12 == 11 and pow(7, (q-1)//2, q) == q-1)
        require((q*q+q+1) % 7**(v+1) in range(7**v, 7**(v+1), 7**v))
    trees = {str(k): tree(k) for k in range(42) if not k or trial(k) and k > 2}
    require(all(not t.get("open") for t in trees.values()))
    return {"scope": "H=2, 241 divides f+1; reduction to high 7, completed by the high-7 lemma", "trees": trees,
            "witnesses": log}


if __name__ == "__main__":
    print(json.dumps(record(), indent=2, sort_keys=True))
