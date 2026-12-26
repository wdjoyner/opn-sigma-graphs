"""M7b: fixed-H capacity bounds and H=2 typed slices.

Imported Diophantine results are explicitly scoped. No exponent cap,
numerical solver, or claim that an abstract point has prime labels.
"""
from collections import Counter
from dataclasses import dataclass, replace

from .certificates import (
    M7B_CASES, M7B_RESIDUES, M7B_BS_ASSUMPTION, M7B_CLASSICAL_ASSUMPTION,
    M7B_NIELSEN_ASSUMPTION,
)
from .clayton_hansen import ClaytonHansenModel
from .petrosian import petrosian_problem
from .relaxation import ConstraintRow, Scope, edge, layer, mass, residual, x
from .vertex_types import classify, partition


def regular_bound(eligible, *, three_free=False):
    """Uniform bound on regular ordinary sources for k eligible primes.

    k counts residue-one nonordinary primes, not 3. For k >= 2 use
    2**k orientations and rank <= k+1 in Beukers–Schlickewei Thm 1.1.
    For k <= 1 use the elementary and classical M7a exclusions instead.
    See the design report; these are theorem bounds, not search results.
    """
    if type(eligible) is not int or eligible < 0:
        raise ValueError("eligible must be a nonnegative integer")
    if type(three_free) is not bool:
        raise ValueError("three_free must be boolean")
    if eligible == 0:
        return 0
    if eligible == 1:
        return 1 if three_free else 2
    return 2 ** (9 * eligible + 16)


def uniform_regular_bound(H):
    """R(H) for arbitrary H, with no exceptional-exponent upper bound."""
    if type(H) is not int or H < 0:
        raise ValueError("H must be a nonnegative integer")
    return regular_bound(H + 1)


@dataclass(frozen=True)
class H2Model(ClaytonHansenModel):
    three_case: str = "exceptional"
    eligible_count: int | None = None

    @property
    def assumptions(self):
        result = super().assumptions + (M7B_CASES[self.three_case],
                    M7B_BS_ASSUMPTION, M7B_CLASSICAL_ASSUMPTION,
                    M7B_NIELSEN_ASSUMPTION)
        if self.eligible_count is not None:
            result += (M7B_RESIDUES[self.eligible_count],)
        return result

    @property
    def prefix(self):
        tag = "all" if self.eligible_count is None else str(self.eligible_count)
        return f"m7b:{self.three_case}:{tag}:"

    @property
    def regular_limit(self):
        k = self.eligible_count
        if k is None:
            k = 2 if self.three_case == "exceptional" else 3
        return regular_bound(k, three_free=self.three_case == "absent")


def _groups(model):
    ts = model.types
    ordinary = [t for t in ts if t.ordinary]
    one = [t for t in ordinary if t.residue % 3 == 1]
    three = [t for t in ts if t.singleton == 3]
    high = [t for t in ts if not t.special and not t.ordinary]
    eligible = [t for t in ts if not t.ordinary and t.residue % 3 == 1]
    e2 = [t for t in ts if t.special and t.residue % 3 == 2]
    return ordinary, one, three, high, eligible, e2


def build_h2_model(three_case, *, eligible_count=None, **kwargs):
    """Keep the general typed M6.1 rows/columns; add a scoped H=2 slice.

    three_case is absent, ordinary, or exceptional. Optional eligible_count
    fixes the number of residue-one nonordinary primes (including Euler).
    An impossible residue branch is deliberately an infeasible model.
    """
    if not isinstance(three_case, str) or three_case not in M7B_CASES:
        raise ValueError("unknown status of 3")
    maximum = 2 if three_case == "exceptional" else 3
    if eligible_count is not None and (
            type(eligible_count) is not int or not 0 <= eligible_count <= maximum):
        raise ValueError("invalid eligible count for this case")
    if (any(k in kwargs for k in ("typed", "three_free", "retain_m6"))
            or kwargs.get("normalization", "affine") != "affine"):
        raise ValueError("M7b requires the general affine typed M6.1 model")
    base, _, _, _ = petrosian_problem(three_free=False, typed=True,
                                      retain_m6=True, **kwargs)
    model = H2Model(base.types, base.levels, base.three_free, base.normalization,
                    base.variables, base.rows, base.min_omega,
                    three_case, eligible_count)
    ts, idx = model.types, model.index
    ordinary, one, three, high, eligible, e2 = _groups(model)
    rows = []

    def add(name, lemma, why, terms, relation=">=", rhs=0,
            literature=None):
        hypotheses = (M7B_CASES[three_case],)
        if eligible_count is not None:
            hypotheses += (M7B_RESIDUES[eligible_count],)
        if literature is not None:
            hypotheses += ((literature,) if isinstance(literature, str) else literature)
        rows.append(ConstraintRow(model.prefix + name, lemma,
            Scope.RESTRICTED if literature is None else Scope.IMPORTED,
            hypotheses, why, len(model.variables),
            tuple((idx[k], v) for k, v in terms.items() if v), relation, rhs))

    add("high-count", "M7b:slice", "Exactly two exceptional nonspecial primes.",
        {x(t): 1 for t in high}, "=", 2)
    add("omega-minimum", "Nielsen2015", "Every OPN has omega at least ten.",
        {x(t): 1 for t in ts}, ">=", 10,
        literature=M7B_NIELSEN_ASSUMPTION)
    add("three-count", "M7b:slice", "Count of the prime label 3.",
        {x(t): 1 for t in three}, "=", int(three_case != "absent"))
    if three_case != "exceptional":
        add("three-mass", "M7b:slice", "Fixed exponent of 3 in this branch.",
            {mass(t): 1 for t in three}, "=", 0 if three_case == "absent" else 2)
    absent = ([*three, *one, *e2] if three_case == "absent" else
              [t for t in three if t.ordinary == (three_case == "exceptional")])
    zero = {x(t): 1 for t in absent}
    zero.update({mass(t): 1 for t in absent})
    zero.update({edge(t, u): 1 for t in absent for u in ts})
    add("absent-types", "M7b:slice; mod-3 valuation",
        "Absent types have zero count, mass and outgoing valuations.",
        zero, "=", 0)

    if eligible_count is not None:
        add("eligible-count", "M7b:residue-slice", "Exact eligible count.",
            {x(t): 1 for t in eligible}, "=", eligible_count)
    if three_case != "exceptional":
        add("eligible-min", "M7b:small-support; Nielsen; M7a classical lemmas",
            "If K <= 1 then X <= 2U+2 <= 6, contradicting X >= 7.",
            {x(t): 1 for t in eligible}, ">=", 2,
            literature=(M7B_CLASSICAL_ASSUMPTION, M7B_NIELSEN_ASSUMPTION))

    # Both edge statements are general OPN necessities, attached to the
    # slice conservatively. In particular no claim that E2 is absent
    # is made when 3 is present.
    terms = {edge(s, t): 1 for s in e2 for t in three}
    terms.update({x(s): -1 for s in e2})
    add("euler-three", "M7b:p+1", "Each residue-two Euler prime supplies 3.",
        terms)
    add("three-to-euler2", "M7b:quadratic reciprocity",
        "3 is a quadratic nonresidue at an Euler prime 5 mod 12.",
        {edge(s, t): 1 for s in three for t in e2}, "=", 0)

    if three_case == "ordinary":
        o3 = [t for t in three if t.ordinary]
        good = [t for t in ts if t.admits_label(13)]
        terms = {edge(s, t): 1 for s in o3 for t in good}
        terms.update({x(s): -1 for s in o3})
        add("three-to-13", "M7b:F(3)=13", "Exactly one valuation at 13.",
            terms, "=", 0)
        add("three-no-other-target", "M7b:F(3)=13", "No other target of 3^2.",
            {edge(s, t): 1 for s in o3 for t in ts if t not in good}, "=", 0)
        add("contains-13", "M7b:F(3)=13", "At least one label in a type admitting 13.",
            {x(t): 1 for t in good}, ">=", 1)

    # Ordinary includes 3 when its exponent is two. Targets in O1 never
    # include 3; each irregular source consumes a valuation unit there.
    terms = {x(t): -1 for t in ordinary}
    terms.update({edge(s, t): 1 for s in ordinary for t in one})
    k = eligible_count if eligible_count is not None else maximum
    literature = (None if k == 0 else M7B_CLASSICAL_ASSUMPTION if k == 1
                  else M7B_BS_ASSUMPTION)
    add("ordinary-targets", "M7b:S-unit bound; Beukers–Schlickewei Thm 1.1",
        "Each irregular source consumes one ordinary residue-one valuation.",
        terms, ">=", -model.regular_limit, literature=literature)
    return replace(model, rows=model.rows + tuple(rows))


def h2_capacity_problem(three_case, *, eligible_count=None, **kwargs):
    """Exact certificate for 2*v3 - X - 2*E2 >= -R_limit."""
    model = build_h2_model(three_case, eligible_count=eligible_count, **kwargs)
    ts = model.types
    ordinary, one, three, _, _, e2 = _groups(model)
    w = Counter({model.prefix + "ordinary-targets": 1,
                 model.prefix + "euler-three": 2})
    for t in one:
        w["in:" + t.key] += 1
        w["mass:" + t.key] -= 1
        for s in ts:
            if s not in ordinary:
                w["nn:" + edge(s, t)] += 1
    for t in three:
        w["in:" + t.key] += 2
        for s in ts:
            if s not in one and s not in e2:
                w["nn:" + edge(s, t)] += 2
    for s in one:
        w["ordinary3:" + s.key] -= 2
    objective = {x(t): -1 for t in ordinary}
    objective.update({mass(t): 2 for t in three})
    objective.update({x(t): -2 for t in e2})
    return model, model.vector(objective), -model.regular_limit, dict(w)


def h2_finite_problem(three_case, *, eligible_count=None, **kwargs):
    """Exact certificate for -X >= -(R_limit + 2*v3) when v3 is fixed."""
    if three_case not in ("absent", "ordinary"):
        raise ValueError("3 must have a fixed exponent")
    m, _, b, w = h2_capacity_problem(three_case, eligible_count=eligible_count,
                                     **kwargs)
    ordinary, _, _, _, _, e2 = _groups(m)
    w[m.prefix + "three-mass"] = -2
    for t in e2:
        w["nn:" + x(t)] = 2
    return m, m.vector({x(t): -1 for t in ordinary}), b - (
        0 if three_case == "absent" else 4), w


def h2_abstract_point(model, k):
    """Default-partition integral phantom-free family in exceptional-3 case.

    Valid for the unrestricted residue count and for K=1 or K=2.
    This is an aggregate point, not a prime-labeled graph.
    """
    if (not isinstance(model, H2Model) or model.three_case != "exceptional"
            or model.eligible_count not in (None, 1, 2)
            or model.types != tuple(partition()) or model.levels != (2, 3)):
        raise ValueError("witness needs default exceptional-3 model with K=1 or 2")
    if type(k) is not int or k < 4 or k % 2:
        raise ValueError("k must be an even integer >= 4")
    q = classify(model.types, 11, 2, False)
    c = classify(model.types, 7, 2, False)
    d = classify(model.types, 3, k, False)
    h = classify(model.types, 11 if model.eligible_count == 1 else 7, 4, False)
    e = classify(model.types, 13, 2*k+1, True)
    point = {}
    for t, count, exponent_mass in ((q,k,2*k), (c,k,2*k), (d,1,k),
                                    (h,1,4), (e,1,2*k+1)):
        point[x(t)] = count
        point[mass(t)] = exponent_mass
    for s,t,v,lev,prim in ((c,c,k,3,True), (c,d,k,3,False),
                           (q,c,k,3,True), (q,e,2*k,3,True),
                           (e,q,1,2,True), (d,q,2*k-5,None,False),
                           (d,h,4,None,False), (h,q,4,None,False),
                           (d,e,1,None,False)):
        point[edge(s,t)] = v
        point[residual(s,t) if lev is None else layer(s,lev,t,prim)] = v
    point.update({"ch:"+name: value for name,value in {
        "B":k, "B1":k, "C":k, "C2":k, "DSfresh":k, "S":2*k,
        "T":1, "f":k, "e":2*k+1, "g":4, "O":7*k+5, "w":2*k+3,
    }.items()})
    return point


def h2_zero_eligible_point(model, n):
    """Integral phantom-free exceptional-3 family for K=0.

    The default typed partition only. n is any odd integer >= 7.
    The Euler exponent is one; neither nonordinary prime other than 3
    is residue one. This is an aggregate LP witness, not an OPN.
    """
    if (not isinstance(model, H2Model) or model.three_case != "exceptional"
            or model.eligible_count != 0 or model.types != tuple(partition())
            or model.levels != (2, 3)):
        raise ValueError("witness needs default exceptional-3 model with K=0")
    if type(n) is not int or n < 7 or n % 2 != 1:
        raise ValueError("n must be an odd integer >= 7")
    c = classify(model.types, 7, 2, False)
    d = classify(model.types, 3, n+1, False)
    h = classify(model.types, 11, 4, False)
    e = classify(model.types, 5, 1, True)
    point = {}
    for t, count, exponent_mass in ((c,n,2*n), (d,1,n+1),
                                    (h,1,4), (e,1,1)):
        point[x(t)] = count
        point[mass(t)] = exponent_mass
    for s,t,v,lev,prim in ((c,c,2*n,3,True), (c,d,n,3,False),
                           (e,d,1,2,True), (d,h,4,None,False),
                           (h,e,1,None,False)):
        point[edge(s,t)] = v
        point[residual(s,t) if lev is None else layer(s,lev,t,prim)] = v
    point.update({"ch:"+name: value for name,value in {
        "C":n, "C1":n, "CSS":n, "S":n, "T":1,
        "f":n+1, "e":1, "g":4, "O":3*n+6, "w":n+3,
    }.items()})
    return point
