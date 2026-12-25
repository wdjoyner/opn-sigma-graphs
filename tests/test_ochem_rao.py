"""M4 tests: arithmetic sampling, exact dual, abstract points and export."""
from fractions import Fraction
import json
from pathlib import Path

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import verify_certificate, verify_sparse_certificate
from sigmagraph.ochem_rao import (OR_ROW, build_ochem_rao_model,
                                  ochem_rao_problem, sharpened_ochem_rao_problem)
from sigmagraph.relaxation import Scope, build_model, edge, layer, mass, residual, x
from sigmagraph.vertex_types import classify


@pytest.mark.parametrize("options", [
    {}, {"three_free": True}, {"levels": ()},
    {"nonspecial_fixed": 4, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6, 7)},
])
def test_exact_typed_certificate(options):
    m, c, b, w = ochem_rao_problem(**options)
    assert b == -31 and m.verify(c, b, w)
    # In the 3-free submodel the same construction gives -15, not -31.
    actual_bound = -15 if options.get("three_free") else -31
    assert m.verify(c, actual_bound, w)
    assert not m.verify(c, actual_bound + 1, w)
    assert not m.verify(c, b, {**w, OR_ROW: -2})
    assert not m.verify(c, b, {**w, OR_ROW: 0})
    assert m.row_index[OR_ROW].scope == Scope.OPN
    assert not any(row.rhs == b and row.dense() == c for row in m.rows)
    assert set(m.row_index) - set(build_model(**options).row_index) == {OR_ROW}


def test_normalized_phi3_arithmetic():
    # Independent finite regression for both residue classes; proof in report.
    values = set()
    for q in primerange(5, 3000):
        n = q*q+q+1
        factors = factorint(n)
        assert factors.pop(3, 0) == int(q % 3 == 1)
        assert factors and all(p % 3 == 1 for p in factors)
        a = n // (3 if q % 3 == 1 else 1)
        assert a not in values
        values.add(a)
        if len(factors) == 1 and next(iter(factors.values())) == 1:
            assert a in factors


def test_new_row_excludes_old_abstract_point():
    old = build_model()
    q = classify(old.types, 5, 2, False)
    p = classify(old.types, 13, 1, True)
    v = {x(q): 3, mass(q): 6, x(p): 1, mass(p): 3,
         edge(q, p): 3, layer(q, 3, p, True): 3,
         edge(p, q): 6, layer(p, 2, q, True): 6}
    assert old.is_feasible(v)
    assert build_ochem_rao_model().violations(v) == (OR_ROW,)


def extremal_point(m):
    """Default abstract witness of value -29; NOT a prime configuration."""
    d = classify(m.types, 3, 4, False)
    c = classify(m.types, 7, 2, False)
    b = classify(m.types, 5, 2, False)
    e = classify(m.types, 13, 1, True)
    v = {x(d): 1, mass(d): 4, x(c): 4, mass(c): 8,
         x(b): 3, mass(b): 6, x(e): 1, mass(e): 1}

    def flow(s, t, n, key):
        v[edge(s, t)] = n
        v[key] = n

    flow(c, d, 4, layer(c, 3, d, False))
    flow(c, c, 6, layer(c, 3, c, True))
    flow(b, c, 2, layer(b, 3, c, True))
    flow(b, e, 1, layer(b, 3, e, True))
    flow(e, b, 1, layer(e, 2, b, True))
    flow(d, b, 5, residual(d, b))
    return v


def test_abstract_witness_and_phantom():
    m, c, _, _ = ochem_rao_problem()
    v = extremal_point(m)
    assert m.is_feasible(v) and not m.phantom_sinks(v)
    assert sum(a * z for a, z in zip(c, m.vector(v))) == -29
    # A 3^4 source actually has sigma=121, not five arbitrary valuations.
    assert sum(factorint(3**4+3**3+3**2+3+1).values()) == 2
    e = classify(m.types, 13, 1, True)
    h = classify(m.types, 5, 4, False)
    v.update({mass(h): 1, edge(e, h): 1, layer(e, 2, h, True): 1})
    assert m.is_feasible(v) and m.phantom_sinks(v) == (h.key,)


def test_serialized_certificate():
    m, c, b, w = ochem_rao_problem()
    record = json.loads(json.dumps(m.certificate_record(c, b, w, solver="none")))
    rows = [(r["relation"], r["coefficients"], r["rhs"]) for r in record["rows"]]
    weights = [record["multipliers"].get(r["identifier"], "0") for r in record["rows"]]
    assert verify_sparse_certificate(rows, record["objective"], record["bound"], weights)
    ge, eq, u, v = [],[],[],[]
    for row, weight in zip(record["rows"], weights):
        if not Fraction(weight):
            continue
        dense = ["0"] * len(c)
        for j, a in row["coefficients"]:
            dense[j] = a
        if row["relation"] == ">=":
            ge.append((dense, row["rhs"]))
            u.append(weight)
        else:
            eq.append((dense, row["rhs"]))
            v.append(weight)
    assert verify_certificate(ge, eq, record["objective"], "-31", u, v)
    assert not verify_certificate(ge, eq, record["objective"], "-30", u, v)


def test_affine_only():
    with pytest.raises(ValueError):
        build_ochem_rao_model(normalization="ratio")


def test_committed_selected_row_record():
    m, c, b, w = ochem_rao_problem()
    expected = m.certificate_record(c, b, w, solver="none",
                                    commit_sha="77a22a7fed97cb37c6b6232a8e59aaec2a39b1c6")
    expected["rows"] = [r for r in expected["rows"]
                        if Fraction(expected["multipliers"].get(r["identifier"], "0"))]
    expected["row_subset"] = "nonzero multipliers only"
    path = Path(__file__).resolve().parents[1] / "notes" / "ochem-rao-certificate.json"
    stored = json.loads(path.read_text(encoding="utf-8"))
    assert stored == expected
    assert verify_sparse_certificate(
        [(r["relation"], r["coefficients"], r["rhs"]) for r in stored["rows"]],
        stored["objective"], stored["bound"],
        [stored["multipliers"][r["identifier"]] for r in stored["rows"]])


@pytest.mark.parametrize("options", [
    {}, {"three_free": True}, {"levels": ()},
    {"nonspecial_fixed": 6, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6, 7)},
    {"three_free": True, "levels": (5,), "modulus": 24},
])
def test_sharpened_exact_certificate_without_solver(options):
    model, objective, bound, weights = sharpened_ochem_rao_problem(**options)
    assert bound == (-15 if options.get("three_free") else -29)
    assert model.verify(objective, bound, weights)
    assert not model.verify(objective, bound + 1, weights)
    assert not model.verify(objective, bound, {**weights, OR_ROW: 0})


def test_three_free_exact_witness():
    m, c, bound, w = sharpened_ochem_rao_problem(three_free=True)
    q = classify(m.types, 5, 2, False)
    p = classify(m.types, 13, 1, True)
    v = {x(q): 1, mass(q): 2, x(p): 1, mass(p): 1,
         edge(q, p): 1, layer(q, 3, p, True): 1,
         edge(p, q): 2, layer(p, 2, q, True): 2}
    assert m.is_feasible(v) and not m.phantom_sinks(v)
    assert m.verify(c, bound, w)
    assert sum(a * z for a, z in zip(c, m.vector(v))) == bound == -15
