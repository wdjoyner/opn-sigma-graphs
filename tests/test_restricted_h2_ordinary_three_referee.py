"""Independent referee tests for M7b.3b (PR #16).

Search and tail routines are written from the report's mathematics (SymPy, exact
Fractions); repository imports are used only to compare records, rows and gates.
HiGHS/float results are not used.  Parameter sensitivity checks document that the
f=2 closure, unlike the f=4 closure of M7b.3a, is NOT robust to the exact slot count
or the pinned (DEGREE, SCALE) = (10, 10**6).
"""
import copy
import json
from collections import Counter
from fractions import Fraction as Fr
from functools import lru_cache
from math import isqrt
from pathlib import Path

import pytest
from sympy import factorint, primerange, nextprime

from sigmagraph.certificates import (
    RESTRICTED_SCOPE, IMPORTED_SCOPE, M7B_CASES, M7B_RESIDUES,
    M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION, M7B3_VALUATIONS,
    M7B3B_PROOF, verify_certificate_record)
from sigmagraph.restricted_h2_small_v3 import build_small_v3_model
from sigmagraph.restricted_h2_ordinary_three import (
    CASES, _regular_sum, two_record, build_ordinary_three_model,
    ordinary_three_problem)


@lru_cache(None)
def fac(n): return tuple(sorted(factorint(n).items()))
nextprime = lru_cache(None)(nextprime)
def Isq(p): return Fr(p*p+p+1, p*p)          # abundancy of p^2 (exact)

@lru_cache(None)
def reg_sum(p0, known, unk_lower, D=10, B=10**6):
    """Upper bound T on sum_{regular residue-two ordinary s>=p0} z_s, z_s=(s+1)/s^2.
    known: sorted actual residue-one nonordinary primes; unk_lower: lower labels for the others."""
    b = tuple(known) + tuple(unk_lower)
    if not b: return Fr(0)
    nk = len(known)
    r = [Fr(isqrt(B*B//q)+1, B) for q in b]
    for q, ri in zip(b, r): assert ri*ri*q > 1 and ri < 1      # r_i > 1/sqrt(b_i), r_i<1
    z0 = Fr(p0+1, p0*p0); C = Fr(p0+1, p0)**2
    head_all = Fr(0); low = Fr(0)
    # enumerate exponent vectors with 1<=d<=D
    def rec(i, d, n, w, unk):
        nonlocal head_all, low
        if i == len(b):
            if d == 0: return
            head_all += w
            if unk:
                low += min(z0, C*w)
            else:
                t = isqrt(4*n-3)
                if t*t == 4*n-3 and t % 2 == 1:
                    s = (t-1)//2
                    if s >= p0 and s % 6 == 5: low += Fr(s+1, s*s)
            return
        for a in range(D-d+1):
            rec(i+1, d+a, n*b[i]**a, w*r[i]**a, unk or (a > 0 and i >= nk))
    rec(0, 0, 1, Fr(1), False)
    full = Fr(1)
    for ri in r: full /= (1-ri)
    # full = sum over all vectors of prod r^a ; vectors with d<=D (including d=0) sum:
    # recompute exactly the sum_{d<=D}
    sm = Fr(0)
    def rec2(i, d, w):
        nonlocal sm
        if i == len(b): sm += w; return
        for a in range(D-d+1): rec2(i+1, d+a, w*r[i]**a)
    rec2(0, 0, Fr(1))
    return low + C*(full - sm)

def search(name, k, e2, L, D=10, B=10**6, record=True, tscale=1, Umod=0, Mmod=0, kmod=0):
    U0 = 2 - int(e2) + Umod
    primes = list(primerange(5, L+1))
    stop = len(primes)
    pad = []; t = L
    while len(pad) < 40:
        t = nextprime(t); pad.append(t)
    allp = primes + pad
    stat = Counter(); surv = []
    stack = [(0, {}, {13: 1}, Fr(13, 9), Fr(13, 9))]
    while stack:
        i, st, inc, lo, up = stack.pop()
        stat["nodes"] += 1
        p0 = allp[i]
        H = [q for q, v in st.items() if v == 2]
        E = [q for q, v in st.items() if v == 3]
        O1 = [q for q, v in st.items() if v == 1 and q % 3 == 1]
        known = sorted(q for q in H+E if q % 3 == 1)
        inc3 = inc.get(3, 0)
        if (len(H) > 2 or len(E) > 1 or len(O1) > U0 or len(known) > k
                or len(H)+len(E)-len(known) > 3-k or inc3 > 2):
            stat["budget"] += 1; continue
        if any(st.get(q) == 0 for q in inc):
            stat["absent"] += 1; continue
        if any(inc.get(q, 0) > 2 for q, v in st.items() if v == 1):
            stat["capacity"] += 1; continue
        pend = [q for q in inc if q not in st and q != 3]
        forced = [q for q in pend if q % 3 == 1]
        if len(forced)+len(O1)+len(known) > U0+k:
            stat["pending"] += 1; continue
        low = lo
        for q in pend:
            low *= (1+Fr(1, q)) if (q % 4 == 1 and not E) else Isq(q)
        if low > 2:
            stat["lower"] += 1; continue
        M = (3-len(H)-len(E)) + (U0-len(O1)) + (2*U0 - sum(inc.get(q, 0) for q in O1)) + Mmod
        assert M >= len(forced)
        fill = [q for q in allp[i:] if q not in forced][:M-len(forced)]
        assert len(fill) == M-len(forced)
        ub = up
        for q in forced+fill: ub *= Fr(q, q-1)
        if ub < 2:
            unk = [q for q in allp[i:] if q % 3 == 1][:k-len(known)]
            assert len(unk) == k-len(known)
            T = tscale*reg_sum(p0, tuple(known), tuple(unk), D, B)
            if T < 1 and ub < 2*(1-T):
                stat["upper"] += 1; continue
        if i == stop:
            stat["survive"] += 1
            surv.append((tuple(sorted(st.items())), tuple(sorted(pend)))); continue
        p = allp[i]
        for v in ((1, 2, 3) if p in inc else (0, 1, 2, 3)):
            if p == 5:
                if name == "euler2-not5" and v == 3: continue
                if name == "euler5-exp1" and v != 3: continue
                if name.endswith("ordinary5") and v != 1: continue
                if name.endswith("no5no7") and v != 0: continue
            if p == 7 and name.endswith("no5no7") and v != 0: continue
            if v == 2 and (len(H) == 2 or ((e2 or k == 3) and p % 3 == 2)): continue
            if v == 3 and (E or p % 4 != 1 or (p % 3 == 2) != e2): continue
            if v == 1 and p % 3 == 1 and len(O1) == U0: continue
            ninc = dict(inc)
            if v == 1:
                for q, a in fac(p*p+p+1): ninc[q] = ninc.get(q, 0)+a
            elif v == 3:
                for q, a in fac(p+1):
                    if q != 2: ninc[q] = ninc.get(q, 0)+a
            lf = 1 if v == 0 else (1+Fr(1, p) if v == 3 else Isq(p))
            if v == 0: hf = Fr(1)
            elif v == 1: hf = Isq(p)
            elif v == 3 and name == "euler5-exp1": hf = Fr(6, 5)
            else: hf = Fr(p, p-1)
            stack.append((i+1, {**st, p: v}, ninc, lo*lf, up*hf))
    return stat, surv



# ----------------------------------------------------------------- arithmetic
def Ig(p, a=2):
    return Fr(sum(p ** i for i in range(a + 1)), p ** a)


def v(p, n):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def test_elementary_exclusions():
    assert Ig(3) * Ig(5) * Ig(13) * Ig(31) == Fr(20191, 10075) > 2
    assert factorint(31) == {31: 1} and 31 % 4 == 3          # 31 cannot be Euler
    assert factorint(14) == {2: 1, 7: 1}                     # 13 Euler forces 7
    assert Ig(3) * Fr(6, 5) * Ig(7) == Fr(494, 245) > 2      # 5 and 7 cannot coexist
    assert 7 % 4 == 3
    # an exponent >=4 or an Euler exponent only increases abundancy
    assert all(Ig(7, a) > Ig(7, 2) for a in (4, 6, 8)) and all(Ig(5, a) >= Fr(6, 5) for a in (1, 5, 9))


def test_five_adic_and_three_adic_budgets():
    assert 5 ** 2 - 5 + 1 == 21
    # 3 | e+1 (e odd) => 6 | e+1 => 7 | sigma(5^e)
    for e in range(1, 200, 4):
        s = sum(5 ** i for i in range(e + 1))
        assert (s % 7 == 0) == ((e + 1) % 3 == 0)
    assert sorted({(r * r + r + 1) % 5 for r in range(5)}) == [1, 2, 3]   # ordinary never gives 5
    # LTE for even a, r = 1 mod 5:   v5(sigma(r^a)) = v5(a+1)
    for r in (11, 31, 41, 61, 71):
        for a in range(2, 400, 2):
            assert v(5, sum(r ** i for i in range(a + 1))) == v(5, a + 1)
    # r != 1 mod 5, a even: 5 never divides sigma(r^a)
    for r in (2, 3, 7, 13, 17, 19, 23, 29):
        for a in range(2, 60, 2):
            if r % 5 != 1:
                assert sum(r ** i for i in range(a + 1)) % 5 != 0 or r % 5 == 0
    # 3-budget: v3(sigma(r^a)) = v3(a+1) for r = 1 mod 3 (a even); 0 for r = 2 mod 3
    for r in (7, 13, 19, 31):
        for a in range(2, 120, 2):
            assert v(3, sum(r ** i for i in range(a + 1))) == v(3, a + 1)
    for r in (5, 11, 17, 23):
        for a in range(2, 120, 2):
            assert v(3, sum(r ** i for i in range(a + 1))) == 0
    # Euler p = 2 mod 3, e = 1 mod 4: v3(sigma(p^e)) = v3(p+1) + v3(e+1)
    for p in (5, 17, 29, 41, 53):
        for e in range(1, 120, 4):
            assert v(3, sum(p ** i for i in range(e + 1))) == v(3, p + 1) + v(3, e + 1)
    # p=5: 2 = U + sum v3(a+1) + v3(6)=1 + v3(e+1)=0  =>  1 = U + sum
    assert v(3, 5 + 1) == 1 and all((e + 1) % 3 for e in range(9, 200, 4) if (e + 1) % 3)


# ----------------------------------------------------------------- search replay
@pytest.mark.parametrize("case", CASES)
def test_independent_replay_matches_record(case):
    stat, surv = search(*case)
    assert surv == []
    assert dict(stat) == dict(two_record()["cases"][CASES.index(case)]["nodes"])


def test_pinned_values():
    rec = json.loads((Path(__file__).resolve().parents[1] / "notes/m7b-3b-arithmetic-record.json").read_text())
    got = [search(*c)[0]["nodes"] for c in CASES]
    assert got == [776, 4617, 11, 10, 4677, 6505] == [c["nodes"]["nodes"] for c in rec["cases"]]


def test_cutoff_independence_and_nonvacuity():
    # larger cutoffs close with the same tree; the pinned L=2000 for p=5,e=1 is close to the edge
    for name, k, e2, L in (("euler2-not5", 2, True, 1500), ("euler5-exp1", 2, True, 3000),
                           ("euler1-k2-no5no7", 2, False, 600), ("euler1-k3-no5no7", 3, False, 600)):
        stat, surv = search(name, k, e2, L)
        assert surv == []
    # too-small cutoffs leave unresolved leaves (so closure is a real finite computation)
    assert search("euler5-exp1", 2, True, 1000)[1]
    assert search("euler5-exp1", 2, True, 1500)[1]
    assert search("euler5-exp1", 2, True, 1800)[1] == []
    assert search("euler2-not5", 2, True, 300)[1]
    assert search("euler1-k3-no5no7", 3, False, 100)[1]


def test_parameter_sensitivity_is_documented():
    # unlike f=4, the f=2 closure depends on (D, B), on the slot count and on T
    assert search("euler2-not5", 2, True, 1000, D=6, B=10 ** 4)[1]
    assert search("euler5-exp1", 2, True, 2000, Mmod=2)[1]
    assert search("euler1-k2-no5no7", 2, False, 300, tscale=3)[1]
    assert search("euler1-k3-no5no7", 3, False, 300, tscale=3)[1]
    assert search("euler2-not5", 2, True, 1000, D=12)[1] == []
    # an unsound relaxation, U0+1, also leaves survivors: U<=2-E2 is load-bearing
    assert search("euler2-not5", 2, True, 1000, Umod=1)[1]


# ----------------------------------------------------------------- tail bound
@pytest.mark.parametrize("p0,known,unknown", [
    (5, (), (7, 13)), (11, (7,), (13,)), (101, (7, 13), ()), (307, (13,), (313,)),
    (2003, (13, 61), (2017,)), (5, (), (7, 13, 19)), (17, (7, 13, 19), ()), (53, (7,), (13, 19))])
def test_tail_matches_repo_and_dominates_actual_sums(p0, known, unknown):
    assert reg_sum(p0, known, unknown) == _regular_sum(p0, known, unknown)
    support = set(known + unknown)
    smax = 400000
    actual = Fr(0)
    for s in range(p0 + ((5 - p0) % 6), smax, 6):
        n = s * s + s + 1
        for q in support:
            while n % q == 0:
                n //= q
        if n == 1:
            actual += Fr(s + 1, s * s)
    assert actual <= reg_sum(p0, known, unknown)


def test_tail_with_larger_actual_labels_is_dominated():
    cand = [q for q in primerange(7, 120) if q % 3 == 1]
    lower = tuple(cand[:3])
    for Q in ((7, 13, 19), (7, 13, 31), (13, 19, 31), (19, 31, 37), (7, 31, 43)):
        for p0 in (5, 23, 101):
            actual = Fr(0)
            for s in range(p0 + ((5 - p0) % 6), 200000, 6):
                n = s * s + s + 1
                for q in Q:
                    while n % q == 0:
                        n //= q
                if n == 1:
                    actual += Fr(s + 1, s * s)
            assert actual <= reg_sum(p0, (), lower)


# ----------------------------------------------------------------- model / gate
def accset(name, k):
    a = (M7B_CASES["ordinary"], M7B3_VALUATIONS[2])
    if k is not None:
        a += (M7B_RESIDUES[k],)
    if name != "ordinary5-absent":
        a += (M7B3B_PROOF, M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION)
    return a


@pytest.mark.parametrize("k", [None, 0, 1, 2, 3])
def test_model_extension_preserves_old_rows(k):
    base = build_small_v3_model(2, eligible_count=k)
    m = build_ordinary_three_model(eligible_count=k)
    assert m.rows[:len(base.rows)] == base.rows and m.variables == base.variables
    new = [r.identifier.split(":")[3] for r in m.rows[len(base.rows):]]
    assert new == ["ordinary5-absent", "contains5or7", "euler2-five", "euler2-minexp"] + (["contains7"] if k == 3 else [])


def test_vacuous_rows_on_default_partition_are_reported():
    m = build_ordinary_three_model(eligible_count=2)
    nnz = {r.identifier.split(":")[3]: len(r.coefficients) for r in m.rows if r.identifier.startswith("m7b3b:")}
    assert nnz["ordinary5-absent"] == 0 and nnz["euler2-five"] == 0     # vacuous 0=0 / 0>=0
    assert nnz["contains5or7"] > 0 and nnz["euler2-minexp"] > 0


@pytest.mark.parametrize("name,k", [("ordinary5-absent", None), ("ordinary5-absent", 1),
                                    ("contains5or7", 2), ("euler2-five", None),
                                    ("euler2-minexp", 2), ("contains7", 3)])
def test_gate_mutations(name, k):
    m, c, b, w = ordinary_three_problem(name, eligible_count=k)
    rec = m.certificate_record(c, b, w)
    acc = accset(name, k)
    assert verify_certificate_record(rec, accepted_assumptions=acc)
    for d in acc:
        with pytest.raises(ValueError):
            verify_certificate_record(rec, accepted_assumptions=tuple(a for a in acc if a != d))
    key = next(iter(w))
    parts = key.split(":")

    def renamed(newparts, scope=None):
        r = copy.deepcopy(rec)
        new = ":".join(newparts)
        for row in r["rows"]:
            if row["identifier"] == key:
                row["identifier"] = new
                if scope:
                    row["scope"] = scope
        r["multipliers"][new] = r["multipliers"].pop(key)
        return r

    for f2 in ("3", "4", "6"):
        p = parts[:]; p[1] = f2
        with pytest.raises(ValueError):
            verify_certificate_record(renamed(p), accepted_assumptions=acc)
    p = parts[:]; p[3] = "made-up"
    with pytest.raises(ValueError):
        verify_certificate_record(renamed(p), accepted_assumptions=acc)
    for t in ("0", "1", "2", "3"):
        if t != parts[2]:
            p = parts[:]; p[2] = t
            with pytest.raises(ValueError):
                verify_certificate_record(renamed(p), accepted_assumptions=acc)
    wrong = IMPORTED_SCOPE if name == "ordinary5-absent" else RESTRICTED_SCOPE
    with pytest.raises(ValueError):
        verify_certificate_record(renamed(parts, wrong), accepted_assumptions=acc)
    for prefix in ("m7b3:", "m7b:"):
        p = parts[:]; p[0] = prefix[:-1]
        with pytest.raises(ValueError):
            verify_certificate_record(renamed(p), accepted_assumptions=acc)
    if name != "contains7":
        p = parts[:]; p[3] = "contains7"
        with pytest.raises(ValueError):
            verify_certificate_record(renamed(p), accepted_assumptions=acc)
