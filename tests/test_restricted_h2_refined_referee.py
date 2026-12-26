"""Independent referee tests for PR #14 (M7b.2), written by the referee.

Nothing here imports the author's finite-computation code for its own
arithmetic: the maxima, tail constants and compression lemma are
regenerated with SymPy / NumPy / Fractions and then compared with the
repository's reported values. The floating-point screening is a diagnostic,
not an exhaustive exact proof of maximality; the existing author regression
independently compares every compressed support using integer arithmetic.  Repository imports are used only to
exercise models, certificates and the scope gate.

Requires SymPy and NumPy; the LP tests also need SciPy.
"""
import copy
import itertools
import json
from fractions import Fraction as Fr
from math import comb, sqrt
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
sympy = pytest.importorskip("sympy")
from sympy import factorint, primerange  # noqa: E402

from sigmagraph import certificates as C  # noqa: E402
from sigmagraph.certificates import verify_certificate_record  # noqa: E402
from sigmagraph.relaxation import edge, x  # noqa: E402
from sigmagraph.restricted_h2 import build_h2_model, h2_abstract_point  # noqa: E402
from sigmagraph.restricted_h2_refined import (  # noqa: E402
    build_h2_refined_model, size_order_point, size_order_problem,
    smallest_source_problem,
    tail_sum_bound, three_free_abundancy_record, three_free_exclusion_problem,
    three_free_maxima, verify_three_free_abundancy_record,
)

L, D = 2000, 9
OTHER = {1: Fr(5, 4) * Fr(11, 10), 2: Fr(5, 4), 3: Fr(1)}
NINETEEN_TENTHS = Fr(19, 10)


# --------------------------------------------------------------------------
# helpers (independent of sigmagraph arithmetic)
# --------------------------------------------------------------------------
def my_tail(k, cutoff=L, degree=D):
    r = Fr(2, 5)
    low = (comb(degree + k, k) - 1) * Fr(cutoff + 1, cutoff * cutoff)
    geo = Fr(1) / (1 - r) ** k
    head = sum(comb(d + k - 1, k - 1) * r ** d for d in range(degree + 1))
    return low + 2 * (geo - head)


def sources():
    return [s for s in primerange(5, L + 1) if s % 6 == 5]


def relevant():
    out = {}
    for s in sources():
        S = tuple(sorted(factorint(s * s + s + 1)))
        if len(S) <= 3:
            out[s] = S
    return out


def padding():
    pad = []
    for res in (1, 7):
        pad += [p for p in primerange(7, 200) if p % 12 == res][:3]
    return pad


def screen(pool, rel, k, need_euler_class=True):
    """Screen all k-subsets numerically, then compare the top 40 exactly."""
    idx = {p: i for i, p in enumerate(pool)}
    Pa = np.array(pool)
    combos = np.array(list(itertools.combinations(range(len(pool)), k)), dtype=np.int32)
    if need_euler_class:
        combos = combos[((Pa[combos] % 12) == 1).any(axis=1)]
    score = np.full(len(combos), np.log(float(OTHER[k])))
    for j in range(k):
        q = Pa[combos[:, j]].astype(float)
        score += np.log(q / (q - 1))
    for s, S in rel.items():
        m = np.ones(len(combos), dtype=bool)
        for e in S:
            if e not in idx:
                m[:] = False
                break
            m &= (combos == idx[e]).any(axis=1)
        score[m] += np.log((s * s + s + 1) / (s * s))
    best = None
    for t in np.argsort(-score)[:40]:
        Q = tuple(pool[i] for i in combos[t])
        v = OTHER[k]
        for q in Q:
            v *= Fr(q, q - 1)
        for s, S in rel.items():
            if set(S) <= set(Q):
                v *= Fr(s * s + s + 1, s * s)
        if best is None or v > best[0]:
            best = (v, Q)
    return best[0], best[1], len(combos)


@pytest.fixture(scope="module")
def rel():
    return relevant()


@pytest.fixture(scope="module")
def pool(rel):
    return sorted(set(padding()).union(*map(set, rel.values())))


# --------------------------------------------------------------------------
# 1. the finite computation and the tail, regenerated independently
# --------------------------------------------------------------------------
def test_source_and_pool_counts(rel, pool):
    assert len(sources()) == 153
    assert len(rel) == 146                     # all sources have <=3 distinct primes
    assert len(set(rel.values())) == 146       # one source per support pattern
    assert len(pool) == 163
    assert padding() == [13, 37, 61, 7, 19, 31]
    assert all(q % 3 == 1 and q % 2 == 1 for q in pool)


def test_independent_maxima_match_repository(rel, pool):
    repo = {m.k: m for m in three_free_maxima()}
    expected_counts = {1: 72, 2: 9108, 3: 587076}
    for k in (1, 2, 3):
        B, Q, count = screen(pool, rel, k)
        assert count == expected_counts[k] == repo[k].checked_supports
        assert Q == repo[k].maximizing_support
        assert B == repo[k].small_product
        T = my_tail(k)
        assert T == repo[k].tail_sum == tail_sum_bound(k)
        assert B / (1 - T) == repo[k].abundancy_upper
        assert B / (1 - T) < NINETEEN_TENTHS < 2


def test_reported_exact_values():
    want = {1: (Fr(143, 96), Fr(7277663, 1500000000), Fr(2234375000, 1492722337)),
            2: (Fr(12493, 7200), Fr(13991083, 450000000), Fr(780812500, 436008917)),
            3: (Fr(3207090523, 1969974000), Fr(366052417, 2700000000),
                Fr(160354526150000, 85144741775423))}
    for m in three_free_maxima():
        B, T, U = want[m.k]
        assert (m.small_product, m.tail_sum, m.abundancy_upper) == (B, T, U)
        assert B / (1 - T) == U


def test_tail_constant_by_high_precision_partial_sums():
    # Second independent route: truncate the generating series at d=600.
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    r = Decimal(2) / Decimal(5)
    for k in (1, 2, 3):
        high = sum(comb(d + k - 1, k - 1) * r ** d for d in range(D + 1, 600))
        low = (comb(D + k, k) - 1) * Decimal(L + 1) / Decimal(L * L)
        approx = low + 2 * high
        exact = my_tail(k)
        assert abs(Decimal(exact.numerator) / Decimal(exact.denominator) - approx) < Decimal(10) ** -40


def test_tail_inequalities_on_real_sources():
    """z_s*sqrt(F)<2, F>=7^Omega, z_s<=(L+1)/L^2, injectivity, for L<s<=30000."""
    seen = set()
    for s in primerange(L + 1, 30001):
        if s % 6 != 5:
            continue
        F = s * s + s + 1
        fac = factorint(F)
        d = sum(fac.values())
        z = 1 / s + 1 / s ** 2
        assert z * sqrt(F) < 2
        assert F >= 7 ** d
        assert all(q % 3 == 1 for q in fac)
        assert z <= (L + 1) / L ** 2
        assert z < 2 * 0.4 ** d
        vec = tuple(sorted(fac.items()))
        assert vec not in seen
        seen.add(vec)
    # symbolic part: sqrt(F)<s+1 and ((s+1)/s)^2<2 for s>=5
    for s in range(5, 400):
        assert (s * s + s + 1) < (s + 1) ** 2 and Fr(s + 1, s) ** 2 < 2


def test_geometric_tail_envelope_dominates_true_smooth_sums(rel):
    """For several fixed Q, the true tail sum (s<=60000) is below T_k."""
    for Q in ((13,), (13, 31), (7, 13, 31), (7, 13, 61), (19, 37, 73)):
        total = 0.0
        for s in primerange(L + 1, 60001):
            if s % 6 != 5:
                continue
            n = s * s + s + 1
            for q in Q:
                while n % q == 0:
                    n //= q
            if n == 1:
                total += 1 / s + 1 / s ** 2
        assert total < float(my_tail(len(Q)))


def test_compression_lemma_bruteforce(rel, pool):
    """No uncompressed support beats the compressed maximum (k=1,2 wide pool,
    k=3 moderate pool)."""
    repo = {m.k: m for m in three_free_maxima()}
    for k, lim in ((1, 700), (2, 500), (3, 110)):
        big = sorted(set(pool) | {p for p in primerange(7, lim) if p % 3 == 1})
        B, Q, _ = screen(big, rel, k)
        assert Q == repo[k].maximizing_support
        assert B == repo[k].small_product


def test_euler_class_restriction_is_load_bearing_only_for_k3(rel, pool):
    """Dropping 'Q contains the Euler prime, which is 1 mod 12' leaves the
    proof intact for k=1,2 but BREAKS it for k=3 (support 7,19,31).

    So the Euler-residue input (p = 1 mod 4 from Euler's form and p = 1 mod 3
    from 3 not dividing N) is essential for the H=2, k=3 configuration, and
    the report should say so.
    """
    for k in (1, 2):
        B, Q, _ = screen(pool, rel, k, need_euler_class=False)
        assert B / (1 - my_tail(k)) < 2
    B2, Q2, _ = screen(pool, rel, 2, need_euler_class=False)
    assert Q2 == (7, 31) and B2 == Fr(5, 4) * Fr(7, 6) * Fr(31, 30) * Fr(31, 25)
    B3, Q3, _ = screen(pool, rel, 3, need_euler_class=False)
    assert Q3 == (7, 19, 31) and B3 == Fr(16999129, 9801000)
    assert B3 / (1 - my_tail(3)) > 2          # about 2.0066


def test_parameter_sensitivity_is_documented():
    """The certificate depends on (L, D): record where the k=3 bound fails.

    This is not a defect, but the proof is not parameter-free. With the
    author's tail formula and our independent finite product, D=12 or L=1000
    would NOT prove abundancy<2 for k=3, so the exact (2000, 9) pair is
    load-bearing and must stay pinned in the verifier.
    """
    # Keep the known maximizing support\'s prefix product fixed.\n    # Changing L generally requires regenerating the whole finite prefix.\n    B3 = Fr(3207090523, 1969974000)
    assert B3 / (1 - my_tail(3, 2000, 9)) < 2
    assert B3 / (1 - my_tail(3, 2000, 12)) > 2
    assert B3 / (1 - my_tail(3, 2000, 6)) > 2
    # A smaller tail at L=4000 is promising, not a new certificate.\n    assert B3 / (1 - my_tail(3, 4000, 9)) < 2\n    assert B3 / (1 - my_tail(3, 1000, 9)) > 2


# --------------------------------------------------------------------------
# 2. the proposition's elementary ingredients
# --------------------------------------------------------------------------
def test_three_free_residue_facts():
    for s in primerange(5, 4000):
        F = s * s + s + 1
        if s % 3 == 2:
            assert F % 3 == 1                                    # no factor 3
            assert all(q % 3 == 1 for q in factorint(F))         # orders 3
        else:
            assert F % 3 == 0
    for q in primerange(5, 4000):
        if q % 3 == 1:
            assert (q * q + q + 1) % 3 == 0                      # sigma(q^2) div by 3
    # Euler prime: p = 2 mod 3 forces 3 | p+1 | sigma(p^e); p = 1 mod 4 -> 1 mod 12
    for p in primerange(5, 2000):
        if p % 3 == 2:
            assert (p + 1) % 3 == 0
    assert all(p % 12 == 1 for p in primerange(5, 2000) if p % 3 == 1 and p % 4 == 1)


def test_other_nonordinary_envelope_constants():
    """Other nonordinary primes are 2 mod 3 and distinct: 5,11,17 are least."""
    assert [p for p in primerange(5, 30) if p % 3 == 2][:3] == [5, 11, 17]
    assert OTHER[1] == Fr(11, 8) and OTHER[2] == Fr(5, 4) and OTHER[3] == 1
    assert Fr(5, 4) * Fr(11, 10) * Fr(17, 16) > OTHER[1]       # H<=2 gives at most 2 others


# --------------------------------------------------------------------------
# 3. summaries, record and corruptions
# --------------------------------------------------------------------------
def test_record_file_and_corruptions():
    p = Path(__file__).resolve().parents[1] / "notes/m7b-2-three-free-arithmetic-record.json"
    rec = json.loads(p.read_text())
    assert rec == three_free_abundancy_record()
    assert verify_three_free_abundancy_record(rec)
    mutations = []
    for i in range(3):
        for field in ("checked_supports", "small_product", "tail_sum", "abundancy_upper",
                      "maximizing_support", "k"):
            bad = copy.deepcopy(rec)
            v = bad["cases"][i][field]
            bad["cases"][i][field] = (v + [1]) if isinstance(v, list) else (
                v + 1 if isinstance(v, int) else "1/2")
            mutations.append(bad)
    for top in ("schema_version", "source_cutoff", "degree_cutoff", "small_sources",
                "eligible_candidates", "support_patterns"):
        bad = copy.deepcopy(rec)
        bad[top] += 1
        mutations.append(bad)
    bad = copy.deepcopy(rec); bad["cases"].reverse(); mutations.append(bad)
    bad = copy.deepcopy(rec); bad["cases"].pop(); mutations.append(bad)
    bad = copy.deepcopy(rec); bad["extra"] = 1; mutations.append(bad)
    bad = copy.deepcopy(rec); del bad["cases"]; mutations.append(bad)
    bad = copy.deepcopy(rec); bad["cases"][2]["abundancy_upper"] = "19/10"; mutations.append(bad)
    bad = copy.deepcopy(rec); bad["cases"][2]["abundancy_upper"] = "2"; mutations.append(bad)
    for m in mutations:
        assert not verify_three_free_abundancy_record(m)
    for junk in (None, [], "x", 3, 1.5):
        assert not verify_three_free_abundancy_record(junk)


# --------------------------------------------------------------------------
# 4. scope gate for the contradiction row
# --------------------------------------------------------------------------
@pytest.fixture(scope="module")
def absent_record():
    m, c, b, w = three_free_exclusion_problem(eligible_count=2)
    return m, c, b, w, m.certificate_record(c, b, w)


GOOD = (C.M7B_CASES["absent"], C.M7B_RESIDUES[2], C.M7B2_ABUNDANCY_ASSUMPTION)


def test_abundancy_row_requires_all_three_acceptances(absent_record):
    *_, rec = absent_record
    assert verify_certificate_record(rec, accepted_assumptions=GOOD)
    for omitted in range(3):
        acc = tuple(a for i, a in enumerate(GOOD) if i != omitted)
        with pytest.raises(ValueError, match="acceptance"):
            verify_certificate_record(rec, accepted_assumptions=acc)
    with pytest.raises(ValueError):
        verify_certificate_record(rec, accepted_assumptions=(
            C.M7B_CASES["absent"], C.M7B_RESIDUES[2], C.M7B_BS_ASSUMPTION,
            C.M7B_CLASSICAL_ASSUMPTION, C.M7B_NIELSEN_ASSUMPTION))


def _mutated(rec, f):
    r = copy.deepcopy(rec)
    f(r)
    return r


def _row(r, suffix):
    return next(x_ for x_ in r["rows"] if x_["identifier"].endswith(suffix))


def test_abundancy_row_rejects_listed_metadata_mutations(absent_record):
    m, c, b, w, rec = absent_record
    old = m.prefix + "abundancy-exclusion"

    def rename(new):
        def f(r):
            _row(r, "abundancy-exclusion")["identifier"] = new
            r["multipliers"][new] = r["multipliers"].pop(old)
        return f

    for new in (old.replace(":absent:", ":ordinary:"), old.replace(":absent:", ":exceptional:"),
                old + "2", old.replace("abundancy-exclusion", "abundancy-exclusions")):
        with pytest.raises(ValueError):
            verify_certificate_record(_mutated(rec, rename(new)), accepted_assumptions=GOOD)
    # other residue tag disagrees with the declared hypotheses
    with pytest.raises(ValueError):
        verify_certificate_record(_mutated(rec, rename(old.replace(":2:", ":1:"))),
                                  accepted_assumptions=GOOD)
    # scope tampering
    with pytest.raises(ValueError, match="scope"):
        verify_certificate_record(_mutated(rec, lambda r: _row(r, "abundancy-exclusion").__setitem__(
            "scope", C.IMPORTED_SCOPE)), accepted_assumptions=GOOD)
    # stripping the assumption from row, record and acceptance simultaneously
    def strip(r):
        row = _row(r, "abundancy-exclusion")
        row["hypotheses"] = [h for h in row["hypotheses"] if h != C.M7B2_ABUNDANCY_ASSUMPTION]
        r["assumptions"] = [a for a in r["assumptions"] if a != C.M7B2_ABUNDANCY_ASSUMPTION]
    with pytest.raises(ValueError):
        verify_certificate_record(_mutated(rec, strip), accepted_assumptions=GOOD[:2])
    # bound / weight tamper
    assert not m.verify(c, 2, w)
    assert not m.verify(c, 1, {old: 0})


def test_row_name_only_exists_in_absent_slice():
    for case in ("ordinary", "exceptional"):
        base = build_h2_model(case)
        m = build_h2_refined_model(case)
        assert m.rows == base.rows
        assert not any(r.identifier.endswith("abundancy-exclusion") for r in m.rows)


@pytest.mark.parametrize("k", [None, 0, 1, 2, 3])
def test_absent_rows_and_legacy_certificate_preserved(k):
    from sigmagraph.restricted_h2 import h2_capacity_problem
    base, c0, b0, w0 = h2_capacity_problem("absent", eligible_count=k)
    m = build_h2_refined_model("absent", eligible_count=k)
    assert m.rows[:len(base.rows)] == base.rows and m.variables == base.variables
    assert len(m.rows) == len(base.rows) + 1
    last = m.rows[-1]
    assert last.coefficients == () and last.rhs == 1 and last.relation == ">="
    assert last.scope == C.RESTRICTED_SCOPE
    rec = m.certificate_record(c0, b0, w0)
    a = (C.M7B_CASES["absent"],) + ((C.M7B_RESIDUES[k],) if k is not None else ())
    extra = {None: (C.M7B_BS_ASSUMPTION,), 0: (), 1: (C.M7B_CLASSICAL_ASSUMPTION,),
             2: (C.M7B_BS_ASSUMPTION,), 3: (C.M7B_BS_ASSUMPTION,)}[k]
    # legacy M7b.1 certificates stay valid without accepting the M7b.2 proof
    assert verify_certificate_record(rec, accepted_assumptions=a + extra)
    assert C.M7B2_ABUNDANCY_ASSUMPTION not in a + extra


# --------------------------------------------------------------------------
# 5. size-order inequality U - B1 + Z >= 1
# --------------------------------------------------------------------------
def test_largest_source_arithmetic():
    for s in primerange(7, 100000):
        if s % 3 == 1:
            F = s * s + s + 1
            assert F % 3 == 0 and F % 9 == 3                 # v3(F(s)) = 1 exactly
            assert F // 3 > s
            assert 3 * (F // 3 - s) == (s - 1) ** 2


def test_smallest_source_arithmetic():
    """Referee's complementary cut: if every non-3 factor of F(c) exceeds c
    and F(c)/3 has >=2 prime factors, then F(c)/3 > c^2, impossible."""
    for c in range(2, 5000):
        assert (c * c + c + 1) < 3 * c * c  # F(c)/3 < c^2
    # and every actual B1 example has the target above the source
    for s in primerange(7, 3000):
        if s % 3 == 1 and sympy.isprime((s * s + s + 1) // 3):
            assert (s * s + s + 1) // 3 > s


def _family_stats(model, point):
    U = sum(point.get(x(t), 0) for t in model.types if t.ordinary and t.residue % 3 == 1)
    B1 = point.get("ch:B1", 0)
    one = [t for t in model.types if t.ordinary and t.residue % 3 == 1]
    elig = [t for t in model.types if (not t.ordinary) and t.residue % 3 == 1]
    Z = sum(point.get(edge(s, t), 0) for s in one for t in elig)
    return U, B1, Z


@pytest.mark.parametrize("k,ns", [(0, (7, 9, 11, 10 ** 12 + 1)), (1, (4, 6, 8, 10 ** 12))])
def test_size_order_row_content_and_points(k, ns):
    m, row_dense, b, w = size_order_problem(k)
    row = m.row_index[m.prefix + "residue-one-exit"]
    assert row.relation == ">=" and row.rhs == 1 and row.scope == C.IMPORTED_SCOPE
    one = [t for t in m.types if t.ordinary and t.residue % 3 == 1]
    elig = [t for t in m.types if (not t.ordinary) and t.residue % 3 == 1]
    expect = {x(t): 1 for t in one}
    expect["ch:B1"] = -1
    for s in one:
        for t in elig:
            expect[edge(s, t)] = expect.get(edge(s, t), 0) + 1
    got = {m.variables[i]: v for i, v in row.coefficients}
    assert got == expect
    for n in ns:
        pt = size_order_point(m, n)
        U, B1, Z = _family_stats(m, pt)
        assert U - B1 + Z >= 1
        assert not m.phantom_sinks(m.vector(pt))
    pt = size_order_point(m, ns[0])
    U, B1, Z = _family_stats(m, pt)
    if k == 0:
        assert (U, B1, Z) == (ns[0], 0, 0)       # slack: U - B1 + Z = n
    else:
        assert (U, B1, Z) == (ns[0], ns[0], 1)   # tight: U - B1 + Z = 1


def test_old_k1_family_is_cut_exactly():
    base = build_h2_model("exceptional", eligible_count=1)
    m = build_h2_refined_model("exceptional", eligible_count=1)
    for n in (4, 6, 8, 40):
        old = h2_abstract_point(base, n)
        assert base.is_feasible(old)
        U, B1, Z = _family_stats(m, old)
        assert (U, B1, Z) == (n, n, 0)
        assert m.violations(old) == (m.prefix + "residue-one-exit",)


def test_size_order_row_not_added_elsewhere():
    for case, k in (("exceptional", 2), ("exceptional", None), ("ordinary", 1), ("absent", 0)):
        m = build_h2_refined_model(case, eligible_count=k)
        assert not any(r.identifier.endswith("residue-one-exit") for r in m.rows)
    for k in (-1, 2, None, True, "1"):
        with pytest.raises(ValueError):
            size_order_problem(k)


# --------------------------------------------------------------------------
# 6. LP behaviour (SciPy)
# --------------------------------------------------------------------------
def _lp(model, obj, extra=()):
    scipy_opt = pytest.importorskip("scipy.optimize")
    n = len(model.variables)
    Au, bu, Ae, be = [], [], [], []
    for coeffs, rel_, rhs in [(r.coefficients, r.relation, r.rhs) for r in model.rows] + list(extra):
        d = np.zeros(n)
        for i, a in coeffs:
            d[i] = float(a)
        if rel_ == "=":
            Ae.append(d); be.append(float(rhs))
        else:
            Au.append(-d); bu.append(-float(rhs))
    c = np.zeros(n)
    for i, a in obj.items():
        c[i] = -a
    return scipy_opt.linprog(c, A_ub=np.array(Au), b_ub=bu, A_eq=np.array(Ae), b_eq=be,
                             bounds=[(None, None)] * n, method="highs")


@pytest.mark.parametrize("k", [0, 1])
def test_refined_exceptional_lp_remains_unbounded(k):
    m = build_h2_refined_model("exceptional", eligible_count=k)
    obj = {m.index[x(t)]: 1 for t in m.types if t.ordinary}
    assert _lp(m, obj).status == 3


@pytest.mark.parametrize("k", [0, 1])
def test_referee_smallest_source_cut_B1_plus_Z_ge_1(k):
    """Referee's suggested next cut.  Valid when U>0: the smallest ordinary
    residue-one source either has a nonordinary target or is a B1 source.
    It removes the author's k=0 family; the LP itself stays unbounded."""
    m = build_h2_refined_model("exceptional", eligible_count=k)
    one = [t for t in m.types if t.ordinary and t.residue % 3 == 1]
    elig = [t for t in m.types if (not t.ordinary) and t.residue % 3 == 1]
    terms = {m.index["ch:B1"]: 1}
    for s in one:
        for t in elig:
            terms[m.index[edge(s, t)]] = terms.get(m.index[edge(s, t)], 0) + 1
    cut = (tuple(terms.items()), ">=", 1)
    for n in ((7, 9, 11) if k == 0 else (4, 6, 8)):
        pt = size_order_point(m, n)
        val = pt.get("ch:B1", 0) + _family_stats(m, pt)[2]
        assert (val >= 1) == (k == 1)
    obj = {m.index[x(t)]: 1 for t in m.types if t.ordinary}
    assert _lp(m, obj, [cut]).status == 3


@pytest.mark.parametrize("k,n", [(0,7),(1,4)])
def test_integrated_smallest_source_exact_row_and_surviving_family(k,n):
    m,c,b,w = smallest_source_problem(k)
    old = build_h2_refined_model("exceptional",eligible_count=k)
    assert m.rows[:-1] == old.rows and m.variables == old.variables
    row=m.rows[-1]
    assert row.identifier==m.prefix+"residue-one-entry"
    one=[t for t in m.types if t.ordinary and t.residue%3==1]
    elig=[t for t in m.types if not t.ordinary and t.residue%3==1]
    expected={"ch:B1":1}
    expected.update({edge(s,t):1 for s in one for t in elig})
    assert c==m.vector(expected) and b==1
    assert m.verify(c,b,w) and not m.verify(c,2,w)
    rec=m.certificate_record(c,b,w)
    a=(C.M7B_CASES["exceptional"],C.M7B_RESIDUES[k],C.M7B_NIELSEN_ASSUMPTION)
    if k==1:
        a+=(C.M7B_CLASSICAL_ASSUMPTION,)
    assert verify_certificate_record(rec,accepted_assumptions=a)
    for missing in a:
        with pytest.raises(ValueError,match="acceptance"):
            verify_certificate_record(rec,accepted_assumptions=tuple(
                v for v in a if v!=missing))
    p,q=[m.vector(size_order_point(m,j)) for j in (n,n+2)]
    for pt in (p,q,m.vector(size_order_point(m,n+2*10**30))):
        assert not m.phantom_sinks(pt)
        for r in m.rows:
            v=sum(a*pt[i] for i,a in r.coefficients)
            assert (v==r.rhs if r.relation=="=" else v>=r.rhs),r.identifier
    d=[v-u for u,v in zip(p,q)]
    assert d[m.index["ch:S"]]>0 and m.phantom_sinks(d)
    for r in m.rows:
        v=sum(a*d[i] for i,a in r.coefficients)
        assert (v==0 if r.relation=="=" else v>=0),r.identifier
    if k==0:
        assert m.violations(size_order_point(old,n))==(row.identifier,)
        assert _family_stats(m,size_order_point(m,n))==(n,1,0)


def test_smallest_source_invalid_arguments():
    for case,k in (("ordinary",0),("absent",1),("exceptional",2),
                   ("exceptional",None),("exceptional",True)):
        with pytest.raises(ValueError):
            build_h2_refined_model(case,eligible_count=k,smallest_source=True)
    with pytest.raises(ValueError):
        build_h2_refined_model("exceptional",eligible_count=0,smallest_source=1)
