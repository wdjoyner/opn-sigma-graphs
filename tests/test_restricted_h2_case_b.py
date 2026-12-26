"""Author regressions; independent full replay is requested from the referee."""
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import copy
import json
import pytest
from sigmagraph import restricted_h2_case_b as m


def trial_prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def test_preliminary_and_last():
    assert sum(61**j for j in range(5)) == 5*131*21491
    assert sum(13**j for j in range(5)) == 30941
    for q,ts in m.preliminary().items():
        assert trial_prime(int(q))
        assert all(trial_prime(t) and (int(q)**2+int(q)+1)%t == 0 for t in ts)
    assert 1250 == 2*5**4 and 1249%5 == 4
    assert sum(1249**j for j in range(10))%11 == 0
    assert 11**2+11+1 == 7*19
    assert m.last(1249,61) and m.last(1249,13) is None


@pytest.mark.parametrize('r,L,slots,counts,n', [(13,1000,7,{'7':68,'I':25,'U':70},39),
                                               (61,2000,5,{'7':91,'I':30,'U':176},70)])
def test_replay_and_envelope(r,L,slots,counts,n):
    case=m.replay(r,L,16,10**6,trace=True)
    assert case['first_counts']==counts and len(case['candidates'])==n
    assert not case['unresolved']
    pad=case['envelope']['padding']; assert len(pad)==slots
    assert pad==[q for q in range(L+1,pad[-1]+1) if trial_prime(q)]
    p0=pad[0]; B=10**6
    x,y=(F(isqrt(B*B//q)+1,B) for q in (r,p0))
    C=F((p0+1)**2,p0*p0); z0=F(p0+1,p0*p0)
    tail=(x**18/(1-x)-y**18/(1-y))/(x-y)
    low=sum(min(z0,C*x**i*y**(d-i)) for d in range(1,17) for i in range(d))
    for i in range(1,17):
        n=4*r**i-3; u=isqrt(n); t=(u-1)//2
        if u*u==n and u%2 and t>=p0 and t%6==5: low+=F(t+1,t*t)
    A=F(13,9)*F(5,4)*F(r,r-1)*(F(183,169) if r==61 else 1)*prod(F(q,q-1) for q in pad)
    assert F(case['envelope']['T'])==low+C*tail
    assert F(case['envelope']['A'])==A<2*(1-low-C*tail)
    # Validate every emitted factor witness, chain membership, and terminal test.
    for p,seeds,row,final in [(None,[q],row,None) for q,row in case['first']]+case['second']:
        seen=set(seeds)|({13} if r==61 else set())
        if p:
            assert all((p+1)%q==0 for q in seeds)
        for q,ts in row['edges']:
            assert q in seen and q not in (3,5,r,p)
            assert all((q*q+q+1)%t==0 and m.prime(t) for t in ts)
            seen.update(ts)
        assert sorted(seen)==row['seen']
        if row['reason']=='7': assert 7 in seen
        elif row['reason']=='U': assert sum(q%3==1 for q in seen-{3,5,r,p})>2
        elif row['reason']=='I': assert F(row['lower'])>2
        else: assert p==1249 and r==61 and final


def test_pinned_record():
    path=Path(__file__).resolve().parents[1]/'notes/m7b-3b-4-arithmetic-record.json'
    data=json.loads(path.read_text())
    assert path.read_text()==json.dumps(m.record(),sort_keys=True,separators=(',',':'))+'\n'
    assert not m.verify_record(data)
    assert not m.verify_record(data,accepted_premises=m.PREMISES[:-1])
    assert m.verify_record(data,accepted_premises=m.PREMISES)
    for key,value in [('scope','all OPNs'),('degree',15),('extra',{}),('cases',[])]:
        bad=copy.deepcopy(data); bad[key]=value
        assert not m.verify_record(bad,accepted_premises=m.PREMISES)
    bad=copy.deepcopy(data); bad['cases'][0]['envelope']['closed']=1
    assert not m.verify_record(bad,accepted_premises=m.PREMISES)


def test_unresolved_and_invalid_witnesses(monkeypatch):
    assert m.replay(13,100,16,10**6)['unresolved']
    monkeypatch.setattr(m,'EXTRA',{})
    assert m.record()['cases'][0]['unresolved']
    monkeypatch.setattr(m,'EXTRA',{7668337:(17,)})
    with pytest.raises(ValueError): m.targets(7668337)


def test_trial_factor_boundary():
    for q,ts in m.EXTRA.items():
        assert all(trial_prime(t) and (q*q+q+1)%t==0 for t in ts)
    assert m.factors(156297611269)==(156297611269,)
    assert m.factors(3*156297611269)==(3,156297611269)
    assert m.factors(2**20*3**4)==(2,3)
