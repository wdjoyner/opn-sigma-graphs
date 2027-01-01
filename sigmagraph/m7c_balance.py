"""M7c.4: the balance modulo 3 and checks for the sharpened M7c.2 bounds.

Standard library only. The proofs are in notes/m7c-4-balance.md. This module
checks the local congruences on a finite range and records small tables.
"""
from fractions import Fraction
from math import isqrt
import json


def free3(n):
    """The part of n prime to 3, reduced modulo 3."""
    if n <= 0:
        raise ValueError("positive integer required")
    while n % 3 == 0:
        n //= 3
    return n % 3


def sigma(q, b):
    return (q**(b+1)-1)//(q-1)


def local(q, b):
    """Predicted value of free3(sigma(q^b)) for a prime q other than 3."""
    if q % 3 == 1:
        return free3(b+1)
    if b % 2 == 0:
        return 1
    return free3(q+1)*free3((b+1)//2) % 3


def balanced(components):
    """Necessary condition for 3^f * prod q^b to be perfect (f >= 1).

    components lists (q, b) for the primes other than 3. The factor
    sigma(3^f) is 1 modulo 3 and drops out.
    """
    left, right = 1, 2
    for q, b in components:
        if q % 3 == 0:
            raise ValueError("list the primes other than 3")
        left = left*local(q, b) % 3
        right = right*pow(q, b, 3) % 3
    return left == right


def primes(limit):
    flags = bytearray([1])*(limit+1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = bytes(len(range(p*p, limit+1, p)))
    return [p for p in range(limit+1) if flags[p]]


def check_local(limit=400, top=40):
    count = 0
    for q in primes(limit):
        if q in (2, 3):
            continue
        for b in range(1, top+1):
            if free3(sigma(q, b)) != local(q, b):
                raise ArithmeticError((q, b))
            count += 1
        if q % 3 == 1 and (sigma(q, 2)//3) % 3 != 1:
            raise ArithmeticError(q)
        if q % 3 == 2 and sigma(q, 2) % 3 != 1:
            raise ArithmeticError(q)
    return count


def coincidences(limit=20000):
    """Solutions of x^2+x+1 = c(y^4+y^3+y^2+y+1), c = 1 or 3, 2 <= y < limit."""
    out = []
    for y in range(2, limit):
        value = y**4+y**3+y*y+y+1
        for c in (1, 3):
            d = 4*c*value-3
            s = isqrt(d)
            if s*s == d:
                out.append([c, (s-1)//2, y])
    return out


def units_m7c2(n):
    """Lower bound for e from n missing units, as in M7c.2 section 3."""
    j, t = divmod(n, 4)
    return 2*j*j+j+j*t+(min(t, 2)+1)//2+max(0, t-2)


def units_sharp(n):
    """The same with F(q) = E^a excluded for a >= 2 (Nagell, Ljunggren)."""
    if n <= 2:
        return (n+1)//2
    j, t = divmod(n-2, 2)
    return 1+j*(j+1)+t*(j+1)


def cheapest(n, slots):
    total = sum(sorted(slots)[:n])
    return -(-total.numerator//total.denominator)


def record():
    half = [Fraction(2*i+1, 2) for i in range(60) for _ in range(2)]
    whole = [Fraction(i) for i in range(1, 60) for _ in range(2)]
    for n in range(80):
        if units_m7c2(n) != cheapest(n, half+whole):
            raise ArithmeticError(("m7c2", n))
        if units_sharp(n) != cheapest(n, half[:2]+whole):
            raise ArithmeticError(("sharp", n))
        if n and 4*units_sharp(n) < (n-1)**2:
            raise ArithmeticError(("quarter", n))
    h = (Fraction(3, 2)*Fraction(13, 12)*Fraction(11, 10)*Fraction(23, 22)
         * Fraction(61, 60)*Fraction(47, 46))/(1-Fraction(8, 1260))
    if h != Fraction(782691, 400640) or h >= 2:
        raise ArithmeticError("m7c3 constant")
    return {
        "local_checks": check_local(),
        "coincidences": coincidences(),
        "euler_exponents_h1": [e for e in range(1, 100, 4) if free3(e+1) == 2],
        "units": [[n, units_m7c2(n), units_sharp(n)] for n in (2, 4, 8, 16, 32, 64)],
        "m7c3_bound": "782691/400640",
        "scope": "necessary conditions only",
    }


if __name__ == "__main__":
    print(json.dumps(record(), indent=2, sort_keys=True))
