"""M7b.3a arithmetic, independent replay, exact scoped model checks."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
import copy
import json

import pytest
from sympy import factorint, primerange

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_CLASSICAL_ASSUMPTION,
    M7B_NIELSEN_ASSUMPTION, M7B3_VALUATIONS, M7B3_FOUR_PROOF,
    M7B3_SIX_ZERO_PROOF, verify_certificate_record,
)
from sigmagraph.restricted_h2_refined import build_h2_refined_model
from sigmagraph.restricted_h2_small_v3 import (
    small_v3_record, verify_small_v3_record, verify_four_exclusion,
    verify_six_zero_exclusion, forced_three_factors, regular_tail_sum,
    build_small_v3_model, small_v3_exclusion_problem,
)
from sigmagraph.relaxation import edge, mass, x


def test_arithmetic_record_and_tampering():
    path = Path(__file__).resolve().parents[1]/"notes/m7b-3a-arithmetic-record.json"
    record = json.loads(path.read_text())
    assert record == small_v3_record()
    assert verify_small_v3_record(record)
    assert verify_four_exclusion() and verify_six_zero_exclusion()
    for key in ("four_nodes","four_lower","six_zero_chain","label_cutoff"):
        bad = copy.deepcopy(record)
        bad[key] = None
        assert not verify_small_v3_record(bad)
    assert not verify_small_v3_record(None)
    for f in (2,4,6):
        assert forced_three_factors(f) == factorint((3**(f+1)-1)//2)
    seen = {1093}
    for p, fs in record["six_zero_chain"]:
        assert p in seen
        assert Counter(fs) == factorint(p*p+p+1)
        seen.update(q for q in fs if q != 3)
    assert seen == {1093,398581,1621,32668561,7,13,9631}
    assert Counter(record["six_large_factors"]) == factorint(32668561**2+32668561+1)
    sets = record["chain_labels"]
    assert set(sets["six_left"]) == seen
    assert set(sets["six_right"]) == set(sets["six"]) | {7,13,1693,2309087647}
    assert len(set(sets["six_left"]) | set(sets["six_right"])) == 9
    assert (32668561+1)%19 == 0 and 19 not in seen
    assert factorint(13**2+13+1) == {3:1,61:1}
    assert factorint(61**2+61+1) == {3:1,13:1,97:1}


def test_independent_four_replay():
    # Deliberately different cutoff, SymPy factorization, and no pending
    # abundancy factors in the lower product. The finite proof still closes.
    # All upper factors use distinct labels, with Euler occupying one slot.
    labels = tuple(map(int,primerange(13,2000)))
    stop = sum(p <= 1500 for p in labels)
    I = lambda p,a: F(p**(a+1)-1,(p-1)*p**a)
    lower_base = I(3,4)*I(11,4)
    upper_base = I(3,4)*F(11,10)
    stack = [(0,frozenset({5,7}),(),None,Counter({11:2}))]
    surviving = []
    while stack:
        i, absent, ordinary, euler, inc = stack.pop()
        if absent.intersection(inc) or any(inc[p]>2 for p in ordinary):
            continue
        assigned = absent.union(ordinary)
        if euler is not None:
            assigned = assigned.union((euler,))
        pending = set(inc)-assigned-{3,11}
        u = sum(p%3==1 for p in ordinary)
        count = len(ordinary)+int(euler is not None)
        if (u>4 or u+sum(p%3==1 for p in pending)-int(euler is None)>4
                or len(ordinary)>10 or count+len(pending)>11):
            continue
        known = prod(I(p,2) for p in ordinary)
        if lower_base*known*(I(euler,1) if euler else 1)>2:
            continue
        remaining = labels[i:i+11-count]
        assert len(remaining)==11-count
        upper = (upper_base*known*(F(euler,euler-1) if euler else 1)
                 *prod(F(p,p-1) for p in remaining))
        if upper<2:
            continue
        if i==stop:
            surviving.append((ordinary,euler,pending))
            continue
        p=labels[i]
        if p not in inc:
            stack.append((i+1,absent.union((p,)),ordinary,euler,inc))
        n=inc.copy()
        n.update(factorint(p*p+p+1))
        stack.append((i+1,absent,ordinary+(p,),euler,n))
        if euler is None and p%12==1:
            n=inc.copy()
            n.update({q:v for q,v in factorint(p+1).items() if q!=2})
            stack.append((i+1,absent,ordinary,p,n))
    assert not surviving


def test_both_residue_tail_bound():
    assert regular_tail_sum(0)==0
    assert [regular_tail_sum(k) for k in (1,2,3)] == [
        F(7277663,750000000),F(13991083,225000000),
        F(366052417,1350000000)]
    for k in (-1,True,4):
        with pytest.raises(ValueError):
            regular_tail_sum(k)


@pytest.mark.parametrize("f,k",[(2,None),(2,2),(2,3),(4,None),(4,0),
                                (4,1),(4,2),(6,None),(6,0),(6,1),(6,2)])
def test_exact_fixed_valuation_and_edges(f,k):
    case = "ordinary" if f==2 else "exceptional"
    base=build_h2_refined_model(case,eligible_count=k)
    m=build_small_v3_model(f,eligible_count=k)
    assert m.rows[:len(base.rows)]==base.rows and m.variables==base.variables
    three=[t for t in m.types if t.singleton==3]
    q,v=next(iter(forced_three_factors(f).items()))
    good=[t for t in m.types if t.admits_label(q)]
    for name,terms,rhs,rel in (
        ("three-mass",{mass(t):1 for t in three},f,"="),
        ("three-target",{edge(s,t):1 for s in three for t in good},v,"="),
        ("three-no-other",{edge(s,t):1 for s in three for t in m.types
                           if t not in good},0,"="),
        ("target-count",{x(t):1 for t in good},1,">="),
    ):
        row=m.row_index[m.valuation_prefix+name]
        assert tuple(row.dense())==tuple(m.vector(terms))
        assert (row.rhs,row.relation)==(rhs,rel)
    if f in (2,6):
        labels = ((13,61,97) if f==2 else (1093,398581) if k==1
                  else (1093,398581,1621,32668561))
        row=m.row_index[m.valuation_prefix+"nonordinary-chain"]
        expected={x(t):1 for t in m.types if not t.ordinary
                  and any(t.admits_label(q) for q in labels)}
        assert tuple(row.dense())==tuple(m.vector(expected))
        assert row.rhs==1 and row.relation==">="
    if f==2:
        row=m.row_index[m.valuation_prefix+"euler-two-chain"]
        expected={x(t):1 for t in m.types if not t.ordinary
                  and any(t.admits_label(q) for q in (13,61))}
        for t in m.types:
            if t.special and t.residue%3==2:
                expected[x(t)]=expected.get(x(t),0)-1
        assert tuple(row.dense())==tuple(m.vector(expected))
        assert row.rhs==0 and row.relation==">="
    if f!=4 and not (f==6 and k==0):
        with pytest.raises(ValueError):
            small_v3_exclusion_problem(f,eligible_count=k)


@pytest.mark.parametrize("f,k",[(4,None),(4,1),(6,0)])
def test_exclusion_certificate_scope(f,k):
    m,c,b,w=small_v3_exclusion_problem(f,eligible_count=k)
    assert m.verify(c,b,w)
    assert not m.verify(c,2,w)
    rec=m.certificate_record(c,b,w)
    a=(M7B_CASES["exceptional"],M7B3_VALUATIONS[f])
    if k is not None:
        a+=(M7B_RESIDUES[k],)
    if f==4:
        a+=(M7B3_FOUR_PROOF,M7B_CLASSICAL_ASSUMPTION,M7B_NIELSEN_ASSUMPTION)
    else:
        a+=(M7B3_SIX_ZERO_PROOF,)
    assert verify_certificate_record(rec,accepted_assumptions=a)
    for missing in a:
        with pytest.raises(ValueError,match="acceptance"):
            verify_certificate_record(rec,accepted_assumptions=tuple(v for v in a if v!=missing))
    bad=copy.deepcopy(rec)
    row=next(row for row in bad["rows"] if row["identifier"] in w)
    old=row["identifier"]
    row["identifier"]=old.replace(":4:",":2:") if f==4 else old.replace(":0:",":1:")
    bad["multipliers"][row["identifier"]]=bad["multipliers"].pop(old)
    with pytest.raises(ValueError):
        verify_certificate_record(bad,accepted_assumptions=a)
