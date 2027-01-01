"""M7b.11: necessary weighted cuts. All weights are exact integers."""
from math import isqrt


def primes(n):
    flags = bytearray(b"\x01") * (n+1)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return [x for x in range(2, n+1) if flags[x]]


def down(q, trial):
    """Factor just the downward part. trial contains all primes through q."""
    m = (q*q+q+1)//3
    edges = []
    for p in trial:
        if p*p > m:
            break
        while m % p == 0:
            edges.append(p)
            m //= p
    if 1 < m < q:
        edges.append(m)
    return edges, m > q


def scan(limit=20000):
    """Audit the local envelope and spacing using exact finite arithmetic."""
    trial = primes(limit)
    up = {}
    rows = []
    for q in trial:
        if q % 3 != 1:
            continue
        edges, rising = down(q, trial)
        m = (q*q+q+1)//3
        for t in edges:
            m //= t
            if t in up and q <= 2*t:
                raise ArithmeticError(("spacing", q, t, up[t]))
        if rising:
            if m in up:
                raise ArithmeticError(("collision", m))
            up[m] = q
        twice = sum(t if 2*t > q else 2*t for t in edges)
        if 3*twice > 5*q or (rising and 3*twice > 2*q):
            raise ArithmeticError(("weight", q))
        rows.append((q, twice, edges))
    if not rows:
        raise ValueError("empty scan")
    best = rows[0]
    for row in rows:
        if row[1]*best[0] > best[1]*row[0]:
            best = row
    return {"limit": limit, "sources": len(rows), "peak_q": best[0],
            "twice_weight": best[1], "targets": best[2]}


def screen(needed, roots, forced=(), rising=()):
    """roots must be complete or a certified superset of the split roots.

    All label inputs must already be certified split primes. forced is a
    subset of S, rising a subset with a certified larger target. Only a
    negative finding proves exclusion. No support completion is attempted.
    """
    roots, rising = set(roots), set(rising)
    known = set(forced) | rising
    if type(needed) is not int or any(type(t) is not int or t < 7 or t % 6 != 1
                                      for t in roots | known):
        raise ValueError("invalid count or split label")
    if len(known) > needed:
        return {"status": "excluded", "reason": "count"}
    # k distinct split primes weigh at least sum(6*i+1, i=1..k).
    for x in sorted({7} | known, reverse=True):
        lower = sum(t for t in known if t >= x)
        if x == 7:
            lower = max(lower, 3*needed**2+4*needed)
        lower += 3*sum(t for t in rising if t >= x)
        upper = 6*sum(t for t in roots if t >= x)
        if lower > upper:
            return dict(status="excluded", reason="weight",
                        threshold=x, lower=lower, upper=upper)
    return {"status": "unresolved"}


if __name__ == "__main__":
    import json
    print(json.dumps(scan(), indent=2, sort_keys=True))
