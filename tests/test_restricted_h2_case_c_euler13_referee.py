"""Independent referee tests for M7b.3b.5c (PR #23): Euler 13, Case C, k=3.

Written by the referee (Claude) from the design report's prose.  Expected
values are recomputed here with separate code: sympy factoring, primality
and orders (production uses trial division), a total-degree envelope with
bisection for F(t)=n, on-demand padding, and a separately written seed
closure and fixed-support search.  The production module is imported only
to be compared against.

Run:  python -m pytest tests/test_restricted_h2_case_c_euler13_referee.py -q

A passing run checks the Euler-13 exclusion conditional on the accepted
M7b.3b.5a reduction.  It does not re-prove that premise or its imports, and
it says nothing about the six unknown-Euler pairs.  Tests named "synthetic"
substitute made-up data to exercise a rule; they prove nothing about N.
"""
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import copy
import hashlib
import json

import pytest
from sympy import factorint, isprime, n_order, nextprime, primerange

from sigmagraph import restricted_h2_case_c_euler13 as m

RECORD = Path(__file__).resolve().parents[1] / 'notes' / 'm7b-3b-5c-arithmetic-record.json'
B0 = (7, 19, 127)
# Referee's own results.
SEEDS = {7: (90, {'U': 89, 'lower': 1}, [], 155, 112, 336056717948299),
         19: (89, {'U': 85, 'lower': 4}, [], 123, 81, 7210204801),
         127: (88, {'U': 84, 'lower': 3, 'free': 1}, [107], 73, 32, 147073)}
STATS = {7: {'Euler': 192, 'U': 655, 'absent': 581, 'lower': 7, 'nodes': 8850,
             'order191': 3, 'smooth': 2790, 'upper': 352},
         19: {'Euler': 148, 'U': 1870, 'absent': 871, 'capacity': 8, 'lower': 252,
              'nodes': 10866, 'order191': 2, 'smooth': 2126, 'upper': 279},
         127: {'Euler': 6, 'U': 1836, 'absent': 27, 'lower': 154, 'nodes': 4218, 'upper': 159}}


def F2(t):
    return t * t + t + 1


def ab(q, a=2):
    return Fr(sum(q**j for j in range(a + 1)), q**a)


def val(n, q):
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def dig(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def xq(q, B=10**6):
    return Fr(isqrt(B * B // q) + 1, B)


@lru_cache(None)
def fac(n):
    return tuple(sorted((int(p), e) for p, e in factorint(n).items()))


def forced(r):
    return {q for q in B0 if q < r}


def eligible(r, s):
    return s % 3 == 1 and s not in {13, r} | forced(r) and isprime(s)


# --------------------------------------------------------------------------
# Item 1.  Budget, Euler unit at 7, F(3) at 13, first-high ordering.
# --------------------------------------------------------------------------

def test_local_arithmetic():
    for q in primerange(5, 3000):
        f = factorint(F2(q))
        assert f.get(3, 0) == (1 if q % 3 == 1 else 0) and all(t % 3 == 1 for t in f if t != 3)
    for q in (13, 7, 19, 127, 31, 331, 61, 157):
        for a in range(1, 60):
            assert val(sum(q**j for j in range(a + 1)), 3) == val(a + 1, 3)
    assert F2(3) == 13 and factorint(F2(7)) == {3: 1, 19: 1} and factorint(F2(19)) == {3: 1, 127: 1}
    # 7 divides sigma(13^e) for every odd e, exactly once unless 7 | e+1.
    for e in range(1, 400, 4):
        sg = sum(13**j for j in range(e + 1))
        assert sg % 14 == 0 and val(sg, 7) == 1 + val((e + 1) // 2, 7)
        assert val(sg, 13) == 0
    # e = 1: sigma(13) = 14, so 13 || N receives its single unit from F(3).
    assert sum(13**j for j in range(2)) == 14


def test_first_high_ordering_and_overlaps():
    assert m.BRANCHES == B0 and [m.forced(r) for r in B0] == [set(), {7}, {7, 19}]
    # Some member of the chain 7 -> 19 -> 127 is high, else all three are ordinary.
    assert all(q % 3 == 1 for q in B0)
    # Each unordered pair inside the triple belongs to exactly one branch.
    homes = {frozenset(p): [r for r in B0 if set(p) - {r} and r == min(p, key=B0.index)]
             for p in ((7, 19), (7, 127), (19, 127))}
    assert homes == {frozenset((7, 19)): [7], frozenset((7, 127)): [7], frozenset((19, 127)): [19]}
    assert eligible(7, 19) and eligible(7, 127) and eligible(19, 127)
    assert not eligible(19, 7) and not eligible(127, 7) and not eligible(127, 19)   # earlier members
    assert eligible(127, 31) and eligible(19, 31)                                   # s may be below r
    for r in B0:
        for s in list(primerange(2, 2000)) + [336056717948299, 7210204801, 147073]:
            assert m.eligible(r, s) == eligible(r, s)
        assert not eligible(r, 13) and not eligible(r, r)


# --------------------------------------------------------------------------
# Item 2.  gcd(e+1, 105) = 1 and the obstruction at 191.
# --------------------------------------------------------------------------

def cyclo13(d):
    return {1: 12, 2: 14, 3: 183, 6: 157, 5: 30941, 10: 26521, 7: 5229043, 14: 4482037}[d]


def test_cyclotomic_values():
    assert 13**2 - 1 == cyclo13(1) * cyclo13(2)
    assert 13**6 - 1 == cyclo13(1) * cyclo13(2) * cyclo13(3) * cyclo13(6)
    assert 13**10 - 1 == cyclo13(1) * cyclo13(2) * cyclo13(5) * cyclo13(10)
    assert 13**14 - 1 == cyclo13(1) * cyclo13(2) * cyclo13(7) * cyclo13(14)
    assert factorint(183) == {3: 1, 61: 1} and isprime(157) and isprime(30941) and isprime(5229043)
    assert factorint(4482037) == {7: 1, 29: 1, 22079: 1}
    assert 30941 % 3 == 2 and 29 % 3 == 2 and 22079 % 3 == 2
    assert factorint(F2(61)) == {3: 1, 13: 1, 97: 1} and factorint(F2(157)) == {3: 1, 8269: 1}
    assert factorint(F2(30941)) == {157: 1, 433: 1, 14083: 1}
    assert factorint(F2(433)) == {3: 1, 37: 1, 1693: 1}
    assert factorint(F2(29)) == {13: 1, 67: 1} and factorint(F2(22079)) == {6871: 1, 70951: 1}
    # d | e+1 puts Phi_d(13) into sigma(13^e): checked directly for small e.
    for e in range(1, 60, 4):
        sg = sum(13**j for j in range(e + 1))
        for d in (2, 3, 6, 5, 10, 7, 14):
            if (e + 1) % d == 0:
                assert sg % cyclo13(d) == 0
    p = m.paper()
    assert p['layers'] == [[2, 7], [3, 61], [157], [30941], [7, 29, 22079], [5229043]] or \
        p['layers'] == [(2, 7), (3, 61), (157,), (30941,), (7, 29, 22079), (5229043,)]
    assert p['orders191'] == {'13': 95, '7': 10, '19': 190, '31': 38, '331': 190}


def ordinary_forced(r, s, mandatory, cap):
    """Residue-one ordinary labels forced when the primes in `mandatory` divide
    sigma(13^e).  s is a label or None (somewhere else).  Stops above cap."""
    Q = {13, r, s}
    present = set(forced(r)) | set(mandatory)
    done = set()
    while True:
        ordinary = present - Q
        one = {q for q in ordinary if q % 3 == 1}
        todo = sorted(q for q in ordinary - done if q < 10**6)
        if len(one) > cap or not todo:
            return one
        done.add(todo[0])
        present |= {p for p, _ in fac(F2(todo[0]))} - {3}


@pytest.mark.parametrize('d,cap', [(3, 1), (5, 2), (7, 2)])
def test_euler_index_is_prime_to_105(d, cap):
    # e+1 is even, so d | e+1 gives 2d | e+1 and Phi_d, Phi_2d both divide sigma(13^e).
    # Use exactly the factors the report uses (Phi_10 is not needed for d = 5).
    layers = {3: (3, 6), 5: (5,), 7: (7, 14)}[d]
    mandatory = {p for k in layers for p, _ in fac(cyclo13(k))} - {3, 7}
    # Every label that could conceivably be s: anything the chains ever reach, or none of them.
    universe = {None}
    for r in B0:
        universe |= ordinary_forced(r, None, mandatory, 99) | set(mandatory)
        for q in list(universe - {None}):
            if q < 10**6:
                universe |= {p for p, _ in fac(F2(q))} - {3, 13}
    universe = {q for q in universe if q is None or q % 3 == 1}
    assert len(universe) > 8
    for r in B0:
        for s in universe - {r} - forced(r):
            got = ordinary_forced(r, s, mandatory, cap)
            # cap = 2 - v3(e+1): the budget 2 = U + v3(e+1) + ... is exceeded.
            assert len(got) > cap, (d, r, s, got)


def test_exponent_split():
    assert [e for e in range(1, 60, 4) if gcd(e + 1, 105) == 1][:3] == [1, 21, 25]
    assert all(gcd(e + 1, 105) > 1 for e in (5, 9, 13, 17))
    assert m.EXPONENTS == (1, 21)
    for e in (21, 25, 37, 101):                       # I(13^e) increases with e
        assert ab(13, 21) <= ab(13, e) < Fr(13, 12)


def test_order_obstruction_at_191():
    assert isprime(191) and 191 % 3 == 2
    orders = {q: n_order(q, 191) for q in (13, 7, 19, 31, 331)}
    assert orders == {13: 95, 7: 10, 19: 190, 31: 38, 331: 190}
    # 191 is 2 mod 3: no F(q) of an ordinary label is divisible by it.
    assert all(F2(q) % 191 for q in range(1, 191))
    # High components have odd index; the Euler index is prime to 5.
    for q in (7, 19, 31, 331):
        assert orders[q] % 2 == 0
        assert all(sum(q**j for j in range(a + 1)) % 191 for a in range(2, 400, 2))
    assert orders[13] % 5 == 0
    for e in range(1, 600, 4):
        if gcd(e + 1, 105) == 1:
            assert sum(pow(13, j, 191) for j in range(e + 1)) % 191 != 0
    # Suppliers on the four supports are exactly 13, the high pair, nothing else.
    for r, s in ((7, 31), (7, 331), (19, 31), (19, 331)):
        assert eligible(r, s)


# --------------------------------------------------------------------------
# Item 3.  Seed closures and candidate lists.
# --------------------------------------------------------------------------

def referee_seed_data(r, L):
    small = [int(q) for q in primerange(11, L + 1)]
    cand = {s for s in small if eligible(r, s)}
    rows, free = [], []
    base = ab(3) * ab(13, 1) * ab(r, 4)
    for t in small:
        if t in {13, r} | forced(r):
            continue
        seen, done = forced(r) | {t}, set()
        while True:
            if sum(q % 3 == 1 for q in seen) > 2:
                why = 'U'
                break
            if base * prod((ab(q) for q in seen), start=Fr(1)) > 2:
                why = 'lower'
                break
            if seen == done:
                why = 'free'
                free.append(t)
                break
            q = min(seen - done)
            done.add(q)
            seen |= {p for p, _ in fac(F2(q))} - {3, 13, r}
        cand |= {s for s in seen - {t} if eligible(r, s)}
        rows.append((t, sorted(seen), sorted(done), why))
    return sorted(cand), free, rows


@pytest.fixture(scope='module')
def record():
    return json.loads(RECORD.read_text())


@pytest.fixture(scope='module')
def seeds():
    return {r: referee_seed_data(r, 500) for r in B0}


@pytest.mark.parametrize('r', B0)
def test_seed_closures(r, seeds, record):
    cand, free, rows = seeds[r]
    n, why, want_free, count, above, biggest = SEEDS[r]
    assert (len(rows), dict(Counter(x[3] for x in rows)), free) == (n, why, want_free)
    assert (len(cand), sum(s > 500 for s in cand), max(cand)) == (count, above, biggest)
    case = next(c for c in record['cases'] if c['r'] == r)
    assert case['candidates'] == cand and case['free'] == free and case['seed_count'] == n
    assert case['seed_sha256'] == dig(rows)                        # every closure row
    pc, pf, pr = m.seed_data(r, 500)
    assert (pc, pf) == (cand, free) and json.loads(json.dumps(pr)) == json.loads(json.dumps(rows))
    # Coverage: every non-fixed prime in [11, 500] is tried as an ordinary label.
    assert [x[0] for x in rows] == [q for q in primerange(11, 501) if q not in {13, r} | forced(r)]
    assert {s for s in primerange(11, 501) if eligible(r, s)} <= set(cand)
    for t, seen, done, reason in rows:
        assert set(done) <= set(seen) and t in seen and forced(r) <= set(seen)
        assert not {3, 13, r} & set(seen) and all(isprime(q) for q in seen)
        # every expanded label contributed all of its targets
        for q in done:
            assert {p for p, _ in fac(F2(q))} - {3, 13, r} <= set(seen)
        # a contradiction that holds whenever s is outside the seen set
        if reason == 'U':
            assert sum(q % 3 == 1 for q in seen) >= 3
        elif reason == 'lower':
            assert ab(3) * ab(13, 1) * ab(r, 4) * prod(ab(q) for q in seen) > 2
        else:
            assert seen == done and t == 107 and r == 127
        # ... so the actual s is among the eligible seen labels other than the seed
        if reason != 'free':
            assert {q for q in seen if q != t and eligible(r, q)} <= set(cand)


def test_candidate_totals_and_free_seed(seeds):
    assert sum(len(seeds[r][0]) for r in B0) == 351
    assert sum(sum(s > 500 for s in seeds[r][0]) for r in B0) == 225
    supports = {frozenset((r, s)) for r in B0 for s in seeds[r][0]}
    assert len(supports) == 351                                    # no support handled twice
    assert {frozenset(p) for p in ((7, 19), (7, 127), (19, 127))} <= supports
    assert F2(107) == 7 * 13 * 127 and 107 % 3 == 2
    # 107 is free only in the r=127 branch: elsewhere F(107) names 127 as s.
    assert 127 in seeds[7][0] and 127 in seeds[19][0] and seeds[127][1] == [107]
    # Above the cutoff there is one more source of this kind below 5000:
    # F(653) = 7 * 13^2 * 19^2 names no s when r is 19 or 127.  It is not a
    # seed (653 > 500).  In the complement it is an ordinary label above L that
    # sends a unit to the ordinary label 7, i.e. one of the irregular slots.
    # For r = 127 it cannot occur at all: 19 would receive three units.
    assert F2(653) == 7 * 13**2 * 19**2 and isprime(653) and 653 % 3 == 2
    found = {r: [int(t) for t in primerange(501, 5000)
                 if t % 3 == 2 and not {p for p, _ in fac(F2(t))} - {13, r} - forced(r)] for r in B0}
    assert found == {7: [], 19: [653], 127: [653]}
    assert 7 in forced(19) and val(F2(7), 19) + val(F2(653), 19) == 3


# --------------------------------------------------------------------------
# Item 4.  Envelope and the three unbounded complements.
# --------------------------------------------------------------------------

def referee_envelope(Q, m0, D=10, variable=False):
    x = [xq(q) for q in Q]
    C = Fr(m0 + 1, m0)**2
    head = unknown = Fr(0)
    sols, nvec = [], 0
    for d in range(D + 1):                           # by total degree
        for i in range(d + 1):
            for j in range(d - i + 1):
                k = d - i - j
                w = x[0]**i * x[1]**j * x[2]**k
                head += w
                if d == 0:
                    continue
                nvec += 1
                if variable and k:
                    unknown += min(ab(m0) - 1, C * w)
                    continue
                n = Q[0]**i * Q[1]**j * Q[2]**k
                lo, hi = 1, isqrt(n) + 1
                while lo < hi:                       # F is increasing: bisection
                    mid = (lo + hi) // 2
                    if F2(mid) < n:
                        lo = mid + 1
                    else:
                        hi = mid
                if F2(lo) == n and lo >= m0 and lo % 6 == 5 and lo % 5:
                    sols.append(lo)
    tail = C * (1 / prod(1 - z for z in x) - head)
    return sorted(sols), tail, unknown, nvec, x


def referee_complement(r, free, L, D=10):
    m0 = int(nextprime(L))
    f = forced(r)
    slots = (2 - len(f)) + (4 - len(f))              # each forced label already holds one unit
    A = (ab(3) * Fr(13, 12) * Fr(r, r - 1) * prod((ab(q) for q in f | set(free)), start=Fr(1))
         * Fr(m0, m0 - 1)**(1 + slots))
    sols, tail, unknown, _, _ = referee_envelope((13, r, m0), m0, D, variable=True)
    T = tail + unknown + sum((ab(q) - 1 for q in sols), Fr(0))
    return dict(m=m0, slots=slots, solutions=sols, tail=str(tail), unknown=str(unknown),
                A=str(A), T=str(T), closed=bool(0 <= T < 1 and A < 2 * (1 - T)))


@pytest.mark.parametrize('r,near', [(7, '1.90310234'), (19, '1.98023102'), (127, '1.99533137')])
def test_unbounded_complement(r, near, seeds, record):
    c = referee_complement(r, seeds[r][1], 500)
    case = next(x for x in record['cases'] if x['r'] == r)
    assert c == case['complement'] == m.all_large(r, seeds[r][1], 500, 10, 10**6)
    assert c['m'] == 503 and c['slots'] == {7: 6, 19: 4, 127: 2}[r] and c['solutions'] == []
    A, T = Fr(c['A']), Fr(c['T'])
    assert 0 < T < 1 and A < 2 * (1 - T) and abs(A / (1 - T) - Fr(near)) < Fr(1, 10**8)
    # Forced labels: one known unit each (Euler at 7, F(7) at 19).
    assert val(sum(13**j for j in range(2)), 7) == 1 and val(F2(7), 19) == 1
    want = ab(3) * Fr(13, 12) * Fr(r, r - 1) * Fr(503, 502)**(1 + c['slots'])
    for q in forced(r) | set(seeds[r][1]):
        want *= ab(q)
    assert A == want
    if r == 127:                                      # the free seed is paid for in full
        assert A == Fr(referee_complement(127, [], 500)['A']) * ab(107)
    # Rounding, zero vector, and the infinite remainder by partial sums.
    sols, tail, unknown, nvec, x = referee_envelope((13, r, 503), 503, variable=True)
    assert nvec == 285
    assert all(z * z * q > 1 and (z - Fr(1, 10**6))**2 * q <= 1 for z, q in zip(x, (13, r, 503)))
    C, w, N = Fr(504, 503)**2, max(x), 90
    two = [sum(x[0]**i * x[1]**(d - i) for i in range(d + 1)) for d in range(N + 1)]
    part = sum(sum(two[d - k] * x[2]**k for k in range(d + 1)) for d in range(11, N + 1))
    assert part < tail / C < part + w**(N + 1) * (N + 3)**2 / (1 - w)**3
    # Prefix vectors with a positive s exponent: each term is a valid bound for
    # any s >= 503 and any t >= 503, and there are 220 of them.
    z0 = ab(503) - 1
    assert sum(1 for d in range(1, 11) for i in range(d + 1) for j in range(d - i + 1) if d - i - j) == 220
    assert 0 < unknown <= 220 * z0
    for s in (503, 509, 147073, 10**9 + 7):
        assert x[2] * x[2] * s > 1
    for t in (503, 509, 10007):
        assert ab(t) - 1 <= z0 and (ab(t) - 1)**2 * F2(t) < C * C
    # Known-product vectors (k = 0): no admissible solution at or above 503.
    assert sols == []


@pytest.mark.parametrize('r,L,D,free,closed', [(127, 400, 10, [107], False), (127, 450, 10, [107], True),
                                               (7, 500, 0, [], False), (7, 500, 4, [], True),
                                               (19, 300, 10, [], False), (127, 500, 4, [107], False),
                                               (127, 500, 10, [11, 107], False)])
def test_complement_sensitivity(r, L, D, free, closed):
    assert referee_complement(r, free, L, D)['closed'] is closed
    assert m.all_large(r, free, L, D, 10**6) == referee_complement(r, free, L, D)


def test_envelope_inequalities():
    for t in range(11, 3000):
        z = Fr(t + 1, t * t)
        assert z * z * F2(t) < Fr(t + 1, t)**4 <= Fr(144, 121)**2 and ab(t) == 1 + z
        assert F2(t) < F2(t + 1) and (t + 1)**2 > F2(t)
    for zs in ([Fr(1, 3), Fr(1, 4), Fr(1, 5)], [Fr(3, 100)], [Fr(9, 10)]):
        assert prod(1 + z for z in zs) <= 1 / (1 - sum(zs))


# --------------------------------------------------------------------------
# Item 5.  The 702 fixed-support trees.
# --------------------------------------------------------------------------

PRIMES = [int(q) for q in primerange(11, 4000)]


class Search:
    """Fixed-support search written from Section 6 of the report."""

    def __init__(self, r, s, e, sols, tail, limit=800, order=(0, 2), strip=True, use191=True):
        self.r, self.s, self.e, self.limit = r, s, e, limit
        self.order, self.strip, self.use191 = order, strip, use191
        self.Q, self.sols, self.tail = (13, r, s), sols, tail
        self.stats, self.trace, self.leaves = {'nodes': 0}, [], []

    def end(self, why, st, inc, **extra):
        self.stats[why] = self.stats.get(why, 0) + 1
        self.trace.append((why, sorted(st.items()), sorted(inc.items()), extra))

    def run(self):
        st = {3: 2, 5: 0, 13: self.e, self.r: 4, self.s: 4}
        inc = {13: 1, 7: 1}                           # F(3) = 13;  7 || sigma(13^e)
        for q in forced(self.r):
            st[q] = 2
            for p, a in fac(F2(q)):
                inc[p] = inc.get(p, 0) + a
        self.go(0, st, inc)
        return self

    def go(self, i, st, inc):
        r, s, e, Q = self.r, self.s, self.e, self.Q
        self.stats['nodes'] += 1
        st, inc = dict(st), dict(inc)
        while True:
            one = {q for q, a in st.items() if a == 2 and q % 3 == 1}
            pend = set(inc) - set(st)
            assert all(q % 3 == 1 for q in pend)
            if len(one | pend) > 2 or inc.get(3, 0) > 2:
                return self.end('U', st, inc)
            if any(st.get(q) == 0 for q in inc):
                return self.end('absent', st, inc)
            if e == 1 and inc.get(13, 0) > 1:
                return self.end('Euler', st, inc)
            if any(inc.get(q, 0) > 2 for q, a in st.items() if a == 2):
                return self.end('capacity', st, inc)
            if self.use191 and st.get(191) and s in (31, 331) and r in (7, 19):
                return self.end('order191', st, inc)
            if not pend:
                break
            q = min(pend)
            st[q] = 2
            n = F2(q)
            if len(one | pend) == 2 and self.strip:
                for t in sorted({3, *Q} | one | pend):
                    while n % t == 0:
                        inc[t] = inc.get(t, 0) + 1
                        n //= t
                if n != 1:
                    return self.end('smooth', st, inc, cofactor=n)
            else:
                for p, a in fac(n):
                    inc[p] = inc.get(p, 0) + a
        lo = prod((ab(q, a) for q, a in st.items() if a), start=Fr(1))
        if lo > 2:
            return self.end('lower', st, inc, lower=str(lo))
        while PRIMES[i] in st:
            i += 1
        slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one)
        assert slots >= 0
        pad, j = [], i
        while len(pad) < slots:
            if PRIMES[j] not in st:
                pad.append(PRIMES[j])
            j += 1
        A = (prod((ab(q, a) if a <= 2 else Fr(q, q - 1) for q, a in st.items() if a), start=Fr(1))
             * prod((ab(q) for q in pad), start=Fr(1)))
        T = self.tail + sum((ab(q) - 1 for q in self.sols if q not in st), Fr(0))
        if 0 <= T < 1 and A < 2 * (1 - T):
            return self.end('upper', st, inc, pad=pad, A=str(A), T=str(T))
        q = PRIMES[i]
        if q > self.limit:
            leaf = dict(status=sorted(st.items()), incoming=sorted(inc.items()),
                        lower=str(lo), A=str(A), T=str(T))
            self.leaves.append(leaf)
            return self.end('open', st, inc, leaf=leaf)
        for v in self.order:
            st2, inc2 = dict(st), dict(inc)
            st2[q] = v
            if v == 2:
                for p, a in fac(F2(q)):
                    inc2[p] = inc2.get(p, 0) + a
            self.go(i + 1, st2, inc2)

    def row(self):
        return dict(s=self.s, e_min=self.e, solutions=self.sols, tail=str(self.tail),
                    stats=self.stats, leaves=self.leaves, transcript_sha256=dig(self.trace))


def all_searches(r, cand, **kw):
    out = []
    for s in cand:
        sols, tail, _, nvec, _ = referee_envelope((13, r, s), 11)
        assert nvec == 285
        for e in (1, 21):
            out.append(Search(r, s, e, sols, tail, **kw).run())
    return out


@pytest.fixture(scope='module')
def trees(seeds):
    return {r: all_searches(r, seeds[r][0]) for r in B0}


@pytest.mark.parametrize('r', B0)
def test_fixed_support_trees_reproduce_the_record(r, trees, seeds, record):
    case = next(c for c in record['cases'] if c['r'] == r)
    rows = [S.row() for S in trees[r]]
    total = Counter()
    for row in rows:
        total.update(row['stats'])
    assert dict(total) == STATS[r] == case['stats']
    assert len(rows) == 2 * len(seeds[r][0]) == case['searches']
    assert all(not row['leaves'] for row in rows)
    assert [(x['s'], x['e_min']) for x in rows] == [(s, e) for s in seeds[r][0] for e in (1, 21)]
    assert dig(rows) == case['finite_sha256']       # includes all 2|cand| transcript digests
    for S in trees[r]:                                # binary trees: terminals = (nodes+1)/2
        assert sum(v for k, v in S.stats.items() if k != 'nodes') == (S.stats['nodes'] + 1) // 2


def test_totals(trees):
    assert sum(len(v) for v in trees.values()) == 702
    assert sum(S.stats['nodes'] for v in trees.values() for S in v) == 23934
    stops = {(S.r, S.s, S.e): S.stats['order191'] for v in trees.values() for S in v if 'order191' in S.stats}
    assert stops == {(7, 31, 21): 2, (7, 331, 21): 1, (19, 31, 21): 1, (19, 331, 21): 1}
    assert sum(stops.values()) == 5


@pytest.mark.parametrize('r', B0)
def test_every_terminal_is_a_valid_contradiction(r, trees):
    worst = Fr(0)
    for S in trees[r]:
        s, e = S.s, S.e
        for why, status, incoming, extra in S.trace:
            st, inc = dict(status), dict(incoming)
            assert st[3] == 2 and st[5] == 0 and st[13] == e and st[r] == 4 and st[s] == 4
            assert all(st[q] == 2 for q in forced(r))
            ordinary = [q for q, a in st.items() if a == 2]
            one = {q for q in ordinary if q % 3 == 1}
            pend = set(inc) - set(st)
            # Known incoming is genuine: one unit at 7 from the Euler factor and
            # the full factorization of F(q) for every ordinary label assigned.
            want = Counter({7: 1})
            for q in ordinary:
                want.update(dict(fac(F2(q))))
            if why == 'smooth':
                assert all(inc.get(q, 0) <= want[q] for q in inc)
                allowed = {3, 13, r, s} | one | pend
                assert extra['cofactor'] > 1 and all(extra['cofactor'] % q for q in allowed)
                assert len(one | pend) == 2
            else:
                assert inc == dict(want)
            if why == 'U':
                assert len(one | pend) > 2 or inc.get(3, 0) > 2
            elif why == 'absent':
                assert any(st.get(q) == 0 for q in inc)
            elif why == 'Euler':
                assert e == 1 and inc[13] >= 2
            elif why == 'capacity':
                assert any(inc.get(q, 0) > 2 for q in ordinary)
            elif why == 'order191':
                assert st[191] == 2 and (r, s) in ((7, 31), (7, 331), (19, 31), (19, 331))
            elif why == 'lower':
                lo = prod(ab(q, a) for q, a in st.items() if a)
                assert lo == Fr(extra['lower']) > 2
            elif why == 'upper':
                assert not pend and len(one) <= 2
                slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one)
                pad, q = [], 7
                while len(pad) < slots:              # smallest primes with no status at all
                    q = int(nextprime(q))
                    if q not in st:
                        pad.append(q)
                assert pad == extra['pad']
                A = (prod(ab(q, a) if a <= 2 else Fr(q, q - 1) for q, a in st.items() if a)
                     * prod((ab(q) for q in pad), start=Fr(1)))
                T = S.tail + sum((ab(q) - 1 for q in S.sols if q not in st), Fr(0))
                assert A == Fr(extra['A']) and T == Fr(extra['T']) and 0 <= T < 1 and A < 2 * (1 - T)
                worst = max(worst, A / (1 - T))
            elif why != 'smooth':
                raise AssertionError(why)
            if e == 21:
                assert why != 'Euler'
    # The closest upper bounds are very close to 2, and strictly below it.
    near = Fr({7: '1.99995611', 19: '1.99999131', 127: '1.99998639'}[r])
    assert abs(worst - near) < Fr(1, 10**8) and worst < 2


@pytest.mark.parametrize('kwargs', [dict(order=(2, 0)), dict(strip=False), dict(limit=1000)])
def test_other_branch_orders_reach_the_same_conclusion(kwargs, seeds):
    for r in B0:
        runs = all_searches(r, seeds[r][0], **kwargs)
        assert all(not S.leaves for S in runs)
        assert sum(S.stats['nodes'] for S in runs) == STATS[r]['nodes']


def test_order_rule_is_needed_on_three_supports(seeds):
    left = []
    for r in (7, 19):
        for S in all_searches(r, [31, 331], use191=False):
            if S.leaves:
                left.append((r, S.s, S.e))
    assert left == [(7, 31, 21), (7, 331, 21), (19, 31, 21)]


# --------------------------------------------------------------------------
# Item 6.  Weaker parameters and synthetic exercises.
# --------------------------------------------------------------------------

def test_scan_limit_600_leaves_one_leaf():
    sols, tail, _, _, _ = referee_envelope((13, 19, 331), 11)
    S = Search(19, 331, 21, sols, tail, limit=600).run()
    assert len(S.leaves) == 1 and S.stats.get('order191') == 1
    leaf = S.leaves[0]
    present = [q for q, a in leaf['status'] if a]
    assert present == [3, 7, 13, 19, 31, 331]
    assert Fr(leaf['A']) == Fr(1777393960666197758114113, 888122003028556503733680) > 2
    rows = list(m.finite_rows(19, [331], 600, 10, 10**6))
    assert rows[1]['leaves'] == [leaf] and rows[1]['transcript_sha256'] == dig(S.trace)
    assert rows[0]['leaves'] == []
    full = Search(19, 331, 21, sols, tail).run()
    assert full.stats['nodes'] == 285 and not full.leaves


def test_weak_record_is_reported_and_rejected():
    weak = m.record(19, 11, 3)
    kinds = Counter(u['kind'] for u in weak['unresolved'])
    assert kinds['complement'] >= 1 and kinds['fixed'] > 0
    assert weak['complete_euler13'] is False and weak['complete_case_c'] is False
    assert m.verify_record(weak, accepted_premises=m.PREMISES) is False
    for bad in ((10, 800, 10, 10**6), (501, 800, 10, 10**6), (500, 801, 10, 10**6),
                (500, 800, 21, 10**6), (500, 800, 10, 1), (500.0, 800, 10, 10**6)):
        with pytest.raises(ValueError):
            m.record(*bad)


def test_synthetic_seed_rules(monkeypatch):
    real = m.phi
    # a made-up F(11) supported on {7, 13}: a free seed in the r=7 branch
    monkeypatch.setattr(m, 'phi', lambda q: 7 * 13 if q == 11 else real(q))
    cand, free, rows = m.seed_data(7, 11)
    assert free == [11] and rows == [(11, [11], [11], 'free')]
    assert m.all_large(7, free, 500, 10, 10**6)['closed'] is False   # its full factor is charged
    # three new residue-one targets at once
    monkeypatch.setattr(m, 'phi', lambda q: 31 * 37 * 43 if q == 11 else real(q))
    assert m.seed_data(7, 11) == ([31, 37, 43], [], [(11, [11, 31, 37, 43], [11], 'U')])
    # a single new target is the candidate s, and the seed itself never is
    monkeypatch.setattr(m, 'phi', lambda q: 7 * 1009 if q == 31 else real(q))
    cand, free, rows = m.seed_data(7, 31)
    row = next(x for x in rows if x[0] == 31)
    assert 1009 in cand and 1009 in row[1]


def test_synthetic_search_rules():
    big = [int(q) for q in primerange(10007, 10200)]
    sols, tail, _ = m.envelope(127, 1009, 10, 10**6)
    # Equality never closes the upper test: choose T so that A = 2(1 - T) exactly.
    probe = m.fixed_search(127, 1009, 1, 10, big, [], Fr(0))
    assert probe['stats'] == {'nodes': 1, 'upper': 1}
    A = ab(3) * ab(13, 1) * Fr(127, 126) * Fr(1009, 1008) * ab(7) * ab(19) * ab(10007) * ab(10009)
    assert A < 2
    T_eq = 1 - A / 2
    at_eq = m.fixed_search(127, 1009, 1, 10, big, [], T_eq)
    assert at_eq['stats'] == {'nodes': 1, 'open': 1} and Fr(at_eq['leaves'][0]['A']) == A
    below = m.fixed_search(127, 1009, 1, 10, big, [], T_eq - Fr(1, 10**30))
    assert below['stats'] == {'nodes': 1, 'upper': 1}
    # Excess incoming at 13: F(29) = 13*67, so 29 present contradicts e = 1 only.
    labels = [29] + big
    one = m.fixed_search(7, 1009, 1, 29, labels, [], Fr(1, 2))
    more = m.fixed_search(7, 1009, 21, 29, labels, [], Fr(1, 2))
    assert one['stats'].get('Euler') == 1 and 'Euler' not in more['stats']
    # A supported prefix solution above the scan stays in T: with it the bound
    # sits exactly at equality, without it the same tail would close.
    z = ab(1013) - 1
    t_only = m.fixed_search(127, 1009, 1, 10, big, [1013], T_eq - z)
    assert t_only['stats'] == {'nodes': 1, 'open': 1} and Fr(t_only['leaves'][0]['T']) == T_eq
    assert m.fixed_search(127, 1009, 1, 10, big, [], T_eq - z)['stats'] == {'nodes': 1, 'upper': 1}


def test_synthetic_boundary_cases(monkeypatch):
    big = [int(q) for q in primerange(10007, 10200)]
    real = m.phi
    # (1) The seed lower stop must use the minimum high exponent 4.  With a
    # made-up F(11) = 379 the product is below 2 with I(7^4) and above 2 with
    # I(7^6), so the closure has to go on (and then stops on U).
    low = ab(3) * ab(13, 1) * ab(7, 4) * ab(11) * ab(379)
    assert low <= 2 < low * ab(7, 6) / ab(7, 4)
    monkeypatch.setattr(m, 'phi', lambda q: 379 if q == 11 else real(q))
    assert m.seed_data(7, 11)[2][0][3] == 'U'
    monkeypatch.undo()
    # (2) The order rule at 191 applies only on its four supports.
    out = m.fixed_search(7, 1009, 21, 191, [191] + big, [], Fr(1, 2))
    assert 'order191' not in out['stats']
    hit = m.fixed_search(7, 31, 21, 191, [191] + big, [], Fr(1, 2))
    assert hit['stats'].get('order191') == 1
    # (3) Stripping must allow the other pending label.  Made-up values:
    # F(11) = 31*37 gives two pending targets, F(31) = 7*37 hits the second.
    fake = {11: 31 * 37, 31: 7 * 37, 37: 3 * 7}
    monkeypatch.setattr(m, 'phi', lambda q: fake.get(q, real(q)))
    out = m.fixed_search(7, 1009, 21, 11, [11] + big, [], Fr(1, 2))
    assert 'smooth' not in out['stats'] and out['stats']['nodes'] == 3


def test_real_prefix_solutions_beyond_the_scan(seeds, trees):
    for (r, s, t) in ((7, 3571, 14387), (19, 61, 2819)):
        for S in trees[r]:
            if S.s == s:
                assert t in S.sols
                for why, status, incoming, extra in S.trace:
                    assert t not in dict(status)
                    if why == 'upper':
                        assert Fr(extra['T']) >= S.tail + ab(t) - 1
    beyond = {}
    for r in B0:
        for s in seeds[r][0]:
            sols = referee_envelope((13, r, s), 11)[0]
            assert sols == m.envelope(r, s, 10, 10**6)[0]
            for t in sols:
                n = F2(t)
                for q in (13, r, s):
                    while n % q == 0:
                        n //= q
                assert n == 1 and t >= 11 and t % 6 == 5 and t % 5
                if t > 800:
                    beyond[(r, s)] = t
    # Two real supports have a regular prefix solution beyond the scan limit;
    # its term must stay in T at every node of those trees.
    assert beyond == {(7, 3571): 14387, (19, 61): 2819}
    assert F2(14387) == 7**3 * 13**2 * 3571 and F2(2819) == 19**4 * 61


# --------------------------------------------------------------------------
# Item 7.  Record, premises and negative tests.
# --------------------------------------------------------------------------

@pytest.fixture(scope='module')
def produced():
    return m.record()


def test_record_is_reproduced_byte_for_byte(record, produced):
    assert RECORD.read_text() == m.canonical(produced) + '\n'
    assert dig(record) == m.RECORD_SHA256
    assert m.verify_record(record, accepted_premises=m.PREMISES) is True
    assert record['scope'] == 'H=2; v3(N)=2; Case C; k=3; Euler 13'
    assert record['complete_euler13'] is True and record['complete_case_c'] is False
    assert record['unresolved'] == []
    assert record['outside_pairs'] == [[13, 7], [13, 19], [13, 127], [61, 7], [61, 19], [97, 7]]
    assert (record['limit'], record['fixed_limit'], record['degree'], record['grid']) == (500, 800, 10, 10**6)


def test_both_premises_must_be_accepted(record):
    assert m.verify_record(record) is False
    for p in m.PREMISES:
        assert m.verify_record(record, accepted_premises=[p]) is False
    assert m.verify_record(record, accepted_premises=None) is False
    assert m.verify_record(record, accepted_premises=' '.join(m.PREMISES)) is False


EDITS = {
    'scope': lambda b: b.__setitem__('scope', 'H=2; v3(N)=2; Case C; k=3'),
    'complete Case C claimed': lambda b: b.__setitem__('complete_case_c', True),
    'Euler 13 flag as int': lambda b: b.__setitem__('complete_euler13', 1),
    'v3 >= 8 claimed': lambda b: b.__setitem__('v3_ge8', True),
    'premise dropped': lambda b: b['premises'].pop(),
    'limit': lambda b: b.__setitem__('limit', 499),
    'fixed limit': lambda b: b.__setitem__('fixed_limit', 600),
    'degree': lambda b: b.__setitem__('degree', 8),
    'branch omitted': lambda b: b['cases'].pop(),
    'branches reordered': lambda b: b['cases'].reverse(),
    'candidate removed': lambda b: b['cases'][0]['candidates'].remove(331),
    'candidate added': lambda b: b['cases'][2]['candidates'].append(503),
    'free seed dropped': lambda b: b['cases'][2].__setitem__('free', []),
    'free seed added': lambda b: b['cases'][0]['free'].append(11),
    'seed digest': lambda b: b['cases'][1].__setitem__('seed_sha256', '0' * 64),
    'finite digest': lambda b: b['cases'][1].__setitem__('finite_sha256', '0' * 64),
    'node count': lambda b: b['cases'][0]['stats'].__setitem__('nodes', 8851),
    'order stops': lambda b: b['cases'][0]['stats'].pop('order191'),
    'searches': lambda b: b['cases'][2].__setitem__('searches', 145),
    'complement A': lambda b: b['cases'][2]['complement'].__setitem__('A', '1'),
    'complement T': lambda b: b['cases'][2]['complement'].__setitem__('T', '0'),
    'complement slots': lambda b: b['cases'][1]['complement'].__setitem__('slots', 3),
    'complement open': lambda b: b['cases'][0]['complement'].__setitem__('closed', False),
    'outside pair removed': lambda b: b['outside_pairs'].pop(),
    'outside pairs emptied': lambda b: b.__setitem__('outside_pairs', []),
    'paper order': lambda b: b['paper']['orders191'].__setitem__('13', 190),
    'paper chain': lambda b: b['paper']['chains'].__setitem__('157', [3]),
    'unresolved entry': lambda b: b['unresolved'].append({'r': 7, 'kind': 'complement'}),
    'missing key': lambda b: b.pop('paper'),
}


def test_edited_records_are_rejected(record):
    for name, edit in EDITS.items():
        bad = copy.deepcopy(record)
        edit(bad)
        assert bad != record or name == 'Euler 13 flag as int', name
        assert m.verify_record(bad, accepted_premises=m.PREMISES) is False, name
    for value in (None, [], '', 0, {}, {'cases': []}):
        assert m.verify_record(value, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('name,value', [('BRANCHES', (7, 19)), ('EXPONENTS', (1,)), ('EXPONENTS', (1, 5)),
                                        ('LIMIT', 499), ('FIXED_LIMIT', 600), ('DEGREE', 9),
                                        ('GRID', 10**5), ('PREMISES', ()),
                                        ('RECORD_SHA256', '0' * 64)])
def test_changed_constants_are_rejected(name, value, monkeypatch, record):
    monkeypatch.setattr(m, name, value)
    assert m.verify_record(record, accepted_premises=m.PREMISES) is False


def test_self_consistent_shortened_replay_is_rejected(monkeypatch, record):
    # Drop a branch at run time: the generator still agrees with itself, but the
    # pinned digest and the pinned constants do not.
    monkeypatch.setattr(m, 'BRANCHES', (7, 19))
    short = m.record()
    assert len(short['cases']) == 2 and short['complete_euler13'] is True
    assert m.verify_record(short, accepted_premises=m.PREMISES) is False
    monkeypatch.undo()
    # Same with the order rule's supports intact but one exponent class missing.
    monkeypatch.setattr(m, 'EXPONENTS', (21,))
    assert m.verify_record(m.record(), accepted_premises=m.PREMISES) is False
    monkeypatch.undo()
    # And with a stale pinned digest together with a matching altered record.
    bad = copy.deepcopy(record)
    bad['cases'][0]['stats']['nodes'] += 1
    monkeypatch.setattr(m, 'RECORD_SHA256', dig(bad))
    assert m.verify_record(bad, accepted_premises=m.PREMISES) is False
