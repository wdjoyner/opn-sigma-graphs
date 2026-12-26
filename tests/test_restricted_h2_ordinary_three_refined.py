"""Author-written independent-style checks of M7b.3b.2."""
import copy
import json
from fractions import Fraction as F
from pathlib import Path
from math import prod

import pytest
from sympy import isprime, primerange

from sigmagraph import restricted_h2_ordinary_three_refined as m
from sigmagraph.restricted_h2_ordinary_three import (
    _regular_sum, build_ordinary_three_model)
from sigmagraph.certificates import (
    M7B3B_PROOF, M7B3B2_PROOF, M7B_CLASSICAL_ASSUMPTION,
    M7B_NIELSEN_ASSUMPTION, verify_certificate_record)


def independent_closure(Q,seeds):
    # Same deterministic expansion order, but separately implemented.
    found=set(seeds)
    visited=set()
    while 7 not in found and len({q for q in found-Q if q%3==1})<=1:
        frontier=sorted(q for q in found if q not in Q|visited
                        and q in m.WITNESSES)
        if not frontier:
            return tuple(sorted(found)),False
        source=frontier[0]
        visited.add(source)
        found |= set(m.WITNESSES[source])
    return tuple(sorted(found)),True


def local_abundancy(q,a):
    return sum(F(1,q**i) for i in range(a+1))


def test_preliminary_and_secondary_exact():
    assert m.preliminary_witnesses() and m.secondary_witnesses()
    assert sum(61**j for j in range(5))==5*131*21491
    assert m.secondary_products()==(F(298124882,145231125),
                                     F(3761292034082,1826833809125))
    assert all(v>2 for v in m.secondary_products())
    assert local_abundancy(3,2)*local_abundancy(5,9)*local_abundancy(13,4)==m.BASE


def test_witnesses_independent():
    assert len(m.WITNESSES)==100 and len(m.CYCLOTOMIC_WITNESSES)==22
    for source,targets in m.WITNESSES.items():
        assert isprime(source)
        assert all(isprime(q) and q%3==1 and
                   (source**2+source+1)%q==0 for q in targets)
    for (source,j),targets in m.CYCLOTOMIC_WITNESSES.items():
        assert isprime(source) and source%15==1 and source!=61
        for q in targets:
            assert isprime(q) and q!=5 and (q-1)%5**j==0
            # Direct cyclotomic evaluation, not the production order test.
            assert sum(pow(source,i*5**(j-1),q) for i in range(5))%q==0
    assert m.verify_witnesses()


def test_complete_independent_finite_replay():
    def eligible(q):
        return q!=61 and q%15==1 and isprime(q)
    def fixed(seed,r):
        Q={13,r}
        targets=set()
        for (source,j),qs in m.CYCLOTOMIC_WITNESSES.items():
            if source==r:
                targets.update(qs)
        seen,dead=independent_closure(Q,Q|set(seed)|targets)
        assert dead
        return seen
    high=[int(r) for r in primerange(17,501) if eligible(r)]
    assert high==[31,151,181,211,241,271,331,421]
    assignments=[(None,r,'chain',fixed((),r)) for r in high]
    first=[]
    lower=0
    for s0 in primerange(11,501):
        s=int(s0)
        if s==13:
            continue
        if m.BASE*local_abundancy(s,2)>2:
            lower+=1
            continue
        seen,dead=independent_closure({13},{13,s})
        assert dead
        first.append((s,seen,dead))
        for r in seen:
            if r!=s and eligible(r):
                assignments.append((s,r,'chain',fixed((s,),r)))
    assert lower==9 and len(first)==81 and len(assignments)==33
    trace=m.replay()
    assert trace['first']==first and trace['assignments']==assignments
    assert trace['stats']=={'first-closure':81,'high-chain':8,
                            'second-chain':25,'seed-lower':9}
    assert trace['survivors']==[]


@pytest.mark.parametrize('seed,r',[((),151),((71,),8715961),
                                    ((113,),991),((421,),59221)])
def test_discovery_survivors_now_close(seed,r):
    assert m.check(r,seed)[0]=='chain'


def test_envelope_crosscheck():
    p,r,labels,A,T=m.envelope()
    assert (p,r,labels)==(503,541,(503,509,521,523))
    assert tuple(primerange(501,524))==labels
    assert next(q for q in primerange(501,600) if q%15==1)==r
    assert A==F(13,9)*F(5,4)*F(13,12)*prod(F(q,q-1) for q in labels)
    assert T==_regular_sum(p,(13,),(r,))
    assert 0<T<1 and A/(1-T)<F(249,125)<2


@pytest.mark.parametrize('params',[{'degree':8},{'degree':12},
    {'grid':10**4},{'slots':5},{'limit':400}])
def test_envelope_sensitivity(params):
    _,_,_,A,T=m.envelope(**params)
    assert T<1 and A<2*(1-T)


def test_record_and_mutation():
    path=Path(__file__).resolve().parents[1]/'notes'/'m7b-3b-2-arithmetic-record.json'
    record=json.loads(path.read_text())
    assert m.verify_record(record)
    for key,val in [('limit',501),('degree',9),('survivors',[[71,8715961]])]:
        bad=copy.deepcopy(record)
        bad[key]=val
        assert not m.verify_record(bad)
    bad=copy.deepcopy(record)
    bad['envelope']['T']='0'
    assert not m.verify_record(bad)


@pytest.mark.parametrize('k',[None,2,3])
def test_model_and_gate(k):
    base=build_ordinary_three_model(eligible_count=k)
    model,c,b,w=m.ordinary_three_refined_problem(eligible_count=k)
    assert model.variables==base.variables
    assert model.rows[:-1]==base.rows
    assert model.verify(c,b,w)
    row=model.rows[-1]
    assert row.rhs==0
    record=model.certificate_record(c,b,w)
    assert verify_certificate_record(record,accepted_assumptions=model.assumptions)
    for assumption in (M7B3B_PROOF,M7B3B2_PROOF,M7B_CLASSICAL_ASSUMPTION,
                       M7B_NIELSEN_ASSUMPTION):
        with pytest.raises(ValueError):
            verify_certificate_record(record,accepted_assumptions=tuple(
                x for x in model.assumptions if x!=assumption))
    bad=copy.deepcopy(record)
    target=next(r for r in bad['rows'] if r['identifier']==row.identifier)
    target['scope']='restricted_opn_necessary_condition'
    with pytest.raises(ValueError):
        verify_certificate_record(bad,accepted_assumptions=model.assumptions)


def test_witness_mutation_after_success_is_rechecked(monkeypatch):
    committed=m.record()
    assert m.verify_witnesses() and m.verify_record(committed)
    # The first successful call must not mask a later invalid witness.
    with monkeypatch.context() as patch:
        patch.setitem(m.WITNESSES,104670301,(7,))
        assert not m.verify_witnesses()
        assert not m.verify_record(committed)
    with monkeypatch.context() as patch:
        patch.setitem(m.CYCLOTOMIC_WITNESSES,(31,1),(13,))
        assert not m.verify_witnesses()
        assert not m.verify_record(committed)
    assert m.verify_witnesses() and m.verify_record(committed)


def test_check_lower_and_survive_diagnostic_branches():
    # Neither input is asserted realizable. 17 has no outgoing entry.
    reason,seen=m.check(541,(17,))
    assert reason=='lower' and seen==(13,17,541)
    reason,seen=m.check(541)
    assert reason=='survive' and seen==(13,541)


@pytest.mark.parametrize('params',[{'slots':7},{'degree':2},{'limit':380}])
def test_weakened_envelope_fails(params):
    _,_,_,A,T=m.envelope(**params)
    assert not A<2*(1-T)


def test_six_slots_still_close():
    _,_,_,A,T=m.envelope(slots=6)
    assert T<1 and A<2*(1-T)


@pytest.mark.parametrize('k',[None,0,1,2,3])
def test_canonical_single_row_helper(k):
    model,c,b,w=m.ordinary_three_refined_problem(eligible_count=k)
    record=model.certificate_record(c,b,w)
    accepted=model.assumptions
    assert m.verify_canonical_certificate(record,eligible_count=k,
                                          accepted_assumptions=accepted)
    assert not m.verify_canonical_certificate(record,eligible_count=k)
    bad=copy.deepcopy(record)
    row=next(r for r in bad['rows'] if r['identifier']==model.rows[-1].identifier)
    row['rhs']='1'
    bad['bound']='1'
    assert not m.verify_canonical_certificate(bad,eligible_count=k,
                                              accepted_assumptions=accepted)
