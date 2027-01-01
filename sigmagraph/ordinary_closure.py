"""M7b.10. Exact small-instance replay, Python standard library."""
from collections import Counter
from math import isqrt, prod


class Budget(Exception):
    """Trial division has not certified the remainder."""


def factor(n, limit):
    if n < 1:
        raise ValueError("positive integer required")
    out = Counter()
    d = 2
    while d*d <= n:
        if d > limit:
            raise Budget
        while n % d == 0:
            out[d] += 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] += 1
    return out


def sigma(q, b):
    return (q**(b+1)-1)//(q-1)


def descend(seed, exceptional, limit=10000):
    """Trusted split seed labels. Keep only decreasing split edges."""
    seen = set(seed)
    todo = list(seen)
    while todo:
        q = todo.pop()
        for t in factor(sigma(q, 2)//3, limit):
            if t < q and t not in exceptional and t not in seen:
                seen.add(t)
                todo.append(t)
    return sorted(seen)


def audit(f, r, a, p, e, limit=10000):
    """Check one proposed exceptional tuple. No global search cutoff."""
    if (len({3, r, p}) != 3 or min(r, p) < 5 or min(a, f) < 4
            or f % 2 or a % 2 or p % 4 != 1 or e < 1 or e % 4 != 1):
        raise ValueError("invalid Euler form")
    exc = {3: f, r: a, p: e}
    try:
        for q in (r, p):
            if factor(q, limit) != {q: 1}:
                raise ValueError("composite exceptional label")
        raw = prod(sigma(q, b) for q, b in exc.items())//2
        incoming = factor(raw, limit)
        T = sorted(q for q in incoming if q not in exc and q % 3 == 2)
        if any(incoming[q] != 2 for q in T):
            return {"status": "excluded", "reason": "nonsplit", "T": T}
        for q in T:
            incoming.update(factor(sigma(q, 2), limit))
        roots = sorted(set(incoming) - set(exc))
        roots = [q for q in roots if q % 3 == 1]
        needed = f - incoming[3]
        info = {"T": T, "roots": roots, "needed": needed}
        if len(roots) > needed:
            return dict(info, status="excluded", reason="root count")
        S = descend(roots, exc, limit)
        info["S"] = S
        if len(S) != needed:
            return dict(info, status="excluded", reason="split count")
        for q in S:
            incoming.update(factor(sigma(q, 2), limit))
        expected = Counter(exc)
        expected.update({q: 2 for q in S+T})
        if incoming != expected:
            return dict(info, status="excluded", reason="balance")
        return dict(info, status="perfect")
    except Budget:
        return {"status": "unresolved"}
