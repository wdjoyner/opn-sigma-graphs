"""M7b.6. See notes/m7b-6-design-report.md for the analytic proof."""
from fractions import Fraction as F
from math import isqrt, prod

from . import restricted_h2_extended as ext
from .restricted_h2_case_c_euler97 import factors as factor_list

t = ext.t
LIMIT, CAP, STOP, SCALE = 1500, 50000, 10_000_000, 10**18
LAYERS = {
    163: (5227348213873, 8882811705390167),
    167: (58451, 88177),
    173: (347, 762239),
    179: (359, 100957),
    181: (90863, 890159),
    191: (383, 311713, 9593931911),
    193: (6563, 29723),
    197: (9851,),
    199: (1360648969,),
    211: (2111,),
}
ORDERS = {
    5227348213873: (10, (2, 2, 2, 2, 3, 3, 37, 163, 6019073)),
    8882811705390167: (5, (2, 163, 775939, 35116019)),
}
UNIFORM = (163, 167, 173, 179, 181, 191, 193)
OPEN = {197: [[0, 9851, []]],
        199: [[0, 349, [1360648969]], [0, 1360648969, []]],
        211: [[0, 2111, []]]}
PIN = 'ccb0c306b3b5cb88286598dde167342fcb5bc8fb71c5a9999eb62763d28ff854'


def finite_sieve(x, level, exceptions=2):
    """Integer upper bound on ordinary count through x, with at most k exceptions."""
    if (type(x) is not int or type(level) is not int or not 1 <= level <= x
            or type(exceptions) is not int or not 0 <= exceptions <= 2):
        raise ValueError('invalid sieve parameters')
    omit = (7, 13)[:exceptions]
    # For each squarefree index round g(d) down, retaining d=1.
    weights = [SCALE]*(level+1)
    for q in range(2, level+1):
        if not t.prime(q):
            continue
        rho = 3 if q % 3 == 1 and q not in omit else 1
        for d in range(q, level+1, q):
            weights[d] = 0 if d % (q*q) == 0 else weights[d]*rho//(q-rho)
    lower = sum(weights[1:])
    rough = (x+2*level**2)*SCALE//lower
    return dict(x=x, level=level, exceptions=exceptions, scaled_G=lower,
                rough=rough, total=rough+2*level)


def layers():
    if set(LAYERS) != set(UNIFORM) | set(OPEN):
        raise ValueError('incomplete coverage')
    for q, (g, factors) in ORDERS.items():
        if not all(map(t.prime, factors)) or not ext.prior.full_order(q, g, factors):
            raise ValueError('order certificate')
    rows = {}
    for d, labels in sorted(LAYERS.items()):
        rest, rem = divmod(3**d//2, prod(labels))
        if rem or any(q <= 3 or (q not in ORDERS and not t.prime(q)) for q in labels):
            raise ValueError('invalid input')
        row = t.replay(labels)
        if sorted(row['live']) != OPEN.get(d, []):
            raise ValueError('incomplete role list')
        rows[str(d)] = dict(row, labels=labels, unused=rest)
    return rows


def padding(allowed, stop, slots):
    """Sieve only above LIMIT. Never use a survivor as a proven divisor."""
    marked = bytearray(stop+1)

    def strike(start, step):
        marked[start::step] = b'\x01'*((stop-start)//step+1)

    for q in range(2, isqrt(stop)+1):
        if not marked[q]:
            strike(q*q, q)
    roots = []
    for q in range(7, LIMIT+1, 6):
        if q in allowed or not t.prime(q):
            continue
        u = next(i for i in range(1, q) if t.phi(i) % q == 0)
        roots.append((q, u, q-1-u))
        for a in (u, q-1-u):
            strike(LIMIT+1+(a-LIMIT-1) % q, q)
    values = []
    for s in range(LIMIT+1, stop+1, 2):
        if not marked[s]:
            values.append(s)
            if len(values) == slots:
                return roots, values
    raise ValueError('insufficient padding')


def upper(highs, small):
    allowed = {3, *highs, *small}
    eulers = [p for p in range(13, LIMIT+1, 4) if t.prime(p)
              and set(factor_list((p+1)//2)) <= allowed]
    if eulers != [17, 53, 1237] or min(highs) < 349:
        raise ValueError('exceptional floors')
    roots, values = padding(allowed.union(eulers), STOP, 3*CAP)
    # Round up after every multiplication, avoiding million-digit fractions.
    acc = SCALE
    for s in values:
        acc = (acc*s+s-2)//(s-1)
    L = t.nextprime(LIMIT)
    x, y = F(1, 4), F(1, 18)
    C, z = F(L+1, L)**2, F(L+1, L**2)
    tail = C/((1-x)*(1-y)) - C
    for d in range(1, 9):
        for i in range(d+1):
            tail -= max(0, C*x**i*y**(d-i)-z)
    bound = F(3, 2)*F(17, 16)*F(349, 348)*prod(map(t.I, small))*F(acc, SCALE)/(1-tail)
    if not 0 < tail < 1 or bound >= 2:
        raise ValueError('open envelope')
    return dict(eulers=eulers, roots=roots, count=len(values), last=values[-1],
                padding=t.digest(values), rounded=acc, tail=str(tail),
                bound=str(bound), margin=str(2-bound))


def record():
    rows = layers()
    highs = sorted({r for roles in ext.ROLES.values() for _, r in roles}
                   | {r for roles in OPEN.values() for _, r, _ in roles})
    five = {}
    free = {r for roles in ext.ROLES.values() for p, r in roles if not p}
    free.update(r for roles in OPEN.values() for p, r, _ in roles if not p)
    for r in sorted(free):
        if r % 5 == 1:
            labels, rest = t.witnesses(sum(r**i for i in range(5)))
            row = t.replay(labels, p=5, r=r)
            if row['live']:
                raise ValueError('Euler five unresolved')
            five[str(r)] = dict(row, labels=labels, unused=rest)
    scans = [ext.seeds(r, LIMIT) for r in highs]
    small = sorted({int(s) for scan in scans for s in scan['live']})
    least = min(F(z['least_lower']) for z in [*rows.values(), *five.values(), *scans]
                if z['least_lower'])
    return dict(uniform=UNIFORM, bounded=sorted(set(ext.ROLES) | set(OPEN)),
                orders={str(q): v for q, v in ORDERS.items()}, layers=rows,
                five=five, scans=scans, limit=LIMIT, cap=CAP, small=small,
                upper=upper(highs, small), lower_margin=str(least-2), scale=SCALE,
                finite=[finite_sieve(10**10, 10000, k) for k in range(3)])


def verify_sieve(value, previous, *, accepted_premises=()):
    """Includes the M7b.5 gap role restrictions."""
    try:
        return (t.digest(value) == PIN
                and ext.verify_sieve(previous, accepted_premises=accepted_premises)
                and t.canonical(value) == t.canonical(record()))
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


def verify_bound(value, previous, original, *, accepted_premises=()):
    try:
        accepted = set(accepted_premises)
        if not (verify_sieve(value, previous, accepted_premises=accepted)
                and ext.verify_bound(previous, original, accepted_premises=accepted)):
            return False
        excluded = [*original['excluded'], *previous['uniform'], *value['uniform']]
        return [n for n in range(163, 224, 2)
                if all(n % d for d in excluded)
                and (n-1 > value['cap'] or all(n % d for d in value['bounded']))] == [223]
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


if __name__ == '__main__':
    print(t.canonical(record()))
