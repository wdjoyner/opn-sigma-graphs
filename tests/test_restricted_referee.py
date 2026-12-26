"""Independent referee tests for M7a (restrained slice H = 1, n = 3).

Sources read: P. Ochem and J. Zelinsky, arXiv:2607.19746v1 (Lemmas 3-8,
Theorem 1, Questions 9-10); Ochem's project page; M. Petrosian (2026).

Status labels used below:
  PROOF      a finite check or identity that is a complete argument;
  EXACT-LP   exact rational statement about the stated relaxation;
  EVIDENCE   bounded computation supporting an imported theorem;
  DIAGNOSTIC floating-point LP solve (skipped without SciPy).
Nothing here calls LPModel.verify, is_feasible or violations.
"""
from fractions import Fraction as Fr
from math import gcd, isqrt

import pytest
from sympy import factorint, isprime, perfect_power, primerange

from sigmagraph.petrosian import petrosian_problem
from sigmagraph.clayton_hansen import clayton_hansen_problem
from sigmagraph.euler_capacity import euler_capacity_problem
from sigmagraph.relaxation import Scope, edge, mass, x
from sigmagraph.restricted import (
    BOUND_ROW, PUBLISHED_MIN_EXPONENT, TARGET_ROW, abstract_point,
    build_restrained_model, restrained_capacity_problem, sigma_divisible)

from test_petrosian_referee import _lp, expand, infeasible, row_values, sparse

OPTIONS = [{}, {"levels": ()},
           {"nonspecial_fixed": 6, "special_fixed": 5},
           {"modulus": 24, "prime_cuts": (6, 7)}]
SLICE = "H=1; the unique exceptional nonspecial prime is 3"
NEW_ROWS = ["m7a:high-three-count", "m7a:absent-types", "m7a:omega-minimum",
            TARGET_ROW]
F3 = lambda s: s * s + s + 1


def prove_prime(n):
    """Pocklington-Lucas proof by full factorization of n-1, recursively."""
    if n < 2**64:
        return isprime(n)                     # deterministic in this range
    factors = factorint(n - 1)
    for q in factors:
        if not prove_prime(q):
            return False
        if not any(pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1
                   for a in range(2, 300)):
            return False
    return True


def groups(model):
    ts = model.types
    ordinary = [t for t in ts if t.ordinary and t.singleton != 3]
    one = [t for t in ordinary if t.residue % 3 == 1]
    three = [t for t in ts if t.singleton == 3]
    return ordinary, one, three


# ------------------------------------------- 1. Ochem--Zelinsky Lemmas 4-6

def test_divisibility_predicate_and_lemma4_lemma5():
    """PROOF on the sampled range: predicate equals the definition, even
    order never divides an odd a+1 (Lemma 4), and order divisibility
    transfers divisibility of sigma (Lemma 5)."""
    primes = list(primerange(3, 60))
    order = {}
    for t in primes:
        for r in primes:
            if r != t:
                v, d = t % r, 1
                while v != 1:
                    v, d = v * t % r, d + 1
                order[r, t] = d
    for t in primes:
        for a in range(0, 31):
            total = sum(t**i for i in range(a + 1))
            div = {r for r in primes if total % r == 0}
            assert div == {r for r in primes if sigma_divisible(t, a, r)}
            if a % 2 == 0:
                assert all(order[r, t] % 2 for r in div)           # Lemma 4
            for xx in div:                                         # Lemma 5
                if (t - 1) % xx:
                    for s in primes:
                        if s not in (xx, t) and (t - 1) % s and order[xx, t] % order[s, t] == 0:
                            assert s in div
    # Factor-chain facts quoted in the preprint (Section 3).
    assert order[107, 127] == 106 if (107, 127) in order else pow(127, 53, 107) != 1
    assert sigma_divisible(3, PUBLISHED_MIN_EXPONENT, 13)          # 3^3 = 1 mod 13
    assert not sigma_divisible(3, 10**30, 5)                       # order 4 is even


def test_lemma6_three_is_a_nonresidue_for_p_equal_5_mod_12():
    """EVIDENCE for the reciprocity step (the proof is (3/p) = (p/3) = -1):
    no Euler prime p = 2 mod 3 can divide sigma(3^q) for even q."""
    count = 0
    for p in primerange(5, 60000):
        if p % 12 == 5:
            assert pow(3, (p - 1) // 2, p) == p - 1
            for q in (4, 6, 22, 100, PUBLISHED_MIN_EXPONENT, 10**40):
                assert not sigma_divisible(3, q, p)
            count += 1
    assert count > 1400


def test_lemma6_and_lemma7_counting_steps():
    """PROOF of the two bookkeeping steps for n != 3 and 3 not dividing N."""
    # p = 2 mod 3, 3 ordinary: one copy of 3 comes from p+1, so at most one
    # ordinary prime is 1 mod 3; omega >= 10 leaves >= 8 ordinary, >= 7 of
    # them not 1 mod 3, at most 2 of those reach the capacity-2 target.
    ordinary_min = 10 - 2
    assert ordinary_min - 1 - 2 == 5 > 1          # five solutions of F(s) = n^a
    # sigma(3^2) = 13 is 1 mod 3, so 3 itself is one of the seven sources.
    assert F3(3) == 13 and 13 % 3 == 1
    # p = 2 mod 3 forces 3 | p + 1 | sigma(p^e) for odd e.
    assert all(sum(p**i for i in range(e + 1)) % 3 == 0
               for p in (5, 17, 29, 41) for e in (1, 5, 9))


# ---------------------------------- 1. Diophantine inputs to Lemmas 3 and 8

def test_prime_power_values_of_F():
    """EVIDENCE for the imported Nagell--Ljunggren theorem (n = 3):
    x^2+x+1 = y^t, t > 1, only at x = 18 (not prime)."""
    hits = [v for v in range(2, 300000) if perfect_power(F3(v))]
    assert hits == [18] and F3(18) == 7**3
    # Even t is elementary: F(x) lies strictly between consecutive squares.
    assert all(isqrt(F3(v))**2 < F3(v) < (isqrt(F3(v)) + 1)**2 for v in range(1, 5000))


def test_coefficient_three_equation():
    """x^2+x+1 = 3 y^t.  t = 2 has infinitely many solutions (a Pell family),
    including prime x.  EVIDENCE that no member is 3 times a higher power."""
    sols = [(1, 1), (22, 13)]
    for _ in range(300):
        (xa, za), (xb, zb) = sols[-2:]
        sols.append((14 * xb - xa + 6, 14 * zb - za))
    assert all(F3(a) == 3 * z * z for a, z in sols)
    # Every solution of x^2+x+1 = 3z^2 below the bound is in the family.
    brute = [v for v in range(1, 400000) if F3(v) % 3 == 0 and isqrt(F3(v) // 3)**2 == F3(v) // 3]
    assert brute == [a for a, _ in sols if a < 400000]
    # 3p^2 really occurs with prime source and prime p = 1 mod 4:
    assert (313, 181) in sols and isprime(313) and isprime(181) and 181 % 4 == 1
    assert (2288805793, 1321442641) in sols and isprime(2288805793) and isprime(1321442641)
    # No z > 1 in the family is a perfect power: this covers 3y^t for all
    # EVEN t >= 4 (z = y^(t/2)), the case not covered by Nagell's theorem
    # for odd prime exponents.  The theorem behind it: 4Y^4 - 3Z^2 = 1 has
    # only Y = 1 (Bennett--Walsh 1999, b = 2, d = 3).
    assert all(not perfect_power(z) for _, z in sols[1:])
    # PROOF of the reduction: x^2+x+1 = 3y^4  <=>  4y^4 - 3Z^2 = 1, 2x+1 = 3Z.
    for a, z in sols[:40]:
        Z = (2 * a + 1) // 3
        assert 3 * Z == 2 * a + 1 and 4 * z * z - 3 * Z * Z == 1
    # Odd t: direct search for 3y^3, 3y^5, 3y^7 (EVIDENCE).
    for t in (3, 5, 7):
        ys = {3 * y**t for y in range(2, 4000)}
        assert not any(F3(v) in ys for v in range(2, 200000))


def test_exceptional_forms_p_3p_3p2_and_their_exclusion():
    """PROOF: F(a) = r and F(b) = 3r force b = a^2.  EVIDENCE on primes."""
    for a in range(2, 3000):
        r = F3(a)
        b = r - a - 1
        assert b == a * a and F3(b) == r * (a * a - a + 1)   # so F(a^2) = 3r iff a = 2
    assert F3(4) == 3 * F3(2) and not isprime(4)
    primes_r, three_r, three_r2 = set(), set(), []
    for s in primerange(5, 400000):
        v = F3(s)
        if s % 3 == 2:
            if isprime(v):
                primes_r.add(v)
        else:
            m = v // 3
            assert v % 9 != 0                                 # v_3(F(s)) = 1
            if isprime(m):
                three_r.add(m)
            elif isqrt(m)**2 == m and isprime(isqrt(m)):
                three_r2.append(s)
    assert len(primes_r) > 2000 and len(three_r) > 2000
    assert not primes_r & three_r
    assert three_r2 == [313]


# ------------------------------------------ 2. the certificate X <= 2 v3 + 2

@pytest.mark.parametrize("options", OPTIONS)
@pytest.mark.parametrize("published", [False, True])
def test_capacity_certificate_by_independent_expansion(options, published):
    m, c, b, w = restrained_capacity_problem(published_bound=published, **options)
    ordinary, one, three = groups(m)
    want = {x(t): Fr(-1) for t in ordinary}
    want.update({mass(t): Fr(2) for t in three})
    assert sparse(m, c) == want and b == -2            # objective is 2 v3 - X
    lhs, rhs = expand(m, w)
    assert lhs == want and rhs == -2
    # Only one slice row is used, and never the imported exponent bound.
    assert [k for k in w if k.startswith("m7a:")] == [TARGET_ROW]
    assert BOUND_ROW not in w and w[TARGET_ROW] == 1
    # Intermediate step Y <= 2U from balance at ordinary residue-one targets.
    part = {k: v for k, v in w.items()
            if k.split(":")[0] in ("in", "mass", "nn")
            and any(k.endswith(t.key) for t in one) and not k.startswith("in:" + three[0].key)}
    step = {k: v for k, v in w.items() if k == TARGET_ROW}
    lhs1, rhs1 = expand(m, {**step, **{k: v for k, v in w.items()
                                       if k.startswith(("in:", "mass:")) and
                                       k.split(":", 1)[1] in {t.key for t in one}},
                            **{k: v for k, v in w.items() if k.startswith("nn:") and
                               any(k == "nn:" + edge(s, t) for s in m.types for t in one)}})
    assert rhs1 == -2
    assert lhs1 == {**{x(t): Fr(1) for t in one},
                    **{x(t): Fr(-1) for t in ordinary if t not in one}}   # 2U - X
    # Dropping or weakening the slice row destroys the proof.
    for bad in ({k: v for k, v in w.items() if k != TARGET_ROW}, {**w, TARGET_ROW: 2}):
        assert expand(m, bad)[0] != want


def test_target_row_matches_lemma8_statement():
    m = build_restrained_model()
    ordinary, one, _ = groups(m)
    row = m.row_index[TARGET_ROW]
    got = {m.variables[j]: a for j, a in row.coefficients}
    want = {x(t): -1 for t in ordinary}
    want.update({edge(s, t): 1 for s in ordinary for t in one})
    assert got == want and (row.relation, row.rhs) == (">=", -2)


# ------------------------------------- 3. the four-type family and its ray

@pytest.mark.parametrize("published", [False, True])
def test_four_type_family_on_every_row(published):
    m, c, b, w = restrained_capacity_problem(published_bound=published)
    ks = ([PUBLISHED_MIN_EXPONENT, PUBLISHED_MIN_EXPONENT + 2, 10**40] if published
          else [4, 6, 8, 100, PUBLISHED_MIN_EXPONENT, 10**40])
    ordinary, one, three = groups(m)
    for k in ks:
        p = abstract_point(m, k)
        assert not infeasible(m, p)
        assert all(type(v) is int and v >= 0 for v in p.values())
        counts = {t: p.get(x(t), 0) for t in m.types}
        for t in m.types:                         # no mass without a vertex
            assert not p.get(mass(t), 0) or counts[t] > 0
        active = [t for t in m.types if counts[t]]
        assert len(active) == 4
        X = sum(counts[t] for t in ordinary)
        H = sum(counts[t] for t in m.types if not t.special and not t.ordinary)
        q = sum(p.get(mass(t), 0) for t in three)
        e = sum(p.get(mass(t), 0) for t in m.types if t.special)
        assert (X, H, q, e) == (2 * k, 1, k, 2 * k + 1) and e % 4 == 1 and q % 2 == 0
        assert p["ch:w"] == X + H + 1 and p["ch:O"] == 2 * X + q + e == 7 * k + 1
        assert 2 * q - X == 0 >= b                # two units short of the bound
        vals = row_values(m, p)
        # Petrosian and M6 rows hold with explicit slack.
        assert vals["petrosian:K+"][0] == 2 * k + 1
        assert vals["petrosian:K+:residue-one"][0] == 2 * k + 1
        assert vals["m6:euler-image-capacity"][0] == 2 * k + 1
        assert vals[TARGET_ROW][0] == 0 and vals[TARGET_ROW][1].rhs == -2     # Y = X
    a, bpt = abstract_point(m, ks[0]), abstract_point(m, ks[1])
    d = {key: Fr(bpt.get(key, 0) - a.get(key, 0)) / ((ks[1] - ks[0]) // 2)
         for key in set(a) | set(bpt)}
    d = {key: v for key, v in d.items() if v}
    assert not infeasible(m, d, homogeneous=True)
    assert d["ch:w"] == 4 and d["ch:O"] == 14
    assert sum(d.get(x(t), 0) for t in ordinary) == 4               # delta X = 4
    assert not any(d.get(x(t), 0) for t in m.types if not t.ordinary)   # delta H = 0
    assert sum(d.get(mass(t), 0) for t in three) == 2               # delta q = 2
    assert sum(d.get(mass(t), 0) for t in m.types if t.special) == 4    # delta e = 4


def test_family_requires_default_partition_and_valid_parameter():
    m = build_restrained_model(modulus=24)
    with pytest.raises(ValueError):
        abstract_point(m, 4)
    m = build_restrained_model()
    for bad in (2, 5, -4, 4.0, "4", True):
        with pytest.raises(ValueError):
            abstract_point(m, bad)


# ----------------------------- 4. scoping, slice rows, unbounded exponents

@pytest.mark.parametrize("options", OPTIONS)
@pytest.mark.parametrize("published", [False, True])
def test_slice_is_explicit_and_earlier_rows_untouched(options, published):
    base, _, _, _ = petrosian_problem(**options)
    n_base = len(base.rows)
    m = build_restrained_model(published_bound=published, **options)
    assert m.variables == base.variables and m.types == base.types
    assert m.rows[:n_base] == base.rows
    assert all(SLICE not in r.hypotheses for r in base.rows)       # no leak backward
    new = m.rows[n_base:]
    assert [r.identifier for r in new] == NEW_ROWS + ([BOUND_ROW] if published else [])
    for r in new:
        assert SLICE in r.hypotheses and r.scope != Scope.CONJECTURAL
    assert SLICE in m.assumptions
    assert any("Ochem" in a for a in m.assumptions) == published
    if published:
        r = m.row_index[BOUND_ROW]
        assert "Theorem 1" in r.lemma and r.rhs == 23_000_000_000
        assert any("imported" in h for h in r.hypotheses)
    # A fresh unconditional model is not contaminated by building the slice.
    again, _, _, _ = petrosian_problem(**options)
    assert again.rows == base.rows and not hasattr(again, "published_bound")
    # The serialized record carries the slice in its top-level assumptions.
    mm, c, b, w = restrained_capacity_problem(published_bound=published, **options)
    rec = mm.certificate_record(c, b, w)
    assert SLICE in rec["assumptions"]
    used = [r for r in rec["rows"] if r["identifier"] in rec["multipliers"]
            and r["identifier"].startswith("m7a:")]
    assert used and all(SLICE in r["hypotheses"] for r in used)


def test_slice_rows_are_genuine_restrictions_not_general_facts():
    """EXACT-LP: an M6.1-feasible point with many exceptional primes
    violates the slice rows, so they cannot be mistaken for OPN rows."""
    from sigmagraph.petrosian import typed_point
    base, _, _, _ = petrosian_problem()
    m = build_restrained_model()
    p = typed_point(base, 1)
    assert not infeasible(base, p)
    bad = infeasible(m, p)
    assert set(bad) == {"m7a:absent-types", TARGET_ROW}


def test_absent_types_row_structure():
    m = build_restrained_model()
    row = m.row_index["m7a:absent-types"]
    names = {m.variables[j] for j, _ in row.coefficients}
    assert row.relation == "=" and row.rhs == 0
    assert all(a == 1 for _, a in row.coefficients)       # sum of nonnegatives
    absent = [t for t in m.types if
              (not t.special and not t.ordinary and t.singleton != 3)
              or (t.ordinary and t.singleton == 3)
              or (t.special and t.residue % 3 == 2)]
    kept = [t for t in m.types if t not in absent]
    assert all(x(t) in names and mass(t) in names for t in absent)
    assert not any(x(t) in names or mass(t) in names for t in kept)
    # Kept: ordinary non-3, exceptional 3 (every exponent class, including
    # the unbounded tail), Euler primes that are 1 mod 3 (including tails).
    assert any(t.singleton == 3 and t.exponent_max is None for t in kept)
    assert any(t.special and t.exponent_max is None for t in kept)
    assert all(t.residue % 3 == 1 for t in kept if t.special)
    # Every variable in the row is individually constrained nonnegative.
    for name in names:
        assert "nn:" + name in m.row_index


def test_no_row_bounds_an_exceptional_exponent_from_above():
    """PROOF by explicit unbounded family: v3 and the Euler exponent grow
    without limit inside the feasible set (also with the imported bound)."""
    for published in (False, True):
        m = build_restrained_model(published_bound=published)
        _, _, three = groups(m)
        last = 0
        for k in (PUBLISHED_MIN_EXPONENT, 10**12, 10**30, 10**60):
            p = abstract_point(m, k)
            assert not infeasible(m, p)
            q = sum(p.get(mass(t), 0) for t in three)
            assert q == k > last
            last = q


# -------------------------------------- 5-6. arithmetic quoted in the report

def test_factor_chain_excluding_five():
    assert F3(5) == 31 and F3(31) == 3 * 331 and F3(331) == 3 * 7 * 5233
    assert all(isprime(v) for v in (5, 7, 31, 331, 5233))
    assert 5 % 3 == 2                                  # not Euler, by Lemma 6
    assert all(v % 4 == 3 for v in (7, 31, 331))       # none can be Euler
    ab = Fr(13 * 31 * 57, 9 * 25 * 49)                 # sigma(3^2 5^2 7^2)/(...)
    assert ab == Fr(7657, 3675) > 2
    # With 3 exceptional the exponent of 3 is larger, which only increases it.
    assert Fr(3**5 - 1, 2 * 3**4) > Fr(13, 9)


def test_square_full_example_settling_question_9():
    """PROOF: the source is prime (Pocklington chain), every factor is
    prime, the identity holds, and the value is square-full."""
    s = 47116128896261596331524418282573
    fs = {7: 3, 43: 2, 3416683: 2, 12353161: 2, 1401752363863729: 2}
    assert prove_prime(s) and all(prove_prime(q) for q in fs)
    prod = 1
    for q, e in fs.items():
        prod *= q**e
    assert prod == F3(s) and min(fs.values()) >= 2
    assert s % 3 == 2 and all(q % 3 == 1 for q in fs)
    # Five distinct primes: it is not of the two-prime shape p^a n^b that
    # Section 2 of the preprint needs, which is what the page now asks for.
    assert len(fs) == 5
    assert sorted(q for q in fs if q % 4 == 1) == [12353161, 1401752363863729]
    assert sum(fs.values()) == 11                      # an S_{>=4} source


# ------------------------------------------------ 7. preservation of M0-M6.1

@pytest.mark.parametrize("problem", [clayton_hansen_problem, euler_capacity_problem,
                                     petrosian_problem])
def test_earlier_certificates_expand_on_the_restrained_model(problem):
    m = build_restrained_model()
    _, c, b, w = problem()
    lhs, rhs = expand(m, w)
    assert lhs == sparse(m, c) and rhs == b


# ---------------------------------------------------------- LP diagnostics

def test_diagnostic_bound_is_attained_and_exponents_are_unbounded():
    m, c, b, _ = restrained_capacity_problem()
    ordinary, _, three = groups(m)
    res = _lp(m, c)
    assert res.status == 0 and abs(res.fun - b) < 1e-6          # X = 2 v3 + 2 occurs
    for sel in (lambda t: t.singleton == 3, lambda t: t.special):
        obj = [0.0] * len(m.variables)
        for t in m.types:
            if sel(t):
                obj[m.index[mass(t)]] = -1.0
        assert _lp(m, obj).status == 3                          # unbounded above
    # Shape of the obstruction: exceptional mass must grow linearly with X.
    fix = [({x(t): 1 for t in ordinary}, "=", 2000)]
    obj = [0.0] * len(m.variables)
    for t in m.types:
        if t.singleton == 3 or t.special:
            obj[m.index[mass(t)]] = 1.0
    assert abs(_lp(m, obj, fix).fun - 1500.25) < 1e-4
