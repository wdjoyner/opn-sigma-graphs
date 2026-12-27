"""Conditional M7b.3b.5c replay. See notes/m7b-3b-5c-design-report.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import islice
from math import gcd, isqrt, prod
import json

from .restricted_h2_case_c_euler97 import I, digest, factors, nextprime, phi, prime

BRANCHES = (7, 19, 127)
EXPONENTS = (1, 21)  # exact, then lower bound
LIMIT, FIXED_LIMIT, DEGREE, GRID = 500, 800, 10, 10**6
# Pin coverage independently of the generator, including the seed and tree digests.
RECORD_SHA256 = '44f927ac70de6c60e8d9eafedbc741c82e1f614f38a1dc7f5aa25340e6bada92'
PREMISES = ('M7b.3b.5a Case C k=3 residual disjunction accepted',
            'M7b.3b.5b residual Euler-97 exclusion accepted')
SCOPE = 'H=2; v3(N)=2; Case C; k=3; Euler 13'


def paper():
    """Cyclotomic witnesses for gcd(e+1,105)=1 and the 191 obstruction."""
    layers = [14, phi(13), 13**2-13+1, (13**5-1)//12, (13**7+1)//14,
              (13**7-1)//12]
    expected = [(2, 7), (3, 61), (157,), (30941,), (7, 29, 22079), (5229043,)]
    chains = {3: (13,), 7: (3, 19), 19: (3, 127), 61: (3, 13, 97),
              157: (3, 8269), 30941: (157, 433, 14083), 433: (3, 37, 1693),
              29: (13, 67), 22079: (6871, 70951)}
    if ([factors(n) for n in layers] != expected or
            any(not prime(q) or factors(phi(q)) != fs for q, fs in chains.items())):
        raise ArithmeticError('chain mismatch')
    orders = {q: next(i for i in range(1, 191) if pow(q, i, 191) == 1)
              for q in (13, 7, 19, 31, 331)}
    if orders != {13: 95, 7: 10, 19: 190, 31: 38, 331: 190} or not prime(191):
        raise ArithmeticError('order mismatch')
    if next(e for e in range(5, 22, 4) if gcd(e+1, 105) == 1) != 21:
        raise ArithmeticError('exponent mismatch')
    return dict(layers=expected, chains={str(q): v for q, v in chains.items()},
                orders191={str(q): v for q, v in orders.items()})


def forced(r):
    return {q for q in BRANCHES if q < r}


def eligible(r, s):
    return s % 3 == 1 and s not in {13, r, *forced(r)} and prime(s)


def seed_data(r, limit):
    """Expand assuming s outside the seen set. Retain every free seed."""
    small = list(filter(prime, range(11, limit+1, 2)))
    candidates = {s for s in small if eligible(r, s)}
    fixed = forced(r)
    rows, free = [], []
    base = I(3)*I(13, 1)*I(r, 4)
    for t in small:
        if t in {13, r, *fixed}:
            continue
        seen, done = fixed | {t}, set()
        while True:
            if sum(q % 3 == 1 for q in seen) > 2:
                reason = 'U'
                break
            if base*prod(I(q) for q in seen) > 2:
                reason = 'lower'
                break
            if seen == done:
                reason = 'free'
                free.append(t)
                break
            q = min(seen-done)
            done.add(q)
            seen.update(set(factors(phi(q)))-{3, 13, r})
        candidates.update(s for s in seen-{t} if eligible(r, s))
        rows.append((t, sorted(seen), sorted(done), reason))
    return sorted(candidates), free, rows


def envelope(r, s, degree, grid, minimum=11, *, variable=False):
    """For variable s the supplied value is a lower bound only."""
    Q = (13, r, s)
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
                n = 13**i * r**j * s**k
                t = (isqrt(4*n-3)-1)//2
                if t >= minimum and t % 6 == 5 and t % 5 and phi(t) == n:
                    sol.append(t)
    tail = C*(1/prod(1-z for z in x)-head)
    return sorted(sol), tail, unknown


def all_large(r, free, limit, degree, grid):
    m = nextprime(limit)
    fixed = forced(r)
    # Each forced ordinary target has received one unit. Allow every
    # free seed simultaneously without taking any credit for its outgoing edges.
    slots = 2-len(fixed) + 4-len(fixed)
    A = I(3)*F(13, 12)*F(r, r-1)*prod(I(q) for q in fixed | set(free))
    A *= F(m, m-1)**(1+slots)
    sol, tail, unknown = envelope(r, m, degree, grid, m, variable=True)
    T = tail + unknown + sum(I(q)-1 for q in sol)
    return dict(m=m, slots=slots, solutions=sol, tail=str(tail), unknown=str(unknown),
                A=str(A), T=str(T), closed=0 <= T < 1 and A < 2*(1-T))


def fixed_search(r, s, e, limit, labels, sol, tail):
    """Status is zero for absence and otherwise the minimum exponent."""
    Q = (13, r, s)
    stats, leaves, trace = Counter(), [], []

    def end(reason, st, inc, **extra):
        stats[reason] += 1
        trace.append((reason, sorted(st.items()), sorted(inc.items()), extra))

    def visit(i, st, inc):
        stats['nodes'] += 1
        st, inc = st.copy(), inc.copy()
        while True:
            O = {q for q, a in st.items() if a == 2 and q % 3 == 1}
            W = set(inc)-set(st)
            if any(q % 3 != 1 for q in W):
                raise ArithmeticError('unexpected pending residue')
            if len(O | W) > 2 or inc[3] > 2:
                return end('U', st, inc)
            if any(st.get(q) == 0 for q in inc):
                return end('absent', st, inc)
            if e == 1 and inc[13] > 1:
                return end('Euler', st, inc)
            if any(inc[q] > 2 for q, a in st.items() if a == 2):
                return end('capacity', st, inc)
            if st.get(191) and s in (31, 331) and r in (7, 19):
                return end('order191', st, inc)
            if not W:
                break
            q = min(W)
            st[q] = 2
            n = phi(q)
            if len(O | W) == 2:
                for t in sorted({3, *Q, *O, *W}):
                    while n % t == 0:
                        inc[t] += 1
                        n //= t
                if n != 1:
                    return end('smooth', st, inc, cofactor=n)
            else:
                inc.update(factors(n))
        lo = prod(I(q, a) for q, a in st.items() if a)
        if lo > 2:
            return end('lower', st, inc, lower=str(lo))
        while labels[i] in st:
            i += 1
        slots = 2-len(O)+4-sum(inc[q] for q in O)
        pad = list(islice((q for q in labels[i:] if q not in st), slots))
        if len(pad) != slots:
            raise ArithmeticError('insufficient padding')
        A = prod(I(q, a) if a <= 2 else F(q, q-1) for q, a in st.items() if a)
        A *= prod(I(q) for q in pad)
        T = tail + sum(I(q)-1 for q in sol if q not in st)
        if 0 <= T < 1 and A < 2*(1-T):
            return end('upper', st, inc, pad=pad, A=str(A), T=str(T))
        q = labels[i]
        if q > limit:
            leaves.append(dict(status=sorted(st.items()), incoming=sorted(inc.items()),
                               lower=str(lo), A=str(A), T=str(T)))
            return end('open', st, inc, leaf=leaves[-1])
        visit(i+1, {**st, q: 0}, inc)
        inc.update(factors(phi(q)))
        visit(i+1, {**st, q: 2}, inc)

    st = {3: 2, 5: 0, 13: e, r: 4, s: 4}
    inc = Counter({13: 1, 7: 1})
    for q in forced(r):
        st[q] = 2
        inc.update(factors(phi(q)))
    visit(0, st, inc)
    return dict(s=s, e_min=e, solutions=sol, tail=str(tail), stats=dict(stats),
                leaves=leaves, transcript_sha256=digest(trace))


def finite_rows(r, candidates, fixed_limit, degree, grid):
    labels = list(filter(prime, range(11, fixed_limit+1001, 2)))
    for s in candidates:
        sol, tail, _ = envelope(r, s, degree, grid)
        for e in EXPONENTS:
            yield fixed_search(r, s, e, fixed_limit, labels, sol, tail)


def record(limit=LIMIT, fixed_limit=FIXED_LIMIT, degree=DEGREE, grid=GRID):
    if (any(type(v) is not int for v in (limit, fixed_limit, degree, grid))
            or not 11 <= limit <= LIMIT or not 11 <= fixed_limit <= FIXED_LIMIT
            or not 0 <= degree <= 20 or grid < 2):
        raise ValueError('invalid replay parameters')
    facts = paper()
    cases, unresolved = [], []
    for r in BRANCHES:
        cand, free, seeds = seed_data(r, limit)
        large = all_large(r, free, limit, degree, grid)
        if not large['closed']:
            unresolved.append(dict(r=r, kind='complement'))
        rows = list(finite_rows(r, cand, fixed_limit, degree, grid))
        stats = Counter()
        for row in rows:
            stats.update(row['stats'])
            if row['leaves']:
                unresolved.append(dict(r=r, kind='fixed', **row))
        cases.append(dict(r=r, candidates=cand, free=free, seed_count=len(seeds),
                          seed_sha256=digest(seeds), complement=large, stats=dict(stats),
                          searches=len(rows), finite_sha256=digest(rows)))
    return dict(scope=SCOPE, premises=list(PREMISES), limit=limit, fixed_limit=fixed_limit,
                degree=degree, grid=grid, paper=facts, cases=cases, unresolved=unresolved,
                complete_euler13=not unresolved, complete_case_c=False,
                outside_pairs=[(13, 7), (13, 19), (13, 127), (61, 7), (61, 19), (97, 7)])


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'))


def verify_record(value, *, accepted_premises=()):
    try:
        if (BRANCHES != (7, 19, 127) or EXPONENTS != (1, 21)
                or (LIMIT, FIXED_LIMIT, DEGREE, GRID) != (500, 800, 10, 10**6)
                or PREMISES != ('M7b.3b.5a Case C k=3 residual disjunction accepted',
                                'M7b.3b.5b residual Euler-97 exclusion accepted')
                or not set(PREMISES) <= set(accepted_premises)
                or digest(value) != RECORD_SHA256):
            return False
        expected = record()
        return not expected['unresolved'] and canonical(value) == canonical(expected)
    except (ValueError, TypeError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(canonical(record()))
