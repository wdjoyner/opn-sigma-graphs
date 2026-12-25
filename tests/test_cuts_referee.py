"""Referee regression tests for M2 (PR #5), written independently of cuts.py.

Proposed as tests/test_cuts_referee.py. Uses the public ``limit=`` option
(no monkeypatching), brute-force recomputation from raw factorizations, and
refinement-monotonicity: a decided status on a truncated graph must equal
the status on the fully factored graph.
"""
import itertools
import random
from fractions import Fraction
from math import prod

import pytest
from sympy import factorint, primerange

from sigmagraph import CyclotomicBlowup, DESCARTES_SPOOF
from sigmagraph.arith import abundancy, local_sigma
from sigmagraph.cuts import (extended_cut, opn_cut, opn_balance, opn_capacity,
                             opn_layer_capacity, valuation_balance,
                             formal_abundancy, _euler_prime, _support)

PERFECT = [6, 28, 496, 8128, 33550336, 8589869056]
MULTI = [(120, 3), (672, 3), (523776, 3), (30240, 4), (32760, 4),
         (2178540, 4), (23569920, 4), (142990848, 4), (14182439040, 5)]
LIMITS = [None, 2, 3, 5, 7, 11, 13, 50, 100, 1000]


def _sigma(n):
    return prod(local_sigma(p, a) for p, a in factorint(n).items())


def _rand_euler(rng):
    p1 = [p for p in primerange(5, 120) if p % 4 == 1]
    odd = list(primerange(3, 120))
    p = rng.choice(p1)
    n, used = p ** rng.choice([1, 1, 5, 9]), {p}
    for _ in range(rng.randint(0, 4)):
        q = rng.choice(odd)
        if q not in used:
            used.add(q)
            n *= q ** rng.choice([2, 2, 2, 4, 6, 8])
    return n


@pytest.mark.parametrize("n", list(range(2, 400)) + [5733, 198585576189])
def test_general_identity_matches_raw_factorizations(n):
    b = CyclotomicBlowup(n)
    if len(b.vertices) > 8:
        pytest.skip("too many subsets")
    inc = {r: 0 for r in b.vertices}
    edges = {}
    for s in b.vertices:
        if b.a[s]:
            for r, e in factorint(local_sigma(s, b.a[s])).items():
                inc[r] += e
                edges[s, r] = e
    for k in range(len(b.vertices) + 1):
        for A in itertools.combinations(b.vertices, k):
            c = extended_cut(b, A)
            I = prod((r ** e for (s, r), e in edges.items() if s not in A and r in A))
            O = prod((r ** e for (s, r), e in edges.items() if s in A and r not in A))
            D = prod((Fraction(r) ** (inc[r] - b.a[r]) for r in A), start=Fraction(1))
            M = prod(r ** b.a[r] for r in A)
            assert (c.incoming, c.outgoing, c.defect_factor) == (I, O, D)
            assert c.recovered_abundancy == Fraction(_sigma(M), M)


@pytest.mark.parametrize("n,k", [(n, 2) for n in PERFECT] + MULTI)
@pytest.mark.parametrize("limit", LIMITS)
def test_no_false_failure_on_genuine_k_perfect(n, k, limit):
    assert _sigma(n) == k * n
    b = CyclotomicBlowup(n, limit=limit)
    for ch in valuation_balance(b, k):
        assert ch.status != "fail", ch
    if b.complete:
        assert all(ch.status == "pass" for ch in valuation_balance(b, k))
    else:
        assert all(ch.status == "unresolved" for ch in valuation_balance(b, k))


def _snapshot(b):
    out = {}
    for tag, checks in (("vb2", valuation_balance(b, 2)), ("vb3", valuation_balance(b, 3)),
                        ("bal", opn_balance(b)), ("cap", opn_capacity(b)),
                        ("lay", opn_layer_capacity(b))):
        out.update({f"{tag}_{c.name}": c.status for c in checks})
    S = sorted(_support(b))
    if _euler_prime(b):
        for k in range(1, len(S)):
            for A in itertools.combinations(S, k):
                r = opn_cut(b, set(A))
                out[f"cut{A}_eq"] = r.equality.status
                out[f"cut{A}_bd"] = r.inequalities.status
                out[f"cut{A}_direct"] = r.abundancy_bounds.status
                out[f"cut{A}_ratio"] = r.ratio_bounds.status
    return out


def test_refinement_monotonicity_partial_vs_complete():
    rng = random.Random(7)
    decided = 0
    for _ in range(60):
        n = _rand_euler(rng)
        full = _snapshot(CyclotomicBlowup(n))
        for limit in (2, 5, 11, 50):
            b = CyclotomicBlowup(n, limit=limit)
            if b.complete:
                continue
            for key, status in _snapshot(b).items():
                if key in full and status != "unresolved":
                    decided += 1
                    assert status == full[key], (n, limit, key)
    assert decided > 500  # the test must exercise decided partial results


def test_capacity_structural_lemmas():
    rng = random.Random(3)
    for _ in range(150):
        n = _rand_euler(rng)
        b = CyclotomicBlowup(n)
        p, S = _euler_prime(b), _support(b)
        T = {s for s in S if s == p or b.a[s] >= 4}
        W = b.condense()
        for q in S - T:
            assert b.a[q] == 2
            assert all(r % 3 != 2 for (s, r), e in W.items() if s == q and e)
            if q % 3 == 1:
                assert W.get((q, 3), 0) == 1
            phi3 = next(l for l in b.layers if l.source == q and l.level == 3)
            assert any(c.primitive and c.target % 3 == 1 for c in phi3.contributions)
        for layer in b.layers:  # Zsigmondy: no exceptions in Euler form
            assert any(c.primitive and c.target % 2 for c in layer.contributions)


def test_cut_equality_is_local_defect_and_boundary_outflow():
    """cut_equality passes iff D(A) * (odd boundary outflow of A) == 1."""
    rng = random.Random(11)
    for _ in range(60):
        n = _rand_euler(rng)
        b = CyclotomicBlowup(n)
        S = sorted(_support(b))
        inc, out = {r: 0 for r in b.vertices}, {}
        for s in S:
            for r, e in factorint(local_sigma(s, b.a[s])).items():
                inc[r] += e
                out[s, r] = e
        for k in range(1, len(S)):
            for A in itertools.combinations(S, k):
                D = prod((Fraction(r) ** (inc[r] - b.a[r]) for r in A), start=Fraction(1))
                bd = prod((Fraction(t) ** e for (s, t), e in out.items()
                           if s in A and t not in S and t != 2), start=Fraction(1))
                assert (D * bd == 1) == (opn_cut(b, set(A)).equality.status == "pass")


def test_epsilon_one_local_pass_is_not_perfectness():
    # 5733 = 3^2 7^2 13: Euler prime 13 inside A; local cut passes, n is not perfect.
    b = CyclotomicBlowup(5733)
    r = opn_cut(b, {13})
    assert r.epsilon == 1 and r.predicted_abundancy == r.cut.abundancy == Fraction(14, 13)
    assert r.equality.status == r.abundancy_bounds.status == r.ratio_bounds.status == "pass"
    assert abundancy(5733) != 2
    assert any(c.status == "fail" for c in opn_balance(b))


def test_descartes_genuine_integer_vs_formal_spoof():
    n = prod(s ** a for s, a in DESCARTES_SPOOF.items())
    assert formal_abundancy(DESCARTES_SPOOF) == 2
    assert abundancy(n) == Fraction(23622, 11011)
    b = CyclotomicBlowup(n)  # genuine integer: 22021 = 19^2 * 61 is split
    assert _euler_prime(b) == 61
    status = {c.name: c.status for c in opn_balance(b)}
    assert status["odd_closure"] == "fail"
    assert {c.name: c.status for c in opn_layer_capacity(b)}["primitive_61_2"] == "fail"
