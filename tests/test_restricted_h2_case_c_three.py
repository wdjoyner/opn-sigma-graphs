"""Author regressions for the partial M7b.3b.5a arithmetic replay."""
from fractions import Fraction as F
from math import isqrt, prod
from pathlib import Path
import copy
import json

import pytest
from sigmagraph import restricted_h2_case_c_three as m

EXPECTED = (51,19,35,69,29,5,17,1)


def abundance(q,a=2):
    return F(q**(a+1)-1,(q-1)*q**a)


@pytest.mark.parametrize('Q,nodes',list(zip(m.FIXED,EXPECTED)))
def test_fixed_support(Q,nodes):
    row=m.replay(Q,500,16,10**6)
    assert row['stats']['nodes']==nodes
    assert not row['leaves']
    assert sum(v for k,v in row['stats'].items() if k!='nodes')==(nodes+1)//2


@pytest.mark.parametrize('Q',m.FIXED)
def test_regular_bound(Q):
    # Independent enumeration by total degree; verify all prefix solutions.
    B=10**6
    x=tuple(F(isqrt(B*B//q)+1,B) for q in Q)
    assert all(0<z<1 and z*z*q>1 for q,z in zip(Q,x))
    assert all((z-F(1,B))**2*q<=1 for q,z in zip(Q,x))
    expected=[]
    prefix=F(1)
    for d in range(1,17):
        for i in range(d+1):
            for j in range(d-i+1):
                v=(i,j,d-i-j)
                n=prod(q**a for q,a in zip(Q,v))
                prefix+=prod(z**a for z,a in zip(x,v))
                # Solve t^2+t+1=n by bisection rather than discriminant.
                lo,hi=0,isqrt(n)+1
                while lo<hi:
                    t=(lo+hi)//2
                    if t*t+t+1<n:lo=t+1
                    else:hi=t
                if lo*lo+lo+1==n and lo>=11 and lo%6==5 and lo%5:
                    expected.append((v,lo))
    got,T=m.regular_bound(Q,16,B)
    assert sorted(got)==sorted(expected)
    assert T==F(144,121)*(1/prod(1-z for z in x)-prefix)
    assert 0<T<F(1,10**6)
    special={(97,7,19):[((0,1,1),11)],(97,19,61):[((0,4,1),2819)]}
    assert expected==special.get(Q,[])


def test_paper_facts_and_residual():
    facts=m.paper_facts()
    for q,fs in facts['factors'].items():
        assert prod(fs)==int(q)**2+int(q)+1
        assert all(f>=2 and all(f%d for d in range(2,isqrt(f)+1)) for f in fs)
    assert 62==2*31 and 98==2*7**2 and 14==2*7
    assert F(facts['p61_lower'])==abundance(3)*abundance(13)*abundance(61,1)*abundance(31,4)*abundance(7)*abundance(19,4)>2
    for row in facts['outside']:
        H=set(row['high']); O={7,13}-H
        for q in sorted(O):
            O.update(t for t in m.factors(m.phi3(q)) if t!=3 and t not in H)
        assert set(row['ordinary'])<=O and len(row['ordinary'])==3
    assert len(m.remaining()['euler_outside_A0']['high_pairs'])==6
    assert m.remaining()['euler97']['high_contains']==7


def test_record_and_negative_cases():
    path=Path(__file__).resolve().parents[1]/'notes'/'m7b-3b-5a-arithmetic-record.json'
    expected=json.loads(path.read_text())
    assert path.read_text()==json.dumps(m.record(),sort_keys=True,separators=(',',':'))+'\n'
    assert m.verify_record(expected,accepted_premises=m.PREMISES)
    assert not m.verify_record(expected)
    for i in range(len(m.PREMISES)):
        assert not m.verify_record(expected,accepted_premises=m.PREMISES[:i]+m.PREMISES[i+1:])
    for key,value in [('scope','all OPNs'),('complete_case_c',True),('remaining',{}),('cases',[]),('limit',11)]:
        bad=copy.deepcopy(expected);bad[key]=value
        assert not m.verify_record(bad,accepted_premises=m.PREMISES)
    bad=copy.deepcopy(expected);bad['cases'][0]['transcript_sha256']='0'*64
    assert not m.verify_record(bad,accepted_premises=m.PREMISES)
    assert not m.verify_record(None,accepted_premises=m.PREMISES)


def test_cutoff_and_parameters(monkeypatch):
    assert m.replay(m.FIXED[0],11,16,10**6)['leaves']
    monkeypatch.setattr(m,'LIMIT',11)
    diag=m.record()
    assert diag['limit']==11 and any(c['leaves'] for c in diag['cases'])
    assert not m.verify_record(diag,accepted_premises=m.PREMISES)
    for bad in [(m.FIXED[0],10,16,10**6),(m.FIXED[0],500,-1,10**6),(m.FIXED[0],500,16,1),((13,7,19),500,16,10**6)]:
        with pytest.raises(ValueError):m.replay(*bad)
