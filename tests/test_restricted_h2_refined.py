"""M7b.2 exact finite arithmetic, independent expansion and scope tests."""
import copy
import json
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_NIELSEN_ASSUMPTION,
    M7B_CLASSICAL_ASSUMPTION, M7B2_ABUNDANCY_ASSUMPTION,
    verify_certificate_record,
)
from sigmagraph.restricted_h2 import (
    build_h2_model, h2_capacity_problem, h2_abstract_point,
)
from sigmagraph.restricted_h2_refined import (
    tail_sum_bound, three_free_maxima, three_free_abundancy_record,
    verify_three_free_abundancy_record, build_h2_refined_model,
    three_free_exclusion_problem, size_order_problem, size_order_point,
)


def test_independent_small_support_maxima():
    # Independent primality/factorization via SymPy, rather than author
    # trial division. Integer comparisons to exact reported maxima.
    small = [p for p in primerange(5,2001) if p%3==2]
    assert len(small)==153
    factors = {p:tuple(sorted(factorint(p*p+p+1))) for p in small}
    relevant = {p:S for p,S in factors.items() if len(S)<=3}
    # Compute padding independently from primes in increasing order.
    padding = []
    for residue in (1,7):
        padding.extend([p for p in primerange(7,100) if p%12==residue][:3])
    candidates = sorted(set(padding).union(*map(set,relevant.values())))
    assert len(candidates)==163
    numerators, denominators = {},{}
    for p,S in relevant.items():
        numerators[S] = numerators.get(S,1)*(p*p+p+1)
        denominators[S] = denominators.get(S,1)*p*p
    assert len(numerators)==146
    for result in three_free_maxima():
        k=result.k
        factor=prod((F(p,p-1) for p in (5,11)[:3-k]),start=F(1))
        target=result.small_product/factor
        equality=[]
        count=0
        for S in combinations(candidates,k):
            if all(p%12!=1 for p in S):
                continue
            count+=1
            # Enumerate sub-supports using bit masks, independent grouping.
            n=prod(S); d=prod(p-1 for p in S)
            for mask in range(1,1<<k):
                V=tuple(S[j] for j in range(k) if (mask>>j)&1)
                n*=numerators.get(V,1); d*=denominators.get(V,1)
            assert n*target.denominator <= d*target.numerator
            if n*target.denominator==d*target.numerator:
                equality.append(S)
        assert count==result.checked_supports
        assert result.maximizing_support in equality
    assert factorint(191*191+191+1)=={7:1,13:2,31:1}


def test_exact_tail_and_record():
    expected = [F(7277663,1500000000),F(13991083,450000000),
                F(366052417,2700000000)]
    # Independent finite geometric distribution via convolution:
    # coefficients of (1+r+...+r^9)^k up to degree nine.
    r=F(2,5)
    for k,t in enumerate(expected,1):
        a=[F(1)]+[F(0)]*9
        for _ in range(k):
            a=[sum(a[i]*r**(j-i) for i in range(j+1))
               for j in range(10)]
        count=sum(v/r**j for j,v in enumerate(a))-1
        want=count*F(2001,4000000)+2*(F(5,3)**k-sum(a))
        assert want==t==tail_sum_bound(k)
    p=Path(__file__).resolve().parents[1]/"notes/m7b-2-three-free-arithmetic-record.json"
    rec=json.loads(p.read_text())
    assert rec==three_free_abundancy_record()
    assert verify_three_free_abundancy_record(rec)
    assert all(m.abundancy_upper < F(19,10) for m in three_free_maxima())
    for field in ("small_sources","source_cutoff","degree_cutoff","eligible_candidates"):
        bad=copy.deepcopy(rec);bad[field]+=1
        assert not verify_three_free_abundancy_record(bad)
    for field in ("small_product","tail_sum","abundancy_upper"):
        bad=copy.deepcopy(rec);bad["cases"][0][field]="0"
        assert not verify_three_free_abundancy_record(bad)
    assert not verify_three_free_abundancy_record(None)
    for k in (True,0,4):
        with pytest.raises(ValueError):
            tail_sum_bound(k)


@pytest.mark.parametrize("k",[None,0,1,2,3])
def test_three_free_scope_and_preservation(k):
    base, c0, b0, w0=h2_capacity_problem("absent",eligible_count=k)
    m,c,b,w=three_free_exclusion_problem(eligible_count=k)
    assert m.rows[:len(base.rows)]==base.rows and m.variables==base.variables
    assert m.verify(c0,b0,w0)
    assert c==m.vector({}) and b==1 and m.verify(c,b,w)
    assert not m.verify(c,2,w)
    rec=m.certificate_record(c,b,w)
    a=(M7B_CASES["absent"],)
    if k is not None:
        a+=(M7B_RESIDUES[k],)
    with pytest.raises(ValueError,match="acceptance"):
        verify_certificate_record(rec,accepted_assumptions=a)
    assert verify_certificate_record(rec,accepted_assumptions=a+(
        M7B2_ABUNDANCY_ASSUMPTION,))
    row=next(r for r in rec["rows"] if r["identifier"].endswith(":abundancy-exclusion"))
    row["identifier"]=row["identifier"].replace(":absent:",":ordinary:")
    with pytest.raises(ValueError):
        verify_certificate_record(rec,accepted_assumptions=a+(M7B2_ABUNDANCY_ASSUMPTION,))


@pytest.mark.parametrize("k,n,step",[(0,7,2),(1,4,2)])
def test_size_order_exact_points_and_ray(k,n,step):
    m,c,b,w=size_order_problem(k)
    assert m.verify(c,b,w)
    assert not m.verify(c,2,w)
    base=build_h2_model("exceptional",eligible_count=k)
    assert m.rows[:len(base.rows)]==base.rows
    if k==1:
        old=h2_abstract_point(base,n)
        assert base.is_feasible(old)
        assert m.violations(old)==(m.prefix+"residue-one-exit",)
    p,q=[m.vector(size_order_point(m,j)) for j in (n,n+step)]
    for pt in (p,q,m.vector(size_order_point(m,n+2*10**30))):
        assert not m.phantom_sinks(pt)
        for r in m.rows:
            v=sum(F(a)*pt[i] for i,a in r.coefficients)
            assert (v==r.rhs if r.relation=="=" else v>=r.rhs),r.identifier
    d=[v-u for u,v in zip(p,q)]
    assert d[m.index["ch:S"]]>0 and m.phantom_sinks(d)
    for r in m.rows:
        v=sum(F(a)*d[i] for i,a in r.coefficients)
        assert (v==0 if r.relation=="=" else v>=0),r.identifier
    rec=m.certificate_record(c,b,w)
    a=(M7B_CASES["exceptional"],M7B_RESIDUES[k],M7B_NIELSEN_ASSUMPTION)
    if k==1:
        a+=(M7B_CLASSICAL_ASSUMPTION,)
    assert verify_certificate_record(rec,accepted_assumptions=a)
    for missing in a:
        with pytest.raises(ValueError,match="acceptance"):
            verify_certificate_record(rec,accepted_assumptions=tuple(
                v for v in a if v!=missing))


def test_other_slices_are_unchanged():
    for case,k in (("ordinary",None),("exceptional",None),("exceptional",2)):
        base=build_h2_model(case,eligible_count=k)
        m=build_h2_refined_model(case,eligible_count=k)
        assert m.rows==base.rows and m.variables==base.variables
    with pytest.raises(ValueError):
        size_order_problem(2)
