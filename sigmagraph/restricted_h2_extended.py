"""M7b.5. Extended divisor sieve. See notes/m7b-5-design-report.md."""
from collections import Counter
from fractions import Fraction
from math import prod

from . import restricted_h2_layers as t
from . import restricted_h2_sieve as prior

LAYERS = {
    59: (14425532687, 489769993189671059),
    61: (603901, 105293313660391861035901),
    65: (11, 11, 131),
    67: (221101, 441019876741, 475384700124973),
    71: (3754733257489862401973357979128773,),
    73: (11243, 20149),
    79: (432853009, 392038110671),
    83: (167, 12119),
    89: (179, 1611479891519807),
    91: (1093, 797161, 4011586307),
    97: (76631, 2549755542947),
    101: (33034273, 465092326319, 50316775668019759306202964023),
    103: (6957596529882152968992225251835887181478451547013,),
    107: (50077, 229837, 48965028505045123993421250406516036571557),
    109: (1091, 3499901929, 239789806103),
    113: (227, 1583),
    127: (5843, 681229),
    131: (263, 605199588591144003100881306574406851660288427740394885828171),
    137: (4933, 217629707),
    139: (1669, 5430731),
    149: (7451, 177941761),
    151: (1511, 64745079361),
    157: (9421, 3381925092493, 9891109125337566719),
}
ORDERS = {
    14425532687: (5, (2, 53, 59, 67, 173, 199)),
    64745079361: (53, (2, 2, 2, 2, 2, 2, 3, 5, 13, 17, 43, 47, 151)),
    99810171997: (2, (2, 2, 3, 17, 257, 1903757)),
    239789806103: (10, (2, 7, 11, 109, 2897, 4931)),
    374857981681: (11, (2, 2, 2, 2, 3, 5, 7, 13, 17163827)),
    392038110671: (7, (2, 5, 79, 496250773)),
    441019876741: (2, (2, 2, 3, 5, 19, 67, 5774023)),
    465092326319: (11, (2, 101, 2741, 839999)),
    759432757177: (5, (2, 2, 2, 3, 3, 17, 620451599)),
    1709590933147: (3, (2, 3, 17, 577, 29047999)),
    2549755542947: (2, (2, 97, 179, 1823, 40277)),
    3381925092493: (5, (2, 2, 3, 157, 1795077013)),
    6060153604699: (3, (2, 3, 3, 31, 1021, 10637111)),
    12183990097481: (3, (2, 2, 2, 5, 593291, 513407)),
    46856955592849: (7, (2, 2, 2, 2, 3, 172321, 5664931)),
    363754408557601: (7, (2, 2, 2, 2, 2, 3, 3, 5, 5, 101, 3407, 146819)),
    419460012167869: (2, (2, 2, 3, 3, 7, 859, 5081, 381371)),
    475384700124973: (2, (2, 2, 3, 3, 11, 31, 67, 271, 2132771)),
    1611479891519807: (7, (2, 7, 7, 11, 89, 58937, 284989)),
    489769993189671059: (2, (2, 59, 181, 3847, 5960866633)),
    9891109125337566719: (13, (2, 157, 10697339, 2944690033)),
    105293313660391861035901: (10, (2, 2, 3, 5, 5, 11, 29, 43, 61, 419460012167869)),
    216310872001284272416081: (13, (2, 2, 2, 2, 3, 5, 1937884693, 465092326319)),
    49689406026576989858275933: (2, (2, 2, 3, 3253, 104474177, 12183990097481)),
    34682011009098277150968228817: (5, (2, 2, 2, 2, 3, 14551, 65239, 125597, 6060153604699)),
    50316775668019759306202964023: (7, (2, 7, 101, 46856955592849, 759432757177)),
    9224937607646071321168643513317: (6, (2, 2, 3, 3, 3, 3, 3, 191, 49689406026576989858275933)),
    3754733257489862401973357979128773: (5, (2, 2, 3, 11, 11, 61, 71, 547, 1093, 2664097031, 374857981681)),
    155704439501396213501172421141167692753: (3, (2, 2, 2, 2, 37, 857, 8849, 34682011009098277150968228817)),
    2179862153019546989016413895976347698543: (7, (2, 7, 155704439501396213501172421141167692753)),
    48965028505045123993421250406516036571557: (2, (2, 2, 3, 3, 11, 107, 125269, 9224937607646071321168643513317)),
    6957596529882152968992225251835887181478451547013: (2, (2, 2, 3, 7, 13, 103, 307, 613, 1021, 1871, 34511, 12853, 30091, 129159847, 99810171997)),
    605199588591144003100881306574406851660288427740394885828171: (2, (2, 5, 53, 131, 2339, 1709590933147, 2179862153019546989016413895976347698543)),
}
EXTRA = {
    t.phi(33034273): (363754408557601,),
    t.phi(465092326319): (216310872001284272416081,),
    t.phi((3**103-1)//2): (33703,),
}
UNIFORM = (59, 61, 65, 67, 73, 79, 83, 89, 91, 97, 101, 107, 109,
           113, 127, 131, 137, 139, 149, 151, 157)
M71, M103 = (3**71-1)//2, (3**103-1)//2
ROLES = {13: ((0, 797161), (797161, 398581)),
         71: ((0, M71),), 103: ((0, M103), (M103, 619))}
LIMIT, CAP = 1500, 160
PIN = '0e330fd148a60cc064840c237be58bbcdb96caba5dd75e3486263893a674b2ca'


def check_primes():
    proven = set()

    def known(q):
        return type(q) is int and (q in proven or (2 <= q < 10**10 and t.prime(q)))

    for q, (g, factors) in sorted(ORDERS.items()):
        if (type(q) is not int or q < 10**10 or not all(map(known, factors))
                or not prior.full_order(q, g, factors)):
            raise ValueError('invalid recursive order certificate')
        proven.add(q)
    for labels in [*LAYERS.values(), *EXTRA.values()]:
        if not all(known(q) and q > 3 for q in labels):
            raise ValueError('uncertified label')


def supplemented(n):
    used, rest = t.witnesses(n)
    extra = EXTRA.get(n, ())
    quotient, remainder = divmod(rest, prod(extra))
    if remainder:
        raise ValueError('supplement does not divide unused cofactor')
    return used + extra, quotient


def layers():
    check_primes()
    if set(LAYERS) != set(UNIFORM) | {71, 103}:
        raise ValueError('layer coverage')
    rows = {}
    for d, labels in sorted({13: (797161,), **LAYERS}.items()):
        rest, rem = divmod((3**d-1)//2, prod(labels))
        if rem:
            raise ValueError('invalid layer')
        row = t.replay(labels, factor_witnesses=supplemented)
        if sorted(row['live']) != sorted([p, r, []] for p, r in ROLES.get(d, ())):
            raise ValueError('unexpected residual roles')
        rows[str(d)] = dict(row, labels=labels, unused=rest)
    return rows


def seeds(r, limit):
    # Relax the assignment by freeing p and forgetting every input from 3.
    trials = [(s, t.replay((), seed=s, r=r)) for s in range(5, limit+1, 2)
              if s != r and t.prime(s)]
    bounds = [Fraction(z['least_lower']) for _, z in trials if z['least_lower']]
    return dict(high=r, trials=len(trials), transcript=t.digest(trials),
                live={str(s): z['live'] for s, z in trials if z['live']},
                counts=dict(sum((Counter(z['counts']) for _, z in trials), Counter())),
                partial=sorted({pair for _, z in trials for pair in z['partial']}),
                least_lower=str(min(bounds)) if bounds else None)


def record():
    rows = layers()
    fifth = sum(797161**i for i in range(5))
    factors, rest = t.witnesses(fifth)
    five = dict(t.replay(factors, p=5, r=797161), labels=factors, unused=rest)
    highs = sorted({r for roles in ROLES.values() for _, r in roles})
    if (five['live'] or min(highs) < 431 or
            any((p and p < 13) or (not p and r != 797161 and r % 5 == 1)
                for roles in ROLES.values() for p, r in roles)):
        raise ValueError('exceptional minima')
    scans = [seeds(r, LIMIT) for r in highs]
    small = sorted({int(s) for scan in scans for s in scan['live']})
    upper = t.envelope(small, LIMIT, CAP)
    if small != [41, 383, 839, 1093, 1097, 1217, 1483] or not upper['closed']:
        raise ValueError('unclosed gap')
    least = min(Fraction(z['least_lower']) for z in [*rows.values(), five, *scans]
                if z['least_lower'])
    return dict(uniform=UNIFORM, roles={str(d): roles for d, roles in ROLES.items()},
                orders={str(q): v for q, v in ORDERS.items()},
                supplements={str(n): v for n, v in EXTRA.items()},
                limit=LIMIT, cap=CAP, degree=t.DEGREE, layers=rows, five=five,
                scans=scans, small=small, upper=upper, lower_margin=str(least-2))


def verify_sieve(value, *, accepted_premises=()):
    try:
        return (prior.SIEVE_PREMISES == ('Euler form and exact odd valuation balance',)
                and set(prior.SIEVE_PREMISES) <= set(accepted_premises)
                and t.digest(value) == PIN and t.canonical(value) == t.canonical(record()))
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


def verify_bound(value, previous, *, accepted_premises=()):
    try:
        accepted = set(accepted_premises)
        if not (prior.verify_bound(previous, accepted_premises=accepted)
                and verify_sieve(value, accepted_premises=accepted)):
            return False
        return (value['cap'] == 160 and
                [n for n in range(59, 164, 2)
                 if all(n % d for d in list(previous['excluded']) + list(value['uniform']))
                 and (n > 161 or all(n % int(d) for d in value['roles']))] == [163])
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(t.canonical(record()))
