"""M7b.2: exact smooth-support abundance proof and size-order cut.

The finite check is on small ordinary sources and compressed eligible
supports, NOT on N or any exceptional exponent. The infinite tail is
bounded analytically. See notes/m7b-2-design-report.md for the proof.
"""
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, isqrt
import json

from .certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_NIELSEN_ASSUMPTION,
    M7B_CLASSICAL_ASSUMPTION, M7B2_ABUNDANCY_ASSUMPTION,
)
from .relaxation import ConstraintRow, Scope, edge, layer, residual, x
from .restricted_h2 import (
    H2Model, _groups, build_h2_model, h2_abstract_point,
    h2_zero_eligible_point,
)
from .vertex_types import classify

SOURCE_CUTOFF = 2000
DEGREE_CUTOFF = 9
# First three primes in each of the two eligible residue classes.
PADDING = (7, 13, 19, 31, 37, 61)
# At most 3-k other nonordinary primes, all 2 modulo 3.
OTHER_CAPACITY = {1: F(11, 8), 2: F(5, 4), 3: F(1)}


def _is_prime(n):
    """Small deterministic trial division (no probable-prime assumption)."""
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def _prime_support(n):
    """Exact distinct prime factors by trial division."""
    factors = []
    d = 2
    while d*d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return tuple(factors)


def tail_sum_bound(k, *, cutoff=SOURCE_CUTOFF, degree_cutoff=DEGREE_CUTOFF):
    """Bound sum(1/s+1/s**2) over s>cutoff, F(s) supported on k primes.

    For 1<=k<=3, all support primes >=7. F(s) is strictly increasing.
    Degree d counts factor multiplicities. For d<=D use 1/L+1/L**2;
    for d>D use 2*(2/5)**d. Sum all exponent vectors, even non-solutions.
    """
    if type(k) is not int or not 1 <= k <= 3:
        raise ValueError("k must be 1, 2, or 3")
    if type(cutoff) is not int or cutoff < 5:
        raise ValueError("cutoff must be an integer >= 5")
    if type(degree_cutoff) is not int or degree_cutoff < 0:
        raise ValueError("degree_cutoff must be a nonnegative integer")
    D, L, r = degree_cutoff, cutoff, F(2, 5)
    low = (comb(D+k, k)-1)*F(L+1, L*L)
    high = 2*((1-r)**(-k) -
              sum(comb(d+k-1, k-1)*r**d for d in range(D+1)))
    return low+high


@dataclass(frozen=True)
class SupportMaximum:
    k: int
    checked_supports: int
    maximizing_support: tuple[int, ...]
    small_product: F
    tail_sum: F

    @property
    def abundancy_upper(self):
        if not 0 <= self.tail_sum < 1:
            raise ValueError("tail bound must be in [0,1)")
        return self.small_product/(1-self.tail_sum)


@lru_cache(maxsize=1)
def _compute_maxima():
    """Exhaust the compressed supports; compare products as exact integers."""
    candidates = set(PADDING)
    grouped = {}
    sources = 0
    for s in range(5, SOURCE_CUTOFF+1, 6):
        if not _is_prime(s):
            continue
        sources += 1
        v = s*s+s+1
        support = _prime_support(v)
        if len(support) > 3:
            continue  # impossible for every eligible set of size <=3
        candidates.update(support)
        a,b = grouped.get(support, (1,1))
        grouped[support] = (a*v, b*s*s)
    candidates = tuple(sorted(candidates))
    results = []
    for k in (1,2,3):
        best_n, best_d, best_set = 0,1,()
        count = 0
        for Q in combinations(candidates,k):
            if not any(q % 12 == 1 for q in Q):
                continue  # the Euler prime must be eligible and 1 mod 12
            count += 1
            n,d = OTHER_CAPACITY[k].as_integer_ratio()
            for q in Q:
                n *= q
                d *= q-1
            for j in range(1,k+1):
                for subset in combinations(Q,j):
                    a,b = grouped.get(subset, (1,1))
                    n *= a
                    d *= b
            if n*best_d > d*best_n:
                best_n,best_d,best_set = n,d,Q
        results.append(SupportMaximum(k,count,best_set,F(best_n,best_d),
                                      tail_sum_bound(k)))
    return sources, len(candidates), len(grouped), tuple(results)


def three_free_maxima():
    """Exact finite maxima and analytic tail bounds, in increasing k."""
    return _compute_maxima()[3]


def three_free_abundancy_record():
    """Reproducible summary certificate (not a linear dual certificate)."""
    sources, candidates, patterns, maxima = _compute_maxima()
    return dict(schema_version=1, source_cutoff=SOURCE_CUTOFF,
                degree_cutoff=DEGREE_CUTOFF, small_sources=sources,
                eligible_candidates=candidates, support_patterns=patterns,
                cases=[dict(k=m.k, checked_supports=m.checked_supports,
                            maximizing_support=list(m.maximizing_support),
                            small_product=str(m.small_product),
                            tail_sum=str(m.tail_sum),
                            abundancy_upper=str(m.abundancy_upper))
                       for m in maxima])


def verify_three_free_abundancy_record(record):
    """Recompute all finite checks and exact tail constants; reject edits.

    Coverage of all unbounded prime ranges is the mathematical lemma in
    the design report. This verifier checks its finite arithmetic component.
    """
    if type(record) is not dict:
        return False
    try:
        return (json.dumps(record, sort_keys=True) ==
                json.dumps(three_free_abundancy_record(), sort_keys=True)
                and all(m.abundancy_upper < 2 for m in three_free_maxima()))
    except (TypeError, ValueError):
        return False


@dataclass(frozen=True)
class H2RefinedModel(H2Model):
    @property
    def assumptions(self):
        result = super().assumptions
        if self.three_case == "absent":
            result += (M7B2_ABUNDANCY_ASSUMPTION,)
        return result


def build_h2_refined_model(three_case, *, eligible_count=None,
                           smallest_source=False, **kwargs):
    """Optional M7b.2 extension; leave all M7b.1 constructors intact.

    In the absent slice the independently reconstructed finite proof adds
    the contradiction 0>=1. In exceptional slices k=0 or 1, U>0 follows
    from omega>=10 and the small-support bound; add the size-order cut.
    No stronger constraint is asserted for other slices. With
    smallest_source=True, also add the referee's complementary cut,
    retaining the original M7b.2 benchmark by default.
    """
    if type(smallest_source) is not bool:
        raise ValueError("smallest_source must be boolean")
    if smallest_source and (three_case != "exceptional"
                            or type(eligible_count) is not int
                            or eligible_count not in (0,1)):
        raise ValueError("smallest-source cut requires exceptional 3 and k=0 or 1")
    base = build_h2_model(three_case,eligible_count=eligible_count,**kwargs)
    model = H2RefinedModel(base.types,base.levels,base.three_free,
                           base.normalization,base.variables,base.rows,
                           base.min_omega,base.three_case,base.eligible_count)
    hypotheses = (M7B_CASES[three_case],)
    if eligible_count is not None:
        hypotheses += (M7B_RESIDUES[eligible_count],)
    rows = []
    if three_case == "absent":
        if not verify_three_free_abundancy_record(three_free_abundancy_record()):
            raise ArithmeticError("three-free abundance exclusion not verified")
        rows.append(ConstraintRow(
            model.prefix+"abundancy-exclusion",
            "M7b.2:smooth-support-abundance",
            Scope.RESTRICTED,hypotheses+(M7B2_ABUNDANCY_ASSUMPTION,),
            "Exact compressed-support maxima and geometric tail bound "
            "force abundance strictly below two: independently proved "
            "arithmetic theorem, not an LP consequence.",len(model.variables),
            (),">=",1))
    elif three_case == "exceptional" and eligible_count in (0,1):
        # U-B1+exit>=1: if all U sources are B1, the largest source
        # has F(s)/3>s and its prime target cannot be ordinary.
        # U>0 uses X>=7 and R<=0 or 2, respectively.
        _,one,_,_,eligible,_ = _groups(model)
        terms = {x(t):1 for t in one}
        terms["ch:B1"] = -1
        terms.update({edge(s,t):1 for s in one for t in eligible})
        h = hypotheses+(M7B_NIELSEN_ASSUMPTION,)
        if eligible_count == 1:
            h += (M7B_CLASSICAL_ASSUMPTION,)
        idx = model.index
        rows.append(ConstraintRow(
            model.prefix+"residue-one-exit","M7b.2:largest-residue-one",
            Scope.IMPORTED,h,
            "U>0 by Nielsen and the small-support capacity bound; "
            "the largest ordinary residue-one source is either not B1 "
            "or has a larger nonordinary target.",len(model.variables),
            tuple((idx[k],v) for k,v in terms.items()),">=",1))
        if smallest_source:
            terms = {"ch:B1":1}
            terms.update({edge(s,t):1 for s in one for t in eligible})
            rows.append(ConstraintRow(
                model.prefix+"residue-one-entry",
                "M7b.2:smallest-residue-one (referee)",
                Scope.IMPORTED,h,
                "U>0 by Nielsen and the small-support capacity bound; "
                "if the smallest ordinary residue-one source has no "
                "nonordinary target, F(s)/3<s**2 forces one non-3 "
                "prime factor counted with multiplicity.",
                len(model.variables),
                tuple((idx[k],v) for k,v in terms.items()),">=",1))
    return replace(model,rows=model.rows+tuple(rows))


def three_free_exclusion_problem(**kwargs):
    """LP contradiction, conditional on the separate arithmetic certificate."""
    m = build_h2_refined_model("absent",**kwargs)
    return m,m.vector({}),1,{m.prefix+"abundancy-exclusion":1}


def size_order_problem(eligible_count, **kwargs):
    """Exact row certificate for the largest-source inequality."""
    if type(eligible_count) is not int or eligible_count not in (0,1):
        raise ValueError("size-order cut requires exceptional 3 and k=0 or 1")
    m = build_h2_refined_model("exceptional",eligible_count=eligible_count,**kwargs)
    row = m.row_index[m.prefix+"residue-one-exit"]
    return m,row.dense(),1,{row.identifier:1}


def size_order_point(model, n):
    """Exact phantom-free points after the cut, default partition only.

    k=0 retains the old four-type family (n odd >=7) unless the
    complementary smallest-source cut is present, in which case
    one C1 becomes B1 and one residual edge replaces its second
    non-3 outgoing valuation.
    k=1 modifies the five-type family (n even >=4) by swapping one
    c->c and one q->E valuation for c->E and q->c, all at level 3.
    """
    if (not isinstance(model,H2RefinedModel) or model.three_case!="exceptional"
            or model.eligible_count not in (0,1)):
        raise ValueError("expected refined exceptional-3 k=0 or 1 model")
    if model.eligible_count == 0:
        p = h2_zero_eligible_point(model,n)
        if model.prefix+"residue-one-entry" in model.row_index:
            # One C1 becomes B1: remove one ordinary-to-ordinary
            # valuation, replacing it with one residual high-to-ordinary
            # valuation to preserve incoming exponent mass.
            c = classify(model.types,7,2,False)
            h = classify(model.types,11,4,False)
            for name in (edge(c,c),layer(c,3,c,True)):
                p[name] -= 1
            for name in (edge(h,c),residual(h,c)):
                p[name] = p.get(name,0)+1
            p.update({"ch:B":1,"ch:B1":1,"ch:C":n-1,
                      "ch:C1":n-1,"ch:CSS":n-1})
        return p
    p = h2_abstract_point(model,n)
    q = classify(model.types,11,2,False)
    c = classify(model.types,7,2,False)
    e = classify(model.types,13,2*n+1,True)
    for s,t,delta in ((c,c,-1),(q,e,-1),(c,e,1),(q,c,1)):
        for name in (edge(s,t),layer(s,3,t,True)):
            p[name] = p.get(name,0)+delta
    return p


def smallest_source_problem(eligible_count, **kwargs):
    """Exact row certificate for the referee's smallest-source inequality."""
    if type(eligible_count) is not int or eligible_count not in (0,1):
        raise ValueError("smallest-source cut requires exceptional 3 and k=0 or 1")
    m = build_h2_refined_model("exceptional",eligible_count=eligible_count,
                               smallest_source=True,**kwargs)
    row = m.row_index[m.prefix+"residue-one-entry"]
    return m,row.dense(),1,{row.identifier:1}


if __name__ == "__main__":
    print(json.dumps(three_free_abundancy_record(),indent=2))
