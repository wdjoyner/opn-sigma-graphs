"""M5: Clayton--Hansen, Section 5, as an exact counting extension.

CH names are aggregate statistics, not additional prime labels.  This
module preserves M4, and has both a small literature relaxation and a
typed lift.  Verification is independent of any numerical optimizer.
"""
from collections import Counter
from dataclasses import replace
from fractions import Fraction
from .relaxation import ConstraintRow, LPModel, Scope, mass, x, edge
from .ochem_rao import build_ochem_rao_model, _groups

# A,B,C,D = S_1,S_2,S_3,S_>=4. H in destination names means T union E.
# DSfresh/DHfresh denote subsets of C2, not D.
_SPEC = (
    ("O e:-1 f:-1 S:-2 g:-1", 0, "=", "Euler partition; total exponent mass"),
    ("w:-1 S T", -2, ">=", "Euler prime and at most one vertex 3"),
    ("g T:-4", 0, ">=", "Higher ordinary exponents are at least four"),
    ("e", 1, ">=", "Euler exponent is positive"),
    ("S:-1 A B C D", 0, "=", "Partition by total outgoing multiplicity"),
    ("B:-1 B1 B2", 0, "=", "Partition two-factor sources by residue"),
    ("C:-1 C1 C2", 0, "=", "Partition three-factor sources by residue"),
    ("D:-1 D1 D2", 0, "=", "Partition unbounded four-or-more factor class by residue"),
    ("A:-1 AS AT AE", 0, "=", "Single-factor destinations partition into S,T,E"),
    ("C1:-1 CSS CHH CSH", 0, "=", "Two non-3 factors partition by destinations S,H"),
    ("CSH:-1 CSfresh CHfresh", 0, ">=", "Largest factor of C1 is outside image of A (CH Lemma 4.5)"),
    ("C2:-1 DSfresh DHfresh", 0, ">=", "At least one factor outside image of A (HN2022 Prop 4.3)"),
    ("AE:-1", -1, ">=", "Distinct single-factor sources have distinct targets"),
    ("f B1:-1 C1:-1 D1:-1", 0, ">=", "Exact 3-adic valuation and incoming balance"),
    ("g e B1 A:-1 B2:-2 C2:-3 D2:-4 D1:-1", 0, ">=", "Non-3 outgoing multiplicity bounded by incoming exponent mass"),
    ("T B1 C1 D1 A:-1 B:-1", -1, ">=", "Injective linked-prime map on A and B (CH Lemma 3.10)"),
    ("T C1:1/2 D1 A:-1 B2:-1/2", -1, ">=", "Exclusive A,B1 links and at most two B2,C1 links (CH Lemma 4.8)"),
    ("B1:2 C1:2 D1:2 AS:-2 CSS:-1 CSfresh:-1 DSfresh:-1", 0, ">=", "Reserve distinct A targets in S, then count fresh incoming valuations"),
    ("g e AT:-4 CHH:-1 CHfresh:-1 DHfresh:-1", 0, ">=", "Reserve distinct A targets in T, then count fresh incoming valuations"),
)
_KEYS = ("A","AE","AS","AT","B","B1","B2","C","C1","C2","CHH","CHfresh","CSH","CSS","CSfresh","D","D1","D2","DHfresh","DSfresh","O","S","T","e","f","g","w")
_PREFIX = "ch:"


def _terms(expression):
    result = Counter()
    for token in expression.split():
        name, _, value = token.partition(":")
        result[_PREFIX + name] += Fraction(value or "1")
    return result


def _append_rows(model, *, typed):
    variables = (model.variables if typed else ()) + tuple(_PREFIX + k for k in _KEYS)
    index = {k: j for j, k in enumerate(variables)}
    rows = [replace(row, dimension=len(variables)) for row in model.rows]

    def add(identifier, lemma, why, terms, relation=">=", rhs=0):
        rows.append(ConstraintRow(
            identifier, lemma, Scope.OPN, model.assumptions +
            ("distinct prime labels", "Euler-form exponents", "odd closure"),
            why, len(variables), tuple((index[k], v) for k, v in terms.items()),
            relation, rhs))

    for k in _KEYS:
        add("nn:ch:" + k, "CH2023:sec2", "Nonnegative cardinality or exponent mass",
            {_PREFIX + k: 1})
    for n, (expr, rhs, relation, why) in enumerate(_SPEC, 1):
        if n == 2 and model.three_free:
            rhs, relation = -1, "="
        add("ch:5." + str(n), "CH2023:eq5." + str(n), why,
            _terms(expr), relation, rhs)
    if model.three_free:
        add("ch:5.21", "CH2023:eq5.21", "3-free hypothesis", _terms("f"), "=")

    if typed:
        E, D, B, H, C, R = _groups(model)
        # Orient every bridge as typed expression minus aggregate expression.
        for name, types, func in (
                ("O", model.types, mass), ("w", model.types, x),
                ("e", E, mass), ("f", D, mass), ("S", B, x),
                ("T", H, x), ("g", H, mass)):
            terms = Counter({func(t): 1 for t in types})
            terms[_PREFIX + name] -= 1
            add("ch:bridge:" + name, "CH2023:sec2; D19:sec:lp",
                "Definition of aggregate statistic on the same support", terms, "=")
        terms = Counter({x(t): 1 for t in C})
        terms.subtract(_terms("B1 C1 D1"))
        add("ch:bridge:residue1", "CH2023:lem2.6",
            "All exponent-two non-3 residue-one sources have >=2 factors",
            terms, "=")
        terms = Counter({edge(s,t): 1 for s in B for t in R})
        terms.subtract(_terms("A B1 B2:2 C1:2 C2:3 D1:3 D2:4"))
        add("ch:bridge:outflow", "CH2023:eq5.15",
            "Minimum non-3 outgoing valuations of the source partition", terms)
        # The A-target groups also consume actual typed edge valuations.
        for name, dest in (("AS", C), ("AT", H), ("AE", E)):
            terms = Counter({edge(s,t): 1 for s in B for t in dest if t in R})
            terms.subtract(_terms(name))
            add("ch:bridge:" + name, "CH2023:eq5.9",
                "A sources supply one actual valuation to this destination group", terms)
    return replace(model, variables=variables, rows=tuple(rows))


def build_count_model(*, three_free=False):
    """Small literature model; no typed graph or exponent-tail assertion.

    LPModel's graph aggregation/objective methods are not meaningful here;
    use clayton_hansen_problem for the explicit objective.
    """
    # The temporary column satisfies LPModel's nonempty constructor;
    # it is removed when the compact rows are assembled.
    model = LPModel((), (), three_free, "affine", ("ch:unit",), ())
    return _append_rows(model, typed=False)



def pattern_counts(blowup):
    """Exact diagnostic CH statistics for an Euler-form integer.

    All exponent-two non-3 sources must have complete local factorizations
    and their targets must be in the support. Other sources may have
    boundary primes: the result does not assert perfectness. Multiplicity
    is retained even when two factors have the same label.
    """
    if not blowup.complete:
        raise ValueError("cannot count unresolved factors")
    support = {p: a for p, a in blowup.a.items() if a}
    E = {p for p, a in support.items() if a % 2}
    if (len(E) != 1 or any(p < 3 or p % 2 == 0 for p in support)
            or any(p % 4 != 1 or support[p] % 4 != 1 for p in E)):
        raise ValueError("not Euler form")
    S = {p for p,a in support.items() if p != 3 and a == 2}
    T = set(support) - S - E - {3}
    H = T | E
    factors = {p: Counter() for p in S}
    for lay in blowup.layers:
        if lay.source in S:
            for con in lay.contributions:
                factors[lay.source][con.target] += con.valuation
    if any(q not in support for fact in factors.values() for q in fact):
        raise ValueError("CH pattern counts require closure of exponent-two non-3 sources")
    out = Counter(dict(O=sum(support.values()), w=len(support),
                       e=sum(support[p] for p in E), f=support.get(3,0),
                       S=len(S), T=len(T), g=sum(support[p] for p in T)))
    image = {next(iter(fact)) for fact in factors.values() if sum(fact.values()) == 1}
    for p, fact in factors.items():
        m = sum(fact.values())
        if m < 1:
            raise ValueError("missing local divisor factors")
        group = ("A", "B", "C", "D")[min(m,4)-1]
        out[group] += 1
        if m >= 2:
            out[group + str(p % 3)] += 1
        if m == 1:
            q = next(iter(fact))
            out["AS" if q in S else "AT" if q in T else "AE"] += 1
        if m == 3 and p % 3 == 1:
            targets = [q for q in fact.elements() if q != 3]
            ns = sum(q in S for q in targets)
            out[("CHH", "CSH", "CSS")[ns]] += 1
            if ns == 1:
                out["CSfresh"] += any(q in S and q not in image for q in targets)
                out["CHfresh"] += any(q in H and q not in image for q in targets)
        if m == 3 and p % 3 == 2:
            out["DSfresh"] += any(q in S and q not in image for q in fact)
            out["DHfresh"] += any(q in H and q not in image for q in fact)
    return {_PREFIX + k: out[k] for k in _KEYS}


class ClaytonHansenModel(LPModel):
    """Typed LP with the CH coordinates computed on exact diagnostics."""

    def aggregate_internal(self, blowup):
        base = super().aggregate_internal(blowup)
        point = dict(zip(self.variables, base))
        point.update(pattern_counts(blowup))
        return self.vector(point)


def build_clayton_hansen_model(**kwargs):
    """Extend M4 by graph-linked counting coordinates, preserving its rows."""
    m = _append_rows(build_ochem_rao_model(**kwargs), typed=True)
    return ClaytonHansenModel(m.types, m.levels, m.three_free, m.normalization,
                              m.variables, m.rows, m.min_omega)


def clayton_hansen_problem(*, three_free=False, typed=True, **kwargs):
    """Return model, exact objective, bound, and named multipliers."""
    if typed:
        model = build_clayton_hansen_model(three_free=three_free, **kwargs)
    else:
        if kwargs:
            raise ValueError("type options require typed=True")
        model = build_count_model(three_free=three_free)
    if three_free:
        # Table 3 leaves -4e in the coefficient sum; use four more
        # copies of (5.4), making its integer multiplier 14.
        coeff = (19,51,14,14,13,8,13,13,4,1,1,1,4,21,4,5,0,2,1)
        scale, slope, bound = 19, 51, -46
        slack = {"D1":3, "D2":3, "CSS":1, "CSfresh":1, "DSfresh":1}
    else:
        coeff = (37,99,28,28,25,20,25,25,4,1,1,1,4,37,8,5,8,2,1)
        scale, slope, bound = 37, 99, -187
        slack = {"D1":3, "D2":7, "CSS":1, "CSfresh":1, "DSfresh":1}
    weights = {"ch:5." + str(i): v for i,v in enumerate(coeff,1) if v}
    weights.update({"nn:ch:" + k: v for k,v in slack.items()})
    if three_free:
        weights["ch:5.21"] = -2
    if typed:
        weights.update({"ch:bridge:O":scale, "ch:bridge:w":-slope})
        objective = model.affine_objective(Fraction(slope,scale), scale=scale)
    else:
        objective = model.vector({"ch:O":scale, "ch:w":-slope})
    return model, objective, bound, weights


def certificate_record(*, commit_sha=None, typed=False, **kwargs):
    model, objective, bound, weights = clayton_hansen_problem(typed=typed, **kwargs)
    return model.certificate_record(objective, bound, weights,
                                    commit_sha=commit_sha, solver="none")


def count_witness(*, three_free=False):
    """Exact optimum of the small literature model, not of the typed lift."""
    point = dict(A=2, AE=1, AT=1, C=1, C2=1, DHfresh=1,
                 O=11, S=3, T=1, e=1, g=4, w=5 if three_free else 6)
    return {_PREFIX + k: v for k,v in point.items()}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-free", action="store_true")
    parser.add_argument("--typed", action="store_true")
    args = parser.parse_args()
    print(json.dumps(certificate_record(three_free=args.three_free,
                                        typed=args.typed), indent=2))
