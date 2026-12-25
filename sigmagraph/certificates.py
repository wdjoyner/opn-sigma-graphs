"""Exact linear certificates for computational discharging.

A certificate proves c*x >= d from M*x >= b and E*x = f.
The arithmetic premises must be justified independently; this module
checks only the linear algebra over the rationals. Nonnegativity of
variables, if required, must be expressed as rows of M.
"""

from fractions import Fraction


def _rational(value):
    """Accept exact Python integers, Fractions or rational strings only."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction, str)):
        raise TypeError("certificate entries must be exact rational numbers")
    return Fraction(value)


def verify_certificate(
    inequalities, equalities, objective, bound, multipliers, equality_multipliers
):
    """Return whether a rational certificate proves the requested bound.

    Each row is (coefficients, rhs). Inequalities use >=, equalities use =.
    Multipliers for inequalities must be nonnegative. Equality multipliers
    may have either sign. Malformed dimensions raise ValueError; invalid
    exact scalar types raise TypeError. A well-formed but invalid certificate
    returns False. No optimizer or floating-point tolerance is involved.
    """
    c = tuple(map(_rational, objective))
    d = _rational(bound)
    m = [(tuple(map(_rational, row)), _rational(rhs))
         for row, rhs in inequalities]
    e = [(tuple(map(_rational, row)), _rational(rhs))
         for row, rhs in equalities]
    u = tuple(map(_rational, multipliers))
    v = tuple(map(_rational, equality_multipliers))
    if len(m) != len(u) or len(e) != len(v):
        raise ValueError("one multiplier is required per row")
    if any(len(row) != len(c) for row, _ in m + e):
        raise ValueError("row dimension differs from objective dimension")
    if any(weight < 0 for weight in u):
        return False
    lhs = [Fraction(0) for _ in c]
    rhs = Fraction(0)
    for (row, constant), weight in zip(m + e, u + v):
        for j, coefficient in enumerate(row):
            lhs[j] += weight * coefficient
        rhs += weight * constant
    return tuple(lhs) == c and rhs >= d


def toy_certificate():
    """Check the example from companion Draft 1, variables (X, H, A).

    A-X >= 0 and A-4H >= 1 imply 5A-2X-12H >= 3.
    In the 3-free OPN case this is equivalent to 5*Omega-12*omega >= -9.
    """
    return verify_certificate(
        inequalities=[((-1, 0, 1), 0), ((0, -4, 1), 1)],
        equalities=[],
        objective=(-2, -12, 5),
        bound=3,
        multipliers=(2, 3),
        equality_multipliers=(),
    )
