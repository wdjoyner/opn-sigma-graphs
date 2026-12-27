"""Revised M7b.4 sieve. The original two-gap record remains reproducible."""
from fractions import Fraction
from math import prod

from . import restricted_h2_layers as trees

DIVISORS = (9, 11, 15, 17, 19, 21, 23, 25, 29, 31, 35, 37, 39, 41, 43, 47, 49, 53)
PIN = '82d27b23224d84f34c5c650b9e10a04af020d9283de13ecf59af144e897347df'
SIEVE_PREMISES = ('Euler form and exact odd valuation balance',)


def full_order(n, base, factors):
    """Given proven prime factors of n-1, certify order n-1 modulo n."""
    return (prod(factors) == n-1 and pow(base, n-1, n) == 1
            and all(pow(base, (n-1)//q, n) != 1 for q in set(factors)))


def proof43():
    """Check the prime certificates and every edge of the hand proof in §5."""
    b, q = 402546032623057, 380808546861411923
    factors = (2, 2, 2, 2, 3, 7, 167, 1811, 3961333)
    forced = (7, 19, 31, 67, 79, 127, 331, 431, 5419)
    if not (all(trees.prime(t) for t in factors + forced + (11, 43, 397, 5233))
            and full_order(b, 13, factors) and full_order(q, 2, (2, 11, 43, b))
            and 431*q == (3**43-1)//2
            and all(t % 4 == 3 for t in forced + (q,))):
        raise ValueError('invalid prime or index witness')
    edges = ((431, 7*67*397), (q, 7*19*79), (67, 49*31), (79, 49),
             (31, 331), (331, 5233), (19, 127), (127, 5419),
             (5419, 31), (397, 31), (5233, 31))
    if any(trees.phi(t) % m for t, m in edges):
        raise ValueError('invalid ordinary edge')
    return dict(bases=[13, 2], cofactor=str(q), intermediate=str(b))


def sieve_record():
    """Replay just the 18 retained trees, the direct 43 proof and gap 13."""
    proof = proof43()
    rows = {}
    for d in sorted((set(DIVISORS) - {43}) | {13}):
        labels = trees.LAYERS[d]
        if (not all(trees.prime(t) for t in labels)
                or ((3**d-1)//2) % prod(labels)):
            raise ValueError('invalid layer')
        rows[d] = trees.replay(labels)
        if d != 13 and rows[d]['live']:
            raise ValueError('unclosed divisor')
    if (sorted(rows[13]['live']) != [[0, 797161, []], [797161, 398581, []]]
            or trees.GAPS[13] != ((0, 797161), (797161, 398581))):
        raise ValueError('incomplete role split')
    gap = trees.gap(13, 800)
    small = sorted(map(int, gap['survivors']))
    upper = trees.envelope(small, 800, 80)
    if (gap['high'] != 797161 or gap['five']['live'] or gap['seeds'] != 137
            or small != [41, 383] or not upper['closed']):
        raise ValueError('unclosed gap')
    groups = [*rows.values(), gap, gap['five']]
    least = min(Fraction(g['least_lower']) for g in groups if g['least_lower'])
    return dict(excluded=list(DIVISORS), bounded=[13], proof43=proof,
                cap=80, limit=800, degree=trees.DEGREE, survivors=small,
                transcripts=[[d, row['transcript']] for d, row in rows.items()],
                gap13=gap['transcript'], five=gap['five']['transcript'],
                lower_margin=str(least-2), upper_margin=upper['margin'])


def verify_sieve(value, *, accepted_premises=()):
    """The standalone divisibility statements need no earlier exclusions."""
    try:
        return (set(SIEVE_PREMISES) <= set(accepted_premises)
                and trees.digest(value) == PIN
                and trees.canonical(value) == trees.canonical(sieve_record()))
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


def verify_bound(value, *, accepted_premises=()):
    """Add the reviewed exclusion of f < 8 to obtain f >= 58."""
    try:
        accepted = set(accepted_premises)
        return (trees.digest(trees.PREMISES) == '2ee05f87bd861b72fec26b68ca350e8aaebdc2ea70a1548e575e5916efbc446c'
                and set(trees.PREMISES) <= accepted
                and verify_sieve(value, accepted_premises=accepted)
                and [n for n in range(9, 59, 2)
                     if all(n % d for d in value['excluded'])] == [13]
                and value['bounded'] == [13] and value['cap'] >= 12)
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(trees.canonical(sieve_record()))
