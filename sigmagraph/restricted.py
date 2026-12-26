"""M7a: necessary conditions in the H=1, exceptional-prime-3 slice.

No exceptional-exponent upper bound, numerical solver, or nonexistence
claim. The optional Ochem–Zelinsky bound is an imported theorem, not
a re-execution of their factor-chain computation.
"""
from collections import Counter
from dataclasses import dataclass, replace

from sympy import isprime

from .certificates import RESTRAINED_ASSUMPTION, OZ_ASSUMPTION
from .clayton_hansen import ClaytonHansenModel
from .petrosian import petrosian_problem
from .relaxation import ConstraintRow, Scope, edge, layer, mass, residual, x
from .vertex_types import classify, partition

PUBLISHED_MIN_EXPONENT = 23_000_000_000
TARGET_ROW = "m7a:ordinary-targets"
BOUND_ROW = "m7a:published-exponent-lower-bound"


def sigma_divisible(s, a, r):
    """Whether prime r divides sigma(s**a), without constructing s**a.

    Odd prime labels are required; sympy.isprime supplies the input
    check (probable primality for sufficiently large inputs).
    """
    if (any(type(v) is not int for v in (s, a, r)) or a < 0
            or s < 3 or r < 3 or s % 2 == 0 or r % 2 == 0
            or not isprime(s) or not isprime(r)):
        raise ValueError("expected odd primes and a nonnegative integer exponent")
    if s == r:
        return False
    if s % r == 1:
        return (a + 1) % r == 0
    return pow(s, a + 1, r) == 1


@dataclass(frozen=True)
class RestrainedModel(ClaytonHansenModel):
    published_bound: bool = False

    @property
    def assumptions(self):
        extra = (RESTRAINED_ASSUMPTION,)
        if self.published_bound:
            extra += (OZ_ASSUMPTION,)
        return super().assumptions + extra


def build_restrained_model(*, published_bound=False, **kwargs):
    """Extend the typed M6.1 model, restricted to H=1 and n=3.

    This is a conditional slice, not an unconditional OPN model.
    No types are removed, and every earlier row is retained verbatim.
    """
    if type(published_bound) is not bool:
        raise ValueError("published_bound must be boolean")
    if any(k in kwargs for k in ("typed", "three_free", "retain_m6")):
        raise ValueError("M7a requires the general typed M6.1 model")
    base, _, _, _ = petrosian_problem(three_free=False, typed=True,
                                      retain_m6=True, **kwargs)
    model = RestrainedModel(base.types, base.levels, base.three_free,
                            base.normalization, base.variables, base.rows,
                            base.min_omega, published_bound)
    ts = model.types
    ordinary = [t for t in ts if t.ordinary and t.singleton != 3]
    one = [t for t in ordinary if t.residue % 3 == 1]
    three = [t for t in ts if t.singleton == 3]
    high3 = [t for t in three if not t.ordinary]
    absent = [t for t in ts if
              (not t.special and not t.ordinary and t.singleton != 3)
              or (t.ordinary and t.singleton == 3)
              or (t.special and t.residue % 3 == 2)]
    rows = []
    idx = model.index

    def add(identifier, lemma, why, terms, relation=">=", rhs=0,
            scope=Scope.RESTRICTED):
        # Do not attach the optional imported theorem to the reconstructed
        # slice rows: the two premises have independent scope gates.
        hypotheses = tuple(h for h in model.assumptions
                           if h != OZ_ASSUMPTION or scope == Scope.IMPORTED)
        rows.append(ConstraintRow(identifier, lemma, scope,
                    hypotheses, why, len(model.variables),
                    tuple((idx[k], v) for k, v in terms.items() if v),
                    relation, rhs))

    add("m7a:high-three-count", "M7a:slice",
        "Exactly one exceptional nonspecial prime, namely 3.",
        {x(t): 1 for t in high3}, "=", 1)
    zero = {x(t): 1 for t in absent}
    zero.update({mass(t): 1 for t in absent})
    zero.update({edge(t, u): 1 for t in absent for u in ts})
    add("m7a:absent-types", "M7a:slice; Euler prime residue lemma",
        "Absent labels have zero count, mass and outgoing valuations.",
        zero, "=", 0)
    add("m7a:omega-minimum", "Nielsen:omega>=10",
        "Every odd perfect number has at least ten distinct prime factors.",
        {x(t): 1 for t in ts}, ">=", 10)

    terms = {x(t): -1 for t in ordinary}
    terms.update({edge(s, t): 1 for s in ordinary for t in one})
    add(TARGET_ROW, "Ochem–Zelinsky:Lemma 8",
        "At most two ordinary sources can have all targets among 3 and "
        "the Euler prime; each remaining source sends at least one "
        "valuation to an ordinary residue-one target.",
        terms, ">=", -2)
    if published_bound:
        add(BOUND_ROW, "Ochem–Zelinsky:Theorem 1",
            "Imported published preprint lower bound on the exponent of 3; "
            "the factor-chain proof is not executed here.",
            {mass(t): 1 for t in three}, ">=", PUBLISHED_MIN_EXPONENT,
            scope=Scope.IMPORTED)
    return replace(model, rows=model.rows + tuple(rows))


def restrained_capacity_problem(**kwargs):
    """Exact certificate for 2*v_3(N) - X >= -2 in this slice."""
    model = build_restrained_model(**kwargs)
    ts = model.types
    ordinary = [t for t in ts if t.ordinary and t.singleton != 3]
    one = [t for t in ordinary if t.residue % 3 == 1]
    three = [t for t in ts if t.singleton == 3]
    weights = Counter({TARGET_ROW: 1})
    for t in one:
        weights["in:" + t.key] += 1
        weights["mass:" + t.key] -= 1
        for s in ts:
            if s not in ordinary:
                weights["nn:" + edge(s, t)] += 1
    for t in three:
        weights["in:" + t.key] += 2
        for s in ts:
            if s not in one:
                weights["nn:" + edge(s, t)] += 2
    for s in one:
        weights["ordinary3:" + s.key] -= 2
    objective = {x(t): -1 for t in ordinary}
    objective.update({mass(t): 2 for t in three})
    return model, model.vector(objective), -2, dict(weights)


def abstract_point(model, k):
    """Integral feasible family, NOT a prime-labeled graph.

    Only for the default partition and tracked levels (2, 3).
    k is an even exponent >= 4. The optional imported lower bound
    applies to k as well. No enormous prime powers are calculated.
    """
    if not isinstance(model, RestrainedModel):
        raise ValueError("expected RestrainedModel")
    if model.types != tuple(partition()) or model.levels != (2, 3):
        raise ValueError("witness requires default types and levels")
    if (type(k) is not int or k < 4 or k % 2
            or model.published_bound and k < PUBLISHED_MIN_EXPONENT):
        raise ValueError("invalid exponent for this slice")
    q = classify(model.types, 11, 2, False)
    c = classify(model.types, 7, 2, False)
    d = classify(model.types, 3, k, False)
    e = classify(model.types, 13, 2*k+1, True)
    point = {}
    for t, count, exponent_mass in ((q,k,2*k), (c,k,2*k),
                                    (d,1,k), (e,1,2*k+1)):
        point[x(t)] = count
        point[mass(t)] = exponent_mass
    # Each tuple gives an edge and its sole tracked layer (or residual).
    for s,t,v,lev,prim in ((c,c,k,3,True), (c,d,k,3,False),
                           (q,c,k,3,True), (q,e,2*k,3,True),
                           (e,q,1,2,True), (d,q,2*k-1,None,False),
                           (d,e,1,None,False)):
        point[edge(s,t)] = v
        point[residual(s,t) if lev is None else layer(s,lev,t,prim)] = v
    point.update({"ch:"+name: value for name,value in {
        "B":k, "B1":k, "C":k, "C2":k, "DSfresh":k, "S":2*k,
        "T":0, "f":k, "e":2*k+1, "g":0, "O":7*k+1, "w":2*k+2,
    }.items()})
    return point
