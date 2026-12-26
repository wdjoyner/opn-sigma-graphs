"""M7b: independent arithmetic, exact certificates and scope regressions."""
from dataclasses import replace
from fractions import Fraction as F

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_BS_ASSUMPTION, M7B_CLASSICAL_ASSUMPTION,
    RESTRAINED_ASSUMPTION, verify_certificate_record,
)
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.relaxation import Scope, x, mass, edge
from sigmagraph.restricted_h2 import (
    regular_bound, uniform_regular_bound, build_h2_model,
    h2_capacity_problem, h2_finite_problem, h2_abstract_point,
)


def test_bounds():
    assert regular_bound(0) == 0
    assert regular_bound(1) == 2
    assert regular_bound(1, three_free=True) == 1
    assert uniform_regular_bound(2) == 8796093022208 == 2**43
    assert regular_bound(2) == 17179869184 == 2**34
    for H in range(1, 12):
        assert uniform_regular_bound(H) == 2**(9*H+25)
    for v in (-1, True, 2.5):
        with pytest.raises(ValueError):
            uniform_regular_bound(v)


def test_arithmetic_independent():
    # Bounded regression evidence only; general proofs in design report.
    for s in primerange(3, 1000):
        f = s*s+s+1
        assert all(q == 3 or q % 3 == 1 for q in factorint(f))
        assert factorint(f).get(3, 0) == int(s % 3 == 1)
        # norm of a+b*zeta is a^2-ab+b^2, for a=s, b=-1
        assert f == s*s - s*(-1) + (-1)**2
        for r in factorint(f):
            if r != 3:
                assert pow(s, 3, r) == 1 and s % r != 1
    for p in primerange(5, 300):
        if p % 12 == 5:
            assert pow(3, (p-1)//2, p) == p-1
            for a in range(2, 24, 2):
                assert sum(3**j for j in range(a+1)) % p != 0
        if p % 3 == 2 and p % 4 == 1:
            for e in (1, 5, 9):
                assert sum(p**j for j in range(e+1)) % 3 == 0
    assert 3**2+3+1 == 13
    assert 13**2+13+1 == 3*61
    assert F(13,9)*F(6,5)*F(57,49) > 2


def expand(model, weights):
    """Independent sparse rational expansion; no model verifier."""
    result, rhs = {}, F(0)
    for name, w in weights.items():
        row = model.row_index[name]
        assert row.relation == "=" or w >= 0
        for i, a in row.coefficients:
            result[i] = result.get(i, F(0)) + F(a)*F(w)
        rhs += F(row.rhs)*F(w)
    return tuple(result.get(i, F(0)) for i in range(len(model.variables))), rhs


@pytest.mark.parametrize("case", ["absent", "ordinary", "exceptional"])
@pytest.mark.parametrize("options", [{}, {"levels": ()},
    {"nonspecial_fixed": 6, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6,7)}])
def test_exact_certificates(case, options):
    base, old_c, old_b, old_w = petrosian_problem(**options)
    m, c, b, w = h2_capacity_problem(case, **options)
    assert m.variables == base.variables and m.rows[:len(base.rows)] == base.rows
    assert m.verify(old_c, old_b, old_w)
    assert expand(m,w) == (c,b)
    assert m.verify(c,b,w)
    assert not m.verify(c,b+1,w)
    assert b == -(2**34 if case == "exceptional" else 2**43)
    if case != "exceptional":
        m,c,b,w = h2_finite_problem(case, **options)
        assert expand(m,w) == (c,b)
        assert m.verify(c,b,w)
        assert b == -(2**43 + (4 if case == "ordinary" else 0))


@pytest.mark.parametrize("case,k", [("absent",0),("absent",1),
    ("ordinary",0),("ordinary",1),("ordinary",2),("ordinary",3),
    ("exceptional",0),("exceptional",1),("exceptional",2)])
def test_residue_slices(case,k):
    m,c,b,w = h2_capacity_problem(case, eligible_count=k)
    assert b == -regular_bound(k, three_free=case=="absent")
    assert expand(m,w) == (c,b) and m.verify(c,b,w)
    if case != "exceptional" and k < 2:
        # K >= 2 and K = k give the explicit contradiction 0 >= 2-k.
        weights = {m.prefix+"eligible-min":1, m.prefix+"eligible-count":-1}
        assert m.verify({}, 2-k, weights)


def test_scope_gates():
    m,c,b,w = h2_capacity_problem("ordinary", eligible_count=2)
    rec = m.certificate_record(c,b,w)
    accepted = (M7B_CASES["ordinary"],M7B_RESIDUES[2],M7B_BS_ASSUMPTION)
    assert verify_certificate_record(rec, accepted_assumptions=accepted)
    for missing in accepted:
        with pytest.raises(ValueError, match="acceptance"):
            verify_certificate_record(rec, accepted_assumptions=tuple(
                a for a in accepted if a != missing))
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=(
            M7B_CASES["absent"],M7B_RESIDUES[2],M7B_BS_ASSUMPTION,
            RESTRAINED_ASSUMPTION))
    row = next(r for r in rec["rows"] if r["identifier"] ==
               m.prefix+"ordinary-targets")
    row["hypotheses"].remove(M7B_BS_ASSUMPTION)
    with pytest.raises(ValueError, match="declared assumptions"):
        verify_certificate_record(rec, accepted_assumptions=accepted)
    row["hypotheses"].append(M7B_BS_ASSUMPTION)
    row["scope"] = Scope.OPN.value
    with pytest.raises(ValueError, match="scope"):
        verify_certificate_record(rec, accepted_assumptions=accepted)


def test_classical_scope_and_old_certificate():
    m,c,b,w = h2_capacity_problem("exceptional", eligible_count=1)
    rec = m.certificate_record(c,b,w)
    a = (M7B_CASES["exceptional"],M7B_RESIDUES[1])
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=a+(M7B_BS_ASSUMPTION,))
    assert verify_certificate_record(rec, accepted_assumptions=a+(M7B_CLASSICAL_ASSUMPTION,))
    base,c,b,w = petrosian_problem()
    assert verify_certificate_record(m.certificate_record(c,b,w))
    bad = replace(base, rows=base.rows+(m.row_index[m.prefix+"ordinary-targets"],))
    row = m.row_index[m.prefix+"ordinary-targets"]
    with pytest.raises(ValueError, match="declared assumptions"):
        bad.verify(row.dense(), row.rhs, {row.identifier:1})


@pytest.mark.parametrize("eligible", [None,1,2])
def test_phantom_free_ray(eligible):
    m = build_h2_model("exceptional", eligible_count=eligible)
    p = h2_abstract_point(m,4)
    q = h2_abstract_point(m,6)
    for pt in (p,q,h2_abstract_point(m,10**40)):
        assert not m.phantom_sinks(pt)
        v = m.vector(pt)
        for r in m.rows:
            lhs = sum(F(a)*v[i] for i,a in r.coefficients)
            assert (lhs == r.rhs if r.relation == "=" else lhs >= r.rhs), r.identifier
    d = [b-a for a,b in zip(m.vector(p),m.vector(q))]
    assert d[m.index["ch:w"]] == 4
    for r in m.rows:
        lhs = sum(F(a)*d[i] for i,a in r.coefficients)
        assert (lhs == 0 if r.relation == "=" else lhs >= 0), r.identifier
    assert m.phantom_sinks(d)  # a direction, not a point with H=2
    p["ch:w"] += 1
    assert not m.is_feasible(p)


def test_bad_inputs():
    for case in ("unknown", None, []):
        with pytest.raises(ValueError):
            build_h2_model(case)
    for k in (-1, 3, True, 2.5):
        with pytest.raises(ValueError):
            build_h2_model("exceptional", eligible_count=k)
    with pytest.raises(ValueError):
        build_h2_model("ordinary", three_free=True)
    with pytest.raises(ValueError):
        h2_finite_problem("exceptional")
    m = build_h2_model("exceptional")
    with pytest.raises(ValueError):
        h2_abstract_point(m,5)
