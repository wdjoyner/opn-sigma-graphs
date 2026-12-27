"""Author checks for M7b.3b.5d."""
from copy import deepcopy
from fractions import Fraction as F
import json
from math import prod
from pathlib import Path

import pytest

from sigmagraph import restricted_h2_case_c_unknown as d


@pytest.fixture(scope='module')
def result():
    return d.record()


def test_chains_and_index_obstruction():
    chains = {3: (13,), 13: (3, 61), 61: (3, 13, 97), 7: (3, 19), 19: (3, 127)}
    assert all(d.factors(d.phi(q)) == fs for q, fs in chains.items())
    assert all(q % 4 == 3 for q in (7, 19, 127))
    assert d.factors(d.phi(107)) == (7, 13, 127)


@pytest.mark.parametrize('pair,O,slots,count,beyond,live', [
    ((13, 7), [], 6, 70, 52, [181, 337]),
    ((13, 19), [7], 5, 56, 38, [37, 181, 337]),
    ((13, 127), [7, 19], 3, 32, 14, [37, 181, 337]),
    ((61, 7), [13], 4, 54, 36, [181]),
    ((61, 19), [7, 13], 3, 32, 14, [181]),
    ((97, 7), [13, 61], 1, 32, 14, [193]),
])
def test_coverage(result, pair, O, slots, count, beyond, live):
    case = next(c for c in result['cases'] if c['pair'] == pair)
    assert case['initial']['seen'] == O and case['initial']['slots'] == slots
    rows, finite = d.replay(pair, 500, 10, 10**6, trace=True)
    assert d.digest(rows) == case['seed_sha256']
    assert d.digest(finite) == case['finite_sha256']
    assert [r['seed'] for r in rows] == [
        q for q in range(11, 501) if q not in pair and q not in O and d.prime(q)]
    candidates = case['candidates']
    assert [r[0] for r in finite] == candidates
    assert len(candidates) == count and sum(q > 500 for q in candidates) == beyond
    assert [b['p'] for b in case['bounds']] == live
    assert case['free'] == ([107] if pair == (13, 127) else [])
    assert not case['unresolved']
    for p, fs, base, trials in finite:
        assert prod(fs)*2 == p+1 and p % 12 == 1 and d.prime(p)
        if p in live:
            assert [r['seed'] for r in trials] == [
                r['seed'] for r in rows if r['seed'] != p and
                (r['reason'] == 'live' or p in r['seen'])]
    for b in [case['complement'], *case['bounds']]:
        A, T = F(b['A']), F(b['T'])
        assert 0 <= T < 1 and A < 2*(1-T)
        assert 2-A/(1-T) == F(b['margin']) > 0


def test_euler_divisor_and_large_forced_labels():
    assert dict(d.closure((13, 7), 241)['incoming'])[11] == 2
    assert d.closure((13, 7), 373)['seen'] == [11, 17]
    assert d.closure((13, 7), 109)['reason'] == 'five'
    assert 211868695963 in d.closure((13, 7), 7210204801)['seen']
    assert d.closure((13, 7), 37)['cofactor'] == 5419
    assert d.closure((13, 127), 37, 107)['reason'] == 'lower'


def test_prefix_and_margins(result):
    cases = result['cases']
    assert cases[1]['bounds'][0]['solutions'] == [581]
    assert 581 == 7*83 and d.phi(581) == 13*19*37**2
    assert cases[4]['complement']['solutions'] == [2819]
    assert d.phi(2819) == 19**4*61
    assert min(F(c['complement']['margin']) for c in cases) == F(cases[2]['complement']['margin'])
    assert min(F(b['margin']) for c in cases for b in c['bounds']) == F(cases[2]['bounds'][0]['margin'])


@pytest.mark.parametrize('args,failed', [
    ({'degree': 6}, [[], [37], [], [], [], []]),
    ({'limit': 400}, [[], [37], ['complement', 37], [], ['complement'], []]),
    ({"limit": 450}, [[], [37], ["complement"], [], ["complement"], []]),
    ({'extra': 1}, [[], [37], ['complement', 37], [], ['complement'], []]),
])
def test_weaker(args, failed):
    weak = d.record(**args)
    assert [c['unresolved'] for c in weak['cases']] == failed
    assert weak['conditional_v3_lower_bound'] is None
    assert not d.verify_record(weak, accepted_premises=d.PREMISES)


def test_synthetic_free_and_capacity(monkeypatch):
    original = d.phi
    monkeypatch.setattr(d, 'phi', lambda q: 7*13 if q == 47 else original(q))
    c = d.replay((13, 7), 50, 10, 10**6)
    assert 47 in c['free'] and 47 in c['complement']['optional']
    monkeypatch.setattr(d, 'phi', lambda q: 13**3 if q == 47 else original(q))
    assert d.closure((61, 7), 181, 47)['reason'] == 'capacity'


def test_synthetic_equality_and_failed_tail(monkeypatch):
    base = d.closure((13, 7))
    args = ((13, 7), None, base, [], 503, 10, 10**6)
    A = F(d.bound(*args)['A'])
    for tail in (1-A/2, F(1), F(2)):
        monkeypatch.setattr(d, 'envelope', lambda *a, **kw: ([], tail, F(0)))
        b = d.bound(*args)
        assert not b['closed'] and b['margin'] == ('0' if tail < 1 else None)


def test_gate(result):
    path = Path(__file__).resolve().parents[1]/'notes/m7b-3b-5d-arithmetic-record.json'
    assert path.read_text() == d.canonical(result)+'\n'
    assert d.digest(result) == '3dad943d9235fadf6f9080a6e20af5486a4b165e31c0c4a9ced941a5ec7b22d0'
    assert d.verify_record(json.loads(path.read_text()), accepted_premises=d.PREMISES)
    assert not d.verify_record(result)
    for p in d.PREMISES:
        assert not d.verify_record(result, accepted_premises=set(d.PREMISES)-{p})
    for change in (dict(conditional_v3_lower_bound=10), dict(limit=499),
                   dict(cases=result['cases'][1:]), dict(extra=1)):
        assert not d.verify_record({**result, **change}, accepted_premises=d.PREMISES)


def test_shortened_and_regeneration(result, monkeypatch):
    shortened = deepcopy(result)
    shortened['cases'][0]['candidates'].pop()
    monkeypatch.setattr(d, 'record', lambda: shortened)
    assert not d.verify_record(shortened, accepted_premises=d.PREMISES)
    assert not d.verify_record(result, accepted_premises=d.PREMISES)


@pytest.mark.parametrize('key,value', [('PAIRS', d.PAIRS[:-1]), ('DEGREE', 8), ('GRID', 500),
                                       ('LIMIT', 400), ('PREMISES', d.PREMISES[:-1])])
def test_pins(result, monkeypatch, key, value):
    monkeypatch.setattr(d, key, value)
    assert not d.verify_record(result, accepted_premises=result['premises'])


@pytest.mark.parametrize('args', [dict(limit=True), dict(degree=-1), dict(extra=-1), dict(grid=1)])
def test_invalid(args):
    with pytest.raises(ValueError):
        d.record(**args)
