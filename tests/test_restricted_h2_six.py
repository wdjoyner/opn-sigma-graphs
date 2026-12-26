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
    M7B3C_TWO_FIVE_PROOF, M7B3C_TWO_PROOF, verify_certificate_record,
)
from sigmagraph.relaxation import x
from sigmagraph.restricted_h2_small_v3 import build_small_v3_model
from sigmagraph.restricted_h2_six import (
    WITNESSES, ONE_SUPPORTS, TWO_CHAIN, SMALL_CHAIN,
    small_prime_labels, padding, closure, euler_closure, upper_one,
    two_lower_products, verify_witnesses, verify_one_exclusion,
    verify_two_five_absence, six_record, verify_six_record,
    build_six_model, six_problem, EULER_WITNESSES, SEVEN_CHAIN,
    SMALL_SURVIVORS, seven_replay, two_small_replay, two_envelopes,
    verify_two_exclusion,
)


def test_exact_witnesses_and_record():
    assert len(WITNESSES)==90 and len(EULER_WITNESSES)==38
    for s,targets in WITNESSES.items():
        assert isprime(s)
        for t in targets:
            assert isprime(t) and t%3==1 and (s*s+s+1)%t==0
    for p,targets in EULER_WITNESSES.items():
        assert isprime(p) and p%12==1
        assert all(isprime(q) and (p+1)%q==0 for q in targets)
    assert verify_witnesses()
    p=Path(__file__).resolve().parents[1]/"notes/m7b-3c-arithmetic-record.json"
    rec=json.loads(p.read_text())
    assert rec==six_record() and verify_six_record(rec)
    assert verify_one_exclusion() and verify_two_five_absence() and verify_two_exclusion()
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
    assert len(m.rows)==len(base.rows)+(k if k in (1,2) else 0)


def test_singleton_five_row():
    m=build_six_model(eligible_count=2,prime_cuts=(6,7,8))
    row=m.row_index["m7b3c:6:2:five-absent"]
    assert row.relation=="=" and row.rhs==0
    terms={x(t):1 for t in m.types if t.singleton==5}
    assert terms and tuple(row.dense())==tuple(m.vector(terms))
    coarse=build_six_model(eligible_count=2)
    assert not coarse.row_index["m7b3c:6:2:five-absent"].coefficients


@pytest.mark.parametrize("k,name",[(1,"one-exclusion"),(2,"five-absent"),(2,"two-exclusion")])
def test_certificate_and_scope(k,name):
    m,c,b,w=six_problem(eligible_count=k,name=name)
    assert m.verify(c,b,w) and not m.verify(c,b+1,w)
    a=(M7B_CASES["exceptional"],M7B3_VALUATIONS[6],M7B_RESIDUES[k])
    a+=((M7B3C_ONE_PROOF,M7B_CLASSICAL_ASSUMPTION) if k==1
        else (M7B3C_TWO_FIVE_PROOF,) if name=="five-absent" else (M7B3C_TWO_PROOF,))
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


def complete_closure(Q,seeds):
    # Full closure, no early stopping. Alternate ordering is irrelevant
    # to membership in the least closed set of this finite witness graph.
    seen=set(seeds)
    todo=deque(seeds)
    while todo:
        p=todo.popleft()
        if p in Q:
            continue
        for q in WITNESSES.get(p,()):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def contradiction(Q,seen,forbidden):
    return bool(seen&forbidden) or len({t for t in seen-Q if t%3==1})>6


def test_independent_seven_branch():
    # Directly include all actual factors of Euler p+1, not just the
    # production witness list; 1009 forces 5 and cannot be Euler.
    assert (1009+1)%5==0
    assert set(TWO_CHAIN).isdisjoint(SEVEN_CHAIN)
    for p in TWO_CHAIN+(313,):
        for h in SEVEN_CHAIN if p in TWO_CHAIN else TWO_CHAIN:
            Q={p,h}
            seen=complete_closure(Q,{1093,7}|(set(factorint(p+1))-{2,3}))
            assert contradiction(Q,seen,{5})
    assert len(seven_replay())==32 and all(t[-1] for t in seven_replay())


def test_independent_small_branch_coverage():
    # Full closure of the first graph instead of stopping at the first
    # contradiction. This may enlarge the second-label candidate set.
    # A fixed Q then uses the full closure with independently factored
    # p+1; any remaining assignments must be among the four pinned ones.
    cases=set()
    candidate_count=0
    for s in map(int,primerange(11,201)):
        for q in TWO_CHAIN:
            seen=complete_closure({q},{1093,s})
            assert contradiction({q},seen,{5,7})
            for t in seen-{q,s,5,7}:
                if t%3!=1:
                    continue
                for p,h in ((q,t),(t,q)):
                    if p%4!=1:
                        continue
                    candidate_count+=1
                    # If t was not needed in the production first closure,
                    # then ignoring t may already yield a contradiction;
                    # using all of p+1 is valid for all these candidates.
                    Q={p,h}
                    final=complete_closure(Q,{1093,s,p,h}|(set(factorint(p+1))-{2,3}))
                    if not contradiction(Q,final,{5,7}):
                        cases.add((s,p,h))
    assert candidate_count>=1236
    assert cases<=set(SMALL_SURVIVORS)
    assert two_small_replay()==(1236,(),SMALL_SURVIVORS)


def test_independent_tail_and_envelopes():
    # Independent product-of-geometric-series and exponent vector
    # calculation using exact Fractions, not production tail code.
    from itertools import product
    from math import isqrt
    B=10**6
    D=10
    p=211
    primes=list(map(int,primerange(201,500)))[:18]
    base=F(1093,729)*prod(F(t,t-1) for t in primes)
    for (lo,hi),(A,T),want in zip(((13,1093),(1093,3348577)),
            two_envelopes(),(base*F(13,12)*F(1093,1092),
                base*F(1093,1092)*F(3348577,3348576)*prod(
                    F(t*t+t+1,t*t) for t in (13,61,97)))):
        assert A==want
        rs=[F(isqrt(B*B//t)+1,B) for t in (lo,hi)]
        assert all(r*r*t>1 and r<1 for r,t in zip(rs,(lo,hi)))
        C=F(p+1,p)**2
        z=F(p+1,p*p)
        weights=[prod(r**a for r,a in zip(rs,aa))
                 for aa in product(range(D+1),repeat=2) if 0<sum(aa)<=D]
        exact=sum(min(z,C*w) for w in weights)+C*(
            prod(1/(1-r) for r in rs)-1-sum(weights))
        assert T==exact and T<1 and A<2*(1-T)


@pytest.mark.parametrize("q",ONE_SUPPORTS)
def test_k1_slot_and_cutoff_margin(q):
    # Referee sensitivity diagnostics; these do not replace the
    # installed R<=2 premise or its twelve-slot production record.
    def envelope(cutoff,slots):
        ps=tuple(map(int,primerange(cutoff+1,500)))[:slots]
        assert len(ps)==slots
        return F(1093,729)*F(q,q-1)*F(5,4)*prod(F(p,p-1) for p in ps)
    assert envelope(200,12)==upper_one(q)
    assert envelope(200,16)<2
    assert envelope(200,17)>2
    assert envelope(150,12)>2


def test_k2_envelope_margin():
    # Bound the slack from 2 by rational comparisons, not floats.
    for A,T in two_envelopes():
        assert T<1
        assert A<F(182,100)*(1-T)
        assert A>F(180,100)*(1-T)


def test_initial_chain_exact_factor_sets_not_partial_table():
    # Section 2 uses full factorizations from M7b.3a. The production
    # witness table deliberately records only 7 at these two sources.
    assert WITNESSES[1621]==(7,)
    assert WITNESSES[32668561]==(7,)
    assert factorint(1621**2+1621+1)=={3:1,7:1,13:1,9631:1}
    assert factorint(32668561**2+32668561+1)=={
        3:1,7:1,13:1,1693:1,2309087647:1}
    labels=set(TWO_CHAIN)|((set(factorint(1621**2+1621+1)) |
                            set(factorint(32668561**2+32668561+1)))-{3})
    assert len(labels)==9
