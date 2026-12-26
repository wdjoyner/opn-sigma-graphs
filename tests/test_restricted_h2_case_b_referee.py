"""Independent referee tests for M7b.3b.4 (PR #20), Case B with H=2, v3(N)=2.

Written by the referee (Claude) from the design report's prose.  Expected
values are recomputed here with separate code: sympy factoring, primality
and orders (production uses a sieve and trial division), bisection instead
of the discriminant test, and a separately written envelope and two-stage
closure.  The production module is imported only to be compared against.

Run:  python -m pytest tests/test_restricted_h2_case_b_referee.py -q

A passing run checks the arithmetic and the finite coverage.  It does not
re-prove the earlier reductions to Case B (Nielsen, the classical
prime-power exclusions, M7b.3b, M7b.3b.2), which remain premises.
"""
from collections import Counter
from fractions import Fraction as Fr
from math import isqrt, prod
from pathlib import Path
import copy
import hashlib
import json

import pytest
from sympy import factorint, isprime, n_order, nextprime, prevprime, primerange

from sigmagraph import restricted_h2_case_b as m

RECORD = Path(__file__).resolve().parents[1] / 'notes' / 'm7b-3b-4-arithmetic-record.json'
CASES = ((13, 1000), (61, 2000))
EXTRA = {7668337: (801337,), 3605102401: (20447827, 211868695963)}
LAST_TEXT = '25 divides e+1; 10 divides e+1; 11 divides sigma(p^e); 7 divides F(11)'
# Referee's own results.
FIRST = {13: (163, {'7': 68, 'I': 25, 'U': 70}), 61: (297, {'7': 91, 'I': 30, 'U': 176})}
SECOND = {13: (39, {'7': 11, 'I': 14, 'U': 14}), 61: (70, {'7': 11, 'I': 30, 'U': 28, 'open': 1})}


def F2(t):
    return t * t + t + 1


def sig(q, a):
    return sum(q**j for j in range(a + 1))


def ab(q, a):
    return Fr(sig(q, a), q**a)


def val(n, q):
    v = 0
    while n % q == 0:
        n //= q
        v += 1
    return v


def eligible(p):
    """Necessary conditions on the Euler prime in Case B."""
    return p % 12 == 1 and p % 5 in (1, 4) and p % 7 != 6 and p not in (13, 61, 97)


def proven_targets(q, mode='pinned'):
    f = factorint(F2(q))
    if mode == 'full':
        out = set(f)
    else:                                   # the report's trial-division rule
        small = {t for t in f if t <= 100000}
        rest = prod(t**e for t, e in f.items() if t > 100000)
        out = small | ({t for t in f if t > 100000} if rest <= 10**13 else set())
        out |= set(EXTRA.get(q, ()))
    return sorted(out - {3})


def closure(r, seeds, p=None, mode='pinned', pick=min):
    seen = set(seeds) | ({13} if r == 61 else set())
    done, edges = set(), []
    base = ab(3, 2) * ab(5, 4) * ab(r, 4) * (ab(p, 1) if p else 1)
    while True:
        ordinary = seen - {3, 5, r, p}
        lower = base * prod((ab(q, 2) for q in ordinary), start=Fr(1))
        if 7 in seen:
            why = '7'
        elif sum(q % 3 == 1 for q in ordinary) > 2:
            why = 'U'
        elif lower > 2:
            why = 'I'
        elif not ordinary - done:
            why = 'open'
        else:
            q = pick(ordinary - done)
            done.add(q)
            t = proven_targets(q, mode)
            edges.append((q, t))
            seen |= set(t)
            continue
        return dict(seen=sorted(seen), edges=edges, reason=why, lower=lower, done=done)


def two_stage(r, L, mode='pinned', pick=min):
    seeds = [q for q in primerange(11, L + 1) if q not in (13, r)]
    cand = {q for q in primerange(11, L + 1) if eligible(q)}
    first = {}
    for q in seeds:
        row = first[q] = closure(r, [q], mode=mode, pick=pick)
        if row['reason'] != 'open':
            cand |= {t for t in row['seen'] if t != q and eligible(t)}
    second = {}
    for p in sorted(cand):
        odd = sorted(t for t in factorint(p + 1) if t != 2)
        second[p] = (odd, closure(r, odd, p, mode=mode, pick=pick))
    return seeds, first, sorted(cand), second


def referee_envelope(r, L, D=16, B=10**6, slots=None):
    slots = (7 if r == 13 else 5) if slots is None else slots
    pad, q = [], L
    while len(pad) < slots:
        q = nextprime(q)
        pad.append(q)
    p0 = nextprime(L)
    x, y = Fr(isqrt(B * B // r) + 1, B), Fr(isqrt(B * B // p0) + 1, B)
    C, z0 = Fr(p0 + 1, p0)**2, Fr(p0 + 1, p0 * p0)
    T = Fr(0)
    for d in range(1, D + 1):
        for j in range(1, d + 1):           # vectors involving the unknown p
            T += min(z0, C * x**(d - j) * y**j)
        n = r**d                            # F(t) = r^d, solved by bisection
        lo, hi = 1, isqrt(n) + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if F2(mid) < n:
                lo = mid + 1
            else:
                hi = mid
        if F2(lo) == n and lo >= p0 and lo % 6 == 5:
            T += Fr(lo + 1, lo * lo)
    head = sum(x**i * y**j for i in range(D + 1) for j in range(D + 1 - i))
    T += C * (1 / ((1 - x) * (1 - y)) - head)
    A = (ab(3, 2) * Fr(5, 4) * Fr(r, r - 1) * (ab(13, 2) if r == 61 else 1)
         * prod(Fr(q, q - 1) for q in pad))
    return pad, A, T, x, y, p0


@pytest.fixture(scope='module')
def record():
    return json.loads(RECORD.read_text())


@pytest.fixture(scope='module')
def runs():
    return {r: two_stage(r, L) for r, L in CASES}


# --------------------------------------------------------------------------
# Items 1 and 2.  Reductions, budgets, index exclusions.
# --------------------------------------------------------------------------

def test_case_b_label_reductions():
    assert ab(3, 2) * ab(5, 1) * ab(7, 2) == Fr(494, 245) > 2       # 5 and 7 cannot coexist
    assert factorint(F2(3)) == {13: 1} and factorint(F2(13)) == {3: 1, 61: 1}
    assert factorint(F2(61)) == {3: 1, 13: 1, 97: 1}
    assert (13 + 1) % 7 == 0 and (97 + 1) % 7 == 0 and factorint(62) == {2: 1, 31: 1}
    assert factorint(F2(31)) == {3: 1, 331: 1} and factorint(F2(331)) == {3: 1, 7: 1, 5233: 1}
    assert 31 % 4 == 3 and 331 % 4 == 3
    base = ab(3, 2) * ab(5, 4) * ab(13, 2)
    assert base * ab(61, 1) * ab(31, 4) == Fr(298124882, 145231125) > 2
    assert base * ab(61, 1) * ab(31, 2) * ab(331, 4) == Fr(3761292034082, 1826833809125) > 2
    assert base * ab(61, 2) * ab(97, 4) == Fr(69861591041, 34795658125) > 2
    # gcd(a+1, 15) = 1, hence a >= 6.
    assert factorint(F2(5)) == {31: 1} and factorint(sig(5, 4)) == {11: 1, 71: 1}
    assert factorint(F2(11)) == {7: 1, 19: 1}
    assert [a for a in range(4, 12, 2) if (a + 1) % 3 and (a + 1) % 5][0] == 6


def test_three_five_and_seven_adic_budgets():
    for a in range(2, 120, 2):
        assert sig(5, a) % 3 != 0 and sig(5, a) % 7 != 0            # high 5: no 3, no 7
        assert sig(13, a) % 5 != 0 and sig(13, a) % 7 != 0          # high 13: no 5, no 7
        assert sig(61, a) % 7 != 0
        assert val(sig(61, a), 5) == val(a + 1, 5)                  # high 61 can supply 5
        for r in (13, 61):
            assert val(sig(r, a), 3) == val(a + 1, 3)
    assert {q: n_order(q, 7) for q in (13, 61, 5)} == {13: 2, 61: 6, 5: 6}
    # Euler supply at 5 and the p = -1 mod 7 exclusion, by brute force.
    for p in (q for q in primerange(13, 2500) if q % 12 == 1):
        for e in range(1, 200, 4):
            s = sig(p, e)
            want = {1: val(e + 1, 5), 4: val(p + 1, 5) + val(e + 1, 5)}.get(p % 5, 0)
            assert val(s, 5) == want
            if p % 7 == 6:
                assert s % 7 == 0
    # So with r = 61 the budget a = v5(c+1) + V(p,e) does allow V = 0 a priori.
    assert any(val(sig(61, c), 5) >= 6 for c in range(2, 5**6 + 1, 2) if (c + 1) % 5**6 == 0)


def test_index_exclusions():
    # 3 | c+1: forced ordinary residue-one labels in each branch.
    assert {t for t in factorint(F2(13)) if t != 3} == {61}
    assert {t for t in factorint(F2(61)) if t != 3} == {13, 97}
    # 5 | c+1 with r = 13 (optional restriction).
    assert sig(13, 4) == 30941 and isprime(30941) and 30941 % 3 == 2
    assert factorint(F2(30941)) == {157: 1, 433: 1, 14083: 1}
    assert 14083 % 4 == 3 and {4591, 14401} <= set(factorint(F2(14083)))
    # 5 | c+1 with r = 61: the step that removes every contribution from 61.
    assert sig(61, 4) == 5 * 131 * 21491 and isprime(131) and isprime(21491)
    assert 131 % 3 == 2 and 21491 % 3 == 2
    assert 17293 in factorint(F2(131))
    assert {421, 1097113} <= set(factorint(F2(21491)))
    new = {17293, 421, 1097113}
    assert all(isprime(t) and t % 3 == 1 for t in new) and not new & {13, 61}
    assert len(new | {13}) - 1 >= 3                 # at most one of them is Euler
    prelim = m.preliminary()
    assert prelim == {'131': [17293], '21491': [421, 1097113], '30941': [157, 433, 14083],
                      '14083': [4591, 14401], '13': [61], '61': [13, 97]}


def test_eligibility_filter():
    mine = {L: [q for q in primerange(11, L + 1) if eligible(q)] for L in (1000, 2000)}
    assert mine[1000] == [109, 229, 241, 409, 421, 541, 661, 709, 829]
    assert len(mine[2000]) == 24 and 1249 in mine[2000]
    for q in primerange(11, 5000):
        assert m.eligible(q) == eligible(q)


# --------------------------------------------------------------------------
# Item 3.  All-large envelope.
# --------------------------------------------------------------------------

@pytest.mark.parametrize('r,L', CASES)
def test_envelope_exact_values(r, L, record):
    pad, A, T, x, y, p0 = referee_envelope(r, L)
    assert pad == ([1009, 1013, 1019, 1021, 1031, 1033, 1039] if r == 13
                   else [2003, 2011, 2017, 2027, 2029])
    assert x * x * r > 1 and y * y * p0 > 1 and x < 1 and y < 1
    assert (x - Fr(1, 10**6))**2 * r <= 1 and (y - Fr(1, 10**6))**2 * p0 <= 1
    assert 0 <= T < 1 and A < 2 * (1 - T)
    case = next(c for c in record['cases'] if c['r'] == r)
    assert case['envelope'] == dict(padding=pad, A=str(A), T=str(T), closed=True)
    assert m.envelope(r, L, 16, 10**6) == case['envelope']
    # Tail by partial sums and a crude remainder, not the closed form.
    C = Fr(p0 + 1, p0)**2
    w, N = max(x, y), 150
    partial = sum(x**i * y**(d - i) for d in range(17, N + 1) for i in range(d + 1))
    head = sum(x**i * y**j for i in range(17) for j in range(17 - i))
    tail = 1 / ((1 - x) * (1 - y)) - head
    assert partial < tail < partial + w**(N + 1) * (N + 2) / (1 - w)**2
    # The j = 0 vectors: F(t) = r^i has no admissible solution above p0.
    for i in range(1, 17):
        u = isqrt(4 * r**i - 3)
        t = (u - 1) // 2
        assert not (u * u == 4 * r**i - 3 and t >= p0 and t % 6 == 5)
    assert T > C * tail


def test_envelope_inequalities_and_slot_counts():
    for p0 in (1009, 2003):
        C, z0 = Fr(p0 + 1, p0)**2, Fr(p0 + 1, p0 * p0)
        for t in range(p0, p0 + 4000):
            z = Fr(t + 1, t * t)
            assert z <= z0 and z * z * F2(t) < C * C and ab(t, 2) == 1 + z
    # r=13: Euler + 2 ordinary residue-one + 4 irregular.  r=61: 13 is one of
    # the two ordinary residue-one labels and 3 already uses one of its units.
    assert 1 + 2 + 2 * 2 == 7 and 1 + 1 + (2 * 2 - 1) == 5
    # The r=61 bound does not depend on that subtraction: 7 slots still close.
    pad, A, T, *_ = referee_envelope(61, 2000, slots=7)
    assert A < 2 * (1 - T)
    pad, A, T, *_ = referee_envelope(61, 2000, slots=9)
    assert A >= 2 * (1 - T)
    pad, A, T, *_ = referee_envelope(13, 1000, slots=10)
    assert A < 2 * (1 - T)


@pytest.mark.parametrize('r,L,D,closed', [(13, 500, 16, False), (13, 800, 16, True),
                                          (61, 1000, 16, False), (61, 1500, 16, True),
                                          (13, 1000, 2, False), (61, 2000, 2, False),
                                          (13, 1000, 4, True), (61, 2000, 4, True)])
def test_envelope_sensitivity(r, L, D, closed):
    pad, A, T, *_ = referee_envelope(r, L, D=D)
    assert (A < 2 * (1 - T)) is closed
    assert m.envelope(r, L, D, 10**6)['closed'] is closed


# --------------------------------------------------------------------------
# Item 4.  Two-stage closure.
# --------------------------------------------------------------------------

@pytest.mark.parametrize('r,L', CASES)
def test_two_stage_closure_reproduces_the_record(r, L, runs, record):
    seeds, first, cand, second = runs[r]
    case = next(c for c in record['cases'] if c['r'] == r)
    assert (len(seeds), dict(sorted(Counter(v['reason'] for v in first.values()).items()))) == FIRST[r]
    assert (len(cand), dict(sorted(Counter(v['reason'] for _, v in second.values()).items()))) == SECOND[r]
    assert case['first_counts'] == FIRST[r][1] and case['second_counts'] == SECOND[r][1]
    assert case['candidates'] == cand and case['unresolved'] == [] and case['limit'] == L
    assert [p for p, (_, v) in second.items() if v['reason'] == 'open'] == ([1249] if r == 61 else [])
    assert case['last'] == ([1249] if r == 61 else [])
    assert max(cand) == (156297611269 if r == 13 else 4639357996981)

    def row(v):
        return dict(seen=v['seen'], edges=[(q, list(t)) for q, t in v['edges']],
                    reason=v['reason'], lower=str(v['lower']))
    f = [(q, row(first[q])) for q in seeds]
    s = [(p, odd, row(v), LAST_TEXT if v['reason'] == 'open' else None)
         for p, (odd, v) in second.items()]
    digest = hashlib.sha256(json.dumps([f, s], sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    assert digest == case['transcript_sha256']          # whole trace, rebuilt independently
    prod_case = m.replay(r, L, 16, 10**6, trace=True)
    assert json.loads(json.dumps(prod_case['first'])) == json.loads(json.dumps(f))
    assert json.loads(json.dumps(prod_case['second'])) == json.loads(json.dumps(s))


@pytest.mark.parametrize('r,L', CASES)
def test_closure_rows_are_valid_contradictions(r, L, runs):
    seeds, first, cand, second = runs[r]
    rows = [(None, [q], v) for q, v in first.items()] + [(p, odd, v) for p, (odd, v) in second.items()]
    for p, start, v in rows:
        seen = set(start) | ({13} if r == 61 else set())
        if p:
            assert isprime(p) and eligible(p) and all((p + 1) % q == 0 for q in start)
            assert set(start) == set(factorint(p + 1)) - {2}      # every odd factor of p+1
        for q, ts in v['edges']:
            assert q in seen and q not in (3, 5, r, p)             # p is never expanded
            assert all(isprime(t) and F2(q) % t == 0 and t != 3 for t in ts)
            seen |= set(ts)
        assert sorted(seen) == v['seen'] and all(isprime(t) for t in seen)
        ordinary = seen - {3, 5, r, p}
        lower = (ab(3, 2) * ab(5, 4) * ab(r, 4) * (ab(p, 1) if p else 1)
                 * prod((ab(q, 2) for q in ordinary), start=Fr(1)))
        assert lower == v['lower']
        if v['reason'] == '7':
            assert 7 in seen
        elif v['reason'] == 'U':
            assert sum(q % 3 == 1 for q in ordinary) >= 3
        elif v['reason'] == 'I':
            assert lower > 2
        else:
            assert (p, r) == (1249, 61)


@pytest.mark.parametrize('r,L', CASES)
def test_coverage_of_the_finite_disjunction(r, L, runs):
    seeds, first, cand, second = runs[r]
    # (a) every eligible Euler prime up to L is a candidate.
    assert {q for q in primerange(11, L + 1) if eligible(q)} <= set(cand)
    # (b) every non-fixed ordinary label up to L is a seed.
    fixed = {3, 5, 7, r} | ({13} if r == 61 else set())
    assert set(seeds) == set(primerange(2, L + 1)) - fixed - {2, 13}
    assert 13 not in seeds and r not in seeds
    # (c) a first closure is a contradiction unless the Euler prime is one of
    # its seen labels; each such eligible label, other than the seed, is kept.
    for q, v in first.items():
        assert v['reason'] != 'open'
        assert {t for t in v['seen'] if t != q and eligible(t)} <= set(cand)
    # Candidates above the cutoff exist, so the cutoff does not bound p.
    assert sum(p > L for p in cand) == (30 if r == 13 else 46)


@pytest.mark.parametrize('mode,pick', [('full', min), ('pinned', max), ('full', max)])
def test_other_traversals_and_full_factorization_also_close(mode, pick, runs):
    for r, L in CASES:
        seeds, first, cand, second = two_stage(r, L, mode=mode, pick=pick)
        assert all(v['reason'] != 'open' for v in first.values())
        assert [p for p, (_, v) in second.items() if v['reason'] == 'open'] == ([1249] if r == 61 else [])
        assert set(runs[r][2]) <= set(cand)             # a safe superset of the pinned list
        assert len(cand) - len(runs[r][2]) <= 3


def test_extra_witnesses_and_trial_boundary():
    assert factorint(F2(7668337)) == {3: 1, 801337: 1, 24460537: 1}
    assert factorint(F2(3605102401)) == {3: 1, 20447827: 1, 211868695963: 1}
    # Both cofactors exceed 10^13 and have no prime factor up to 10^5, so the
    # trial rule returns nothing but 3 and the listed witnesses are needed.
    assert 801337 * 24460537 > 10**13 and 20447827 * 211868695963 > 10**13
    assert m.factors(F2(7668337)) == (3,) and m.factors(F2(3605102401)) == (3,)
    assert m.targets(7668337) == (801337,) and m.targets(3605102401) == (20447827, 211868695963)
    # Production factors are always genuine prime divisors, and complete
    # whenever the report's rule says they are.
    for q in list(primerange(11, 400)) + [30941, 21491, 8715961, 156297611269, 4639357996981]:
        full = factorint(F2(q))
        got = m.factors(F2(q))
        assert set(got) <= set(full)
        assert set(got) - {3} == set(proven_targets(q)) - set(EXTRA.get(q, ()))
    for n in (561, 1105, 3215031751, 2152302898747, 10**13 - 1):
        assert isprime(n) is False and m.prime(n) is False
    for n in (156297611269, 4639357996981, prevprime(10**13)):
        assert isprime(n) and m.prime(n)
    assert m.prime(nextprime(10**13)) is False       # above the proven range


def test_missing_factor_never_closes_a_branch(monkeypatch):
    # Without the extra witnesses the affected branches stay open and are reported.
    monkeypatch.setattr(m, 'EXTRA', {})
    for r, L in CASES:
        case = m.replay(r, L, 16, 10**6)
        kinds = {(u['kind'], u.get('p'), u.get('q')) for u in case['unresolved']}
        assert kinds and all(k[0] in ('Euler', 'ordinary-seed') for k in kinds)
    assert m.verify_record(m.record(), accepted_premises=m.PREMISES) is False


# --------------------------------------------------------------------------
# Item 5.  The last branch (1249, 61).
# --------------------------------------------------------------------------

def test_last_branch():
    assert isprime(1249) and eligible(1249) and 1249 + 1 == 2 * 5**4 and 1249 % 5 == 4
    # a = 4 + v5(e+1) and a >= 6, so 25 | e+1; e is odd, so 10 | e+1.
    for e in range(1, 600, 4):
        assert val(sig(1249, e), 5) == 4 + val(e + 1, 5)
    assert n_order(1249, 11) == 10 and sig(1249, 9) % 11 == 0
    for e in range(9, 400, 10):                      # every e with 10 | e+1
        assert sig(1249, e) % 11 == 0
    assert factorint(F2(11)) == {7: 1, 19: 1}
    assert closure(61, [5], 1249)['reason'] == 'open'           # nothing else closes it
    assert ab(3, 2) * ab(5, 4) * ab(61, 4) * ab(13, 2) * ab(1249, 1) < 2
    assert m.last(1249, 61) == LAST_TEXT and m.last(1249, 13) is None and m.last(1009, 61) is None


# --------------------------------------------------------------------------
# Item 6.  Record, premises and negative tests.
# --------------------------------------------------------------------------

def test_record_is_reproduced_byte_for_byte(record):
    text = RECORD.read_text()
    assert text == json.dumps(m.record(), sort_keys=True, separators=(',', ':')) + '\n'
    assert m.verify_record(record, accepted_premises=m.PREMISES) is True
    assert record['scope'] == 'H=2; v3(N)=2; Case B; 5 high; 7 absent; r=13 or 61'
    assert len(record['premises']) == 5 and len(record['cases']) == 2


def test_every_premise_must_be_accepted(record):
    assert m.verify_record(record) is False
    for k in range(len(m.PREMISES)):
        some = m.PREMISES[:k] + m.PREMISES[k + 1:]
        assert m.verify_record(record, accepted_premises=some) is False
    assert m.verify_record(record, accepted_premises=None) is False
    assert m.verify_record(record, accepted_premises=' '.join(m.PREMISES)) is False
    assert m.verify_record(record, accepted_premises=list(m.PREMISES) + ['extra']) is True


def _first_case(b):
    return b['cases'][0]


EDITS = {
    'scope': lambda b: b.__setitem__('scope', 'all odd perfect numbers'),
    'premise dropped': lambda b: b['premises'].pop(),
    'premise reworded': lambda b: b['premises'].__setitem__(0, 'Nielsen 2015'),
    'degree': lambda b: b.__setitem__('degree', 8),
    'grid': lambda b: b.__setitem__('grid', 10**5),
    'full limit': lambda b: b.__setitem__('full_factor_limit', 10**12),
    'trial limit': lambda b: b.__setitem__('partial_trial_limit', 10**6),
    'extra removed': lambda b: b.__setitem__('extra', {}),
    'extra altered': lambda b: b['extra'].__setitem__('7668337', [24460537]),
    'preliminary altered': lambda b: b['preliminary'].__setitem__('131', [17293, 7]),
    'cases emptied': lambda b: b.__setitem__('cases', []),
    'cases swapped': lambda b: b['cases'].reverse(),
    'limit': lambda b: _first_case(b).__setitem__('limit', 500),
    'r': lambda b: _first_case(b).__setitem__('r', 61),
    'candidate removed': lambda b: _first_case(b)['candidates'].pop(),
    'candidate added': lambda b: _first_case(b)['candidates'].append(1249),
    'first counts': lambda b: _first_case(b)['first_counts'].update(U=69, I=26),
    'second counts': lambda b: b['cases'][1]['second_counts'].pop('open'),
    'last removed': lambda b: b['cases'][1].__setitem__('last', []),
    'last added': lambda b: _first_case(b).__setitem__('last', [1249]),
    'digest': lambda b: _first_case(b).__setitem__(
        'transcript_sha256', _first_case(b)['transcript_sha256'][::-1]),
    'envelope A': lambda b: _first_case(b)['envelope'].__setitem__('A', '1'),
    'envelope T': lambda b: _first_case(b)['envelope'].__setitem__('T', '0'),
    'envelope padding': lambda b: _first_case(b)['envelope']['padding'].pop(),
    'closed as int': lambda b: _first_case(b)['envelope'].__setitem__('closed', 1),
    'unresolved entry': lambda b: _first_case(b)['unresolved'].append({'kind': 'all-large'}),
    'extra key': lambda b: b.__setitem__('note', 'x'),
    'missing key': lambda b: b.pop('preliminary'),
}


@pytest.mark.parametrize('name', sorted(EDITS))
def test_edited_record_is_rejected(name, record):
    bad = copy.deepcopy(record)
    EDITS[name](bad)
    assert bad != record or name == 'closed as int'
    assert m.verify_record(bad, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('value', [None, [], '', 0, {}, {'cases': []}])
def test_non_records_are_rejected(value):
    assert m.verify_record(value, accepted_premises=m.PREMISES) is False


@pytest.mark.parametrize('name,value', [('LIMITS', (1000, 1500)), ('LIMITS', (500, 2000)),
                                        ('DEGREE', 8), ('GRID', 10**5),
                                        ('TRIAL', 1000), ('FULL', 10**12)])
def test_parameter_mismatch_is_rejected(name, value, monkeypatch):
    monkeypatch.setattr(m, name, value)
    try:
        rec = m.record()
    except ValueError:                               # e.g. a candidate can no longer be proven prime
        return
    assert m.verify_record(rec, accepted_premises=m.PREMISES) is False


def test_invalid_witnesses_raise(monkeypatch):
    monkeypatch.setattr(m, 'EXTRA', {7668337: (17,)})
    with pytest.raises(ValueError):
        m.targets(7668337)
    monkeypatch.setattr(m, 'EXTRA', {7668337: (801337 * 3,)})       # composite multiple
    with pytest.raises(ValueError):
        m.targets(7668337)
    monkeypatch.setattr(m, 'EXTRA', {7668337: (801337,), 3605102401: (20447827, 211868695963)})
    assert m.verify_record(m.record(), accepted_premises=m.PREMISES)
    for bad in ((13, 50, 16, 10**6), (17, 1000, 16, 10**6), (13, 1000.0, 16, 10**6),
                (13, 1000, -1, 10**6), (13, 1000, 16, 1), (13, 20000, 16, 10**6)):
        with pytest.raises(ValueError):
            m.replay(*bad)


@pytest.mark.parametrize('r,L', [(13, 100), (13, 500), (61, 1000), (61, 1500)])
def test_smaller_cutoffs_keep_unresolved_branches(r, L):
    case = m.replay(r, L, 16, 10**6)
    pad, A, T, *_ = referee_envelope(r, L)
    kinds = Counter(u['kind'] for u in case['unresolved'])
    assert (kinds['all-large'] == 1) is (A >= 2 * (1 - T))
    seeds, first, cand, second = two_stage(r, L)
    assert case['candidates'] == cand
    assert kinds['Euler'] == sum(v['reason'] == 'open' for p, (_, v) in second.items()
                                 if (p, r) != (1249, 61))
    if (r, L) != (61, 1500):
        assert case['unresolved']
