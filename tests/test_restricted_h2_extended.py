"""M7b.5 author checks. No discovery factorization needed."""
from copy import deepcopy
from fractions import Fraction
import json
from math import prod
from pathlib import Path

import pytest

from sigmagraph import restricted_h2_extended as x

t = x.t
notes = Path(__file__).parents[1]/'notes'
VALUE = json.loads((notes/'m7b-5-arithmetic-record.json').read_text())
PREV = json.loads((notes/'m7b-4-sieve.json').read_text())


def test_gates_and_coverage():
    assert t.digest(VALUE) == '0e330fd148a60cc064840c237be58bbcdb96caba5dd75e3486263893a674b2ca'
    assert not x.verify_sieve(VALUE)
    assert x.verify_sieve(VALUE, accepted_premises=x.prior.SIEVE_PREMISES)
    assert not x.verify_bound(VALUE, PREV, accepted_premises=x.prior.SIEVE_PREMISES)
    assert not x.verify_bound(VALUE, {}, accepted_premises=t.PREMISES)
    assert x.verify_bound(VALUE, PREV, accepted_premises=t.PREMISES)
    remaining = set(range(59, 164, 2))
    for d in PREV['excluded']:
        remaining.difference_update(range(d, 164, d))
    assert sorted(remaining) == [59, 61, 65, 67, 71, 73, 79, 83, 89, 91, 97,
                                 101, 103, 107, 109, 113, 127, 131, 137, 139,
                                 149, 151, 157, 163]
    assert set(x.LAYERS) == remaining - {163}


@pytest.mark.parametrize('key', list(VALUE))
def test_self_consistent_omission(monkeypatch, key):
    bad = deepcopy(VALUE)
    del bad[key]
    monkeypatch.setattr(x, 'record', lambda: bad)
    for value in (bad, VALUE):
        assert not x.verify_sieve(value, accepted_premises=t.PREMISES)


@pytest.mark.parametrize('q', list(x.ORDERS))
def test_recursive_order(monkeypatch, q):
    monkeypatch.setitem(x.ORDERS, q, (1, x.ORDERS[q][1]))
    with pytest.raises(ValueError):
        x.check_primes()


def test_missing_factor(monkeypatch):
    monkeypatch.delitem(x.ORDERS, 374857981681)
    with pytest.raises(ValueError):
        x.check_primes()


def test_invalid_supplement(monkeypatch):
    monkeypatch.setitem(x.EXTRA, 7, (7,))
    with pytest.raises(ValueError):
        x.supplemented(7)


def test_missing_branch(monkeypatch):
    monkeypatch.delitem(x.LAYERS, 65)
    with pytest.raises(ValueError):
        x.layers()


def test_weakened_witnesses():
    for d in (59, 61, 67, 79, 89):
        assert t.replay(x.LAYERS[d][:-1])['live']
    for d in (101, 103):
        assert len(t.replay(x.LAYERS[d])['live']) > len(VALUE['layers'][str(d)]['live'])


def test_margins_and_padding():
    u = VALUE['upper']
    assert Fraction(u['upper']) + Fraction(u['margin']) == 2
    assert Fraction(u['margin']) > 0
    assert len(u['padding']) == 480
    assert t.envelope(VALUE['small'], 1500, 160, 30)['closed']
    assert not t.envelope(VALUE['small'], 1500, 160, 31)['closed']
    assert not t.envelope(VALUE['small'][:2], 800, 160)['closed']
    rows = [*VALUE['layers'].values(), VALUE['five'], *VALUE['scans']]
    assert min(Fraction(z['least_lower']) for z in rows if z['least_lower']) == (
        2 + Fraction(VALUE['lower_margin']))
    for d, row in VALUE['layers'].items():
        assert prod(row['labels'])*row['unused'] == (3**int(d)-1)//2


def test_synthetic_capacity_and_free_seed():
    # Euler 13 contributes a further 7. Replace its output by a relaxation.
    def omit(n):
        return (), n

    def run(k):
        return t.replay([7]*k, p=13, r=19, factor_witnesses=omit)

    assert run(2)['live'] == [[13, 19, [7]]]
    assert run(3)['counts'] == {'split': 1, 'capacity': 1}
    assert not x.seeds(619, 619)['live'].get('619')
    assert x.seeds(619, 41)['live']['41'][0][0] == 0


def test_seed_union():
    assert [z['trials'] for z in VALUE['scans']] == [236, 237, 237, 237, 237]
    assert VALUE['small'] == [41, 383, 839, 1093, 1097, 1217, 1483]
    assert '1093' in VALUE['scans'][1]['live']
    assert '1217' in VALUE['scans'][1]['live']


def test_fresh_bound_without_json_round_trip():
    fresh = x.record()
    assert x.verify_bound(fresh, PREV, accepted_premises=t.PREMISES)
    assert x.verify_bound(fresh, x.prior.sieve_record(), accepted_premises=t.PREMISES)


@pytest.mark.parametrize('seed', [1093, 1217])
def test_fixed_euler_seed(seed):
    trial = t.replay((797161,), seed=seed, p=797161, r=398581)
    assert trial['live']
    assert all(1093 in ordinary for _, _, ordinary in trial['live'])
    assert t.phi(1093) == 3*398581
