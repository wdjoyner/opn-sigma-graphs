"""Independent referee tests for M7b.3b.5b (PR #22): Euler 97, Case C, k=3.

Written by the referee (Claude) from the design report's prose.  Expected
values are recomputed here with separate code: sympy factoring and
primality (production uses trial division), bisection instead of the
discriminant test, partial sums instead of closed-form tails, and a
separately written fixed-support search.  The production module is
imported only to be compared against.

Run:  python -m pytest tests/test_restricted_h2_case_c_euler97_referee.py -q

A passing run checks the Euler-97 exclusion conditional on the accepted
M7b.3b.5a residual disjunction.  It does not re-prove that premise or its
imports, and it says nothing about the Euler-13 and outside-A0 branches.
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import product as iproduct
from math import isqrt, prod
from pathlib import Path
import copy
import hashlib
import json

import pytest
from sympy import factorint, isprime, nextprime, primerange

from sigmagraph import restricted_h2_case_c_euler97 as m

RECORD = Path(__file__).resolve().parents[1] / 'notes' / 'm7b-3b-5b-arithmetic-record.json'
# Referee's own results.
SPECIAL = {13: (29, {'U': 1, 'absent': 3, 'smooth': 9, 'upper': 2}),
           61: (23, {'U': 4, 'absent': 1, 'smooth': 6, 'upper': 1})}
A_307 = Fr(2108676562448239, 1054466205003648)
A_LARGE = Fr(3196209073, 1701706752)


def F2(t):
    return t * t + t + 1


def ab(q, a=2):
    return Fr(sum(q**j for j in range(a + 1)), q**a)


def dig(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def xq(q, B=10**6):
    return Fr(isqrt(B * B // q) + 1, B)


def eligible(s):
    return isprime(s) and s % 3 == 1 and s not in (7, 13, 19, 61, 97, 127)


def seeds_and_candidates(L):
    cand = {s for s in primerange(11, L + 1) if eligible(s)}
    seeds, free, dead = [], [], {}
    for t in primerange(11, L + 1):
        if t % 3 != 2:
            continue
        f = factorint(F2(t))
        out = set(f) - {7, 97, 61}
        if 13 in f:
            dead[t] = '13'
        elif f.get(61, 0) > 1:
            dead[t] = '61^2'
        elif len(out) > 1:
            dead[t] = 'two outside'
        elif not out:
            free.append((t, f.get(61, 0)))
        else:
            u = out.pop()
            if eligible(u):
                cand.add(u)
                seeds.append((t, u, f.get(61, 0)))
            else:
                dead[t] = 'ineligible %d' % u
    return sorted(cand), seeds, free, dead


def envelope(Q, m0, D=16, B=10**6):
    x = [xq(q, B) for q in Q]
    head, sols, integer, nvec = Fr(0), [], [], 0
    for v in iproduct(range(D + 1), repeat=len(Q)):
        if sum(v) > D:
            continue
        head += prod(z**a for z, a in zip(x, v))
        if not any(v):
            continue
        nvec += 1
        n = prod(q**a for q, a in zip(Q, v))
        lo, hi = 1, isqrt(n) + 1
        while lo < hi:                               # F is increasing: bisection
            mid = (lo + hi) // 2
            if F2(mid) < n:
                lo = mid + 1
            else:
                hi = mid
        if F2(lo) == n:
            integer.append(lo)
            if lo >= m0 and lo % 6 == 5 and lo % 5:
                sols.append(lo)
    tail = Fr(m0 + 1, m0)**2 * (1 / prod(1 - z for z in x) - head)
    return sorted(sols), tail, sorted(integer), nvec


K = ab(3) * ab(13) * ab(61) * Fr(7, 6) * Fr(97, 96)


def finite_rows(cand, seeds, free, L, D=16):
    rows = []
    for s in cand:
        floor = min([nextprime(L)] + [t for t, u, k in seeds if u == s and k] + [t for t, k in free if k])
        sols, T, _, _ = envelope((7, 97, s), 11, D)
        A = K * Fr(s, s - 1) * ab(floor) * prod((ab(t) for t in sols), start=Fr(1))
        rows.append(dict(s=s, irregular_floor=int(floor), solutions=sols, A=str(A), T=str(T),
                         closed=bool(0 <= T < 1 and A < 2 * (1 - T))))
    return rows


def all_large(L, D=16):
    m0 = int(nextprime(L))
    sols, T0, _, nvec = envelope((7, 97), m0, D)
    x, y, z = xq(7), xq(97), xq(m0)
    T1 = Fr(m0 + 1, m0)**2 * z / ((1 - x) * (1 - y) * (1 - z))
    T = T0 + sum((ab(t) - 1 for t in sols), Fr(0)) + T1
    return m0, sols, K * Fr(m0, m0 - 1) * ab(m0), T, T0, T1, nvec


@pytest.fixture(scope='module')
def record():
    return json.loads(RECORD.read_text())


@pytest.fixture(scope='module')
def data():
    cand, seeds, free, dead = seeds_and_candidates(1000)
    return cand, seeds, free, dead, finite_rows(cand, seeds, free, 1000)


# --------------------------------------------------------------------------
# Items 1 and 2.  Scope, forced labels, one-unit capacity, base K.
# --------------------------------------------------------------------------

def test_scope(record):
    assert record['scope'] == 'H=2; v3(N)=2; Case C; k=3; Euler 97; high 7; residual M7b.3b.5a'
    assert record['premises'] == ['M7b.3b.5a Case C k=3 residual disjunction accepted']
    assert record['complete_euler97'] is True and record['complete_case_c'] is False
    assert record['unresolved'] == [] and record['free'] == []
    # The residual p=97 branch: high 7 and s, with s outside these labels.
    assert m.EXCLUDED == (7, 19, 97, 127) and m.SPECIAL == (13, 61)
    for s in primerange(2, 3000):
        assert m.eligible(s) == eligible(s)
    assert min(s for s in primerange(2, 100) if eligible(s)) == 31


def test_forced_labels_and_capacity():
    assert factorint(F2(3)) == {13: 1} and factorint(F2(13)) == {3: 1, 61: 1}
    assert factorint(F2(61)) == {3: 1, 13: 1, 97: 1} and factorint(98) == {2: 1, 7: 2}
    # With s outside {13,61}: 13 and 61 are ordinary, so U = 2 is used up.
    # Known incoming units at the two ordinary residue-one labels:
    inc = Counter()
    for q in (3, 13, 61):
        inc.update({t: e for t, e in factorint(F2(q)).items()})
    assert inc[13] == 2 and inc[61] == 1 and inc[3] == 2
    # So 13 is full and exactly one unit remains at 61: at most one further
    # source may hit 61, and only once.
    assert 2 - inc[13] == 0 and 2 - inc[61] == 1
    assert K == Fr(65863, 35136) == m.base()
    assert K == Fr(13, 9) * Fr(183, 169) * Fr(3783, 3721) * Fr(7, 6) * Fr(97, 96)
    # Every other ordinary label is 2 mod 3 and its F has only residue-one prime factors.
    for t in primerange(11, 3000):
        if t % 3 == 2:
            assert all(q % 3 == 1 for q in factorint(F2(t)))


# --------------------------------------------------------------------------
# Item 3.  Finite disjunction.
# --------------------------------------------------------------------------

def test_seeds_and_candidates(data, record):
    cand, seeds, free, dead, _ = data
    assert len(cand) == 109 and len(seeds) == 39 and free == []
    assert sum(s <= 1000 for s in cand) == 74 and sum(s > 1000 for s in cand) == 35
    assert max(cand) == 830833 and all(eligible(s) for s in cand)
    assert [x for x in seeds if x[2]] == [(47, 37, 1), (257, 1087, 1)]
    assert Counter(dead.values()) == {'13': 14, 'two outside': 31, 'ineligible 19': 1}
    assert cand == record['candidates'] and [list(map(int, x)) for x in seeds] == record['seeds']
    c, s, f = m.seed_data(1000)
    assert c == cand and s == [tuple(map(int, x)) for x in seeds] and f == []


def test_disjunction_covers_unbounded_s(data):
    cand, seeds, free, dead, _ = data
    small = [t for t in primerange(11, 1001) if t % 3 == 2]
    assert len(small) == 39 + 46 == len(seeds) + len(dead)
    by_seed = {t: u for t, u, _ in seeds}
    for t in small:
        f = factorint(F2(t))
        # For which s could t be an ordinary label?  F(t) must be supported on
        # {7, 97, s, 61} with no 13 and at most one 61.
        if t in dead:
            out = set(f) - {7, 97, 61}
            assert 13 in f or f.get(61, 0) > 1 or len(out) > 1 or not eligible(next(iter(out)))
        else:
            assert set(f) - {7, 97, 61} == {by_seed[t]} and by_seed[t] in cand
    # Hence: if s is not a candidate, then s > 1000 and no ordinary label
    # other than 3, 13, 61 is <= 1000.  The list does not bound s.
    assert all(s in cand for s in primerange(11, 1001) if eligible(s))
    assert eligible(1009) and 1009 not in cand and eligible(10**6 + 3) and 10**6 + 3 not in cand


def test_no_free_seed_and_the_check_is_live():
    # A free seed would be a prime t = 2 mod 3 with F(t) supported on {7, 97, 61}.
    for t in primerange(11, 20000):
        if t % 3 == 2:
            assert set(factorint(F2(t))) - {7, 97, 61}
    assert m.all_large(1000, 16, 10**6, [(11, 0)])['closed'] is False
    assert m.all_large(1000, 16, 10**6, [])['closed'] is True


def test_seed_rules_on_synthetic_factorizations(monkeypatch):
    # No real seed below the cutoff is free or has 61^2, so those two rules
    # are exercised here by substituting the value of F at t = 11.
    real = m.phi
    monkeypatch.setattr(m, 'phi', lambda q: 7 * 97 if q == 11 else real(q))
    cand, seeds, free = m.seed_data(1000)
    assert free == [(11, 0)] and all(t != 11 for t, _, _ in seeds)
    rec = m.record()
    assert dict(kind='all-large') in rec['unresolved'] and rec['complete_euler97'] is False
    monkeypatch.setattr(m, 'phi', lambda q: 61 * 7 if q == 11 else real(q))
    assert m.seed_data(1000)[2] == [(11, 1)]                 # a free irregular seed
    rows = m.finite_rows(*m.seed_data(1000), 1000, 16, 10**6)
    assert all(r['irregular_floor'] == 11 for r in rows)     # it lowers every floor
    monkeypatch.setattr(m, 'phi', lambda q: 61 * 61 * 1009 if q == 11 else real(q))
    cand, seeds, free = m.seed_data(1000)
    assert 1009 not in cand and free == [] and all(t != 11 for t, _, _ in seeds)
    monkeypatch.setattr(m, 'phi', lambda q: 61 * 1009 if q == 11 else real(q))
    cand, seeds, free = m.seed_data(1000)
    assert 1009 in cand and (11, 1009, 1) in seeds


# --------------------------------------------------------------------------
# Item 4.  The 109 fixed-support inequalities.
# --------------------------------------------------------------------------

def test_finite_rows(data, record):
    cand, seeds, free, dead, rows = data
    assert len(rows) == 109 == record['finite_count'] and all(r['closed'] for r in rows)
    assert dig(rows) == record['finite_sha256']                       # all exact A and T
    assert m.finite_rows(cand, [tuple(map(int, x)) for x in seeds], free, 1000, 16, 10**6) == rows
    for r in rows:
        A, T = Fr(r['A']), Fr(r['T'])
        assert 0 < T < Fr(1, 10**6) and A < 2 * (1 - T)
        # prefix solutions are exactly the compatible regular seeds for this s
        assert r['solutions'] == sorted(t for t, u, k in seeds if u == r['s'] and not k)
        assert r['irregular_floor'] == {37: 47, 1087: 257}.get(r['s'], 1009)
    ratios = sorted(((Fr(r['A']) / (1 - Fr(r['T'])), r['s']) for r in rows), reverse=True)
    assert [s for _, s in ratios[:4]] == [307, 79, 37, 31]
    assert Fr(19997, 10000) < ratios[0][0] < Fr(19998, 10000) and ratios[1][0] < Fr(1987, 1000)


def test_irregular_floors_by_direct_search(data):
    cand = data[0]
    # Any irregular source t <= 1000 for candidate s: 61 || F(t), rest on {7, 97, s}.
    found = {}
    for t in primerange(11, 1001):
        f = factorint(F2(t))
        if t % 3 == 2 and f.get(61, 0) == 1 and 13 not in f:
            out = set(f) - {7, 97, 61}
            if len(out) == 1:
                found.setdefault(out.pop(), []).append(t)
    assert {s: v for s, v in found.items() if s in cand} == {37: [47], 1087: [257]}
    assert factorint(F2(47)) == {37: 1, 61: 1} and factorint(F2(257)) == {61: 1, 1087: 1}


def test_tight_row_s_307():
    sols, T, integer, nvec = envelope((7, 97, 307), 11)
    assert nvec == 968 and integer == [2, 17, 18, 324] and sols == [17]
    assert factorint(F2(17)) == {307: 1} and isprime(307) and 307 % 3 == 1
    A = K * Fr(307, 306) * ab(1009) * ab(17)
    assert A == A_307
    assert A == Fr(65863, 35136) * Fr(307, 306) * Fr(1009**2 + 1010, 1009**2) * Fr(307, 289)
    assert 0 < T < Fr(21, 10**8)
    assert A < 2 * (1 - T)
    assert Fr(242, 10**6) < 2 * (1 - T) - A < Fr(243, 10**6)          # margin about 2.42e-4
    assert Fr(199975777, 10**8) < A / (1 - T) < Fr(199975778, 10**8)
    # The tail, checked by partial sums of the series, is far below the margin.
    x = [xq(7), xq(97), xq(307)]
    assert all(z * z * q > 1 and (z - Fr(1, 10**6))**2 * q <= 1 for z, q in zip(x, (7, 97, 307)))
    w, N = max(x), 110
    two = [sum(x[0]**i * x[1]**(d - i) for i in range(d + 1)) for d in range(N + 1)]
    part = sum(sum(two[d - k] * x[2]**k for k in range(d + 1)) for d in range(17, N + 1))
    rem = w**(N + 1) * (N + 3)**2 / (1 - w)**3
    assert part < T / Fr(144, 121) < part + rem
    # No irregular source for s = 307 exists below 20000, so 1009 is a valid floor,
    # and the bound needs a floor of at least 907: cutoff 1000 is not slack here.
    for t in primerange(11, 20000):
        if t % 3 == 2 and F2(t) % 61 == 0:
            assert not set(factorint(F2(t))) <= {7, 61, 97, 307}
    assert K * Fr(307, 306) * ab(907) * ab(17) < 2 * (1 - T)
    assert K * Fr(307, 306) * ab(887) * ab(17) > 2 * (1 - T)
    # Even with no irregular source at all the ratio is 1.99778.
    assert Fr(19977, 10**4) < K * Fr(307, 306) * ab(17) / (1 - T) < Fr(19978, 10**4)
    prod_row = next(r for r in m.finite_rows(*m.seed_data(1000), 1000, 16, 10**6) if r['s'] == 307)
    assert prod_row == dict(s=307, irregular_floor=1009, solutions=[17], A=str(A), T=str(T), closed=True)


def test_envelope_inequalities():
    for t in range(11, 3000):
        z = Fr(t + 1, t * t)
        assert z * z * F2(t) < Fr(t + 1, t)**4 <= Fr(144, 121)**2 and ab(t) == 1 + z
    for t in range(1009, 3000):
        z = Fr(t + 1, t * t)
        assert z * z * F2(t) < Fr(1010, 1009)**4 and ab(t) <= ab(1009)
    for zs in ([Fr(1, 3), Fr(1, 4), Fr(1, 5)], [Fr(6, 100)], [Fr(9, 10)]):
        assert prod(1 + z for z in zs) <= 1 / (1 - sum(zs))


# --------------------------------------------------------------------------
# Item 5.  All-large complement.
# --------------------------------------------------------------------------

def test_all_large_complement(record):
    m0, sols, A, T, T0, T1, nvec = all_large(1000)
    assert m0 == 1009 and nvec == 152 and sols == []
    assert A == A_LARGE == K * Fr(1009, 1008) * Fr(1009**2 + 1010, 1009**2)
    assert record['all_large'] == dict(q=1009, solutions=[], A=str(A), T=str(T), closed=True)
    assert m.all_large(1000, 16, 10**6, []) == record['all_large']
    assert 0 < T0 < Fr(1, 10**6) and 0 < T < 1 and A < 2 * (1 - T)
    assert Fr(19944, 10**4) < A / (1 - T) < Fr(19945, 10**4)
    # T1 bounds the sum over every vector with a positive s exponent:
    # partial sums of C * x^a y^b z^c over a, b >= 0, c >= 1 stay below it and approach it.
    x, y, z = xq(7), xq(97), xq(1009)
    assert z * z * 1009 > 1 and (z - Fr(1, 10**6))**2 * 1009 <= 1
    C = Fr(1010, 1009)**2
    N = 60
    part = C * sum(x**a for a in range(N)) * sum(y**b for b in range(N)) * sum(z**c for c in range(1, N))
    assert part < T1 and T1 - part < Fr(1, 10**20)
    # s >= 1009 gives 1/sqrt(s) <= 1/sqrt(1009) < z for the unknown label.
    for s in (1009, 1087, 830833, 10**9 + 7):
        assert z * z * s > 1
    # Two-label prefix: integer solutions exist (F(2)=7, F(18)=343) but none is >= 1009.
    assert envelope((7, 97), 1009)[2] == [2, 18]


@pytest.mark.parametrize('L,large_closed,open_rows', [(900, False, []), (800, False, [307]),
                                                      (100, False, [79, 307])])
def test_cutoff_sensitivity(L, large_closed, open_rows):
    cand, seeds, free, dead = seeds_and_candidates(L)
    rows = finite_rows(cand, seeds, free, L)
    m0, sols, A, T, *_ = all_large(L)
    assert (A < 2 * (1 - T)) is large_closed and free == []
    assert [r['s'] for r in rows if not r['closed']] == open_rows
    rec = m.record(L, 16, 10**6, 500)
    want = [dict(s=s) for s in open_rows] + ([] if large_closed else [dict(kind='all-large')])
    assert rec['unresolved'] == want and rec['complete_euler97'] is (not want)
    assert rec['candidates'] == cand and rec['finite_sha256'] == dig(rows)


@pytest.mark.parametrize('D,large_closed,open_rows', [(8, True, [307]), (4, False, [31, 37, 79, 307])])
def test_degree_sensitivity(D, large_closed, open_rows, data):
    cand, seeds, free, dead, _ = data
    rows = finite_rows(cand, seeds, free, 1000, D)
    m0, sols, A, T, *_ = all_large(1000, D)
    assert (A < 2 * (1 - T)) is large_closed
    assert [r['s'] for r in rows if not r['closed']] == open_rows
    rec = m.record(1000, D, 10**6, 500)
    assert [u for u in rec['unresolved'] if 'kind' not in u] == [dict(s=s) for s in open_rows]
    assert (dict(kind='all-large') in rec['unresolved']) is (not large_closed)


# --------------------------------------------------------------------------
# Item 6.  Special supports s = 13 and 61.
# --------------------------------------------------------------------------

class Search:
    """Fixed-support search, written from Section 2 (and M7b.3b.5a Section 4)."""

    def __init__(self, s, limit=500, D=16, strip=True, order=(0, 2)):
        self.Q, self.limit, self.strip, self.order = (7, 97, s), limit, strip, order
        self.sols, self.tail, _, _ = envelope(self.Q, 11, D)
        self.labels = [q for q in primerange(11, limit + 1) if q not in self.Q]
        self.nodes, self.reasons, self.trace, self.leaves = 0, {}, [], []

    def end(self, why, st, inc, **extra):
        self.reasons[why] = self.reasons.get(why, 0) + 1
        self.trace.append(dict(reason=why, status=sorted(st.items()), incoming=sorted(inc.items()), **extra))

    def run(self):
        inc = {}
        for n in (F2(3), 97 + 1):                    # 7 is high: no F(7)
            for t, e in factorint(n).items():
                if t != 2:
                    inc[t] = inc.get(t, 0) + e
        self.go(0, {3: 2, 5: 0, 7: 4, 97: 1, self.Q[2]: 4}, inc)
        return self

    def go(self, i, st, inc):
        Q = self.Q
        self.nodes += 1
        st, inc = dict(st), dict(inc)
        while True:
            one = {q for q, a in st.items() if a == 2 and q % 3 == 1}
            pend = set(inc) - set(st)
            assert all(q % 3 == 1 and isprime(q) for q in pend)
            if len(one | pend) > 2 or inc.get(3, 0) > 2:
                return self.end('U', st, inc)
            if any(st.get(q) == 0 for q in inc):
                return self.end('absent', st, inc)
            if any(inc.get(q, 0) > 2 for q, a in st.items() if a == 2):
                return self.end('capacity', st, inc)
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
                for t, e in factorint(n).items():
                    inc[t] = inc.get(t, 0) + e
        lo = prod((ab(q, a) for q, a in st.items() if a), start=Fr(1))
        if lo > 2:
            return self.end('lower', st, inc, lower=str(lo))
        while i < len(self.labels) and self.labels[i] in st:
            i += 1
        slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one)
        assert slots >= 0
        pad = []
        q = self.labels[i] if i < len(self.labels) else nextprime(self.limit)
        while len(pad) < slots:
            if q not in st and q not in Q:
                pad.append(q)
            q = nextprime(q)
        A = (prod((ab(q) if a == 2 else Fr(q, q - 1) for q, a in st.items() if a), start=Fr(1))
             * prod((Fr(q, q - 1) for q in pad), start=Fr(1)))
        T = self.tail + sum((ab(t) - 1 for t in self.sols if t not in st), Fr(0))
        if 0 <= T < 1 and A < 2 * (1 - T):
            return self.end('upper', st, inc, A=str(A), T=str(T))
        if i == len(self.labels):
            leaf = dict(status=sorted(st.items()), A=str(A), T=str(T), lower=str(lo))
            self.leaves.append(leaf)
            return self.end('open', st, inc, leaf=leaf)
        q = self.labels[i]
        for v in self.order:
            st2, inc2 = dict(st), dict(inc)
            st2[q] = v
            if v == 2:
                for t, e in factorint(F2(q)).items():
                    inc2[t] = inc2.get(t, 0) + e
            self.go(i + 1, st2, inc2)


@pytest.mark.parametrize('s', [13, 61])
def test_special_support_search(s, record):
    S = Search(s).run()
    case = next(c for c in record['special'] if c['s'] == s)
    assert (S.nodes, S.reasons) == SPECIAL[s] and S.leaves == [] and S.sols == []
    assert case['stats'] == dict(sorted(dict(S.reasons, nodes=S.nodes).items()))
    assert case['tail'] == str(S.tail) and case['solutions'] == [] and case['leaves'] == []
    assert case['transcript_sha256'] == dig(S.trace)                  # whole terminal trace
    assert json.loads(json.dumps(m.special(s, 500, 16, 10**6))) == case
    assert sum(S.reasons.values()) == (S.nodes + 1) // 2
    for t in S.trace:
        st, inc = dict(t['status']), dict(t['incoming'])
        assert st[3] == 2 and st[5] == 0 and st[7] == 4 and st[97] == 1 and st[s] == 4
        assert inc[7] >= 2 and inc[13] >= 1                           # 98 = 2*7^2 and F(3) = 13
        assert all(isprime(q) for q in list(st) + list(inc))
        one = {q for q, a in st.items() if a == 2 and q % 3 == 1}
        pend = set(inc) - set(st)
        if t['reason'] == 'U':
            assert len(one | pend) > 2
        elif t['reason'] == 'absent':
            assert any(st.get(q) == 0 for q in inc)
        elif t['reason'] == 'smooth':
            assert len(one | pend) == 2 and t['cofactor'] > 1
            assert all(t['cofactor'] % q for q in {3, 7, 97, s} | one | pend)
        elif t['reason'] == 'upper':
            assert not pend
            slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one)
            pad, q = [], 7
            while len(pad) < slots:                  # smallest primes with no status
                q = nextprime(q)
                if q not in st:
                    pad.append(q)
            A = (prod(ab(q) if a == 2 else Fr(q, q - 1) for q, a in st.items() if a)
                 * prod((Fr(q, q - 1) for q in pad), start=Fr(1)))
            assert A == Fr(t['A']) and Fr(t['T']) == S.tail and A < 2 * (1 - S.tail)
        else:
            raise AssertionError(t['reason'])
    worst = max(Fr(t['A']) / (1 - Fr(t['T'])) for t in S.trace if t['reason'] == 'upper')
    assert worst < (Fr(19996, 10**4) if s == 13 else Fr(1991, 1000))


@pytest.mark.parametrize('kwargs,same', [(dict(order=(2, 0)), True), (dict(strip=False), True),
                                         (dict(limit=100), True), (dict(limit=1000), True), (dict(D=24), True)])
def test_special_searches_under_other_choices(kwargs, same):
    for s in (13, 61):
        S = Search(s, **kwargs).run()
        assert S.leaves == [] and (S.nodes == SPECIAL[s][0]) is same


@pytest.mark.parametrize('limit,D', [(11, 16), (50, 16), (500, 2)])
def test_special_searches_with_weaker_parameters_stay_open(limit, D):
    for s in (13, 61):
        S = Search(s, limit=limit, D=D).run()
        row = m.special(s, limit, D, 10**6)
        assert S.leaves and row['leaves']
        assert row['stats'] == dict(sorted(dict(S.reasons, nodes=S.nodes).items()))
        assert row['transcript_sha256'] == dig(S.trace)


# --------------------------------------------------------------------------
# Item 7.  Record, premise and negative tests.
# --------------------------------------------------------------------------

def test_record_is_reproduced_byte_for_byte(record):
    assert RECORD.read_text() == json.dumps(m.record(), sort_keys=True, separators=(',', ':')) + '\n'
    assert m.verify_record(record, accepted_premises=m.PREMISES) is True


def test_premise_must_be_accepted(record):
    assert m.verify_record(record) is False
    assert m.verify_record(record, accepted_premises=()) is False
    assert m.verify_record(record, accepted_premises=None) is False
    assert m.verify_record(record, accepted_premises=m.PREMISES[0]) is False     # a bare string
    assert m.verify_record(record, accepted_premises=['M7b.3b.5a accepted']) is False


EDITS = {
    'scope': lambda b: b.__setitem__('scope', 'H=2; v3(N)=2; Case C; k=3'),
    'complete Case C claimed': lambda b: b.__setitem__('complete_case_c', True),
    'Euler 97 flag cleared': lambda b: b.__setitem__('complete_euler97', False),
    'flag as int': lambda b: b.__setitem__('complete_euler97', 1),
    'premise dropped': lambda b: b.__setitem__('premises', []),
    'premise reworded': lambda b: b['premises'].__setitem__(0, 'M7b.3b.5a accepted'),
    'limit': lambda b: b.__setitem__('limit', 900),
    'degree': lambda b: b.__setitem__('degree', 8),
    'grid': lambda b: b.__setitem__('grid', 10**5),
    'fixed limit': lambda b: b.__setitem__('fixed_limit', 100),
    'candidate removed': lambda b: b['candidates'].remove(307),
    'candidate added': lambda b: b['candidates'].append(1009),
    'candidates emptied': lambda b: b.__setitem__('candidates', []),
    'seed removed': lambda b: b['seeds'].pop(),
    'seed multiplicity': lambda b: b['seeds'][3].__setitem__(2, 0),
    'free seed added': lambda b: b['free'].append([11, 0]),
    'finite count': lambda b: b.__setitem__('finite_count', 108),
    'finite digest': lambda b: b.__setitem__('finite_sha256', '0' * 64),
    'all-large A': lambda b: b['all_large'].__setitem__('A', '1'),
    'all-large T': lambda b: b['all_large'].__setitem__('T', '0'),
    'all-large floor': lambda b: b['all_large'].__setitem__('q', 1013),
    'all-large open': lambda b: b['all_large'].__setitem__('closed', False),
    'special removed': lambda b: b['special'].pop(),
    'special emptied': lambda b: b.__setitem__('special', []),
    'special node count': lambda b: b['special'][0]['stats'].__setitem__('nodes', 31),
    'special digest': lambda b: b['special'][1].__setitem__('transcript_sha256', '0' * 64),
    'special tail': lambda b: b['special'][0].__setitem__('tail', '0'),
    'special fake leaf': lambda b: b['special'][0]['leaves'].append({'status': []}),
    'unresolved entry': lambda b: b['unresolved'].append({'s': 307}),
    'extra key': lambda b: b.__setitem__('note', 'x'),
    'missing key': lambda b: b.pop('all_large'),
}


@pytest.mark.parametrize('name', sorted(EDITS))
def test_edited_record_is_rejected(name, record):
    bad = copy.deepcopy(record)
    EDITS[name](bad)
    assert m.verify_record(bad, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('value', [None, [], '', 0, {}, {'candidates': []}])
def test_non_records_are_rejected(value):
    assert m.verify_record(value, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('name,value', [('LIMIT', 900), ('DEGREE', 8), ('GRID', 10**5), ('FIXED_LIMIT', 100),
                                        ('SPECIAL', (13,)), ('EXCLUDED', (7, 19, 97)),
                                        ('PREMISES', ())])
def test_changed_module_parameters_are_rejected(name, value, monkeypatch, record):
    monkeypatch.setattr(m, name, value)
    if name == 'PREMISES':
        # With no premise required the gate would open: the record itself still names it.
        assert m.verify_record(record, accepted_premises=()) is False
        return
    assert m.verify_record(record, accepted_premises=m.PREMISES) is False


def test_weaker_runs_are_reported_not_accepted():
    rec = m.record(100, 4, 10**6, 11)
    assert rec['complete_euler97'] is False and rec['complete_case_c'] is False
    kinds = Counter(u.get('kind', 'candidate') for u in rec['unresolved'])
    assert kinds['all-large'] == 1 and kinds['fixed'] == 2 and kinds['candidate'] >= 2
    assert m.verify_record(rec, accepted_premises=m.PREMISES) is False
    for bad in ((10, 16, 10**6, 500), (1000, -1, 10**6, 500), (1000, 16, 1, 500),
                (1000, 16, 10**6, 10), (1000.0, 16, 10**6, 500), (20000, 16, 10**6, 500)):
        with pytest.raises(ValueError):
            m.record(*bad)
    with pytest.raises(ValueError):
        m.special(31, 500, 16, 10**6)
