"""Independent referee tests for M7b.3b.2 (H=2, v3(N)=2, Euler prime 5).

Written from the mathematical statements in the design report, not from
the production closure/envelope code.  Imported from the package: the two
finite data tables (WITNESSES, CYCLOTOMIC_WITNESSES) as DATA to be checked,
the public record/verifier/builder functions, and the certificate gate.
Primality is by an own Miller-Rabin, factorizations by sympy, closures by
an own implementation run in several traversal orders, and the analytic
envelope by an own exact-rational computation with a different closed
form for the geometric tail.

Scope reminder.  These tests check arithmetic and finite combinatorics.
They do not authenticate the premises of Case A (the reviewed M7b.3b
reductions, Nielsen's omega >= 10 and the classical small-support
exclusions), and the typed LP row is not evidence for the mathematics.
Padded envelopes and residual assignments are relaxations / necessary
conditions, never claimed OPN configurations.

Run from the repository root on the PR branch:
    python -m pytest tests/test_restricted_h2_ordinary_three_refined_referee.py -q
"""
import copy
import json
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import isqrt, prod
from pathlib import Path

import pytest
from sympy import factorint, nextprime, primerange

from sigmagraph import restricted_h2_ordinary_three_refined as m
from sigmagraph.certificates import (
    IMPORTED_SCOPE, M7B_CASES, M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION,
    M7B_RESIDUES, M7B3_VALUATIONS, M7B3B_PROOF, M7B3B2_PROOF,
    verify_certificate_record)
from sigmagraph.relaxation import x
from sigmagraph.restricted_h2_ordinary_three import build_ordinary_three_model

W, CW = m.WITNESSES, m.CYCLOTOMIC_WITNESSES
L = 500
RECORD_PATH = Path(m.__file__).resolve().parents[1] / "notes" / "m7b-3b-2-arithmetic-record.json"


# ---------------------------------------------------------------- helpers
@lru_cache(maxsize=None)
def is_prime(n):
    """Deterministic Miller-Rabin (valid far beyond every label used here)."""
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        w = pow(a, d, n)
        if w in (1, n - 1):
            continue
        for _ in range(s - 1):
            w = w * w % n
            if w == n - 1:
                break
        else:
            return False
    return True


def F(s):
    return s * s + s + 1


def phi5(y):
    return y ** 4 + y ** 3 + y ** 2 + y + 1


def I(p, a=2):
    return Fr(sum(p ** i for i in range(a + 1)), p ** a)


def val(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def eligible(r):
    return r % 15 == 1 and r != 61 and is_prime(r)


BASE = I(3, 2) * I(5, 9) * I(13, 4)


def dead(seen, Q):
    """Case A contradiction: 7 forced, or two ordinary residue-one labels."""
    return 7 in seen or sum(1 for q in seen if q not in Q and q % 3 == 1) >= 2


def closure(Q, seeds, targets_of, order="min", stop_first=True):
    """Own closure.  Labels in Q are never expanded; others are ordinary."""
    seen, queue, done, hit = set(seeds), sorted(seeds), set(), False
    while True:
        if dead(seen, Q):
            hit = True
            if stop_first:
                return seen, True
        avail = [s for s in queue if s not in Q and s not in done
                 and targets_of(s) is not None]
        if not avail:
            return seen, hit
        s = {"min": min(avail), "max": max(avail),
             "fifo": avail[0], "lifo": avail[-1]}[order]
        done.add(s)
        for q in sorted(targets_of(s)):
            if q not in seen:
                seen.add(q)
                queue.append(q)


def table_cyc(r):
    return {q for j in (1, 2) for q in CW.get((r, j), ())}


def finite_replay(targets_of, cyc, order="min", stop_first=True):
    """The finite disjunction of design report Section 3, re-implemented."""
    stats, unresolved, pairs = Counter(), [], set()
    for r in primerange(11, L + 1):
        if eligible(r):
            Q = {13, r}
            ok = closure(Q, Q | cyc(r), targets_of, order)[1]
            stats["high-chain" if ok else "high-open"] += 1
            if not ok:
                unresolved.append((None, r))
    for s in primerange(11, L + 1):
        if s == 13:
            continue
        if BASE * I(s) > 2:
            stats["seed-lower"] += 1
            continue
        seen, ok = closure({13}, {13, s}, targets_of, order, stop_first)
        if not ok:
            stats["first-open"] += 1
            unresolved.append((s, None))
            continue
        stats["first-closure"] += 1
        for r in sorted(seen):
            if r == s or not eligible(r):
                continue
            pairs.add((s, r))
            Q = {13, r}
            if closure(Q, Q | {s} | cyc(r), targets_of, order)[1]:
                stats["second-chain"] += 1
            else:
                stats["second-open"] += 1
                unresolved.append((s, r))
    return dict(stats), unresolved, pairs


# ------------------------------------------------- 1. budgets and Lemma 1
def test_local_valuation_identities_behind_the_two_budgets():
    # Euler 5: v3(sigma(5^e)) = 1 + v3(e+1); never divisible by 5; 7 | sigma iff 6 | e+1.
    for e in range(1, 160, 2):
        sg = (5 ** (e + 1) - 1) // 4
        assert val(sg, 3) == 1 + val(e + 1, 3)
        assert sg % 5 == 1
        assert (sg % 7 == 0) == ((e + 1) % 6 == 0)
    for q in primerange(7, 1500):
        # ordinary q: no 5; exactly one 3 iff q = 1 mod 3; F(q) = 3 mod 5 if q = 1 mod 5
        assert F(q) % 5 != 0
        assert val(F(q), 3) == (1 if q % 3 == 1 else 0)
        if q % 5 == 1:
            assert F(q) % 5 == 3
        # high q with even exponent a: v5 = v5(a+1) iff q = 1 mod 5, v3 = v3(a+1) iff q = 1 mod 3
        for a in (4, 6, 8, 14, 24, 44, 74, 124):
            sg = (q ** (a + 1) - 1) // (q - 1)
            assert val(sg, 5) == (val(a + 1, 5) if q % 5 == 1 else 0)
            assert val(sg, 3) == (val(a + 1, 3) if q % 3 == 1 else 0)
    # exponent restrictions of Case A: smallest admissible e is 9
    assert min(e for e in range(2, 99) if e % 4 == 1 and (e + 1) % 3) == 9
    assert 5 ** 9 - 1 == 1953124


def test_lemma1_61_cannot_feed_5():
    assert factorint(phi5(61)) == {5: 1, 131: 1, 21491: 1}
    assert factorint(F(131)) == {17293: 1}
    assert factorint(F(21491)) == {421: 1, 1097113: 1}
    assert 131 % 3 == 21491 % 3 == 2 and 131 != 5 != 21491        # hence ordinary
    four = {13, 61, 17293, 421}
    assert len(four) == 4 and all(q % 3 == 1 and is_prime(q) for q in four)
    assert F(3) == 13 and F(13) == 3 * 61                         # 13 and 61 are forced
    assert m.preliminary_witnesses()


# ------------------------------------------------------------ 2. Lemma 2
@pytest.mark.parametrize("r", [11, 31, 61, 151, 211, 541, 571, 8715961])
def test_primitive_target_lemma_every_level(r):
    assert r % 5 == 1
    for j in range(1, 7):
        value = phi5(r ** (5 ** (j - 1)))
        assert value % 25 == 5 and value > 5          # exactly one factor 5, and a prime q != 5
        for q in primerange(2, 3000):                 # every small prime factor is 1 mod 5^j
            if q != 5 and value % q == 0:
                assert q % 5 ** j == 1
                assert pow(r, 5 ** j, q) == 1 and pow(r, 5 ** (j - 1), q) != 1


def test_primitive_targets_carry_no_residue_restriction_mod_3():
    classes = {q % 3 for r in (31, 151, 181, 211) for q in factorint(phi5(r)) if q != 5}
    assert classes == {1, 2}


def test_capacity_contradiction_at_ordinary_13():
    # targets at levels 2, 3 are 1 mod 25: never 13, 61, 5 or 3
    assert all((q - 1) % 25 for q in (3, 5, 13, 61))
    assert 61 % 5 == 1 and 13 % 5 == 3
    # 13^a 61^b r^c = 3 mod 5 with r = 1 mod 5 forces a >= 1
    assert [pow(13, a, 5) for a in range(4)] == [1, 3, 4, 2]
    n = 0
    for q in range(101, 300000, 150):                 # q = 1 mod 25, q = 2 mod 3, odd
        if is_prime(q):
            n += 1
            assert F(q) % 5 == 3 and F(q) % 3 == 1
            assert all(p % 3 == 1 for p in factorint(F(q)))
    assert n > 500
    # incoming valuation at 13: sigma(3^2) plus two distinct sources > capacity 2
    assert F(3) == 13 and 1 + 2 > 2


# ------------------------------------------------------ 3. witness tables
def test_every_ordinary_witness_and_partial_factorizations():
    assert len(W) == 100
    partial = {}
    for s, qs in W.items():
        assert is_prime(s) and len(set(qs)) == len(qs) and qs
        full = {p for p in factorint(F(s)) if p != 3}
        for q in qs:
            assert is_prime(q) and q % 3 == 1 and F(s) % q == 0
        assert set(qs) <= full
        if set(qs) != full:
            partial[s] = sorted(full - set(qs))
    # exactly three entries are partial witnesses; the rest are complete
    assert partial == {104670301: [2357622555649],
                       162433359941: [1204825220584789],
                       193091463181: [64279, 6236976198278869]}


def test_every_cyclotomic_witness_by_direct_evaluation():
    assert len(CW) == 22
    incomplete = set()
    for (r, j), qs in CW.items():
        assert eligible(r) and j in (1, 2) and qs and len(set(qs)) == len(qs)
        value = phi5(r ** (5 ** (j - 1)))
        rest = value
        for q in qs:
            assert is_prime(q) and q != 5 and value % q == 0 and q % 5 ** j == 1
            while rest % q == 0:
                rest //= q
        if rest != 5:
            incomplete.add((r, j))
    assert incomplete == {(59221, 2), (8715961, 1), (7210204801, 1)}
    assert max(max(qs) for qs in list(W.values()) + list(CW.values())) == 322099207841
    assert m.verify_witnesses()


@pytest.mark.parametrize("seed,r,needed", [
    ((), 151, {104670301, 1549}),
    ((71,), 8715961, {5113, 3433, 6379}),
    ((113,), 991, {193091463181, 31}),
    ((421,), 59221, {421, 151}),
])
def test_four_discovery_branches_close_for_the_stated_reason(seed, r, needed):
    Q = {13, r}
    seen, ok = closure(Q, Q | set(seed) | table_cyc(r), W.get, "min", stop_first=False)
    assert ok and needed <= seen
    assert sum(1 for q in needed if q % 3 == 1) >= 2      # two ordinary residue-one labels
    assert m.check(r, seed)[0] == "chain"


# ---------------------------------------------------- 4. finite coverage
def test_small_candidates_and_lower_abundance_seeds():
    assert [r for r in primerange(11, L + 1) if eligible(r)] == [31, 151, 181, 211, 241, 271, 331, 421]
    assert [s for s in primerange(11, L + 1) if s != 13 and BASE * I(s) > 2] == \
        [11, 17, 19, 23, 29, 31, 37, 41, 43]
    assert BASE == Fr(25179847682, 12873046875)
    # the lower product is valid whatever the status of s: I(s^a) increases with a
    assert all(I(s, a) < I(s, a + 2) for s in (11, 43, 541) for a in (2, 4, 6))


@pytest.mark.parametrize("order", ["min", "max", "fifo", "lifo"])
def test_finite_disjunction_is_independent_of_traversal_order(order):
    stats, unresolved, pairs = finite_replay(W.get, table_cyc, order)
    assert stats == {"high-chain": 8, "seed-lower": 9, "first-closure": 81, "second-chain": 25}
    assert unresolved == []
    assert pairs == finite_replay(W.get, table_cyc, "min")[2]
    # the unknown high label may exceed the cutoff: such candidates are covered
    assert {r for _, r in pairs if r > L} == {
        571, 991, 1471, 1801, 3541, 3571, 8011, 14401, 16651, 19441, 24571,
        59221, 8715961, 7210204801}


def test_superset_closure_without_early_stop_also_closes():
    # Every eligible label in the FULL table closure (a superset of what any
    # traversal sees at its first contradiction) still closes.
    stats, unresolved, pairs = finite_replay(W.get, table_cyc, "fifo", stop_first=False)
    assert unresolved == [] and len(pairs) == 43
    assert pairs >= finite_replay(W.get, table_cyc, "min")[2]


def test_production_trace_matches_own_replay_entry_by_entry():
    trace = m.replay()
    first = []
    for s in primerange(11, L + 1):
        if s == 13 or BASE * I(s) > 2:
            continue
        seen, ok = closure({13}, {13, s}, W.get, "min")
        first.append((s, tuple(sorted(seen)), ok))
    assert trace["first"] == first and trace["survivors"] == []
    assert all(a[2] == "chain" for a in trace["assignments"])
    assert len(trace["assignments"]) == 8 + 25


def test_table_free_closure_with_complete_factorizations():
    """Same disjunction without the author's tables (sympy factorizations)."""
    @lru_cache(maxsize=None)
    def full_targets(s):
        if s > 10 ** 13:
            return None
        return tuple(q for q in factorint(F(s)) if q != 3)

    @lru_cache(maxsize=None)
    def cyc(r):
        found = set()
        if r < 10 ** 6:
            found |= {q for q in factorint(phi5(r)) if q != 5}
        for j in (1, 2):
            value = phi5(r ** (5 ** (j - 1)))
            step = 2 * 5 ** j
            for q in range(step + 1, 10 ** 6, step):
                if value % q == 0 and is_prime(q):
                    found.add(q)
        return frozenset(found)

    stats, unresolved, _ = finite_replay(full_targets, cyc, "min")
    assert stats == {"high-chain": 8, "seed-lower": 9, "first-closure": 81, "second-chain": 25}
    assert unresolved == []


# ------------------------------------------------ 5. infinite branch (A, T)
def own_envelope(limit=500, D=10, B=10 ** 6, slots=4):
    p0 = int(nextprime(limit))
    labels, q = [], p0
    while len(labels) < slots:
        labels.append(q)
        q = int(nextprime(q))
    r0 = limit + 1
    while not eligible(r0):
        r0 += 1
    u = Fr(isqrt(B * B // 13) + 1, B)
    y = Fr(isqrt(B * B // r0) + 1, B)
    assert 0 < u < 1 and 0 < y < 1 and u * u * 13 > 1 and y * y * r0 > 1
    z0, C = Fr(p0 + 1, p0 * p0), Fr(p0 + 1, p0) ** 2
    T = Fr(0)
    for d in range(1, D + 1):
        for j in range(d + 1):
            i = d - j
            if j:
                T += min(z0, C * u ** i * y ** j)
            else:
                t = isqrt(4 * 13 ** i - 3)
                if t * t == 4 * 13 ** i - 3:
                    s = (t - 1) // 2
                    if s >= p0 and s % 6 == 5:
                        T += Fr(s + 1, s * s)
    # sum_{i+j>D} x^i y^j, summed column by column (not as total minus head)
    tail = (sum(u ** i * y ** (D - i + 1) for i in range(D + 1)) / (1 - y)
            + u ** (D + 1) / ((1 - u) * (1 - y)))
    A = Fr(13, 9) * Fr(5, 4) * Fr(13, 12) * prod(Fr(q, q - 1) for q in labels)
    return p0, r0, labels, A, T + C * tail


def test_envelope_exact_values_and_margin():
    p0, r0, labels, A, T = own_envelope()
    assert (p0, r0, labels) == (503, 541, [503, 509, 521, 523])
    rec = json.loads(RECORD_PATH.read_text())
    assert str(A) == rec["envelope"]["A"] == "906919065533/460057024512"
    assert str(T) == rec["envelope"]["T"]
    assert (p0, r0, tuple(labels), A, T) == m.envelope()
    assert T < 1 and A < 2 * (1 - T)
    assert Fr(19911, 10000) < A / (1 - T) < Fr(199111, 100000)
    # local factors really are below the slot bounds, for every exponent
    assert I(3, 2) == Fr(13, 9)
    assert all(I(5, e) < Fr(5, 4) and I(13, a) < Fr(13, 12) for e in (9, 13, 201) for a in (4, 6, 200))
    # product over regular sources: prod(1+z) <= 1/(1-T) needs only sum z <= T < 1
    zs = [Fr(1, 400), Fr(1, 300), Fr(1, 250)]
    assert prod(1 + z for z in zs) <= 1 / (1 - sum(zs))


def test_slot_count_and_class_disjointness():
    # Classes: r | ordinary residue-one (U) | irregular residue-two (<= 2U) | regular.
    # 3-budget 1 = U + v3(a+1) + v3(b+1) gives U <= 1, hence at most 1 + 1 + 2 = 4 slots.
    assert max(1 + U + 2 * U for U in (0, 1)) == 4
    # a residue-two source has no factor 3 in F(s), and each prime of F(s) is 1 mod 3:
    for s in primerange(503, 3000):
        if s % 3 == 2:
            assert all(p % 3 == 1 for p in factorint(F(s)))
    # slot labels are the four smallest primes above the cutoff, in decreasing q/(q-1)
    assert [int(q) for q in primerange(501, 524)] == [503, 509, 521, 523]


@pytest.mark.parametrize("kw,shown", [
    ({}, "1.99110031045"), ({"D": 8}, "1.99112535642"), ({"B": 10 ** 4}, "1.99110411127"),
    ({"slots": 5}, "1.99478753324"), ({"limit": 400}, "1.99994781306"), ({"D": 12}, "1.99109838385")])
def test_sensitivity_table_of_design_report(kw, shown):
    *_, A, T = own_envelope(**kw)
    assert T < 1 and A < 2 * (1 - T)
    assert f"{float(A / (1 - T)):.11f}" == shown
    prod_kw = {"D": "degree", "B": "grid"}
    assert m.envelope(**{prod_kw.get(k, k): v for k, v in kw.items()})[3:] == (A, T)


def test_envelope_is_not_vacuous_referee_diagnostics():
    # Weakened parameters DO fail: seven slots, degree 2, or cutoff 380.
    # These are weaker bounds, not counterexamples and not OPN configurations.
    for kw in ({"slots": 7}, {"D": 2}, {"limit": 380}):
        *_, A, T = own_envelope(**kw)
        assert not A < 2 * (1 - T)
    *_, A, T = own_envelope(slots=6)
    assert A < 2 * (1 - T)


def test_actual_regular_sources_respect_T():
    *_, T = own_envelope()
    # The cap z0 is attained: F(503) = 13 * 19501 with 19501 an eligible prime.
    assert F(503) == 13 * 19501 and eligible(19501) and 503 % 3 == 2 and is_prime(503)
    by_r = {}
    for s in range(503, 300000, 6):                    # s = 5 mod 6
        if not is_prime(s):
            continue
        f = F(s)
        while f % 13 == 0:
            f //= 13
        for k in (1, 2, 3):
            c = round(f ** (1.0 / k))
            for r in (c - 1, c, c + 1):
                if r > 1 and r ** k == f and eligible(r) and r >= 541:
                    by_r.setdefault(r, []).append(s)
    assert len(by_r) > 100
    assert max(sum(Fr(s + 1, s * s) for s in ss) for ss in by_r.values()) <= T
    assert max(len(ss) for ss in by_r.values()) == 1   # one source per exponent vector here


# ------------------------------------------------------- 6. Cases B and C
def test_case_b_five_adic_identity_and_two_exclusions():
    for p in primerange(13, 2500):
        if p % 4 == 1 and p % 3 == 1:
            for e in range(1, 110, 4):
                sg = (p ** (e + 1) - 1) // (p - 1)
                want = (val(e + 1, 5) if p % 5 == 1 else
                        val(p + 1, 5) + val(e + 1, 5) if p % 5 == 4 else 0)
                assert val(sg, 5) == want
    # 5 | a+1: Phi_5(5) = 11 * 71, 11 is 2 mod 3 hence ordinary, F(11) forces 7
    assert phi5(5) == 11 * 71 and 11 % 3 == 2 and F(11) == 7 * 19
    # 3 | a+1: 31 -> 331 -> 7; both 3 mod 4; chain 13 -> 61 -> 97; p+1 forces 7 at 13, 97
    assert F(5) == 31 and F(31) == 3 * 331 and factorint(F(331)) == {3: 1, 7: 1, 5233: 1}
    assert 31 % 4 == 331 % 4 == 3
    assert F(13) == 3 * 61 and factorint(F(61)) == {3: 1, 13: 1, 97: 1}
    assert 14 % 7 == 0 and 98 % 7 == 0 and 62 % 7 != 0
    base = I(3, 2) * I(5, 4) * I(13, 2) * I(61, 1)
    b31, b331 = base * I(31, 4), base * I(31, 2) * I(331, 4)
    assert (b31, b331) == (Fr(298124882, 145231125), Fr(3761292034082, 1826833809125))
    assert b31 > 2 and b331 > 2
    assert (b31, b331) == m.secondary_products() and m.secondary_witnesses()
    assert [str(v) for v in (b31, b331)] == json.loads(RECORD_PATH.read_text())["secondary_products"]


def test_case_c_residual_assignments_by_enumeration():
    T1, T2 = (13, 61, 97), (7, 19, 127)
    assert not set(T1) & set(T2) and all(q % 4 == 3 for q in T2)
    assert F(7) == 3 * 19 and F(19) == 3 * 127 and F(13) == 3 * 61
    assert factorint(F(61)) == {3: 1, 13: 1, 97: 1}
    survivors = []
    for p in T1:
        for r in T2:
            Q, present = {p, r}, {13, 7}
            for _ in range(4):                              # a few closure rounds suffice
                for s in sorted(present):
                    if s == p:
                        present |= {q for q in factorint(p + 1) if q > 3}
                    elif s not in Q:
                        present |= {q for q in factorint(F(s)) if q != 3}
                if sum(1 for s in present if s not in Q and s % 3 == 1) > 2:
                    break                                   # U <= 2 violated
            ordinary_one = {s for s in present if s not in Q and s % 3 == 1}
            assert all(s % 3 == 1 for s in present)         # so none is the residue-two high prime
            if len(ordinary_one) <= 2 and 5 not in present:
                survivors.append((p, r))
    assert survivors == [(13, 7), (13, 19), (13, 127), (97, 7)]


# ------------------------------------------------ 7. arithmetic record gate
def _record():
    return json.loads(RECORD_PATH.read_text())


def test_committed_record_is_regenerated_exactly():
    rec = _record()
    assert json.dumps(rec, sort_keys=True) == json.dumps(m.record(), sort_keys=True)
    assert m.verify_record(rec)
    assert rec["stats"] == {"first-closure": 81, "high-chain": 8, "second-chain": 25, "seed-lower": 9}
    assert rec["survivors"] == []


TAMPER = [
    (("limit",), 501), (("limit",), "500"), (("limit",), 500.0), (("limit",), True),
    (("degree",), 9), (("degree",), 12), (("grid",), 10 ** 4), (("schema_version",), 2),
    (("schema_version",), True), (("stats", "first-closure"), 80), (("stats", "second-chain"), 24),
    (("stats", "high-chain"), 9), (("stats", "seed-lower"), 10), (("stats", "first-unresolved"), 0),
    (("survivors",), [[71, 8715961]]), (("survivors",), None), (("envelope", "p"), 509),
    (("envelope", "r"), 571), (("envelope", "labels"), [509, 503, 521, 523]),
    (("envelope", "labels"), [503, 509, 521, 523, 541]),
    (("envelope", "A"), "1.9713188087824625"), (("envelope", "A"), "1813838131066/920114049024"),
    (("envelope", "T"), "0"), (("secondary_products", 0), "2"), (("note",), "accepted"),
]


@pytest.mark.parametrize("path,value", TAMPER)
def test_tampered_arithmetic_record_is_rejected(path, value):
    bad = _record()
    d = bad
    for key in path[:-1]:
        d = d[key]
    d[path[-1]] = value
    assert m.verify_record(bad) is False


def test_malformed_arithmetic_records_are_rejected():
    rec = _record()
    for bad in (None, [rec], json.dumps(rec), {}, 1, tuple(rec.items())):
        assert m.verify_record(bad) is False
    for key in rec:
        short = copy.deepcopy(rec)
        del short[key]
        assert m.verify_record(short) is False


# ------------------------------------------------- 8. typed row and gate
REQUIRED = (M7B_CASES["ordinary"], M7B3_VALUATIONS[2], M7B3B_PROOF, M7B3B2_PROOF,
            M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION)


@lru_cache(maxsize=None)
def problem(k):
    model, c, b, w = m.ordinary_three_refined_problem(eligible_count=k)
    return model, c, b, w, model.certificate_record(c, b, w)


def gate(record, accepted):
    try:
        return verify_certificate_record(record, accepted_assumptions=accepted)
    except ValueError as exc:
        return exc


K = [None, 0, 1, 2, 3]


@pytest.mark.parametrize("k", K)
def test_refined_model_keeps_earlier_rows_and_columns(k):
    base = build_ordinary_three_model(eligible_count=k)
    model, c, b, w, record = problem(k)
    assert model.variables == base.variables and model.types == base.types
    assert model.rows[:-1] == base.rows and len(model.rows) == len(base.rows) + 1
    assert model.assumptions == base.assumptions + (M7B3B2_PROOF,)
    # canonical row, reconstructed from the statement "no Euler prime is 2 mod 3"
    row = model.rows[-1]
    tag = "all" if k is None else str(k)
    assert row.identifier == f"m7b3b2:2:{tag}:euler2-absent"
    euler2 = [t for t in model.types if t.special and t.residue % 3 == 2]
    assert euler2 and all(t.modulus % 3 == 0 for t in model.types)
    assert sorted(j for j, _ in row.coefficients) == sorted(model.index[x(t)] for t in euler2)
    assert all(v == -1 for _, v in row.coefficients) and row.relation == ">=" and row.rhs == 0
    assert row.scope.value == IMPORTED_SCOPE
    need = set(REQUIRED) | ({M7B_RESIDUES[k]} if k is not None else set())
    assert need <= set(row.hypotheses) and need <= set(model.assumptions)
    assert model.verify(c, b, w) and gate(record, model.assumptions) is True


@pytest.mark.parametrize("k", K)
def test_gate_requires_every_assumption_in_three_places(k):
    model, c, b, w, record = problem(k)
    key = model.rows[-1].identifier
    need = set(REQUIRED) | ({M7B_RESIDUES[k]} if k is not None else set())
    assert isinstance(gate(record, ()), ValueError)
    for a in need:
        assert isinstance(gate(record, tuple(h for h in model.assumptions if h != a)), ValueError)
        bad = copy.deepcopy(record)
        bad["assumptions"] = [h for h in bad["assumptions"] if h != a]
        assert isinstance(gate(bad, model.assumptions), ValueError)
        bad = copy.deepcopy(record)
        row = next(r for r in bad["rows"] if r["identifier"] == key)
        row["hypotheses"] = [h for h in row["hypotheses"] if h != a]
        assert isinstance(gate(bad, model.assumptions), ValueError)


@pytest.mark.parametrize("k", K)
def test_gate_rejects_scope_and_identifier_mutations(k):
    model, c, b, w, record = problem(k)
    key = model.rows[-1].identifier
    tag = "all" if k is None else str(k)
    for scope in ("restricted_opn_necessary_condition", "opn_necessary_condition",
                  "general_integer_identity", "model_normalization", "conjectural", "bogus"):
        bad = copy.deepcopy(record)
        next(r for r in bad["rows"] if r["identifier"] == key)["scope"] = scope
        assert isinstance(gate(bad, model.assumptions), ValueError)
    names = [f"m7b3b2:4:{tag}:euler2-absent", "m7b3b2:2:5:euler2-absent",
             f"m7b3b2:2:{tag}:euler1-absent", f"m7b3b2:2:{tag}:euler2-absent:x",
             f"m7b3b2:2:{tag}", "m7b3b2:", "m7b3b2:2::euler2-absent",
             f"m7b3b:2:{tag}:euler2-absent", f"m7b3:2:{tag}:euler2-absent",
             f"m7b:ordinary:{tag}:euler2-absent"]
    if k is not None:                      # another residue slice without its hypothesis
        names.append(f"m7b3b2:2:{(k + 1) % 4}:euler2-absent")
    for name in names:
        bad = copy.deepcopy(record)
        next(r for r in bad["rows"] if r["identifier"] == key)["identifier"] = name
        bad["multipliers"] = {name: "1"}
        assert isinstance(gate(bad, model.assumptions), ValueError), name


def test_gate_arithmetic_mutations_fail_the_linear_check():
    model, c, b, w, record = problem(None)
    key = model.rows[-1].identifier
    for change in ({"multipliers": {key: "-1"}}, {"multipliers": {key: "2"}}, {"bound": "1"},
                   {"multipliers": {}}):
        bad = copy.deepcopy(record)
        bad.update(change)
        assert gate(bad, model.assumptions) is False
    for change in ({"schema_version": True}, {"multipliers": {key: "1", "ghost": "1"}}):
        bad = copy.deepcopy(record)
        bad.update(change)
        assert isinstance(gate(bad, model.assumptions), ValueError)


def test_gate_is_metadata_only_canonical_row_comparison_is_the_check():
    """The gate does not authenticate a row's content (documented boundary).

    A consistently edited row (here: rhs and bound raised to 1, which is
    false for every N) is not something the gate promises to catch.  What
    does catch it is comparison with the canonical row rebuilt from the
    model.  This test pins the second fact and tolerates either gate outcome.
    """
    model, c, b, w, record = problem(None)
    key = model.rows[-1].identifier
    canonical = next(r for r in record["rows"] if r["identifier"] == key)
    bad = copy.deepcopy(record)
    row = next(r for r in bad["rows"] if r["identifier"] == key)
    row["rhs"] = "1"
    bad["bound"] = "1"
    outcome = gate(bad, model.assumptions)
    assert outcome is True or outcome is False or isinstance(outcome, ValueError)
    rebuilt = problem(None)[4]
    assert next(r for r in rebuilt["rows"] if r["identifier"] == key) == canonical
    assert row != canonical
