"""Independent referee tests for M6 (Euler-image capacity refinement).

These tests do not use LPModel.verify, LPModel.violations or the
sparse certificate verifier: every dual is expanded and every witness is
evaluated here with plain Fraction arithmetic on the stored rows.

Tests that call a numerical LP solver are diagnostics only (they are
skipped when SciPy is absent) and are never used as premises.
"""
from fractions import Fraction as Fr
import json
from pathlib import Path

import pytest
from sympy import isprime, primerange

from sigmagraph.clayton_hansen import clayton_hansen_problem
from sigmagraph.euler_capacity import (
    CAPACITY_ROW, RESIDUE_CAPACITY_ROW, SOURCE_ROW, TARGET_ROW,
    count_witness, euler_capacity_problem)
from sigmagraph.relaxation import mass, x
from sigmagraph.vertex_types import classify, partition

from test_euler_capacity import typed_witness

OPTIONS = [{}, {"levels": ()},
           {"nonspecial_fixed": 6, "special_fixed": 5},
           {"modulus": 24, "prime_cuts": (6, 7)}]
NEW_ROWS = {CAPACITY_ROW, RESIDUE_CAPACITY_ROW, SOURCE_ROW, TARGET_ROW}
ROOT = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------- helpers

def expand(model, weights):
    """Weighted row sum; inequality weights must be strictly positive."""
    known = {row.identifier for row in model.rows}
    assert set(weights) <= known
    lhs = [Fr(0)] * len(model.variables)
    rhs = Fr(0)
    for row in model.rows:
        w = Fr(weights.get(row.identifier, 0))
        if not w:
            continue
        assert row.relation in (">=", "=")
        assert row.relation == "=" or w > 0, row.identifier
        for j, a in row.coefficients:
            lhs[j] += w * Fr(a)
        rhs += w * Fr(row.rhs)
    return tuple(lhs), rhs


def failed_rows(model, values):
    assert set(values) <= set(model.variables)
    point = [Fr(values.get(k, 0)) for k in model.variables]
    bad = []
    for row in model.rows:
        s = sum(Fr(a) * point[j] for j, a in row.coefficients)
        if (s != row.rhs) if row.relation == "=" else (s < row.rhs):
            bad.append(row.identifier)
    return bad


def value(model, objective, values):
    return sum(Fr(a) * Fr(values.get(k, 0))
               for a, k in zip(objective, model.variables))


def support(model, identifier):
    return {model.variables[j]: Fr(a)
            for j, a in model.row_index[identifier].coefficients}


# ------------------------------------------------- arithmetic of the lemma

def test_mod12_lemma_complete_residue_proof():
    # F(p) mod 12 depends only on p mod 12, so this finite check is the
    # whole proof, not a sample: p prime > 3, F(p) prime > 3, F(p) = 1 mod 4.
    good = [r for r in range(12)
            if r % 2 and r % 3                 # p > 3 prime
            and (r * r + r + 1) % 3            # F(p) > 3 prime: not 0 mod 3
            and (r * r + r + 1) % 4 == 1]      # Euler prime is 1 mod 4
    assert good == [11]
    assert (11 * 11 + 11 + 1) % 12 == 1


def test_every_non3_prime_factor_of_F_is_one_mod_three():
    # Regression for the residue-one capacity row (order-3 argument).
    for p in primerange(5, 4000):
        n = p * p + p + 1
        while n % 3 == 0:
            n //= 3
        for q in primerange(5, 200):
            if n % q == 0:
                assert q % 3 == 1


def test_two_label_witness_is_not_arithmetically_realizable():
    # Design report section 5: (F(p)+1)/2 = p^2 has no prime solution p > 3,
    # because it is p^2 - p - 2 = (p-2)(p+1) = 0.
    assert all((p - 2) * (p + 1) != 0 for p in primerange(5, 10**4))
    assert all((p * p + p + 2) % 2 == 0 for p in range(1, 50))


# ----------------------------------------------------- rows and exact duals

@pytest.mark.parametrize("free", [False, True])
@pytest.mark.parametrize("typed,options",
                         [(False, {})] + [(True, o) for o in OPTIONS])
def test_independent_dual_expansion_and_row_delta(free, typed, options):
    old, oc, ob, ow = clayton_hansen_problem(three_free=free, typed=typed, **options)
    new, nc, nb, nw = euler_capacity_problem(three_free=free, typed=typed, **options)
    assert nb == ob + 1 == (-45 if free else -186)
    assert tuple(nc) == tuple(oc) and new.variables == old.variables

    lhs, rhs = expand(old, ow)
    assert lhs == tuple(map(Fr, oc)) and rhs == ob
    lhs, rhs = expand(new, nw)
    assert lhs == tuple(map(Fr, nc)) and rhs == nb          # no rounding step

    # Old rows are an untouched prefix; additions are exactly the M6 rows.
    assert new.rows[:len(old.rows)] == old.rows
    added = {row.identifier for row in new.rows[len(old.rows):]}
    assert added == ({CAPACITY_ROW} if not typed else NEW_ROWS)

    # The capacity row is CH (5.19) minus A_E and nothing else.
    a, b = support(old, "ch:5.19"), support(new, CAPACITY_ROW)
    delta = {k: b.get(k, 0) - a.get(k, 0) for k in set(a) | set(b)}
    assert {k: v for k, v in delta.items() if v} == {"ch:AE": -1}
    assert new.row_index[CAPACITY_ROW].relation == ">="
    assert new.row_index[CAPACITY_ROW].rhs == 0

    # The only weight changes: (5.19) -> capacity row, (5.13) 4 -> 3.
    changed = {k for k in set(ow) | set(nw) if ow.get(k, 0) != nw.get(k, 0)}
    assert changed == {"ch:5.19", CAPACITY_ROW, "ch:5.13"}
    assert (ow["ch:5.13"], nw["ch:5.13"]) == (4, 3)
    assert ow["ch:5.19"] == nw[CAPACITY_ROW] == 1
    # The three typed-only rows are not used by the proof.
    assert not (NEW_ROWS - {CAPACITY_ROW}) & set(nw)

    # Mutations: the certificate is not slack anywhere it was changed.
    for bad in ({**nw, "ch:5.13": 4}, {**nw, "ch:5.13": 2},
                {**nw, CAPACITY_ROW: 2}):
        lhs, rhs = expand(new, bad)
        assert lhs != tuple(map(Fr, nc)) or rhs < nb


@pytest.mark.parametrize("mode,bound", [("unconditional", -186), ("three-free", -45)])
def test_committed_json_with_independent_arithmetic(mode, bound):
    j = json.loads((ROOT / "notes" / f"m6-{mode}-certificate.json").read_text("utf-8"))
    assert j["solver"] == "none" and Fr(j["bound"]) == bound
    n = len(j["variables"])
    lhs, rhs = [Fr(0)] * n, Fr(0)
    ids = [r["identifier"] for r in j["rows"]]
    assert len(ids) == len(set(ids)) and set(j["multipliers"]) <= set(ids)
    assert CAPACITY_ROW in j["multipliers"] and "ch:5.19" not in j["multipliers"]
    for r in j["rows"]:
        w = Fr(j["multipliers"].get(r["identifier"], "0"))
        assert r["relation"] in (">=", "=")
        assert r["relation"] == "=" or w >= 0
        cols = [c for c, _ in r["coefficients"]]
        assert len(cols) == len(set(cols)) and all(0 <= c < n for c in cols)
        for c, a in r["coefficients"]:
            lhs[c] += w * Fr(a)
        rhs += w * Fr(r["rhs"])
    assert lhs == [Fr(a) for a in j["objective"]] and rhs == bound
    # The objective is scale*Omega - slope*omega and nothing else.
    obj = {j["variables"][i]: Fr(a) for i, a in enumerate(j["objective"]) if Fr(a)}
    assert obj == ({"ch:O": 19, "ch:w": -51} if mode == "three-free"
                   else {"ch:O": 37, "ch:w": -99})


# ------------------------------------------------- witnesses (LP optimality)

@pytest.mark.parametrize("free", [False, True])
def test_witnesses_feasible_and_tight_by_independent_evaluation(free):
    m, c, b, _ = euler_capacity_problem(three_free=free, typed=False)
    v = count_witness(three_free=free)
    assert not failed_rows(m, v) and value(m, c, v) == b

    m, c, b, w = euler_capacity_problem(three_free=free)
    v = typed_witness(m)
    assert not failed_rows(m, v) and value(m, c, v) == b
    assert all(Fr(z).denominator == 1 and z >= 0 for z in v.values())
    # Complementary slackness: every positively weighted inequality is tight.
    point = [Fr(v.get(k, 0)) for k in m.variables]
    for row in m.rows:
        if row.relation == ">=" and w.get(row.identifier, 0):
            assert sum(Fr(a) * point[j] for j, a in row.coefficients) == row.rhs

    if not free:
        # Table of design report section 5.
        got = {k: v[f"ch:{k}"] for k in
               ("S", "T", "e", "f", "g", "A", "AS", "AT", "AE", "B1", "C2", "O", "w")}
        assert got == dict(S=53, T=22, e=1, f=6, g=88, A=23, AS=6, AT=16,
                           AE=1, B1=6, C2=24, O=201, w=77)
        assert 37 * 201 - 99 * 77 == -186


# ------------------------------------------ soundness of the mod-12 supports

@pytest.mark.parametrize("free", [False, True])
@pytest.mark.parametrize("options", OPTIONS)
def test_mod12_rows_admit_every_actual_single_factor_euler_pair(free, options):
    m, _, _, _ = euler_capacity_problem(three_free=free, **options)
    src, tgt, cap = (support(m, r) for r in
                     (SOURCE_ROW, TARGET_ROW, RESIDUE_CAPACITY_ROW))
    assert src.pop("ch:AE") == tgt.pop("ch:AE") == -1
    assert src and tgt and set(src.values()) == set(tgt.values()) == {1}
    pairs = [(p, p * p + p + 1) for p in primerange(5, 3000)
             if isprime(p * p + p + 1) and (p * p + p + 1) % 4 == 1]
    assert len(pairs) > 20 and (59, 3541) in pairs
    for p, E in pairs:
        assert x(classify(m.types, p, 2, False)) in src
        for e in (1, 5, 9, 13):
            t = classify(m.types, E, e, True)
            assert x(t) in tgt and cap[mass(t)] == 1
    # No type outside the two residue classes is admitted.
    by_x = {x(t): t for t in m.types}
    assert all(by_x[k].residue % 12 == 11 and by_x[k].ordinary for k in src)
    assert all(by_x[k].residue % 12 == 1 and by_x[k].special for k in tgt)
    # Residue-one capacity uses only non-3 labels of H that are 1 mod 3.
    by_m = {mass(t): t for t in m.types}
    for k, a in cap.items():
        if k in by_m:
            t = by_m[k]
            assert a == 1 and t.residue % 3 == 1 and not t.ordinary


@pytest.mark.parametrize("modulus", [1, 2, 3, 4, 6, 8, 18, 20, 30])
def test_partition_never_uses_a_modulus_that_hides_residues_mod_12(modulus):
    # `t.residue % 12` in the M6 rows is meaningful only if 12 | modulus.
    with pytest.raises(ValueError):
        partition(modulus=modulus)


# ---------------------------------------------------- numerical diagnostics

def _lp(model, objective, extra=()):
    np = pytest.importorskip("numpy")
    opt = pytest.importorskip("scipy.optimize")
    n = len(model.variables)
    rows = [(dict(r.coefficients), r.relation, r.rhs) for r in model.rows]
    rows += [({model.index[k]: a for k, a in t.items()}, rel, rhs)
             for t, rel, rhs in extra]
    ub, bub, eq, beq = [], [], [], []
    for co, rel, rhs in rows:
        v = np.zeros(n)
        for j, a in co.items():
            v[j] = float(a)
        if rel == ">=":
            ub.append(-v), bub.append(-float(rhs))
        else:
            eq.append(v), beq.append(float(rhs))
    res = opt.linprog([float(a) for a in objective], A_ub=np.array(ub), b_ub=bub,
                      A_eq=np.array(eq), b_eq=beq,
                      bounds=[(None, None)] * n, method="highs")
    assert res.status == 0
    return res.fun


@pytest.mark.parametrize("free,m5,m6", [(False, -187, -186), (True, -46, -45)])
def test_numerical_lp_optima_and_case_splits(free, m5, m6):
    """Diagnostic only.  Records what the M6 rows do and do not buy."""
    old, c, _, _ = clayton_hansen_problem(three_free=free, typed=False)
    new, _, _, _ = euler_capacity_problem(three_free=free, typed=False)
    near = lambda a, b: abs(a - b) < 1e-6
    assert near(_lp(old, c), m5) and near(_lp(new, c), m6)
    # The whole gain is on the slice A_E = 1; A_E = 0 already had 4 units.
    assert near(_lp(old, c, [({"ch:AE": 1}, "=", 0)]), m5 + 4)
    assert near(_lp(new, c, [({"ch:AE": 1}, "=", 1)]), m6)
    # Sharper disjunct g >= 4 A_T + J (valid when A_E = 1): no further gain.
    sharp = {"ch:g": 1, "ch:AT": -4, "ch:CHH": -1, "ch:CHfresh": -1,
             "ch:DHfresh": -1}
    assert near(_lp(new, c, [({"ch:AE": 1}, "=", 1), (sharp, ">=", 0)]), m6)
    # Known omega >= 10 does not move the constant (the optimum is a ray).
    assert near(_lp(new, c, [({"ch:w": 1}, ">=", 10)]), m6)
    if not free:
        # CH section 6 (Ochem--Rao casework): -75/37 when e_0 >= 5.
        assert near(_lp(old, c, [({"ch:e": 1}, ">=", 5)]), -75)
        assert near(_lp(new, c, [({"ch:e": 1}, ">=", 5)]), -74)


@pytest.mark.parametrize("free,m6", [(False, -186), (True, -45)])
def test_numerical_typed_rows_do_not_change_default_optimum(free, m6):
    new, c, _, _ = euler_capacity_problem(three_free=free)
    assert abs(_lp(new, c) - m6) < 1e-6
    from dataclasses import replace
    only = replace(new, rows=tuple(r for r in new.rows if r.identifier not in
                                   NEW_ROWS - {CAPACITY_ROW}))
    assert abs(_lp(only, c) - m6) < 1e-6


# -------------------------------------- what the one-unit improvement means

def test_integer_content_of_the_improvement():
    """Omega is odd for an OPN.  The new bound differs from CH only on
    the lattice points lying exactly on the CH line."""
    def on_old_line(scale, slope, const, limit):
        return [(w, (slope * w + const) // scale) for w in range(1, limit)
                if (slope * w + const) % scale == 0
                and ((slope * w + const) // scale) % 2 == 1]

    unc = on_old_line(37, 99, -187, 400)
    free = on_old_line(19, 51, -46, 200)
    assert unc[:4] == [(6, 11), (80, 209), (154, 407), (228, 605)]
    assert free[:4] == [(5, 11), (43, 113), (81, 215), (119, 317)]
    assert all(w % 74 == 6 for w, _ in unc) and all(w % 38 == 5 for w, _ in free)
    # Ochem--Rao: Omega >= 2 omega + 51 already excludes the first ones.
    fresh = lambda pts: [(w, O) for w, O in pts if O >= 2 * w + 51]
    assert fresh(unc)[0] == (154, 407) and fresh(free)[0] == (81, 215)


def test_comparison_with_claimed_capacity_bounds_of_petrosian_2026():
    """Zenodo 10.5281/zenodo.24730894 (unrefereed preprint, 2 Dec 2026)
    claims 28 Omega >= 75 omega - 141 and, 3-free, 29 Omega >= 78 omega - 69.
    Pure arithmetic: IF those hold, they imply the M6 inequalities for
    omega >= 3 (resp. 2), with equality exactly at the M6 compact witness."""
    for w in range(3, 2000):
        assert Fr(75 * w - 141, 28) >= Fr(99 * w - 186, 37)
        assert (Fr(75 * w - 141, 28) == Fr(99 * w - 186, 37)) == (w == 3)
    for w in range(2, 2000):
        assert Fr(78 * w - 69, 29) >= Fr(51 * w - 45, 19)
        assert (Fr(78 * w - 69, 29) == Fr(51 * w - 45, 19)) == (w == 2)
    assert Fr(75 * 3 - 141, 28) == 3 == Fr(78 * 2 - 69, 29)   # (omega, Omega) = (3,3), (2,3)
