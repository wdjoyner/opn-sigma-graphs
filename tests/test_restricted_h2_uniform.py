"""M7b.6 author tests, including direct congruence and squarefree sums."""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations
import json
from math import prod
from pathlib import Path

import pytest
from sympy import primerange, factorint

from sigmagraph import restricted_h2_uniform as u

notes = Path(__file__).parents[1]/'notes'
V, P, O = [json.loads((notes/f'm7b-{file}.json').read_text())
           for file in ('6-arithmetic-record', '5-arithmetic-record', '4-sieve')]
simple = u.ext.prior.SIEVE_PREMISES


def test_gates():
    assert not u.verify_sieve(V, P)
    assert not u.verify_sieve(V, {}, accepted_premises=simple)
    assert u.verify_sieve(V, P, accepted_premises=simple)
    assert not u.verify_bound(V, P, O, accepted_premises=simple)
    assert u.verify_bound(u.record(), u.ext.record(), u.ext.prior.sieve_record(),
                          accepted_premises=u.t.PREMISES)
    excluded = set(V['uniform']+P['uniform']+O['excluded'])
    assert len(excluded) == 46
    assert [n for n in range(163, 224, 2) if all(n % d for d in excluded)] == [
        169, 197, 199, 211, 213, 223]
    assert V['bounded'] == [13, 71, 103, 197, 199, 211]


@pytest.mark.parametrize('field', list(V))
def test_truncated(monkeypatch, field):
    v = deepcopy(V)
    del v[field]
    monkeypatch.setattr(u, 'record', lambda: v)
    assert not u.verify_sieve(v, P, accepted_premises=simple)


def test_layers(monkeypatch):
    for q in u.LAYERS[163]:
        assert u.t.replay([q])['live']
    assert u.t.replay([383, 311713])['live']
    assert sum(sum(row['counts'].values()) for row in V['layers'].values()) == 1363
    with monkeypatch.context() as m:
        m.setitem(u.ORDERS, 5227348213873, (1, u.ORDERS[5227348213873][1]))
        with pytest.raises(ValueError):
            u.layers()
    monkeypatch.setitem(u.LAYERS, 163, (7,))
    with pytest.raises(ValueError):
        u.layers()


def test_support():
    assert sum(s['trials'] for s in V['scans']) == 2131
    assert set(V['five']) == {'2111', '9851', '797161'}
    assert V['small'] == [41, 383, 839, 1093, 1097, 1217, 1483]
    support = {3, *V['small'], *(s['high'] for s in V['scans'])}
    assert [p for p in primerange(13, 1501) if p%4 == 1
            and set(factorint((p+1)//2)) <= support] == [17, 53, 1237]
    assert {q for q in primerange(7, 1501) if q%3 == 1} - {
        q for q, _, _ in V['upper']['roots']} == {349, 619, 1093, 1237, 1483}


def test_padding_and_rounding():
    v = V['upper']
    allowed = {349, 619, 1093, 1237, 1483}
    roots, values = u.padding(allowed, 10**7, 150000)
    assert [list(r) for r in roots] == v['roots']
    for q, a, b in roots:
        assert [j for j in range(q) if (j*j+j+1)%q == 0] == [a, b]
    assert values[:500] == [p for p in primerange(1501, values[499]+1)
                            if all((p*p+p+1)%q for q, _, _ in roots)]
    assert values[-1] == 9558191 and u.t.digest(values) == v['padding']
    a = 10**18
    for s in values:
        a += -(-a//(s-1))
    assert a == v['rounded']
    assert F(v['tail']) == F(5216715, 621008912)
    assert F('1.99547') < F(v['bound']) < F('1.99548')
    assert F(v['margin']) + F(v['bound']) == 2
    with pytest.raises(ValueError):
        u.padding(allowed, 2000, 1000)


def exact_sum(D, omit):
    total = F(0)
    for n in range(1, D+1):
        factors = factorint(n)
        if all(e == 1 for e in factors.values()):
            total += prod(F(3, q-3) if q%3 == 1 and q not in omit else F(1, q-1)
                          for q in factors)
    return total


@pytest.mark.parametrize('k', range(3))
def test_exchange_and_roundoff(k):
    D = 79
    sums = [exact_sum(D, Q) for Q in combinations(
        [q for q in primerange(2, D+1) if q%3 == 1], k)]
    result = u.finite_sieve(10000, D, k)
    assert 0 <= min(sums)*u.SCALE-result['scaled_G'] < 2*D
    assert result['rough'] >= (10000+2*D**2)//min(sums)
    assert u.finite_sieve(10**10, 10000, k) == V['finite'][k]


@pytest.mark.parametrize('args', [(0, 0), (1, 2), (20, 7, 3), (20, 7, True)])
def test_invalid(args):
    with pytest.raises(ValueError):
        u.finite_sieve(*args)


def test_constants():
    assert F(1, 4)*F(3, 5)*F(2, 3)*F(72, 91)**2 > F(1, 16)
    assert F(9, 8)*16/F(44, 100)**2 + F(288, 2**12) < 94
