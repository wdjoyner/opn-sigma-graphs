"""Referee tests for M3 (PR #7), written independently of relaxation.py's own tests.

Independent referee: Claude. Adapted imports and ratio API after review. Requires scipy only for the two
LP-optimum tests (skipped otherwise). The sparse checker below deliberately does
not import sigmagraph.certificates.
"""
import random
from fractions import Fraction as F

import pytest
from sympy import divisors, factorint, isprime, n_order, primerange

import sigmagraph.vertex_types as ty
from sigmagraph import CyclotomicBlowup
from sigmagraph.arith import cyclotomic_value
from sigmagraph.relaxation import (Scope, build_model, toy_problem, toy_ratio_problem)
from sigmagraph.vertex_types import classify, partition


def sparse_check(model, objective, bound, weights):
    """From-scratch exact check: sum w_i row_i == c and sum w_i rhs_i >= bound."""
    rows = {r.identifier: r for r in model.rows}
    lhs, rhs = {}, F(0)
    for key, w in weights.items():
        row, w = rows[key], F(w)
        if row.relation == ">=" and w < 0:
            return False
        for j, c in row.coefficients:
            lhs[j] = lhs.get(j, F(0)) + w * c
        rhs += w * row.rhs
    c = model.vector(objective)
    return (all(lhs.get(j, F(0)) == c[j] for j in range(len(c)))
            and rhs >= F(bound))


def lp_min(model, objective):
    np = pytest.importorskip("numpy")
    sp = pytest.importorskip("scipy.sparse")
    linprog = pytest.importorskip("scipy.optimize").linprog
    n = len(model.variables)
    ge = [r for r in model.rows if r.relation == ">="]
    eq = [r for r in model.rows if r.relation == "="]

    def mat(rows):
        M = sp.lil_matrix((len(rows), n))
        for i, r in enumerate(rows):
            for j, v in r.coefficients:
                M[i, j] = float(v)
        return M.tocsr(), np.array([float(r.rhs) for r in rows])

    Mg, bg = mat(ge)
    Me, be = mat(eq)
    return linprog(np.array([float(v) for v in model.vector(objective)]),
                   A_ub=-Mg, b_ub=-bg, A_eq=Me, b_eq=be,
                   bounds=[(None, None)] * n, method="highs")


# ---------------------------------------------------------------- partition
def test_partition_covers_every_admissible_pair_under_random_parameters():
    rng = random.Random(5)
    primes = list(primerange(3, 1500))[::2]
    for _ in range(25):
        cuts = tuple(sorted(rng.sample(range(6, 400), rng.randint(0, 5))))
        cuts = tuple(sorted(set(cuts) | ({cuts[0] + 1} if cuts and rng.random() < .4 else set())))
        T = partition(modulus=rng.choice([12, 24, 60, 120, 180]),
                      nonspecial_fixed=rng.choice([2, 4, 6, 10]),
                      special_fixed=rng.choice([0, 1, 5, 9, 13]), prime_cuts=cuts)
        for p in primes:
            for a in (2, 4, 6, 8, 12, 100, 10**9):
                classify(T, p, a, False)
            if p % 4 == 1:
                for a in (1, 5, 9, 13, 101, 10**9 + 1):
                    classify(T, p, a, True)


def test_singleton_claims_admit_one_prime_only():
    T = partition(modulus=60, prime_cuts=(6, 10, 11, 100, 101))
    primes = list(primerange(3, 2000))
    for t in T:
        if t.singleton is not None:
            assert [q for q in primes if q != t.singleton and t.admits_label(q)] == []


def test_level_predicates_agree_with_brute_force_over_the_class():
    for nf in (2, 4, 6):
        for sf in (0, 1, 5, 9):
            for t in partition(nonspecial_fixed=nf, special_fixed=sf):
                if t.prime_min != 5 or t.residue not in (1, 5):
                    continue
                exps = [t.exponent_min] if t.exponent_max is not None else \
                    list(range(t.exponent_min, 3000, t.step))
                for d in range(2, 30):
                    hits = [a for a in exps if (a + 1) % d == 0]
                    assert bool(hits) == t.level_possible(d), (t.key, d)
                    if t.level_required(d):
                        assert len(hits) == len(exps), (t.key, d)
                if t.fixed_levels() is not None:
                    assert t.fixed_levels() == frozenset(divisors(t.exponent_min + 1)) - {1}


# ------------------------------------------------- exclusions vs. arithmetic
def _exclusion_violations(prim_fn, nonprim_fn, edge_fn, primes):
    T = partition(modulus=12, nonspecial_fixed=6, special_fixed=9, prime_cuts=(6, 10, 100))
    bad = 0
    for p in primes:
        for a, sp in [(2, False), (4, False), (8, False), (1, True), (5, True)]:
            if sp and p % 4 != 1:
                continue
            S = classify(T, p, a, sp)
            for d in divisors(a + 1):
                if d < 2:
                    continue
                for r in factorint(cyclotomic_value(d, p), limit=10**5):
                    if r == 2 or r == p or not isprime(r):
                        continue
                    fn = prim_fn if n_order(p, r) == d else nonprim_fn
                    for t in T:
                        if not t.admits_label(r):
                            continue
                        bad += bool(fn(S, d, t))
                        if not (S.special and t.special) and not (
                                S.singleton is not None and S.singleton == t.singleton):
                            bad += bool(edge_fn(S, t))
    return bad


def test_exclusions_never_remove_a_genuine_layer_target():
    primes = list(primerange(3, 90))
    assert _exclusion_violations(ty.primitive_exclusion, ty.nonprimitive_exclusion,
                                 ty.edge_exclusion_reason, primes) == 0


def test_exclusion_harness_detects_broken_predicates():
    primes = list(primerange(3, 70))

    def off_by_one(s, d, t):
        return "m" if (d == 3 and not t.admits_label(3)) or t.prime_min >= d else None

    def over_exclude(s, t):
        return ty.edge_exclusion_reason(s, t) or (
            "m" if s.ordinary and t.residue % 3 == 1 and t.prime_min > 3 else None)

    assert _exclusion_violations(ty.primitive_exclusion, off_by_one,
                                 ty.edge_exclusion_reason, primes) > 0
    assert _exclusion_violations(ty.primitive_exclusion, ty.nonprimitive_exclusion,
                                 over_exclude, primes) > 0


# ------------------------------------------- rows vs. real integer arithmetic
def test_identity_and_universal_rows_hold_on_real_euler_form_integers():
    rng = random.Random(21)
    p1 = [p for p in primerange(5, 140) if p % 4 == 1]
    odd = list(primerange(3, 140))
    models = [build_model(), build_model(nonspecial_fixed=4, special_fixed=5, levels=(2, 3, 5)),
              build_model(modulus=24, prime_cuts=(6, 7)), build_model(levels=())]
    for _ in range(50):
        n, used = (p := rng.choice(p1)) ** rng.choice([1, 1, 5, 9]), set()
        used.add(p)
        for _ in range(rng.randint(0, 4)):
            q = rng.choice(odd)
            if q not in used:
                used.add(q)
                n *= q ** rng.choice([2, 2, 4, 6, 8])
        b = CyclotomicBlowup(n)
        for m in models:
            lookup = m.row_index
            for rid in m.violations(m.aggregate_internal(b)):
                row = lookup[rid]
                assert row.scope != Scope.IDENTITY, rid
                assert not rid.startswith(("singleton:", "euler_count", "zero:y:")), rid


# ----------------------------------------------------------- the certificate
@pytest.mark.parametrize("options", [{}, {"special_fixed": 5, "nonspecial_fixed": 4},
                                     {"prime_cuts": (6, 20)}, {"levels": (3, 5)},
                                     {"modulus": 24, "prime_cuts": (6, 7)}])
def test_toy_certificate_under_independent_sparse_checker(options):
    m, c, bound, w = toy_problem(**options)
    assert bound == -9 and sparse_check(m, c, bound, w)
    assert not sparse_check(m, c, bound + 1, w)
    key = next(k for k in w if k.startswith("primitive:"))
    assert not sparse_check(m, c, bound, {**w, key: w[key] + 1})


def test_toy_bound_is_exactly_the_lp_optimum_and_12_over_5_is_the_threshold():
    m, c, bound, _ = toy_problem()
    assert lp_min(m, c).fun == pytest.approx(-9)
    assert lp_min(m, m.affine_objective("12/5")).fun == pytest.approx(-9 / 5)
    assert lp_min(m, m.affine_objective("5/2")).status == 3  # unbounded


def test_ratio_model_without_euler_cap_is_much_weaker_than_affine():
    """Retain the uncapped weakness as a regression; exercise the new API."""
    r = build_model(three_free=True, normalization="ratio")
    assert lp_min(r, r.ratio_objective()).fun == pytest.approx(4 / 3)
    for W in (10, 100):
        capped, c, b, w = toy_ratio_problem(W)
        assert sparse_check(capped, c, b, w)
        assert b == F(12, 5) - F(9, 5 * W)
        assert lp_min(capped, capped.ratio_objective()).fun == pytest.approx(float(b))
