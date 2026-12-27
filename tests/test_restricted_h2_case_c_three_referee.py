"""Independent referee tests for M7b.3b.5a (PR #21): Case C, k=3, partial.

Written by the referee (Claude) from the design report's prose.  Expected
values are recomputed here with separate code: sympy factoring and
primality (production uses trial division), bisection instead of the
discriminant test, partial sums instead of the closed-form tail, a
separately written search, and a symbolic re-derivation of the paper
reductions.  The production module is imported only to be compared against.

Run:  python -m pytest tests/test_restricted_h2_case_c_three_referee.py -q

A passing run checks the eight fixed-support exclusions and the residual
disjunction.  It does not re-prove the five recorded premises, and it says
nothing about the residual branches, which remain open.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt, prod
from pathlib import Path
import copy
import hashlib
import json

import pytest
from sympy import factorint, isprime, nextprime, primerange

from sigmagraph import restricted_h2_case_c_three as m

RECORD = Path(__file__).resolve().parents[1] / 'notes' / 'm7b-3b-5a-arithmetic-record.json'
FIXED = ((61, 7, 31), (61, 7, 331), (97, 7, 19), (97, 13, 19),
         (97, 19, 61), (97, 7, 127), (97, 13, 127), (97, 19, 127))
A0, B0 = (13, 61, 97), (7, 19, 127)
# Referee's own results.
NODES = dict(zip(FIXED, (51, 19, 35, 69, 29, 5, 17, 1)))
REASONS = {
    (61, 7, 31): {'U': 13, 'absent': 3, 'lower': 1, 'smooth': 7, 'upper': 2},
    (61, 7, 331): {'U': 8, 'absent': 1, 'upper': 1},
    (97, 7, 19): {'U': 15, 'absent': 1, 'lower': 1, 'upper': 1},
    (97, 13, 19): {'U': 18, 'absent': 5, 'capacity': 3, 'smooth': 7, 'upper': 2},
    (97, 19, 61): {'U': 12, 'absent': 1, 'capacity': 1, 'upper': 1},
    (97, 7, 127): {'U': 2, 'upper': 1},
    (97, 13, 127): {'U': 7, 'capacity': 1, 'upper': 1},
    (97, 19, 127): {'smooth': 1},
}
ADMISSIBLE = {(97, 7, 19): [((0, 1, 1), 11)], (97, 19, 61): [((0, 4, 1), 2819)]}
# Every integer solution of F(t) = p^i r^j s^k in the degree-16 prefix.
INTEGER = {
    (61, 7, 31): [2, 5, 18], (61, 7, 331): [2, 18], (97, 7, 19): [2, 11, 18, 30],
    (97, 13, 19): [3, 35, 68], (97, 19, 61): [2819], (97, 7, 127): [2, 18],
    (97, 13, 127): [3, 35, 146], (97, 19, 127): [],
}


def F2(t):
    return t * t + t + 1


def ab(q, a):
    return Fr(sum(q**j for j in range(a + 1)), q**a)


def val(n, q):
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


# --------------------------------------------------------------------------
# Item 1.  Budget, chains and the paper reductions.
# --------------------------------------------------------------------------

def test_three_adic_budget_and_chain_arithmetic():
    for q in primerange(5, 3000):
        f = factorint(F2(q))
        assert f.get(3, 0) == (1 if q % 3 == 1 else 0)
        assert all(t % 3 == 1 for t in f if t != 3)
    for q in (7, 13, 19, 31, 61, 97, 127, 331):          # every nonordinary label used
        for a in range(1, 60):
            assert val(sum(q**j for j in range(a + 1)), 3) == val(a + 1, 3)
    assert factorint(F2(3)) == {13: 1} and factorint(F2(13)) == {3: 1, 61: 1}
    assert factorint(F2(61)) == {3: 1, 13: 1, 97: 1} and factorint(F2(97)) == {3: 1, 3169: 1}
    assert factorint(F2(7)) == {3: 1, 19: 1} and factorint(F2(19)) == {3: 1, 127: 1}
    assert factorint(F2(127)) == {3: 1, 5419: 1}
    assert factorint(F2(31)) == {3: 1, 331: 1} and factorint(F2(331)) == {3: 1, 7: 1, 5233: 1}
    assert factorint(62) == {2: 1, 31: 1} and factorint(98) == {2: 1, 7: 2} and factorint(14) == {2: 1, 7: 1}
    assert all(q % 4 == 3 for q in B0 + (31, 331)) and all(q % 4 == 1 for q in A0)
    assert all(q % 3 == 1 for q in A0 + B0 + (31, 331, 5233))
    facts = m.paper_facts()
    assert facts['factors'] == {'3': [13], '7': [3, 19], '13': [3, 61], '19': [3, 127],
                                '31': [3, 331], '61': [3, 13, 97], '331': [3, 7, 5233]}


def forced_ordinary(p, high):
    """Ordinary residue-one labels forced by 3^2, by 7 | N and by p+1, following
    ordinary arrows.  p may be the string 'P' (unknown, outside both triples);
    high labels may be strings (unknown labels outside every chain).  Stops as
    soon as three are found."""
    Q = {p} | set(high)
    present = {7, 13}
    if isinstance(p, int):
        present |= set(factorint(p + 1)) - {2}
    done = set()
    while True:
        ordinary = {t for t in present if t not in Q}
        if len(ordinary) > 2 or not ordinary - done:
            return ordinary
        t = min(ordinary - done)
        done.add(t)
        present |= set(factorint(F2(t))) - {3}


def test_euler_61_reduction():
    universe = [7, 13, 19, 127, 31, 331, 97, 5233, 'X', 'Y']
    alive = {frozenset(h) for h in combinations(universe, 2) if len(forced_ordinary(61, h)) <= 2}
    assert alive == {frozenset(h) for h in ((7, 31), (7, 331), (19, 31))}
    lower = ab(3, 2) * ab(13, 2) * ab(61, 1) * ab(31, 4) * ab(7, 2) * ab(19, 4)
    assert lower == Fr(262550300210, 130162330753) > 2            # removes (19, 31)
    assert str(lower) == m.paper_facts()['p61_lower']
    assert forced_ordinary(61, (19, 31)) == {7, 13}               # so that product is the right one
    assert {(61, 7, 31), (61, 7, 331)} == {Q for Q in FIXED if Q[0] == 61}


def test_euler_97_disjunction():
    universe = [7, 13, 19, 61, 127, 3169, 'X', 'Y']
    alive = {frozenset(h) for h in combinations(universe, 2)
             if (19 in h or 127 in h) and len(forced_ordinary(97, h)) <= 2}
    rows = {frozenset(Q[1:]) for Q in FIXED if Q[0] == 97}
    # The chains alone already remove {19,127} (7, 13 and 61 would be ordinary),
    # so that fixed-support row is redundant; the other five need the search.
    assert alive == rows - {frozenset((19, 127))} and len(rows) == 6 and len(alive) == 5
    assert forced_ordinary(97, (19, 127)) == {7, 13, 61}
    # With neither 19 nor 127 high, 7 must be high and the partner is free.
    assert len(forced_ordinary(97, ('X', 'Y'))) > 2
    for other in (13, 61, 'X'):
        assert len(forced_ordinary(97, (7, other))) <= 2
    assert m.paper_facts()['p97_disjunction'] == [dict(high=19, other=[7, 13, 61]),
                                                  dict(high=127, other=[7, 13, 19])]


def test_euler_outside_and_residual_disjunction_is_exhaustive():
    alive = [(a, b) for a in A0 for b in B0 if len(forced_ordinary('P', (a, b))) <= 2]
    assert alive == [(13, 7), (13, 19), (13, 127), (61, 7), (61, 19), (97, 7)]
    dead = {(a, b): forced_ordinary('P', (a, b)) for a in A0 for b in B0 if (a, b) not in alive}
    assert set(dead) == set(m.OUTSIDE_EXCLUDED) == {(61, 127), (97, 19), (97, 127)}
    stated = {tuple(row['high']): set(row['ordinary']) for row in m.paper_facts()['outside']}
    for pair, labels in stated.items():
        # The stated labels are forced: 7 and 13, and one more from F(7) or F(13).
        assert len(labels) == 3 and {7, 13} <= labels
        third = (labels - {7, 13}).pop()
        assert third not in pair and (third in factorint(F2(7)) or third in factorint(F2(13)))
    # Both triples must meet Q; a pair avoiding one of them is impossible.
    assert len(forced_ordinary('P', ('X', 7))) > 2 and len(forced_ordinary('P', (13, 'X'))) > 2
    rem = m.remaining()
    assert rem == dict(euler13=dict(high_meets=[7, 19, 127]),
                       euler97=dict(high_contains=7, other_excludes=[7, 19, 97, 127]),
                       euler_outside_A0=dict(high_pairs=alive))
    # Euler 13: the only constraint from the chains is that a high label lies in B0.
    assert len(forced_ordinary(13, ('X', 'Y'))) > 2
    assert all(len(forced_ordinary(13, (b, 'X'))) <= 2 for b in B0)


# --------------------------------------------------------------------------
# Item 2.  Three-label regular-source envelope.
# --------------------------------------------------------------------------

def referee_envelope(Q, D=16, B=10**6):
    x = [Fr(isqrt(B * B // q) + 1, B) for q in Q]
    admissible, integer, nvec, head = [], [], 0, Fr(0)
    for d in range(D + 1):
        for i in range(d + 1):
            for j in range(d - i + 1):
                k = d - i - j
                head += x[0]**i * x[1]**j * x[2]**k
                if d == 0:
                    continue
                nvec += 1
                n = Q[0]**i * Q[1]**j * Q[2]**k
                lo, hi = 1, isqrt(n) + 1
                while lo < hi:                       # F is increasing: bisection
                    mid = (lo + hi) // 2
                    if F2(mid) < n:
                        lo = mid + 1
                    else:
                        hi = mid
                if F2(lo) == n:
                    integer.append(lo)
                    if lo >= 11 and lo % 6 == 5 and lo % 5:
                        admissible.append(((i, j, k), lo))
    tail = Fr(144, 121) * (1 / prod(1 - z for z in x) - head)
    return x, nvec, sorted(admissible), sorted(integer), tail


@pytest.fixture(scope='module')
def record():
    return json.loads(RECORD.read_text())


@pytest.mark.parametrize('Q', FIXED)
def test_envelope(Q, record):
    x, nvec, admissible, integer, tail = referee_envelope(Q)
    assert nvec == 968
    assert all(0 < z < 1 and z * z * q > 1 and (z - Fr(1, 10**6))**2 * q <= 1 for z, q in zip(x, Q))
    assert admissible == ADMISSIBLE.get(Q, []) and integer == INTEGER[Q]
    # Every rejected integer solution is not a possible ordinary label:
    # even, a multiple of 3, the absent 5, or a proper multiple of 5.
    for t in set(integer) - {t for _, t in admissible}:
        assert t % 2 == 0 or t % 3 == 0 or t % 5 == 0
        assert not (isprime(t) and t % 3 == 2 and t not in (2, 5))
    assert 0 < tail < Fr(1, 10**6)
    sols, T = m.regular_bound(Q, 16, 10**6)
    assert sorted(sols) == admissible and T == tail
    case = next(c for c in record['cases'] if tuple(c['Q']) == Q)
    assert case['tail'] == str(tail) and case['solutions'] == [[list(v), t] for v, t in admissible]
    # Tail by partial sums of the three-variable series plus a crude remainder.
    w, N = max(x), 120
    two = [sum(x[0]**i * x[1]**(d - i) for i in range(d + 1)) for d in range(N + 1)]
    part = sum(sum(two[d - k] * x[2]**k for k in range(d + 1)) for d in range(17, N + 1))
    rem = w**(N + 1) * (N + 3)**2 / (1 - w)**3        # > sum_{d>N} C(d+2,2) w^d
    assert part < tail / Fr(144, 121) < part + rem


def test_prefix_solutions_and_inequalities():
    assert isprime(2819) and 2819 % 6 == 5 and factorint(F2(2819)) == {19: 4, 61: 1}
    assert 2819 > m.LIMIT                             # beyond the label cutoff, still counted
    assert factorint(F2(11)) == {7: 1, 19: 1}
    assert factorint(F2(35)) == {13: 1, 97: 1} and 35 % 6 == 5      # rejected only as a multiple of 5
    assert factorint(F2(5)) == {31: 1}                               # the absent label 5
    for t in range(11, 4000):
        z = Fr(t + 1, t * t)
        assert z * z * F2(t) < Fr(t + 1, t)**4 <= Fr(144, 121)**2
        assert ab(t, 2) == 1 + z and F2(t) < F2(t + 1)
    for zs in ([Fr(1, 3), Fr(1, 4), Fr(1, 5)], [Fr(2820, 2819**2), Fr(1, 10**7)], [Fr(9, 10)]):
        assert prod(1 + z for z in zs) <= 1 / (1 - sum(zs))


# --------------------------------------------------------------------------
# Items 3 and 4.  Independent finite replay.
# --------------------------------------------------------------------------

class Search:
    """Fixed-support label search written from Section 4 of the report."""

    def __init__(self, Q, limit=500, D=16, strip=True, order=('A', 'O'), extra_slots=0):
        self.Q, self.limit, self.strip, self.order, self.extra = Q, limit, strip, order, extra_slots
        _, _, self.sols, _, self.tail = referee_envelope(Q, D)
        self.labels = [q for q in primerange(11, limit + 1) if q not in Q]
        self.nodes, self.reasons, self.trace, self.leaves = 0, {}, [], []

    def end(self, why, st, inc, **extra):
        self.reasons[why] = self.reasons.get(why, 0) + 1
        code = {'A': 0, 'O': 1, 'H': 2, 'E': 3}
        self.trace.append(dict(reason=why, status=sorted((q, code[v]) for q, v in st.items()),
                               incoming=sorted(inc.items()), **extra))

    def run(self):
        p, r, s = self.Q
        st = {3: 'O', 5: 'A', 7: 'O'}
        st.update({p: 'E', r: 'H', s: 'H'})
        inc = {}
        for n in (F2(3), p + 1) + ((F2(7),) if st[7] == 'O' else ()):
            for t, e in factorint(n).items():
                if t != 2:
                    inc[t] = inc.get(t, 0) + e
        self.go(0, st, inc)
        return self

    def go(self, i, st, inc):
        Q = self.Q
        self.nodes += 1
        st, inc = dict(st), dict(inc)
        while True:
            one = {q for q, v in st.items() if v == 'O' and q % 3 == 1}
            pend = set(inc) - set(st)
            assert all(q % 3 == 1 and isprime(q) for q in pend)
            if len(one | pend) > 2 or inc.get(3, 0) > 2:
                return self.end('U', st, inc)
            if any(st.get(q) == 'A' for q in inc):
                return self.end('absent', st, inc)
            if any(inc.get(q, 0) > 2 for q, v in st.items() if v == 'O'):
                return self.end('capacity', st, inc)
            if not pend:
                break
            q = min(pend)
            st[q] = 'O'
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
        lo = prod((ab(q, {'O': 2, 'H': 4, 'E': 1}[v]) for q, v in st.items() if v != 'A'), start=Fr(1))
        if lo > 2:
            return self.end('lower', st, inc, lower=str(lo))
        up = prod((ab(q, 2) if v == 'O' else Fr(q, q - 1) for q, v in st.items() if v != 'A'), start=Fr(1))
        while i < len(self.labels) and self.labels[i] in st:
            i += 1
        slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one) + self.extra
        assert slots >= 0
        pad = []
        q = self.labels[i] if i < len(self.labels) else nextprime(self.limit)
        while len(pad) < slots:                      # smallest unassigned primes, no table
            if q not in st and q not in Q:
                pad.append(q)
            q = nextprime(q)
        A = up * prod((Fr(q, q - 1) for q in pad), start=Fr(1))
        T = self.tail + sum((Fr(t + 1, t * t) for _, t in self.sols if t not in st), Fr(0))
        if 0 <= T < 1 and A < 2 * (1 - T):
            return self.end('upper', st, inc, A=str(A), T=str(T))
        if i == len(self.labels):
            code = {'O': 1, 'H': 2, 'E': 3}
            leaf = dict(status=sorted((q, code[v]) for q, v in st.items() if v != 'A'),
                        lower=str(lo), finite_upper=str(A), regular_bound=str(T))
            self.leaves.append(leaf)
            return self.end('open', st, inc, leaf=leaf)
        q = self.labels[i]
        for v in self.order:
            st2, inc2 = dict(st), dict(inc)
            st2[q] = v
            if v == 'O':
                for t, e in factorint(F2(q)).items():
                    inc2[t] = inc2.get(t, 0) + e
            self.go(i + 1, st2, inc2)

    def digest(self):
        return hashlib.sha256(json.dumps(self.trace, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


@pytest.fixture(scope='module')
def runs():
    return {Q: Search(Q).run() for Q in FIXED}


@pytest.mark.parametrize('Q', FIXED)
def test_search_reproduces_the_record(Q, runs, record):
    S = runs[Q]
    assert S.nodes == NODES[Q] and S.reasons == REASONS[Q] and S.leaves == []
    assert sum(S.reasons.values()) == (S.nodes + 1) // 2          # binary tree: terminals
    case = next(c for c in record['cases'] if tuple(c['Q']) == Q)
    assert case['stats'] == dict(sorted(dict(S.reasons, nodes=S.nodes).items()))
    assert case['leaves'] == []
    assert case['transcript_sha256'] == S.digest()                 # whole terminal trace
    prod_case = m.replay(Q, 500, 16, 10**6)
    assert json.loads(json.dumps(prod_case)) == case


def test_totals():
    rec = json.loads(RECORD.read_text())
    assert [tuple(c['Q']) for c in rec['cases']] == list(FIXED) == list(m.FIXED)
    assert sum(c['stats']['nodes'] for c in rec['cases']) == 226 == sum(NODES.values())
    assert sum(c['stats'].get('open', 0) for c in rec['cases']) == 0


@pytest.mark.parametrize('Q', FIXED)
def test_every_terminal_is_a_valid_contradiction(Q, runs):
    S = runs[Q]
    p, r, s = Q
    names = {0: 'A', 1: 'O', 2: 'H', 3: 'E'}
    for t in S.trace:
        st = {q: names[v] for q, v in t['status']}
        inc = dict(t['incoming'])
        assert st[3] == 'O' and st[5] == 'A' and st[p] == 'E' and st[r] == 'H' and st[s] == 'H'
        assert st[7] == ('H' if 7 in Q else 'O')
        assert all(isprime(q) for q in list(st) + list(inc))
        ordinary = [q for q, v in st.items() if v == 'O']
        one = {q for q in ordinary if q % 3 == 1}
        pend = set(inc) - set(st)
        if t['reason'] == 'U':
            assert len(one | pend) > 2 and all(q % 3 == 1 for q in pend)
        elif t['reason'] == 'absent':
            assert any(st.get(q) == 'A' for q in inc)
        elif t['reason'] == 'capacity':
            assert any(inc.get(q, 0) > 2 for q in ordinary)
        elif t['reason'] == 'smooth':
            allowed = {3, p, r, s} | one | pend
            assert len(one | pend) == 2 and t['cofactor'] > 1
            assert all(t['cofactor'] % q for q in allowed)         # a prime outside the support
        elif t['reason'] == 'lower':
            lo = prod(ab(q, {'O': 2, 'H': 4, 'E': 1}[v]) for q, v in st.items() if v != 'A')
            assert lo == Fr(t['lower']) > 2
        elif t['reason'] == 'upper':
            assert not pend and len(one) <= 2
            slots = 2 - len(one) + 4 - sum(inc.get(q, 0) for q in one)
            pad, q = [], 7
            while len(pad) < slots:                  # smallest primes with no status at all
                q = nextprime(q)
                if q not in st:
                    pad.append(q)
            up = prod(ab(q, 2) if v == 'O' else Fr(q, q - 1) for q, v in st.items() if v != 'A')
            A = up * prod((Fr(q, q - 1) for q in pad), start=Fr(1))
            _, _, sols, _, tail = referee_envelope(Q)
            T = tail + sum((Fr(u + 1, u * u) for _, u in sols if u not in st), Fr(0))
            assert A == Fr(t['A']) and T == Fr(t['T']) and 0 <= T < 1 and A < 2 * (1 - T)
        else:
            raise AssertionError('open leaf')


def test_multiplicities_and_forced_labels(runs):
    # p+1 = 2*7^2 at p=97: 7 receives two units at once when it is ordinary.
    assert dict(factorint(98)) == {2: 1, 7: 2}
    for Q in ((97, 13, 19), (97, 19, 61), (97, 13, 127), (97, 19, 127)):      # 7 ordinary
        assert all(dict(t['incoming'])[7] >= 2 for t in runs[Q].trace)
    assert any(t['reason'] == 'capacity' and dict(t['incoming'])[7] == 3 for t in runs[(97, 13, 19)].trace)
    # Forced labels beyond the cutoff are expanded, and 2819 is never dropped.
    assert max(q for t in runs[(61, 7, 31)].trace for q, _ in t['status']) == 5113 > 500
    assert max(q for t in runs[(97, 13, 19)].trace for q, _ in t['status']) == 8011 > 500
    for t in runs[(97, 19, 61)].trace:
        if t['reason'] == 'upper':
            assert Fr(t['T']) > Fr(2820, 2819**2)
    # 11 is assigned in (97,7,19); its term leaves T only then.
    seen = {dict(t['status']).get(11) for t in runs[(97, 7, 19)].trace if t['reason'] == 'upper'}
    for t in runs[(97, 7, 19)].trace:
        if t['reason'] == 'upper':
            has11 = 11 in dict(t['status'])
            assert (Fr(t['T']) > Fr(12, 121)) is (not has11)
    assert seen <= {None, 0, 1}


@pytest.mark.parametrize('kwargs', [dict(order=('O', 'A')), dict(strip=False), dict(limit=200),
                                    dict(limit=1000), dict(D=8), dict(D=24), dict(extra_slots=2)])
def test_other_traversals_and_parameters_also_close(kwargs):
    for Q in FIXED:
        S = Search(Q, **kwargs).run()
        assert S.leaves == []
        if set(kwargs) <= {'order', 'strip', 'limit', 'D'} and kwargs.get('D', 16) >= 16:
            assert S.nodes == NODES[Q]


@pytest.mark.parametrize('kwargs,open_cases', [(dict(limit=11), 7), (dict(limit=50), 4),
                                               (dict(limit=100), 2), (dict(D=4), 3), (dict(D=2), 7)])
def test_weaker_parameters_leave_explicit_open_leaves(kwargs, open_cases):
    got = [Q for Q in FIXED if Search(Q, **kwargs).run().leaves]
    assert len(got) == open_cases
    limit, degree = kwargs.get('limit', 500), kwargs.get('D', 16)
    theirs = [Q for Q in FIXED if m.replay(Q, limit, degree, 10**6)['leaves']]
    assert theirs == got
    for Q in FIXED:
        mine = Search(Q, **kwargs).run()
        row = m.replay(Q, limit, degree, 10**6)
        assert row['stats'] == dict(sorted(dict(mine.reasons, nodes=mine.nodes).items()))
        assert row['transcript_sha256'] == mine.digest()


# --------------------------------------------------------------------------
# Item 5.  Record, premises and negative tests.
# --------------------------------------------------------------------------

def test_record_is_reproduced_byte_for_byte(record):
    assert RECORD.read_text() == json.dumps(m.record(), sort_keys=True, separators=(',', ':')) + '\n'
    assert m.verify_record(record, accepted_premises=m.PREMISES) is True
    assert record['complete_case_c'] is False
    assert record['scope'] == 'H=2; v3(N)=2; Case C; k=3; partial M7b.3b.5a'
    assert len(record['premises']) == 5 and len(record['cases']) == 8


def test_every_premise_must_be_accepted(record):
    assert m.verify_record(record) is False
    for k in range(len(m.PREMISES)):
        assert m.verify_record(record, accepted_premises=m.PREMISES[:k] + m.PREMISES[k + 1:]) is False
    assert m.verify_record(record, accepted_premises=None) is False
    assert m.verify_record(record, accepted_premises=' '.join(m.PREMISES)) is False


EDITS = {
    'scope': lambda b: b.__setitem__('scope', 'H=2; v3(N)=2; Case C; k=3'),
    'complete claim': lambda b: b.__setitem__('complete_case_c', True),
    'complete claim as int': lambda b: b.__setitem__('complete_case_c', 0),
    'premise dropped': lambda b: b['premises'].pop(),
    'premise reworded': lambda b: b['premises'].__setitem__(4, 'M7b.3b.3 accepted'),
    'limit': lambda b: b.__setitem__('limit', 11),
    'degree': lambda b: b.__setitem__('degree', 8),
    'grid': lambda b: b.__setitem__('grid', 10**5),
    'remaining emptied': lambda b: b.__setitem__('remaining', {}),
    'residual Euler 13 omitted': lambda b: b['remaining'].pop('euler13'),
    'residual Euler 97 omitted': lambda b: b['remaining'].pop('euler97'),
    'residual pair omitted': lambda b: b['remaining']['euler_outside_A0']['high_pairs'].pop(),
    'residual pair altered': lambda b: b['remaining']['euler_outside_A0']['high_pairs'].__setitem__(0, [13, 31]),
    'residual exclusion widened': lambda b: b['remaining']['euler97']['other_excludes'].append(13),
    'cases emptied': lambda b: b.__setitem__('cases', []),
    'case removed': lambda b: b['cases'].pop(),
    'cases reordered': lambda b: b['cases'].reverse(),
    'case support': lambda b: b['cases'][0].__setitem__('Q', [61, 7, 19]),
    'node count': lambda b: b['cases'][0]['stats'].__setitem__('nodes', 49),
    'reason counts': lambda b: b['cases'][0]['stats'].update(U=12, upper=3),
    'digest': lambda b: b['cases'][3].__setitem__('transcript_sha256', '0' * 64),
    'tail': lambda b: b['cases'][0].__setitem__('tail', '0'),
    'solution removed': lambda b: b['cases'][4].__setitem__('solutions', []),
    'solution added': lambda b: b['cases'][3]['solutions'].append([[1, 1, 0], 35]),
    'fake open leaf': lambda b: b['cases'][0]['leaves'].append({'status': []}),
    'paper lower product': lambda b: b['paper_facts'].__setitem__('p61_lower', '2'),
    'paper factor': lambda b: b['paper_facts']['factors'].__setitem__('331', [3, 7]),
    'paper outside row removed': lambda b: b['paper_facts']['outside'].pop(),
    'extra key': lambda b: b.__setitem__('note', 'x'),
    'missing key': lambda b: b.pop('paper_facts'),
}


@pytest.mark.parametrize('name', sorted(EDITS))
def test_edited_record_is_rejected(name, record):
    bad = copy.deepcopy(record)
    EDITS[name](bad)
    assert m.verify_record(bad, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('value', [None, [], '', 0, {}, {'cases': []}])
def test_non_records_are_rejected(value):
    assert m.verify_record(value, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('name,value', [('LIMIT', 11), ('LIMIT', 200), ('DEGREE', 8), ('GRID', 10**5)])
def test_parameter_mismatch_is_rejected(name, value, monkeypatch):
    monkeypatch.setattr(m, name, value)
    rec = m.record()
    assert rec[name.lower()] == value                  # the record reports what was run
    assert m.verify_record(rec, accepted_premises=m.PREMISES) is False


def test_structural_changes_are_rejected(monkeypatch):
    good = m.record()
    monkeypatch.setattr(m, 'FIXED', m.FIXED[:-1])       # a fixed-support branch omitted
    assert m.verify_record(m.record(), accepted_premises=m.PREMISES) is False  # reject even self-consistent truncation
    assert m.verify_record(good, accepted_premises=m.PREMISES) is False
    monkeypatch.undo()
    monkeypatch.setattr(m, 'OUTSIDE_EXCLUDED', m.OUTSIDE_EXCLUDED + ((13, 7),))
    assert m.record()['remaining'] != good['remaining']
    assert m.verify_record(m.record(), accepted_premises=m.PREMISES) is False
    assert m.verify_record(good, accepted_premises=m.PREMISES) is False
    monkeypatch.undo()
    assert m.verify_record(good, accepted_premises=m.PREMISES) is True


def test_invalid_parameters_raise():
    for bad in (((61, 7, 31), 10, 16, 10**6), ((61, 7, 31), 20000, 16, 10**6),
                ((61, 7, 31), 500.0, 16, 10**6), ((61, 7, 31), 500, -1, 10**6),
                ((61, 7, 31), 500, 16, 1), ((13, 7, 19), 500, 16, 10**6),
                ((7, 61, 31), 500, 16, 10**6)):
        with pytest.raises(ValueError):
            m.replay(*bad)
