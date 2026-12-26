"""Independent f=6 witness checks, exact products and scope regressions."""
from collections import deque
from fractions import Fraction as F
from math import prod
from pathlib import Path
import copy
import json

import pytest
from sympy import isprime, primerange, factorint

from sigmagraph.certificates import (
    M7B_CASES, M7B_RESIDUES, M7B3_VALUATIONS,
    M7B_CLASSICAL_ASSUMPTION, M7B3C_ONE_PROOF,
    M7B3C_TWO_FIVE_PROOF, verify_certificate_record,
)
from sigmagraph.relaxation import x
from sigmagraph.restricted_h2_small_v3 import build_small_v3_model
from sigmagraph.restricted_h2_six import (
    WITNESSES, ONE_SUPPORTS, TWO_CHAIN, SMALL_CHAIN,
    small_prime_labels, padding, closure, euler_closure, upper_one,
    two_lower_products, verify_witnesses, verify_one_exclusion,
    verify_two_five_absence, six_record, verify_six_record,
    build_six_model, six_problem,
)


def test_exact_witnesses_and_record():
    assert len(WITNESSES)==78
    for s,targets in WITNESSES.items():
        assert isprime(s)
        for t in targets:
            assert isprime(t) and t%3==1 and (s*s+s+1)%t==0
    assert verify_witnesses()
    p=Path(__file__).resolve().parents[1]/"notes/m7b-3c-arithmetic-record.json"
    rec=json.loads(p.read_text())
    assert rec==six_record() and verify_six_record(rec)
    assert verify_one_exclusion() and verify_two_five_absence()
    for field in ("schema_version","label_limit","witness_count","one","two","padding"):
        bad=copy.deepcopy(rec)
        bad[field]=None
        assert not verify_six_record(bad)
    bad=copy.deepcopy(rec)
    bad["one"][0]["small_closures"][0].pop()
    assert not verify_six_record(bad)
    assert not verify_six_record([])


def independent_closure(q,seeds,cap):
    # Breadth-first, exact modular witnesses. Do not use production
    # ordering or stop at the first production witness list.
    seen=set(seeds)
    queue=deque(seeds)
    while queue and sum(t%3==1 for t in seen)<=cap:
        s=queue.popleft()
        for t in WITNESSES.get(s,()):
            if t not in seen and t!=q:
                assert isprime(t) and (s*s+s+1)%t==0
                seen.add(t)
                queue.append(t)
    return seen


@pytest.mark.parametrize("q",ONE_SUPPORTS)
def test_independent_closures(q):
    seed=() if q==1093 else (1093,)
    labels=tuple(map(int,primerange(5,201)))
    assert labels==small_prime_labels() and len(labels)==44
    for s in labels:
        # Independent graph traversal, with alternative ordering.
        actual=independent_closure(q,seed+(s,),5)
        assert sum(t%3==1 for t in actual)>5
        assert sum(t%3==1 for t in closure(q,seed+(s,),5))>5
    es=tuple(int(t) for t in factorint(q+1) if t%3==1)
    assert sum(t%3==1 for t in independent_closure(q,seed+es,6))>6
    assert sum(t%3==1 for t in euler_closure(q))>6


def test_large_label_witness_not_a_full_factorization():
    assert WITNESSES[3737657091169]==(181,)
    assert (3737657091169**2+3737657091169+1)%181==0
    # This avoids factoring the enormous divisor sum; no equality
    # with the full factorization is required.


def test_upper_and_lower_products():
    I=lambda p,a: F(p**(a+1)-1,p**a*(p-1))
    pad=tuple(map(int,list(primerange(201,400))[:12]))
    assert padding()==pad
    for q in ONE_SUPPORTS:
        exact=I(3,6)*F(q,q-1)*F(5,4)*prod(F(t,t-1) for t in pad)
        assert exact==upper_one(q)<2
    assert two_lower_products()==(I(3,6)*I(5,1)*I(7,2),
                                   I(3,6)*I(5,2)*I(17,2)*I(19,2))
    assert two_lower_products()==(F(41534,19845),F(1321064287,633798675))
    assert all(t>2 for t in two_lower_products())


@pytest.mark.parametrize("high",SMALL_CHAIN)
@pytest.mark.parametrize("euler",TWO_CHAIN)
def test_two_five_disjunction_independently(high,euler):
    # All residue-one targets except the chosen high and Euler
    # labels are ordinary. Start with the required 1093 and 31
    # and the Euler p+1 factors, which must divide N.
    assert high%4==3 and euler%12==1
    Q={high,euler}
    present={5,1093,31}|(set(factorint(euler+1))-{2,3})
    todo=deque(p for p in present if p not in Q)
    expanded=set()
    while todo:
        p=todo.popleft()
        if p in expanded:
            continue
        expanded.add(p)
        if 7 in present or {17,19}<=present:
            break
        for t in WITNESSES.get(p,()):
            if t not in present:
                present.add(t)
                if t not in Q:
                    todo.append(t)
    assert 7 in present or {17,19}<=present


@pytest.mark.parametrize("k",[None,0,1,2])
def test_model_preserves_old_rows(k):
    base=build_small_v3_model(6,eligible_count=k)
    m=build_six_model(eligible_count=k)
    assert m.variables==base.variables and m.rows[:len(base.rows)]==base.rows
    assert len(m.rows)==len(base.rows)+int(k in (1,2))


def test_singleton_five_row():
    m=build_six_model(eligible_count=2,prime_cuts=(6,7,8))
    row=m.rows[-1]
    assert row.relation=="=" and row.rhs==0
    terms={x(t):1 for t in m.types if t.singleton==5}
    assert terms and tuple(row.dense())==tuple(m.vector(terms))
    coarse=build_six_model(eligible_count=2)
    assert not coarse.rows[-1].coefficients


@pytest.mark.parametrize("k",[1,2])
def test_certificate_and_scope(k):
    m,c,b,w=six_problem(eligible_count=k)
    assert m.verify(c,b,w) and not m.verify(c,b+1,w)
    a=(M7B_CASES["exceptional"],M7B3_VALUATIONS[6],M7B_RESIDUES[k])
    a+=((M7B3C_ONE_PROOF,M7B_CLASSICAL_ASSUMPTION) if k==1
        else (M7B3C_TWO_FIVE_PROOF,))
    rec=m.certificate_record(c,b,w)
    assert verify_certificate_record(rec,accepted_assumptions=a)
    for omitted in a:
        with pytest.raises(ValueError):
            verify_certificate_record(rec,accepted_assumptions=tuple(t for t in a if t!=omitted))
    old=next(iter(w))
    for new in (old.replace(":6:",":4:"),old.replace(f":{k}:",":all:"),
                old.replace(f":{k}:",f":{3-k}:"),old+"-unknown"):
        bad=copy.deepcopy(rec)
        row=next(r for r in bad["rows"] if r["identifier"]==old)
        row["identifier"]=new
        bad["multipliers"][new]=bad["multipliers"].pop(old)
        with pytest.raises(ValueError):
            verify_certificate_record(bad,accepted_assumptions=a)
    bad=copy.deepcopy(rec)
    row=next(r for r in bad["rows"] if r["identifier"]==old)
    row["scope"]=("restricted_opn_necessary_condition" if k==1 else "imported_literature_result")
    with pytest.raises(ValueError):
        verify_certificate_record(bad,accepted_assumptions=a)


@pytest.mark.parametrize("k",[None,0,3,True,"1"])
def test_invalid_problem_slice(k):
    with pytest.raises(ValueError):
        six_problem(eligible_count=k)
