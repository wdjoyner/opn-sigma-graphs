"""M7c.10. Exact constants and local opposite-root component checks."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd, isqrt
import json

from sympy import factorint, isprime


def check(value):
    if not value:
        raise ArithmeticError("M7c.10 consistency failure")


def primitive(sources):
    a, b = 1, 0
    for s in sources:
        a, b = a*s-b, a+(s+1)*b
    g = gcd(a, b)
    d = (a*a+a*b+b*b)//(g*g)
    return d//gcd(d, 3)


def components(sources):
    """Analyze actual local F-values. Does not assert perfectness or capacity."""
    sources = tuple(sources)
    if len(set(sources)) != len(sources) or any(
            s < 5 or not isprime(s) for s in sources):
        raise ValueError("distinct ordinary prime labels required")
    parent = {s:s for s in sources}

    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x

    groups = defaultdict(lambda: ([], []))
    for s in sorted(sources):
        for r, v in factorint(s*s+s+1).items():
            if r != 3:
                x = s % r
                groups[r][int(x > r-1-x)].extend([s]*v)
    edges, ends = [], []
    for r, (left, right) in sorted(groups.items()):
        for s, t in zip(left, right):
            check((s+t+1) % r == 0)
            parent[root(s)] = root(t)
            edges.append((s,t,r))
        ends.extend((s,r) for s in left[len(right):]+right[len(left):])
    parts = defaultdict(list)
    for s in sources:
        parts[root(s)].append(s)
    labels = defaultdict(list)
    for s,r in ends:
        labels[root(s)].append(r)
    from math import prod
    for key, part in parts.items():
        check(primitive(part) == prod(labels[key]))
    degrees = Counter(len(labels[key]) for key in parts)
    return dict(pairs=edges, residual=ends, counts=dict(degrees),
                cycles=len(edges)-len(sources)+len(parts))


def log_bounds(x):
    """Atanh expansion after removing powers of two, for integers x >= 1."""
    def base(y):
        z = (y-1)/(y+1)
        a = 2*sum(z**i/i for i in range(1,41,2))
        return a, a+2*z**41/(41*(1-z*z))
    k = x.bit_length()-1
    return tuple(k*a+b for a,b in zip(base(Q(2)),base(Q(x,2**k))))


def record():
    # Total angle < sqrt(3)/2 * log(4/3) corrected for finite f.
    check(3*(log_bounds(4)[1]-log_bounds(3)[0]+Q(2,3**21))**2 < Q(1,4))
    check(log_bounds(3)[0] > Q(1098,1000) and log_bounds(2)[1] < 1)
    lower = 650_000_000_000 * Q(1098,1000) - 1
    H, k, y, q = 6*10**18, 16*10**9, 10**20, 45*10**9
    check(log_bounds(H)[1] < 44 and 44*k < lower)
    tiny = isqrt(y)//2
    check(4*k*k > 10**21 and q*q+q+1 < 8*k*k)
    # Exclusive case with no nonsplit prime.
    cap = 8*10**20
    check(log_bounds(cap)[1] < 49 and 4*lower**2 > 49**2*cap)
    return dict(H_cap=H, singletons_strict=k,
                target_threshold=y, distinct_above_strict=(k-tiny)//2,
                residual_max_strict=4*k*k, nonsplit_max_strict=q,
                exclusive_without_Q_H_strict=cap)


if __name__ == "__main__":
    print(json.dumps(record(), indent=2, sort_keys=True))
