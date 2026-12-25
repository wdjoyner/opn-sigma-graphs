"""Record-level scope checking and exact M6 redundancy diagnostics."""
from fractions import Fraction
import json
from pathlib import Path

import pytest

from sigmagraph.certificates import verify_certificate_record, verify_sparse_certificate
from sigmagraph.petrosian import (
    COMBINED_ROW, CONDITIONAL_ROW, conditional_problem, petrosian_problem)
from sigmagraph.euler_capacity import CAPACITY_ROW

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("path", sorted((ROOT / "notes").glob("*-certificate.json")))
def test_existing_record_passes_scope_aware_verifier(path):
    assert verify_certificate_record(json.loads(path.read_text(encoding="utf-8")))


@pytest.mark.parametrize("free", [False, True])
def test_record_rejects_nonzero_conjectural_multiplier(free):
    # An unconditional certificate may include an unused conjectural row.
    conditional, c, b, w = conditional_problem(Fraction(1, 2), three_free=free)
    _, uc, ub, uw = petrosian_problem(three_free=free, typed=False)
    record = conditional.certificate_record(uc, ub, uw)
    assert verify_certificate_record(record)
    record["multipliers"][CONDITIONAL_ROW] = "0"
    assert verify_certificate_record(record)

    # Simulate a hand-edited record: the arithmetic alone is sound but
    # a conjectural premise has positive weight.
    record["objective"] = list(map(str, c))
    record["bound"] = str(b)
    record["multipliers"] = {k: str(v) for k, v in w.items()}
    rows = [(r["relation"], r["coefficients"], r["rhs"]) for r in record["rows"]]
    weights = [record["multipliers"].get(r["identifier"], "0") for r in record["rows"]]
    assert verify_sparse_certificate(rows, record["objective"], record["bound"], weights)
    with pytest.raises(ValueError, match="conjectural"):
        verify_certificate_record(record)


def test_record_rejects_conjectural_signed_equality():
    record = dict(schema_version=1, variables=["x"], objective=["-1"], bound="-1",
                  rows=[dict(identifier="assumed", scope="conjectural", dimension=1,
                             relation="=", coefficients=[[0, "1"]], rhs="1")],
                  multipliers={"assumed": "-1"})
    with pytest.raises(ValueError, match="conjectural"):
        verify_certificate_record(record)


@pytest.mark.parametrize("corruption,match", [
    ("schema", "schema"), ("column", "variable"), ("dimension", "dimension"),
    ("objective", "dimension"), ("row", "row identifiers"),
    ("scope", "scope"), ("multiplier", "unknown row"),
    ("bool_schema", "schema"), ("bool_dimension", "dimension"),
])
def test_record_rejects_malformed_metadata(corruption, match):
    path = ROOT / "notes" / "petrosian-unconditional-certificate.json"
    j = json.loads(path.read_text(encoding="utf-8"))
    if corruption == "schema":
        j["schema_version"] = 2
    elif corruption == "column":
        j["variables"][0] = j["variables"][1]
    elif corruption == "dimension":
        j["rows"][0]["dimension"] += 1
    elif corruption == "objective":
        j["objective"].pop()
    elif corruption == "row":
        j["rows"][0]["identifier"] = j["rows"][1]["identifier"]
    elif corruption == "scope":
        j["rows"][0]["scope"] = "typo"
    elif corruption == "multiplier":
        j["multipliers"]["not-a-row"] = "1"
    elif corruption == "bool_schema":
        j["schema_version"] = True
    else:
        j["rows"][0]["dimension"] = True
    with pytest.raises(ValueError, match=match):
        verify_certificate_record(j)


def test_record_rejects_false_bound():
    j = json.loads((ROOT / "notes" / "petrosian-unconditional-certificate.json").read_text("utf-8"))
    j["bound"] = str(Fraction(j["bound"]) + 1)
    assert not verify_certificate_record(j)


def test_general_m6_capacity_not_implied_exact_witness():
    """An exact compact countermodel to the implication CH+K+ => M6."""
    m, _, _, _ = petrosian_problem(typed=False, retain_m6=False)
    retained, _, _, _ = petrosian_problem(typed=False)
    point = m.vector({"ch:" + k: v for k, v in dict(
        A=1, AE=1, C=1, C1=1, CHH=1, S=2, e=1, f=2, O=7, w=4).items()})
    assert m.is_feasible(point)
    assert sum(a * point[j] for j, a in m.row_index[COMBINED_ROW].coefficients) == 1
    assert sum(a * point[j] for j, a in retained.row_index[CAPACITY_ROW].coefficients) == -1
    assert retained.violations(point) == (CAPACITY_ROW,)


def test_three_free_m6_capacity_is_exact_linear_consequence():
    m, _, _, _ = petrosian_problem(three_free=True, typed=False, retain_m6=False)
    retained, _, _, _ = petrosian_problem(three_free=True, typed=False)
    row = retained.row_index[CAPACITY_ROW]
    weights = {COMBINED_ROW: 1, "ch:5.14": 2, "ch:5.21": -2,
               "nn:ch:B": 1, "nn:ch:AS": 2, "nn:ch:CSS": 1,
               "nn:ch:CSfresh": 1, "nn:ch:DSfresh": 1}
    assert m.verify(row.dense(), row.rhs, weights)
