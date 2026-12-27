"""M7b.5 independent referee replay (Claude, 27 Dec 2026).

Tested against 349e477 (base 7c52cbf). The tree, witness rule, envelope
and prime proofs below are re-implemented and share no code with
sigmagraph; only the gate tests import the module under review.
Needs sympy (second-opinion primality and small factorizations only).
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Fr
from itertools import product
from math import exp, log, pi, prod, isqrt
import hashlib
import json
from pathlib import Path

import pytest
sympy = pytest.importorskip('sympy')
from sympy import cyclotomic_poly, factorint, isprime, nextprime, primerange

from sigmagraph import restricted_h2_extended as x

t = x.t
NOTES = Path(__file__).parents[1]/'notes'
REC = json.loads((NOTES/'m7b-5-arithmetic-record.json').read_text())
PREV = json.loads((NOTES/'m7b-4-sieve.json').read_text())
M71, M103 = (3**71-1)//2, (3**103-1)//2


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


# ---------------------------------------------------------------- primes
def proven_primes():
    orders = {int(q): (g, tuple(fs)) for q, (g, fs) in REC['orders'].items()}
    proven = set()
    for q in sorted(orders):
        g, fs = orders[q]
        assert prod(fs) == q-1
        for l in set(fs):
            assert l in proven or (l < 10**10 and trial_prime(l))
            assert pow(g, (q-1)//l, q) != 1
        assert pow(g, q-1, q) == 1 and isprime(q)
        proven.add(q)
    return proven


def test_prime_certificates_and_layers():
    proven = proven_primes()
    assert len(proven) == 33 and {M71, M103} <= proven
    assert set(map(int, REC['layers'])) == set(REC['uniform']) | {13, 71, 103}
    for d, row in REC['layers'].items():
        assert prod(row['labels'])*row['unused'] == (3**int(d)-1)//2
        for q in row['labels']:
            assert q > 3 and (q in proven or (q < 10**10 and trial_prime(q)))
            assert int(d) % sympy.n_order(3, q) == 0
    for n, extra in REC['supplements'].items():
        assert all(q in proven or trial_prime(q) for q in extra)


# ------------------------------------------------------------------ tree
SMALL = list(primerange(3, 20000))
SUPP = {int(n): tuple(v) for n, v in REC['supplements'].items()}
_cache = {}


def wit(n, supp):
    if (n, supp) not in _cache:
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
        if supp and n in SUPP:
            # must divide the cofactor left AFTER the standard witnesses
            assert m % prod(SUPP[n]) == 0
            m //= prod(SUPP[n])
            used += SUPP[n]
        _cache[n, supp] = tuple(used), m
    return _cache[n, supp]


def tree(labels, seed=None, p=0, r=0, supp=False):
    events, live, counts, lows, partial = [], [], Counter(), [], set()

    def ex(n):
        fs, rest = wit(n, supp)
        if rest > 1:
            partial.add((n, rest))
        return Counter(fs)

    def rec(O, eu, hi, inc, lo):
        def ev(reason, q=0):
            counts[reason] += 1
            events.append([sorted(O), eu, hi, sorted(map(list, inc.items())), str(lo), reason, q])
        if any(inc[s] > 2 for s in O):
            return ev('capacity')
        if lo > 2:
            lows.append(lo)
            return ev('abundant')
        pend = [q for q in inc if q not in O and q not in (3, eu, hi)]
        if not pend:
            live.append([eu, hi, sorted(O)])
            return ev('open')
        q = min(pend)
        ev('split', q)
        rec(O | {q}, eu, hi, inc+ex(F(q)), lo*Ia(q))
        if not eu and q % 4 == 1:
            rec(O, q, hi, inc+ex((q+1)//2), lo*Ia(q, 1))
        if not hi:
            rec(O, eu, q, inc, lo*Ia(q, 4))

    inc, lo, O = Counter(labels), Ia(3, 8), frozenset()
    if seed:
        inc, lo, O = inc+ex(F(seed)), lo*Ia(seed), frozenset([seed])
    if p:
        inc, lo = inc+ex((p+1)//2), lo*Ia(p, 1)
    if r:
        lo *= Ia(r, 4)
    rec(O, p, r, inc, lo)
    return dict(counts=dict(counts), live=live, transcript=dg(events),
                partial=sorted(map(list, partial)),
                least_lower=str(min(lows)) if lows else None)


@pytest.mark.parametrize('d', sorted(map(int, REC['layers'])))
def test_layer_tree(d):
    row = REC['layers'][str(d)]
    mine = tree(row['labels'], supp=True)
    assert all(mine[k] == row[k] for k in mine)
    roles = {13: [[0, 797161, []], [797161, 398581, []]], 71: [[0, M71, []]],
             103: [[0, M103, []], [M103, 619, []]]}
    assert sorted(mine['live']) == sorted(roles.get(d, []))


def test_node_totals_and_euler_five():
    assert sum(sum(r['counts'].values()) for r in REC['layers'].values()) == 4856
    fs, rest = wit(sum(797161**i for i in range(5)), False)
    assert fs == (5, 2671) and rest > 1
    mine = tree(fs, p=5, r=797161)
    assert not mine['live'] and all(mine[k] == REC['five'][k] for k in mine)
    # free-Euler roles: p=5 needs r = 1 mod 5; fixed roles have p >= 13
    assert M71 % 5 == M103 % 5 == 3 and 797161 % 5 == 1
    assert all(r % 3 == 1 for r in (M71, M103, 619, 398581, 797161))


HIGHS = [619, 398581, 797161, M71, M103]


@pytest.mark.parametrize('i', range(5))
def test_seed_scan(i):
    r, scan = HIGHS[i], REC['scans'][i]
    assert scan['high'] == r
    trials = [[s, tree((), seed=s, r=r)] for s in primerange(5, 1501) if s != r]
    assert len(trials) == scan['trials'] == (236 if r == 619 else 237)
    assert dg(trials) == scan['transcript']
    assert {str(s): z['live'] for s, z in trials if z['live']} == scan['live']
    # labels above the cutoff stay in the live assignments
    assert any(max(O) > 1500 for z in scan['live'].values() for _, _, O in z)


def test_seed_union_nodes_and_wording():
    assert sum(sum(s['counts'].values()) for s in REC['scans']) == 21997
    assert sorted({int(s) for sc in REC['scans'] for s in sc['live']}) == REC['small'] == [
        41, 383, 839, 1093, 1097, 1217, 1483]
    # 1093 and 1217 survive at r=398581 even with the actual Euler prime
    # fixed: F(1093) = 3*398581 is a regular source into r.  (Report §5
    # attributes them to freeing the Euler role.)
    assert F(1093) == 3*398581
    for s in (1093, 1217):
        assert tree((797161,), seed=s, p=797161, r=398581)['live']


# -------------------------------------------------------------- envelope
def envelope(small, limit, cap, extra=0, deg=8):
    pads, q = [], limit
    for _ in range(3*cap+extra):
        q = int(nextprime(q))
        pads.append(q)
    L = int(nextprime(limit))
    C, z, a, b = Fr(L+1, L)**2, Fr(L+1, L*L), Fr(7, 25), Fr(1, 20)
    assert 13*a*a > 1 and 431*b*b > 1
    low = [(i, j) for i in range(deg+1) for j in range(deg+1-i)]
    T = sum(min(z, C*a**i*b**j) for i, j in low if i+j)
    T += C*(1/((1-a)*(1-b))-sum(a**i*b**j for i, j in low))
    up = (Fr(3, 2)*Fr(13, 12)*Fr(431, 430)*prod(Ia(s) for s in small)
          * prod(Fr(q, q-1) for q in pads)/(1-T))
    return pads, T, up


def test_envelope_and_margins():
    pads, T, up = envelope(REC['small'], 1500, 160)
    assert len(pads) == 480 and pads[0] == 1511 and pads[-1] == 5441
    assert pads == REC['upper']['padding']
    assert T == Fr(3743974980648, 423625966796875) == Fr(REC['upper']['tail'])
    assert up == Fr(REC['upper']['upper']) and 2-up == Fr(REC['upper']['margin'])
    assert abs(float(up)-1.989104325) < 1e-9
    assert envelope(REC['small'], 1500, 160, 30)[2] < 2 < envelope(REC['small'], 1500, 160, 31)[2]
    assert envelope([41, 383], 800, 160)[2] > 2
    rows = [*REC['layers'].values(), REC['five'], *REC['scans']]
    least = min(Fr(z['least_lower']) for z in rows if z['least_lower'])-2
    assert least == Fr(REC['lower_margin']) and abs(float(least)-3.38675e-5) < 1e-10
    # (t+1)/t^2 <= min(z, C x^i y^j) on real monomial sources above 1500
    L = 1511
    for s in primerange(L, 200000):
        v = F(s)
        if s % 3 == 2:
            for q1, q2 in ((13, 431), (13, 619), (37, 797161)):
                i = j = 0
                while v % q1 == 0:
                    v //= q1
                    i += 1
                while v % q2 == 0:
                    v //= q2
                    j += 1
                if v == 1:
                    assert Fr(s+1, s*s) <= Fr(L+1, L)**2*Fr(7, 25)**i*Fr(1, 20)**j
                v = F(s)


def test_coverage():
    old = PREV['excluded']
    assert len(old) == 18 and len(REC['uniform']) == 21
    assert [n for n in range(9, 59, 2) if all(n % d for d in old)] == [13]
    left = [n for n in range(59, 164, 2) if all(n % d for d in old)]
    assert left == sorted(REC['uniform']+[71, 103, 163])
    assert {65, 91} <= set(REC['uniform'])
    # multiples of 13 in range are 65, 91 (uniform) and 117, 143 (9, 11)
    assert [n for n in range(59, 162, 2) if n % 13 == 0] == [65, 91, 117, 143]
    assert REC['cap'] == 160


# ------------------------------------------------------------------ gates
def gate(v, p=PREV, prem=t.PREMISES):
    return x.verify_bound(v, p, accepted_premises=prem)


def test_gate_mutations(monkeypatch):
    assert gate(REC)
    for path, new in ((('cap',), 162), (('limit',), 1499), (('lower_margin',), '0'),
                      (('uniform',), REC['uniform']+[163]),
                      (('roles',), {k: v for k, v in REC['roles'].items() if k != '71'})):
        bad = deepcopy(REC)
        bad[path[0]] = new
        assert not gate(bad)
    for d in REC['layers']:
        bad = deepcopy(REC)
        del bad['layers'][d]
        assert not gate(bad)
    bad = deepcopy(REC)
    bad['scans'][1]['live'].pop('1217')
    assert not gate(bad)
    bad = deepcopy(PREV)
    bad['excluded'] = bad['excluded']+[163]
    assert not gate(REC, bad)
    for prem in ((), t.PREMISES[:-1], t.PREMISES[1:], x.prior.SIEVE_PREMISES):
        assert not gate(REC, PREV, prem)
    # forged self-consistent reduced replay: shorter scan + matching record()
    monkeypatch.setattr(x, 'LIMIT', 800)
    assert not gate(REC)
    monkeypatch.undo()
    reduced = deepcopy(REC)
    reduced['scans'] = reduced['scans'][:4]
    monkeypatch.setattr(x, 'record', lambda: reduced)
    assert not gate(reduced) and not gate(REC)


def test_composite_order_factor(monkeypatch):
    g, fs = x.ORDERS[14425532687]
    monkeypatch.setitem(x.ORDERS, 14425532687, (g, (2, 53, 59, 67*173, 199)))
    with pytest.raises(ValueError):
        x.check_primes()
    monkeypatch.undo()
    # a composite entry with a consistent-looking factor list is rejected
    monkeypatch.setitem(x.ORDERS, 10**10+1, (2, (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5)))
    with pytest.raises(ValueError):
        x.check_primes()


def test_hook_preserves_default():
    for d in (9, 13, 21):
        a = t.replay(t.LAYERS[d])
        assert a == t.replay(t.LAYERS[d], factor_witnesses=None) == t.replay(
            t.LAYERS[d], factor_witnesses=t.witnesses)
    assert x.prior.verify_bound(PREV, accepted_premises=t.PREMISES)


def test_in_memory_record_passes_bound_gate():
    assert x.verify_sieve(x.record(), accepted_premises=t.PREMISES)
    assert gate(x.record())


# ----------------------------------------------- Section 2 and 4 lemmas
def test_ordered_edges_on_prime_labels():
    for u in primerange(7, 30000):
        if u % 3 != 1:
            continue
        roots = [s for s in range(1, u) if F(s) % u == 0] if u < 2000 else None
        if roots is None:
            g = sympy.primitive_root(u)
            w = pow(g, (u-1)//3, u)
            roots = sorted((w, w*w % u))
        assert len(roots) == 2 and sum(roots) == u-1
        both = [s for s in roots if isprime(s) and s != 3]
        if len(both) == 2:
            assert {s % 3 for s in both} == {1, 2}
        assert all(F(s) < u*u for s in roots)
    for s in primerange(5, 20000):
        big = [q for q, e in factorint(F(s)).items() for _ in range(e) if q > s]
        assert len(big) <= 1
        m = F(s)//(3 if s % 3 == 1 else 1)
        if isprime(m):
            assert big == [m]
    assert F(313) == 3*181**2


def test_k0_cut_and_layers():
    for n in range(3, 80, 2):
        M = (3**n-1)//2
        assert M % 3 == 1
        fac = factorint(M, limit=10**6)
        known = {q: e for q, e in fac.items() if isprime(q)}
        assert all(q % 12 in (1, 11) for q in known)
        if len(known) == len(fac):
            assert sum(e for q, e in known.items() if q % 3 == 2) % 2 == 0
    # lifting rule for the input from 3
    for q in primerange(5, 400):
        h = sympy.n_order(3, q)
        for n in range(1, 1200, 2):
            v, m = 0, 3**n-1
            while m % q == 0:
                m //= q
                v += 1
            if n % h:
                assert v == 0
            else:
                a, m, b, k = 0, 3**h-1, 0, n//h
                while m % q == 0:
                    m //= q
                    a += 1
                while k % q == 0:
                    k //= q
                    b += 1
                assert v == a+b
    # primitive prime of Phi_d(3) for odd d > 1
    for d in range(3, 60, 2):
        val = int(cyclotomic_poly(d, 3))
        assert val % 2 and val % 3
        assert any(sympy.n_order(3, q) == d and q % (2*d) == 1
                   for q in factorint(val, limit=10**6) if isprime(q)) or isprime(val)


def test_three_adic_balance_terms():
    def v3(m):
        k = 0
        while m % 3 == 0:
            m //= 3
            k += 1
        return k
    for r in primerange(5, 120):
        for a in range(2, 40, 2):
            s = sum(r**i for i in range(a+1))
            assert v3(s) == (v3(a+1) if r % 3 == 1 else 0)
        if r % 4 == 1:
            for e in range(1, 40, 4):
                s = sum(r**i for i in range(e+1))
                assert v3(s) == v3(e+1)+(v3(r+1) if r % 3 == 2 else 0)
        if r % 3 == 1:
            assert v3(F(r)) == 1


def test_overload_instance_43():
    """Brute-force every (high, Euler) choice for the local pattern of §2."""
    q43 = 380808546861411923
    edges = {431: {7: 1, 67: 1}, q43: {7: 1, 79: 1}, 67: {7: 2}, 79: {7: 2}}
    for s, tg in edges.items():
        assert all(F(s) % q**e == 0 for q, e in tg.items()) and s % 4 == 3
    verts = [431, q43, 67, 79, 7]

    def overloaded(high, euler):
        seen, todo, inc = set(), [431, q43], Counter()
        while todo:
            s = todo.pop()
            if s in seen or s in (high, euler):
                continue
            seen.add(s)
            for q, e in edges.get(s, {}).items():
                inc[q] += e
                todo.append(q)
        return any(inc[u] >= 3 for u in seen)

    for high, euler in product([0]+verts, [0]+[v for v in verts if v % 4 == 1]):
        if 7 not in (high, euler):
            assert overloaded(high, euler)
    assert not overloaded(7, 0)
    # a SHARED intermediate defeats the pattern: distinctness is necessary
    edges = {431: {7: 1, 67: 1}, q43: {7: 1, 67: 1}, 67: {7: 2}}
    assert not overloaded(67, 0)


# ------------------------------------------------------- Section 3 sieve
def test_sieve_constants():
    assert 14*1728*24**2 == 13934592 and (2/3)**3*0.5*0.5/64 == pytest.approx(1/864)
    assert 1+4*pi < 14
    for lz in (1.0, 1.5, 3.0, 8.0, 13.0):
        z, s = exp(lz), 1+1/lz
        primes = list(primerange(2, int(z)+1))
        assert sum(3*log(q)/q for q in primes) <= 6*lz
        assert (1+lz)/((1-exp(-1))*lz) <= 4
        # worst case: two split primes (the smallest) carry no root classes
        split = [q for q in primes if q % 3 == 1]
        P = prod(q/(q-(3 if q % 3 == 1 and q not in split[:2] else 1)) for q in primes)
        assert P >= lz**2/864
    for lx in (24.0, 30.0, 100.0, 1e4):
        assert 3*exp(lx/24-lx)*lx**2 <= 15000000-13934592


@pytest.mark.parametrize('X,z', [(20000, 13), (60000, 19), (60000, 31)])
def test_large_sieve_inequality_toy(X, z):
    """G|S| <= (D^2+4 pi x) with exactly the weights of §3 (Q empty)."""
    qs = list(primerange(2, z+1))
    rho = {q: 3 if q % 3 == 1 else 1 for q in qs}
    S = [s for s in primerange(z+1, X+1) if all(F(s) % q for q in qs if q % 3 == 1)]
    D = isqrt(X)
    G = 0.0
    def walk(i, d, g):
        nonlocal G
        if d > D:
            return
        if i == len(qs):
            G += g
            return
        walk(i+1, d, g)
        walk(i+1, d*qs[i], g*rho[qs[i]]/(qs[i]-rho[qs[i]]))
    walk(0, 1, 1.0)
    assert S and G*len(S) <= (D*D+4*pi*X)
