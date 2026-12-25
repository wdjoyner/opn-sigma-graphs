"""M3 regression tests; LP feasibility is never an OPN existence test."""
from dataclasses import replace
from fractions import Fraction
import json

import pytest
from sympy import primerange

from sigmagraph import CyclotomicBlowup
from sigmagraph.certificates import verify_certificate
from sigmagraph.vertex_types import (partition, classify, edge_exclusion_reason,
                              require_edge_exclusion, primitive_exclusion)
from sigmagraph.relaxation import (ConstraintRow, Scope, build_model, toy_problem,
                                   toy_multipliers, toy_ratio_problem, x, mass, edge, layer, residual)


def pick(model, *, special=False, ordinary=False, residue=1, prime_min=5):
    return next(t for t in model.types if t.special == special and
                t.ordinary == ordinary and t.residue == residue and
                t.prime_min == prime_min)


def add_flow(point, s, t, d, amount):
    point[edge(s, t)] = amount
    point[layer(s, d, t, True)] = amount


def abstract_point(model, *, phantom=None):
    q = pick(model, ordinary=True, residue=5)
    p = pick(model, special=True, residue=1)
    v = {x(q): 1, mass(q): 2, x(p): 1, mass(p): 1}
    add_flow(v, q, p, 3, 1)
    add_flow(v, p, q, 2, 2)
    if phantom is not None:
        v[mass(phantom)] = 1
        add_flow(v, q, phantom, 3, 1)
    return v


def test_covering_partition():
    T = partition(modulus=60, nonspecial_fixed=8, special_fixed=9,
                  prime_cuts=(6, 10, 100))
    for p in primerange(3, 200):
        for a in (2, 4, 6, 8, 10, 1000000000):
            t = classify(T, p, a, False)
            assert t.matches(p, a, False)
            assert t.exponent_max == (a if a <= 8 else None)
        if p % 4 == 1:
            for a in (1, 5, 9, 13, 1000000001):
                assert classify(T, p, a, True).special
    # 5 divides the refined modulus, but is still covered.
    assert classify(T, 5, 2, False).singleton == 5
    assert classify(T, 3, 2, False).singleton == 3
    with pytest.raises(ValueError):
        classify(partition(three_free=True), 3, 2, False)
    with pytest.raises(ValueError):
        classify(T, 7, 1, True)
    with pytest.raises(ValueError):
        classify(T, 5, 3, False)
    with pytest.raises(ValueError):
        partition(modulus=6)
    with pytest.raises(ValueError):
        partition(prime_cuts=(10, 8))
    with pytest.raises(ValueError):
        partition(nonspecial_fixed=3)


def test_dimensions_exactness_and_provenance():
    m = build_model(three_free=True)
    n = len(m.types)
    assert len(m.variables) == 2*n + n*n*(2 + 2*len(m.levels))
    assert set(m.index.values()) == set(range(len(m.variables)))
    assert len(m.row_index) == len(m.rows)
    assert set(r.scope for r in m.rows) == {Scope.IDENTITY, Scope.OPN}
    assert all(r.lemma and r.justification and r.hypotheses for r in m.rows)
    assert all(r.dimension == len(m.variables) for r in m.rows)
    assert all(isinstance(c, Fraction) for r in m.rows for _, c in r.coefficients)
    assert all(isinstance(r.rhs, Fraction) for r in m.rows)
    r = ConstraintRow("r", "lemma", Scope.IDENTITY, ("hypothesis",), "proof",
                      2, ((1, "2/3"), (0, -1)), ">=", "1/7")
    assert r.dense() == (Fraction(-1), Fraction(2, 3))
    assert r.rhs == Fraction(1, 7)
    for bad in (0.25, True):
        with pytest.raises(TypeError):
            replace(r, coefficients=((0, bad),))
        with pytest.raises(TypeError):
            replace(r, rhs=bad)
        with pytest.raises(TypeError):
            m.vector({m.variables[0]: bad})
        with pytest.raises(TypeError):
            m.affine_objective(bad)
    with pytest.raises(ValueError):
        replace(r, coefficients=((2, 1),))
    with pytest.raises(ValueError):
        replace(r, coefficients=((0, 1), (0, 2)))
    with pytest.raises(ValueError):
        replace(m, rows=m.rows + (m.rows[0],))
    with pytest.raises(ValueError):
        replace(m, rows=(r,))
    with pytest.raises(ValueError):
        m.vector((1,))
    with pytest.raises(ValueError):
        m.vector({"invented": 1})
    for t in m.types:
        assert m.row_index["mass:"+t.key].relation == ("=" if t.exponent_max is not None else ">=")
    assert all("3 does not divide N" in r.hypotheses
               for r in m.rows if r.identifier.startswith("ordinary3:"))


def test_edge_exclusions_do_not_confuse_type_and_prime_loops():
    m = build_model()
    q = pick(m, ordinary=True, residue=1)
    h = pick(m, residue=1)
    b = pick(m, ordinary=True, residue=5)
    e1 = pick(m, special=True, residue=1)
    e2 = pick(m, special=True, residue=5)
    assert edge_exclusion_reason(q, q) is None  # same type, distinct primes possible
    assert edge_exclusion_reason(h, h) is None
    with pytest.raises(ValueError):
        require_edge_exclusion(q, q)
    assert require_edge_exclusion(q, b)
    assert require_edge_exclusion(e1, e2)
    assert "zero:"+edge(q, q) not in m.row_index
    assert "zero:"+edge(q, b) in m.row_index
    assert "zero:"+edge(e1, e2) in m.row_index
    t3 = pick(m, ordinary=True, residue=3, prime_min=3)
    h3 = pick(m, residue=3, prime_min=3)
    assert require_edge_exclusion(t3, h3)
    assert "singleton:3" in m.row_index
    assert primitive_exclusion(q, 3, b)
    assert primitive_exclusion(q, 3, t3)
    assert primitive_exclusion(q, 5, h)  # exponent 2 has no level 5
    assert "zero:"+layer(q, 3, h, False) in m.row_index


def test_unbounded_and_phantom_mass():
    m = build_model(three_free=True)
    h = pick(m, residue=7)
    v = abstract_point(m, phantom=h)
    assert m.is_feasible(v)
    assert m.phantom_sinks(v) == (h.key,)
    assert m.vector(v)[m.index[x(h)]] == 0
    assert m.vector(v)[m.index[mass(h)]] == 1
    # No invented upper bound on unbounded exponent classes.
    assert m.row_index["mass:"+h.key].relation == ">="
    # Inactive Euler subtype may also carry phantom incoming mass.
    m = build_model(three_free=True, modulus=24)
    e = pick(m, special=True, residue=13)
    v = abstract_point(m, phantom=e)
    assert m.is_feasible(v)
    assert m.phantom_sinks(v) == (e.key,)
    assert "zero:"+edge(pick(m, special=True), e) in m.row_index


def test_ratio_and_euler_subtype_count():
    a = build_model(three_free=True)
    r = build_model(three_free=True, normalization="ratio")
    v = abstract_point(a)
    assert a.is_feasible(v)
    assert not r.is_feasible(v)
    scaled = {k: Fraction(v, 2) for k, v in v.items()}
    assert r.is_feasible(scaled)
    assert "euler_count" not in r.row_index
    assert r.row_index["normalize"].scope == Scope.NORMALIZATION
    assert sum(c*z for c, z in zip(r.ratio_objective(), r.vector(scaled))) == Fraction(3, 2)
    with pytest.raises(ValueError):
        r.affine_objective("12/5")
    with pytest.raises(ValueError):
        a.ratio_objective()
    p2 = pick(a, special=True, residue=5)
    v[x(p2)] = 1
    assert "euler_count" in a.violations(v)
    # In ratio models, singleton count is capped by scaled Euler count,
    # not an unscaled constant of one.
    r = build_model(normalization="ratio")
    row = r.row_index["singleton:3"]
    assert row.rhs == 0
    for t in r.types:
        if t.special:
            assert row.dense()[r.index[x(t)]] == 1
        if t.singleton == 3:
            assert row.dense()[r.index[x(t)]] == -1


def test_layers_and_residuals():
    m = build_model(nonspecial_fixed=4)
    q = classify(m.types, 3, 4, False)
    t = classify(m.types, 11, 2, False)
    b = CyclotomicBlowup(5 * 3**4 * 11**2)
    v = m.aggregate_internal(b)
    assert v[m.index[residual(q, t)]] == 2
    assert v[m.index[edge(q, t)]] == 2
    assert "res_obligation:"+q.key in m.row_index
    assert "zero:"+residual(q, t) not in m.row_index
    assert "zero:"+residual(t, q) in m.row_index  # fixed exponent 2
    assert not m.is_feasible(v)  # genuine nonperfect integer
    m = build_model(nonspecial_fixed=4, levels=(2, 3, 5))
    q = classify(m.types, 3, 4, False)
    t = classify(m.types, 11, 2, False)
    v = m.aggregate_internal(b)
    assert v[m.index[layer(q, 5, t, True)]] == 2
    assert v[m.index[residual(q, t)]] == 0
    assert "primitive:"+q.key+":5" in m.row_index
    tail = classify(m.types, 3, 6, False)
    assert tail.level_possible(5) and not tail.level_required(5)
    assert "primitive:"+tail.key+":5" not in m.row_index
    assert "zero:"+residual(tail, t) not in m.row_index
    m = build_model(levels=())
    assert all("res_obligation:"+s.key in m.row_index for s in m.types if s.special or s.ordinary)


def test_general_three_capacity_and_partial_rejection(monkeypatch):
    m = build_model()
    b = CyclotomicBlowup(5 * 3**2 * 13**2)
    s = classify(m.types, 13, 2, False)
    t = classify(m.types, 3, 2, False)
    v = m.aggregate_internal(b)
    assert v[m.index[layer(s, 3, t, False)]] == 1
    assert "ordinary3:"+s.key not in m.violations(v)
    import sigmagraph.layers as layers
    from sympy import factorint
    monkeypatch.setattr(layers, "factorint",
                        lambda value, **kw: {value: 1} if value == 183 else factorint(value))
    b = CyclotomicBlowup(5 * 3**2 * 13**2)
    assert not b.complete
    with pytest.raises(ValueError, match="unresolved"):
        m.aggregate_internal(b)


@pytest.mark.parametrize("options", [{}, {"special_fixed": 5, "nonspecial_fixed": 4},
                                     {"prime_cuts": (6, 20)}, {"levels": (3, 5)}])
def test_typed_toy_certificate(options):
    m, c, bound, w = toy_problem(**options)
    assert bound == -9
    assert m.verify(c, bound, w)
    assert any(k.startswith("primitive:") for k in w)
    assert any(k.startswith("agg:") for k in w)
    assert any(k.startswith("in:") for k in w)
    assert not any(row.rhs == bound and row.dense() == c for row in m.rows)
    record = json.loads(json.dumps(m.certificate_record(c, bound, w, solver="none")))
    assert record["schema_version"] == 1
    assert record["bound"] == "-9"
    assert record["variables"] == list(m.variables)
    assert record["levels"] == list(m.levels)
    assert len(record["types"]) == len(m.types)


def test_corrupted_certificates():
    m, c, b, w = toy_problem()
    assert not m.verify(c, b+1, w)
    key = next(k for k in w if k.startswith("primitive:"))
    assert not m.verify(c, b, {**w, key: -1})
    assert not m.verify(c, b, {**w, key: w[key]+1})
    with pytest.raises(TypeError):
        m.verify(c, b, {**w, key: 2.0})
    with pytest.raises(ValueError):
        m.verify(c, b, {**w, "invented": 1})
    with pytest.raises(ValueError):
        m.certificate_record(c, b+1, w)
    rows = tuple(replace(row, scope=Scope.CONJECTURAL) if row.identifier == key else row
                 for row in m.rows)
    modified = replace(m, rows=rows)
    with pytest.raises(ValueError, match="conjectural"):
        modified.verify(c, b, w)
    assert modified.verify(c, b, w, allow_conjectural=True)
    with pytest.raises(ValueError):
        toy_multipliers(build_model())


def test_abstract_feasible_not_realizable():
    m, c, b, _ = toy_problem()
    v = abstract_point(m)
    assert m.is_feasible(v) and not m.phantom_sinks(v)
    assert sum(a*z for a, z in zip(c, m.vector(v))) == b
    # Even this integral, phantom-free point cannot come from an OPN:
    # its two labels q,p would satisfy Phi_3(q)=p and (p+1)/2=q^2,
    # hence q^2-q-2=0, with no odd positive prime solution.
    for q in primerange(3, 100):
        p = q*q+q+1
        assert (p+1) != 2*q*q
    assert not m.is_feasible(m.aggregate_internal(CyclotomicBlowup(5*11**2)))


def test_record_independent_m0_verification():
    m, c, b, w = toy_problem()
    record = json.loads(json.dumps(m.certificate_record(c, b, w, solver="none")))
    ge, eq, u, v = [], [], [], []
    for row in record["rows"]:
        weight = record["multipliers"].get(row["identifier"], "0")
        if Fraction(weight) == 0:
            continue
        dense = ["0"] * len(record["variables"])
        for j, value in row["coefficients"]:
            dense[j] = value
        if row["relation"] == ">=":
            ge.append((dense, row["rhs"]))
            u.append(weight)
        else:
            eq.append((dense, row["rhs"]))
            v.append(weight)
    # No LPModel, optimizer, or toy multiplier generator is used in this check.
    assert verify_certificate(ge, eq, record["objective"], record["bound"], u, v)
    assert not verify_certificate(ge, eq, record["objective"], "-8", u, v)


@pytest.mark.parametrize("n", [5*3**2*13**2, 13*7**8, 17**5*11**4,
                               61**9*3**4*7**2, 29*19**6])
def test_general_rows_on_arithmetic_projections(n):
    m = build_model(levels=(2, 3, 5, 6, 7, 9, 10), nonspecial_fixed=4,
                    special_fixed=5)
    point = m.aggregate_internal(CyclotomicBlowup(n))
    failed = m.violations(point)
    assert all(m.row_index[k].scope == Scope.OPN for k in failed)


def test_vertex_type_validation():
    t = partition()[0]
    for kwargs in ({"exponent_max": t.exponent_min + 2}, {"exponent_min": 3},
                   {"exponent_max": True}, {"special": 1}, {"modulus": 6},
                   {"residue": -1}, {"prime_stop": t.prime_min}, {"key": "bad:key"}):
        with pytest.raises((ValueError, TypeError)):
            replace(t, **kwargs)
    for d in (0, 1, True, 2.0):
        with pytest.raises(ValueError):
            t.level_possible(d)
        with pytest.raises(ValueError):
            t.level_required(d)


@pytest.mark.parametrize("W", [1, 10, 100])
def test_exact_conditional_ratio_certificate(W):
    m, c, b, w = toy_ratio_problem(W)
    assert b == Fraction(12, 5) - Fraction(9, 5*W)
    assert m.verify(c, b, w)
    assert not m.verify(c, b + Fraction(1, 10000), w)
    assert m.row_index["euler_cap"].rhs == Fraction(-1, W)
    assert f"omega(N) >= {W}" in m.assumptions
    rec = m.certificate_record(c, b, w)
    assert rec["min_omega"] == W
    assert rec["bound"] == str(b)
    cap = dict(m.row_index["euler_cap"].coefficients)
    for t in m.types:
        assert cap.get(m.index[x(t)], 0) == (-1 if t.special else 0)


def test_min_omega_is_explicit_and_ratio_only():
    for W in (0, -1, True, 2.0, "10"):
        with pytest.raises(ValueError):
            build_model(normalization="ratio", min_omega=W)
    with pytest.raises(ValueError):
        build_model(min_omega=10)
    with pytest.raises(ValueError):
        toy_ratio_problem(None)
    uncapped = build_model(three_free=True, normalization="ratio")
    capped = build_model(three_free=True, normalization="ratio", min_omega=10)
    assert "euler_cap" not in uncapped.row_index
    v = {k: Fraction(z, 2) for k, z in abstract_point(uncapped).items()}
    assert uncapped.is_feasible(v)
    assert capped.violations(v) == ("euler_cap",)


def test_sparse_model_verification_never_materializes_dense_rows(monkeypatch):
    m, c, b, w = toy_problem(prime_cuts=(6, 10, 100), special_fixed=5,
                             nonspecial_fixed=4, levels=(2, 3, 5))
    assert len(m.variables) > 10000

    def forbidden(*args, **kwargs):
        raise AssertionError("dense row materialization")

    monkeypatch.setattr(ConstraintRow, "dense", forbidden)
    assert m.verify(c, b, w)
    assert not m.verify(c, b+1, w)


def test_stable_provenance_identifiers():
    m = build_model()
    for row in m.rows:
        assert row.lemma.startswith("D19:")
    nonprimitive = [r for r in m.rows if r.identifier.startswith("zero:n:")
                    and "nonprimitive prime divisor" in r.justification]
    assert nonprimitive and all("M3:nonprimitive-divides-level" in r.lemma
                                for r in nonprimitive)
