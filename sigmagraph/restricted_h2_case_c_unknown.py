"""M7b.3b.5d. Conditional replay, notes/m7b-3b-5d-design-report.md."""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod
import json

from .restricted_h2_case_c_euler97 import I, digest, factors, nextprime, phi, prime

PAIRS = ((13, 7), (13, 19), (13, 127), (61, 7), (61, 19), (97, 7))
LIMIT, DEGREE, GRID = 500, 10, 10**6
PREMISES = (
    'Euler form and exact odd valuation balance',
    'Nielsen 2015 omega >= 10 and M7a/M7b.1 classical small-support exclusions',
    'M7b.2 three-free exclusion',
    'M7b.3a f=4 exclusion and f=6 k=0 exclusion',
    'M7b.3c f=6 exclusion',
    'M7b.3b f=2 split and M7b.3b.2 Case A exclusion',
    'M7b.3b.3 Case C k=2 exclusion and Case B label reduction',
    'M7b.3b.4 Case B exclusion',
    'M7b.3b.5a Case C k=3 reduction including Euler 61 exclusion',
    'M7b.3b.5b Euler 97 and M7b.3b.5c Euler 13 exclusions and residual list',
)
RECORD_SHA256 = '3dad943d9235fadf6f9080a6e20af5486a4b165e31c0c4a9ced941a5ec7b22d0'


def forced(pair):
    r, s = pair
    return {q for q in (13, 61) if q < r} | {q for q in (7, 19) if q < s}


def closure(pair, p=None, seed=None):
    """p=None assumes Euler outside the seen set, until first encounter."""
    seen = forced(pair)
    done = seen.copy()
    inc = Counter(factors(phi(3)))
    for q in done:
        inc.update(factors(phi(q)))
    if seed is not None:
        seen.add(seed)
    base = I(3)*prod(I(q, 4) for q in pair)
    if p is not None:
        inc.update(factors((p+1)//2))
        base *= I(p, 1)

    def end(reason, **extra):
        return dict(seed=seed, seen=sorted(seen), expanded=sorted(done),
                    incoming=sorted(inc.items()), reason=reason, **extra)

    while True:
        seen.update(set(inc)-{3, *pair, p})
        O = {q for q in seen if q % 3 == 1}
        if 5 in seen:
            return end('five')
        if len(O) > 2 or inc[3] > 2:
            return end('U')
        if any(inc[q] > 2 for q in seen):
            return end('capacity')
        lo = base*prod(I(q) for q in seen)
        if lo > 2:
            return end('lower', lower=str(lo))
        if seen == done:
            return end('live', slots=2-len(O)+4-sum(inc[q] for q in O))
        q = min(seen-done)
        done.add(q)
        n = phi(q)
        if p is not None and len(O) == 2:
            # A residual prime must be a third ordinary residue-one label.
            for t in sorted({3, *pair, p, *O}):
                while n % t == 0:
                    inc[t] += 1
                    n //= t
            if n > 1:
                return end('outside', source=q, cofactor=n)
        else:
            inc.update(factors(n))


def seeds(pair, limit):
    small = [q for q in range(11, limit+1, 2) if prime(q)]
    candidates = set(small)
    rows = []
    for q in small:
        if q in forced(pair) or q in pair:
            continue
        row = closure(pair, seed=q)
        rows.append(row)
        candidates.update(row['seen'])
    return sorted(q for q in candidates if q % 12 == 1 and q not in (13, 61, 97)), rows


def envelope(r, s, degree, grid, minimum=11, *, variable=False):
    """For variable s the supplied value is a lower bound only."""
    Q = (*r, s)
    x = [F(isqrt(grid*grid//q)+1, grid) for q in Q]
    if not all(0 < z < 1 for z in x):
        raise ValueError('invalid rounding grid')
    C = F(minimum+1, minimum)**2
    head = unknown = F(0)
    sol = []
    powers = [[z**i for i in range(degree+1)] for z in x]
    for i in range(degree+1):
        for j in range(degree+1-i):
            for k in range(degree+1-i-j):
                w = powers[0][i]*powers[1][j]*powers[2][k]
                head += w
                if variable and k:
                    unknown += min(I(minimum)-1, C*w)
                    continue
                n = r[0]**i * r[1]**j * s**k
                t = (isqrt(4*n-3)-1)//2
                if t >= minimum and t % 6 == 5 and t % 5 and phi(t) == n:
                    sol.append(t)
    tail = C*(1/prod(1-z for z in x)-head)
    return sorted(sol), tail, unknown


def bound(pair, p, base, optional, m, degree, grid, extra=0):
    """Charge individually possible small labels together. Never debit their slots."""
    sol, tail, unknown = envelope(pair, p or m, degree, grid, m, variable=p is None)
    T = tail + unknown + sum(I(q)-1 for q in sol)
    A = I(3)*prod(F(q, q-1) for q in (*pair, p or m))
    A *= prod(I(q) for q in set(base['seen']) | set(optional))
    A *= I(m)**(base['slots']+extra)
    return dict(m=m, optional=sorted(optional), slots=base['slots']+extra,
                solutions=sol, tail=str(tail), unknown=str(unknown), T=str(T), A=str(A),
                margin=str(2-A/(1-T)) if 0 <= T < 1 else None,
                closed=0 <= T < 1 and A < 2*(1-T))


def replay(pair, limit, degree, grid, extra=0, *, trace=False):
    candidates, rows = seeds(pair, limit)
    free = [r['seed'] for r in rows if r['reason'] == 'live']
    initial = closure(pair)
    m = nextprime(limit)
    large = bound(pair, None, initial, free, m, degree, grid, extra)
    unresolved = [] if large['closed'] else ['complement']
    finite, bounds, stats = [], [], Counter()
    for p in candidates:
        base = closure(pair, p)
        stats[base['reason']] += 1
        trials = []
        if base['reason'] == 'live':
            for row in rows:
                t = row['seed']
                if t != p and (t in free or p in row['seen']):
                    trials.append(closure(pair, p, t))
            optional = [r['seed'] for r in trials if r['reason'] == 'live']
            result = bound(pair, p, base, optional, m, degree, grid, extra)
            bounds.append(dict(p=p, base=base, trials=len(trials), **result))
            if not result['closed']:
                unresolved.append(p)
        finite.append((p, factors((p+1)//2), base, trials))
    if trace:
        return rows, finite
    return dict(pair=pair, initial=initial, candidates=candidates, free=free,
                seed_stats=dict(Counter(r['reason'] for r in rows)), seed_sha256=digest(rows),
                complement=large, stats=dict(stats), finite_sha256=digest(finite),
                bounds=bounds, unresolved=unresolved)


def record(limit=LIMIT, degree=DEGREE, grid=GRID, extra=0):
    if (any(type(x) is not int for x in (limit, degree, grid, extra))
            or not 11 <= limit <= 500 or not 0 <= degree <= 20 or grid < 2 or extra < 0):
        raise ValueError('invalid parameters')
    cases = [replay(pair, limit, degree, grid, extra) for pair in PAIRS]
    complete = not any(c['unresolved'] for c in cases)
    return dict(scope='M7b.3b.5d conditional H=2', premises=PREMISES,
                limit=limit, degree=degree, grid=grid, extra=extra, cases=cases,
                complete_unknown=complete, conditional_v3_lower_bound=8 if complete else None)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'))


def verify_record(value, *, accepted_premises=()):
    try:
        if (PAIRS != ((13, 7), (13, 19), (13, 127), (61, 7), (61, 19), (97, 7))
                or (LIMIT, DEGREE, GRID) != (500, 10, 10**6)
                or digest(PREMISES) != '9e2fa20a877d61797a60127165191068093fc0cf08408b469315e47be4011c98'
                or not set(PREMISES) <= set(accepted_premises)
                or digest(value) != RECORD_SHA256):
            return False
        expected = record()
        return expected['complete_unknown'] and canonical(value) == canonical(expected)
    except (TypeError, ValueError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(canonical(record()))
