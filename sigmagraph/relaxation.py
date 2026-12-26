"""Exact typed LP relaxation of hypothetical odd perfect numbers (M3).

No solver is required.  The model contains necessary conditions, not an
arithmetic realization theorem.  Rows are sparse and certificates are
checked by the independent rational verifier using sparse rows.
"""
from collections import Counter
from collections.abc import Mapping
from dataclasses import asdict, dataclass
from enum import Enum
from fractions import Fraction

from .certificates import (_rational, verify_sparse_certificate, _check_scoped_row,
                           RESTRICTED_SCOPE, IMPORTED_SCOPE)
from .vertex_types import (partition, classify, edge_exclusion_reason,
                    primitive_exclusion, nonprimitive_exclusion)


class Scope(str, Enum):
    IDENTITY = "general_integer_identity"
    OPN = "opn_necessary_condition"
    NORMALIZATION = "model_normalization"
    CONJECTURAL = "conjectural"
    RESTRICTED = RESTRICTED_SCOPE
    IMPORTED = IMPORTED_SCOPE


@dataclass(frozen=True)
class ConstraintRow:
    identifier: str
    lemma: str
    scope: Scope
    hypotheses: tuple[str, ...]
    justification: str
    dimension: int
    coefficients: tuple[tuple[int, Fraction], ...]
    relation: str
    rhs: Fraction

    def __post_init__(self):
        if not self.identifier or not self.lemma or not self.justification:
            raise ValueError("row identifier, lemma and justification required")
        if not self.hypotheses or any(not h for h in self.hypotheses):
            raise ValueError("explicit row hypotheses required")
        object.__setattr__(self, "hypotheses", tuple(self.hypotheses))
        object.__setattr__(self, "scope", Scope(self.scope))
        if type(self.dimension) is not int or self.dimension < 1:
            raise ValueError("positive integer row dimension required")
        if self.relation not in (">=", "="):
            raise ValueError("row relation must be >= or =")
        seen = set()
        coeff = []
        for j, c in self.coefficients:
            if type(j) is not int or not 0 <= j < self.dimension or j in seen:
                raise ValueError("invalid or duplicate coefficient index")
            seen.add(j)
            c = _rational(c)
            if c:
                coeff.append((j, c))
        object.__setattr__(self, "coefficients", tuple(sorted(coeff)))
        object.__setattr__(self, "rhs", _rational(self.rhs))

    def dense(self):
        result = [Fraction(0)] * self.dimension
        for j, c in self.coefficients:
            result[j] = c
        return tuple(result)


def x(t):
    return f"x:{t.key}"


def mass(t):
    return f"A:{t.key}"


def edge(s, t):
    return f"y:{s.key}:{t.key}"


def layer(s, d, t, primitive):
    return f"{'p' if primitive else 'n'}:{s.key}:{d}:{t.key}"


def residual(s, t):
    return f"res:{s.key}:{t.key}"


def _parts(s, t, levels):
    return tuple(layer(s, d, t, p) for d in levels for p in (True, False)) + (residual(s, t),)


@dataclass(frozen=True)
class LPModel:
    types: tuple
    levels: tuple[int, ...]
    three_free: bool
    normalization: str
    variables: tuple[str, ...]
    rows: tuple[ConstraintRow, ...]
    min_omega: int | None = None

    def __post_init__(self):
        for name in ("types", "levels", "variables", "rows"):
            object.__setattr__(self, name, tuple(getattr(self, name)))
        if self.normalization not in ("affine", "ratio"):
            raise ValueError("unknown normalization")
        _validate_min_omega(self.normalization, self.min_omega)
        if not self.variables or len(set(self.variables)) != len(self.variables):
            raise ValueError("unique variable identifiers required")
        if len({r.identifier for r in self.rows}) != len(self.rows):
            raise ValueError("unique row identifiers required")
        if any(r.dimension != len(self.variables) for r in self.rows):
            raise ValueError("row dimension differs from variable count")

    @property
    def index(self):
        return {name: j for j, name in enumerate(self.variables)}

    @property
    def row_index(self):
        return {row.identifier: row for row in self.rows}

    @property
    def assumptions(self):
        return ("N is an odd perfect number",) + (
            ("3 does not divide N",) if self.three_free else ()) + (
            (f"omega(N) >= {self.min_omega}",) if self.min_omega is not None else ())

    def vector(self, values):
        """Exact sparse named or dense point/objective; unknown names rejected."""
        if isinstance(values, Mapping):
            index = self.index
            result = [Fraction(0)] * len(index)
            for name, value in values.items():
                if name not in index:
                    raise ValueError(f"unknown variable: {name}")
                result[index[name]] = _rational(value)
            return tuple(result)
        result = tuple(map(_rational, values))
        if len(result) != len(self.variables):
            raise ValueError("vector dimension differs from variable count")
        return result

    def violations(self, values):
        """Return failed row IDs; a feasible vector is only an abstract point."""
        v = self.vector(values)
        failed = []
        for row in self.rows:
            lhs = sum((c * v[j] for j, c in row.coefficients), Fraction(0))
            if lhs < row.rhs or (row.relation == "=" and lhs != row.rhs):
                failed.append(row.identifier)
        return tuple(failed)

    def is_feasible(self, values):
        return not self.violations(values)

    def phantom_sinks(self, values):
        v, idx = self.vector(values), self.index
        return tuple(t.key for t in self.types if t.exponent_max is None
                     and v[idx[x(t)]] == 0 and v[idx[mass(t)]] > 0)

    def affine_objective(self, slope, *, scale=1):
        """Return coefficients of scale*(Omega - slope*omega)."""
        if self.normalization != "affine":
            raise ValueError("affine bound requires unnormalized Euler count one")
        slope, scale = _rational(slope), _rational(scale)
        if scale <= 0:
            raise ValueError("objective scale must be positive")
        return self.vector({**{mass(t): scale for t in self.types},
                            **{x(t): -scale*slope for t in self.types}})

    def ratio_objective(self):
        if self.normalization != "ratio":
            raise ValueError("ratio objective requires normalized counts")
        return self.vector({mass(t): 1 for t in self.types})

    def verify(self, objective, bound, weights, *, allow_conjectural=False):
        """Check named row multipliers with the independent M0 verifier.

        Omitted rows have zero multiplier.  This proves a linear implication
        only; mathematical provenance and partition coverage require review.
        Conjectural premises are rejected unless explicitly requested.
        Restricted/imported rows are usable only in a model whose
        declared assumptions include the corresponding opt-in.
        """
        c = self.vector(objective)
        lookup = self.row_index
        rows, multipliers = [], []
        for identifier, value in weights.items():
            if identifier not in lookup:
                raise ValueError(f"unknown row: {identifier}")
            row = lookup[identifier]
            w = _rational(value)
            _check_scoped_row(row.scope, row.hypotheses, self.assumptions,
                              self.assumptions, w, row.identifier)
            if not w:
                continue
            if row.scope == Scope.CONJECTURAL and not allow_conjectural:
                raise ValueError("conjectural premise in certificate")
            rows.append((row.relation, row.coefficients, row.rhs))
            multipliers.append(w)
        return verify_sparse_certificate(rows, c, bound, multipliers)

    def certificate_record(self, objective, bound, weights, *, commit_sha=None,
                           solver=None):
        """JSON-compatible versioned exact proof record, with all model rows."""
        if not self.verify(objective, bound, weights):
            raise ValueError("invalid certificate")
        return dict(schema_version=1, assumptions=list(self.assumptions),
                    normalization=self.normalization, min_omega=self.min_omega,
                    commit_sha=commit_sha,
                    solver=solver, levels=list(self.levels),
                    types=[asdict(t) for t in self.types],
                    variables=list(self.variables),
                    rows=[dict(identifier=r.identifier, lemma=r.lemma,
                               scope=r.scope.value, hypotheses=list(r.hypotheses),
                               justification=r.justification, dimension=r.dimension,
                               coefficients=[[j, str(c)] for j, c in r.coefficients],
                               relation=r.relation, rhs=str(r.rhs))
                          for r in self.rows],
                    objective=[str(c) for c in self.vector(objective)],
                    bound=str(_rational(bound)),
                    multipliers={k: str(_rational(v)) for k, v in weights.items()})

    def aggregate_internal(self, blowup):
        """Diagnostic aggregation of a complete Euler-form integer blow-up.

        Only actual support primes are retained; boundary factors are NOT
        asserted absent. This is not a test of perfectness. Incomplete
        factorizations cannot supply exact LP coordinates and are rejected.
        """
        if not blowup.complete:
            raise ValueError("cannot aggregate unresolved layer cofactors")
        support = {p: a for p, a in blowup.a.items() if a}
        odd = [p for p, a in support.items() if a % 2]
        if len(odd) != 1:
            raise ValueError("not Euler form")
        assigned = {p: classify(self.types, p, a, p == odd[0])
                    for p, a in support.items()}
        point = Counter()
        for p, a in support.items():
            t = assigned[p]
            point[x(t)] += 1
            point[mass(t)] += a
        for l in blowup.layers:
            s = assigned[l.source]
            for c in l.contributions:
                if c.target not in assigned:
                    continue
                t = assigned[c.target]
                point[edge(s, t)] += c.valuation
                key = (layer(s, l.level, t, c.primitive) if l.level in self.levels
                       else residual(s, t))
                point[key] += c.valuation
        scale = len(support) if self.normalization == "ratio" else 1
        return self.vector({k: Fraction(v, scale) for k, v in point.items()})


def _validate_min_omega(normalization, min_omega):
    if min_omega is not None and (
            normalization != "ratio" or type(min_omega) is not int or min_omega < 1):
        raise ValueError("min_omega must be a positive integer and is ratio-only")


def build_model(*, three_free=False, normalization="affine", levels=(2, 3),
                modulus=12, nonspecial_fixed=2, special_fixed=0, prime_cuts=(),
                min_omega=None):
    """Build a covering relaxation; no arbitrary user-supplied zero edges.

    In ratio mode min_omega=W is an explicit additional hypothesis
    omega(N)>=W, yielding a cap of 1/W on scaled Euler count.
    None preserves the weaker uncapped ratio model.
    """
    if normalization not in ("affine", "ratio"):
        raise ValueError("normalization must be affine or ratio")
    _validate_min_omega(normalization, min_omega)
    levels = tuple(levels)
    if any(type(d) is not int or d < 2 for d in levels) or len(set(levels)) != len(levels):
        raise ValueError("tracked levels must be distinct integers >= 2")
    levels = tuple(sorted(levels))
    T = partition(three_free=three_free, modulus=modulus,
                  nonspecial_fixed=nonspecial_fixed, special_fixed=special_fixed,
                  prime_cuts=prime_cuts)
    variables = tuple(k for t in T for k in (x(t), mass(t))) + tuple(
        k for s in T for t in T for k in (edge(s, t),) + _parts(s, t, levels))
    idx = {k: j for j, k in enumerate(variables)}
    rows = []
    identity, opn, norm = Scope.IDENTITY, Scope.OPN, Scope.NORMALIZATION
    general = ("counts and valuations of prime-power support",)
    euler = ("Euler-form odd integer", "prime labels are distinct")
    perfect = ("N is an odd perfect number", "odd closure")
    assumptions = perfect + (("3 does not divide N",) if three_free else ())

    def add(identifier, lemma, scope, hypotheses, why, terms, relation=">=", rhs=0):
        # Terms can be a sequence to allow repeated variables to cancel.
        c = Counter()
        for name, value in terms:
            c[idx[name]] += _rational(value)
        rows.append(ConstraintRow(identifier, lemma, scope, hypotheses, why,
                                  len(variables), tuple(c.items()), relation, rhs))

    for k in variables:
        add("nn:"+k, "D19:sec:lp", identity, general,
            "counts, exponent sums and valuation sums are nonnegative", [(k, 1)])
    E = [t for t in T if t.special]
    special_count = [(x(t), 1) for t in E]
    if normalization == "affine":
        add("euler_count", "D19:sec:notation", opn, perfect,
            "exactly one Euler prime", special_count, "=", 1)
    else:
        add("normalize", "D19:sec:lp", norm,
            ("divide all counts and masses by positive omega",),
            "sum of scaled vertex counts equals one", [(x(t), 1) for t in T], "=", 1)
        if min_omega is not None:
            add("euler_cap", "D19:sec:notation; D19:sec:lp", norm,
                ("N is an odd perfect number", f"omega(N) >= {min_omega}",
                 "divide all counts and masses by positive omega"),
                "unique Euler count becomes 1/omega, at most 1/min_omega",
                [(k, -1) for k, _ in special_count], rhs=Fraction(-1, min_omega))

    for t in T:
        fixed = t.exponent_max is not None
        add("mass:"+t.key, "D19:sec:lp", identity, euler,
            "sum of exponents in the declared class; no upper bound on a tail",
            [(mass(t), 1), (x(t), -t.exponent_min)], "=" if fixed else ">=")
        add("in:"+t.key, "D19:cor:defect; D19:sec:lp", opn, assumptions,
            "incoming odd valuations sum to the exponent mass",
            [(mass(t), 1)] + [(edge(s, t), -1) for s in T], "=")

    for p in sorted({t.singleton for t in T if t.singleton is not None}):
        # In normalized coordinates the unique-prime cap is scaled by
        # the same factor as the unique Euler count.
        add(f"singleton:{p}", "D19:sec:notation; D19:sec:lp", opn, perfect,
            "at most one vertex of a given prime across all exponent/status classes",
            special_count + [(x(t), -1) for t in T if t.singleton == p])

    for s in T:
        fixed_levels = s.fixed_levels()
        omitted = None if fixed_levels is None else fixed_levels.difference(levels)
        for t in T:
            y = edge(s, t)
            add("agg:"+y, "D19:prop:layers; D19:sec:lp",
                identity, general, "sum of tracked and residual layer valuations",
                [(y, 1)] + [(k, -1) for k in _parts(s, t, levels)], "=")
            reason = edge_exclusion_reason(s, t)
            if reason:
                add("zero:"+y, "D19:sec:lp; D19:sec:exceptional",
                    opn if s.special and t.special else identity,
                    euler if s.special and t.special else general,
                    reason, [(y, 1)], "=")
            for d in levels:
                for p, test in ((True, primitive_exclusion), (False, nonprimitive_exclusion)):
                    reason = test(s, d, t)
                    if reason:
                        k = layer(s, d, t, p)
                        lemma = ("D19:prop:layers" if not s.level_possible(d)
                                 else "D19:lem:order" if p
                                 else "D19:rem:sylvester; M3:nonprimitive-divides-level")
                        add("zero:"+k, lemma, identity, general, reason, [(k, 1)], "=")
            if omitted == set():
                k = residual(s, t)
                add("zero:"+k, "D19:prop:layers", identity,
                    general, "all divisors greater than one of a+1 are tracked", [(k, 1)], "=")

        for d in levels:
            if s.level_required(d):
                add(f"primitive:{s.key}:{d}", "D19:thm:zsigmondy; D19:sec:blowup",
                    opn, assumptions, "one odd primitive divisor per admitted layer; "
                    "Euler form removes both Zsigmondy exceptions",
                    [(layer(s, d, t, True), 1) for t in T] + [(x(s), -1)])
        # For fixed classes, every untracked layer has its own primitive
        # obligation; total residual mass is at least their number times x.
        # For Euler tails, level 2 is required even when not tracked.
        required_residual = (len(omitted) if omitted is not None else
                             int(s.special and 2 not in levels))
        if required_residual:
            add("res_obligation:"+s.key, "D19:thm:zsigmondy; D19:sec:blowup",
                opn, assumptions, "each guaranteed untracked layer contributes at least one unit",
                [(residual(s, t), 1) for t in T] + [(x(s), -required_residual)])
        add("out:"+s.key, "D19:thm:zsigmondy; D19:sec:blowup", opn, assumptions,
            "a positive exponent has at least one layer and an odd primitive divisor",
            [(edge(s, t), 1) for t in T] + [(x(s), -1)])

        if s.ordinary:
            # The valuation at 3 is exactly one for q=1 mod 3, zero otherwise.
            # In a 3-free OPN a source of the former kind cannot exist.
            terms = [(x(s), 1)] if s.residue % 3 == 1 else []
            terms += [(edge(s, t), -1) for t in T if t.singleton == 3]
            if terms:
                add("ordinary3:"+s.key, "D19:sec:exceptional; D2:sec2:mod3-capacity",
                    opn, assumptions, "v_3(Phi_3(q)) is one iff q=1 mod 3; odd closure",
                    terms, "=")

    return LPModel(T, levels, three_free, normalization, variables, tuple(rows), min_omega)


def _toy_core_multipliers(model):
    """Common homogeneous part: 5*A_total - 12*x_total + 9*x_E >= 0."""
    if not model.three_free or 3 not in model.levels:
        raise ValueError("toy certificate needs 3-free model with level 3")
    O = [t for t in model.types if t.ordinary]
    E = [t for t in model.types if not t.ordinary]
    w = Counter()

    # Twice A_exceptional - X: expand ordinary outflow by the layer
    # aggregation equations, primitive obligations and nonnegative parts.
    for s in O:
        w[f"primitive:{s.key}:3"] += 2
        for t in model.types:
            y = edge(s, t)
            w["agg:"+y] += 2
            selected = layer(s, 3, t, True)
            for k in _parts(s, t, model.levels):
                if k != selected:
                    w["nn:"+k] += 2
    # Add exceptional incoming balance; cancel exceptional-to-exceptional
    # inflow with nonnegativity, leaving ordinary-to-ordinary flow to remove.
    for t in E:
        w["in:"+t.key] += 2
        for s in E:
            w["nn:"+edge(s, t)] += 2
    for t in O:
        if t.residue % 3 == 2:
            for s in O:
                w["zero:"+edge(s, t)] -= 2
        else:
            # 3-free forces x_t=0, hence A_t=0, hence total inflow is zero.
            w["in:"+t.key] += 2
            w["mass:"+t.key] -= 2
            w["ordinary3:"+t.key] -= 4
            for s in E:
                w["nn:"+edge(s, t)] += 2
    # Add 3*(A_exceptional - sum b_t*x_t) and ordinary exponent
    # identities; the Euler lower bound b_t>=1 needs a correction
    # for refined Euler classes with minimum >1. Likewise for Q tails.
    # For minima above 1/4, add back their extra nonnegative count mass.
    for t in E:
        w["mass:"+t.key] += 3
        base = 1 if t.special else 4
        if t.exponent_min > base:
            w["nn:"+x(t)] += 3*(t.exponent_min-base)
    for t in O:
        w["mass:"+t.key] += 5
    return w


def toy_multipliers(model):
    """Derive 5*Omega - 12*omega >= -9 from individual affine typed rows."""
    if model.normalization != "affine":
        raise ValueError("toy affine certificate needs affine normalization")
    w = _toy_core_multipliers(model)
    w["euler_count"] -= 9
    return {k: v for k, v in w.items() if v}


def toy_ratio_problem(min_omega, **kwargs):
    """Exact conditional ratio certificate for the 3-free toy model.

    The homogeneous core proves
    5*scaled_Omega - 12*scaled_omega + 9*scaled_Euler >= 0.
    Add nine times the Euler cap and twelve times the normalization,
    then divide by five. No optimizer or target premise is used.
    """
    if min_omega is None:
        raise ValueError("toy ratio certificate needs a positive min_omega")
    model = build_model(three_free=True, normalization="ratio",
                        min_omega=min_omega, **kwargs)
    w = _toy_core_multipliers(model)
    w["euler_cap"] += 9
    w["normalize"] += 12
    bound = Fraction(12, 5) - Fraction(9, 5*min_omega)
    return (model, model.ratio_objective(), bound,
            {k: Fraction(v, 5) for k, v in w.items() if v})


def toy_problem(**kwargs):
    """Return model, objective, bound, named multipliers for Draft 2's toy bound."""
    model = build_model(three_free=True, normalization="affine", **kwargs)
    return (model, model.affine_objective("12/5", scale=5), -9,
            toy_multipliers(model))
