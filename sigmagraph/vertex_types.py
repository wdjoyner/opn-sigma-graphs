"""Finite, exhaustive type partitions of hypothetical OPN support.

Intervals are half-open.  Exponent progressions have step 2 (ordinary
and other nonspecial types) or 4 (Euler types).  No primality claim is
made about a label merely because it matches a type.
"""
from dataclasses import dataclass
from math import gcd, isqrt


@dataclass(frozen=True)
class VertexType:
    key: str
    special: bool
    exponent_min: int
    exponent_max: int | None
    modulus: int
    residue: int
    prime_min: int
    prime_stop: int | None

    def __post_init__(self):
        if not isinstance(self.key, str) or not self.key or ":" in self.key:
            raise ValueError("type key must be nonempty and contain no colon")
        if type(self.special) is not bool:
            raise TypeError("special must be bool")
        if (type(self.exponent_min) is not int or self.exponent_min < 1
                or self.exponent_min % self.step != (1 if self.special else 0)):
            raise ValueError("invalid Euler or nonspecial exponent progression")
        if self.exponent_max is not None and (
                type(self.exponent_max) is not int or
                self.exponent_max != self.exponent_min):
            raise ValueError("only fixed exponents and unbounded progressions are supported")
        if type(self.modulus) is not int or self.modulus < 12 or self.modulus % 12:
            raise ValueError("modulus must be a positive multiple of 12")
        if (type(self.residue) is not int or not 0 <= self.residue < self.modulus
                or self.residue % 2 == 0 or
                (self.special and self.residue % 4 != 1)):
            raise ValueError("invalid prime residue for type")
        if type(self.prime_min) is not int or self.prime_min < 3:
            raise ValueError("prime interval must begin at an integer >= 3")
        if self.prime_stop is not None and (
                type(self.prime_stop) is not int or self.prime_stop <= self.prime_min):
            raise ValueError("exclusive prime stop must exceed prime minimum")

    @property
    def step(self):
        return 4 if self.special else 2

    @property
    def ordinary(self):
        return not self.special and self.exponent_max == self.exponent_min == 2

    @property
    def singleton(self):
        # A sufficient, not necessary, test for a single possible label.
        return self.prime_min if self.prime_stop == self.prime_min + 1 else None

    def admits_label(self, p):
        return (p >= self.prime_min and
                (self.prime_stop is None or p < self.prime_stop) and
                p % self.modulus == self.residue)

    def matches(self, p, a, special):
        return (special == self.special and self.admits_label(p) and
                a >= self.exponent_min and
                (self.exponent_max is None or a <= self.exponent_max) and
                (a - self.exponent_min) % self.step == 0)

    @staticmethod
    def _validate_level(d):
        if type(d) is not int or d < 2:
            raise ValueError("cyclotomic level must be an integer >= 2")

    def level_possible(self, d):
        self._validate_level(d)
        if self.exponent_max is not None:
            return (self.exponent_min + 1) % d == 0
        return (self.exponent_min + 1) % gcd(self.step, d) == 0

    def level_required(self, d):
        self._validate_level(d)
        return ((self.exponent_min + 1) % d == 0 and
                (self.exponent_max is not None or self.step % d == 0))

    def fixed_levels(self):
        if self.exponent_max is None:
            return None
        n = self.exponent_min + 1
        ds = {n}
        for d in range(2, isqrt(n) + 1):
            if n % d == 0:
                ds.update((d, n // d))
        return frozenset(ds)


def partition(*, three_free=False, modulus=12, nonspecial_fixed=2,
              special_fixed=0, prime_cuts=()):
    """Generate a partition of Euler-form prime/exponent pairs.

    The modulus is a positive multiple of 12. Split 3 off as its own
    prime class (unless excluded by hypothesis). Fixed exponent prefixes
    are followed by an unbounded progression. Prime cuts split [5,infty);
    their final interval is never omitted. Empty classes are harmless.
    """
    if type(three_free) is not bool:
        raise TypeError("three_free must be bool")
    if type(modulus) is not int or modulus < 12 or modulus % 12:
        raise ValueError("modulus must be a positive multiple of 12")
    if (type(nonspecial_fixed) is not int or nonspecial_fixed < 2 or
            nonspecial_fixed % 2):
        raise ValueError("nonspecial_fixed must be positive even, at least 2")
    if (type(special_fixed) is not int or special_fixed < 0 or
            (special_fixed and special_fixed % 4 != 1)):
        raise ValueError("special_fixed must be 0 or positive 1 mod 4")
    cuts = tuple(prime_cuts)
    if any(type(c) is not int or c <= 5 for c in cuts) or tuple(sorted(set(cuts))) != cuts:
        raise ValueError("prime cuts must be strictly increasing integers > 5")
    intervals = tuple(zip((5,) + cuts, cuts + (None,)))
    result = []
    for special in (False, True):
        start, step, end = (1, 4, special_fixed) if special else (2, 2, nonspecial_fixed)
        fixed = tuple(range(start, end + 1, step))
        classes = [(a, a) for a in fixed] + [(fixed[-1] + step if fixed else start, None)]
        # For refined moduli, primes dividing the modulus need not be units.
        # Only exclude residues divisible by 2 or 3, since all other primes
        # can be retained without any need to factor the modulus.
        prime_classes = [(lo, hi, r) for lo, hi in intervals
                         for r in range(modulus) if gcd(r, 6) == 1
                         and (not special or r % 4 == 1)
                         and (hi is None or lo + (r-lo) % modulus < hi)]
        if not special and not three_free:
            prime_classes.insert(0, (3, 4, 3 % modulus))
        for a, b in classes:
            for lo, hi, r in prime_classes:
                key = f"{'E' if special else 'Q'}{a}{'+' if b is None else ''}_r{r}_p{lo}"
                result.append(VertexType(key, special, a, b, modulus, r, lo, hi))
    return tuple(result)


def classify(types, p, a, special):
    """Locate an already supplied prime/exponent pair; not a primality test."""
    if type(p) is not int or type(a) is not int or type(special) is not bool:
        raise TypeError("expected integer prime/exponent and boolean Euler flag")
    found = [t for t in types if t.matches(p, a, special)]
    if len(found) != 1:
        raise ValueError("pair outside partition or overlapping types")
    return found[0]


def edge_exclusion_reason(s, t):
    """Return a universal justification, or None (not a proof of possibility)."""
    if s.special and t.special:
        return "Euler uniqueness and absence of prime loops"
    if s.singleton is not None and s.singleton == t.singleton:
        return "same singleton prime; sigma(p^a) is 1 modulo p"
    if s.ordinary and t.residue % 3 == 2:
        return "Phi_3(q) has prime divisors 3 or 1 modulo 3"
    return None


def require_edge_exclusion(s, t):
    reason = edge_exclusion_reason(s, t)
    if reason is None:
        raise ValueError("no implemented universal proof of edge exclusion")
    return reason


def primitive_exclusion(s, d, t):
    if not s.level_possible(d):
        return "level cannot divide any source exponent plus one"
    if ((t.residue - 1) % gcd(d, t.modulus) or
            (t.prime_stop is not None and t.prime_stop <= d + 1) or
            (t.singleton is not None and (t.singleton - 1) % d)):
        return "primitive order d must divide target prime minus one"
    return None


def nonprimitive_exclusion(s, d, t):
    if not s.level_possible(d):
        return "level cannot divide any source exponent plus one"
    # Only implement the elementary level-3 exclusion and exact singleton
    # exclusions implied by the cyclotomic prime-divisor criterion.
    if (d == 3 and not t.admits_label(3)) or t.prime_min > d or (
            t.singleton is not None and d % t.singleton):
        return "nonprimitive prime divisor of Phi_d must divide d"
    return None
