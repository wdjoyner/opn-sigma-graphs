"""Independent arithmetic and exact rational regression tests for M7a."""
import pytest
from sympy import primerange, factorint

from sigmagraph.certificates import verify_certificate_record
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.relaxation import x, mass
from sigmagraph.restricted import (
    TARGET_ROW, BOUND_ROW, PUBLISHED_MIN_EXPONENT,
    sigma_divisible, build_restrained_model, restrained_capacity_problem,
    abstract_point,
)


def test_divisibility_independent_small_sums():
    primes = list(map(int, primerange(3, 44)))
    for s in primes:
        for a in range(13):
            value = sum(s**i for i in range(a+1))
            for r in primes:
                assert sigma_divisible(s,a,r) == (value % r == 0)


def test_huge_exponent_without_power():
    n = PUBLISHED_MIN_EXPONENT
    assert sigma_divisible(3,n,13)
    assert not sigma_divisible(3,n,5)
    assert sigma_divisible(7,2,3)
    assert not sigma_divisible(7,4,3)
    assert not sigma_divisible(3,n,3)


@pytest.mark.parametrize("args", [(9,2,7),(7,2,9),(2,2,7),(7,-1,3),
                                   (7,True,3),(7,2,2),(7,2.0,3)])
def test_bad_divisibility_inputs(args):
    with pytest.raises(ValueError):
        sigma_divisible(*args)


def test_even_order_and_companion_lemma():
    # Compute orders independently by successive modular multiplication.
    for s in map(int, primerange(3, 30)):
        for r in map(int, primerange(3, 50)):
            if s == r:
                continue
            v, d = s % r, 1
            while v != 1:
                v = v*s % r
                d += 1
            for a in range(2, 14, 2):
                if d % 2 == 0:
                    assert not sigma_divisible(s,a,r)
                if d > 1 and sigma_divisible(s,a,r):
                    assert (a+1) % d == 0
                    for b in range(1, d+1):
                        if d % b == 0 and b > 1:
                            assert (sum(s**i for i in range(b)) % r == 0) == (b == d)
            if d > 1:
                assert sigma_divisible(s,d-1,r)


def test_arithmetic_examples():
    phi3 = lambda p: p*p+p+1
    assert phi3(18) == 7**3  # nonprime input in the classified equation
    assert phi3(5) == 31
    assert phi3(31) == 3*331
    assert phi3(331) == 3*7*5233
    assert phi3(521) == 31**2*283
    assert phi3(119747) == 31*307*1506721
    # Published square-full obstruction: exact product, not a prime proof
    p = 47116128896261596331524418282573
    assert phi3(p) == 7**3*43**2*3416683**2*12353161**2*1401752363863729**2
    phi5 = lambda q: sum(q**i for i in range(5))
    assert max(factorint(phi5(24979))) == max(factorint(phi5(44491))) == 363731


@pytest.mark.parametrize("options", [{}, {"levels": ()},
    {"nonspecial_fixed": 6, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6,7)}])
def test_exact_certificate_and_unchanged_rows(options):
    base, old_obj, old_b, old_w = petrosian_problem(**options)
    m, c, b, w = restrained_capacity_problem(**options)
    assert m.variables == base.variables
    assert m.rows[:len(base.rows)] == base.rows
    assert m.verify(old_obj,old_b,old_w)
    assert m.verify(c,b,w)
    assert b == -2
    assert not m.verify(c,-1,w)
    bad = dict(w)
    bad[TARGET_ROW] = -1
    assert not m.verify(c,b,bad)


def test_record_and_optional_literature_premise():
    m,c,b,w = restrained_capacity_problem(published_bound=True)
    assert BOUND_ROW in m.row_index
    assert BOUND_ROW not in w
    assert m.verify(c,b,w)
    record = m.certificate_record(c,b,w)
    from sigmagraph.certificates import RESTRAINED_ASSUMPTION
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(record)
    assert verify_certificate_record(
        record, accepted_assumptions=(RESTRAINED_ASSUMPTION,))
    assert BOUND_ROW not in build_restrained_model().row_index


@pytest.mark.parametrize("k", [4,10,100,23_000_000_000,10**40])
def test_abstract_family(k):
    m,c,b,w = restrained_capacity_problem()
    p = abstract_point(m,k)
    assert m.is_feasible(p), m.violations(p)
    assert not m.phantom_sinks(p)
    assert p["ch:w"] == 2*k+2
    assert p["ch:O"] == 7*k+1


def test_recession_and_literature_slice():
    m,c,b,w = restrained_capacity_problem(published_bound=True)
    k = PUBLISHED_MIN_EXPONENT
    p = abstract_point(m,k)
    q = abstract_point(m,k+2)
    assert m.is_feasible(p), m.violations(p)
    assert m.is_feasible(q), m.violations(q)
    v = m.vector(p)
    d = [b-a for a,b in zip(v,m.vector(q))]
    assert d[m.index["ch:w"]] == 4
    # Each linear constraint must have a permissible homogeneous increment.
    for row in m.rows:
        lhs = sum(d[i]*a for i,a in row.coefficients)
        if row.relation == "=":
            assert lhs == 0, row.identifier
        else:
            assert lhs >= 0, row.identifier
    assert m.is_feasible(abstract_point(m, k+2*10**20))
    with pytest.raises(ValueError):
        abstract_point(m,4)


def test_negative_witnesses():
    m = build_restrained_model()
    for k in (False,0,3,5):
        with pytest.raises(ValueError):
            abstract_point(m,k)
    p = abstract_point(m,4)
    p["ch:w"] += 1
    assert not m.is_feasible(p)
    p = abstract_point(m,4)
    for t in m.types:
        if t.singleton == 3 and not t.ordinary:
            p[x(t)] = 0
    assert "m7a:high-three-count" in m.violations(p)
    with pytest.raises(ValueError):
        build_restrained_model(three_free=True)
