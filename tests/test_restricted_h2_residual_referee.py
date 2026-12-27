"""M7b.8 independent referee replay (Claude, 27 Dec 2026).

Tested against 88760f2 (base 4614a8d). Exponent layers, trees, the
conditional-primality sieve, sampling constants, squarefree sums and both
envelopes are re-implemented here and share no code with sigmagraph;
only the gate tests import the module. Needs sympy and numpy.
The middle interval is rebuilt from scratch (about five minutes).
"""
from collections import Counter
from copy import deepcopy
from fractions import Fraction as Fr
from functools import lru_cache
from math import isqrt, log, prod
import hashlib
import json
import random
from pathlib import Path

import pytest
sympy = pytest.importorskip('sympy')
np = pytest.importorskip('numpy')
from sympy import factorint, isprime, primerange

from sigmagraph import restricted_h2_residual as m

t = m.t
NOTES = Path(__file__).parents[1]/'notes'
V8, V7, U6, P5 = [json.loads((NOTES/f'm7b-{name}.json').read_text()) for name in (
    '8-arithmetic-record', '7-arithmetic-record', '6-arithmetic-record', '5-arithmetic-record')]
M13, M71, M103 = [(3**d-1)//2 for d in (13, 71, 103)]
ROLES = [(13, 0, M13), (13, M13, 398581), (71, 0, M71), (103, 0, M103), (103, M103, 619)]
HIGHS = {r for _, _, r in ROLES}
L0, Y, S18 = 100_000, 100_000_000, 10**18
KS = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
Q11 = sum(619**i for i in range(11))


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
SMALLP = list(primerange(3, 20000))
EXTRA7 = tuple(V7['extra'])
_cache = {}


def wit(n):
    """M7b.7 expansion rule: trial primes, a prime cofactor below 1e14, extras."""
    if n not in _cache:
        assert n % 2 == 1
        k, used = n, []
        for q in SMALLP:
            if q*q > k:
                break
            while k % q == 0:
                used.append(q)
                k //= q
        if 1 < k < 10**14 and isprime(k):
            used.append(k)
            k = 1
        for q in EXTRA7:
            while k % q == 0:
                used.append(q)
                k //= q
        _cache[n] = tuple(used), k
    return _cache[n]


def tree(labels, p=0, r=0):
    events, live, counts = [], [], Counter()

    def rec(O_, eu, hi, inc, lo):
        def ev(reason, q=0):
            counts[reason] += 1
            events.append([sorted(O_), eu, hi, sorted(map(list, inc.items())), str(lo), reason, q])
        if any(inc[s] > 2 for s in O_):
            return ev('capacity')
        if lo > 2:
            return ev('abundant')
        pend = [q for q in inc if q not in O_ and q not in (3, eu, hi)]
        if not pend:
            live.append([eu, hi, sorted(O_)])
            return ev('open')
        q = min(pend)
        ev('split', q)
        rec(O_ | {q}, eu, hi, inc+Counter(wit(F(q))[0]), lo*Ia(q))
        if not eu and q % 4 == 1:
            rec(O_, q, hi, inc+Counter(wit((q+1)//2)[0]), lo*Ia(q, 1))
        if not hi:
            rec(O_, eu, q, inc, lo*Ia(q, 4))

    inc, lo = Counter(labels), Ia(3, 8)
    if p:
        inc, lo = inc+Counter(wit((p+1)//2)[0]), lo*Ia(p, 1)
    if r:
        lo *= Ia(r, 4)
    rec(frozenset(), p, r, inc, lo)
    return dict(counts=dict(counts), live=live, digest=dg(events))


# --------------------------------------------------------- exponent rows
def test_q11_and_supplements():
    q, g, fs = V8['order']
    assert q == Q11 == (619**11-1)//618 and g == 2
    assert prod(fs) == q-1 and all(trial_prime(l) for l in fs)
    assert pow(2, q-1, q) == 1 and all(pow(2, (q-1)//l, q) != 1 for l in set(fs))
    assert isprime(q) and all(trial_prime(x) for x in V8['extra'])


def my_rows():
    out = []
    for d, p, r in ROLES:
        for b in (r, p):
            if b:
                out.append((d, p, r, b))
    return out


@pytest.mark.parametrize('i', range(7))
def test_exponent_row(i):
    d, p, r, b = my_rows()[i]
    row = V8['exponents'][i]
    assert (row['d'], row['p'], row['r'], row['base']) == (d, p, r, b)
    excluded = []
    for k in KS:
        layer = sum(b**j for j in range(k))
        if b == p:
            layer = sum(b**(2*j) for j in range(k))      # (p^2k-1)/(p^2-1)
            # together with the Euler half it divides sigma(p^e)/2 when k | (e+1)/2
            e = 2*k-1
            assert (sum(p**j for j in range(e+1))//2) % (layer*((p+1)//2)) == 0
        else:
            assert sum(b**j for j in range(3*k)) % layer == 0
        fs, rest = wit(layer)
        fs = list(fs)
        for q in (*V8['extra'], Q11):
            while rest % q == 0:
                fs.append(q)
                rest //= q
        rec = row['trials'][str(k)]
        assert sorted(fs) == sorted(rec['labels']) and str(rest) == rec['unused']
        assert prod(fs)*rest == layer and all(isprime(q) for q in fs)
        mine = tree(fs, p=p, r=r)
        assert mine['digest'] == rec['digest'] and mine['counts'] == rec['counts']
        if not mine['live']:
            excluded.append(k)
    assert excluded == row['excluded'] and 3 in excluded


def test_exponent_summary():
    rows = V8['exponents']
    assert len(rows) == 7 and sum(len(r['trials']) for r in rows) == 70
    assert sum(sum(z['counts'].values()) for r in rows for z in r['trials'].values()) == 883
    open_ = {(r['d'], r['p'] != 0, r['base'] == r['r']): sorted(set(KS)-set(r['excluded'])) for r in rows}
    assert open_ == {(13, False, True): [17], (13, True, True): [], (13, True, False): [],
                     (71, False, True): [7], (103, False, True): [5],
                     (103, True, True): [], (103, True, False): []}
    assert sum(len(v) for v in open_.values()) == 3
    # r and the fixed Euler primes are split, so neither adds to v_3 once 3 is excluded
    assert all(q % 3 == 1 for q in (M13, 398581, M71, M103, 619))
    assert min(k for k in range(3, 80, 2) if all(k % q for q in KS)) == 37


# ------------------------------------------------------ middle interval
@lru_cache(None)
def rebuilt():
    retained = V7['retained']
    split_small = [q for q in primerange(7, L0+1) if q % 3 == 1]
    absent = [q for q in split_small if q not in set(retained)]
    B = [q for q in primerange(5, 1501) if q not in (619, 1093)]
    sieve = np.ones(Y+1, dtype=bool)
    sieve[:2] = False
    for q in range(2, 10001):
        if sieve[q]:
            sieve[q*q::q] = False
    primes = np.nonzero(sieve[L0+1:])[0].astype(np.int64)+L0+1
    del sieve
    f = primes*primes+primes+1
    inS = np.ones(len(primes), dtype=bool)
    for q in absent:
        inS &= (f % q != 0)
    S = primes[inS]
    vals = f[inS]//np.where(S % 3 == 1, 3, 1)
    # possible split labels in (L0, Y]
    euler = (primes % 12 == 1)
    idx = np.nonzero(euler)[0]
    ok = np.ones(len(idx), dtype=bool)
    for u in B:
        ok &= ((primes[idx]+1) % u != 0)
    euler[:] = False
    euler[idx[ok]] = True
    target = (primes % 3 == 1) & (inS | euler | np.isin(primes, list(h for h in HIGHS if h <= Y)))
    T = sorted(retained)+primes[target].tolist()
    for q in reversed(T):                       # opposite order to the module
        w = next(x for b in range(2, q) if (x := pow(b, (q-1)//3, q)) != 1)
        assert (w*w+w+1) % q == 0
        for u in (w, q-1-w):
            first = u+((L0+1-u+q-1)//q)*q
            if first > Y:
                continue
            arr = np.arange(first, Y+1, q, dtype=np.int64)
            pos = np.searchsorted(S, arr)
            pos = pos[pos < len(S)]
            pos = pos[S[pos] == arr[:len(pos)]] if len(pos) == len(arr) else pos[np.isin(S[pos], arr)]
            while len(pos):
                vals[pos] //= q
                pos = pos[vals[pos] % q == 0]
    return S, vals, set(T), absent, B


def role_possible(R, B):
    if R in HIGHS:
        return True
    if R % 4 == 1 and all((R+1) % u for u in B):
        return True
    return all(F(R) % u for u in B if u % 3 == 1)


@lru_cache(None)
def survivors():
    S, vals, T, absent, B = rebuilt()
    out, units, acc, composite = [], 0, S18, 0
    for s, R in zip(S.tolist(), vals.tolist()):
        if R == 1:
            units += 1
        elif not (R > Y and role_possible(R, B) and pow(2, R-1, R) == 1):
            continue
        elif not isprime(R):
            composite += 1
        out.append(s)
        acc = -(-acc*s//(s-1))
    return out, units, acc, composite


def test_middle_product_and_digest():
    S, vals, T, absent, B = rebuilt()
    out, units, acc, composite = survivors()
    mid = V8['middle']
    assert len(S) == mid['before'] == V7['count'] == 890748
    assert len(out) == mid['after'] == 241702 and units == mid['units'] == 5605
    assert dg(out) == mid['digest'] and acc == mid['rounded'] == 1022702908006110815
    assert int(vals.max()) < (Y+1)**2
    assert len(B) == 235 and len(absent)+322 == len([q for q in primerange(7, L0+1) if q % 3 == 1])
    # no surviving remainder is a base-2 pseudoprime: every kept R>1 is in fact prime,
    # although the argument never needs that
    assert composite == 0
    assert pow(2, 340, 341) == 1 and not isprime(341)      # Fermat alone certifies nothing


def test_direct_factorization_sample():
    S, vals, T, absent, B = rebuilt()
    kept = set(survivors()[0])

    def in_T(q):
        if q <= L0:
            return q in T
        if q > Y or q % 3 != 1:
            return False
        if q in HIGHS or all(F(q) % a for a in absent):
            return True
        return q % 4 == 1 and all((q+1) % u for u in B)

    rng = random.Random(8)
    seen_composite = 0
    for i in rng.sample(range(len(S)), 1500)+list(range(300)):
        s = int(S[i])
        fac = factorint(F(s))
        assert fac.pop(3, 0) == (1 if s % 3 == 1 else 0)
        assert all(q % 3 == 1 for q in fac)
        R = prod(q**e for q, e in fac.items() if not in_T(q))
        assert R == int(vals[i]) == prod(q**e for q, e in fac.items() if q not in T)
        left = [q for q in fac if not in_T(q)]
        keep = R == 1 or (len(left) == 1 and fac[left[0]] == 1 and R > Y and role_possible(R, B))
        if len(left) > 1 or (left and left[0] <= Y):
            seen_composite += 1
            assert R <= Y or not isprime(R)
        assert keep == (s in kept)
    assert seen_composite > 100            # most hypothetical remainders are not prime


def test_cofactor_argument_edges():
    # strict endpoint: the largest candidate still has F(s) < (Y+1)^2
    assert F(Y) < (Y+1)**2 and (Y+1)*(Y+1) > F(Y)
    # split s: F(s)/3 - 1 = (s-1)(s+2)/3, which s need not divide
    for s in (7, 13, 100003):
        assert F(s)//3-1 == (s-1)*(s+2)//3 and (F(s)//3-1) % s != 0
    # index conventions used by the module
    for i in range(50, 400):
        n = 2*i+1
        assert (n % 3 == 1) == (i % 3 == 0) and (n % 4 == 1) == (i % 2 == 0)
        for u in (5, 7, 11, 1499):
            assert ((n+1) % u == 0) == (i % u == u-1)


# ----------------------------------------------------- sampling constants
def test_sampling_thresholds_and_integration():
    c = list(map(Fr, V7['analytic']['coefficients']))
    steps = ((32, 6, Fr(180, 100), 62, 37), (48, 8, Fr(208, 100), 57, 34),
             (80, 10, Fr(231, 100), 53, 32), (160, 12, Fr(249, 100), 50, 30))
    for (L, k, h, g, e), rec in zip(steps, V8['analytic']['counts']):
        assert log(k) <= float(h)
        # h bounds log k: exp(h) >= k by a lower Taylor sum
        assert sum(h**j/Fr(prod(range(1, j+1))) for j in range(20)) >= k
        ratio = Fr(1, 2)-h/L
        assert ratio*L >= 10
        mine = [(1+Fr(2, k*k))/(ci*ratio**2)+Fr(2*L*L, k*2**(L//2)) for ci in c]
        assert list(map(str, mine)) == rec and mine[0] < g and mine[1] < e
        assert 2.718281828**(L/2) > 2**(L//2)
    for col, start, out in ((0, 67, Fr(591, 10)), (1, 40, Fr(707, 20))):
        pieces = [(24, start)]+[(s[0], s[3+col]) for s in steps]

        def tail(z):                      # integral of C(w)/w^2 from z to infinity
            total = Fr(0)
            for j, (a, C) in enumerate(pieces):
                b = pieces[j+1][0] if j+1 < len(pieces) else None
                lo = Fr(max(Fr(z), a))
                if b is None:
                    total += C/lo
                elif lo < b:
                    total += C*(1/lo-Fr(1, b))
            return total
        assert 24*tail(24) == out == Fr(V8['analytic']['uniform'][col])
        grid = [Fr(24)+Fr(j, 8) for j in range(0, 1400)]
        assert all(z*tail(z) <= out for z in grid)
        assert all(grid[j]*tail(grid[j]) >= grid[j+1]*tail(grid[j+1]) for j in range(len(grid)-1))
    assert tail(32) == Fr(169, 160) == Fr(V8['analytic']['remainder'])


# -------------------------------------------------------------- envelopes
@lru_cache(None)
def G_brackets(levels, scale=10**30):
    D = max(levels)
    spf = list(range(D+1))
    for i in range(2, isqrt(D)+1):
        if spf[i] == i:
            for j in range(i*i, D+1, i):
                if spf[j] == j:
                    spf[j] = i
    out, lo, hi, want = {}, 0, 0, set(levels)
    for n in range(1, D+1):
        k, num, den, sq = n, 1, 1, True
        while k > 1:
            q = spf[k]
            k //= q
            if k % q == 0:
                sq = False
                break
            rho = 3 if q % 3 == 1 else 1
            num, den = num*rho, den*(q-rho)
        if sq:
            lo += scale*num//den
            hi += -(-scale*num//den)
        if n in want:
            out[n] = (Fr(lo, scale), Fr(hi, scale))
    return out


def test_envelopes():
    up, old = V8['upper'], V7['upper']
    levels = tuple(isqrt(1600**2 << j) for j in range(9, 20))
    assert [b[1] for b in up['extra']] == list(levels) and max(levels) <= Y
    br = G_brackets(levels)
    total = sum(Fr(b[3]) for b in old['blocks'])
    for j, (a, D, w, c) in enumerate(up['extra'], 9):
        lo, hi = br[D]
        assert a == Y << j and lo-Fr(8*D, S18) <= Fr(w, S18) <= hi
        g = Fr(w, S18)*Fr(616, 619)**2
        mine = (Fr(694, 1000)-Fr(Y, 2*a))/g+(2*D+2*D*D/g)/(2*a)
        assert mine == Fr(c)
        total += mine
    assert Fr(272, 100)**32 < 2**20*Y and log(2**20*Y) > 32
    uniform = Fr(Y+1, Y)*(total+Fr(169, 160))
    assert uniform == Fr(up['uniform_log']) and uniform < Fr(1485, 1000)
    cap = V8['cap']
    assert cap == 350_000_000

    def bound(cap):
        irregular = sum(Fr(b[3]) for b in old['blocks'][:8])+Fr(2*cap, 256*Y)
        u = Fr(old['regular'])+Fr(Y+1, Y)*irregular
        small = max(b['rounded'] for b in V7['branches'])
        return u, (Fr(3, 2)*Fr(619, 618)*Fr(3217, 3216)*Fr(small*V8['middle']['rounded'], S18**2)
                   * (1+u+u*u/(2*(1-u/3))))
    u, upper = bound(cap)
    assert 0 < u < 1 and str(u) == up['u'] and str(upper) == up['upper']
    assert upper < Fr(199444, 10**5) and 2-upper == Fr(up['margin'])
    assert bound(400_000_000)[1] > 2
    assert all(b['first_euler'] in (0, 3217) for b in V7['branches'])
    assert all(b['p'] > 3217 for b in V7['branches'] if b['p'])


# ------------------------------------------------------------------ gates
def gate(v8=V8, v7=V7, u=U6, p=P5, prem=None):
    prem = m.prior.prior.ext.prior.SIEVE_PREMISES if prem is None else prem
    return m.verify_sieve(v8, v7, u, p, accepted_premises=prem)


def test_gates_and_mutations(monkeypatch):
    assert gate()
    assert not gate(prem=()) and not gate(prem=m.prior.prior.ext.prior.SIEVE_PREMISES[:-1])
    for key, new in (('cap', 400_000_000), ('previous', '0'*64), ('extra', V8['extra'][:-1])):
        bad = deepcopy(V8)
        bad[key] = new
        assert not gate(bad)
    bad = deepcopy(V8)
    bad['middle']['after'] -= 1
    assert not gate(bad)
    bad = deepcopy(V8)
    bad['exponents'][0]['excluded'].append(17)
    assert not gate(bad)
    bad = deepcopy(V7)
    bad['retained'] = bad['retained'][:-1]
    assert not gate(v7=bad)
    assert not gate(v7={}) and not gate(u={}) and not gate(p={})
    with monkeypatch.context() as mp:
        mp.setattr(m, 'FACTORS', m.FACTORS[:-2]+(394811*212561,))
        assert not gate()
    with monkeypatch.context() as mp:
        mp.setattr(m, 'CAP', 400_000_000)
        assert not gate()
