"""Independent referee tests for M7b.3b.3 (PR #19), Case C with k=2.

Written by the referee (Claude) from the design report's prose.  Nothing
here calls the production replay, bound, order or witness functions as a
reference: every expected value is recomputed with separate code (sympy
factoring and orders, bisection instead of the discriminant test, direct
partial sums instead of the closed-form tail, a separately written search,
and a second traversal that fixes the high residue-two label first).
The production module is imported only to be compared against.

Run:  python -m pytest tests/test_restricted_h2_residue_one_referee.py -q

A passing run checks arithmetic and finite coverage.  It does not check the
earlier reductions to the four assignments, and it is not a proof that the
logical coverage argument of the report is complete.
"""
from fractions import Fraction as Fr
from math import isqrt, prod
from pathlib import Path
import copy
import json

import pytest
from sympy import factorint, isprime, n_order, nextprime, primerange

from sigmagraph import restricted_h2_residue_one as m

ASSIGN = ((13, 7), (13, 19), (13, 127), (97, 7))
RECORD = Path(__file__).resolve().parents[1] / 'notes' / 'm7b-3b-3-arithmetic-record.json'
# Referee's own results, obtained before reading the pinned record.
NODES = {(13, 7): 241, (13, 19): 483, (13, 127): 419, (97, 7): 28}
SURVIVORS = {(13, 7): {11}, (13, 19): {23, 29}, (13, 127): {29, 47}, (97, 7): set()}
ROWS = {(13, 7, 11), (13, 19, 23), (13, 19, 29), (13, 127, 29), (13, 127, 47)}


def F2(t):
    return t * t + t + 1


def sigma(q, a):
    return sum(q**j for j in range(a + 1))


def ab(q, a):
    return Fr(sigma(q, a), q**a)


def val(n, q):
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def slow_order(q, s):
    x, d = q % s, 1
    while x != 1:
        x, d = x * q % s, d + 1
    return d


# --------------------------------------------------------------------------
# Item 1.  Budgets, forced root statuses, supplier rule.
# --------------------------------------------------------------------------

def test_three_adic_facts_behind_the_budget():
    for q in primerange(5, 4000):
        f = factorint(F2(q))
        assert f.get(3, 0) == (1 if q % 3 == 1 else 0)
        assert all(t % 3 == 1 for t in f if t != 3)
    for q in (7, 13, 19, 97, 127):                 # residue-one exceptional labels
        for a in range(1, 80):
            assert val(sigma(q, a), 3) == val(a + 1, 3)
    for s in (11, 17, 23, 29, 47, 53):             # high residue two, even exponent
        for b in range(4, 60, 2):
            assert sigma(s, b) % 3 == 1
    assert sigma(3, 2) == 13


def referee_root(p, r):
    """Statuses forced by 3^2 || N, 7 | N, 5 not dividing N and Q={p,r}."""
    st = {3: 'O', 5: 'A', p: 'E', r: 'H'}
    for chain in ((13, 61, 97), (7, 19, 127)):     # each label forces the next
        for q in chain:
            if q in st:
                break
            st[q] = 'O'
    return st


def test_chain_arithmetic_and_reduction_to_four_assignments():
    assert factorint(F2(3)) == {13: 1}
    assert factorint(F2(13)) == {3: 1, 61: 1}
    assert factorint(F2(61)) == {3: 1, 13: 1, 97: 1}
    assert factorint(F2(97)) == {3: 1, 3169: 1}
    assert factorint(F2(7)) == {3: 1, 19: 1}
    assert factorint(F2(19)) == {3: 1, 127: 1}
    assert factorint(F2(127)) == {3: 1, 5419: 1}
    assert factorint(F2(31)) == {3: 1, 331: 1} and factorint(62) == {2: 1, 31: 1}
    A0, B0 = (13, 61, 97), (7, 19, 127)
    assert all(q % 4 == 3 for q in B0)             # no Euler candidate in B0
    # Re-derive the ordered pairs: p in A0, r in B0, at most two ordinary
    # residue-one labels among the forced ones.
    ok = []
    for p in A0:
        for r in B0:
            forced = {q for q, v in referee_root(p, r).items() if v == 'O' and q % 3 == 1}
            if p == 61:
                forced |= {31, 331}                # p+1 = 2*31, F(31) = 3*331
            if len(forced) <= 2:
                ok.append((p, r))
    assert tuple(ok) == ASSIGN == m.ASSIGNMENTS


@pytest.mark.parametrize('Q', ASSIGN)
def test_root_statuses_and_index_nondivisibility(Q):
    p, r = Q
    code = {'A': m.ABSENT, 'O': m.ORDINARY, 'H': m.HIGH, 'E': m.EULER}
    mine = referee_root(p, r)
    assert {q: code[v] for q, v in mine.items()} == m.root(p, r)
    base = {q for q, v in mine.items() if v == 'O' and q % 3 == 1}
    # If 3 | e+1 then F(p) | sigma(p^e); if 3 | a+1 then F(r) | sigma(r^a).
    # Follow ordinary arrows two steps and count ordinary residue-one labels.
    for q in (p, r):
        forced, frontier = set(base), {t for t in factorint(F2(q)) if t != 3 and t not in Q}
        for _ in range(2):
            forced |= frontier
            frontier = {t for u in frontier for t in factorint(F2(u)) if t != 3 and t not in Q} - forced
        assert len(forced) + 1 > 2                 # U + v3(index) would exceed 2
    assert len(base) <= 2
    if Q in ((13, 127), (97, 7)):
        assert len(base) == 2                      # both slots already named
    assert n_order(p, 5) == 4 and n_order(r, 5) % 2 == 0
    odd = {t: e for t, e in factorint(p + 1).items() if t != 2}
    assert odd == ({7: 1} if p == 13 else {7: 2})


@pytest.mark.parametrize('Q', ASSIGN)
def test_supplier_rule_by_brute_force(Q):
    p, r = Q
    # Order one never occurs here: no admissible s divides p-1 or r-1.
    assert set(factorint(p - 1)) | set(factorint(r - 1)) <= {2, 3, 7}
    for s in primerange(11, 301):
        if s % 3 != 2:
            continue
        got = []
        for q, start, step in ((p, 2, 4), (r, 1, 2)):
            d = slow_order(q, s)
            assert d == m.order(q, s) == n_order(q, s) and d > 1 and d % 3 != 0
            base = val(q**d - 1, s)
            hit = False
            period = list(range(start, 2 * step * (s - 1) + 1, step))
            lifted = [i * s**j for i in period if i % d == 0 for j in (1, 2)]
            for idx in period + lifted:             # all admissible index classes
                assert idx % step == start % step
                if pow(q, idx, s) == 1:
                    x = pow(q, idx, s**8) - 1       # exact: valuations here are < 8
                    assert x != 0
                    v = val(x, s)
                    hit = True
                else:
                    v = 0
                assert v == (base + val(idx, s) if idx % d == 0 else 0)
            if hit:
                got.append((q, d))
            assert hit == ((d % 4 != 0) if q == p else (d % 2 == 1))
        assert tuple(got) == m.suppliers(p, r, s)


# --------------------------------------------------------------------------
# Item 2.  Regular-source envelope.
# --------------------------------------------------------------------------

def referee_envelope(p, r, D=16, B=10**6):
    x = Fr(isqrt(B * B // p) + 1, B)
    y = Fr(isqrt(B * B // r) + 1, B)
    sols, nvec = [], 0
    for d in range(1, D + 1):
        for i in range(d + 1):
            nvec += 1
            n = p**i * r**(d - i)
            lo, hi = 1, isqrt(n) + 1               # F is increasing: bisection
            while lo < hi:
                mid = (lo + hi) // 2
                if F2(mid) < n:
                    lo = mid + 1
                else:
                    hi = mid
            if F2(lo) == n:
                sols.append((i, d - i, lo))
    return x, y, nvec, sols


EXPECTED_INTEGER_SOLUTIONS = {
    (13, 7): [(0, 1, 2), (1, 0, 3), (1, 1, 9), (0, 3, 18)],
    (13, 19): [(1, 0, 3), (1, 2, 68)],
    (13, 127): [(1, 0, 3), (2, 1, 146)],
    (97, 7): [(0, 1, 2), (0, 3, 18)],
}


@pytest.mark.parametrize('Q', ASSIGN)
def test_envelope_prefix_and_tail(Q):
    p, r = Q
    x, y, nvec, sols = referee_envelope(p, r)
    assert nvec == 152
    assert 0 < x < 1 and 0 < y < 1 and x * x * p > 1 and y * y * r > 1
    # Rounding is tight: one grid step lower no longer dominates.
    assert (x - Fr(1, 10**6))**2 * p <= 1 and (y - Fr(1, 10**6))**2 * r <= 1
    # Integer solutions do exist in the prefix.  None is an odd prime that is
    # 2 mod 3, which is all the argument needs; "no solutions" is false
    # without the residue filter.
    assert sorted(sols) == sorted(EXPECTED_INTEGER_SOLUTIONS[Q])
    assert all(not (t >= 5 and t % 6 == 5) for _, _, t in sols)
    assert all(not (isprime(t) and t % 3 == 2 and t != 2) for _, _, t in sols)
    prod_sols, T = m.regular_bound(Q)
    assert prod_sols == ()
    # Tail by direct partial sums plus a crude remainder, not the closed form.
    N = 140
    partial = sum(x**i * y**(d - i) for d in range(17, N + 1) for i in range(d + 1))
    w = max(x, y)
    remainder = w**(N + 1) * (N + 2) / (1 - w)**2      # > sum_{d>N} (d+1) w^d
    tail = T / Fr(36, 25)
    assert partial < tail < partial + remainder
    assert remainder < Fr(1, 10**40)
    assert 0 < T < Fr(1, 10**6)
    rec = json.loads(RECORD.read_text())
    case = next(c for c in rec['cases'] if tuple(c['assignment']) == Q)
    assert Fr(case['regular_bound']) == T and case['regular_solutions'] == []


def test_envelope_inequalities():
    # z_t sqrt(F(t)) < ((t+1)/t)^2 <= 36/25 for t >= 5, compared after squaring.
    for t in range(5, 3000):
        z = Fr(t + 1, t * t)
        assert z * z * F2(t) < Fr(t + 1, t)**4 <= Fr(36, 25)**2
        assert F2(t) < F2(t + 1)                   # one t per exponent vector
        assert ab(t, 2) == 1 + z
    # prod(1+z) <= 1/(1-T) whenever the z are positive with sum <= T < 1.
    for zs in ([Fr(1, 3), Fr(1, 4), Fr(1, 5)], [Fr(1, 10**7)] * 9, [Fr(9, 10)]):
        T = sum(zs)
        assert prod(1 + z for z in zs) <= 1 / (1 - T)


@pytest.mark.parametrize('D,same', [(8, True), (24, True), (4, False)])
def test_degree_sensitivity(D, same):
    got = {Q: Search(*Q, D=D).run().survivors() for Q in ASSIGN}
    assert (got == SURVIVORS) is same


# --------------------------------------------------------------------------
# Item 3.  Independent finite search.
# --------------------------------------------------------------------------

def referee_T(p, r, D):
    x, y, _, sols = referee_envelope(p, r, D)
    head = sum(x**i * y**j for i in range(D + 1) for j in range(D + 1 - i))
    exact = sum((Fr(t + 1, t * t) for _, _, t in sols if t >= 5 and t % 6 == 5), Fr(0))
    return Fr(36, 25) * (1 / ((1 - x) * (1 - y)) - head) + exact


class Search:
    """Label search written from Section 4 of the report."""

    def __init__(self, p, r, limit=300, D=16, strip=True, fixed_high=None, no_high=False):
        self.p, self.r, self.limit, self.strip = p, r, limit, strip
        self.no_high = no_high or fixed_high is not None
        self.T = referee_T(p, r, D)
        self.root = referee_root(p, r)
        if fixed_high is not None:
            self.root[fixed_high] = 'H'
        self.labels = [q for q in primerange(7, limit + 1) if q not in self.root]
        self.nodes, self.reasons, self.leaves = 0, {}, []

    def end(self, why):
        self.reasons[why] = self.reasons.get(why, 0) + 1

    def run(self):
        st, inc, lo, up = dict(self.root), {}, Fr(1), Fr(1)
        for q, v in st.items():
            if v == 'O':
                for t, e in factorint(F2(q)).items():
                    inc[t] = inc.get(t, 0) + e
                lo, up = lo * ab(q, 2), up * ab(q, 2)
            elif v == 'E':
                for t, e in factorint(q + 1).items():
                    if t != 2:
                        inc[t] = inc.get(t, 0) + e
                lo, up = lo * ab(q, 1), up * Fr(q, q - 1)
            elif v == 'H':
                lo, up = lo * ab(q, 4), up * Fr(q, q - 1)
        self.go(0, st, inc, lo, up)
        return self

    def go(self, i, st, inc, lo, up):
        p, r = self.p, self.r
        self.nodes += 1
        st, inc = dict(st), dict(inc)
        while True:
            one = sorted(q for q, v in st.items() if v == 'O' and q % 3 == 1)
            if len(one) > 2 or inc.get(3, 0) > 2:
                return self.end('budget')
            if any(st.get(t) == 'A' for t in inc):
                return self.end('absent')
            if any(inc.get(q, 0) > 2 for q, v in st.items() if v == 'O'):
                return self.end('capacity')
            pend = sorted(t for t in inc if t not in st)
            assert all(t % 3 == 1 and isprime(t) for t in pend)
            if len(one) + len(pend) > 2:
                return self.end('pending')
            if not pend:
                break
            t, full = pend[0], len(one) + len(pend) == 2
            st[t] = 'O'
            lo, up = lo * ab(t, 2), up * ab(t, 2)
            n = F2(t)
            if full and self.strip:
                for v in [3, p, r] + one + pend:
                    while n % v == 0:
                        n //= v
                        inc[v] = inc.get(v, 0) + 1
                if n != 1:
                    return self.end('smooth')
            else:
                for q, e in factorint(n).items():
                    inc[q] = inc.get(q, 0) + e
        while i < len(self.labels) and self.labels[i] in st:
            i += 1
        if lo > 2:
            return self.end('lower')
        high = [q for q, v in st.items() if v == 'H' and q % 3 == 2]
        slots = (1 - len(high)) + (2 - len(one)) + (4 - sum(inc.get(q, 0) for q in one))
        assert slots >= 0
        fill = []
        q = self.labels[i] if i < len(self.labels) else nextprime(self.limit)
        while len(fill) < slots:                   # smallest unassigned primes, no table
            if q not in st:
                fill.append(q)
            q = nextprime(q)
        A = up * prod((Fr(q, q - 1) for q in fill), start=Fr(1))
        if A < 2 * (1 - self.T):
            return self.end('upper')
        if i == len(self.labels):
            self.end('survive')
            self.leaves.append((st, lo, A, fill))
            return
        q = self.labels[i]
        opts = ['A', 'O']
        if (q % 3 == 2 and not high and not self.no_high
                and (n_order(p, q) % 4 != 0 or n_order(r, q) % 2 == 1)):
            opts.append('H')
        for v in opts:
            st2, inc2 = dict(st), dict(inc)
            st2[q] = v
            if v == 'O':
                for t, e in factorint(F2(q)).items():
                    inc2[t] = inc2.get(t, 0) + e
                self.go(i + 1, st2, inc2, lo * ab(q, 2), up * ab(q, 2))
            elif v == 'H':
                self.go(i + 1, st2, inc2, lo * ab(q, 4), up * Fr(q, q - 1))
            else:
                self.go(i + 1, st2, inc2, lo, up)

    def survivors(self):
        out = set()
        for st, *_ in self.leaves:
            hs = [q for q, v in st.items() if v == 'H' and q % 3 == 2]
            out.add(hs[0] if hs else None)
        return out


@pytest.mark.parametrize('Q', ASSIGN)
def test_independent_search_matches_pinned_replay(Q):
    S = Search(*Q).run()
    assert S.nodes == NODES[Q] and S.survivors() == SURVIVORS[Q]
    rec = json.loads(RECORD.read_text())
    case = next(c for c in rec['cases'] if tuple(c['assignment']) == Q)
    assert case['stats'] == dict(S.reasons, nodes=S.nodes)
    code = {'O': 1, 'H': 2, 'E': 3}
    mine = sorted((sorted([q, code[v]] for q, v in st.items() if v != 'A'), str(lo), str(A))
                  for st, lo, A, _ in S.leaves)
    theirs = sorted((leaf['status'], leaf['lower'], leaf['finite_upper']) for leaf in case['leaves'])
    assert mine == theirs
    stats, leaves = m.replay(Q)
    assert stats == case['stats'] and json.loads(json.dumps(leaves)) == case['leaves']
    for st, lo, A, fill in S.leaves:
        # Each retained leaf: products recomputed from the status list alone.
        assert lo == prod(ab(q, {'O': 2, 'H': 4, 'E': 1}[v]) for q, v in st.items() if v != 'A') <= 2
        assert A >= 2 * (1 - S.T)
        # Padding uses primes above the cutoff, i.e. it is not limited to
        # labels below 300, and every padded label is unassigned.
        assert all(q > 300 and isprime(q) and q not in st for q in fill)
        assert fill == sorted(fill) and len(set(fill)) == len(fill)
        gaps = [q for q in primerange(301, fill[-1]) if q not in st and q not in fill] if fill else []
        assert not gaps


def test_total_nodes_and_leaf_shapes():
    runs = {Q: Search(*Q).run() for Q in ASSIGN}
    assert sum(S.nodes for S in runs.values()) == 1171
    assert sum(len(S.leaves) for S in runs.values()) == 5
    extra = {}
    for Q, S in runs.items():
        for st, *_ in S.leaves:
            s = next(q for q, v in st.items() if v == 'H' and q % 3 == 2)
            extra[(*Q, s)] = sorted(q for q, v in st.items() if v == 'O' and q not in S.root)
    assert set(extra) == ROWS
    assert extra[(13, 127, 47)] == [107] and all(v == [] for k, v in extra.items() if k != (13, 127, 47))


@pytest.mark.parametrize('Q', ASSIGN)
def test_second_traversal_fixing_the_high_label_first(Q):
    p, r = Q
    alive = set()
    for s in primerange(11, 301):
        if s % 3 != 2:
            continue
        if n_order(p, s) % 4 == 0 and n_order(r, s) % 2 == 0:
            continue                                # no supplier: s cannot be high
        if Search(p, r, fixed_high=s).run().leaves:
            alive.add(s)
    assert alive == SURVIVORS[Q]
    # The high residue-two label cannot exceed the cutoff.
    assert Search(p, r, no_high=True).run().leaves == []


@pytest.mark.parametrize('limit', [280, 400, 500, 1000])
def test_larger_or_nearby_cutoffs_stay_inside_the_witness_rows(limit):
    for Q in ASSIGN:
        S = Search(*Q, limit=limit).run()
        got = S.survivors()
        assert None not in got and {(*Q, s) for s in got} <= ROWS
        stats, leaves = m.replay(Q, limit)          # same counts at other cutoffs
        assert stats == dict(S.reasons, nodes=S.nodes) and len(leaves) == len(S.leaves)


@pytest.mark.parametrize('limit', [50, 100, 200])
def test_smaller_cutoffs_are_not_certificates(limit):
    uncovered = set()
    for Q in ASSIGN:
        S = Search(*Q, limit=limit).run()
        got = S.survivors()
        uncovered |= {(*Q, s) for s in got} - ROWS
        stats, leaves = m.replay(Q, limit)
        assert stats == dict(S.reasons, nodes=S.nodes)
        assert sorted(leaf['lower'] for leaf in leaves) == sorted(str(lo) for _, lo, _, _ in S.leaves)
        theirs = set()
        for leaf in leaves:
            hs = [q for q, v in leaf['status'] if v == m.HIGH and q % 3 == 2]
            theirs.add(hs[0] if hs else None)
        assert theirs == got
    assert uncovered


def test_search_without_the_stripping_shortcut():
    # Full factorization of every forced F(t) instead of the two-slot test.
    for Q in ASSIGN:
        S = Search(*Q, strip=False).run()
        assert S.nodes == NODES[Q] and S.survivors() == SURVIVORS[Q]


# --------------------------------------------------------------------------
# Item 4.  The five high-label exclusions.
# --------------------------------------------------------------------------

@pytest.mark.parametrize('row', sorted(ROWS))
def test_witness_from_scratch(row):
    p, r, s = row
    dp, dr = slow_order(p, s), slow_order(r, s)
    assert dr % 2 == 0                              # r never supplies s
    assert dp > 1 and dp % 4 != 0 and (s - 1) % dp == 0
    assert val(p**dp - 1, s) == 1                   # so b = 1 + v_s(e+1), s^3 | e+1
    full = factorint(sigma(p, dp - 1))              # sigma(p^(d-1)) | sigma(p^e)
    root = referee_root(p, r)
    present = {q for q, v in root.items() if v != 'A'} | {s} | (set(full) - {2})
    for q in sorted(set(full) - {2, p, r, s}):
        if q % 3 == 2 and q < 10**6:                # one ordinary step from small seeds
            present |= set(factorint(F2(q)))
    forced = {q for q in present if q % 3 == 1 and q not in (p, r)}
    assert len(forced) >= 3
    prod_row = next(x for x in m.EXCLUSIONS if x[:3] == row)
    _, _, _, d, seeds, edges = prod_row
    assert d == dp
    assert all(isprime(q) and full.get(q, 0) >= 1 for q in seeds)
    assert not ({2, 3, p, r, s} & set(seeds))
    cited = {q for q, v in root.items() if v == 'O' and q % 3 == 1} | {q for q in seeds if q % 3 == 1}
    for q, targets in edges:
        assert q in seeds and q % 3 == 2            # ordinary residue-two source
        f = factorint(F2(q))
        assert all(t in f and t % 3 == 1 and t not in (p, r) for t in targets)
        cited |= set(targets)
    assert len(cited) >= 3 and cited <= forced
    w = m.witness(prod_row)
    assert w['order'] == dp and w['base_valuation'] == 1 and w['min_index_valuation'] == 3
    assert set(w['ordinary_one']) == cited


def test_every_retained_leaf_is_covered_and_nothing_else_is_claimed():
    assert {x[:3] for x in m.EXCLUSIONS} == ROWS
    rec = json.loads(RECORD.read_text())
    assert rec['unresolved'] == [] and len(rec['witnesses']) == 5
    assert {(w['p'], w['r'], w['s']) for w in rec['witnesses']} == ROWS
    leaves = {(*c['assignment'], q) for c in rec['cases'] for leaf in c['leaves']
              for q, v in leaf['status'] if v == 2 and q % 3 == 2}
    assert leaves == ROWS


# --------------------------------------------------------------------------
# Item 5.  Secondary deductions (arithmetic premises only).
# --------------------------------------------------------------------------

def test_secondary_case_arithmetic():
    assert factorint(F2(331)) == {3: 1, 7: 1, 5233: 1} and isprime(5233)
    assert all(q % 4 == 3 for q in (31, 331, 7, 19, 127))
    C = ab(3, 2) * ab(13, 2) * ab(61, 1) * ab(31, 4) * ab(7, 2) * ab(19, 4)
    B1 = ab(3, 2) * ab(5, 4) * ab(13, 2) * ab(61, 1) * ab(31, 4)
    B2 = ab(3, 2) * ab(5, 4) * ab(13, 2) * ab(61, 1) * ab(31, 2) * ab(331, 4)
    B3 = ab(3, 2) * ab(5, 4) * ab(13, 2) * ab(61, 2) * ab(97, 4)
    assert C == Fr(262550300210, 130162330753) > 2
    assert B1 == Fr(298124882, 145231125) > 2
    assert B2 == Fr(3761292034082, 1826833809125) > 2
    assert B3 == Fr(69861591041, 34795658125) > 2
    # The undecided sub-branches do not close by the same lower products.
    assert ab(3, 2) * ab(13, 2) * ab(61, 1) * ab(31, 4) * ab(7, 4) < 2
    assert ab(3, 2) * ab(13, 2) * ab(61, 1) * ab(31, 2) * ab(331, 4) * ab(7, 4) < 2
    assert ab(3, 2) * ab(5, 4) * ab(13, 4) < 2 and ab(3, 2) * ab(5, 4) * ab(13, 2) * ab(61, 4) < 2
    # Case B: Euler 13 or 97 forces 7; high 13 never supplies 5; 61 can.
    assert (13 + 1) % 7 == 0 and (97 + 1) % 7 == 0
    assert all(sigma(13, c) % 5 != 0 for c in range(2, 200, 2))
    assert any(sigma(61, c) % 5 == 0 for c in range(2, 200, 2))
    # Euler supply at 5: zero for order 4, v5(e+1) for p=1, v5(p+1)+v5(e+1) for p=-1.
    for p in (13, 37, 73, 97, 31, 61, 181, 19, 109, 349):
        if p % 4 != 1:
            continue
        for e in range(1, 400, 4):
            v = val(sigma(p, e), 5)
            want = {1: val(e + 1, 5), 4: val(p + 1, 5) + val(e + 1, 5)}.get(p % 5, 0)
            assert v == want


# --------------------------------------------------------------------------
# Item 6.  Record verifier under edits.
# --------------------------------------------------------------------------

def _relabel(b):
    for row in b['cases'][0]['leaves'][0]['status']:
        if row == [11, 2]:
            row[0] = 17


EDITS = {
    'node count': lambda b: b['cases'][0]['stats'].__setitem__('nodes', 242),
    'reason counts': lambda b: b['cases'][1]['stats'].update(upper=7, lower=3),
    'leaf dropped': lambda b: b['cases'][1]['leaves'].pop(),
    'leaf relabeled': _relabel,
    'leaf lower': lambda b: b['cases'][0]['leaves'][0].__setitem__('lower', '2'),
    'leaf upper': lambda b: b['cases'][0]['leaves'][0].__setitem__('finite_upper', '1'),
    'bound zero': lambda b: b['cases'][0].__setitem__('regular_bound', '0'),
    'bound nudged': lambda b: b['cases'][2].__setitem__(
        'regular_bound', str(Fr(b['cases'][2]['regular_bound']) + Fr(1, 10**40))),
    'fake solution': lambda b: b['cases'][0]['regular_solutions'].append([1, 1, 9]),
    'assignment': lambda b: b['cases'][0].__setitem__('assignment', [13, 31]),
    'cases reordered': lambda b: b['cases'].reverse(),
    'case removed': lambda b: b['cases'].pop(),
    'witness removed': lambda b: b['witnesses'].pop(),
    'witness order': lambda b: b['witnesses'][0].__setitem__('order', 5),
    'witness seed': lambda b: b['witnesses'][0].__setitem__('seeds', [2411]),
    'witness labels': lambda b: b['witnesses'][4].__setitem__('ordinary_one', [7, 19]),
    'witness valuation': lambda b: b['witnesses'][0].__setitem__('base_valuation', 2),
    'chain': lambda b: b['chains'].__setitem__('61', [3, 13]),
    'limit': lambda b: b.__setitem__('limit', 100),
    'degree': lambda b: b.__setitem__('degree', 8),
    'grid': lambda b: b.__setitem__('grid', 10**5),
    'schema': lambda b: b.__setitem__('schema_version', 2),
    'unresolved entry': lambda b: b['unresolved'].append({'assignment': [13, 7]}),
    'extra key': lambda b: b.__setitem__('note', 'x'),
    'missing key': lambda b: b.pop('witnesses'),
    'float count': lambda b: b['cases'][0]['stats'].__setitem__('nodes', 241.5),
    'string count': lambda b: b['cases'][0]['stats'].__setitem__('nodes', '241'),
}


@pytest.mark.parametrize('name', sorted(EDITS))
def test_edited_record_is_rejected(name):
    rec = json.loads(RECORD.read_text())
    assert m.verify_record(rec)
    bad = copy.deepcopy(rec)
    EDITS[name](bad)
    assert bad != rec
    assert m.verify_record(bad) is False


@pytest.mark.parametrize('value', [None, [], '', 0, {}, {'cases': []}])
def test_non_records_are_rejected(value):
    assert m.verify_record(value) is False


BAD_ROWS = {
    'wrong order': (13, 7, 11, 5, (30941,), ((30941, (157, 433, 14083)),)),
    'no supplier': (13, 7, 17, 16, (30941,), ((30941, (157, 433, 14083)),)),
    'two suppliers': (13, 7, 23, 11, (419, 859), ((419, (13537,)),)),
    'composite seed': (13, 7, 11, 10, (2411 * 30941,), ((30941, (157, 433, 14083)),)),
    'seed not a divisor': (13, 7, 11, 10, (157,), ((30941, (157, 433, 14083)),)),
    'no seeds': (13, 7, 11, 10, (), ((30941, (157, 433, 14083)),)),
    'unknown source': (13, 7, 11, 10, (30941,), ((2411, (5815333,)),)),
    'Euler source': (13, 7, 11, 10, (30941,), ((13, (61,)),)),
    'composite target': (13, 7, 11, 10, (30941,), ((30941, (157 * 433,)),)),
    'target not a divisor': (13, 7, 11, 10, (30941,), ((30941, (163,)),)),
    'two labels only': (13, 7, 11, 10, (30941,), ((30941, (157, 433)),)),
    'unpinned assignment': (13, 31, 11, 10, (30941,), ((30941, (157, 433, 14083)),)),
    'label five': (13, 7, 5, 4, (30941,), ((30941, (157, 433, 14083)),)),
    'prime seed that does not divide': (13, 127, 47, 46, (31,), ()),
    'seed equal to two': (13, 127, 47, 46, (2,), ()),
}


@pytest.mark.parametrize('name', sorted(BAD_ROWS))
def test_invalid_witness_rows_raise(name):
    with pytest.raises(ValueError):
        m.witness(BAD_ROWS[name])


def test_a_different_valid_witness_is_accepted():
    # The verifier checks evidence; it is not tied to the five pinned rows.
    assert factorint(F2(2411)) == {5815333: 1} and 5815333 % 3 == 1
    w = m.witness((13, 7, 11, 10, (2411, 30941), ((2411, (5815333,)), (30941, (157, 433)))))
    assert w['ordinary_one'] == [157, 433, 5815333]


def test_missing_witness_leaves_an_unresolved_leaf(monkeypatch):
    for k in range(5):
        rows = m.EXCLUSIONS[:k] + m.EXCLUSIONS[k + 1:]
        monkeypatch.setattr(m, 'EXCLUSIONS', rows)
        partial = m.record()
        gone = {(*u['assignment'], q) for u in partial['unresolved']
                for q, v in u['leaf']['status'] if v == m.HIGH and q % 3 == 2}
        assert gone == ROWS - {x[:3] for x in rows}
        assert m.verify_record(partial) is False
        monkeypatch.undo()
    assert m.verify_record(m.record())


def test_smaller_production_cutoff_is_not_verified(monkeypatch):
    full = m.replay
    monkeypatch.setattr(m, 'replay', lambda Q: full(Q, 100))
    partial = m.record()
    assert partial['unresolved'] and m.verify_record(partial) is False
