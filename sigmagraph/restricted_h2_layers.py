"""M7b.4. Divisor sieve and bounded gaps. See notes/m7b-4-design-report.md."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod
import json

from .restricted_h2_case_c_euler97 import I, digest, nextprime, phi, prime
from .restricted_h2_case_c_unknown import PREMISES as PREVIOUS

PREMISES = PREVIOUS + ('M7b.3b.5d remaining six pairs excluded',)
# Selected prime divisors with multiplicity. Missing factors are harmless.
LAYERS = {
    9: (13, 757), 11: (23, 3851), 13: (797161,), 15: (11, 11, 13),
    17: (1871, 34511), 19: (1597, 363889), 21: (13, 1093),
    23: (47, 1001523179), 25: (11, 11, 8951, 391151),
    29: (59, 28537, 20381027), 31: (683, 102673, 4404047),
    35: (11, 11, 71, 1093), 37: (13097927, 17189128703),
    39: (13, 13, 313, 6553, 7333, 797161),
    41: (83, 2526913, 86950696619), 43: (431,),
    47: (1223, 21997, 5112661, 96656723), 49: (491, 1093, 4019, 8233),
    53: (107, 24169),
}
GAPS = {13: ((0, 797161), (797161, 398581)), 43: ((0, 431),)}
LIMIT, DEGREE, CAP = 800, 8, 80
RECORD_SHA256 = '062ace8e6ac2f12f4db98688d6567d04c2042eaab5dd4552212e9f63644678c8'
TRIAL = tuple(t for t in range(3, 20000, 2) if prime(t))


@lru_cache(None)
def witnesses(n):
    """Return proven prime factors and the unused cofactor of an odd input."""
    if type(n) is not int or n < 1 or n % 2 == 0:
        raise ValueError('positive odd input required')
    used = []
    for t in TRIAL:
        if t*t > n:
            break
        while n % t == 0:
            used.append(t)
            n //= t
    if 1 < n < 10**14 and prime(n):
        used.append(n)
        n = 1
    return tuple(used), n


def replay(labels, seed=None, p=0, r=0, *, factor_witnesses=None):
    """Incoming witnesses from 3 (or Phi_5(r) in a fixed p=5 trial).

    seed is an additional ordinary source, with NO fictitious incoming edge.
    Zero means unassigned. A live terminal is a necessary alternative only.
    """
    counts, live, events, unused, lower = Counter(), [], [], set(), []

    def expand(n):
        factors, rest = (factor_witnesses or witnesses)(n)
        if rest > 1:
            unused.add((n, rest))
        return Counter(factors)

    def visit(O, euler, high, inc, lo):
        def log(reason, q=0):
            counts[reason] += 1
            events.append((sorted(O), euler, high, sorted(inc.items()), str(lo), reason, q))

        if any(inc[t] > 2 for t in O):
            log('capacity')
            return
        if lo > 2:
            lower.append(lo)
            log('abundant')
            return
        pending = set(inc) - O - {3, euler, high}
        if not pending:
            live.append([euler, high, sorted(O)])
            log('open')
            return
        q = min(pending)
        log('split', q)
        # Include even the overfull ordinary child for explicit accounting.
        visit(O | {q}, euler, high, inc + expand(phi(q)), lo*I(q))
        if not euler and q % 4 == 1:
            visit(O, q, high, inc + expand((q+1)//2), lo*I(q, 1))
        if not high:
            visit(O, euler, q, inc, lo*I(q, 4))

    inc = Counter(labels)
    lo = I(3, 8)
    if seed:
        inc.update(expand(phi(seed)))
        lo *= I(seed)
    if p:
        inc.update(expand((p+1)//2))
        lo *= I(p, 1)
    if r:
        lo *= I(r, 4)
    visit({seed} if seed else set(), p, r, inc, lo)
    return dict(counts=dict(counts), live=live, transcript=digest(events),
                partial=sorted(unused), least_lower=str(min(lower)) if lower else None)


def envelope(small, limit, cap, extra=0):
    """Uniform over both gaps, after Euler 5 is excluded."""
    t = limit
    padding = []
    for _ in range(3*cap + extra):
        t = nextprime(t)
        padding.append(t)
    base = F(3, 2)*F(13, 12)*F(431, 430)*prod(I(q) for q in small)
    base *= prod(F(q, q-1) for q in padding)
    # Sorted eligible labels >= 13,431. A missing coordinate is padded.
    x, y = F(28, 100), F(5, 100)
    L = nextprime(limit)
    C, z = F(L+1, L)**2, F(L+1, L**2)
    tail = C/((1-x)*(1-y)) - C
    for d in range(1, DEGREE+1):
        for i in range(d+1):
            w = C*x**i*y**(d-i)
            tail -= w - min(z, w)
    bound = base/(1-tail) if tail < 1 else None
    return dict(padding=padding, base=str(base), tail=str(tail), upper=str(bound),
                margin=str(2-bound) if bound is not None else None,
                closed=bound is not None and bound < 2)


def gap(d, limit):
    trials = []
    for q in range(5, limit+1, 2):
        if prime(q):
            trials.append((q, replay(LAYERS[d], seed=q)))
    high = GAPS[d][0][1]
    value = sum(high**i for i in range(5))
    labels, rest = witnesses(value)
    five = replay(labels, p=5, r=high)
    bounds = [F(row['least_lower']) for _, row in trials if row['least_lower']]
    return dict(high=high, fifth=list(labels), unused=rest, five=five,
                seeds=len(trials), transcript=digest(trials),
                survivors={str(q): row['live'] for q, row in trials if row['live']},
                partial=sorted({pair for _, row in trials for pair in row['partial']}),
                counts=dict(sum((Counter(row['counts']) for _, row in trials), Counter())),
                least_lower=str(min(bounds)) if bounds else None)


def record(limit=LIMIT, cap=CAP, extra=0):
    if any(type(x) is not int for x in (limit, cap, extra)) or limit < 5 or cap < 8 or extra < 0:
        raise ValueError('invalid diagnostic parameters')
    layers = {}
    for d, labels in LAYERS.items():
        n = (3**d-1)//2
        if n % prod(labels) or not all(prime(q) for q in labels):
            raise ValueError('invalid layer witness')
        layers[str(d)] = dict(labels=list(labels), unused=n//prod(labels), **replay(labels))
    gaps = {str(d): gap(d, limit) for d in GAPS}
    small = sorted({int(q) for row in gaps.values() for q in row['survivors']})
    upper = envelope(small, limit, cap, extra)
    excluded = [int(d) for d, row in layers.items() if not row['live']]
    covered = []
    for d, expected in GAPS.items():
        roles = sorted({(p, r) for p, r, _ in layers[str(d)]['live']})
        if roles == list(expected) and not gaps[str(d)]['five']['live'] and upper['closed']:
            covered.append(d)
    residual = [f for f in range(8, 58, 2)
                if all((f+1) % d for d in excluded + (covered if f <= cap else []))]
    groups = [*layers.values(), *gaps.values(), *(g['five'] for g in gaps.values())]
    nearest = min(F(g['least_lower']) for g in groups if g['least_lower'])
    return dict(limit=limit, cap=cap, extra=extra, degree=DEGREE, layers=layers,
                premises=list(PREMISES), lower_margin=str(nearest-2),
                gaps=gaps, upper=upper, excluded=excluded, bounded=covered,
                residual=residual, conclusion=None if residual else 'H=2 implies v3(N)>=58')


def canonical(value):
    return json.dumps(value, sort_keys=True, indent=2, allow_nan=False)


def verify_record(value, *, accepted_premises=()):
    try:
        if ((LIMIT, DEGREE, CAP) != (800, 8, 80)
                or digest(PREMISES) != '2ee05f87bd861b72fec26b68ca350e8aaebdc2ea70a1548e575e5916efbc446c'
                or digest(LAYERS) != '9f8bda84f93b8c1b5767bc19475b1af5f9172344f08241084730b635c1c57c96'
                or digest(GAPS) != 'fef585978a9d888f28d9e9c698c668e3cfbf262a82e64eff0da4b8983535f175'
                or not set(PREMISES) <= set(accepted_premises)
                or digest(value) != RECORD_SHA256):
            return False
        expected = record()
        return (not expected['residual'] and expected['bounded'] == [13, 43]
                and canonical(value) == canonical(expected))
    except (TypeError, ValueError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(canonical(record()))
