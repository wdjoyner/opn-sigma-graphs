"""M7b.8: conditional primality after stripping all possible small targets."""

from fractions import Fraction as F
from math import isqrt, prod

from . import restricted_h2_recursive as prior

t = prior.t
Y = prior.END
SCALE = prior.SCALE
PIN = "144259920c86e88b63e9b877a1460006d6112b366386b729abe6edf9acd07e07"
ABSENT = tuple(q for q in prior.primes(1500) if q not in (619, 1093))
SPLIT = tuple(q for q in ABSENT if q % 3 == 1)
HIGHS = {r for roles in prior.ROLES.values() for _, r in roles}


def viable(q):
    """Necessary tests when q is known to be a prime of N."""
    if q == 1 or q in HIGHS:
        return True
    if q % 4 == 1 and all((q + 1) % u for u in ABSENT):
        return True
    value = t.phi(q)
    return all(value % u for u in SPLIT)


def strike(mask, start, step):
    mask[start::step] = bytes(len(range(start, len(mask), step)))


def masks(retained, end):
    """Index i represents 2i+1. Keep ordinary sources and possible targets."""
    size = (end + 1) // 2
    prime = bytearray(b"\1") * size
    for q in range(3, isqrt(end) + 1, 2):
        if prime[q // 2]:
            strike(prime, q * q // 2, q)
    ordinary = prime.copy()
    _, roots = prior.graph(prior.LIMIT)
    for q, pair in roots.items():
        if q not in retained:
            for a in pair:
                strike(ordinary, (a if a % 2 else a + q) // 2, q)
    # Euler half cannot contain an absent prime.
    for q in ABSENT:
        strike(prime, q - 1, q)
    return ordinary, prime


def residuals(retained, end):
    """Strip all powers of allowed split primes <= end from candidate F(s)/3^b."""
    if end <= prior.LIMIT:
        raise ValueError("empty interval")
    ordinary, euler = masks(retained, end)
    start = (prior.LIMIT + 1) // 2
    values = {}
    i = start
    while (i := ordinary.find(b"\1", i)) != -1:
        s = 2 * i + 1
        values[s] = t.phi(s) // (3 if s % 3 == 1 else 1)
        i += 1

    def strip(q):
        a = next(x for b in range(2, q) if (x := pow(b, (q - 1) // 3, q)) != 1)
        for u in (a, q - 1 - a):
            first = (u if u % 2 else u + q) // 2
            for j in range(start + (first - start) % q, len(ordinary), q):
                if ordinary[j]:
                    s = 2 * j + 1
                    while values[s] % q == 0:
                        values[s] //= q

    for q in sorted(retained):
        strip(q)
    # Split primes >3 occur at odd-array indices divisible by three.
    for i in range(start + (-start) % 3, len(ordinary), 3):
        if ordinary[i] or (i % 2 == 0 and euler[i]) or 2 * i + 1 in HIGHS:
            strip(2 * i + 1)
    return values


def middle(retained, end):
    values = residuals(retained, end)
    acc = SCALE
    survivors = []
    for s, q in values.items():
        if q == 1 or (q > end and viable(q) and pow(2, q - 1, q) == 1):
            survivors.append(s)
            acc += (acc + s - 2) // (s - 1)
    return dict(
        before=len(values),
        after=len(survivors),
        digest=t.digest(survivors),
        units=sum(q == 1 for q in values.values()),
        rounded=acc,
    )


# Additional trial factors of cyclotomic values beyond the earlier cutoff.
EXTRA = (179827, 608989, 3227893, 222361)
Q11 = 8271964541879648991904246901
FACTORS = (2, 2, 5, 5, 11, 31, 41, 61, 619, 1031, 1811, 394811, 212561)
INDICES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def exponent_rows():
    if not all(t.prime(q) for q in EXTRA):
        raise ValueError("composite supplement")
    if not (all(t.prime(q) for q in FACTORS) and prior.prior.ext.prior.full_order(Q11, 2, FACTORS)):
        raise ValueError("order certificate")
    rows = []
    for d, roles in prior.ROLES.items():
        for p, r in roles:
            for b in (r, p):
                if not b:
                    continue
                excluded, trials = [], {}
                for k in INDICES:
                    layer = (b**k - 1) // (b - 1)
                    if b == p:
                        layer *= (b**k + 1) // (b + 1)
                    labels, rest = prior.supplemented(layer)
                    for q in (*EXTRA, Q11):
                        while rest % q == 0:
                            labels += (q,)
                            rest //= q
                    tree = t.replay(labels, p=p, r=r, factor_witnesses=prior.supplemented)
                    if not tree["live"]:
                        excluded.append(k)
                    trials[str(k)] = dict(
                        labels=labels,
                        unused=str(rest),
                        counts=tree["counts"],
                        digest=tree["transcript"],
                    )
                if 3 not in excluded:
                    raise ValueError("open third layer")
                rows.append(dict(d=d, p=p, r=r, base=b, excluded=excluded, trials=trials))
    return rows


# log threshold, sampling divisor, upper log in hundredths, two count constants
STEPS = ((32, 6, 180, 62, 37), (48, 8, 208, 57, 34), (80, 10, 231, 53, 32), (160, 12, 249, 50, 30))


def analytic():
    coeff = list(map(F, prior.analytic()["coefficients"]))
    counts = []
    for L, k, h, g, e in STEPS:
        ratio = F(1, 2) - F(h, 100 * L)
        bounds = [
            (1 + F(2, k * k)) / (c * ratio**2) + F(2 * L * L, k * 2 ** (L // 2)) for c in coeff
        ]
        if bounds[0] >= g or bounds[1] >= e or ratio * L < 10:
            raise ValueError("sampling constant")
        counts.append(list(map(str, bounds)))

    def integrate(column, start, first):
        answer = F(first, start)
        for row in STEPS:
            if row[0] > start:
                answer -= F(first - row[column], row[0])
                first = row[column]
        return answer

    uniform = [24 * integrate(3, 24, 67), 24 * integrate(4, 24, 40)]
    return dict(counts=counts, uniform=list(map(str, uniform)), remainder=str(integrate(4, 32, 37)))


def weights(levels):
    """All requested squarefree sums from one multiplicative sieve."""
    limit = max(levels)
    w = [SCALE] * (limit + 1)
    for q in [2, 3, *prior.primes(limit)]:
        rho = 3 if q % 3 == 1 else 1
        for i in range(q, limit + 1, q):
            w[i] = 0 if i % (q * q) == 0 else w[i] * rho // (q - rho)
    total, last = 0, 0
    for d in levels:
        total += sum(w[last + 1 : d + 1])
        yield total
        last = d


CAP = 350_000_000


def envelope(v, middle_product, cap):
    # Extend nine reviewed cumulative-count blocks to twenty.
    blocks = v["upper"]["blocks"]
    integrated = sum(F(b[3]) for b in blocks)
    levels = [isqrt(1600**2 << j) for j in range(9, 20)]
    extra = []
    for j, (d, w) in enumerate(zip(levels, weights(levels)), 9):
        a = Y << j
        g = F(w, SCALE) * F(616, 619) ** 2
        cost = (F(694, 1000) - F(Y, 2 * a)) / g + (2 * d + 2 * d * d / g) / (2 * a)
        integrated += cost
        extra.append([a, d, w, str(cost)])
    uniform = F(Y + 1, Y) * (integrated + F(analytic()["remainder"]))
    irregular = sum(F(b[3]) for b in blocks[:8]) + F(2 * cap, Y << 8)
    u = F(v["upper"]["regular"]) + F(Y + 1, Y) * irregular
    if not 0 < u < 1:
        raise ValueError("tail")
    small = max(b["rounded"] for b in v["branches"])
    base = F(3, 2) * F(619, 618) * F(3217, 3216) * F(small * middle_product, SCALE**2)
    upper = base * (1 + u + u * u / (2 * (1 - u / 3)))
    return dict(
        extra=extra, uniform_log=str(uniform), u=str(u), upper=str(upper), margin=str(2 - upper)
    )


def record(v):
    if t.digest(v) != prior.PIN:
        raise ValueError("M7b.7 record")
    mid = middle(set(v["retained"]), Y)
    upper = envelope(v, mid["rounded"], CAP)
    if F(upper["margin"]) <= 0 or mid["before"] != v["count"]:
        raise ValueError("open envelope")
    return dict(
        previous=prior.PIN,
        analytic=analytic(),
        exponents=exponent_rows(),
        extra=EXTRA,
        order=[Q11, 2, FACTORS],
        cap=CAP,
        middle=mid,
        upper=upper,
    )


def verify_sieve(value, v, u, p, *, accepted_premises=()):
    try:
        return (
            t.digest(value) == PIN
            and prior.verify_sieve(v, u, p, accepted_premises=accepted_premises)
            and t.canonical(value) == t.canonical(record(v))
        )
    except (TypeError, ValueError, ArithmeticError, KeyError):
        return False


if __name__ == "__main__":
    from pathlib import Path
    import json

    path = Path(__file__).parents[1] / "notes/m7b-7-arithmetic-record.json"
    print(t.canonical(record(json.loads(path.read_text()))))
