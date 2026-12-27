"""M7b.6 independent referee replay (Claude, 27 Dec 2026).

Tested against 085b2a3 (base c5e05bc). Tree, witness rule, padding sieve,
envelope, finite sieve sums and prime proofs are re-implemented here and
share no code with sigmagraph; only the gate tests import the module.
Needs sympy (second-opinion primality, small factorizations, prime lists).
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Fr
from itertools import combinations
from math import exp, log, pi, prod
import hashlib
import json
from pathlib import Path

import pytest
sympy = pytest.importorskip('sympy')
from sympy import factorint, isprime, nextprime, primerange

from sigmagraph import restricted_h2_uniform as u

t = u.t
NOTES = Path(__file__).parents[1]/'notes'
V, P, O = [json.loads((NOTES/f'm7b-{name}.json').read_text())
           for name in ('6-arithmetic-record', '5-arithmetic-record', '4-sieve')]
M71, M103 = (3**71-1)//2, (3**103-1)//2
HIGHS = [349, 619, 2111, 9851, 398581, 797161, 1360648969, M71, M103]
SEEDS = [41, 383, 839, 1093, 1097, 1217, 1483]


def dg(v):
    return hashlib.sha256(json.dumps(v, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def trial_prime(q):
    if q < 2:
        return False
    i = 2
    while i*i <= q:
        if q % i == 0:
            return False
        i += 1 if i == 2 else 2
    return True


def F(s):
    return s*s+s+1


def Ia(q, a=2):
    return Fr(sum(q**i for i in range(a+1)), q**a)


# ------------------------------------------------------------------ tree
SMALL = list(primerange(3, 20000))
_cache = {}


def wit(n):
    if n not in _cache:
        assert n % 2 == 1
        m, used = n, []
        for q in SMALL:
            if q*q > m:
                break
            while m % q == 0:
                used.append(q)
                m //= q
        if 1 < m < 10**14 and isprime(m):
            used.append(m)
            m = 1
        _cache[n] = tuple(used), m
    return _cache[n]


def tree(labels, seed=None, p=0, r=0):
    events, live, counts, lows, partial = [], [], Counter(), [], set()

    def ex(n):
        fs, rest = wit(n)
        if rest > 1:
            partial.add((n, rest))
        return Counter(fs)

    def rec(O_, eu, hi, inc, lo):
        def ev(reason, q=0):
            counts[reason] += 1
            events.append([sorted(O_), eu, hi, sorted(map(list, inc.items())), str(lo), reason, q])
        if any(inc[s] > 2 for s in O_):
            return ev('capacity')
        if lo > 2:
            lows.append(lo)
            return ev('abundant')
        pend = [q for q in inc if q not in O_ and q not in (3, eu, hi)]
        if not pend:
            live.append([eu, hi, sorted(O_)])
            return ev('open')
        q = min(pend)
        ev('split', q)
        rec(O_ | {q}, eu, hi, inc+ex(F(q)), lo*Ia(q))
        if not eu and q % 4 == 1:
            rec(O_, q, hi, inc+ex((q+1)//2), lo*Ia(q, 1))
        if not hi:
            rec(O_, eu, q, inc, lo*Ia(q, 4))

    inc, lo, O_ = Counter(labels), Ia(3, 8), frozenset()
    if seed:
        inc, lo, O_ = inc+ex(F(seed)), lo*Ia(seed), frozenset([seed])
    if p:
        inc, lo = inc+ex((p+1)//2), lo*Ia(p, 1)
    if r:
        lo *= Ia(r, 4)
    rec(O_, p, r, inc, lo)
    return dict(counts=dict(counts), live=live, transcript=dg(events),
                partial=sorted(map(list, partial)),
                least_lower=str(min(lows)) if lows else None)


# ---------------------------------------------------------------- layers
def test_order_certificates_and_layers():
    assert set(V['orders']) == {'5227348213873', '8882811705390167'}
    for q, (g, fs) in V['orders'].items():
        q = int(q)
        assert prod(fs) == q-1 and all(trial_prime(l) for l in fs)
        assert pow(g, q-1, q) == 1 and all(pow(g, (q-1)//l, q) != 1 for l in set(fs))
        assert isprime(q)
    assert set(map(int, V['layers'])) == {163, 167, 173, 179, 181, 191, 193, 197, 199, 211}
    for d, row in V['layers'].items():
        assert prod(row['labels'])*row['unused'] == (3**int(d)-1)//2
        for q in row['labels']:
            assert q > 3 and (str(q) in V['orders'] or trial_prime(q))
            assert sympy.n_order(3, q) == int(d)


ROLES = {197: [[0, 9851, []]], 199: [[0, 349, [1360648969]], [0, 1360648969, []]],
         211: [[0, 2111, []]]}


@pytest.mark.parametrize('d', [163, 167, 173, 179, 181, 191, 193, 197, 199, 211])
def test_layer_tree(d):
    row = V['layers'][str(d)]
    mine = tree(row['labels'])
    assert all(mine[k] == row[k] for k in mine)
    assert sorted(mine['live']) == ROLES.get(d, [])


def test_layer_totals_and_deletions():
    assert sum(sum(r['counts'].values()) for r in V['layers'].values()) == 1363
    a, b = V['layers']['163']['labels']
    assert tree([a])['live'] and tree([b])['live']
    assert tree(V['layers']['191']['labels'][:2])['live']
    assert F(1360648969) % 349 == 0      # the ordinary/high alternative at 199


# ------------------------------------------------ Euler five and families
def test_high_choices_and_euler_five():
    old = {r for roles in P['roles'].values() for _, r in roles}
    new = {r for rows in ROLES.values() for _, r, _ in rows}
    assert sorted(old | new) == HIGHS and not old & new
    fams = [{797161, 398581}, {M71}, {M103, 619}, {9851}, {349, 1360648969}, {2111}]
    assert sum(map(len, fams)) == 9
    free = {797161, M71, M103, 9851, 349, 1360648969, 2111}   # roles with p free
    assert {r for r in free if r % 5 == 1} == {2111, 9851, 797161} == set(map(int, V['five']))
    for r in (2111, 9851, 797161):
        fs, rest = wit(sum(r**i for i in range(5)))
        row = V['five'][str(r)]
        mine = tree(fs, p=5, r=r)
        assert list(fs) == row['labels'] and rest == row['unused'] and 5 in fs
        assert not mine['live'] and all(mine[k] == row[k] for k in mine)
    # fixed Euler roles exceed 5
    assert all(p > 5 for roles in P['roles'].values() for p, _ in roles if p)


@pytest.mark.parametrize('i', range(9))
def test_seed_scan(i):
    r, scan = HIGHS[i], V['scans'][i]
    assert scan['high'] == r
    trials = [[s, tree((), seed=s, r=r)] for s in primerange(5, 1501) if s != r]
    assert len(trials) == scan['trials'] == (236 if r < 1500 else 237)
    assert dg(trials) == scan['transcript']
    assert {str(s): z['live'] for s, z in trials if z['live']} == scan['live']
    assert sum(sum(z['counts'].values()) for _, z in trials) == sum(scan['counts'].values())


def test_scan_union_and_euler_filter():
    assert sum(s['trials'] for s in V['scans']) == 2131
    assert sum(sum(s['counts'].values()) for s in V['scans']) == 39591
    assert sorted({int(s) for sc in V['scans'] for s in sc['live']}) == SEEDS == V['small']
    support = {3, *SEEDS, *HIGHS}
    ok = [p for p in primerange(13, 1501) if p % 4 == 1
          and set(factorint((p+1)//2)) <= support]
    assert ok == [17, 53, 1237] == V['upper']['eulers']
    # every prime factor of (p+1)/2 is below the seed cutoff, so the
    # seed restriction really applies to it
    assert (1500+1)//2 < 1500
    split = {q for q in primerange(7, 1501) if q % 3 == 1}
    present = {q for q in split if q in support or q in ok}
    assert present == {349, 619, 1093, 1237, 1483}
    assert len(split-present) == 110 == len(V['upper']['roots'])


# --------------------------------------------------------------- padding
def direct_padding(slots):
    absent = [q for q in primerange(7, 1501) if q % 3 == 1
              and q not in (349, 619, 1093, 1237, 1483)]
    out = []
    for s in primerange(1501, 10**7):
        v = s*s+s+1
        if all(v % q for q in absent):
            out.append(s)
            if len(out) == slots:
                break
    return absent, out


def test_padding_envelope_and_margins():
    absent, pads = direct_padding(150000)
    up = V['upper']
    assert len(pads) == 150000 == up['count'] == 3*V['cap'] and V['cap'] == 50000
    assert pads[-1] == 9558191 == up['last'] and dg(pads) == up['padding']
    assert [r[0] for r in up['roots']] == absent
    for q, a, b in up['roots']:
        assert a+b == q-1 and F(a) % q == 0 == F(b) % q and a != b
    acc = 10**18
    for s in pads:
        acc = -(-acc*s//(s-1))
    assert acc == up['rounded'] == 1199225825824267724
    exact = prod(Fr(s, s-1) for s in pads[:2000])
    acc2 = 10**18
    for s in pads[:2000]:
        acc2 = -(-acc2*s//(s-1))
    assert exact*10**18 <= acc2 < exact*10**18+2001          # rounding is upward
    L = 1511
    C, z, a, b = Fr(L+1, L)**2, Fr(L+1, L*L), Fr(1, 4), Fr(1, 18)
    assert 17*a*a > 1 and 349*b*b > 1
    low = [(i, j) for i in range(9) for j in range(9-i)]
    T = sum(min(z, C*a**i*b**j) for i, j in low if i+j)
    T += C*(1/((1-a)*(1-b))-sum(a**i*b**j for i, j in low))
    assert T == Fr(5216715, 621008912) == Fr(up['tail'])
    bound = (Fr(3, 2)*Fr(17, 16)*Fr(349, 348)*prod(Ia(s) for s in SEEDS)
             * Fr(acc, 10**18)/(1-T))
    assert bound == Fr(up['bound']) and 2-bound == Fr(up['margin'])
    assert Fr('1.99547') < bound < Fr('1.99548')
    rows = [*V['layers'].values(), *V['five'].values(), *V['scans']]
    least = min(Fr(r['least_lower']) for r in rows if r['least_lower'])-2
    assert least == Fr(V['lower_margin']) and abs(float(least)-1.222e-5) < 1e-8
    # a weaker sieve (no root classes struck) does not close at this cap
    acc = 10**18
    for k, s in enumerate(primerange(1501, 10**7)):
        if k == 150000:
            break
        acc = -(-acc*s//(s-1))
    weak = Fr(3, 2)*Fr(17, 16)*Fr(349, 348)*prod(Ia(s) for s in SEEDS)*Fr(acc, 10**18)/(1-T)
    assert weak > 2


def test_coverage():
    ex = O['excluded']+P['uniform']+V['uniform']
    assert len(ex) == len(set(ex)) == 46 and V['uniform'] == [163, 167, 173, 179, 181, 191, 193]
    assert [n for n in range(9, 163, 2) if all(n % d for d in ex)] == [13, 71, 103]
    left = [n for n in range(163, 224, 2) if all(n % d for d in ex)]
    assert left == [169, 197, 199, 211, 213, 223]
    assert V['bounded'] == [13, 71, 103, 197, 199, 211]
    assert [n for n in left if all(n % d for d in V['bounded'])] == [223]
    assert all(n-1 <= V['cap'] for n in left)


# ---------------------------------------------------------------- gates
def gate(v=V, p=P, o=O, prem=t.PREMISES):
    return u.verify_bound(v, p, o, accepted_premises=prem)


def test_gates_and_mutations(monkeypatch):
    assert gate() and u.verify_sieve(V, P, accepted_premises=u.ext.prior.SIEVE_PREMISES)
    assert gate(u.record(), u.ext.record(), u.ext.prior.sieve_record())
    for key, new in (('cap', 60000), ('limit', 1499), ('uniform', V['uniform']+[223]),
                     ('bounded', V['bounded']+[223]), ('small', V['small'][:-1])):
        bad = deepcopy(V)
        bad[key] = new
        assert not gate(bad)
    for d in V['layers']:
        bad = deepcopy(V)
        del bad['layers'][d]
        assert not gate(bad)
    bad = deepcopy(P)
    bad['uniform'] = bad['uniform']+[223]
    assert not gate(V, bad)
    bad = deepcopy(O)
    bad['excluded'] = bad['excluded']+[223]
    assert not gate(V, P, bad)
    for prem in ((), t.PREMISES[:-1], t.PREMISES[1:], u.ext.prior.SIEVE_PREMISES):
        assert not gate(prem=prem)
    monkeypatch.setattr(u, 'LIMIT', 800)
    assert not gate()
    monkeypatch.undo()
    short = deepcopy(V)
    short['scans'] = short['scans'][:8]
    monkeypatch.setattr(u, 'record', lambda: short)
    assert not gate(short) and not gate()


def test_order_certificate_mutations(monkeypatch):
    q = 8882811705390167
    g, fs = u.ORDERS[q]
    for bad in ((g, (2, 163*775939, 35116019)), (1, fs), (g, fs[:-1]), (q-1, fs)):
        with monkeypatch.context() as m:
            m.setitem(u.ORDERS, q, bad)
            with pytest.raises(ValueError):
                u.layers()
    with monkeypatch.context() as m:
        m.delitem(u.ORDERS, q)          # falls back to trial division: still prime
        m.setitem(u.LAYERS, 163, (5227348213873, 7*q))
        with pytest.raises(ValueError):
            u.layers()


# ------------------------------------------------------ Section 3 proof
def test_chi_sum_and_local_factors():
    chi = (0, 1, -1)
    part, worst = 0.0, 9.0
    for c in range(1, 20000):
        part += chi[c % 3]/c
        worst = min(worst, part)
    assert worst == 0.5
    for D in (2, 3, 7.5, 50, 400):
        W = sum(Fr(chi[c % 3], a*b*c) for a in range(1, int(D)+1)
                for b in range(1, int(D/a)+1) for c in range(1, int(D/(a*b))+1))
        assert W >= log(D)**2/4
    for q in list(primerange(7, 2000)):
        assert (1-Fr(1, q))**3 >= 1-Fr(3, q)
        if q % 3 == 1:
            assert 1/(1-Fr(1, q))**3-1 <= Fr(3, q-3)
    assert Fr(3, 4)*Fr(4, 5) == Fr(3, 5)
    assert Fr(1, 4)*Fr(3, 5)*Fr(2, 3)*Fr(72, 91)**2 > Fr(1, 16)
    for lx in (24.0, 25.0, 40.0, 1e3, 1e6):
        assert 0.5-log(4)/lx >= 0.44
        assert lx**2/2*exp(-lx/2) <= 288/2**12
    assert 9/8*16/0.44**2+288/2**12 < 94


def G_exact(D, omit):
    total = Fr(0)
    for n in range(1, D+1):
        fac = factorint(n)
        if all(e == 1 for e in fac.values()):
            total += prod((Fr(3, q-3) if q % 3 == 1 and q not in omit else Fr(1, q-1))
                          for q in fac)
    return total


@pytest.mark.parametrize('D', [20, 97, 400])
def test_G_lower_bound_and_exchange(D):
    split = [q for q in primerange(7, D+1) if q % 3 == 1]
    for k in range(3):
        vals = {Q: G_exact(D, Q) for Q in combinations(split, k)} if D < 400 else {
            Q: G_exact(D, Q) for Q in [tuple(split[:k]), tuple(split[1:k+1])]}
        worst = min(vals, key=vals.get)
        assert worst == tuple(split[:k])                 # smallest omissions are worst
        assert vals[worst] >= log(D)**2/16
        got = u.finite_sieve(10**6, D, k)
        assert 0 <= vals[worst]*10**18-got["scaled_G"] < 4*D
        assert got['rough'] == (10**6+2*D*D)*10**18//got['scaled_G']


def test_finite_sums_independent_rounding():
    """Bracket G at D=10000 with 40-digit floors and ceilings."""
    D, S = 10000, 10**40
    spf = list(range(D+1))
    for i in range(2, 101):
        if spf[i] == i:
            for j in range(i*i, D+1, i):
                if spf[j] == j:
                    spf[j] = i
    for k, omit in enumerate(((), (7,), (7, 13))):
        lo = hi = 0
        for n in range(1, D+1):
            m, num, den, sq = n, 1, 1, True
            while m > 1:
                q = spf[m]
                m //= q
                if m % q == 0:
                    sq = False
                    break
                rho = 3 if q % 3 == 1 and q not in omit else 1
                num, den = num*rho, den*(q-rho)
            if sq:
                lo += S*num//den
                hi += -(-S*num//den)
        rec = V['finite'][k]
        assert lo//10**22 - 4*10**4 <= rec['scaled_G'] <= hi//10**22
        x = 10**10
        assert rec['rough'] == (x+2*D*D)*10**18//rec['scaled_G']
        assert (x+2*D*D)*S//hi <= rec['rough'] <= (x+2*D*D)*S//lo+1
        assert rec['total'] == rec['rough']+2*D
        assert lo/S >= log(D)**2/16
    assert [r['total'] for r in V['finite']] == [394090806, 542084009, 614540859]


@pytest.mark.parametrize('X,D', [(5000, 17), (20000, 35), (60000, 60)])
def test_sampling_inequality_toy(X, D):
    """|S| <= (x+2D^2)/G for an honest sifted set (Q empty), and the
    weighted row-sum bound behind it."""
    qs = list(primerange(2, D+1))
    S = [s for s in primerange(D+1, X+1) if all(F(s) % q for q in qs if q % 3 == 1)]
    assert S and len(S) <= (X+2*D*D)/G_exact(D, ())
    h = D*D
    pts = sorted({Fr(a, d) for d in range(1, D+1) for a in range(d)})
    gaps = [pts[i+1]-pts[i] for i in range(len(pts)-1)]+[1-pts[-1]+pts[0]]
    assert min(gaps) >= Fr(1, D*D)
    assert X+h-1+D**4/h <= X+2*D*D
