"""M6: reserve Euler capacity in the single-factor image.

Strengthen the Clayton--Hansen counting model without changing M5.
No numerical optimizer, exponent cap, or assumed target bound is used.
"""
from dataclasses import replace

from .clayton_hansen import clayton_hansen_problem
from .relaxation import ConstraintRow, Scope, x, mass
from .ochem_rao import _groups


CAPACITY_ROW = "m6:euler-image-capacity"
RESIDUE_CAPACITY_ROW = "m6:residue-one-image-capacity"
SOURCE_ROW = "m6:euler-image-source-mod12"
TARGET_ROW = "m6:euler-image-target-mod12"


def _refine(model, *, typed):
    """Add proved capacity and congruence rows; preserve the column order."""
    idx = model.index
    rows = []

    def add(identifier, lemma, why, terms):
        rows.append(ConstraintRow(
            identifier, lemma, Scope.OPN, model.assumptions +
            ("distinct prime labels", "Euler-form exponents", "odd closure"),
            why, len(model.variables),
            tuple((idx[k], v) for k, v in terms.items()), ">=", 0))

    demands = {"ch:AT": -4, "ch:AE": -1, "ch:CHH": -1,
               "ch:CHfresh": -1, "ch:DHfresh": -1}
    add(CAPACITY_ROW, "M6:lem:euler-image-capacity; CH2023:eq5.19",
        "Reserve the full exponent capacity at distinct single-factor "
        "image labels in T and at the Euler prime when it belongs to "
        "the image; fresh incidences use only labels outside that image.",
        {**demands, "ch:g": 1, "ch:e": 1})

    if typed:
        E, _, B, H, _, R = _groups(model)
        add(RESIDUE_CAPACITY_ROW, "M6:lem:residue-one-capacity",
            "All counted non-3 destination labels are 1 modulo 3.",
            {**demands, **{mass(t): 1 for t in E + H if t in R}})
        add(SOURCE_ROW, "M6:lem:euler-image-mod12",
            "A prime exponent-two source with prime Phi_3 value equal "
            "to the Euler prime must be 11 modulo 12.",
            {"ch:AE": -1, **{x(t): 1 for t in B if t.residue % 12 == 11}})
        add(TARGET_ROW, "M6:lem:euler-image-mod12",
            "A single-factor image equal to the Euler prime is 1 modulo 12.",
            {"ch:AE": -1, **{x(t): 1 for t in E if t.residue % 12 == 1}})
    return replace(model, rows=model.rows + tuple(rows))


def euler_capacity_problem(*, three_free=False, typed=True, **kwargs):
    """Return the M6 model and exact certificate at the M5 objective.

    The new bound is one unit above the published scaled bound.  In the
    compact model the old unconstrained 3-count projection is retained.
    The typed model keeps all M3--M5 columns and rows, including tails.
    """
    model, objective, bound, old_weights = clayton_hansen_problem(
        three_free=three_free, typed=typed, **kwargs)
    model = _refine(model, typed=typed)
    weights = dict(old_weights)
    # New capacity row = CH 5.19 - AE.
    # Decrease the multiplier of -AE >= -1 from four to three,
    # canceling the changed AE coefficient and increasing the RHS by one.
    weights[CAPACITY_ROW] = weights.pop("ch:5.19")
    weights["ch:5.13"] -= 1
    return model, objective, bound + 1, weights


def certificate_record(*, commit_sha=None, typed=False, **kwargs):
    model, objective, bound, weights = euler_capacity_problem(typed=typed, **kwargs)
    return model.certificate_record(objective, bound, weights,
                                    commit_sha=commit_sha, solver="none")


def count_witness(*, three_free=False):
    """An integral extremal point of the compact M6 relaxation.

    The unconditional projection permits f=0 and w=3, which cannot
    simultaneously describe the support of an actual OPN.
    """
    return {"ch:A": 1, "ch:AE": 1, "ch:O": 3, "ch:S": 1,
            "ch:e": 1, "ch:w": 2 if three_free else 3}


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-free", action="store_true")
    parser.add_argument("--typed", action="store_true")
    args = parser.parse_args()
    print(json.dumps(certificate_record(three_free=args.three_free,
                                        typed=args.typed), indent=2))
