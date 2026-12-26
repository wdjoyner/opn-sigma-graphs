"""M7b.3b.3: fixed-support Case C, k=2, exact arithmetic replay.

Conditional on the reviewed reductions. No exceptional exponent cutoff,
LP inference, or assumed complete cyclotomic factorization.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
import json

ASSIGNMENTS = ((13, 7), (13, 19), (13, 127), (97, 7))
LIMIT = 300
DEGREE = 16
GRID = 10**6

# Status codes: absent, ordinary (exponent 2), high (even >=4), Euler.
ABSENT, ORDINARY, HIGH, EULER = range(4)


@lru_cache(None)
def factors(n):
    """Exact factors with multiplicity. Only integer inputs are cached."""
    if type(n) is not int or n < 1:
        raise ValueError('positive integer required')
    out = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d = 3 if d == 2 else d+2
    if n > 1:
        out.append(n)
    return tuple(out)


def prime(n):
    return type(n) is int and n >= 2 and factors(n) == (n,)


def I(q, a=2):
    return F(q**(a+1)-1, (q-1)*q**a)


def valuation(n, q):
    if n <= 0 or q < 2:
        raise ValueError('invalid valuation')
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def order(q, s):
    """Exact multiplicative order for distinct prime labels."""
    if q == s or not prime(q) or not prime(s):
        raise ValueError('distinct prime labels required')
    d = s-1
    for t in set(factors(d)):
        while d % t == 0 and pow(q, d//t, s) == 1:
            d //= t
    return d


def suppliers(p, r, s):
    """Potential positive incoming sources at a high residue-two label.

    Euler index is 2 mod 4; the nonspecial index is odd. 5 is absent.
    No source is required to contribute merely because it is eligible.
    """
    if (p, r) not in ASSIGNMENTS or s % 3 != 2 or s == 5 or not prime(s):
        raise ValueError('invalid Case C labels')
    d, h = order(p, s), order(r, s)
    # For admissible s>=11, order one is impossible: all prime factors
    # of p-1 and r-1 in these assignments are among 2, 3, 7.
    # For these four assignments ord_5(p)=4, ord_5(r) is even.
    # Hence the permitted index parities already avoid 5 at p and r.
    return tuple((q, m) for q, m, ok in
                 ((p, d, d % 4 != 0), (r, h, h % 2 == 1)) if ok)


def root(p, r):
    if (p, r) not in ASSIGNMENTS:
        raise ValueError('unknown pinned assignment')
    status = {3: ORDINARY, 5: ABSENT, p: EULER, r: HIGH,
              7: HIGH if r == 7 else ORDINARY}
    if r == 127:
        status[19] = ORDINARY
    if p == 97:
        status.update({13: ORDINARY, 61: ORDINARY})
    return status


def chain_facts():
    return {str(q): list(factors(q*q+q+1)) for q in (3, 7, 13, 19, 61)}


def regular_bound(Q, degree=None, grid=None):
    """Exact prefix and rational sum bound for s>=5, s=5 mod 6.

    Composites satisfying the residue filter are retained. All
    remaining degrees are covered by a convergent geometric tail.
    Resolve defaults at call time so record metadata matches the replay.
    """
    degree = DEGREE if degree is None else degree
    grid = GRID if grid is None else grid
    if (Q not in ASSIGNMENTS or type(degree) is not int or degree < 0
            or type(grid) is not int or grid < 2):
        raise ValueError('invalid bound parameters')
    p, r = Q
    x, y = (F(isqrt(grid*grid//q)+1, grid) for q in Q)
    if not (0 < x < 1 and 0 < y < 1):
        raise ValueError('invalid rounding grid')
    head, low, solutions = F(0), F(0), []
    for i in range(degree+1):
        for j in range(degree-i+1):
            head += x**i*y**j
            if i+j:
                n = p**i*r**j
                t = isqrt(4*n-3)
                s = (t-1)//2
                if t*t == 4*n-3 and t % 2 and s >= 5 and s % 6 == 5:
                    solutions.append((i, j, s))
                    low += I(s)-1
    tail = F(6,5)**2*(1/((1-x)*(1-y))-head)
    return tuple(solutions), low+tail


def _prime_labels(limit):
    # Padding does not assert any actual prime label is bounded.
    return tuple(q for q in range(7, limit+501, 2) if prime(q))


def replay(Q, limit=None, *, degree=None, grid=None):
    """Return terminal counts and every unresolved finite-search leaf.

    High-order witnesses are applied separately, after this search.
    The cutoff is on branching labels only. Forced labels can exceed it.
    """
    limit = LIMIT if limit is None else limit
    if Q not in ASSIGNMENTS or type(limit) is not int or limit < 7:
        raise ValueError('invalid replay parameters')
    p, r = Q
    initial = root(p, r)
    primes = tuple(q for q in _prime_labels(limit) if q not in initial)
    stop = sum(q <= limit for q in primes)
    _, T = regular_bound(Q, degree, grid)
    incoming, lower, upper = Counter(), F(1), F(1)
    for q, v in initial.items():
        if v == ORDINARY:
            incoming.update(factors(q*q+q+1))
            lower *= I(q)
            upper *= I(q)
        elif v == EULER:
            incoming.update(t for t in factors(q+1) if t != 2)
            lower *= I(q,1)
            upper *= F(q,q-1)
        elif v == HIGH:
            lower *= I(q,4)
            upper *= F(q,q-1)
    stats, leaves = Counter(), []

    def visit(i, status, inc, lo, up):
        stats['nodes'] += 1
        # Every forced label outside the fixed nonordinary support is
        # ordinary residue one: only F(q) and p+1 are expanded here.
        while True:
            o = tuple(t for t, v in status.items() if v == ORDINARY and t % 3 == 1)
            if len(o) > 2 or inc[3] > 2:
                stats['budget'] += 1
                return
            if any(status.get(t) == ABSENT for t in inc):
                stats['absent'] += 1
                return
            if any(inc[t] > 2 for t, v in status.items() if v == ORDINARY):
                stats['capacity'] += 1
                return
            pending = tuple(t for t in inc if t not in status)
            if any(t % 3 != 1 for t in pending):
                raise ArithmeticError('unexpected forced residue')
            if len(o)+len(pending) > 2:
                stats['pending'] += 1
                return
            if not pending:
                break
            t = min(pending)
            status = {**status, t: ORDINARY}
            lo *= I(t)
            up *= I(t)
            inc = inc.copy()
            n = t*t+t+1
            if len(o)+len(pending) == 2:
                # All ordinary residue-one slots are already known.
                # Strip their labels, 3 and Q exactly, without factoring
                # the possibly huge remaining cofactor.
                for v in (3, p, r, *o, *pending):
                    while n % v == 0:
                        inc[v] += 1
                        n //= v
                if n != 1:
                    stats['smooth'] += 1
                    return
            else:
                inc.update(factors(n))
        while i < stop and primes[i] in status:
            i += 1
        h = tuple(t for t, v in status.items() if v == HIGH and t % 3 == 2)
        if lo > 2:
            stats['lower'] += 1
            return
        slots = 1-len(h)+2-len(o)+4-sum(inc[t] for t in o)
        if slots < 0:
            raise ArithmeticError('negative slot count')
        fill = tuple(t for t in primes[i:] if t not in status)[:slots]
        if len(fill) != slots:
            raise ArithmeticError('insufficient prime padding')
        A = up*prod(F(t,t-1) for t in fill)
        if T < 1 and A < 2*(1-T):
            stats['upper'] += 1
            return
        if i == stop:
            stats['survive'] += 1
            leaves.append(dict(status=sorted((t,v) for t,v in status.items() if v),
                               lower=str(lo), finite_upper=str(A)))
            return
        q = primes[i]
        choices = (ABSENT, ORDINARY, HIGH) if q % 3 == 2 and not h and suppliers(p,r,q) else (ABSENT, ORDINARY)
        for v in choices:
            new = inc.copy()
            if v == ORDINARY:
                new.update(factors(q*q+q+1))
            lowfactor = I(q,4) if v == HIGH else I(q) if v == ORDINARY else F(1)
            upfactor = F(q,q-1) if v == HIGH else I(q) if v == ORDINARY else F(1)
            visit(i+1, {**status, q:v}, new, lo*lowfactor, up*upfactor)

    visit(0, initial, incoming, lower, upper)
    return dict(sorted(stats.items())), leaves


# Each row is (p, r, s, d, cyclotomic seeds, ordinary witness edges).
# The seeds divide sigma(p^(d-1)); no claim of complete factorization.
EXCLUSIONS = (
    (13,7,11,10,(30941,),((30941,(157,433,14083)),)),
    (13,19,23,11,(419,859),((419,(13537,)),)),
    (13,19,29,14,(22079,),((22079,(6871,70951)),)),
    (13,127,29,14,(22079,),((22079,(6871,70951)),)),
    (13,127,47,46,(1381,),()),
)


def witness(row):
    """Replay a single high-label exclusion; raise on invalid evidence."""
    p,r,s,d,seeds,edges = row
    if suppliers(p,r,s) != ((p,d),) or d <= 1:
        raise ValueError('Euler is not the sole possible supplier')
    # If b>=4 then b=v_s(p^d-1)+v_s(e+1), since d|s-1.
    v = valuation(p**d-1,s)
    seen = {q for q, status in root(p,r).items() if status} | {s}
    if not seeds or any(not prime(q) or (p**d-1)//(p-1)%q for q in seeds):
        raise ValueError('invalid cyclotomic seed')
    seen.update(seeds)
    for q, targets in edges:
        if q not in seen or q in (3,p,r,s) or not targets:
            raise ValueError('source is not known ordinary')
        if any(not prime(t) or (q*q+q+1)%t for t in targets):
            raise ValueError('invalid ordinary witness')
        seen.update(targets)
    ordinary_one = sorted(q for q in seen if q % 3 == 1 and q not in (p,r))
    if len(ordinary_one) <= 2:
        raise ValueError('no ordinary residue-one contradiction')
    return dict(p=p,r=r,s=s,order=d,base_valuation=v,
                min_index_valuation=max(0,4-v),seeds=list(seeds),
                edges=[[q,list(ts)] for q,ts in edges],ordinary_one=ordinary_one)


def record():
    proofs = [witness(row) for row in EXCLUSIONS]
    excluded = {(w['p'],w['r'],w['s']) for w in proofs}
    cases, unresolved = [], []
    for Q in ASSIGNMENTS:
        solutions,T = regular_bound(Q)
        stats,leaves = replay(Q)
        for leaf in leaves:
            high = [q for q,v in leaf['status'] if v == HIGH and q % 3 == 2]
            if len(high) != 1 or (*Q,high[0]) not in excluded:
                unresolved.append(dict(assignment=list(Q),leaf=leaf))
        cases.append(dict(assignment=list(Q),regular_solutions=solutions,
                          regular_bound=str(T),stats=stats,leaves=leaves))
    return dict(schema_version=1,limit=LIMIT,degree=DEGREE,grid=GRID,
                chains=chain_facts(),cases=cases,witnesses=proofs,unresolved=unresolved)


def verify_record(value):
    """Regenerate pinned arithmetic; not authentication or proof of coverage."""
    try:
        # Diagnostic parameter changes may be replayed, but are not the
        # pinned certificate even if every diagnostic leaf is excluded.
        if (LIMIT, DEGREE, GRID) != (300, 16, 10**6):
            return False
        expected = record()
        return (type(value) is dict and not expected['unresolved']
                and expected['chains'] == {'3':[13], '7':[3,19], '19':[3,127],
                                          '13':[3,61], '61':[3,13,97]}
                and all(order(p,5)==4 and order(r,5)%2==0 for p,r in ASSIGNMENTS)
                and factors(14)==(2,7) and factors(98)==(2,7,7)
                and all(F(c['regular_bound']) < 1 for c in expected['cases'])
                and json.dumps(value,sort_keys=True)==json.dumps(expected,sort_keys=True))
    except (ValueError,TypeError,KeyError,ArithmeticError):
        return False


if __name__ == '__main__':
    print(json.dumps(record(),indent=2))
