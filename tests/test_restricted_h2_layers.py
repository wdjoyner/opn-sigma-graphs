"""Author checks for M7b.4."""
from copy import deepcopy
from fractions import Fraction as F
import json
from math import prod
from pathlib import Path

import pytest
from sympy import isprime, primerange

from sigmagraph import restricted_h2_layers as m


@pytest.fixture(scope='module')
def data():
    return json.loads((Path(__file__).parents[1]/'notes/m7b-4-arithmetic-record.json').read_text())


def test_gate(data):
    assert m.digest(data) == '062ace8e6ac2f12f4db98688d6567d04c2042eaab5dd4552212e9f63644678c8'
    assert m.verify_record(data, accepted_premises=data['premises'])
    assert not m.verify_record(data)
    for missing in m.PREMISES:
        assert not m.verify_record(data, accepted_premises=set(m.PREMISES)-{missing})


@pytest.mark.parametrize('field', ['layers', 'gaps', 'upper', 'conclusion', 'limit'])
def test_regenerated_omissions(data, monkeypatch, field):
    altered = deepcopy(data)
    if field == 'layers':
        del altered[field]['9']
    elif field == 'gaps':
        del altered[field]['43']['survivors']['41']
    elif field == 'upper':
        altered[field]['padding'].pop()
    elif field == 'limit':
        altered[field] = 799
    else:
        altered[field] = 'H>=3'
    monkeypatch.setattr(m, 'record', lambda: altered)
    for value in (data, altered):
        assert not m.verify_record(value, accepted_premises=m.PREMISES)


@pytest.mark.parametrize('key,value', [('LIMIT', 799), ('CAP', 79), ('DEGREE', 9),
                                       ('GAPS', {}), ('LAYERS', {}), ('PREMISES', ())])
def test_parameters(data, monkeypatch, key, value):
    monkeypatch.setattr(m, key, value)
    assert not m.verify_record(data, accepted_premises=data['premises'])


def test_all_witnesses(data, monkeypatch):
    original = m.witnesses
    checked = set()

    def check(n):
        factors, rest = original(n)
        if n not in checked:
            assert prod(factors)*rest == n and rest >= 1
            assert all(isprime(q) for q in factors)
            checked.add(n)
        return factors, rest

    monkeypatch.setattr(m, 'witnesses', check)
    assert json.loads(m.canonical(m.record())) == data
    for d, row in data['layers'].items():
        assert all(isprime(q) for q in row['labels'])
        assert prod(row['labels'])*row['unused'] == (3**int(d)-1)//2
    assert 757**2+758 in checked
    assert 3737657091169**2+3737657091170 in checked


def test_cover(data):
    banned = [9, 11, 15, 17, 19, 21, 23, 25, 29, 31, 35, 37, 39, 41, 47, 49, 53]
    assert data['excluded'] == banned
    assert all(data['layers'][str(d)]['live'] == [] for d in banned)
    assert [n for n in range(9, 59, 2) if all(n % d for d in banned)] == [13, 43]
    assert data['layers']['9']['counts'] == {'split': 129, 'abundant': 31, 'capacity': 5}
    assert data['layers']['13']['live'] == [[797161, 398581, []], [0, 797161, []]]
    assert data['layers']['43']['live'] == [[0, 431, []]]
    assert data['bounded'] == [13, 43] and data['residual'] == []
    for d, r in [('13', 797161), ('43', 431)]:
        g = data['gaps'][d]
        assert g['high'] == r and r % 5 == 1
        assert prod(g['fifth'])*g['unused'] == (r**5-1)//(r-1)
        assert g['five']['live'] == []
        assert g['seeds'] == len(list(primerange(5, 801))) == 137
        assert set(g['survivors']) == {'41', '383'}
        assert g['partial'] and g['survivors']['383'][0][0] > 800


def test_independent_envelope(data):
    row = data['upper']
    primes = list(primerange(801, 4000))[:240]
    assert primes == row['padding']
    base = F(3, 2)*F(13, 12)*F(431, 430)*prod(F(q*q+q+1, q*q) for q in [41, 383])
    base *= prod(F(q, q-1) for q in primes)
    L = primes[0]
    x, y, c = F(7, 25), F(1, 20), F(L+1, L)**2
    assert 13*x*x > 1 and 431*y*y > 1
    weights = [c*x**i*y**j for i in range(9) for j in range(9-i)]
    tail = c/(1-x)/(1-y)-sum(weights)+sum(min(w, F(L+1, L*L)) for w in weights[1:])
    assert tail == F(row['tail']) < 1
    assert F(row['upper']) == base/(1-tail) < 2
    assert F(row['margin']) == 2-base/(1-tail)
    assert F(data['lower_margin']) == F(6709373156805655300254202441, 214886783492639700614761841828539)


def test_sensitivity(data):
    assert m.envelope([41, 383], 800, 80, 8)['closed']
    assert not m.envelope([41, 383], 800, 80, 9)['closed']
    weak = m.record(limit=200)
    assert weak['residual'] == [12, 42] and weak['conclusion'] is None
    assert not m.verify_record(weak, accepted_premises=m.PREMISES)
    assert not m.envelope([], 5, 80)['closed']


def test_synthetic():
    # Both exceptional roles filled. Multiplicity two is legal, three is not.
    assert m.replay([41, 41], p=5, r=1723)['live']
    assert m.replay([41]*3, p=5, r=1723)['counts']['capacity'] == 1
    assert m.replay([], seed=41)['live']
    assert m.replay([13]*3)['live']  # overfull label can be exceptional
    assert m.witnesses(3**9) == ((3,)*9, 1)


@pytest.mark.parametrize('n', [0, 2, -1, True])
def test_invalid(n):
    with pytest.raises(ValueError):
        m.witnesses(n)
    with pytest.raises(ValueError):
        m.record(limit=n)
