"""M7b: independent arithmetic, exact certificates and scope regressions."""
from dataclasses import replace
from fractions import Fraction as F

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_BS_ASSUMPTION, M7B_CLASSICAL_ASSUMPTION,
    RESTRAINED_ASSUMPTION, M7B_NIELSEN_ASSUMPTION, verify_certificate_record,
)
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.relaxation import Scope, x, mass, edge
from sigmagraph.restricted_h2 import (
    regular_bound, uniform_regular_bound, build_h2_model,
    h2_capacity_problem, h2_finite_problem, h2_abstract_point,
    h2_zero_eligible_point,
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


def test_explicit_smooth_support_collision():
    # Three distinct prime sources with the SAME permitted support.
    # The third has repeated factors; regular does not mean square-free.
    values = {7: {3: 1, 19: 1}, 13: {3: 1, 61: 1},
              2819: {19: 4, 61: 1}}
    from sympy import isprime
    for s, expected in values.items():
        assert isprime(s)
        assert factorint(s*s+s+1) == expected
        assert set(expected) <= {3, 19, 61}


def test_exact_eisenstein_identities():
    # Represent a+b*zeta by (a,b), with zeta^2=-1-zeta.
    # Multiplication and conjugation use exact integers/rationals.
    def mul(u, v):
        a,b = u
        c,d = v
        return (a*c-b*d, a*d+b*c-b*d)
    def conj(u):
        a,b = u
        return (a-b,-b)
    def add(u,v):
        return tuple(a+b for a,b in zip(u,v))
    delta = (1,2)
    assert mul(delta,conj(delta)) == (3,0)
    invdelta = tuple(F(v,3) for v in conj(delta))
    seen = set()
    for s in (3,7,13,313,2819,10**30+1):
        a,b = (s,-1),(s+1,1)
        assert mul(a,b) == (s*s+s+1,0)
        xx = mul(tuple(-v for v in a), invdelta)
        yy = mul(b,invdelta)
        assert conj(xx) == yy and add(xx,yy) == (1,0)
        assert xx not in seen
        seen.add(xx)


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


def test_nielsen_scope_gate():
    m = build_h2_model("absent", eligible_count=1)
    a = (M7B_CASES["absent"], M7B_RESIDUES[1])
    row = m.row_index[m.prefix+"omega-minimum"]
    assert row.scope == Scope.IMPORTED
    rec = m.certificate_record(row.dense(), row.rhs, {row.identifier:1})
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=a)
    assert verify_certificate_record(rec, accepted_assumptions=a+(M7B_NIELSEN_ASSUMPTION,))
    # The independently proved small-support exclusion also uses omega>=10.
    w = {m.prefix+"eligible-min":1,m.prefix+"eligible-count":-1}
    rec = m.certificate_record({},1,w)
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=a+(M7B_CLASSICAL_ASSUMPTION,))
    assert verify_certificate_record(rec, accepted_assumptions=a+(
        M7B_CLASSICAL_ASSUMPTION,M7B_NIELSEN_ASSUMPTION))


def test_unknown_or_inapplicable_row_names_rejected_even_when_unused():
    m,c,b,w = h2_capacity_problem("exceptional", eligible_count=0)
    rec = m.certificate_record(c,b,w)
    import copy
    for name in ("ordinary-targetz","three-mass","eligible-min","contains-13"):
        bad = copy.deepcopy(rec)
        row = next(r for r in bad["rows"] if r["identifier"] ==
                   m.prefix+"high-count")
        row["identifier"] = m.prefix+name
        with pytest.raises(ValueError, match="unknown M7b row name"):
            verify_certificate_record(bad,accepted_assumptions=(
                M7B_CASES["exceptional"],M7B_RESIDUES[0]))


def test_zero_eligible_phantom_free_family():
    m = build_h2_model("exceptional", eligible_count=0)
    p, q = [h2_zero_eligible_point(m,n) for n in (7,9)]
    for n,pt in ((7,p),(9,q),(10**40+1,h2_zero_eligible_point(m,10**40+1))):
        v = m.vector(pt)
        assert not m.phantom_sinks(pt)
        assert pt["ch:w"] == n+3 and pt["ch:S"] == n
        assert pt["ch:f"] == n+1 and pt["ch:O"] == 3*n+6
        for row in m.rows:
            lhs = sum(F(a)*v[i] for i,a in row.coefficients)
            assert (lhs == row.rhs if row.relation == "=" else lhs >= row.rhs), row.identifier
    d = [b-a for a,b in zip(m.vector(p),m.vector(q))]
    assert d[m.index["ch:w"]] == 2 and m.phantom_sinks(d)
    for row in m.rows:
        lhs = sum(F(a)*d[i] for i,a in row.coefficients)
        assert (lhs == 0 if row.relation == "=" else lhs >= 0), row.identifier
    for n in (5,8,False):
        with pytest.raises(ValueError):
            h2_zero_eligible_point(m,n)
