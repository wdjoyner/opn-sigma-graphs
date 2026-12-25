"""M2: exact crossing products and conditional OPN checks.

All tests concern fixed integer inputs, not partial exponent assignments.
A failed OPN predicate excludes only that input. A passed local test does
not establish perfectness. Partial edge weights are lower bounds.
"""
from collections import Counter
from dataclasses import dataclass
from enum import Enum
from typing import Literal
from fractions import Fraction
from math import prod

from .arith import factor, local_sigma, spoof_sigma
from .layers import CyclotomicBlowup


@dataclass(frozen=True)
class CutResult:
    subset: frozenset[int]
    incoming_factors: tuple[tuple[int, int], ...]
    outgoing_factors: tuple[tuple[int, int], ...]
    complete: bool
    abundancy: Fraction
    defect_factor: Fraction | None
    recovered_abundancy: Fraction | None
    scope: Literal['extended', 'internal_odd']

    @property
    def exact(self) -> bool:
        """Whether both crossing products are exact (otherwise lower bounds)."""
        return self.complete

    @property
    def incoming(self) -> int:
        return prod(r**e for r, e in self.incoming_factors)

    @property
    def outgoing(self) -> int:
        return prod(r**e for r, e in self.outgoing_factors)


class Status(str, Enum):
    PASS = 'pass'
    FAIL = 'fail'
    UNRESOLVED = 'unresolved'
    NOT_APPLICABLE = 'not_applicable'


@dataclass(frozen=True)
class Check:
    name: str
    status: Status
    detail: str

    def __post_init__(self):
        object.__setattr__(self, 'status', Status(self.status))


def any_fail(checks) -> bool:
    return any(c.status == Status.FAIL for c in checks)


@dataclass(frozen=True)
class OPNCutResult:
    cut: CutResult
    euler_prime: int
    epsilon: int
    predicted_abundancy: Fraction | None
    equality: Check
    abundancy_bounds: Check
    ratio_bounds: Check

    @property
    def inequalities(self) -> Check:
        """Compatibility aggregate: fail if either bound fails."""
        checks = (self.abundancy_bounds, self.ratio_bounds)
        status = ('fail' if any_fail(checks) else 'unresolved'
                  if any(c.status == Status.UNRESOLVED for c in checks) else 'pass')
        return Check('cut_bounds', status, 'combined direct and crossing bounds')


def _support(b):
    return {p for p, a in b.a.items() if a > 0}


def _euler_prime(b):
    """Euler form is an input condition, NOT a proof of perfectness."""
    support = _support(b)
    odd = [p for p in support if b.a[p] % 2]
    if 2 in support or len(odd) != 1:
        return None
    p = odd[0]
    return p if p % 4 == b.a[p] % 4 == 1 else None


def _check(name, truth, detail):
    return Check(name, "pass" if truth else "fail", detail)


def _crossing(weights, subset):
    incoming, outgoing = Counter(), Counter()
    for (s, r), e in weights.items():
        if s not in subset and r in subset:
            incoming[r] += e
        elif s in subset and r not in subset:
            outgoing[r] += e
    return tuple(sorted(incoming.items())), tuple(sorted(outgoing.items()))


def _ratio(O, I, epsilon=0):
    exponents = Counter(dict(O))
    exponents.subtract(dict(I))
    exponents[2] += epsilon
    return Fraction(prod(r**e for r, e in exponents.items() if e > 0),
                    prod(r**(-e) for r, e in exponents.items() if e < 0))


def _local_abundancy(b, subset):
    return prod((Fraction(local_sigma(s, b.a[s]), s**b.a[s])
                 for s in subset), start=Fraction(1))


def extended_cut(b: CyclotomicBlowup, subset) -> CutResult:
    """Exact general cut identity with defect correction.

    A can contain boundary vertices. If incomplete, crossing products
    are known-factor lower bounds; defect and recovered ratio are unset.
    """
    A = frozenset(subset)
    if not A <= set(b.vertices):
        raise ValueError("cut includes an unknown vertex")
    W = b.condense(allow_partial=True)
    I, O = _crossing(W, A)
    h = _local_abundancy(b, A)
    if not b.complete:
        return CutResult(A, I, O, False, h, None, None, 'extended')
    D = prod((Fraction(r)**(
        sum(e for (s, t), e in W.items() if t == r) - b.a[r])
        for r in A), start=Fraction(1))
    return CutResult(A, I, O, True, h, D, D * _ratio(O, I), 'extended')


def opn_cut(b: CyclotomicBlowup, subset) -> OPNCutResult:
    """Test the necessary OPN cut formula and strict inequalities.

    Requires Euler form and a nonempty proper subset of the support;
    invalid cut requests raise ValueError. Use opn_balance for the
    Euler-form rejection predicate.
    Uses internal odd-prime edges, not the extended crossing products.
    Unknown factors cannot be assumed to contribute zero.
    """
    p = _euler_prime(b)
    if p is None:
        raise ValueError("OPN cut requires Euler-form input")
    A = frozenset(subset)
    S = _support(b)
    if not A or not A < S:
        raise ValueError("OPN cut must be a nonempty proper support subset")
    W = b.condense(extended=False, odd_only=True, allow_partial=True)
    I, O = _crossing(W, A)
    h = _local_abundancy(b, A)
    eps = int(p in A)
    cut = CutResult(A, I, O, b.complete, h, None, None, 'internal_odd')
    ratio = _ratio(O, I, eps) if b.complete else None
    eq = (Check("cut_equality", "unresolved", "incomplete factorization")
          if ratio is None else
          _check("cut_equality", h == ratio, "h(M) = 2**epsilon O/I"))
    direct = _check("abundancy_bounds", 1 < h < 2, "1 < h(M) < 2")
    bounds = (Check("ratio_bounds", "unresolved", "incomplete crossing products")
              if ratio is None else
              _check("ratio_bounds", 1 < ratio < 2, "1 < 2**epsilon O/I < 2"))
    return OPNCutResult(cut, p, eps, ratio, eq, direct, bounds)


def valuation_balance(b: CyclotomicBlowup, k: int = 2) -> tuple[Check, ...]:
    """General extended k-perfect valuation test, including primes of k.

    A pass for every prime is equivalent to k-perfectness on a complete
    graph. On incomplete graphs a known excess still proves failure.
    """
    if type(k) is not int or k < 2:
        raise ValueError("k must be an integer >= 2")
    fk = factor(k)
    W = b.condense(allow_partial=True)
    checks = []
    for r in sorted(set(b.vertices) | set(fk)):
        demand = b.a.get(r, 0) + fk.get(r, 0)
        known = sum(e for (s, t), e in W.items() if t == r)
        status = ("fail" if known > demand or (b.complete and known != demand)
                  else "pass" if b.complete else "unresolved")
        checks.append(Check(f"incoming_{r}", status,
                            f"known incoming={known}; demand={demand}"))
    return tuple(checks)


def opn_balance(b: CyclotomicBlowup) -> tuple[Check, ...]:
    """Euler form, odd closure, and exact incoming capacity checks (L1).

    Known oversupply or a known odd boundary prime is a contradiction
    even for partial inputs. An apparent deficit is not.
    """
    if _euler_prime(b) is None:
        return (Check("euler_form", "fail", "not Euler form"),)
    boundary = sorted(r for r in b.boundary() if r != 2)
    checks = [Check("euler_form", "pass", "Euler form only")]
    checks.append(Check("odd_closure",
                        "fail" if boundary else "pass" if b.complete else "unresolved",
                        f"known odd boundary primes: {boundary}"))
    checks.extend(valuation_balance(b, 2))
    return tuple(checks)


def opn_capacity(b: CyclotomicBlowup) -> tuple[Check, ...]:
    """Companion Draft 2 modulo-3 and ordinary-prime capacity predicates.

    Count all valuations, not merely distinct target primes. These are
    necessary conditions under the OPN assumption, not general identities.
    """
    p = _euler_prime(b)
    if p is None:
        return (Check("euler_form", "fail", "not Euler form"),)
    S = _support(b)
    T = {s for s in S if s == p or b.a[s] >= 4}
    ordinary = S - T
    B = {r for r in S if r % 3 == 2}
    U = {s for s in ordinary if s % 3 == 1}
    W = b.condense(extended=False, odd_only=True, allow_partial=True)
    demand = sum(b.a[r] for r in B)
    known = sum(e for (s, r), e in W.items() if s in T and r in B)
    status = ("fail" if known > demand or (b.complete and known != demand)
              else "pass" if b.complete else "unresolved")
    checks = [Check("mod3_capacity", status,
                    f"known exceptional supply={known}; demand={demand}"),
              _check("ordinary_3_capacity", len(U) <= b.a.get(3, 0),
                     f"ordinary sources 1 mod 3={len(U)}; capacity={b.a.get(3, 0)}")]
    if 3 not in S:
        A = sum(b.a[s] for s in T)
        X = len(ordinary)
        checks.append(_check("toy_capacity", A >= X, f"A={A}; X={X}"))
    else:
        checks.append(Check("toy_capacity", "not_applicable", "3 divides n"))
    return tuple(checks)


def opn_layer_capacity(b: CyclotomicBlowup) -> tuple[Check, ...]:
    """Primitive-divisor obligations from companion Draft 2, Section 2.

    Zsigmondy's exceptions do not occur for Euler-form inputs. Each layer
    must have an odd primitive target in the support. Unknown cofactors
    leave the obligation unresolved unless a known internal target suffices.
    On complete layers this adds no exclusion beyond odd closure; it records
    obligations individually for later typed/Hall bookkeeping.
    """
    if _euler_prime(b) is None:
        return (Check("euler_form", "not_applicable", "not Euler form"),)
    S = _support(b)
    checks = []
    for layer in b.layers:
        targets = [c.target for c in layer.contributions
                   if c.primitive and c.target in S]
        status = "pass" if targets else "fail" if layer.complete else "unresolved"
        checks.append(Check(f"primitive_{layer.source}_{layer.level}", status,
                            f"known internal primitive targets: {targets}"))
    return tuple(checks)


def formal_abundancy(factorization) -> Fraction:
    """Formal spoof ratio; no primality claim and no valuation graph.

    Works for integer bases >= 2 with positive integer exponents.
    Bases need not be coprime; this is only a formal product, not the
    divisor sum of the represented integer.
    This is deliberately separate from the genuine graph API.
    """
    if not factorization or any(type(s) is not int or s < 2 or
                                type(a) is not int or a < 1
                                for s, a in factorization.items()):
        raise ValueError("positive integer bases and exponents required")
    return Fraction(spoof_sigma(factorization),
                    prod(s**a for s, a in factorization.items()))
