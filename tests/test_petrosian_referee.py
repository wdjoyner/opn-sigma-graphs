"""Independent referee tests for M6.1 (Petrosian's combined capacity K+).

Source checked against: M. Petrosian, "A capacity refinement of the
Clayton and Hansen bounds for odd perfect numbers", 2 December 2026
(Zenodo, DOI 10.5281/zenodo.24730894), Sections 2-4, 6, 7, 10, 15, 16.

Nothing here calls LPModel.verify, LPModel.violations, the recession
helper of tests/test_petrosian.py or the sparse certificate verifier,
except where the safeguard itself is the object under test.  Rows are
expanded and points are evaluated with plain Fraction arithmetic.
Numerical LP solves are diagnostics only and are skipped without SciPy.
"""
from dataclasses import replace
from fractions import Fraction as Fr
from math import isqrt
import json
from pathlib import Path

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph.clayton_hansen import clayton_hansen_problem
from sigmagraph.euler_capacity import count_witness, euler_capacity_problem
from sigmagraph.petrosian import (
    COMBINED_ROW, CONDITIONAL_ROW, RESIDUE_ROW, certificate_record,
    conditional_problem, count_direction, petrosian_problem, typed_point)
from sigmagraph.relaxation import Scope, mass

ROOT = Path(__file__).resolve().parents[1]
OPTIONS = [{}, {"levels": ()},
           {"nonspecial_fixed": 6, "special_fixed": 5},
           {"modulus": 24, "prime_cuts": (6, 7)}]
FLAGS = [(f, r) for f in (False, True) for r in (False, True)]


# ---------------------------------------------------------------- helpers

def ch(**kw):
    return {"ch:" + k: Fr(v) for k, v in kw.items()}


def expand(model, weights, *, skip=()):
    """Weighted row sum over the rationals; inequality weights must be > 0."""
    assert set(weights) <= {r.identifier for r in model.rows}
    lhs, rhs = {}, Fr(0)
    for row in model.rows:
        w = Fr(weights.get(row.identifier, 0))
        if not w or row.identifier.startswith(skip or "\0"):
            continue
        assert row.relation == "=" or w > 0, row.identifier
        for j, a in row.coefficients:
            k = model.variables[j]
            lhs[k] = lhs.get(k, 0) + w * Fr(a)
        rhs += w * Fr(row.rhs)
    return {k: v for k, v in lhs.items() if v}, rhs


def sparse(model, vector):
    return {k: Fr(a) for k, a in zip(model.variables, vector) if a}


def row_values(model, values):
    assert set(values) <= set(model.variables), set(values) - set(model.variables)
    point = [Fr(values.get(k, 0)) for k in model.variables]
    return {r.identifier: (sum(Fr(a) * point[j] for j, a in r.coefficients), r)
            for r in model.rows}


def infeasible(model, values, *, homogeneous=False):
    bad = []
    for name, (s, row) in row_values(model, values).items():
        rhs = 0 if homogeneous else row.rhs
        if (s != rhs) if row.relation == "=" else (s < rhs):
            bad.append(name)
    return bad


def support(model, identifier):
    return {model.variables[j]: Fr(a)
            for j, a in model.row_index[identifier].coefficients}


# Manuscript, inequality (K+), in repository names (>= form, rhs 0):
#   2 xS + 4 xT + x0 + s2 + A + B + D + E + F + G <= 2(s21+s31+s41) + g4 + e0
# with (A,B,D,E,F,G) = (CSS,CHH,CSfresh,CHfresh,DSfresh,DHfresh).
K_PLUS = ch(B1=2, C1=2, D1=2, g=1, e=1, AS=-2, AT=-4, AE=-1, B=-1, CSS=-1,
            CHH=-1, CSfresh=-1, CHfresh=-1, DSfresh=-1, DHfresh=-1)
# Manuscript, Table 3, rows (5.1)..(5.19), then K+, then (5.21).
TABLE3 = {False: ((28, 75, 21, 21, 19, 15, 19, 19, 4, 1, 1, 1, 3, 28, 6, 3, 6, 1, 0), 1, 0),
          True: ((29, 78, 21, 21, 20, 12, 20, 20, 8, 0, 0, 2, 6, 34, 6, 6, 0, 2, 0), 2, 5)}
# Manuscript, Section 6: the two displayed weighted sums (>= form).
REMAINDER = {
    False: (ch(O=28, w=-75, D1=-2, D2=-5, CSS=-1, CSfresh=-1, DSfresh=-1), -141),
    True: (ch(O=29, w=-78, B1=-2, D1=-6, D2=-4, CSS=-4, CHH=-2, CSfresh=-4,
              CHfresh=-2, DSfresh=-2), -69)}


# ------------------------------------------------ 1. the row K+ and its proof

@pytest.mark.parametrize("free,retain", FLAGS)
def test_kplus_is_the_manuscript_row(free, retain):
    m, _, _, _ = petrosian_problem(three_free=free, typed=False, retain_m6=retain)
    row = m.row_index[COMBINED_ROW]
    assert support(m, COMBINED_ROW) == K_PLUS
    assert (row.relation, row.rhs, row.scope) == (">=", 0, Scope.OPN)
    # K+ = (5.18) + (5.19) - x0 - s2: reserving x0 and counting s2 are
    # the only two changes to the sum of the two Clayton--Hansen rows.
    total = dict(K_PLUS)
    for name in ("ch:5.18", "ch:5.19"):
        for k, a in support(m, name).items():
            total[k] = total.get(k, 0) - a
    assert {k: v for k, v in total.items() if v} == ch(AE=-1, B=-1)


def test_largest_factor_of_two_and_three_factor_sources_is_outside_potential_image():
    """Regression for the two facts K+ needs (CH Lemmas 3.4 and 4.5).

    Potential image = primes b^2+b+1 with b prime > 3 (a superset of
    the actual Q1).  Uses the discriminant test 4q-3 = (2b+1)^2."""
    def potential_image(q):
        r = isqrt(4 * q - 3)
        return r * r == 4 * q - 3 and (r - 1) // 2 > 3 and isprime((r - 1) // 2)

    assert potential_image(31) and potential_image(307) and not potential_image(283)
    seen = {2: 0, 3: 0}
    for p in primerange(5, 60000):
        f = factorint(p * p + p + 1)
        n = sum(f.values())
        if n == 2:                                   # S_2: both residues
            assert len(f) == 2 and max(f) != 3       # distinct, largest is not 3
            assert max(f) % 3 == 1 and not potential_image(max(f))
            seen[2] += 1
        if n == 3 and p % 3 == 1:                    # S_{3,1}: 3 * q * r
            assert f.pop(3) == 1 and not potential_image(max(f))
            seen[3] += 1
    assert seen[2] > 1500 and seen[3] > 500


@pytest.mark.parametrize("free,retain", FLAGS)
@pytest.mark.parametrize("options", OPTIONS)
def test_typed_rows_added_and_residue_one_restriction(free, retain, options):
    base = euler_capacity_problem if retain else clayton_hansen_problem
    old, _, _, _ = base(three_free=free, **options)
    m, _, _, _ = petrosian_problem(three_free=free, retain_m6=retain, **options)
    assert m.variables == old.variables and m.rows[:len(old.rows)] == old.rows
    assert [r.identifier for r in m.rows[len(old.rows):]] == [COMBINED_ROW, RESIDUE_ROW]
    assert support(m, COMBINED_ROW) == K_PLUS
    res = support(m, RESIDUE_ROW)
    by_mass = {mass(t): t for t in m.types}
    masses = {k for k in res if k in by_mass}
    # Same demand and S-capacity as K+; g + e replaced by typed masses.
    assert {k: v for k, v in res.items() if k not in masses} == {
        k: v for k, v in K_PLUS.items() if k not in ("ch:g", "ch:e")}
    expected = {mass(t) for t in m.types if t.residue % 3 == 1
                and (t.special or (not t.ordinary and t.singleton != 3))}
    assert masses == expected and all(res[k] == 1 for k in masses)
    assert all(r.scope == Scope.OPN for r in m.rows[len(old.rows):])


# ------------------------------------------------------ 2. exact certificates

@pytest.mark.parametrize("free,retain", FLAGS)
@pytest.mark.parametrize("typed,options", [(False, {})] + [(True, o) for o in OPTIONS])
def test_table3_duals_by_independent_expansion(free, retain, typed, options):
    m, c, b, w = petrosian_problem(three_free=free, typed=typed, retain_m6=retain,
                                   **options)
    coeff, kplus, f0 = TABLE3[free]
    for i, a in enumerate(coeff, 1):
        assert w.get(f"ch:5.{i}", 0) == a
    assert w[COMBINED_ROW] == kplus and abs(w.get("ch:5.21", 0)) == f0
    assert not {RESIDUE_ROW, "m6:euler-image-capacity"} & set(w)
    assert b == REMAINDER[free][1]

    lhs, rhs = expand(m, w)
    assert lhs == sparse(m, c) and rhs == b                  # no rounding
    if not typed:
        # The source rows alone give exactly the displayed weighted sum.
        lhs, rhs = expand(m, w, skip=("nn:",))
        assert (lhs, rhs) == REMAINDER[free]
        assert sparse(m, c) == {k: v for k, v in REMAINDER[free][0].items()
                                if k in ("ch:O", "ch:w")}
    # Certificate is not slack in K+.
    for bad in ({**w, COMBINED_ROW: 0}, {**w, COMBINED_ROW: kplus + 1}):
        lhs, rhs = expand(m, {k: v for k, v in bad.items() if v})
        assert lhs != sparse(m, c)


@pytest.mark.parametrize("mode,free", [("unconditional", False), ("three-free", True)])
def test_committed_json_by_independent_arithmetic(mode, free):
    j = json.loads((ROOT / "notes" / f"petrosian-{mode}-certificate.json").read_text("utf-8"))
    assert j["solver"] == "none"
    assert all(r["scope"] != Scope.CONJECTURAL.value for r in j["rows"])
    ids = [r["identifier"] for r in j["rows"]]
    assert CONDITIONAL_ROW not in ids and COMBINED_ROW in ids
    assert len(ids) == len(set(ids)) and set(j["multipliers"]) <= set(ids)
    lhs, rhs = {}, Fr(0)
    for r in j["rows"]:
        w = Fr(j["multipliers"].get(r["identifier"], "0"))
        assert r["relation"] == "=" or w >= 0
        for col, a in r["coefficients"]:
            k = j["variables"][col]
            lhs[k] = lhs.get(k, 0) + w * Fr(a)
        rhs += w * Fr(r["rhs"])
    obj = {k: Fr(a) for k, a in zip(j["variables"], j["objective"]) if Fr(a)}
    assert {k: v for k, v in lhs.items() if v} == obj
    assert obj == {k: v for k, v in REMAINDER[free][0].items() if k in ("ch:O", "ch:w")}
    assert rhs == Fr(j["bound"]) == REMAINDER[free][1]


# ------------------------------------- 3, 4. extremal families and M6 rows

@pytest.mark.parametrize("free,retain", FLAGS)
def test_compact_ray_and_base_point(free, retain):
    m, c, b, _ = petrosian_problem(three_free=free, typed=False, retain_m6=retain)
    p = {k: Fr(v) for k, v in count_witness(three_free=free).items()}
    d = count_direction(three_free=free)
    assert not infeasible(m, p) and not infeasible(m, d, homogeneous=True)
    assert all(v >= 0 for v in d.values())
    obj = sparse(m, c)
    assert sum(obj[k] * p.get(k, 0) for k in obj) == b
    assert sum(obj[k] * d.get(k, 0) for k in obj) == 0
    slope = Fr(78, 29) if free else Fr(75, 28)
    assert d["ch:w"] == 1 and d["ch:O"] == slope
    # Manuscript Section 7: s32 = G = 9 omega / 28 (or / 29), F = 0.
    n = 29 if free else 28
    assert d["ch:C2"] == d["ch:DHfresh"] == Fr(9, n) and "ch:DSfresh" not in d
    # Whole half-line: the relaxation's value function equals the affine
    # bound for every real omega >= omega(base point), with or without M6.
    for u in (Fr(1, 7), 1, 10, 997):
        q = {k: p.get(k, 0) + u * d.get(k, 0) for k in set(p) | set(d)}
        assert not infeasible(m, q)
        assert q["ch:O"] == slope * q["ch:w"] + Fr(b, n)
    if retain:
        s, _ = row_values(m, d)["m6:euler-image-capacity"]
        s19, _ = row_values(m, d)["ch:5.19"]
        assert s == s19 >= 0                    # A_E = 0 along the direction


@pytest.mark.parametrize("free,retain", FLAGS)
def test_default_typed_family(free, retain):
    m, c, b, w = petrosian_problem(three_free=free, retain_m6=retain)
    obj = sparse(m, c)
    pts = [typed_point(m, k) for k in (1, 2, 3)]
    by_x = {"x:" + t.key: t for t in m.types}
    for k, v in zip((1, 2, 3), pts):
        assert not infeasible(m, v)
        assert all(Fr(z).denominator == 1 and z >= 0 for z in v.values())
        assert sum(obj[n] * Fr(v.get(n, 0)) for n in obj) == b
        assert (v["ch:w"], v["ch:O"]) == ((2 + 29 * k, 3 + 78 * k) if free
                                          else (3 + 56 * k, 3 + 150 * k))
        # No exponent mass on a type with zero count.
        for t in m.types:
            if v.get(mass(t), 0):
                assert v.get("x:" + t.key, 0) > 0, t.key
        assert set(k2 for k2 in v if k2 in by_x) <= set(by_x)
        # Complementary slackness with the committed dual.
        vals = row_values(m, v)
        for name, a in w.items():
            s, row = vals[name]
            if row.relation == ">=" and a:
                assert s == row.rhs, name
    keys = set().union(*pts)
    d1 = {k: Fr(pts[1].get(k, 0)) - Fr(pts[0].get(k, 0)) for k in keys}
    d2 = {k: Fr(pts[2].get(k, 0)) - Fr(pts[1].get(k, 0)) for k in keys}
    assert d1 == d2 and not infeasible(m, d1, homogeneous=True)
    assert d1["ch:O"] / d1["ch:w"] == (Fr(78, 29) if free else Fr(75, 28))


@pytest.mark.parametrize("free", [False, True])
def test_earlier_certificates_survive_on_the_extended_model(free):
    m, _, _, _ = petrosian_problem(three_free=free)
    for problem in (clayton_hansen_problem, euler_capacity_problem):
        _, c, b, w = problem(three_free=free)
        lhs, rhs = expand(m, w)
        assert lhs == sparse(m, c) and rhs == b


# ------------------------------------------ 5. parametric conditional model

GRID = [Fr(1, 1000), Fr(1, 4), Fr(1, 2), Fr(1), Fr(7, 5), Fr(199, 100), Fr(2)]


def affine(points):
    """Return (value at 0, value at 2) of the affine map through the first
    two samples, after checking that every further sample lies on it."""
    (l0, v0), (l1, v1) = points[:2]
    slope = (v1 - v0) / (l1 - l0)
    f = lambda l: v0 + slope * (l - l0)
    assert all(f(l) == v for l, v in points)
    return f(Fr(0)), f(Fr(2))


@pytest.mark.parametrize("free,retain", FLAGS)
def test_conditional_duals_on_the_whole_interval(free, retain):
    scale = (lambda l: 29 + 2 * l) if free else (lambda l: 28 + 10 * l)
    slope = (lambda l: 78 + 6 * l) if free else (lambda l: 75 + 27 * l)
    const = (lambda l: -69 - 6 * l) if free else (lambda l: -141 - 51 * l)
    samples, per_l = {}, []
    for l in GRID:
        m, c, b, w = conditional_problem(l, three_free=free, retain_m6=retain)
        row = m.row_index[CONDITIONAL_ROW]
        assert row.scope == Scope.CONJECTURAL and row.relation == ">=" and row.rhs == 0
        want = {k: v for k, v in K_PLUS.items()
                if k not in ("ch:DSfresh", "ch:DHfresh")}
        want["ch:C2"] = -(1 + l)
        assert support(m, CONDITIONAL_ROW) == want
        lhs, rhs = expand(m, w)                    # exact identity at this l
        assert lhs == sparse(m, c) == {"ch:O": scale(l), "ch:w": -slope(l)}
        assert rhs == b == const(l)
        assert w[CONDITIONAL_ROW] == (2 if free else 1) and COMBINED_ROW not in w
        per_l.append((l, w))
    for k in set().union(*(w for _, w in per_l)):   # a vanishing weight is 0
        samples[k] = [(l, Fr(w.get(k, 0))) for l, w in per_l]
    # Every multiplier is affine in lambda and has the right sign at both
    # ends, hence on all of (0, 2]; the identity above is then polynomial
    # of degree <= 2 in lambda and holds at seven points, hence everywhere.
    m, _, _, _ = conditional_problem(Fr(1), three_free=free, retain_m6=retain)
    for k, pts in samples.items():
        at0, at2 = affine(pts)
        if m.row_index[k].relation == ">=":
            assert at0 >= 0 and at2 >= 0, k


@pytest.mark.parametrize("free,retain", FLAGS)
def test_conditional_rays_on_the_whole_interval(free, retain):
    wl = (lambda l: 29 + 2 * l) if free else (lambda l: 28 + 10 * l)
    samples, coords = {}, {}
    for l in GRID:
        m, c, b, _ = conditional_problem(l, three_free=free, retain_m6=retain)
        d = count_direction(three_free=free, lam=l)
        assert d["ch:w"] == 1
        d = {k: v * wl(l) for k, v in d.items()}  # unnormalized: affine in l
        for k, v in d.items():
            coords.setdefault(k, []).append((l, v))
        for name, (s, row) in row_values(m, d).items():
            samples.setdefault(name, []).append((l, s))
        obj = sparse(m, c)
        assert sum(obj[k] * d.get(k, 0) for k in obj) == 0
        p = {k: Fr(v) for k, v in count_witness(three_free=free).items()}
        assert not infeasible(m, p)
        assert sum(obj[k] * p.get(k, 0) for k in obj) == b
        assert row_values(m, p)[CONDITIONAL_ROW][0] == 0
    for k, pts in coords.items():
        assert len(pts) == len(GRID) and min(affine(pts)) >= 0, k
    m, _, _, _ = conditional_problem(Fr(1), three_free=free, retain_m6=retain)
    ends = {}
    for name, pts in samples.items():
        at0, at2 = ends[name] = affine(pts)
        if m.row_index[name].relation == "=":
            assert at0 == at2 == 0, name
        else:
            assert at0 >= 0 and at2 >= 0, name
    # Slacks stated in design report section 4 (unnormalized direction).
    assert ends[CONDITIONAL_ROW] == (0, 0)
    if free:
        assert ends["ch:5.17"] == (Fr(3, 2), Fr(9, 2))       # (3 + 3 l) / 2
        assert ends["ch:5.19"] == (3, 27)                    # 3 + 12 l
        assert ends[COMBINED_ROW] == (0, 18)                 # 9 l
    else:
        assert ends["ch:5.19"] == (3, 21)                    # 3 + 9 l
        assert ends[COMBINED_ROW] == (0, 12)                 # 6 l
    tight = {n for n, e in ends.items() if n.startswith("ch:5.") and e == (0, 0)}
    loose = {"ch:5.19"} | ({"ch:5.17"} if free else set())
    everything = {f"ch:5.{i}" for i in range(1, 20)} | ({"ch:5.21"} if free else set())
    assert tight == everything - loose        # report: zero on every other CH row


def test_conditional_formulas_match_manuscript_table7():
    alpha = lambda l: (78 + 6 * l) / (29 + 2 * l)
    assert [alpha(Fr(l)) for l in ("0", "1/4", "1/2", "1", "2")] == [
        Fr(78, 29), Fr(159, 59), Fr(27, 10), Fr(84, 31), Fr(30, 11)]
    assert [1 + alpha(Fr(l)) / 2 for l in ("0", "1/4", "1/2", "1", "2")] == [
        Fr(68, 29), Fr(277, 118), Fr(47, 20), Fr(73, 31), Fr(26, 11)]
    assert -(69 + 6 * Fr(2)) / (29 + 2 * Fr(2)) == Fr(-27, 11)
    for free in (False, True):
        _, c, b, _ = petrosian_problem(three_free=free, typed=False)
        m, c2, b2, _ = conditional_problem(Fr(0), three_free=free)
        assert (tuple(c), b) == (tuple(c2), b2) and CONDITIONAL_ROW not in m.row_index


def test_lambda_zero_row_follows_from_kplus_and_ch512():
    m, _, _, _ = conditional_problem(Fr(1), typed=False)
    lhs = dict(K_PLUS)
    for k, a in support(m, "ch:5.12").items():      # DSfresh + DHfresh - C2 >= 0
        lhs[k] = lhs.get(k, 0) + a
    want = {k: v for k, v in support(m, CONDITIONAL_ROW).items()}
    want["ch:C2"] = Fr(-1)                           # the row at lambda = 0
    assert {k: v for k, v in lhs.items() if v} == want


@pytest.mark.parametrize("retain", [False, True])
def test_three_free_plateau_direction_of_manuscript_section15(retain):
    # omega = 11, Omega = 30, s = 7, t = xT = s1 = 4, g4 = 16, s4 = s42 = 3.
    d = ch(w=11, O=30, S=7, T=4, A=4, AT=4, g=16, D=3, D2=3)
    m, c, _, _ = conditional_problem(Fr(2), three_free=True, retain_m6=retain)
    assert not infeasible(m, d, homogeneous=True)
    assert "ch:C2" not in d                        # survives any coefficient on C2
    obj = sparse(m, c)
    assert sum(obj[k] * d.get(k, 0) for k in obj) == 0
    assert Fr(30, 11) == (78 + 12) / Fr(29 + 4)
    # It is not a recession direction of slope 30/11 "for free": the same
    # direction has slope above 78/29, so it does not affect lambda = 0.
    assert Fr(30, 11) > Fr(78, 29)


# ----------------------------------------------------------- 6. safeguards

@pytest.mark.parametrize("free", [False, True])
@pytest.mark.parametrize("typed", [False, True])
def test_conjectural_row_cannot_enter_an_unconditional_certificate(free, typed):
    l = Fr(3, 7)
    m, c, b, w = conditional_problem(l, three_free=free, typed=typed)
    assert [r.identifier for r in m.rows if r.scope == Scope.CONJECTURAL] == [CONDITIONAL_ROW]
    hyp = m.row_index[CONDITIONAL_ROW].hypotheses
    assert any("unproved" in h for h in hyp)
    with pytest.raises(ValueError, match="conjectural"):
        m.verify(c, b, w)
    with pytest.raises(ValueError, match="conjectural"):
        m.certificate_record(c, b, w)
    assert m.verify(c, b, w, allow_conjectural=True)
    # The conditional target is NOT a consequence of the proved rows.
    assert not m.verify(c, b, {k: v for k, v in w.items() if k != CONDITIONAL_ROW})
    # The unconditional model and exporter never contain the row.
    for retain in (False, True):
        u, uc, ub, uw = petrosian_problem(three_free=free, typed=typed, retain_m6=retain)
        assert all(r.scope == Scope.OPN or r.scope != Scope.CONJECTURAL for r in u.rows)
        assert CONDITIONAL_ROW not in u.row_index and CONDITIONAL_ROW not in uw
    rec = certificate_record(three_free=free, typed=typed)
    assert all(r["scope"] != Scope.CONJECTURAL.value for r in rec["rows"])
    # An unconditional proof checked inside the conditional model is fine,
    # and the exported record then flags the unused row's scope.
    _, uc, ub, uw = petrosian_problem(three_free=free, typed=typed)
    rec = m.certificate_record(uc, ub, uw)
    flagged = [r for r in rec["rows"] if r["scope"] == Scope.CONJECTURAL.value]
    assert [r["identifier"] for r in flagged] == [CONDITIONAL_ROW]
    assert CONDITIONAL_ROW not in rec["multipliers"]


@pytest.mark.parametrize("bad", [-Fr(1, 100), Fr(201, 100), 3, 0.25, True, "x"])
def test_conditional_parameter_validation(bad):
    with pytest.raises((ValueError, TypeError)):
        conditional_problem(bad)
    if not isinstance(bad, str):
        with pytest.raises((ValueError, TypeError)):
            count_direction(lam=bad)


# -------------------------------------------- 7. arithmetic of the manuscript

def test_manuscript_arithmetic_examples_recomputed():
    F3 = lambda r: r * r + r + 1
    assert factorint(F3(521)) == {31: 2, 283: 1} and F3(5) == 31
    assert factorint(F3(119747)) == {31: 1, 307: 1, 1506721: 1} and F3(17) == 307
    assert all(map(isprime, (5, 17, 521, 119747, 31, 307, 283, 1506721)))
    assert 31 % 4 == 3 and 16963 % 4 == 3            # non-special targets
    shared = {120587: (73, 11743), 269561: (787, 5443), 324143: (1873, 3307),
              473117: (1093, 12073), 833033: (4801, 8521)}
    for r, (a, b) in shared.items():
        assert isprime(r) and r % 3 == 2 and F3(r) == a * b * 16963
        assert isprime(a) and isprime(b) and isprime(16963) and max(a, b) < 16963
    phi5 = lambda r: r**4 + r**3 + r**2 + r + 1
    f1, f2 = (11, 41, 131, 151, 119981, 363731), (5, 2221, 17881, 54251, 363731)
    for r, fs in ((24979, f1), (44491, f2)):
        prod = 1
        for q in fs:
            assert isprime(q)
            prod *= q
        assert isprime(r) and prod == phi5(r) and max(fs) == 363731
        assert all(q == 5 or q % 5 == 1 for q in fs)


def test_manuscript_table4_bounded_scan_reproduced():
    """Section 10.3: r <= 200000, r = 2 mod 3, Omega(r^2+r+1) = 3."""
    def unit(q):
        s = isqrt(4 * q - 3)
        a = (s - 1) // 2
        return s * s == 4 * q - 3 and a >= 5 and a % 2 == 1 and isprime(a)

    hist, two = {0: 0, 1: 0, 2: 0, 3: 0}, []
    for r in primerange(5, 200001):
        if r % 3 != 2:
            continue
        f = factorint(r * r + r + 1)
        if sum(f.values()) != 3:
            continue
        u = sum(e for q, e in f.items() if unit(q))
        hist[u] += 1
        if u == 2:
            two.append(r)
    assert hist == {0: 2633, 1: 221, 2: 4, 3: 0}
    assert two == [521, 67709, 119747, 127373]


# ------------------------------------------------- numerical LP diagnostics

def _lp(model, objective, extra=()):
    np = pytest.importorskip("numpy")
    opt = pytest.importorskip("scipy.optimize")
    sp = pytest.importorskip("scipy.sparse")
    n = len(model.variables)
    rows = [(dict(r.coefficients), r.relation, r.rhs) for r in model.rows]
    rows += [({model.index[k]: a for k, a in t.items()}, rel, rhs)
             for t, rel, rhs in extra]
    def build(sel):
        data, ri, ci, rhs = [], [], [], []
        for co, rel, b in sel:
            sign = -1.0 if rel == ">=" else 1.0
            for j, a in co.items():
                data.append(sign * float(a)), ri.append(len(rhs)), ci.append(j)
            rhs.append(sign * float(b))
        return sp.csr_matrix((data, (ri, ci)), shape=(len(rhs), n)), rhs
    aub, bub = build([r for r in rows if r[1] == ">="])
    aeq, beq = build([r for r in rows if r[1] == "="])
    return opt.linprog([float(a) for a in objective], A_ub=aub, b_ub=bub,
                       A_eq=aeq, b_eq=beq, bounds=[(None, None)] * n,
                       method="highs")


@pytest.mark.parametrize("free,retain", FLAGS)
def test_numerical_compact_optimum_and_slope_are_sharp(free, retain):
    m, c, b, _ = petrosian_problem(three_free=free, typed=False, retain_m6=retain)
    res = _lp(m, c)
    assert res.status == 0 and abs(res.fun - b) < 1e-6
    steeper = list(map(float, c))
    steeper[m.index["ch:w"]] -= 1e-3              # any larger slope is unbounded
    assert _lp(m, steeper).status == 3
    # Known omega >= 10 (or 12) does not move the intercept.
    res = _lp(m, c, [({"ch:w": 1}, ">=", 12 if free else 10)])
    assert abs(res.fun - b) < 1e-6


@pytest.mark.parametrize("free", [False, True])
def test_numerical_default_typed_optimum_unchanged_by_m6_and_residue_rows(free):
    m, c, b, _ = petrosian_problem(three_free=free)
    assert abs(_lp(m, c).fun - b) < 1e-5
    bare = replace(m, rows=tuple(
        r for r in m.rows if r.identifier != RESIDUE_ROW
        and not r.identifier.startswith("m6:")))
    assert abs(_lp(bare, c).fun - b) < 1e-5


# ------------------------------- relation between the M6 row and CH + K+

M6_ROW = "m6:euler-image-capacity"


def test_m6_row_is_an_exact_consequence_of_kplus_when_three_free():
    # With f = 0, (5.14) kills B1 = C1 = D1, so the S-capacity in K+ vanishes.
    m, _, _, _ = petrosian_problem(three_free=True, typed=False)
    w = {COMBINED_ROW: 1, "ch:5.14": 2, "ch:5.21": -2, "nn:ch:B": 1,
         "nn:ch:AS": 2, "nn:ch:CSS": 1, "nn:ch:CSfresh": 1, "nn:ch:DSfresh": 1}
    lhs, rhs = expand(m, w)
    assert lhs == support(m, M6_ROW) and rhs == 0 == m.row_index[M6_ROW].rhs


def test_numerical_m6_row_is_not_implied_in_general_but_is_inert():
    m, c, b, _ = petrosian_problem(typed=False, retain_m6=False)
    m6, _, _, _ = petrosian_problem(typed=False, retain_m6=True)
    row = [0.0] * len(m.variables)
    for j, a in m6.row_index[M6_ROW].coefficients:
        row[j] = float(a)
    res = _lp(m, row)
    assert res.status == 0 and abs(res.fun + 1) < 1e-6    # violated by one unit
    assert abs(_lp(m, c).fun - _lp(m6, c).fun) < 1e-6     # same optimum anyway
