"""Regression tests for the exact M7b.3b.3 arithmetic (not a referee report)."""
from collections import Counter
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import copy
import json

import pytest

from sigmagraph import restricted_h2_residue_one as m

Q_LIST = ((13, 7), (13, 19), (13, 127), (97, 7))
EXPECTED = {
    (13,7): (241, (11,)), (13,19): (483, (23,29)),
    (13,127): (419, (29,47)), (97,7): (28, ()),
}


def trial_prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def trial_factors(n):
    out = Counter()
    for d in range(2,isqrt(n)+1):
        if d*d > n:
            break
        while n%d == 0:
            out[d] += 1
            n //= d
    if n > 1:
        out[n] += 1
    return out


def direct_order(q,s):
    return next(d for d in range(1,s) if pow(q,d,s)==1)


def abundance(q,a):
    return Fraction(sum(q**j for j in range(a+1)), q**a)


@pytest.mark.parametrize('Q', Q_LIST)
def test_regular_bound(Q):
    # Independent enumeration by total degree, and a closed form for
    # the infinite tail of the bivariate geometric series.
    p,r = Q
    B = 10**6
    x,y = (Fraction(isqrt(B*B//q)+1,B) for q in Q)
    assert x*x*p > 1 and y*y*r > 1 and x != y
    solutions=[]
    for d in range(1,17):
        for i in range(d+1):
            n=p**i*r**(d-i)
            v=isqrt(4*n-3)
            if v*v==4*n-3 and (v-1)//2 >= 5 and (v-1)//2%6==5:
                solutions.append((i,d-i,(v-1)//2))
    tail=(x**18/(1-x)-y**18/(1-y))/(x-y)
    expected=Fraction(36,25)*tail+sum(abundance(s,2)-1 for _,_,s in solutions)
    actual_solutions,actual=m.regular_bound(Q)
    assert not actual_solutions and not solutions
    assert actual==expected and 0<actual<Fraction(1,10**6)


@pytest.mark.parametrize('Q', Q_LIST)
def test_orders_and_suppliers(Q):
    p,r=Q
    for s in range(11,301):
        if s%3!=2 or not trial_prime(s):
            continue
        d,h=direct_order(p,s),direct_order(r,s)
        assert (m.order(p,s),m.order(r,s))==(d,h)
        # Check an entire index period instead of using the parity rule.
        period=4*(s-1)
        expected=tuple((q,order) for q,order,indices in
                       ((p,d,range(2,period+1,4)),(r,h,range(1,period+1,2)))
                       if any((sum(pow(q,j,s) for j in range(n)))%s==0 for n in indices))
        assert m.suppliers(p,r,s)==expected


@pytest.mark.parametrize('Q', Q_LIST)
def test_search_regression(Q):
    stats,leaves=m.replay(Q)
    nodes,high=EXPECTED[Q]
    assert stats['nodes']==nodes
    assert sorted(t for leaf in leaves for t,v in leaf['status'] if v==m.HIGH and t%3==2)==list(high)
    assert all(Fraction(leaf['lower'])<=2 and
               Fraction(leaf['finite_upper'])>=2*(1-m.regular_bound(Q)[1]) for leaf in leaves)
    for leaf in leaves:
        assert Fraction(leaf['lower'])==prod(abundance(q, {1:2,2:4,3:1}[v]) for q,v in leaf['status'])


def test_independent_witness_replay():
    for p,r,s,d,seeds,edges in m.EXCLUSIONS:
        assert direct_order(p,s)==d and direct_order(r,s)%2==0
        assert (p**d-1)%s==0 and (p**d-1)%(s*s)!=0
        seen={q for q,v in m.root(p,r).items() if v}|{s}
        for t in seeds:
            assert trial_prime(t) and sum(p**i for i in range(d))%t==0
            seen.add(t)
        for q,targets in edges:
            assert q in seen and q not in (3,p,r,s)
            for t in targets:
                assert trial_prime(t) and (q*q+q+1)%t==0
                seen.add(t)
        assert len({q for q in seen if q%3==1 and q not in (p,r)})>=3
        assert m.witness((p,r,s,d,seeds,edges))['min_index_valuation']==3


def test_chain_facts():
    for q,targets in m.chain_facts().items():
        q=int(q)
        assert Counter(targets)==trial_factors(q*q+q+1)


def test_pinned_record_and_mutations(monkeypatch):
    path=Path(__file__).resolve().parents[1]/'notes'/'m7b-3b-3-arithmetic-record.json'
    record=json.loads(path.read_text())
    assert path.read_text() == json.dumps(m.record(), indent=2) + '\n'
    assert m.verify_record(record)
    assert not record['unresolved']
    bad=copy.deepcopy(record)
    bad['cases'][0]['stats']['nodes']+=1
    assert not m.verify_record(bad)
    bad=copy.deepcopy(record)
    bad['cases'][0]['regular_bound']='0'
    assert not m.verify_record(bad)
    # Removing a witness must not silently discard a finite-search leaf.
    monkeypatch.setattr(m,'EXCLUSIONS',m.EXCLUSIONS[1:])
    partial=m.record()
    assert partial['unresolved'] and not m.verify_record(partial)
    assert not m.verify_record(record)


def test_invalid_witness():
    p,r,s,d,seeds,edges=m.EXCLUSIONS[0]
    with pytest.raises(ValueError):
        m.witness((p,r,s,d,(17,),edges))
    with pytest.raises(ValueError):
        m.witness((p,r,s,d,seeds,()))
    with pytest.raises(ValueError):
        m.witness((p,r,s,d,seeds,((30941,(17,)),)))


def test_smaller_cutoff_does_not_imply_exclusion():
    _,leaves=m.replay((13,19),100)
    # At least one retained leaf has a different or undetermined high label.
    assert any(not any(t in (23,29) and v==m.HIGH for t,v in leaf['status']) for leaf in leaves)


def test_secondary_paper_proof_arithmetic():
    # The report gives the deductions; this checks only the numerical
    # premises, not the coverage of those deductions.
    for q,targets in ((31,(3,331)),(331,(3,7,5233))):
        assert trial_factors(q*q+q+1)==Counter(targets)
    assert trial_factors(62)==Counter((2,31))
    assert trial_factors(14)==Counter((2,7))
    assert trial_factors(98)==Counter((2,7,7))
    # Case B: Euler 61, high residue-one prime 31 or 331;
    # then high 97 with 13 and 61 ordinary.
    base=abundance(3,2)*abundance(5,4)*abundance(13,2)
    B1=base*abundance(61,1)*abundance(31,4)
    B2=base*abundance(61,1)*abundance(31,2)*abundance(331,4)
    B3=base*abundance(61,2)*abundance(97,4)
    assert B1==Fraction(298124882,145231125)>2
    assert B2==Fraction(3761292034082,1826833809125)>2
    assert B3==Fraction(69861591041,34795658125)>2
    # Case C, k=3, Euler 61 and the two high primes 31 and 19.
    C=abundance(3,2)*abundance(13,2)*abundance(61,1)*abundance(31,4)*abundance(7,2)*abundance(19,4)
    assert C==Fraction(262550300210,130162330753)>2

@pytest.mark.parametrize('parameter,value', [('LIMIT',100), ('DEGREE',8), ('GRID',10**5)])
def test_record_runtime_parameters(monkeypatch, parameter, value):
    # Defaults must be resolved when the replay runs, not on import.
    pinned = m.record()
    monkeypatch.setattr(m, parameter, value)
    diagnostic = m.record()
    assert diagnostic[parameter.lower()] == value
    for Q, case in zip(Q_LIST, diagnostic['cases']):
        solutions, T = m.regular_bound(Q, m.DEGREE, m.GRID)
        stats, leaves = m.replay(Q, m.LIMIT, degree=m.DEGREE, grid=m.GRID)
        assert case['regular_solutions'] == solutions
        assert case['regular_bound'] == str(T)
        assert case['stats'] == stats and case['leaves'] == leaves
    assert diagnostic != pinned
    if parameter == 'LIMIT':
        assert diagnostic['unresolved']
    else:
        assert any(a['regular_bound'] != b['regular_bound']
                   for a,b in zip(diagnostic['cases'], pinned['cases']))
    assert not m.verify_record(diagnostic) and not m.verify_record(pinned)
