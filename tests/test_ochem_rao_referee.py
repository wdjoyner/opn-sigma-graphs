"""Independent referee tests for M4 (Ochem--Rao benchmark).

Everything here is written from the mathematics, not from the author's
tests: it uses its own exact sparse checker, rebuilds the new counting row
from the proof, and never calls the author's multiplier generator except
where a test explicitly checks the *shipped* multipliers.  SciPy is used
only for LP optima and is skipped when unavailable.
"""
from collections import Counter
from fractions import Fraction as Fr
import json
import random
from pathlib import Path

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph.ochem_rao import OR_ROW, ochem_rao_problem
from sigmagraph.relaxation import build_model, edge, layer, mass, residual, x
from sigmagraph.vertex_types import classify

ROOT = Path(__file__).resolve().parents[1]
OPTION_SETS = [
    {}, {"three_free": True}, {"levels": ()}, {"levels": (2, 3, 5)},
    {"nonspecial_fixed": 4, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6, 7)},
    {"modulus": 36, "prime_cuts": (10, 13, 17), "nonspecial_fixed": 6},
    {"three_free": True, "modulus": 60, "prime_cuts": (7, 11)},
]


# ---------------------------------------------------------------- helpers
def check_dual(rows, objective, bound, weights):
    """Own exact checker: sum_i w_i row_i = objective and sum_i w_i rhs_i >= bound."""
    n = len(objective)
    lhs = [Fr(0)] * n
    rhs = Fr(0)
    assert len(rows) == len(weights)
    for (rel, entries, b), w in zip(rows, weights):
        w = Fr(w)
        if rel == ">=" and w < 0:
            return False
        if w:
            for j, a in entries:
                lhs[j] += w * Fr(a)
            rhs += w * Fr(b)
    return lhs == [Fr(c) for c in objective] and rhs >= Fr(bound)


def rows_of(model):
    return [(r.relation, list(r.coefficients), r.rhs) for r in model.rows]


def groups(model):
    """Groups from their definitions in the proof (not from the author's helper)."""
    T = model.types
    E = [t for t in T if t.special]
    D = [t for t in T if t.singleton == 3]
    B = [t for t in T if t.ordinary and t not in D]
    H = [t for t in T if not t.special and t not in D and t not in B]
    R = [t for t in T if t.residue % 3 == 1]
    C = [t for t in B if t.residue % 3 == 1]
    return E, D, B, H, R, C


def my_or_row(model, cB=-2, cE=1, cH=1, cC=1, cy=1):
    """sum_{B,R} y - 2 sum_B x + sum_{E,H,C} x >= 0, built from the proof."""
    E, D, B, H, R, C = groups(model)
    c = Counter()
    for s in B:
        c[model.index[x(s)]] += cB
        for t in R:
            c[model.index[edge(s, t)]] += cy
    for t in E:
        c[model.index[x(t)]] += cE
    for t in H:
        c[model.index[x(t)]] += cH
    for t in C:
        c[model.index[x(t)]] += cC
    return (">=", [(j, Fr(v)) for j, v in c.items() if v], Fr(0))


def affine_objective(model):
    return [Fr(-18) if k.startswith("x:") else Fr(7) if k.startswith("A:") else Fr(0)
            for k in model.variables]


def lp_optimum(rows, objective, n):
    sp = pytest.importorskip("scipy.sparse")
    linprog = pytest.importorskip("scipy.optimize").linprog
    ri, ci, vi, bu, re, ce, ve, be = [], [], [], [], [], [], [], []
    for rel, ent, b in rows:
        if rel == ">=":
            for j, a in ent:
                ri.append(len(bu)); ci.append(j); vi.append(-float(a))
            bu.append(-float(b))
        else:
            for j, a in ent:
                re.append(len(be)); ce.append(j); ve.append(float(a))
            be.append(float(b))
    res = linprog([float(c) for c in objective],
                  A_ub=sp.csr_matrix((vi, (ri, ci)), shape=(len(bu), n)), b_ub=bu,
                  A_eq=sp.csr_matrix((ve, (re, ce)), shape=(len(be), n)), b_eq=be,
                  bounds=(None, None), method="highs")
    return res


def exact_dual(rows, res):
    """Rationalized HiGHS dual, to be validated by check_dual (never trusted)."""
    w, iu, ie = [], 0, 0
    for rel, _, _ in rows:
        if rel == ">=":
            w.append(max(Fr(0), Fr(-res.ineqlin.marginals[iu]).limit_denominator(10**6)))
            iu += 1
        else:
            w.append(Fr(res.eqlin.marginals[ie]).limit_denominator(10**6))
            ie += 1
    return w


def alpha(u):
    n = u * u + u + 1
    return n // 3 if u % 3 == 1 else n


# ---------------------------------------------- 1. the arithmetic lemma
def test_normalized_values_injective_on_primes_to_two_million():
    seen = {}
    for u in primerange(5, 2_000_000):
        a = alpha(u)
        assert a not in seen, (u, seen[a])
        seen[a] = u


def test_cross_residue_equation_has_no_prime_solution():
    """u(u+1)=3s(s+1) <=> (2u+1)^2-3(2s+1)^2=-2: walk the whole Pell family."""
    X, Y = 1, 1
    pairs = []
    for _ in range(400):
        X, Y = 2 * X + 3 * Y, X + 2 * Y
        assert X * X - 3 * Y * Y == -2
        if X % 2 and Y % 2:
            u, s = (X - 1) // 2, (Y - 1) // 2
            assert u * (u + 1) == 3 * s * (s + 1)
            pairs.append((u, 3 * s + 1))
    assert pairs[:3] == [(2, 4), (9, 16), (35, 61)]
    assert not [u for u, v in pairs if u > 3 and isprime(u)]


def test_prime_labels_are_essential_composite_collision():
    """alpha(35)=alpha(61)=1261: injectivity is false on integers, so the new row
    must (and does) carry the 'distinct prime labels' hypothesis."""
    assert alpha(35) == alpha(61) == 1261
    assert not isprime(35) and isprime(61)


def test_every_prime_factor_of_alpha_is_one_mod_three():
    for u in primerange(5, 3000):
        f = factorint(alpha(u))
        assert 3 not in f and all(q % 3 == 1 for q in f) and alpha(u) > 1


def test_row_core_inequality_with_multiplicity():
    """K - 2b + (#E+#H+#C) >= 0 for B-closed prime configurations, including
    prime-power values (counted with multiplicity) and chains alpha(u) in B."""
    rng = random.Random(5)
    primes = list(primerange(5, 3000))
    prime_valued = [u for u in primes if isprime(alpha(u))]
    saw_prime_power = False
    for _ in range(1500):
        k = rng.choice([1, 2, 3, 6, 20, 80])
        B = rng.sample(prime_valued if rng.random() < .5 else primes, k)
        B += [alpha(u) for u in B if isprime(alpha(u)) and rng.random() < .4]
        B = list(dict.fromkeys(B))
        K, Q = 0, set()
        for u in B:
            f = factorint(alpha(u))
            saw_prime_power |= len(f) == 1 and max(f.values()) > 1
            K += sum(f.values())
            Q |= set(f)
        C = [u for u in B if u % 3 == 1]
        assert K - 2 * len(B) + len([q for q in Q if q not in B]) + len(C) >= 0
    assert saw_prime_power          # prime-power values really occur in the sample


# -------------------------------------------- 2. translation into the LP
@pytest.mark.parametrize("opts", OPTION_SETS)
def test_author_row_matches_row_rebuilt_from_the_proof(opts):
    m, *_ = ochem_rao_problem(**opts)
    mine = my_or_row(m)
    theirs = m.row_index[OR_ROW]
    assert dict(mine[1]) == {j: Fr(v) for j, v in theirs.coefficients}
    assert theirs.relation == ">=" and theirs.rhs == 0 and theirs.scope.value == "opn_necessary_condition"
    for needed in ("distinct prime labels", "odd closure"):
        assert needed in theirs.hypotheses


@pytest.mark.parametrize("opts", OPTION_SETS)
def test_groups_partition_the_types_and_have_the_right_exponents(opts):
    m = build_model(**{k: v for k, v in opts.items()})
    E, D, B, H, R, C = groups(m)
    keys = [t.key for t in E + D + B + H]
    assert sorted(keys) == sorted(t.key for t in m.types) and len(set(keys)) == len(keys)
    assert all(t.exponent_min == t.exponent_max == 2 for t in B)
    assert all(t.exponent_min >= 4 and not t.special for t in H)
    assert all(t.special for t in E) and len(D) == (0 if opts.get("three_free") else opts.get("nonspecial_fixed", 2) // 2 + 1)
    assert all(t.admits_label(3) for t in D) if D else True
    # a residue-1 type can only contain primes = 1 (mod 3)
    for t in R:
        assert all(p % 3 == 1 for p in primerange(max(t.prime_min, 5), min(t.prime_stop or 4000, 4000)) if t.admits_label(p))


@pytest.mark.parametrize("opts", OPTION_SETS)
def test_shipped_certificate_under_own_checker(opts):
    m, c, b, w = ochem_rao_problem(**opts)
    rows = rows_of(m)
    ws = [w.get(r.identifier, 0) for r in m.rows]
    assert set(w) <= {r.identifier for r in m.rows}
    assert check_dual(rows, c, -31, ws) and not check_dual(rows, c, -30 if not opts.get("three_free") else -14, ws)
    if opts.get("three_free"):
        assert check_dual(rows, c, -15, ws)          # stronger 3 does-not-divide-N bound


def test_new_row_is_necessary_m3_alone_is_unbounded():
    m = build_model()
    res = lp_optimum(rows_of(m), affine_objective(m), len(m.variables))
    assert res.status == 3                               # unbounded below


# -------------------------------------- 3. exact optimum -29 (and -15)
def _optimum(opts, expected):
    m = build_model(**opts)
    rows = rows_of(m) + [my_or_row(m)]
    obj = affine_objective(m)
    res = lp_optimum(rows, obj, len(m.variables))
    assert res.status == 0 and abs(res.fun - expected) < 1e-7
    w = exact_dual(rows, res)
    assert check_dual(rows, obj, expected, w)            # exact lower bound
    assert not check_dual(rows, obj, Fr(expected) + Fr(1, 100), w)
    return m, rows


def witness(m):
    """Independent restatement of the abstract extremal point."""
    d = classify(m.types, 3, 4, False)
    c = classify(m.types, 7, 2, False)
    b = classify(m.types, 5, 2, False)
    e = classify(m.types, 13, 1, True)
    v = {x(d): 1, mass(d): 4, x(c): 4, mass(c): 8, x(b): 3, mass(b): 6, x(e): 1, mass(e): 1}
    for s, t, n, key in [(c, d, 4, layer(c, 3, d, False)), (c, c, 6, layer(c, 3, c, True)),
                         (b, c, 2, layer(b, 3, c, True)), (b, e, 1, layer(b, 3, e, True)),
                         (e, b, 1, layer(e, 2, b, True)), (d, b, 5, residual(d, b))]:
        v[edge(s, t)] = n
        v[key] = n
    return v


def test_default_optimum_is_exactly_minus_29_with_independent_witness():
    m, rows = _optimum({}, -29)
    vec = [Fr(0)] * len(m.variables)
    for k, val in witness(m).items():
        vec[m.index[k]] = Fr(val)
    for rel, ent, b in rows:                              # own exact row evaluation
        lhs = sum(Fr(a) * vec[j] for j, a in ent)
        assert lhs >= b if rel == ">=" else lhs == b
    obj = affine_objective(m)
    assert sum(a * z for a, z in zip(obj, vec)) == -29
    Om = sum(vec[m.index[k]] for k in m.variables if k.startswith("A:"))
    om = sum(vec[m.index[k]] for k in m.variables if k.startswith("x:"))
    assert (Om, om) == (19, 9)


def test_three_free_optimum_is_exactly_minus_15():
    _optimum({"three_free": True}, -15)


@pytest.mark.parametrize("opts", [{"levels": ()}, {"nonspecial_fixed": 4, "special_fixed": 5},
                                  {"modulus": 24, "prime_cuts": (6, 7)}])
def test_refinements_do_not_beat_minus_29(opts):
    m = build_model(**opts)
    res = lp_optimum(rows_of(m) + [my_or_row(m)], affine_objective(m), len(m.variables))
    assert res.status == 0 and res.fun >= -29 - 1e-7


# ------------------------------------------- 4. phantom mass and mutations
def test_phantom_unit_of_mass_changes_value_by_exactly_plus_seven_and_nothing_else():
    m = build_model()
    v = witness(m)
    e = classify(m.types, 13, 1, True)
    h = classify(m.types, 5, 4, False)
    v.update({mass(h): 1, edge(e, h): 1, layer(e, 2, h, True): 1})
    vec = [Fr(0)] * len(m.variables)
    for k, val in v.items():
        vec[m.index[k]] = Fr(val)
    rows = rows_of(m) + [my_or_row(m)]
    for rel, ent, b in rows:
        lhs = sum(Fr(a) * vec[j] for j, a in ent)
        assert lhs >= b if rel == ">=" else lhs == b
    assert vec[m.index[x(h)]] == 0 and vec[m.index[mass(h)]] == 1       # phantom sink
    assert sum(a * z for a, z in zip(affine_objective(m), vec)) == -22  # still >= -29


@pytest.mark.parametrize("mutation,status,value", [
    ({"cB": -1}, 3, None),            # weaker row -> unbounded
    ({"cB": -3}, 0, "above"),         # stronger row -> optimum rises (row would be unsound)
    ({"cE": 0}, 0, -27.0),            # the '+1' for the Euler prime matters
    ({"cC": 0}, 0, -25.0),            # the C count matters
    ({"cy": 2}, 3, None),
])
def test_row_coefficients_are_sensitive(mutation, status, value):
    m = build_model()
    res = lp_optimum(rows_of(m) + [my_or_row(m, **mutation)], affine_objective(m), len(m.variables))
    assert res.status == status
    if status == 0 and value == "above":
        assert res.fun > -29 + 1
    elif status == 0:
        assert abs(res.fun - value) < 1e-7


def test_committed_certificate_under_own_checker_and_scopes():
    rec = json.loads((ROOT / "notes" / "ochem-rao-certificate.json").read_text())
    rows = [(r["relation"], [(j, Fr(a)) for j, a in r["coefficients"]], Fr(r["rhs"])) for r in rec["rows"]]
    w = [Fr(rec["multipliers"][r["identifier"]]) for r in rec["rows"]]
    assert check_dual(rows, [Fr(c) for c in rec["objective"]], -31, w)
    assert not check_dual(rows, [Fr(c) for c in rec["objective"]], -30, w)
    assert len(rec["variables"]) == len(rec["objective"]) == 888
    opn = [r["identifier"] for r in rec["rows"] if r["scope"] == "opn_necessary_condition"]
    assert OR_ROW in opn
    assert all(r["scope"] in ("opn_necessary_condition", "general_integer_identity") for r in rec["rows"])
    assert all(r["relation"] == "=" for r, wt in zip(rec["rows"], w) if wt < 0)
