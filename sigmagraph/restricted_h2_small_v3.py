"""M7b.3a: exact small-v3 factor chains and bounded-support search.

The cutoff is on prime labels, not exponents. No LP solver is used.
"""
from collections import Counter
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import json

from .certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_CLASSICAL_ASSUMPTION,
    M7B_NIELSEN_ASSUMPTION, M7B3_VALUATIONS, M7B3_FOUR_PROOF,
    M7B3_SIX_ZERO_PROOF,
)
from .relaxation import ConstraintRow, Scope, edge, mass, x
from .restricted_h2 import _groups
from .restricted_h2_refined import H2RefinedModel, build_h2_refined_model, tail_sum_bound

LABEL_CUTOFF = 1000
# H=2; 3 and 11 are exceptional in the f=4 branch.
MAX_ORDINARY = 10


@lru_cache(maxsize=None)
def factors(n):
    """Exact prime factors, with multiplicity; trial division."""
    if type(n) is not int or n < 1:
        raise ValueError("positive integer required")
    out = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return tuple(out)


def is_prime(n):
    return type(n) is int and n >= 2 and factors(n) == (n,)


def abundancy(p, a):
    return F(sum(p**i for i in range(a+1)), p**a)


def forced_three_factors(f):
    if type(f) is not int or f not in M7B3_VALUATIONS:
        raise ValueError("f must be 2, 4, or 6")
    return Counter(factors(sum(3**i for i in range(f+1))))


def four_reductions():
    """Exact lower products that force 11 high and exclude 5 and 7."""
    b = abundancy(3,4)*abundancy(11,4)
    return (
        abundancy(3,4)*abundancy(11,2)*abundancy(7,2)*abundancy(19,2),
        b*abundancy(5,2),
        b*abundancy(7,2)*abundancy(19,2),
    )


@lru_cache(maxsize=1)
def _four_search():
    """Every small label is absent, ordinary, or Euler.

    Return exact node/leaf counts and any unresolved terminal assignments.
    An unresolved leaf is NOT a proof of existence. See the design report
    for coverage of every prime above LABEL_CUTOFF.
    """
    L = LABEL_CUTOFF
    primes = tuple(p for p in range(13,L+1,2) if is_prime(p))
    base = abundancy(3,4)*abundancy(11,4)
    high_upper = abundancy(3,4)*F(11,10)
    stats = Counter()
    survivors = []

    def visit(i, status, incoming):
        stats["nodes"] += 1
        ordinary = tuple(p for p,v in status.items() if v == 1)
        euler = tuple(p for p,v in status.items() if v == 2)
        u = sum(p%3 == 1 for p in ordinary)
        if u > 4 or len(euler) > 1 or len(ordinary) > MAX_ORDINARY:
            stats["budget"] += 1
            return
        if any(status.get(p) == 0 for p in incoming):
            stats["absent"] += 1
            return
        if any(v > 2 for p,v in incoming.items() if status.get(p) == 1):
            stats["capacity"] += 1
            return
        pending = tuple(p for p in incoming if p not in status and p not in (3,11))
        # At most one pending residue-one label can be the Euler prime.
        if (u + sum(p%3 == 1 for p in pending) - int(not euler) > 4
                or len(ordinary)+len(euler)+len(pending) > MAX_ORDINARY+1):
            stats["budget"] += 1
            return
        low = (base*prod(abundancy(p,2) for p in ordinary)
               *prod(abundancy(p,1) for p in euler)
               *prod(abundancy(p,1 if p%12 == 1 and not euler else 2)
                     for p in pending))
        if low > 2:
            stats["lower"] += 1
            return
        # Disjoint label envelope: at most X+1 unexceptional labels,
        # including Euler. Each unknown label is counted at most once.
        # Every undecided actual label is >= the next unprocessed prime.
        slots = MAX_ORDINARY+1-len(ordinary)-len(euler)
        upper = (high_upper*prod(abundancy(p,2) for p in ordinary)
                 *prod(F(p,p-1) for p in euler))
        j = primes[i] if i < len(primes) else L+1
        while slots:
            if is_prime(j) and j not in status:
                upper *= F(j,j-1)
                slots -= 1
            j += 1
        if upper < 2:
            stats["upper"] += 1
            return
        if i == len(primes):
            stats["survive"] += 1
            survivors.append((ordinary,euler,tuple(sorted(pending))))
            return
        p = primes[i]
        for v in ((1,2) if p in incoming else (0,1,2)):
            if v == 2 and (p%12 != 1 or euler):
                continue
            new = incoming.copy()
            if v == 1:
                new.update(factors(p*p+p+1))
            elif v == 2:
                new.update(q for q in factors(p+1) if q != 2)
            visit(i+1,{**status,p:v},new)

    visit(0,{5:0,7:0},Counter({11:2}))
    return tuple(sorted(stats.items())), tuple(survivors)


def chain_label_requirements():
    """Exact label sets used by the f=2 and f=6 nonordinary-count cuts."""
    a = (13,61,97)
    b = (1093,398581,1621,32668561)
    def nonthree(p):
        return set(factors(p*p+p+1))-{3}
    # f=2: each step is forced if its preceding label is ordinary.
    if not ({61} <= nonthree(13) and {97} <= nonthree(61)):
        raise ArithmeticError("f=2 chain not verified")
    if not ({398581} <= nonthree(1093)
            and {1621,32668561} <= nonthree(398581)):
        raise ArithmeticError("f=6 initial chain not verified")
    left = set(b)|nonthree(1621)
    right = set(b)|nonthree(32668561)
    if (len(left) < 7 or len(right) < 8 or len(left|right) < 9
            or 19 in left or (32668561+1)%19
            or not all(is_prime(q) and q%3==1
                       for q in set(a)|left|right|{19})):
        raise ArithmeticError("f=6 expanded chain not verified")
    return a,b,tuple(sorted(left)),tuple(sorted(right))


def small_v3_record():
    """Regenerate finite-search summary and the exact f=6,k=0 chain."""
    stats, survivors = _four_search()
    chain = (1093,398581,1621,32668561)
    a,b,left,right = chain_label_requirements()
    return dict(schema_version=1,label_cutoff=LABEL_CUTOFF,
                max_ordinary=MAX_ORDINARY,
                forced={str(f): sorted([p,v] for p,v in forced_three_factors(f).items())
                        for f in (2,4,6)},
                four_lower=[str(v) for v in four_reductions()],
                four_nodes=dict(stats),
                four_survivors=[[list(t) for t in leaf] for leaf in survivors],
                six_zero_chain=[[p,list(factors(p*p+p+1))] for p in chain[:3]],
                chain_labels=dict(two=list(a),six=list(b),
                                  six_left=list(left),six_right=list(right)),
                six_large_factors=list(factors(chain[-1]**2+chain[-1]+1)))


def verify_four_exclusion():
    """Arithmetic part of the f=4 proof; classical/Nielsen inputs separate."""
    return (forced_three_factors(4) == {11:2}
            and factors(11*11+11+1) == (7,19)
            and factors(7*7+7+1) == (3,19)
            and all(v > 2 for v in four_reductions())
            and not _four_search()[1])


def verify_six_zero_exclusion():
    """f=6,k=0: closure forces at least six ordinary residue-one labels."""
    if forced_three_factors(6) != {1093:1}:
        return False
    seen = {1093}
    for p in (1093,398581,1621):
        if p not in seen or not is_prime(p) or p%3 != 1:
            return False
        seen.update(q for q in factors(p*p+p+1) if q != 3)
    return len(seen) >= 6 and all(is_prime(q) and q%3 == 1 for q in seen)


def verify_small_v3_record(record):
    """Replay rather than trust recorded counts; no provenance authentication."""
    try:
        return (type(record) is dict
                and json.dumps(record,sort_keys=True) ==
                    json.dumps(small_v3_record(),sort_keys=True)
                and verify_four_exclusion() and verify_six_zero_exclusion())
    except (ValueError,TypeError):
        return False


def regular_tail_sum(k, *, cutoff=2000, degree_cutoff=9):
    """Sum bound for regular s>cutoff with F(s)=3^eps*prod(q^a).
    
    Both eps=0 and eps=1 are possible; at most two sources per vector.
    This extension is not used to prove the f=4 exclusion.
    """
    if type(k) is not int or not 0 <= k <= 3:
        raise ValueError("k must be in 0..3")
    if type(cutoff) is not int or cutoff < 5:
        raise ValueError("cutoff must be an integer >=5")
    if type(degree_cutoff) is not int or degree_cutoff < 0:
        raise ValueError("degree cutoff must be nonnegative")
    return 0 if k == 0 else 2*tail_sum_bound(k,cutoff=cutoff,
                                             degree_cutoff=degree_cutoff)


@dataclass(frozen=True)
class H2SmallV3Model(H2RefinedModel):
    valuation: int = 4

    @property
    def assumptions(self):
        a = super().assumptions + (M7B3_VALUATIONS[self.valuation],)
        if self.valuation == 4:
            a += (M7B3_FOUR_PROOF,)
        if self.valuation == 6 and self.eligible_count == 0:
            a += (M7B3_SIX_ZERO_PROOF,)
        return a

    @property
    def valuation_prefix(self):
        tag = "all" if self.eligible_count is None else str(self.eligible_count)
        return f"m7b3:{self.valuation}:{tag}:"


def build_small_v3_model(f, *, eligible_count=None, **kwargs):
    """Optional extension retaining M7b.2 rows, with exact f and forced edges."""
    forced = forced_three_factors(f)
    case = "ordinary" if f == 2 else "exceptional"
    base = build_h2_refined_model(case,eligible_count=eligible_count,**kwargs)
    model = H2SmallV3Model(base.types,base.levels,base.three_free,
                           base.normalization,base.variables,base.rows,
                           base.min_omega,base.three_case,base.eligible_count,f)
    ts = model.types
    _,_,three,_,_,_ = _groups(model)
    hypotheses = (M7B_CASES[case],M7B3_VALUATIONS[f])
    if eligible_count is not None:
        hypotheses += (M7B_RESIDUES[eligible_count],)
    rows = []

    def add(name, why, terms, relation, rhs, extra=(), scope=Scope.RESTRICTED):
        rows.append(ConstraintRow(model.valuation_prefix+name,
            "M7b.3a:"+name,scope,hypotheses+extra,why,len(model.variables),
            tuple((model.index[key],v) for key,v in terms.items() if v),
            relation,rhs))

    add("three-mass","Fixed exact 3-adic valuation.",
        {mass(t):1 for t in three},"=",f)
    # Each of these three f values has exactly one distinct target label.
    q, = forced
    good = tuple(t for t in ts if t.admits_label(q))
    add("three-target","Exact valuation from the 3 component.",
        {edge(s,t):1 for s in three for t in good},"=",forced[q])
    add("three-no-other","No other odd target of the 3 component.",
        {edge(s,t):1 for s in three for t in ts if t not in good},"=",0)
    add("target-count","Forced target label must be present.",
        {x(t):1 for t in good},">=",1)
    # A union of types is an upper envelope for the count of the
    # specified distinct labels; do not sum a type twice.
    a,b,_,_ = chain_label_requirements()
    if f == 2:
        add("nonordinary-chain","The 13 -> 61 -> 97 chain needs a nonordinary label.",
            {x(t):1 for t in ts if not t.ordinary
             and any(t.admits_label(q) for q in a)},">=",1)
        terms = {x(t):1 for t in ts if not t.ordinary
                 and any(t.admits_label(q) for q in a[:2])}
        for t in ts:
            if t.special and t.residue%3==2:
                terms[x(t)] = terms.get(x(t),0)-1
        add("euler-two-chain","If Euler is residue two, at most one of 13,61 can be ordinary.",
            terms,">=",0)
    if f == 6:
        labels = b[:2] if eligible_count == 1 else b
        add("nonordinary-chain","The forced residue-one chain exhausts the ordinary 3-budget.",
            {x(t):1 for t in ts if not t.ordinary
             and any(t.admits_label(q) for q in labels)},">=",1)
    if f == 4:
        if not verify_four_exclusion():
            raise ArithmeticError("f=4 arithmetic exclusion not verified")
        add("four-exclusion","Independent arithmetic proof, not an LP consequence.",
            {},">=",1,(M7B3_FOUR_PROOF,M7B_CLASSICAL_ASSUMPTION,
                        M7B_NIELSEN_ASSUMPTION),Scope.IMPORTED)
    if f == 6 and eligible_count == 0:
        if not verify_six_zero_exclusion():
            raise ArithmeticError("f=6,k=0 closure exclusion not verified")
        add("six-zero-exclusion","Independent factor-chain valuation contradiction.",
            {},">=",1,(M7B3_SIX_ZERO_PROOF,))
    return replace(model,rows=model.rows+tuple(rows))


def small_v3_exclusion_problem(f, **kwargs):
    """Exact single-row certificate conditional on the arithmetic proof."""
    model = build_small_v3_model(f,**kwargs)
    name = ("four-exclusion" if f == 4 else "six-zero-exclusion")
    identifier = model.valuation_prefix+name
    if identifier not in model.row_index:
        raise ValueError("no new exclusion proved for this slice")
    return model,model.vector({}),1,{identifier:1}


if __name__ == "__main__":
    print(json.dumps(small_v3_record(),indent=2))
