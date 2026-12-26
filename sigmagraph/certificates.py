"""Exact linear certificates for computational discharging.

A certificate proves c*x >= d from M*x >= b and E*x = f.
The arithmetic premises must be justified independently; this module
checks only the linear algebra over the rationals. Nonnegativity of
variables, if required, must be expressed as rows of M.
"""

from collections.abc import Mapping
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


def verify_sparse_certificate(rows, objective, bound, weights):
    """Check exact sparse rows independently of LP models and optimizers.

    A row is (relation, indexed_coefficients, rhs), with relation ">="
    or "=" and distinct (zero-based column index, exact scalar) pairs.
    The objective fixes the dimension. One exact weight per row is
    required. Even zero-weight rows are validated. No dense matrix is
    constructed; time is linear in columns and supplied entries.
    """
    c = tuple(map(_rational, objective))
    d = _rational(bound)
    rows = tuple(rows)
    weights = tuple(map(_rational, weights))
    if len(rows) != len(weights):
        raise ValueError("one multiplier is required per row")
    lhs = [Fraction(0)] * len(c)
    rhs = Fraction(0)
    valid_signs = True
    for (relation, entries, constant), w in zip(rows, weights):
        if relation not in (">=", "="):
            raise ValueError("row relation must be >= or =")
        if relation == ">=" and w < 0:
            valid_signs = False
        seen = set()
        for j, value in entries:
            if type(j) is not int or not 0 <= j < len(c) or j in seen:
                raise ValueError("invalid or duplicate coefficient index")
            seen.add(j)
            coefficient = _rational(value)
            if w and coefficient:
                lhs[j] += w * coefficient
        rhs += w * _rational(constant)
    return valid_signs and tuple(lhs) == c and rhs >= d


# Stable assumption identifiers for the M7a certificate scope.
RESTRAINED_ASSUMPTION = "H=1; the unique exceptional nonspecial prime is 3"
OZ_ASSUMPTION = "Ochem–Zelinsky Theorem 1 imported as literature result"
RESTRICTED_SCOPE = "restricted_opn_necessary_condition"
IMPORTED_SCOPE = "imported_literature_result"

# M7b slice IDs include the status of 3 and optional exact residue count.
M7B_CASES = {case: "H=2; 3 is " + case for case in
             ("absent", "ordinary", "exceptional")}
M7B_RESIDUES = {k: f"M7b: exactly {k} nonordinary residue-one primes"
                for k in range(4)}
M7B_BS_ASSUMPTION = "Beukers–Schlickewei Theorem 1.1 imported"
M7B_CLASSICAL_ASSUMPTION = "M7a classical prime-power exclusions accepted"
M7B_NIELSEN_ASSUMPTION = "Nielsen 2015: omega(N) >= 10 imported"
M7B2_ABUNDANCY_ASSUMPTION = "M7b.2 exact smooth-support abundancy exclusion accepted"

M7B3_VALUATIONS = {f: f"M7b.3: v3(N) = {f}" for f in (2,4,6)}
M7B3_FOUR_PROOF = "M7b.3a exact f=4 factor-chain exclusion accepted"
M7B3_SIX_ZERO_PROOF = "M7b.3a f=6 k=0 closure exclusion accepted"
M7B3B_PROOF = "M7b.3b exact f=2 branch exclusions accepted"
M7B3B2_PROOF = "M7b.3b.2 exact Euler-5 exclusion accepted"
M7B3C_ONE_PROOF = "M7b.3c f=6 k=1 exclusion accepted"
M7B3C_TWO_FIVE_PROOF = "M7b.3c f=6 k=2 exclusion of 5 accepted"
M7B3C_TWO_PROOF = "M7b.3c f=6 k=2 complete exclusion accepted"


def _check_scoped_row(scope, hypotheses, assumptions, accepted, weight,
                      identifier=""):
    """Validate M7a/M7b scope metadata and require explicit assent for use.

    Legacy M0–M6.1 scopes retain their existing semantics. In particular
    this is a metadata gate, not authentication or a theorem prover.
    """
    required = {
        RESTRICTED_SCOPE: {RESTRAINED_ASSUMPTION},
        IMPORTED_SCOPE: {RESTRAINED_ASSUMPTION, OZ_ASSUMPTION},
    }.get(scope)
    if identifier.startswith("m7b3b2:"):
        parts = identifier.split(":")
        if (len(parts)!=4 or parts[1]!="2"
                or parts[2] not in ("all","0","1","2","3")
                or parts[3]!="euler2-absent"):
            raise ValueError("invalid M7b.3b.2 row identifier")
        required = {M7B_CASES["ordinary"],M7B3_VALUATIONS[2],
                    M7B3B_PROOF,M7B3B2_PROOF,M7B_CLASSICAL_ASSUMPTION,
                    M7B_NIELSEN_ASSUMPTION}
        if parts[2]!="all":
            required.add(M7B_RESIDUES[int(parts[2])])
        if scope!=IMPORTED_SCOPE:
            raise ValueError("invalid M7b.3b.2 row scope")
    if identifier.startswith("m7b3c:"):
        parts = identifier.split(":")
        if len(parts)!=4 or parts[1]!="6":
            raise ValueError("invalid M7b.3c row identifier")
        _, _, tag, name = parts
        required = {M7B_CASES["exceptional"],M7B3_VALUATIONS[6]}
        if (tag,name)==("1","one-exclusion"):
            required.update((M7B_RESIDUES[1],M7B3C_ONE_PROOF,
                             M7B_CLASSICAL_ASSUMPTION))
            expected = IMPORTED_SCOPE
        elif (tag,name)==("2","five-absent"):
            required.update((M7B_RESIDUES[2],M7B3C_TWO_FIVE_PROOF))
            expected = RESTRICTED_SCOPE
        elif (tag,name)==("2","two-exclusion"):
            required.update((M7B_RESIDUES[2],M7B3C_TWO_PROOF))
            expected = RESTRICTED_SCOPE
        else:
            raise ValueError("invalid M7b.3c row for this slice")
        if scope!=expected:
            raise ValueError("invalid M7b.3c row scope")
    if identifier.startswith("m7b3b:"):
        parts = identifier.split(":")
        if (len(parts) != 4 or parts[1] != "2"
                or parts[2] not in ("all","0","1","2","3")):
            raise ValueError("invalid M7b.3b row identifier")
        _, _, tag, name = parts
        required = {M7B_CASES["ordinary"],M7B3_VALUATIONS[2]}
        if tag != "all":
            required.add(M7B_RESIDUES[int(tag)])
        names = {"ordinary5-absent","contains5or7","euler2-five","euler2-minexp"}
        if tag == "3":
            names.add("contains7")
        if name not in names:
            raise ValueError("unknown M7b.3b row name for this slice")
        expected = RESTRICTED_SCOPE
        if name != "ordinary5-absent":
            expected = IMPORTED_SCOPE
            required.update((M7B3B_PROOF,M7B_CLASSICAL_ASSUMPTION,
                             M7B_NIELSEN_ASSUMPTION))
        if scope != expected:
            raise ValueError("invalid M7b.3b row scope")
    if identifier.startswith("m7b3:"):
        parts = identifier.split(":")
        if (len(parts) != 4 or parts[1] not in ("2","4","6")
                or parts[2] not in ("all","0","1","2","3")
                or parts[1] != "2" and parts[2] == "3"):
            raise ValueError("invalid M7b.3 row identifier")
        _, f_string, tag, name = parts
        f = int(f_string)
        case = "ordinary" if f == 2 else "exceptional"
        required = {M7B_CASES[case], M7B3_VALUATIONS[f]}
        if tag != "all":
            required.add(M7B_RESIDUES[int(tag)])
        names = {"three-mass","three-target","three-no-other","target-count"}
        expected = RESTRICTED_SCOPE
        if f in (2,6):
            names.add("nonordinary-chain")
        if f == 2:
            names.add("euler-two-chain")
        if f == 4:
            names.add("four-exclusion")
        if f == 6 and tag == "0":
            names.add("six-zero-exclusion")
        if name not in names:
            raise ValueError("unknown M7b.3 row name for this slice")
        if name == "four-exclusion":
            expected = IMPORTED_SCOPE
            required.update((M7B3_FOUR_PROOF,M7B_CLASSICAL_ASSUMPTION,
                             M7B_NIELSEN_ASSUMPTION))
        if name == "six-zero-exclusion":
            required.add(M7B3_SIX_ZERO_PROOF)
        if scope != expected:
            raise ValueError("invalid M7b.3 row scope")
    if identifier.startswith("m7b:"):
        parts = identifier.split(":")
        if (len(parts) != 4 or parts[1] not in M7B_CASES
                or parts[2] not in ("all", "0", "1", "2", "3")
                or parts[1] == "exceptional" and parts[2] == "3"):
            raise ValueError("invalid M7b row identifier")
        _, case, tag, name = parts
        # Whitelist the rows actually generated in this case and residue slice.
        # This prevents an imported row from being renamed to an unknown
        # restricted row. It still does not authenticate arbitrary records.
        names = {"high-count", "omega-minimum", "three-count", "absent-types",
                 "euler-three", "three-to-euler2", "ordinary-targets"}
        if case != "exceptional":
            names.update(("three-mass", "eligible-min"))
        if case == "ordinary":
            names.update(("three-to-13", "three-no-other-target", "contains-13"))
        if tag != "all":
            names.add("eligible-count")
        if case == "absent":
            names.add("abundancy-exclusion")
        if case == "exceptional" and tag in ("0", "1"):
            names.update(("residue-one-exit", "residue-one-entry"))
        if name not in names:
            raise ValueError("unknown M7b row name for this slice")
        required = {M7B_CASES[case]}
        if tag != "all":
            required.add(M7B_RESIDUES[int(tag)])
        expected = RESTRICTED_SCOPE
        if name == "abundancy-exclusion":
            required.add(M7B2_ABUNDANCY_ASSUMPTION)
        if name in ("residue-one-exit", "residue-one-entry"):
            required.add(M7B_NIELSEN_ASSUMPTION)
            if tag == "1":
                required.add(M7B_CLASSICAL_ASSUMPTION)
            expected = IMPORTED_SCOPE
        if name in ("eligible-min", "omega-minimum"):
            required.add(M7B_NIELSEN_ASSUMPTION)
            expected = IMPORTED_SCOPE
        if name == "eligible-min" or (name == "ordinary-targets" and tag == "1"):
            required.add(M7B_CLASSICAL_ASSUMPTION)
            expected = IMPORTED_SCOPE
        elif name == "ordinary-targets" and tag != "0":
            required.add(M7B_BS_ASSUMPTION)
            expected = IMPORTED_SCOPE
        if scope != expected:
            raise ValueError("invalid M7b row scope")
    if required is None:
        return
    for values in (hypotheses, assumptions, accepted):
        if (not isinstance(values, (list, tuple, set, frozenset))
                or any(not isinstance(v, str) for v in values)):
            raise ValueError("invalid scoped certificate assumptions")
    if not required <= set(hypotheses) or not required <= set(assumptions):
        raise ValueError("missing declared assumptions for scoped row")
    if weight and not required <= set(accepted):
        raise ValueError("explicit acceptance of scoped assumptions required")


def verify_certificate_record(record, *, accepted_assumptions=()):
    """Check a version-1 serialized certificate with an explicit scope gate.

    Unlike the low-level arithmetic verifier, this entry point retains
    the row metadata and rejects any nonzero conjectural multiplier.
    Nonzero restricted/imported multipliers require their assumptions
    in both the record and the caller's accepted_assumptions. Merely
    declaring them inside the record does not authorize their use.
    Zero-weight conjectural rows are allowed and still checked for
    well-formed arithmetic. Unknown row IDs/scopes and malformed
    dimensions raise ValueError; a false linear implication returns False.
    This is not authentication: a dishonest change to a row's coefficients
    or scope cannot be detected without checking its provenance.
    """
    if type(record["schema_version"]) is not int or record["schema_version"] != 1:
        raise ValueError("unsupported certificate schema version")
    variables = tuple(record["variables"])
    if (not variables or any(not isinstance(k, str) or not k for k in variables)
            or len(set(variables)) != len(variables)):
        raise ValueError("unique nonempty variable identifiers required")
    objective = tuple(record["objective"])
    if len(objective) != len(variables):
        raise ValueError("objective dimension differs from variable count")
    rows = tuple(record["rows"])
    identifiers = [row["identifier"] for row in rows]
    if (any(not isinstance(k, str) or not k for k in identifiers)
            or len(set(identifiers)) != len(identifiers)):
        raise ValueError("unique nonempty row identifiers required")
    multipliers = record["multipliers"]
    if not isinstance(multipliers, Mapping):
        raise ValueError("named multipliers required")
    if not set(multipliers) <= set(identifiers):
        raise ValueError("unknown row identifier in certificate")
    allowed_scopes = {"general_integer_identity", "opn_necessary_condition",
                      "model_normalization", "conjectural",
                      RESTRICTED_SCOPE, IMPORTED_SCOPE}
    weights = []
    sparse = []
    for row in rows:
        if type(row["dimension"]) is not int or row["dimension"] != len(variables):
            raise ValueError("row dimension differs from variable count")
        scope = row["scope"]
        if scope not in allowed_scopes:
            raise ValueError("unknown row scope")
        weight = _rational(multipliers.get(row["identifier"], 0))
        if scope == "conjectural" and weight:
            raise ValueError("conjectural premise in certificate record")
        _check_scoped_row(scope, row.get("hypotheses", ()),
                          record.get("assumptions", ()), accepted_assumptions,
                          weight, row["identifier"])
        weights.append(weight)
        sparse.append((row["relation"], row["coefficients"], row["rhs"]))
    return verify_sparse_certificate(sparse, objective, record["bound"], weights)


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
