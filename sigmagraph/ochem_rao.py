"""M4: Ochem--Rao's Theorem 1, lifted to the M3 sigma-graph LP.

Only one additional row is needed.  The certificate uses exact integers
and the existing rational verifier.  No solver or exponent cap is needed.
"""
from collections import Counter
from dataclasses import replace
from typing import NamedTuple

from .relaxation import ConstraintRow, Scope, build_model, edge, mass, x
from .vertex_types import VertexType


OR_ROW = "or:normalized-phi3-injectivity"


class _Groups(NamedTuple):
    E: tuple[VertexType, ...]
    D: tuple[VertexType, ...]
    B: tuple[VertexType, ...]
    H: tuple[VertexType, ...]
    C: tuple[VertexType, ...]
    R: tuple[VertexType, ...]


def _groups(model):
    """Disjoint Euler, three, ordinary non-three and higher non-three types."""
    E = tuple(t for t in model.types if t.special)
    D = tuple(t for t in model.types if t.singleton == 3)
    B = tuple(t for t in model.types if t.ordinary and t not in D)
    H = tuple(t for t in model.types if t not in E + D + B)
    C = tuple(t for t in B if t.residue % 3 == 1)
    R = tuple(t for t in model.types if t.residue % 3 == 1)
    if not all(not t.special and t.exponent_min >= 4 for t in H):
        raise ValueError("unrecognized type in higher-exponent group")
    return _Groups(E, D, B, H, C, R)


def build_ochem_rao_model(**kwargs):
    """Extend a generated affine M3 model (with or without 3).

    The new row counts non-3 outgoing valuations from exponent-2 sources
    other than 3.  It is valid on actual OPNs by odd closure and injectivity
    of the normalized Phi_3 values, not on arbitrary internal projections.
    """
    if kwargs.get("normalization", "affine") != "affine":
        raise ValueError("M4 uses affine normalization")
    model = build_model(**kwargs)
    E, D, B, H, C, R = _groups(model)
    terms = Counter()
    for s in B:
        terms[x(s)] -= 2
        for t in R:
            terms[edge(s, t)] += 1
    for t in E + H + C:
        terms[x(t)] += 1
    idx = model.index
    row = ConstraintRow(
        OR_ROW, "OR2014:sec3:lem3:eq8-lower", Scope.OPN, model.assumptions +
        ("distinct prime labels", "odd closure", "Euler-form exponents"),
        "Normalized Phi_3(q) for distinct primes q>3 are distinct integers >1. "
        "A prime value uses a distinct target in E, H or C; every composite "
        "value contributes at least two valuations to residue-1 targets.",
        len(model.variables), tuple((idx[k], v) for k, v in terms.items()),
        ">=", 0)
    return replace(model, rows=model.rows + (row,))


def ochem_rao_multipliers(model):
    """Lift OR equations (1)--(6),(8) to named M3 rows.

    The proof is homogeneous until the Euler-count equality is used.
    All negative multipliers are on equalities.
    """
    if model.normalization != "affine" or OR_ROW not in model.row_index:
        raise ValueError("expected an affine M4 model")
    E, D, B, H, C, R = _groups(model)
    w = Counter({OR_ROW: 2})
    # 2*(capacity - K): incoming balance at residue-1 targets,
    # non-B inflow, and unused E/H exponent mass.
    for t in R:
        w["in:" + t.key] += 2
        for s in model.types:
            if s not in B:
                w["nn:" + edge(s, t)] += 2
    for t in E + H:
        if t not in R:
            w["nn:" + mass(t)] += 2
    # 6*(f3 - |C|), including the 3-free case (C counts then vanish).
    for t in D:
        w["in:" + t.key] += 6
        for s in model.types:
            if s not in C:
                w["nn:" + edge(s, t)] += 6
    for s in C:
        w["ordinary3:" + s.key] -= 6
    # Collect exponent masses.  Fixed high exponents and refined tails
    # can have larger minima; count nonnegativity gives the correction.
    for t in model.types:
        if t in E:
            weight, minimum = 5, 1
        elif t in D:
            weight, minimum = 1, 2
        elif t in H:
            weight, minimum = 5, 4
        else:
            weight, minimum = (5 if t in C else 7), 2
        w["mass:" + t.key] += weight
        if t.exponent_min > minimum:
            w["nn:" + x(t)] += weight * (t.exponent_min - minimum)
    # 16*(Euler count - count of 3).  In the 3-free partition this
    # reduces to 16 times Euler count, not a nonexistent singleton row.
    if D:
        w["singleton:3"] += 16
    else:
        w["euler_count"] += 16
    w["euler_count"] -= 31
    return {k: v for k, v in w.items() if v}


def ochem_rao_problem(**kwargs):
    """Return model, objective, bound, named exact multipliers."""
    model = build_ochem_rao_model(**kwargs)
    return model, model.affine_objective("18/7", scale=7), -31, ochem_rao_multipliers(model)


def sharpened_ochem_rao_problem(**kwargs):
    """Exact corollary using existing M3 outflow and zero-edge rows.

    The original benchmark constructor retains the published constant.
    Here the unconditional constant is -29, or -15 when 3 is absent.
    This proof also works with no explicitly tracked cyclotomic levels.
    """
    model, objective, _, weights = ochem_rao_problem(**kwargs)
    if model.three_free:
        return model, objective, -15, weights

    groups = _groups(model)
    w = Counter(weights)
    for s in groups.D:
        if s.ordinary:
            # Replace 2*sum_R y(s,t) by 2*(sum_R y(s,t) - x(s)).
            # All destinations outside R are excluded for this source:
            # residue 2 by Phi_3, and 3 by the no-loop singleton rule.
            for t in model.types:
                if t in groups.R:
                    w["nn:" + edge(s, t)] -= 2
                else:
                    w["zero:" + edge(s, t)] -= 2
            w["out:" + s.key] += 2
        else:
            # f3 - 2*d already includes at least 2*x(s) here.
            w["nn:" + x(s)] -= 2
    # Use 14 rather than 16 times the singleton bound, and shift
    # the Euler equality by 2. All column changes now cancel.
    w["singleton:3"] -= 2
    w["euler_count"] += 2
    return model, objective, -29, {k: v for k, v in w.items() if v}


def certificate_record(*, commit_sha=None, **kwargs):
    """Full version-1 record, including all generated rows."""
    model, objective, bound, weights = ochem_rao_problem(**kwargs)
    return model.certificate_record(objective, bound, weights,
                                    commit_sha=commit_sha, solver="none")


if __name__ == "__main__":
    import json
    print(json.dumps(certificate_record(), indent=2))
