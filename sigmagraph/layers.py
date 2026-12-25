"""Cyclotomic subdivision of the extended sigma graph (milestone M1)."""
from dataclasses import dataclass
from math import prod
from collections import Counter

from sympy import factorint, isprime

from .arith import factor, cyclotomic_layers, local_sigma, order


@dataclass(frozen=True)
class Contribution:
    source: int
    exponent: int
    level: int
    target: int
    valuation: int
    primitive: bool


@dataclass(frozen=True)
class Layer:
    source: int
    exponent: int
    level: int
    value: int
    contributions: tuple[Contribution, ...]
    cofactor: int

    @property
    def complete(self):
        return self.cofactor == 1

    @property
    def vertex(self):
        return (self.source, self.level)


class CyclotomicBlowup:
    """General integer blow-up; limit optionally bounds layer factorint.

    Source factorization is always unrestricted. Composite residuals are
    recorded as integers, never as prime vertices. Incomplete graphs contain
    only verified prime contributions (conditional on SymPy primality).
    isprime is deterministic below 2**64 and uses a BPSW probable-prime
    test above that threshold. Instances represent fixed factorizations;
    do not mutate their graph data after construction.
    """

    def __init__(self, n: int, *, limit: int | None = None):
        if isinstance(n, bool) or not isinstance(n, int) or n < 2:
            raise ValueError("n must be an integer > 1")
        if limit is not None and (type(limit) is not int or limit < 2):
            raise ValueError("limit must be an integer >= 2")
        self.n = n
        self.limit = limit
        self._condensed = {}
        self.a = factor(n)
        if any(not isprime(p) for p in self.a) or prod(
            p**a for p, a in self.a.items()
        ) != n:
            raise ValueError("source factorization incomplete")
        layers = []
        primes = set(self.a)
        for s, a in sorted(self.a.items()):
            values = cyclotomic_layers(s, a)
            if prod(values.values()) != local_sigma(s, a):
                raise ArithmeticError("cyclotomic product mismatch")
            for d, value in sorted(values.items()):
                candidates = factorint(value, limit=limit)
                remainder = value
                contributions = []
                for r in sorted(int(q) for q in candidates if isprime(q)):
                    e = 0
                    while remainder % r == 0:
                        remainder //= r
                        e += 1
                    if e:
                        contributions.append(Contribution(
                            s, a, d, r, e, order(s, r) == d))
                        primes.add(r)
                layers.append(Layer(s, a, d, value,
                                    tuple(contributions), remainder))
        self.layers = tuple(layers)
        self.vertices = sorted(primes)
        self.a = {p: self.a.get(p, 0) for p in self.vertices}

    @property
    def complete(self):
        return all(layer.complete for layer in self.layers)

    def boundary(self):
        return [p for p in self.vertices if self.a[p] == 0]

    def prime_vertices(self, *, extended=True, odd_only=False):
        return [p for p in self.vertices
                if (extended or self.a[p]) and (not odd_only or p != 2)]

    def edges(self, *, extended=True, odd_only=False):
        """Explicit weighted subdivision edges, including empty projected layers."""
        selected = set(self.prime_vertices(extended=extended, odd_only=odd_only))
        result = []
        for layer in self.layers:
            if layer.source in selected:
                result.append((layer.source, layer.vertex, 1))
                result.extend((layer.vertex, c.target, c.valuation)
                              for c in layer.contributions if c.target in selected)
        return result

    def condense(self, *, extended=True, odd_only=False, allow_partial=False):
        """Return prime-pair weights by multiplying and summing two-step paths.

        Refuse incomplete factorizations unless explicitly requesting a
        lower-bound graph. This also applies to projections.
        """
        if not self.complete and not allow_partial:
            raise ValueError("unresolved layer cofactors")
        key = (extended, odd_only)
        if key in self._condensed:
            return dict(self._condensed[key])
        first = {}
        second = []
        for u, v, weight in self.edges(extended=extended, odd_only=odd_only):
            if isinstance(u, int):
                first[v] = (u, weight)
            else:
                second.append((u, v, weight))
        result = Counter()
        for u, r, weight in second:
            s, unit = first[u]
            result[s, r] += unit * weight
        self._condensed[key] = dict(result)
        return dict(result)
