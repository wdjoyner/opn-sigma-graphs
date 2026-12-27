"""Author regressions for M7b.3b.5b."""
from fractions import Fraction as F
from pathlib import Path
import copy
import json

import pytest
from sympy import factorint, primerange, nextprime

from sigmagraph import restricted_h2_case_c_euler97 as m


@pytest.fixture(scope='module')
def result():
    return m.record()


def test_seed_coverage():
    c,s,f = m.seed_data(1000)
    want = {int(q) for q in primerange(11,1001) if q%3==1 and q not in (13,19,61,97,127)}
    seeds = []
    for t in primerange(11,1001):
        if t%3!=2:
            continue
        fs = factorint(t*t+t+1)
        if 13 in fs or fs.get(61,0)>1:
            continue
        rest = set(fs)-{7,97,61}
        assert rest  # no free seed in production
        if len(rest)==1:
            u = rest.pop()
            if u not in (7,13,19,61,97,127):
                want.add(u)
                seeds.append((int(t),int(u),fs.get(61,0)))
    assert c==sorted(want) and s==seeds and not f
    assert len(c)==109 and len(s)==39 and max(c)==830833
    assert (47,37,1) in s and (257,1087,1) in s


def test_capacity_and_base():
    assert factorint(13**2+13+1)=={3:1,61:1}
    assert factorint(61**2+61+1)=={3:1,13:1,97:1}
    assert factorint(3**2+3+1)=={13:1}
    assert m.base()==F(65863,35136)
    assert factorint(98)=={2:1,7:2}


def test_all_large(result):
    r=result['all_large'];q=r['q'];assert q==int(nextprime(1000))==1009
    assert r['solutions']==[]
    A,T=F(r['A']),F(r['T'])
    assert r['closed'] and 0<T<1 and A<2*(1-T)
    assert A/(1-T)<F(19945,10000)
    assert not m.all_large(1000,16,10**6,[(11,0)])['closed']


def test_finite_rows(result):
    rows=m.finite_rows(*m.seed_data(1000),1000,16,10**6)
    assert len(rows)==109 and m.digest(rows)==result['finite_sha256']
    assert all(r['closed'] and F(r['A'])<2*(1-F(r['T'])) for r in rows)
    worst=max(rows,key=lambda r:F(r['A'])/(1-F(r['T'])))
    assert worst['s']==307 and F(worst['A'])/(1-F(worst['T']))<F(19998,10000)
    assert next(r for r in rows if r['s']==37)['irregular_floor']==47
    assert next(r for r in rows if r['s']==1087)['irregular_floor']==257


@pytest.mark.parametrize('s,nodes',[(13,29),(61,23)])
def test_special(s,nodes,result):
    r=next(r for r in result['special'] if r['s']==s)
    assert r['stats']['nodes']==nodes and not r['leaves']
    assert sum(v for k,v in r['stats'].items() if k!='nodes')==(nodes+1)//2


def test_scope_and_pinning(result,monkeypatch):
    assert result['complete_euler97'] and not result['complete_case_c'] and not result['unresolved']
    assert m.verify_record(result,accepted_premises=m.PREMISES)
    assert not m.verify_record(result)
    for key,value in [('complete_case_c',True),('complete_euler97',False),('candidates',[]),('seeds',[]),('finite_sha256','0'*64),('special',[]),('limit',100)]:
        b=copy.deepcopy(result);b[key]=value
        assert not m.verify_record(b,accepted_premises=m.PREMISES)
    monkeypatch.setattr(m,'SPECIAL',(13,))
    assert not m.verify_record(result,accepted_premises=m.PREMISES)


def test_weaker_parameters():
    r=m.record(100,4,10**6,11)
    assert not r['complete_euler97'] and r['unresolved']
    assert not m.verify_record(r,accepted_premises=m.PREMISES)


def test_record_bytes(result):
    path=Path(__file__).resolve().parents[1]/'notes'/'m7b-3b-5b-arithmetic-record.json'
    assert path.read_text()==json.dumps(result,sort_keys=True,separators=(',',':'))+'\n'
