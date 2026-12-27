"""Author regressions following independent review of PR #25."""
from copy import deepcopy
import json
from pathlib import Path

import pytest
from sympy import isprime

from sigmagraph import restricted_h2_sieve as s
from sigmagraph import restricted_h2_layers as t


@pytest.fixture(scope='module')
def revised():
    return json.loads((Path(__file__).parents[1]/'notes/m7b-4-sieve.json').read_text())


def test_scopes(revised):
    assert t.digest(revised) == '82d27b23224d84f34c5c650b9e10a04af020d9283de13ecf59af144e897347df'
    assert not s.verify_sieve(revised)
    assert s.verify_sieve(revised, accepted_premises=s.SIEVE_PREMISES)
    assert not s.verify_bound(revised, accepted_premises=s.SIEVE_PREMISES)
    assert s.verify_bound(revised, accepted_premises=t.PREMISES)
    for p in t.PREMISES:
        assert not s.verify_bound(revised, accepted_premises=set(t.PREMISES)-{p})
    assert [n for n in range(9, 60, 2) if all(n % d for d in s.DIVISORS)] == [13, 59]


def test_large_prime_and_full_replay():
    q = 380808546861411923
    assert isprime(q) and isprime(402546032623057)
    assert s.proof43()['cofactor'] == str(q)
    assert t.replay((431, q))['live'] == []
    assert t.replay((431,))['live'] == [[0, 431, []]]
    assert not s.full_order(7, 2, (2, 3))
    assert not s.full_order(7, 3, (2,))
    assert not s.full_order(9, 2, (2, 2, 2))


@pytest.mark.parametrize('label', [431, 380808546861411923, 67, 79, 31, 331,
                                   19, 127, 5419, 397, 5233])
def test_all_edges(monkeypatch, label):
    original = t.phi
    monkeypatch.setattr(t, 'phi', lambda q: original(q) + (q == label))
    with pytest.raises(ValueError):
        s.proof43()


@pytest.mark.parametrize('key', ['excluded', 'transcripts', 'proof43', 'gap13',
                                 'upper_margin', 'bounded', 'cap'])
def test_shortened(revised, monkeypatch, key):
    bad = deepcopy(revised)
    del bad[key]
    monkeypatch.setattr(s, 'sieve_record', lambda: bad)
    for value in (bad, revised):
        assert not s.verify_sieve(value, accepted_premises=t.PREMISES)


def test_failed_gap_guards(monkeypatch):
    # Reuse a reviewed record to isolate each guard, even when the other
    # conditions and the final product would all succeed.
    data = json.loads((Path(__file__).parents[1]/'notes/m7b-4-arithmetic-record.json').read_text())
    # replay() returns the traversal only. record() adds the layer metadata.
    for row in data['layers'].values():
        del row['labels'], row['unused']
    rows = {t.LAYERS[int(d)]: row for d, row in data['layers'].items()}
    monkeypatch.setattr(t, 'replay', lambda labels: rows[labels])
    monkeypatch.setattr(t, 'gap', lambda d, limit: data['gaps'][str(d)])
    monkeypatch.setattr(t, 'envelope', lambda *args: data['upper'])
    for field, bad in [('live', [[5, 797161, []]]), ('roles', [[0, 797161, []]]), ('closed', False)]:
        if field == 'live':
            obj, key = data['gaps']['13']['five'], 'live'
        elif field == 'roles':
            obj, key = data['layers']['13'], 'live'
        else:
            obj, key = data['upper'], 'closed'
        saved = obj[key]
        obj[key] = bad
        with pytest.raises(ValueError):
            s.sieve_record()
        assert t.record()['residual'] == ([12, 42] if field == 'closed' else [12])
        obj[key] = saved


@pytest.mark.parametrize('key,bad', [('bounded', [13]), ('residual', [12])])
def test_reviewed_gate_guards(monkeypatch, key, bad):
    data = json.loads((Path(__file__).parents[1]/'notes/m7b-4-arithmetic-record.json').read_text())
    data[key] = bad
    monkeypatch.setattr(t, 'record', lambda: data)
    monkeypatch.setattr(t, 'RECORD_SHA256', t.digest(data))
    assert not t.verify_record(data, accepted_premises=t.PREMISES)
