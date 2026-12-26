"""M7b.3b exact records, independent arithmetic replay and scope checks."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt, prod
from pathlib import Path
import copy
import json

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS, M7B3B_PROOF,
    M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION,
    verify_certificate_record,
)
from sigmagraph.relaxation import mass, x
from sigmagraph.restricted_h2_small_v3 import build_small_v3_model
from sigmagraph.restricted_h2_ordinary_three import (
    CASES, DEGREE, SCALE, _regular_sum, elementary_products,
    two_record, verify_two_record, replay, build_ordinary_three_model,
    ordinary_three_problem,
)


def test_record_and_tampering():
    p = Path(__file__).resolve().parents[1]/"notes/m7b-3b-arithmetic-record.json"
    rec = json.loads(p.read_text())
    assert rec==two_record() and verify_two_record(rec)
    assert [c["nodes"]["nodes"] for c in rec["cases"]]==[776,4617,11,10,4677,6505]
    assert all(not c["survivors"] for c in rec["cases"])
    for field in ("degree","scale","elementary","cases"):
        bad=copy.deepcopy(rec)
        bad[field]=None
        assert not verify_two_record(bad)
    bad=copy.deepcopy(rec)
    bad["cases"][0]["nodes"]["nodes"]+=1
    assert not verify_two_record(bad)
    assert not verify_two_record(None)
    assert elementary_products()==(F(20191,10075),F(494,245))
    assert factorint(13+1)=={2:1,7:1}
    assert factorint(5*5+5+1)=={31:1}
    assert (5**6-1)//4%7==0


@lru_cache(maxsize=None)
def independent_tail(p,known,unknown,degree=DEGREE,scale=SCALE):
    # Independent vector enumeration, not the author's recursive routine.
    # Use the same rational rounding grid to check the recorded tree.
    q=known+unknown
    r=tuple(F(isqrt(scale*scale//v)+1,scale) for v in q)
    # Check each rational rounded reciprocal square root exactly.
    assert all(v*t*t>1 for v,t in zip(q,r))
    C=F(p+1,p)**2
    total=F(0)
    head=F(0)
    for a in product(range(degree+1),repeat=len(q)):
        if sum(a)>degree:
            continue
        weight=prod(t**i for t,i in zip(r,a))
        head+=weight
        if not any(a):
            continue
        if any(a[len(known):]):
            total+=min(F(p+1,p*p),C*weight)
        else:
            n=prod(t**i for t,i in zip(q,a))
            root=isqrt(4*n-3)
            s=(root-1)//2
            if s>=p and s%6==5 and s*s+s+1==n:
                total+=F(s+1,s*s)
    return total+C*(prod(1/(1-t) for t in r)-head)


@pytest.mark.parametrize("p,known,unknown",[
    (5,(),(7,13)),(101,(7,13),()),(307,(13,),(313,)),
    (2003,(13,61),(2017,)),(1009,(13,61),()),
])
def test_tail_reconstructed(p,known,unknown):
    assert _regular_sum(p,known,unknown)==independent_tail(p,known,unknown)
    # Bounded actual source sum for one concrete completion. This is
    # only a diagnostic, not proof of the analytic infinite tail.
    support=set(known+unknown)
    actual=sum(F(s+1,s*s) for s in primerange(p,10000) if s%6==5
               and set(factorint(s*s+s+1))<=support)
    assert actual<=_regular_sum(p,known,unknown)


def independent_replay(case, *, degree=DEGREE, scale=SCALE,
                       slot_extra=0, tail_multiplier=1, u_extra=0,
                       cutoff=None):
    # Iterative search with SymPy, independently enumerated tail vectors,
    # independent status sets and separate local upper/lower products.
    name,k,e2,L=case
    if cutoff is not None:
        L=cutoff
    U=2-int(e2)+u_extra
    ps=tuple(map(int,primerange(5,L+1000)))
    stop=sum(p<=L for p in ps)
    I=lambda p: F(p**3-1,(p-1)*p*p)
    sq={p:Counter(factorint(p*p+p+1)) for p in ps[:stop]}
    eu={p:Counter({q:v for q,v in factorint(p+1).items() if q!=2})
        for p in ps[:stop]}
    stack=[(0,frozenset(),(),(),None,Counter({13:1}))]
    counts=Counter()
    while stack:
        i,absent,ordinary,high,euler,inc=stack.pop()
        counts["nodes"]+=1
        es=() if euler is None else (euler,)
        nonord=high+es
        q=tuple(sorted(v for v in nonord if v%3==1))
        o1=tuple(v for v in ordinary if v%3==1)
        if (len(high)>2 or len(o1)>U or len(q)>k
                or len(nonord)-len(q)>3-k or inc[3]>2):
            counts["budget"]+=1
            continue
        if absent.intersection(inc):
            counts["absent"]+=1
            continue
        if any(inc[v]>2 for v in ordinary):
            counts["capacity"]+=1
            continue
        assigned=absent.union(ordinary,high,es)
        pending=set(inc)-assigned-{3}
        forced={v for v in pending if v%3==1}
        if len(forced)+len(o1)+len(q)>U+k:
            counts["pending"]+=1
            continue
        base=F(13,9)*prod(I(v) for v in ordinary)
        lo=base*prod(I(v) for v in high)*prod(1+F(1,v) for v in es)
        lo*=prod(1+F(1,v) if euler is None and v%4==1 else I(v)
                 for v in pending)
        if lo>2:
            counts["lower"]+=1
            continue
        slots=3-len(nonord)+3*U-len(o1)-sum(inc[v] for v in o1)+slot_extra
        extra=tuple(v for v in ps[i:] if v not in forced)[:slots-len(forced)]
        assert len(extra)==slots-len(forced)
        up=base*prod(F(v,v-1) for v in high)
        up*=prod(F(6,5) if name=="euler5-exp1" else F(v,v-1) for v in es)
        up*=prod(F(v,v-1) for v in tuple(forced)+extra)
        p=ps[i]
        if up<2:
            unknown=tuple(v for v in ps[i:] if v%3==1)[:k-len(q)]
            T=tail_multiplier*independent_tail(p,q,unknown,degree,scale)
            if T<1 and up<2*(1-T):
                counts["upper"]+=1
                continue
        if i==stop:
            counts["survive"]+=1
            continue
        # Build allowed statuses independently from the author's recursion.
        allowed={0,1,2,3}
        if p in inc:
            allowed.discard(0)
        if p==5:
            if name=="euler2-not5":
                allowed.discard(3)
            if name=="euler5-exp1":
                allowed.intersection_update({3})
            if name.endswith("ordinary5"):
                allowed.intersection_update({1})
            if name.endswith("no5no7"):
                allowed.intersection_update({0})
        if p==7 and name.endswith("no5no7"):
            allowed.intersection_update({0})
        if len(high)==2 or ((e2 or k==3) and p%3==2):
            allowed.discard(2)
        if euler is not None or p%4!=1 or (p%3==2)!=e2:
            allowed.discard(3)
        if p%3==1 and len(o1)==U:
            allowed.discard(1)
        if 0 in allowed:
            stack.append((i+1,absent.union((p,)),ordinary,high,euler,inc))
        if 1 in allowed:
            stack.append((i+1,absent,ordinary+(p,),high,euler,inc+sq[p]))
        if 2 in allowed:
            stack.append((i+1,absent,ordinary,high+(p,),euler,inc))
        if 3 in allowed:
            stack.append((i+1,absent,ordinary,high,p,inc+eu[p]))
    return counts


@pytest.mark.parametrize("case",CASES)
def test_independent_branch_replay(case):
    counts=independent_replay(case)
    assert not counts["survive"]
    assert tuple(sorted(counts.items()))==replay(case)[0]


@pytest.mark.parametrize("k",[None,0,1,2,3])
def test_model_extension_and_row_content(k):
    base=build_small_v3_model(2,eligible_count=k)
    m=build_ordinary_three_model(eligible_count=k)
    assert m.rows[:len(base.rows)]==base.rows
    assert m.variables==base.variables
    assert len(m.rows)==len(base.rows)+4+int(k==3)
    e2=[t for t in m.types if t.special and t.residue%3==2]
    terms={mass(t):1 for t in e2}
    terms.update({x(t):-9 for t in e2})
    row=m.row_index[m.two_prefix+"euler2-minexp"]
    assert tuple(row.dense())==tuple(m.vector(terms))
    assert row.rhs==0 and row.relation==">="


def test_refined_label_rows_and_certificates():
    # Isolate prime 5 with a singleton interval; default coarse
    # types cannot express its absence precisely.
    m=build_ordinary_three_model(eligible_count=2,prime_cuts=(6,7,8))
    ts=m.types
    expected={
        "ordinary5-absent":({x(t):1 for t in ts if t.ordinary and t.singleton==5},0,"="),
        "contains5or7":({x(t):1 for t in ts if t.admits_label(5) or t.admits_label(7)},1,">="),
        "euler2-five":({x(t):-1 for t in ts if t.special and t.residue%3==2
                        and not t.admits_label(5)},0,">="),
    }
    assert expected["ordinary5-absent"][0] and expected["euler2-five"][0]
    for name,(terms,rhs,rel) in expected.items():
        row=m.row_index[m.two_prefix+name]
        assert tuple(row.dense())==tuple(m.vector(terms))
        assert (row.rhs,row.relation)==(rhs,rel)


@pytest.mark.parametrize("name,k",[("ordinary5-absent",2),("contains5or7",None),
                                  ("euler2-five",2),("euler2-minexp",2),
                                  ("contains7",3)])
def test_scope_and_mutations(name,k):
    m,c,b,w=ordinary_three_problem(name,eligible_count=k)
    assert m.verify(c,b,w) and not m.verify(c,b+1,w)
    a=(M7B_CASES["ordinary"],M7B3_VALUATIONS[2])
    if k is not None:
        a+=(M7B_RESIDUES[k],)
    if name!="ordinary5-absent":
        a+=(M7B3B_PROOF,M7B_CLASSICAL_ASSUMPTION,M7B_NIELSEN_ASSUMPTION)
    rec=m.certificate_record(c,b,w)
    assert verify_certificate_record(rec,accepted_assumptions=a)
    for omitted in a:
        with pytest.raises(ValueError,match="acceptance"):
            verify_certificate_record(rec,accepted_assumptions=tuple(t for t in a if t!=omitted))
    for new in ("m7b3b:4:all:"+name,"m7b3b:2:all:unknown",
                "m7b3b:2:9:"+name):
        bad=copy.deepcopy(rec)
        row=next(r for r in bad["rows"] if r["identifier"] in w)
        old=row["identifier"]
        row["identifier"]=new
        bad["multipliers"][new]=bad["multipliers"].pop(old)
        with pytest.raises(ValueError):
            verify_certificate_record(bad,accepted_assumptions=a)


# These deliberately weaker or alternate parameters are diagnostics, not
# alternative installed certificates. Each surviving leaf is unresolved.
# Adapted from the referee's reported experiments; not his test file.
SUBSTANTIVE_CASES = (CASES[0], CASES[1], CASES[4], CASES[5])


def test_pinned_parameters():
    assert (DEGREE, SCALE)==(10,10**6)
    assert tuple(c[3] for c in CASES)==(1000,2000,300,300,300,300)


@pytest.mark.parametrize("options,expected",[
    (dict(degree=6,scale=10**4),2),
    (dict(u_extra=1),3),
    (dict(degree=12),0),
])
def test_referee_parameter_sensitivity(options,expected):
    counts=[independent_replay(c,**options) for c in SUBSTANTIVE_CASES]
    assert sum(bool(c["survive"]) for c in counts)==expected


def test_slot_and_tail_sensitivity():
    assert independent_replay(CASES[1],slot_extra=2)["survive"]>0
    for case in CASES[4:]:
        assert independent_replay(case,tail_multiplier=3)["survive"]>0


@pytest.mark.parametrize("cutoff,unresolved",[(1000,3),(1200,3),(1500,2),
                                               (1800,0),(3000,0)])
def test_euler5_cutoff_sensitivity(cutoff,unresolved):
    counts=independent_replay(CASES[1],cutoff=cutoff)
    assert counts["survive"]==unresolved
    if cutoff==3000:
        assert tuple(sorted(counts.items()))==replay(CASES[1])[0]


@pytest.mark.parametrize("p,known,lower,actual",[
    (5,(),(7,13),(13,31)),
    (5,(),(7,13,19),(7,13,31)),
    (101,(),(7,13),(19,61)),
    (101,(7,13),(103,),(103,)),
    (101,(13,),(19,31),(31,61)),
    (1009,(19,61),(),()),
    (2003,(13,61),(2017,),(2029,)),
    (307,(13,),(313,),(337,)),
])
def test_tail_dominates_actual_larger_support(p,known,lower,actual):
    # Enumerate prime sources directly and repeatedly divide F(s) by the
    # actual support. This does not use exponent-vector enumeration or
    # integer factorization, and the actual unknown labels can differ
    # from the lower labels in the upper envelope.
    from sympy import isprime
    assert len(lower)==len(actual)
    assert all(b<=q for b,q in zip(lower,actual))
    support=known+actual
    assert len(support)==len(set(support))
    assert all(isprime(q) and q%3==1 for q in support)
    total=F(0)
    for s in map(int,primerange(p,400001)):
        if s%6!=5:
            continue
        n=s*s+s+1
        for q in support:
            while n%q==0:
                n//=q
        if n==1:
            total+=F(s+1,s*s)
    assert total<=_regular_sum(p,known,lower)
    # F(5)=31, F(191)=7*13^2*31, F(2819)=19^4*61.
    # These checks ensure several cases have genuine positive terms.
    if (p,known,actual) in ((5,(),(13,31)),(5,(),(7,13,31)),
                           (101,(),(19,61)),(1009,(19,61),())):
        assert total>0


def test_default_partition_vacuity():
    m=build_ordinary_three_model(eligible_count=3)
    for name in ("ordinary5-absent","euler2-five"):
        row=m.row_index[m.two_prefix+name]
        assert not row.coefficients and row.rhs==0
    for name in ("contains5or7","euler2-minexp","contains7"):
        assert m.row_index[m.two_prefix+name].coefficients
