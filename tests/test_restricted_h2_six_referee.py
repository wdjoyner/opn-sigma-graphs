"""Independent referee tests for M7b.3c (H=2, v3(N)=6, k=1 and k=2).

Everything here is written from the mathematical statements in the design
report, not from the production closure code.  Only the two finite data
tables (WITNESSES, EULER_WITNESSES) and the public builders are imported.
Closures are computed by a plain breadth-first search with NO early
stopping (a superset of anything the production code can see), so every
contradiction found here is at least as strong as the production one.

Scope reminder: these tests check arithmetic and the finite combinatorics.
They do not authenticate the imported classical R<=2 bound (k=1 only), and
the LP/typed model is not used as evidence for the mathematics.
"""
import copy
from collections import deque
from fractions import Fraction as Fr
from functools import lru_cache
from math import isqrt, prod

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS, M7B_CLASSICAL_ASSUMPTION,
    M7B3C_ONE_PROOF, M7B3C_TWO_FIVE_PROOF, M7B3C_TWO_PROOF,
    RESTRICTED_SCOPE, IMPORTED_SCOPE, verify_certificate_record)
from sigmagraph.restricted_h2_six import (
    WITNESSES, EULER_WITNESSES, six_problem, six_record, verify_six_record,
    two_envelopes)

B = (1093, 398581, 1621, 32668561)
C = (7, 19, 127, 5419, 31, 313, 1009)


def I(p, a):
    return Fr(p ** (a + 1) - 1, p ** a * (p - 1))


I3 = I(3, 6)


def res1(t):
    return t % 3 == 1


def full_closure(Q, seeds):
    """All labels forced by the witness graph; labels in Q never expand."""
    seen = set(seeds)
    todo = deque(seeds)
    while todo:
        s = todo.popleft()
        if s in Q:
            continue
        for t in WITNESSES.get(s, ()):
            if t not in seen:
                seen.add(t)
                todo.append(t)
    return seen


def count_u(Q, seen):
    return len({t for t in seen if res1(t) and t not in Q and t != 3})


def contradiction(Q, seen, forbidden, cap=6):
    return bool(seen & set(forbidden)) or count_u(Q, seen) > cap


@lru_cache(maxsize=None)
def euler_divisors(p):
    """Odd non-3 prime divisors of p+1, factored independently."""
    return tuple(sorted(t for t in factorint(p + 1) if t not in (2, 3)))


# ---------------------------------------------------------------- data
def test_every_witness_edge_modular_and_euler_tables():
    assert len(WITNESSES) == 90 and len(EULER_WITNESSES) == 38
    for s, ts in WITNESSES.items():
        assert isprime(s)
        for t in ts:
            assert isprime(t) and res1(t) and (s * s + s + 1) % t == 0
    for p, ts in EULER_WITNESSES.items():
        assert isprime(p) and p % 12 == 1
        for t in ts:
            assert isprime(t) and t > 3 and (p + 1) % t == 0


def test_largest_witness_edge_by_modular_arithmetic():
    s = 3737657091169
    assert isprime(s) and (s * s + s + 1) % 181 == 0
    assert 3737657091169 in WITNESSES[3348577]
    assert 181 in WITNESSES[s]


def test_chain_factorizations_used_in_the_support_disjunctions():
    assert I3 == Fr(1093, 729) and isprime(1093) and (3 ** 7 - 1) // 2 == 1093
    assert factorint(398581 ** 2 + 398581 + 1) == {3: 1, 1621: 1, 32668561: 1}
    assert factorint(1093 ** 2 + 1093 + 1) == {3: 1, 398581: 1}
    assert factorint(1621 ** 2 + 1621 + 1) == {3: 1, 7: 1, 13: 1, 9631: 1}
    assert factorint(32668561 ** 2 + 32668561 + 1) == {
        3: 1, 7: 1, 13: 1, 1693: 1, 2309087647: 1}
    for s, t in ((7, 19), (19, 127), (127, 5419)):
        assert (s * s + s + 1) % t == 0
    f = factorint(5419 ** 2 + 5419 + 1)
    assert {31, 313, 1009} <= set(f)


def test_B_union_is_not_feasible_when_all_four_ordinary():
    seen = full_closure(set(), {1093})
    assert {1093, 398581, 1621, 32668561, 7, 19} <= seen
    # the table is partial (it stores only 7 for 1621 and 32668561); the
    # full nine-label union comes from the exact factorizations above
    assert count_u(set(), seen) > 6
    nine = {1093, 398581, 1621, 32668561, 7, 13, 9631, 1693, 2309087647}
    assert len(nine) == 9 and all(isprime(t) and res1(t) for t in nine)


# ------------------------------------------------------------------ k=1
@pytest.mark.parametrize("q,seeds", [(1093, (547,)), (398581, (1093, 19))])
def test_k1_euler_closures_force_seven_labels(q, seeds):
    assert (q + 1) % seeds[-1] == 0 and q % 4 == 1
    seen = full_closure({q}, set(seeds))
    labels = {t for t in seen if res1(t) and t != q}
    assert len(labels) >= 7
    assert not isprime(q) or q % 12 == 1


def test_k1_other_supports_close_even_with_budget_six():
    # exact factor sets (not the partial witness table): if 1093 and 398581
    # are ordinary then 1621 and 32668561 are present; the union has nine
    # residue-one labels, and 19 | F(7) gives a tenth.
    union = {1093, 398581, 1621, 32668561, 7, 13, 9631, 1693, 2309087647, 19}
    assert all(isprime(t) and res1(t) for t in union)
    assert (7 * 7 + 7 + 1) % 19 == 0
    for q in union - {1093, 398581}:
        assert len(union - {q}) > 6, q
    # q = 1621 and q = 32668561 are the two cases where q is itself a chain
    # label; each still leaves seven labels.
    assert len(union - {1621, 9631}) > 6 and len(union - {32668561, 1693,
                                                          2309087647}) > 6
    # q outside the chain leaves all ten labels
    for q in (5, 31, 37, 43, 1009):
        assert len(union - {q}) == 10


@pytest.mark.parametrize("q", [1093, 398581])
def test_k1_high_88_closures_and_envelope(q):
    smalls = [s for s in primerange(5, 201)]
    assert len(smalls) == 44
    for s in smalls:
        seeds = {s} | ({1093} if q == 398581 else set())
        seen = full_closure({q}, seeds)
        assert count_u({q}, seen) >= 6, (q, s)
    pad = [p for p in primerange(201, 400)][:12]
    assert pad[-1] == 271
    ub = I3 * Fr(q, q - 1) * Fr(5, 4) * prod(Fr(t, t - 1) for t in pad)
    assert ub < 2


def test_k1_envelope_margin_and_label_limit_sensitivity():
    """Documents robustness: 16 slots would still close; L=150 would not."""
    for q in (1093, 398581):
        base = I3 * Fr(q, q - 1) * Fr(5, 4)
        pr = list(primerange(201, 3000))
        assert base * prod(Fr(t, t - 1) for t in pr[:16]) < 2
        pr150 = list(primerange(151, 3000))
        assert base * prod(Fr(t, t - 1) for t in pr150[:12]) > 2


def test_k1_regular_sources_for_the_two_supports_are_few():
    """Sanity only (j<40): s^2+s+1 in {q^j, 3q^j} with s prime."""
    for q, expect in ((1093, []), (398581, [1093])):
        sols = []
        for j in range(40):
            for c in (1, 3):
                d = 4 * c * q ** j - 3
                r = isqrt(d)
                if r * r == d and r % 2:
                    s = (r - 1) // 2
                    if s >= 2 and isprime(s):
                        sols.append(s)
        assert sols == expect


# ------------------------------------------------------------------ k=2
def test_k2_lower_products():
    assert I3 * Fr(6, 5) * I(7, 2) == Fr(41534, 19845) > 2
    assert I3 * I(5, 2) * I(17, 2) * I(19, 2) == Fr(1321064287, 633798675) > 2
    assert 398582 == 2 * 17 * 19 * 617


@pytest.mark.parametrize("euler", B)
@pytest.mark.parametrize("high", [31, 331])
def test_k2_five_absent(euler, high):
    Q = {euler, high}
    assert euler % 4 == 1 and high % 4 == 3
    if euler == 398581:
        assert 17 not in Q and 19 not in Q  # lower product with 17, 19
        return
    seeds = {5, 1093} | set(euler_divisors(euler))
    seen = full_closure(Q, seeds)
    assert 7 in seen or count_u(Q, seen) > 6


def test_k2_five_forces_31_or_331_nonordinary():
    seen = full_closure(set(), {5, 1093})
    assert 7 in seen  # both 31 and 331 ordinary is impossible


def test_k2_seven_branch_32_assignments():
    assert not set(B) & set(C)
    assert set(c for c in C if c % 4 == 1) == {313, 1009}
    assert (1009 + 1) % 5 == 0
    assert count_u(set(), full_closure(set(), {7})) >= 7
    assign = [(p, h) for p in B for h in C] + [(313, h) for h in B]
    assert len(assign) == 32
    for p, h in assign:
        Q = {p, h}
        seen = full_closure(Q, {1093, 7, *euler_divisors(p)})
        assert contradiction(Q, seen, {5}), (p, h)


@pytest.fixture(scope="module")
def small_replay():
    smalls = [s for s in primerange(11, 201)]
    assert len(smalls) == 42
    total, survivors, missed = 0, set(), []
    for s in smalls:
        for q in B:
            seen = full_closure({q}, {1093, s})
            if not contradiction({q}, seen, {5, 7}):
                missed.append((s, q))
                continue
            for t in sorted(seen - {q, s, 5, 7}):
                if not res1(t):
                    continue
                for p, h in ((q, t), (t, q)):
                    if p % 4 != 1:
                        continue
                    total += 1
                    Q = {p, h}
                    seeds = {1093, s, p, h, *euler_divisors(p)}
                    end = full_closure(Q, seeds)
                    if not contradiction(Q, end, {5, 7}):
                        survivors.add((s, p, h))
    return total, missed, survivors


def test_k2_stage3_no_missed_first_closures(small_replay):
    assert small_replay[1] == []


def test_k2_stage3_survivors_exactly_four(small_replay):
    assert small_replay[2] == {(13, 3348577, 1093), (61, 3348577, 1093),
                               (97, 3348577, 1093), (97, 3348577, 398581)}


def test_k2_stage3_candidate_count_at_least_production(small_replay):
    # Full closure sees at least what the production early-stopping run saw.
    assert small_replay[0] >= 1236


def test_k2_survivor_euler_witnesses_by_factoring():
    assert euler_divisors(3348577) and 3348577 % 12 == 1
    assert isprime(3348577) and isprime(1674289)
    assert (3348577 + 1) % 1674289 == 0


def sqrt_rho(b, grid=10 ** 6):
    return Fr(isqrt(grid * grid // b) + 1, grid)


def tail(u0, b1, b2, D=10):
    C0 = Fr(u0 + 1, u0) ** 2
    z0 = Fr(u0 + 1, u0 * u0)
    r1, r2 = sqrt_rho(b1), sqrt_rho(b2)
    assert r1 * r1 * b1 > 1 and r2 * r2 * b2 > 1
    low = sum(min(z0, C0 * r1 ** i * r2 ** j)
              for i in range(D + 1) for j in range(D + 1 - i) if i + j)
    geo = sum(r1 ** i * r2 ** j for i in range(D + 1) for j in range(D + 1 - i))
    return low + C0 * (1 / ((1 - r1) * (1 - r2)) - geo)


def test_k2_envelopes_recomputed_exactly():
    pr = [p for p in primerange(201, 400)][:18]
    assert pr[-1] == 311
    P = prod(Fr(t, t - 1) for t in pr)
    A0 = I3 * Fr(13, 12) * Fr(1093, 1092) * P
    A1 = (I3 * Fr(1093, 1092) * Fr(3348577, 3348576) * P
          * I(13, 2) * I(61, 2) * I(97, 2))
    T0, T1 = tail(211, 13, 1093), tail(211, 1093, 3348577)
    assert (A0, T0) == two_envelopes()[0] and (A1, T1) == two_envelopes()[1]
    for A, T in ((A0, T0), (A1, T1)):
        assert 0 < T < 1 and A < 2 * (1 - T)
        assert A / (1 - T) < Fr(181, 100)


def test_k2_tail_dominates_brute_force_regular_residue_two_sum():
    """Sum of (u+1)/u^2 over primes u>=211, u=2 mod 3, F(u) supported on
    {q1,q2}, for many (q1,q2); far below the analytic bound."""
    qs1 = [q for q in primerange(13, 1500) if res1(q)]
    worst = Fr(0)
    for q2 in B:
        for q1 in qs1:
            tot = Fr(0)
            i = 0
            while q1 ** i <= 10 ** 20:
                j = 0
                while q1 ** i * q2 ** j <= 10 ** 20:
                    if i + j:
                        d = 4 * q1 ** i * q2 ** j - 3
                        r = isqrt(d)
                        if r * r == d and r % 2:
                            u = (r - 1) // 2
                            if u >= 211 and u % 3 == 2 and isprime(u):
                                tot += Fr(u + 1, u * u)
                    j += 1
                i += 1
            worst = max(worst, tot)
    assert worst < tail(211, 13, 1093) / 10


def test_k2_finite_slot_capacity_is_eighteen():
    # U<=6 residue-one ordinary plus at most 2U irregular sources.
    assert 6 + 2 * 6 == 18


# --------------------------------------------------------- record, gate
def test_record_roundtrip_and_tamper():
    rec = six_record()
    assert verify_six_record(rec)
    bad = copy.deepcopy(rec)
    bad["two"]["small_assignments"] += 1
    assert not verify_six_record(bad)
    bad = copy.deepcopy(rec)
    bad["one"][1]["abundance_upper"] = "1"
    assert not verify_six_record(bad)


def acc_for(k, name):
    a = (M7B_CASES["exceptional"], M7B3_VALUATIONS[6], M7B_RESIDUES[k])
    if k == 1:
        return a + (M7B3C_ONE_PROOF, M7B_CLASSICAL_ASSUMPTION)
    return a + ((M7B3C_TWO_FIVE_PROOF,) if name == "five-absent"
                else (M7B3C_TWO_PROOF,))


CASES = [(1, "one-exclusion"), (2, "five-absent"), (2, "two-exclusion")]


@pytest.mark.parametrize("k,name", CASES)
def test_gate_acceptance_and_drops(k, name):
    m, c, b, w = six_problem(eligible_count=k, name=name)
    rec = m.certificate_record(c, b, w)
    a = acc_for(k, name)
    assert verify_certificate_record(rec, accepted_assumptions=a)
    for d in a:
        with pytest.raises(ValueError):
            verify_certificate_record(
                rec, accepted_assumptions=tuple(t for t in a if t != d))
    if k == 2:  # no classical or Nielsen import is needed for k=2
        assert M7B_CLASSICAL_ASSUMPTION not in a


@pytest.mark.parametrize("k,name", CASES)
def test_gate_identifier_and_scope_tampering(k, name):
    m, c, b, w = six_problem(eligible_count=k, name=name)
    rec = m.certificate_record(c, b, w)
    a = acc_for(k, name)
    key = next(iter(w))
    parts = key.split(":")
    renames = []
    for i, alts in ((0, ("m7b3", "m7b3b", "m7b")), (1, ("2", "4", "3", "6x")),
                    (2, ("all", "0", "1", "2", "3")),
                    (3, ("one-exclusion", "two-exclusion", "five-absent",
                         "made-up"))):
        for alt in alts:
            if alt != parts[i]:
                p = parts[:]
                p[i] = alt
                renames.append(":".join(p))
    renames.append(key + ":x")
    for new in renames:
        bad = copy.deepcopy(rec)
        row = next(r for r in bad["rows"] if r["identifier"] == key)
        row["identifier"] = new
        bad["multipliers"][new] = bad["multipliers"].pop(key)
        with pytest.raises(ValueError):
            verify_certificate_record(bad, accepted_assumptions=a)
    wrong_scope = RESTRICTED_SCOPE if k == 1 else IMPORTED_SCOPE
    bad = copy.deepcopy(rec)
    next(r for r in bad["rows"] if r["identifier"] == key)["scope"] = wrong_scope
    with pytest.raises(ValueError):
        verify_certificate_record(bad, accepted_assumptions=a)
    for i in range(len(next(r for r in rec["rows"]
                            if r["identifier"] == key)["hypotheses"])):
        bad = copy.deepcopy(rec)
        row = next(r for r in bad["rows"] if r["identifier"] == key)
        row["hypotheses"] = [h for j, h in enumerate(row["hypotheses"]) if j != i]
        with pytest.raises(ValueError):
            verify_certificate_record(bad, accepted_assumptions=a)


@pytest.mark.parametrize("k,name", CASES)
def test_gate_cross_slice_acceptance_rejected(k, name):
    m, c, b, w = six_problem(eligible_count=k, name=name)
    rec = m.certificate_record(c, b, w)
    for kk, nn in CASES:
        if (kk, nn) != (k, name):
            with pytest.raises(ValueError):
                verify_certificate_record(rec, accepted_assumptions=acc_for(kk, nn))
