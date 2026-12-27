"""Author regressions for the conditional Euler-13 replay."""
from math import prod
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path

import pytest
from sympy import factorint, n_order, primerange

from sigmagraph import restricted_h2_case_c_euler13 as m


@pytest.fixture(scope='module')
def result():
    return m.record()


def test_paper():
    p = m.paper()
    for q, fs in p['chains'].items():
        assert sorted(factorint(int(q)**2+int(q)+1, multiple=True)) == list(fs)
    for q, order in p['orders191'].items():
        assert n_order(int(q), 191) == order
        assert order % (5 if q == '13' else 2) == 0
    for k, fs in zip((2, 3, 6, 5, 14, 7), p['layers']):
        assert (13**k-1)//12 % prod(fs) == 0


@pytest.mark.parametrize('r,count,beyond,maximum,free,nodes', [
    (7, 155, 112, 336056717948299, [], 8850),
    (19, 123, 81, 7210204801, [], 10866),
    (127, 73, 32, 147073, [107], 4218)])
def test_disjunction(result, r, count, beyond, maximum, free, nodes):
    c = next(c for c in result['cases'] if c['r'] == r)
    cand, actual, seeds = m.seed_data(r, 500)
    assert actual == free == c['free']
    assert cand == c['candidates'] and len(cand) == count
    assert max(cand) == maximum and sum(s > 500 for s in cand) == beyond
    forced = {7: set(), 19: {7}, 127: {7, 19}}[r]
    small = set(primerange(11, 501))-{13, r}-forced
    assert {t for t, *_ in seeds} == small
    want = {q for q in small if q % 3 == 1}
    for t, seen, done, reason in seeds:
        expanded = forced | {t}
        for q in done:
            expanded.update(map(int, factorint(q*q+q+1)))
        assert expanded-{3, 13, r} == set(seen)
        want.update(set(seen)-forced-{t})
        if reason == 'free':
            assert done == seen and t in free
        elif reason == 'U':
            assert sum(q % 3 == 1 for q in seen) > 2
        else:
            assert reason == 'lower'
            lo = F(13, 9)*F(14, 13)*F(r**5-1, (r-1)*r**4)
            for q in seen:
                lo *= F(q*q+q+1, q*q)
            assert lo > 2
    assert cand == sorted(want)
    a = c['complement']
    assert a['slots'] == 6-2*len(forced) and a['m'] == 503
    assert a['solutions'] == [] and 0 < F(a['T']) < 1
    assert F(a['A']) < 2*(1-F(a['T']))
    assert c['stats']['nodes'] == nodes and c['searches'] == 2*count
    assert sum(v for k, v in c['stats'].items() if k != 'nodes') == (nodes+2*count)//2


def test_overlap_and_free(result):
    supports = [(c['r'], s) for c in result['cases'] for s in c['candidates']]
    assert len(set(map(frozenset, supports))) == 351
    assert {(7, 19), (7, 127), (19, 127)} <= set(supports)
    assert m.phi(107) == 7*13*127
    a = m.all_large(127, [], 500, 10, 10**6)
    assert F(result['cases'][2]['complement']['A']) == F(a['A'])*m.I(107)
    assert not m.all_large(127, [11, 107], 500, 10, 10**6)['closed']


def test_envelope_and_sensitivity():
    sol, tail, extra = m.envelope(7, 19, 2, 10**6)
    assert sol == [11] and tail > 0 and extra == 0
    assert not m.all_large(127, [107], 400, 10, 10**6)['closed']
    assert not m.all_large(7, [], 500, 0, 10**6)['closed']
    rows = list(m.finite_rows(19, [331], 600, 10, 10**6))
    assert rows[1]['leaves'] and rows[1]['stats']['order191']
    assert all(not row['leaves'] for row in m.finite_rows(19, [331], 800, 10, 10**6))


def test_weak_record():
    weak = m.record(19, 11, 3)
    assert {v['kind'] for v in weak['unresolved']} == {'fixed', 'complement'}
    assert not weak['complete_euler13']
    assert not m.verify_record(weak, accepted_premises=m.PREMISES)


def test_synthetic_free_and_pending(monkeypatch):
    # Synthetic F(11) supported on the known pair, then a three-target overflow.
    phi = m.phi
    monkeypatch.setattr(m, 'phi', lambda q: 7*13 if q == 11 else phi(q))
    assert m.seed_data(7, 11)[1] == [11]
    monkeypatch.setattr(m, 'phi', lambda q: 31*37*43 if q == 11 else phi(q))
    assert m.seed_data(7, 11) == ([31, 37, 43], [], [(11, [11, 31, 37, 43], [11], 'U')])


def test_gate(result):
    path = Path(__file__).parents[1]/'notes/m7b-3b-5c-arithmetic-record.json'
    assert path.read_text() == m.canonical(result)+'\n'
    assert result['complete_euler13'] and not result['complete_case_c']
    assert not result['unresolved']
    assert m.verify_record(json.loads(path.read_text()), accepted_premises=m.PREMISES)
    assert not m.verify_record(result)
    for p in m.PREMISES:
        assert not m.verify_record(result, accepted_premises=[p])
    for key, val in [('complete_case_c', True), ('limit', 499), ('complete_euler13', 1),
                     ('cases', result['cases'][:-1]), ('outside_pairs', []), ('v3_ge8', True)]:
        assert not m.verify_record({**result, key: val}, accepted_premises=m.PREMISES)
    for key in ('free', 'candidates', 'finite_sha256', 'seed_sha256', 'complement'):
        bad = deepcopy(result)
        del bad['cases'][-1][key]
        assert not m.verify_record(bad, accepted_premises=m.PREMISES)


@pytest.mark.parametrize('key,val', [('BRANCHES', (7, 19)), ('EXPONENTS', (1,)),
                                     ('DEGREE', 9), ('GRID', 99999), ('LIMIT', 499),
                                     ('FIXED_LIMIT', 600), ('PREMISES', ())])
def test_pins(result, monkeypatch, key, val):
    monkeypatch.setattr(m, key, val)
    assert not m.verify_record(result, accepted_premises=m.PREMISES)
