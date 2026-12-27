"""Independent referee tests for M7b.4 (PR #25): the divisor sieve for f+1.

Written by the referee (Claude) from the design report's prose.  Expected
values are recomputed here with separate code: sympy primality and
factoring, a traversal that rebuilds incoming counts and the lower product
from the assigned sources at every node, and an upper product computed
term by term.  The production module is imported only to be compared
against.

Run:  python -m pytest tests/test_restricted_h2_layers_referee.py -q

A passing run checks the new step: for an odd perfect N with H=2 and
f = v3(N) >= 8, no d in D divides f+1, and 13 | f+1 or 43 | f+1 forces
f > 80.  It does not re-prove f >= 8, which rests on the earlier chain.
Tests named "synthetic" use made-up data to exercise a rule and prove
nothing about N.  The test named "observation" records a referee finding
that goes beyond the PR's claim.
"""
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import prod
from pathlib import Path
import copy
import hashlib
import json

import pytest
from sympy import divisor_count, factorint, isprime, n_order, nextprime, primerange

from sigmagraph import restricted_h2_layers as m

NOTES = Path(__file__).resolve().parents[1] / 'notes'
RECORD = NOTES / 'm7b-4-arithmetic-record.json'
D = (9, 11, 15, 17, 19, 21, 23, 25, 29, 31, 35, 37, 39, 41, 47, 49, 53)
# Referee's own results: node counts (split, capacity, abundant, open) per row.
COUNTS = {
    9: (129, 5, 31, 0), 11: (42, 2, 11, 0), 13: (168, 13, 28, 2), 15: (24, 1, 12, 0),
    17: (101, 18, 11, 0), 19: (272, 19, 40, 0), 21: (252, 13, 51, 0), 23: (122, 9, 30, 0),
    25: (12, 1, 4, 0), 29: (76, 10, 8, 0), 31: (82, 14, 19, 0), 35: (34, 0, 9, 0),
    37: (87, 4, 27, 0), 39: (56, 4, 14, 0), 41: (184, 10, 51, 0), 43: (30, 5, 2, 1),
    47: (135, 10, 31, 0), 49: (149, 5, 29, 0), 53: (56, 1, 16, 0)}
UNUSED = {15: 4561, 21: 368089, 35: 2664097031, 43: 380808546861411923,
          49: 51157 * 131713, 53: 3747607031112307667}
OPEN = {13: [(0, 797161), (797161, 398581)], 43: [(0, 431)]}
GAP_COUNTS = {13: dict(split=14870, abundant=2984, capacity=1580, open=3),
              43: dict(split=6072, abundant=905, capacity=854, open=2)}
SURVIVORS = {
    13: {41: [[797161, 398581, [41, 1723, 990151]], [0, 797161, [41, 1723, 990151]]],
         383: [[7210204801, 797161, [383, 147073, 3605102401]]]},
    43: {41: [[0, 431, [41, 1723, 990151]]], 383: [[7210204801, 431, [383, 147073, 3605102401]]]}}
TAIL = Fr(281647891017, 19429904687500)
LOWER_MARGIN = Fr(6709373156805655300254202441, 214886783492639700614761841828539)
Q43 = 380808546861411923                       # the second prime of the 43rd layer

SMALL = [int(q) for q in primerange(3, 20000)]
SMALL6 = [int(q) for q in primerange(3, 10**6)]


def F2(t):
    return t * t + t + 1


def ab(q, a=2):
    return Fr(sum(q**j for j in range(a + 1)), q**a)


def dig(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def plain(v):
    return json.loads(json.dumps(v))


@lru_cache(None)
def wit(n):
    """The report's witness rule: primes below 20000, then a prime cofactor below 10^14."""
    used = []
    for t in SMALL:
        if t * t > n:
            break
        while n % t == 0:
            used.append(t)
            n //= t
    if 1 < n < 10**14 and isprime(n):
        used.append(n)
        n = 1
    return tuple(used), n


@lru_cache(None)
def wit_strong(n):
    """More witnesses: primes below 10^6, then any prime cofactor."""
    used = []
    for t in SMALL6:
        if t * t > n:
            break
        while n % t == 0:
            used.append(t)
            n //= t
    if n > 1 and isprime(n):
        used.append(n)
        n = 1
    return tuple(used), n


def by_bits(pending):
    return min(pending, key=lambda q: (q.bit_length(), -q))


def tree(labels, seed=None, p=0, r=0, order=min, w=wit):
    counts, live, events, unused, lower = Counter(), [], [], set(), []

    def W(n):
        f, rest = w(n)
        if rest > 1:
            unused.add((n, rest))
        return f

    def visit(O, euler, high):
        inc = Counter(labels)                   # rebuilt from the assigned sources
        lo = ab(3, 8)
        for t in O:
            inc.update(W(F2(t)))
            lo *= ab(t)
        if euler:
            inc.update(W((euler + 1) // 2))
            lo *= ab(euler, 1)
        if high:
            lo *= ab(high, 4)

        def log(reason, q=0):
            counts[reason] += 1
            assert sum(counts.values()) < 50000
            events.append((sorted(O), euler, high, sorted(inc.items()), str(lo), reason, q))
        if any(inc[t] > 2 for t in O):
            return log('capacity')
        if lo > 2:
            lower.append(lo)
            return log('abundant')
        pending = set(inc) - O - {3, euler, high}
        if not pending:
            live.append([euler, high, sorted(O)])
            return log('open')
        q = order(pending)
        log('split', q)
        visit(O | {q}, euler, high)
        if not euler and q % 4 == 1:
            visit(O, q, high)
        if not high:
            visit(O, euler, q)
    visit(frozenset({seed} if seed else ()), p, r)
    return dict(counts=dict(counts), live=live, transcript=dig(events), partial=sorted(unused),
                least_lower=str(min(lower)) if lower else None), events


def roles(live):
    return sorted({(p, r) for p, r, _ in live})


def gap(d, high, limit=800, **kw):
    labels = LAYERS[d]
    trials = [(int(q), tree(labels, seed=int(q), **kw)[0]) for q in primerange(5, limit + 1)]
    fifth, rest = wit(sum(high**i for i in range(5)))
    five = tree(fifth, p=5, r=high, **kw)[0]
    b = [Fr(row['least_lower']) for _, row in trials if row['least_lower']]
    return dict(high=high, fifth=list(fifth), unused=rest, five=five, seeds=len(trials),
                transcript=dig(trials), survivors={str(q): row['live'] for q, row in trials if row['live']},
                partial=sorted({x for _, row in trials for x in row['partial']}),
                counts=dict(sum((Counter(row['counts']) for _, row in trials), Counter())),
                least_lower=str(min(b)) if b else None), trials


def upper(small=(41, 383), limit=800, slots=240, degree=8):
    pad = [int(q) for q in primerange(limit + 1, 10**5)][:slots]
    L = int(nextprime(limit))
    x, y = Fr(7, 25), Fr(1, 20)
    C, z = Fr(L + 1, L)**2, Fr(L + 1, L * L)
    T = sum(min(z, C * x**i * y**(d - i)) for d in range(1, degree + 1) for i in range(d + 1))
    head = sum(x**i * y**(d - i) for d in range(degree + 1) for i in range(d + 1))
    T += C * (1 / ((1 - x) * (1 - y)) - head)                 # every degree above the prefix
    A = (Fr(3, 2) * Fr(13, 12) * Fr(431, 430) * prod((ab(q) for q in small), start=Fr(1))
         * prod((Fr(q, q - 1) for q in pad), start=Fr(1)))
    return pad, A, T, (A / (1 - T) if T < 1 else None)


@pytest.fixture(scope='module')
def record():
    return json.loads(RECORD.read_text())


LAYERS = {int(k): tuple(v['labels']) for k, v in json.loads(RECORD.read_text())['layers'].items()}


@pytest.fixture(scope='module')
def trees():
    return {d: tree(LAYERS[d]) for d in LAYERS}


@pytest.fixture(scope='module')
def gaps():
    return {13: gap(13, 797161), 43: gap(43, 431)}


# --------------------------------------------------------------------------
# Item 1.  Scope and dependency chain.
# --------------------------------------------------------------------------

def test_scope_and_premises(record):
    assert 3 % 4 == 3                                       # f is even
    # the divisor statements stand alone: d | f+1 with d >= 9 already gives f >= 8
    assert min(D + (13, 43)) - 1 >= 8
    assert len(m.PREMISES) == 11 and record['premises'] == list(m.PREMISES)
    joined = ' '.join(m.PREMISES)
    for key in ('Euler form', 'Nielsen 2015', 'M7b.1', 'M7b.2', 'M7b.3a', 'M7b.3c', 'M7b.3b f=2',
                'M7b.3b.2', 'M7b.3b.3', 'M7b.3b.4', 'M7b.3b.5a', 'M7b.3b.5b', 'M7b.3b.5c',
                'M7b.3b.5d'):
        assert key in joined, key
    assert record['conclusion'] == 'H=2 implies v3(N)>=58'
    report = ' '.join((NOTES / 'm7b-4-design-report.md').read_text().split())
    for phrase in ("Nagell's original was not inspected", 'Neither Singh nor Nazarov is used',
                   'A lower bound on f in that slice does not exclude H=1',
                   'would require a separate justification for H<2'):
        assert phrase in report, phrase
    for name in ('m7b-3b-5d', 'm7b-3c', 'm7b-3a', 'm7b-2'):
        assert (NOTES / (name + '-design-report.md')).exists()


# --------------------------------------------------------------------------
# Item 2.  Budgets, orders and primitive divisors.
# --------------------------------------------------------------------------

def test_valuation_formulas():
    for q in primerange(5, 400):
        f = factorint(F2(q))
        assert f.get(3, 0) == (q % 3 == 1) and all(t % 3 == 1 for t in f if t != 3)
    for q in (7, 13, 797161, 398581):                        # residue one: v3 = v3(index)
        for a in range(1, 40):
            s = sum(q**j for j in range(a + 1))
            assert (s % 3 == 0) == ((a + 1) % 3 == 0)
    for q in (5, 11, 17, 29, 41):                            # residue two
        for a in range(2, 30, 2):
            assert sum(q**j for j in range(a + 1)) % 3 == 1
        if q % 4 == 1:
            for e in range(1, 30, 4):
                s = sum(q**j for j in range(e + 1))
                assert factorint(s).get(3, 0) == factorint(q + 1).get(3, 0) + factorint(e + 1).get(3, 0)
    # p = 5 mod 12: 3 has even order, so sigma(3^f) never supplies p for odd f+1
    for p in primerange(5, 3000):
        if p % 12 == 5:
            assert n_order(3, p) % 2 == 0
    assert n_order(3, 5) == 4
    # lifting the exponent for sigma(3^f) = (3^n - 1)/2
    for q in (11, 13, 23, 757, 1093):
        h = n_order(3, q)
        for n in range(1, 400, 2):
            v = factorint((3**n - 1) // 2, limit=q + 1).get(q, 0)
            want = 0 if n % h else factorint(3**h - 1).get(q, 0) + factorint(n // h).get(q, 0)
            assert v == want


def test_primitive_divisors_and_residue_one_count():
    prim = {}
    for d in range(3, 82, 2):
        f = factorint((3**d - 1) // 2, limit=10**6)
        hits = [q for q in f if isprime(q) and n_order(3, q) == d]
        assert hits, d
        prim[d] = min(hits)
        assert (prim[d] % 3 == 1) or d % 3
    assert len(set(prim.values())) == len(prim)
    for n in range(9, 82, 2):
        b = factorint(n).get(3, 0)
        mm = n // 3**b
        with3 = [d for d in range(3, n + 1, 2) if n % d == 0 and d % 3 == 0]
        assert len(with3) == b * divisor_count(mm)
        assert all(prim[d] % 3 == 1 for d in with3)
        assert sum(1 for d in range(3, n + 1, 2) if n % d == 0) == divisor_count(n) - 1


# --------------------------------------------------------------------------
# Item 3.  Layers and witnesses.
# --------------------------------------------------------------------------

def test_layer_products():
    assert set(LAYERS) == set(D) | {13, 43} == set(m.LAYERS)
    for d, labels in LAYERS.items():
        n = (3**d - 1) // 2
        full = factorint(n)
        want = Counter(labels)
        assert labels == m.LAYERS[d] and list(labels) == sorted(labels)
        assert all(isprime(q) and full[q] >= e for q, e in want.items()), d
        assert n % prod(labels) == 0 and n // prod(labels) == UNUSED.get(d, 1)
        assert all(n_order(3, q) in (d, *[k for k in range(3, d, 2) if d % k == 0]) for q in want)
        # multiplicity: nothing listed more often than it divides
        assert all(e <= full[q] for q, e in want.items())
    assert Counter(LAYERS[15]) == Counter({11: 2, 13: 1}) and factorint(3**5 - 1) == {2: 1, 11: 2}
    assert Counter(LAYERS[39])[13] == 2 and factorint((3**39 - 1) // 2)[13] == 2
    assert LAYERS[13] == (797161,) and (3**13 - 1) // 2 == 797161
    assert isprime(Q43) and (3**43 - 1) // 2 == 431 * Q43


def test_witnesses_agree_and_are_genuine(trees, gaps):
    inputs = set()
    for d in LAYERS:
        for e in trees[d][1]:
            inputs |= {F2(t) for t in e[0]} | ({(e[1] + 1) // 2} if e[1] else set())
    for g in gaps.values():
        inputs |= {n for n, _ in g[0]['partial']}
    for d in (13, 43):
        for q in primerange(5, 801):
            inputs.add(F2(int(q)))
    assert len(inputs) > 200
    for n in inputs:
        used, rest = wit(n)
        assert m.witnesses(n) == (used, rest)
        assert prod(used) * rest == n and all(isprime(q) for q in used)
    for n in (F2(13), F2(757), F2(61), F2(797161), F2(398581), F2(431), (797161 + 1) // 2):
        assert wit(n)[1] == 1 and Counter(wit(n)[0]) == Counter(factorint(n))
    assert wit(F2(13)) == ((3, 61), 1) and wit(F2(61)) == ((3, 13, 97), 1)
    assert wit(F2(757)) == ((3, 13, 14713), 1) and wit((797161 + 1) // 2) == ((398581,), 1)
    # an unused cofactor is composite-or-large and is simply left out
    used, rest = wit(F2(Q43))
    assert used == (7, 19, 79, 13477) and rest > 10**14


def test_d9_role_pairs(trees):
    res, ev = trees[9]

    def role(e, q):
        return 'O' if q in e[0] else 'E' if e[1] == q else 'H' if e[2] == q else '-'
    leaves = Counter((role(e, 13), role(e, 757)) for e in ev if e[5] != 'split')
    assert set(leaves) == {('O', 'O'), ('O', 'H'), ('O', 'E'), ('H', 'O'), ('H', 'E'),
                           ('E', 'O'), ('E', 'H'), ('O', '-')}
    assert sum(leaves.values()) == 36 and res['live'] == []
    assert 13 % 4 == 1 and 757 % 4 == 1
    # the worked example: 13, 757, 61 all ordinary overfills 13
    caps = [x for x in ev if x[5] == 'capacity']
    assert len(caps) == 5 and all(dict(x[3])[13] == 3 and 13 in x[0] for x in caps)
    assert [x[0] for x in caps if not x[1] and not x[2]] == [[13, 61, 97, 757]]
    assert F2(13) % 61 == 0 and F2(61) % 13 == 0 and F2(757) % 13 == 0


# --------------------------------------------------------------------------
# Item 4.  The trees.
# --------------------------------------------------------------------------

def test_every_tree_matches_the_record(trees, record):
    for d in LAYERS:
        mine, row = trees[d][0], record['layers'][str(d)]
        c = mine['counts']
        assert tuple(c.get(k, 0) for k in ('split', 'capacity', 'abundant', 'open')) == COUNTS[d], d
        for key in ('counts', 'live', 'transcript', 'partial', 'least_lower'):
            assert plain(mine[key]) == row[key], (d, key)
        assert plain(m.replay(LAYERS[d])) == plain(mine)
        assert roles(mine['live']) == OPEN.get(d, [])
        assert all(not O for _, _, O in mine['live'])
    assert record['excluded'] == list(D) and record['bounded'] == [13, 43]
    assert sum(sum(c) for c in COUNTS.values()) == 2582


def test_every_node_is_justified(trees):
    for d in LAYERS:
        ev = trees[d][1]
        for O, p, r, inc, lo, reason, q in ev:
            inc = dict(inc)
            assert len(({3, p, r} - {0}) | set(O)) == len(O) + 1 + bool(p) + bool(r)   # distinct labels
            assert all(isprime(t) for t in O) and (not p or (isprime(p) and p % 4 == 1))
            want = Counter(LAYERS[d])
            for t in O:
                want.update(wit(F2(t))[0])
            if p:
                want.update(wit((p + 1) // 2)[0])
            assert inc == dict(want)
            low = ab(3, 8) * prod((ab(t) for t in O), start=Fr(1))
            low *= (ab(p, 1) if p else 1) * (ab(r, 4) if r else 1)
            assert Fr(lo) == low
            over = any(inc.get(t, 0) > 2 for t in O)
            pending = set(inc) - set(O) - {3, p, r}
            if reason == 'capacity':
                assert over
            elif reason == 'abundant':
                assert not over and low > 2
            elif reason == 'open':
                assert not over and low <= 2 and not pending
            else:
                assert not over and low <= 2 and q == min(pending)
        # preorder: a split is followed by its ordinary child
        for a, b in zip(ev, ev[1:]):
            if a[5] == 'split':
                assert b[0] == sorted(a[0] + [a[6]]) and b[1:3] == a[1:3]


@pytest.mark.parametrize('kw', [dict(order=by_bits), dict(w=wit_strong),
                                dict(order=by_bits, w=wit_strong)])
def test_other_orders_and_witnesses(kw):
    for d in LAYERS:
        res = tree(LAYERS[d], **kw)[0]
        assert roles(res['live']) == OPEN.get(d, []), d
        assert all(not O for _, _, O in res['live'])


def test_full_layers_also_close():
    for d in (15, 21, 35, 49, 53):
        full = tuple(sorted(Counter({int(q): e for q, e in factorint((3**d - 1) // 2).items()}).elements()))
        assert len(full) > len(LAYERS[d])
        assert tree(full)[0]['live'] == []


def test_observation_43_closes_for_every_f():
    # Referee observation, beyond the PR's claim.  With both primes of the 43rd
    # layer the tree has no open leaf, so 43 cannot divide f+1 at all.
    assert isprime(Q43) and Q43 < 2**64 and Q43 % 4 == 3 and n_order(3, Q43) == 43
    for kw in (dict(), dict(order=by_bits), dict(w=wit_strong)):
        assert tree((431, Q43), **kw)[0]['live'] == []
    assert m.replay((431, Q43))['live'] == []
    # by hand: 431 high leaves Q43 ordinary; 7, 19, 79 | F(Q43) are 3 mod 4 so ordinary;
    # F(79) = 3 * 7^2 * 43 then gives 7 three units
    assert all(F2(Q43) % q == 0 and q % 4 == 3 for q in (7, 19, 79))
    assert F2(79) == 3 * 7**2 * 43 and 431 % 4 == 3


# --------------------------------------------------------------------------
# Item 5.  The two gaps.
# --------------------------------------------------------------------------

@pytest.mark.parametrize('d,high', [(13, 797161), (43, 431)])
def test_gap_rows(d, high, gaps, record):
    g, trials = gaps[d]
    row = record['gaps'][str(d)]
    for key in row:
        assert plain(g[key]) == row[key], key
    assert g['counts'] == GAP_COUNTS[d] and g['seeds'] == 137
    assert [q for q, _ in trials] == [int(q) for q in primerange(5, 801)]
    assert {int(q): v for q, v in g['survivors'].items()} == SURVIVORS[d]
    # a seed is assigned once, adds F(seed) once and gets no incoming unit of its own
    for q, res in trials:
        first = tree(LAYERS[d], seed=q)[1][0]
        assert first[0] == [q] and dict(first[3]) == dict(Counter(LAYERS[d]) + Counter(wit(F2(q))[0]))
        assert Fr(first[4]) == ab(3, 8) * ab(q)
        assert plain(m.replay(LAYERS[d], seed=q)) == plain(res)
    assert dict(trials)[431]['live'] == [] and dict(trials)[5]['live'] == []
    # Euler 5: only the high label can supply 5, and it is 1 mod 5
    assert n_order(3, 5) % 2 == 0 and high % 5 == 1 and all(F2(t) % 5 for t in range(5))
    phi5 = sum(high**i for i in range(5))
    assert phi5 % prod(g['fifth']) == 0 and all(isprime(q) for q in g['fifth'])
    assert g['fifth'] == {13: [5, 2671], 43: [5, 71, 191, 510101]}[d]
    assert g['five']['live'] == [] and g['five']['counts'] == {13: dict(split=2, abundant=1),
                                                             43: dict(split=3, abundant=1)}[d]
    ev = tree(tuple(g['fifth']), p=5, r=high)[1]
    assert all(e[1] == 5 and e[2] == high for e in ev) and Fr(ev[-1][4]) > 2 and 7 in ev[-1][0]
    assert plain(m.replay(tuple(g['fifth']), p=5, r=high)) == plain(g['five'])
    # every open role pair keeps r >= 431 and p = 5 only through the free branch
    for p, r in OPEN[d]:
        assert r >= 431 and (p == 0 or p >= 13)
    for kw in (dict(order=by_bits), dict(w=wit_strong)):
        alt = gap(d, high, **kw)[0]
        assert set(alt['survivors']) <= {'41', '383'} and alt['five']['live'] == []


def test_survivor_arithmetic():
    assert F2(41) == 1723 and isprime(1723) and wit(F2(1723))[0] == (3, 990151)
    assert F2(383) == 147073 and isprime(147073) and 7210204801 % 4 == 1
    assert (7210204801 + 1) // 2 == 3605102401 and isprime(3605102401) and isprime(7210204801)
    assert 7210204801 in wit(F2(147073))[0]
    assert isprime(398581) and 797161 % 4 == 1 and 797161 % 3 == 1 and 431 % 3 == 2
    assert {797161, 398581}.isdisjoint({431})              # 13 and 43 cannot both divide f+1


def test_weaker_cutoff_is_reported():
    weak = m.record(limit=200)
    assert weak['residual'] == [12, 42] and weak['bounded'] == [] and weak['conclusion'] is None
    assert weak['upper']['closed'] is False
    assert upper(limit=200)[3] > 2 and upper(limit=700)[3] > 2
    assert m.verify_record(weak, accepted_premises=m.PREMISES) is False


# --------------------------------------------------------------------------
# Item 6.  The upper product and the disjunction.
# --------------------------------------------------------------------------

def test_upper_product(record):
    pad, A, T, U = upper()
    row = record['upper']
    assert pad == row['padding'] and len(pad) == 240 == 3 * 80 and pad[0] == 809 and pad[-1] == 2609
    assert T == TAIL == Fr(row['tail']) and A == Fr(row['base'])
    assert U == Fr(row['upper']) < 2 and Fr(row['margin']) == 2 - U and row['closed'] is True
    assert abs(U - Fr(1993472467, 10**9)) < Fr(1, 10**9)
    x, y, C, z = Fr(7, 25), Fr(1, 20), Fr(810, 809)**2, Fr(810, 809**2)
    assert x * x * 13 > 1 and y * y * 431 > 1
    # the two inequalities behind each weight, for t >= 809 and F(t) = q1^i q2^j
    for t in (809, 811, 10**6 + 3):
        assert Fr(t + 1, t * t) <= z and (t + 1)**2 > F2(t) and Fr(t + 1, t)**2 <= C
    # tail by partial sums, zero vector excluded
    part = sum(min(z, C * x**i * y**j) for i in range(60) for j in range(60) if i + j)
    assert part < T < part + Fr(1, 10**20)
    assert [(i, j) for i in range(9) for j in range(9 - i) if i + j and C * x**i * y**j > z] == \
        [(0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (4, 0), (5, 0)]
    # smaller supports only lower the sum
    assert sum(min(z, C * x**i) for i in range(1, 60)) < T and 0 < T
    env = m.envelope([41, 383], 800, 80)
    assert Fr(env['upper']) == U and Fr(env['tail']) == T and env['padding'] == pad
    # slack
    assert upper(slots=248)[3] < 2 < upper(slots=249)[3]
    assert m.envelope([41, 383], 800, 80, 8)['closed'] and not m.envelope([41, 383], 800, 80, 9)['closed']
    assert upper(degree=6)[3] == U and upper(degree=2)[3] > 2 and upper(degree=4)[3] < 2


def test_slot_count_and_classes():
    # U <= f; at most U residue-one and 2U irregular residue-two ordinary primes
    assert 80 + 2 * 80 == 240
    for q in primerange(809, 3000):
        assert ab(q) < Fr(q, q - 1)
    assert Fr(3, 2) > ab(3, 80) and Fr(13, 12) > ab(13, 1) and Fr(431, 430) > ab(431, 4)


def test_closest_lower_excess(trees, gaps, record):
    lows = []
    for d in LAYERS:
        if trees[d][0]['least_lower']:
            lows.append((Fr(trees[d][0]['least_lower']), 'layer', d))
    for d, (g, trials) in gaps.items():
        lows += [(Fr(row['least_lower']), 'seed', (d, q)) for q, row in trials if row['least_lower']]
        lows.append((Fr(g['five']['least_lower']), 'five', d))
    best = min(lows)
    assert best[0] - 2 == LOWER_MARGIN == Fr(record['lower_margin']) > 0
    assert best[1:] == ('seed', (43, 587))
    assert all(x[0] > 2 for x in lows)


def test_disjunction(record):
    assert [n for n in range(9, 58, 2) if all(n % d for d in D)] == [13, 43]
    assert [n for n in range(9, 82, 2) if n % 13 == 0 or n % 43 == 0] == [13, 39, 43, 65]
    assert record['residual'] == []
    assert [f for f in range(8, 58, 2) if all((f + 1) % d for d in D + (13, 43))] == []
    assert min(n for n in range(59, 200, 2) if all(n % d for d in D)) == 59
    # consequences quoted in Section 4
    for bad in (9, 25, 49, 15, 21, 35, 39):
        assert bad in D


# --------------------------------------------------------------------------
# Synthetic tests of single rules.
# --------------------------------------------------------------------------

def test_synthetic_rules(monkeypatch):
    # an overfull label may still be exceptional, never ordinary
    out = m.replay((13, 13, 13))
    assert out['live'] and all(13 not in O and 13 in (p, r) for p, r, O in out['live'])
    assert out['counts']['capacity'] >= 1
    out = m.replay((7, 7, 7))                              # 7 is 3 mod 4: high only
    assert roles(out['live']) == [(0, 7)]
    # two units are legal for an ordinary label
    assert any(41 in O for _, _, O in m.replay((41, 41), p=5, r=1723)['live'])
    assert m.replay((41,) * 3, p=5, r=1723)['live'] == []
    # a second Euler or high label is never created
    for p, r, O in m.replay((13, 17, 29))['live']:
        assert len({p, r} - {0}) == len([v for v in (p, r) if v])
    # equality at the lower threshold stays open
    real = m.I
    monkeypatch.setattr(m, 'I', lambda q, a=2: Fr(2) if q == 3 else Fr(1))
    assert m.replay(())['counts'] == {'open': 1}
    monkeypatch.setattr(m, 'I', lambda q, a=2: Fr(2) + Fr(1, 10**30) if q == 3 else Fr(1))
    assert m.replay(())['counts'] == {'abundant': 1}
    monkeypatch.setattr(m, 'I', real)
    # the envelope refuses a tail of one or more
    assert m.envelope([], 5, 80)['closed'] is False
    for bad in (0, 2, -1, True, 9.0):
        with pytest.raises(ValueError):
            m.witnesses(bad)


# --------------------------------------------------------------------------
# Item 7.  Record, pins and negative tests.
# --------------------------------------------------------------------------

def test_record_is_reproduced(record):
    produced = m.record()
    assert RECORD.read_text() == m.canonical(produced) + '\n'
    assert dig(record) == m.RECORD_SHA256 == '062ace8e6ac2f12f4db98688d6567d04c2042eaab5dd4552212e9f63644678c8'
    assert m.verify_record(record, accepted_premises=m.PREMISES) is True
    assert (record['limit'], record['cap'], record['degree'], record['extra']) == (800, 80, 8, 0)


def test_every_premise_must_be_accepted(record):
    assert m.verify_record(record) is False
    for k in range(len(m.PREMISES)):
        assert m.verify_record(record, accepted_premises=m.PREMISES[:k] + m.PREMISES[k + 1:]) is False
    assert m.verify_record(record, accepted_premises=None) is False


EDITS = {
    'stronger conclusion': lambda b: b.__setitem__('conclusion', 'H=2 implies v3(N)>=60'),
    'H>=3': lambda b: b.__setitem__('conclusion', 'H>=3'),
    'premise dropped': lambda b: b['premises'].pop(),
    'limit': lambda b: b.__setitem__('limit', 200),
    'cap': lambda b: b.__setitem__('cap', 100),
    'extra': lambda b: b.__setitem__('extra', 9),
    'degree': lambda b: b.__setitem__('degree', 2),
    'layer removed': lambda b: b['layers'].pop('53'),
    'layer added to excluded': lambda b: b['excluded'].append(13),
    'excluded shortened': lambda b: b['excluded'].pop(),
    'label changed': lambda b: b['layers']['9']['labels'].__setitem__(1, 761),
    'open leaf removed': lambda b: b['layers']['13']['live'].pop(),
    'open leaf role changed': lambda b: b['layers']['43']['live'][0].__setitem__(1, 433),
    'counts': lambda b: b['layers']['9']['counts'].__setitem__('split', 128),
    'transcript': lambda b: b['layers']['9'].__setitem__('transcript', '0' * 64),
    'least lower': lambda b: b['layers']['9'].__setitem__('least_lower', '3'),
    'gap removed': lambda b: b['gaps'].pop('43'),
    'survivor removed': lambda b: b['gaps']['13']['survivors'].pop('383'),
    'seed transcript': lambda b: b['gaps']['13'].__setitem__('transcript', '0' * 64),
    'five opened': lambda b: b['gaps']['13']['five']['live'].append([5, 797161, []]),
    'fifth layer': lambda b: b['gaps']['43']['fifth'].pop(),
    'bounded': lambda b: b['bounded'].pop(),
    'residual': lambda b: b['residual'].append(12),
    'upper bound': lambda b: b['upper'].__setitem__('upper', '1'),
    'upper tail': lambda b: b['upper'].__setitem__('tail', '0'),
    'padding shortened': lambda b: b['upper']['padding'].pop(),
    'upper open': lambda b: b['upper'].__setitem__('closed', False),
    'lower margin': lambda b: b.__setitem__('lower_margin', '1'),
    'extra key': lambda b: b.__setitem__('note', 'x'),
    'missing key': lambda b: b.pop('upper'),
}


def test_edited_records_are_rejected(record, monkeypatch):
    true = m.record()
    for name, edit in EDITS.items():
        bad = copy.deepcopy(record)
        edit(bad)
        assert bad != record, name
        assert m.verify_record(bad, accepted_premises=m.PREMISES) is False, name
        # with the pin moved to the edited value, comparison with the regenerated record rejects it
        monkeypatch.setattr(m, 'RECORD_SHA256', dig(bad))
        monkeypatch.setattr(m, 'record', lambda: copy.deepcopy(true))
        assert m.verify_record(bad, accepted_premises=m.PREMISES) is False, name
        # and a self-consistent altered regeneration fails the pin
        monkeypatch.undo()
        monkeypatch.setattr(m, 'record', lambda bad=bad: bad)
        assert m.verify_record(bad, accepted_premises=m.PREMISES) is False, name
        assert m.verify_record(record, accepted_premises=m.PREMISES) is False, name
        monkeypatch.undo()
    monkeypatch.setattr(m, 'RECORD_SHA256', dig({**record, 'note': 'x'}))
    assert m.verify_record({**record, 'note': 'x'}, accepted_premises=m.PREMISES) is False   # real regeneration
    monkeypatch.undo()
    assert m.record() == true
    for value in (None, [], '', 0, {}, {'layers': {}}):
        assert m.verify_record(value, accepted_premises=m.PREMISES) is False


PREMISES_COPY = tuple(m.PREMISES)


@pytest.mark.parametrize('name,value', [
    ('LIMIT', 200), ('CAP', 100), ('DEGREE', 2), ('RECORD_SHA256', '0' * 64), ('PREMISES', ()),
    ('PREMISES', PREMISES_COPY[:-1]), ('GAPS', {}), ('GAPS', {13: m.GAPS[13]}),
    ('LAYERS', {d: v for d, v in m.LAYERS.items() if d != 53}),
    ('LAYERS', {**m.LAYERS, 9: (13,)})])
def test_changed_constants_are_rejected(name, value, monkeypatch, record):
    monkeypatch.setattr(m, name, value)
    assert m.verify_record(record, accepted_premises=PREMISES_COPY) is False


def test_shortened_or_failed_regeneration(monkeypatch):
    short = {d: v for d, v in m.LAYERS.items() if d != 53}
    monkeypatch.setattr(m, 'LAYERS', short)
    out = m.record()
    assert out['residual'] == [52] and out['conclusion'] is None
    monkeypatch.setattr(m, 'RECORD_SHA256', dig(out))
    assert m.verify_record(out, accepted_premises=PREMISES_COPY) is False
    monkeypatch.undo()
    monkeypatch.setattr(m, 'LAYERS', {**m.LAYERS, 9: (13, 761)})
    with pytest.raises(ValueError):
        m.record()                                           # 761 does not divide the layer
    monkeypatch.undo()
    for kw in (dict(extra=9), dict(cap=83)):
        out = m.record(**kw)
        assert out['residual'] == [12, 42] and out['conclusion'] is None
    assert m.record(cap=82)['residual'] == []
    for bad in (dict(limit=4), dict(cap=7), dict(extra=-1), dict(limit=800.0), dict(cap=True)):
        with pytest.raises(ValueError):
            m.record(**bad)


def test_synthetic_gates_in_record_and_verifier(record, monkeypatch):
    # the cap is applied: a gap row covers only f <= cap
    assert m.record(cap=10)['residual'] == [12, 42]
    assert m.record(cap=12)['residual'] == [42] and m.record(cap=42)['residual'] == []
    # a gap row is covered only if its open role pairs are exactly the expected ones
    monkeypatch.setattr(m, 'GAPS', {13: ((0, 797161),), 43: m.GAPS[43]})
    out = m.record()
    assert out['bounded'] == [43] and out['residual'] == [12] and out['conclusion'] is None
    monkeypatch.undo()
    # ... and only if the fixed Euler-5 trial closes
    real = m.replay

    def leaky(labels, seed=None, p=0, r=0):
        out = real(labels, seed, p, r)
        return {**out, 'live': [[5, r, []]]} if p == 5 else out
    monkeypatch.setattr(m, 'replay', leaky)
    out = m.record()
    assert out['bounded'] == [] and out['residual'] == [12, 42]
    monkeypatch.undo()
    # a regenerated record with a residual is refused even when the pin agrees with it
    for key, value in (('residual', [12]), ('bounded', [13])):
        bad = {**copy.deepcopy(record), key: value}
        monkeypatch.setattr(m, 'record', lambda bad=bad: bad)
        monkeypatch.setattr(m, 'RECORD_SHA256', dig(bad))
        assert m.verify_record(bad, accepted_premises=PREMISES_COPY) is False
        monkeypatch.undo()
