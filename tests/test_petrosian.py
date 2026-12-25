"""M6.1: exact implications, independent row arithmetic, and obstructions."""
from fractions import Fraction as F
import json
from pathlib import Path
from dataclasses import replace

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph import CyclotomicBlowup
from sigmagraph.clayton_hansen import clayton_hansen_problem
from sigmagraph.euler_capacity import euler_capacity_problem, count_witness
from sigmagraph.petrosian import (
    COMBINED_ROW, RESIDUE_ROW, CONDITIONAL_ROW, petrosian_problem,
    certificate_record, conditional_problem, count_direction, typed_point)
from sigmagraph.relaxation import Scope
from sigmagraph.certificates import verify_sparse_certificate


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def recession(model,d):
    """Independent homogeneous feasibility check; no numerical solver."""
    d=model.vector(d)
    for row in model.rows:
        v=sum(a*d[i] for i,a in row.coefficients)
        assert v>=0 and (row.relation!="=" or v==0), row.identifier


@pytest.mark.parametrize("free", [False,True])
@pytest.mark.parametrize("retain", [False,True])
@pytest.mark.parametrize("options", [{}, {"levels": ()},
    {"nonspecial_fixed": 6, "special_fixed": 5},
    {"modulus": 24, "prime_cuts": (6,7)}])
def test_typed_dual_preserves_base(free,retain,options):
    base=euler_capacity_problem if retain else clayton_hansen_problem
    old,oc,ob,ow=base(three_free=free,**options)
    m,c,b,w=petrosian_problem(three_free=free,retain_m6=retain,**options)
    assert m.variables==old.variables and m.rows[:len(old.rows)]==old.rows
    assert b==(-69 if free else -141) and m.verify(c,b,w)
    assert m.verify(oc,ob,ow)
    assert not m.verify(c,b+1,w)
    assert not m.verify(c,b,{**w,COMBINED_ROW:0})
    assert not m.verify(c,b,{**w,COMBINED_ROW:-1})
    assert all(r.scope!=Scope.CONJECTURAL for r in m.rows)
    assert not any(r.rhs==b and r.dense()==c for r in m.rows)


@pytest.mark.parametrize("free", [False,True])
@pytest.mark.parametrize("retain", [False,True])
def test_compact_published_and_retained_optimal(free,retain):
    m,c,b,w=petrosian_problem(three_free=free,typed=False,retain_m6=retain)
    p=m.vector(count_witness(three_free=free))
    d=m.vector(count_direction(three_free=free))
    assert m.verify(c,b,w) and m.is_feasible(p)
    recession(m,d)
    assert dot(c,p)==b and dot(c,d)==0
    assert d[m.index["ch:w"]]==1
    assert d[m.index["ch:O"]]==(F(78,29) if free else F(75,28))
    assert m.is_feasible(tuple(a+1000*z for a,z in zip(p,d)))
    # Independent check: K+ is the sum of (5.18),(5.19) minus AE and B.
    expected=[a+b for a,b in zip(m.row_index["ch:5.18"].dense(),
                                   m.row_index["ch:5.19"].dense())]
    expected[m.index["ch:AE"]]-=1
    expected[m.index["ch:B"]]-=1
    assert tuple(expected)==m.row_index[COMBINED_ROW].dense()


@pytest.mark.parametrize("free", [False,True])
@pytest.mark.parametrize("retain", [False,True])
def test_default_typed_optimum_and_ray(free,retain):
    m,c,b,w=petrosian_problem(three_free=free,retain_m6=retain)
    p=m.vector(typed_point(m,1))
    p2=m.vector(typed_point(m,2))
    assert m.is_feasible(p),m.violations(p)
    assert m.is_feasible(p2),m.violations(p2)
    assert not m.phantom_sinks(p)
    assert not m.phantom_sinks(p2)
    assert dot(c,p)==dot(c,p2)==b
    d=tuple(z-a for a,z in zip(p,p2))
    recession(m,d)
    assert dot(c,d)==0 and d[m.index["ch:w"]]>0
    assert m.is_feasible(tuple(a+100*z for a,z in zip(p,d)))


@pytest.mark.parametrize("free", [False,True])
def test_json(free):
    mode="three-free" if free else "unconditional"
    path=Path(__file__).resolve().parents[1]/"notes"/f"petrosian-{mode}-certificate.json"
    j=json.loads(path.read_text(encoding="utf-8"))
    assert j==certificate_record(three_free=free,commit_sha="7a108182a291a06d398f9a4cccb5535a55b1092e")
    rows=[(r["relation"],r["coefficients"],r["rhs"]) for r in j["rows"]]
    w=[j["multipliers"].get(r["identifier"],"0") for r in j["rows"]]
    assert verify_sparse_certificate(rows,j["objective"],j["bound"],w)
    assert not verify_sparse_certificate(rows,j["objective"],int(j["bound"])+1,w)


@pytest.mark.parametrize("free", [False,True])
@pytest.mark.parametrize("retain", [False,True])
@pytest.mark.parametrize("l", [F(0),F(1,4),F(1,2),F(1),F(7,5),F(2)])
def test_conditional_dual_and_compact_ray(free,retain,l):
    m,c,b,w=conditional_problem(l,three_free=free,retain_m6=retain)
    p=m.vector(count_witness(three_free=free))
    d=m.vector(count_direction(three_free=free,lam=l))
    scale,slope,bound=((29+2*l,78+6*l,-69-6*l) if free else
                       (28+10*l,75+27*l,-141-51*l))
    assert c==m.vector({"ch:O":scale,"ch:w":-slope}) and b==bound
    assert m.verify(c,b,w,allow_conjectural=True)
    assert m.is_feasible(p)
    recession(m,d)
    assert dot(c,p)==b and dot(c,d)==0
    assert d[m.index["ch:w"]]==1
    assert d[m.index["ch:O"]]==slope/scale
    if l:
        assert m.row_index[CONDITIONAL_ROW].scope==Scope.CONJECTURAL
        with pytest.raises(ValueError,match="conjectural"):
            m.verify(c,b,w)
        with pytest.raises(ValueError,match="conjectural"):
            m.certificate_record(c,b,w)
        assert not m.verify(c,b,{**w,CONDITIONAL_ROW:0},allow_conjectural=True)
    else:
        assert CONDITIONAL_ROW not in m.row_index


@pytest.mark.parametrize("l", [-1, F(5,2), 0.5, True])
def test_reject_invalid_lambda(l):
    with pytest.raises(ValueError):
        conditional_problem(l)


@pytest.mark.parametrize("free",[False,True])
def test_conditional_typed_implication(free):
    m,c,b,w=conditional_problem(F(1,2),three_free=free,typed=True)
    assert m.verify(c,b,w,allow_conjectural=True)
    with pytest.raises(ValueError):
        m.verify(c,b,w)
    # No claim of typed conditional optimality.


def test_arithmetic_obstructions_from_manuscript():
    # Section 10: two potential image units, repeated or distinct.
    for p,expected in [(521,{31:2,283:1}),
                       (119747,{31:1,307:1,1506721:1})]:
        assert isprime(p) and factorint(p*p+p+1)==expected
    assert isprime(5) and isprime(17)
    assert 5*5+5+1==31 and 17*17+17+1==307
    # Five C2 sources have the same largest target (CH example).
    for p,a,b in [(120587,73,11743),(269561,787,5443),
                  (324143,1873,3307),(473117,1093,12073),
                  (833033,4801,8521)]:
        assert isprime(p) and p%3==2
        assert factorint(p*p+p+1)=={a:1,b:1,16963:1}
        assert max(a,b)<16963
    # Section 16: largest-factor injectivity fails at Phi_5.
    for p,fs in [(24979,[11,41,131,151,119981,363731]),
                 (44491,[5,2221,17881,54251,363731])]:
        assert isprime(p) and factorint(sum(p**i for i in range(5)))=={q:1 for q in fs}
        assert max(fs)==363731


def test_fresh_largest_factor_sample():
    singles=set()
    two=[]
    for p in primerange(5,30000):
        f=factorint(p*p+p+1)
        n=sum(f.values())
        if n==1:
            singles.update(f)
        if n==2:
            two.append(max(f))
    assert not singles.intersection(two)


def test_nonperfect_diagnostic_not_automatically_feasible():
    m,_,_,_=petrosian_problem(three_free=True)
    p=m.aggregate_internal(CyclotomicBlowup(3541*59**2))
    assert p[m.index["ch:AE"]]==1
    # Even a valid local A-to-E incidence does not certify perfection.
    assert not m.is_feasible(p)
