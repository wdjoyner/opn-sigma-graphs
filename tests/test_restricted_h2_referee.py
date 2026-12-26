"""Independent referee tests for M7b.1 (S-unit capacity bound and H=2 slices).

Everything here is either exact arithmetic on the repository's rows or a finite
regression of a number-theoretic premise.  Finite checks are NOT proofs.
"""
import copy
import math
from fractions import Fraction as F

import pytest
from sympy import factorint, isprime, primerange, integer_nthroot

from sigmagraph.certificates import (
    M7B_BS_ASSUMPTION, M7B_CASES, M7B_CLASSICAL_ASSUMPTION, M7B_RESIDUES,
    RESTRAINED_ASSUMPTION, verify_certificate_record)
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.relaxation import edge, mass, x
from sigmagraph.restricted_h2 import (
    _groups, build_h2_model, h2_abstract_point, h2_capacity_problem,
    h2_finite_problem, regular_bound, uniform_regular_bound)

Fq = lambda s: s * s + s + 1


# ---------------------------------------------------------------- constants
def test_constants_recomputed():
    # k orientations, rank k+1, Beukers-Schlickewei 2^(8r+8)
    for k in range(2, 8):
        assert 2**k * 2**(8 * (k + 1) + 8) == 2**(9 * k + 16) == regular_bound(k)
    assert 2**34 == 17179869184 and 2**43 == 8796093022208
    assert 2**(32 * 2 + 24) > 2**34          # unoriented rank 4k+2 gives a much larger constant
    assert regular_bound(0) == 0 and regular_bound(1) == 2 and regular_bound(1, three_free=True) == 1
    for H in range(0, 8):
        assert uniform_regular_bound(H) == regular_bound(H + 1)
    # effective W for the three H=2 cases quoted in the report
    assert 3 + 2**43 == 8796093022211 and 3 + 4 + 2**43 == 8796093022215


# ---------------------------------------------------------------- arithmetic premises
def test_regular_source_arithmetic():
    for s in primerange(3, 20000):
        f = factorint(Fq(s))
        assert f.get(3, 0) == (1 if s % 3 == 1 else 0)
        for r in f:
            if r == 3:
                continue
            assert r % 3 == 1 and pow(s, 3, r) == 1 and s % r != 1
            assert (2 * s + 1) % r != 0        # the two roots mod r are distinct


def test_eisenstein_identities():
    zeta = complex(-0.5, math.sqrt(3) / 2)
    delta = zeta - zeta**2
    assert abs(abs(delta)**2 - 3) < 1e-12        # N(delta)=3
    for s in range(3, 400):
        a, b = s - zeta, s - zeta**2
        assert abs(a * b - Fq(s)) < 1e-6 and abs(b - a - delta) < 1e-9
        xx = -a / delta
        yy = b / delta
        assert abs(xx + yy - 1) < 1e-9 and abs(yy - xx.conjugate()) < 1e-9
    # x determines s: x(s)-x(t) = (t-s)/delta
    assert abs((-(5 - zeta) / delta) - (-(7 - zeta) / delta) - (7 - 5) / delta) < 1e-12


def test_k1_classical_inputs_and_pair_exclusion():
    # F(s)=r^a never occurs with a>=2, and F(s)/3 is a perfect power only via Pell (a=2).
    for s in primerange(3, 400000):
        v = Fq(s) // 3 if s % 3 == 1 else Fq(s)
        for a in (2, 3, 4, 5, 6):
            r, ok = integer_nthroot(v, a)
            if ok and r > 1:
                assert s % 3 == 1 and a == 2 and isprime(r), (s, a)
    assert Fq(313) == 3 * 181**2           # a=2 really occurs; not a proof of sharp R
    # F(t) = 3 F(s) with F(s) prime: algebraic exclusion t = s^2, and no sample hit
    pr = list(primerange(3, 3000))
    for s in pr:
        r = Fq(s)
        if isprime(r):
            for t in pr:
                assert Fq(t) != 3 * r
    # algebra: (t-s)(t+s+1) = 2r forces |t-s|=2 -> s=2, impossible for odd s
    for s in range(3, 500, 2):
        for dt in (2, -2):
            t = s + dt
            assert not (t > 0 and (t - s) * (t + s + 1) == 2 * Fq(s) and s % 2 == 1)


# ---------------------------------------------------------------- H=2 restrictions
def test_h2_case_arithmetic():
    # LTE budget v3(sigma(r^a)) = v3(a+1) for r = 1 mod 3; Euler r = 2 mod 3, e odd: v3(p+1)+v3(e+1)
    def v3(n):
        c = 0
        while n % 3 == 0:
            n //= 3
            c += 1
        return c
    sig = lambda p, a: sum(p**i for i in range(a + 1))
    for r in primerange(5, 200):
        for a in range(1, 26):
            if r % 3 == 1:
                assert v3(sig(r, a)) == v3(a + 1)
            elif a % 2 == 1:
                assert v3(sig(r, a)) == v3(r + 1) + v3(a + 1)
            else:
                assert v3(sig(r, a)) == 0
    # reciprocity: p = 5 mod 12 -> 3 is a QNR, so 3 never supplies p; neither does an ordinary source
    for p in primerange(5, 3000):
        if p % 12 == 5:
            assert pow(3, (p - 1) // 2, p) == p - 1
            assert all(sig(3, f) % p for f in range(2, 60, 2))
            assert all(Fq(s) % p for s in primerange(3, 200))
    # chains and abundancy
    assert Fq(3) == 13 and Fq(13) == 3 * 61 and Fq(7) == 3 * 19 and 13 + 1 == 2 * 7 and Fq(5) == 31
    assert 31 % 4 == 3
    assert F(13, 9) * F(6, 5) * F(57, 49) > 2
    best = {}
    for p, exps in ((3, range(2, 40, 2)), (5, range(1, 40)), (7, range(2, 40, 2))):
        best[p] = min(F(sig(p, a), p**a) for a in exps)
    assert best == {3: F(13, 9), 5: F(6, 5), 7: F(57, 49)}


# ---------------------------------------------------------------- certificates
def expand(model, weights):
    tot, rhs = [F(0)] * len(model.variables), F(0)
    for name, mu in weights.items():
        row = model.row_index[name]
        mu = F(mu)
        assert row.relation == "=" or mu >= 0, name
        for i, a in row.coefficients:
            tot[i] += F(a) * mu
        rhs += F(row.rhs) * mu
    return tot, rhs


SLICES = [("absent", k) for k in (None, 0, 1, 2, 3)] + \
         [("ordinary", k) for k in (None, 0, 1, 2, 3)] + \
         [("exceptional", k) for k in (None, 0, 1, 2)]


@pytest.mark.parametrize("case,k", SLICES)
def test_capacity_certificate_independently_expanded(case, k):
    m, c, b, w = h2_capacity_problem(case, eligible_count=k)
    tot, rhs = expand(m, w)
    assert tot == [F(a) for a in c] and rhs == b
    kk = k if k is not None else (2 if case == "exceptional" else 3)
    assert b == -regular_bound(kk, three_free=(case == "absent"))
    # objective is 2*v3 - X - 2*E2 (coefficients only on ordinary counts, 3-mass, E2 counts)
    ordinary, _, three, _, _, e2 = _groups(m)
    expect = {x(t): -1 for t in ordinary}
    expect.update({mass(t): 2 for t in three})
    expect.update({x(t): -2 for t in e2})
    assert [F(a) for a in c] == [F(a) for a in m.vector(expect)]


def test_base_rows_and_columns_preserved():
    base, c0, b0, w0 = petrosian_problem(three_free=False, typed=True, retain_m6=True)
    for case in ("absent", "ordinary", "exceptional"):
        m = build_h2_model(case)
        assert m.variables == base.variables
        assert m.rows[:len(base.rows)] == base.rows
        assert len(m.rows) - len(base.rows) in range(7, 14)
        assert m.verify(c0, b0, w0)


def lp(model, obj, sense):
    # Only numerical diagnostics depend on optional SciPy.
    scipy = pytest.importorskip("scipy.optimize")
    np = pytest.importorskip("numpy")
    n = len(model.variables)
    Au, bu, Ae, be = [], [], [], []
    for r in model.rows:
        d = np.zeros(n)
        for i, a in r.coefficients:
            d[i] = float(a)
        if r.relation == "=":
            Ae.append(d); be.append(float(r.rhs))
        else:
            Au.append(-d); bu.append(-float(r.rhs))
    cvec = np.zeros(n)
    for i, a in obj.items():
        cvec[i] = sense * a
    return scipy.linprog(cvec, A_ub=np.array(Au), b_ub=bu, A_eq=np.array(Ae), b_eq=be,
                         bounds=[(None, None)] * n, method="highs")


@pytest.mark.parametrize("case,k,expected", [
    ("absent", None, 2**43), ("absent", 2, 2**34), ("absent", 3, 2**43),
    ("ordinary", None, 2**43 + 4), ("ordinary", 2, 2**34 + 4), ("ordinary", 3, 2**43 + 4)])
def test_lp_maximum_of_X_numerically_matches_capacity_bound(case, k, expected):
    """Numerical diagnostic (relative tolerance), not an exact optimality proof."""
    m = build_h2_model(case, eligible_count=k)
    ordinary = _groups(m)[0]
    r = lp(m, {m.index[x(t)]: 1 for t in ordinary}, -1)
    assert r.status == 0 and abs(-r.fun - expected) <= 1e-6 * expected


@pytest.mark.parametrize("case,k", [("absent", 0), ("absent", 1), ("ordinary", 0), ("ordinary", 1)])
def test_small_support_slices_are_lp_infeasible(case, k):
    assert lp(build_h2_model(case, eligible_count=k), {}, 1).status == 2


@pytest.mark.parametrize("k", [None, 0, 1, 2])
def test_exceptional_slices_lp_unbounded(k):
    m = build_h2_model("exceptional", eligible_count=k)
    ordinary = _groups(m)[0]
    assert lp(m, {m.index[x(t)]: 1 for t in ordinary}, -1).status == 3


# ---------------------------------------------------------------- scope gate
def _record(case, k):
    m, c, b, w = h2_capacity_problem(case, eligible_count=k)
    return m, m.certificate_record(c, b, w)


def test_gate_rejections_and_acceptance():
    m, rec = _record("ordinary", 2)
    good = (M7B_CASES["ordinary"], M7B_RESIDUES[2], M7B_BS_ASSUMPTION)
    assert verify_certificate_record(rec, accepted_assumptions=good)
    for bad in ((M7B_CASES["exceptional"], M7B_RESIDUES[2], M7B_BS_ASSUMPTION),
                (M7B_CASES["ordinary"], M7B_RESIDUES[1], M7B_BS_ASSUMPTION),
                (M7B_CASES["ordinary"], M7B_RESIDUES[2], M7B_CLASSICAL_ASSUMPTION),
                (RESTRAINED_ASSUMPTION,)):
        with pytest.raises(ValueError, match="acceptance"):
            verify_certificate_record(rec, accepted_assumptions=bad)
    wrong = copy.deepcopy(rec)
    wrong["bound"] = str(F(wrong["bound"]) + 1)
    assert verify_certificate_record(wrong, accepted_assumptions=good) is False
    # a nonexistent M7b case or tag is rejected outright
    for ident in ("m7b:bogus:all:high-count", "m7b:exceptional:3:high-count", "m7b:absent:all"):
        r2 = copy.deepcopy(rec)
        r2["rows"][0]["identifier"] = ident
        r2["multipliers"] = {}
        with pytest.raises(ValueError):
            verify_certificate_record(r2, accepted_assumptions=good)


def test_classical_only_slices_do_not_need_bs():
    m, rec = _record("absent", 1)
    a = (M7B_CASES["absent"], M7B_RESIDUES[1], M7B_CLASSICAL_ASSUMPTION)
    assert verify_certificate_record(rec, accepted_assumptions=a)
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=a[:2])
    assert not any(M7B_BS_ASSUMPTION in r["hypotheses"] for r in rec["rows"]
                   if r["identifier"].endswith("ordinary-targets"))


def test_gate_forged_relabeled_imported_row():
    m, rec = _record("ordinary", 2)
    old = m.prefix + "ordinary-targets"
    new = m.prefix + "ordinary-targetz"
    forged = copy.deepcopy(rec)
    for row in forged["rows"]:
        if row["identifier"] == old:
            row["identifier"] = new
            row["scope"] = "restricted_opn_necessary_condition"
            row["hypotheses"] = [h for h in row["hypotheses"] if h != M7B_BS_ASSUMPTION]
    forged["multipliers"][new] = forged["multipliers"].pop(old)
    forged["assumptions"] = [a for a in forged["assumptions"] if a != M7B_BS_ASSUMPTION]
    with pytest.raises(ValueError):
        verify_certificate_record(forged, accepted_assumptions=(
            M7B_CASES["ordinary"], M7B_RESIDUES[2]))


def test_finite_problem_bounds():
    for case, extra in (("absent", 0), ("ordinary", 4)):
        m, c, b, w = h2_finite_problem(case)
        tot, rhs = expand(m, w)
        assert tot == [F(a) for a in c] and rhs == b == -(2**43 + extra)
    with pytest.raises(ValueError):
        h2_finite_problem("exceptional")


# ---------------------------------------------------------------- phantom-free family
@pytest.mark.parametrize("k", [None, 1, 2])
def test_family_every_row_exact_and_direction(k):
    m = build_h2_model("exceptional", eligible_count=k)
    pts = {n: m.vector(h2_abstract_point(m, n)) for n in (4, 6, 8, 10**30)}
    for n, v in pts.items():
        assert not m.phantom_sinks(h2_abstract_point(m, n))
        for r in m.rows:
            s = sum(F(a) * v[i] for i, a in r.coefficients)
            assert (s == r.rhs) if r.relation == "=" else (s >= r.rhs), (n, r.identifier)
    d = [pts[6][i] - pts[4][i] for i in range(len(m.variables))]
    d2 = [pts[8][i] - pts[4][i] for i in range(len(m.variables))]
    assert all(d2[i] == 2 * d[i] for i in range(len(d)))      # affine in n
    for r in m.rows:                                             # homogeneous recession direction
        s = sum(F(a) * d[i] for i, a in r.coefficients)
        assert (s == 0) if r.relation == "=" else (s >= 0), r.identifier
    # growth: X = 2n, w = 2n+3 so omega unbounded along the family, with H=2 fixed
    p = h2_abstract_point(m, 10**6)
    assert p["ch:w"] == 2 * 10**6 + 3 and p["ch:S"] == 2 * 10**6


def test_family_is_arithmetically_unrealizable_in_one_respect():
    """Informational (not a repository bug): the c-type edge c->c of multiplicity 1 per prime
    means F(c)=3*c' exactly, and c' = F(c)/3 > c, so such a map can never close up on a finite
    set.  The typed LP cannot see this ordering; see M7b.2 suggestions."""
    for c in primerange(7, 2000):
        if c % 3 == 1:
            assert Fq(c) // 3 > c
    for s in primerange(3, 2000):
        assert Fq(s) > s
