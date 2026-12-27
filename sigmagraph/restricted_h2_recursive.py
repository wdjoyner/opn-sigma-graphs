"""Recursive ordinary exclusions and common exceptional roles (M7b.7)."""

from collections import Counter
from fractions import Fraction as F
from math import isqrt, prod

from . import restricted_h2_uniform as prior

t = prior.t
ROLES = prior.ext.ROLES
LIMIT, END, SCALE = 100_000, 100_000_000, 10**18
CAP = 100_000_000
PIN = "cb4f4476f2af4e7902032fd8fc6fe6fa07ecec599156ca5e98da54516e6d5ca9"
LAYERS = {
    169: (797161, 2029),
    197: (9851, 741019334164502879, 11472574961994477441469621),
    199: (1360648969, 293366430131930353811221418233),
    211: (2111, 962188370639),
    213: (5113, 22716867932413),
    223: (
        54473097204950819531444809,
        229523806583019160757328140035039965995090154366780957756461054952218263816107757,
    ),
    227: (19907051929, 86695423725589885803695742296342497463),
    229: (8047106008391, 32356561399076305309),
    233: (467, 27599172691870182517),
    239: (479, 17209),
    309: (1237, 16069),
}
ORDERS = {
    26662990531: (11, (2, 3, 5, 11, 193, 418637)),
    22716867932413: (2, (2, 2, 3, 71, 26662990531)),
    1360648969: (17, (2, 2, 2, 3, 7, 199, 40699)),
    1738612097: (3, (2, 2, 2, 2, 2, 2, 2, 13, 1044839)),
    4155589937: (3, (2, 2, 2, 2, 259724371)),
    19907051929: (13, (2, 2, 2, 3, 43, 227, 84977)),
    64139865997: (2, (2, 2, 3, 1993, 2681881)),
    67093602001: (7, (2, 2, 2, 2, 3, 5, 5, 5, 11182267)),
    475431653693: (2, (2, 2, 193, 615844111)),
    962188370639: (11, (2, 11, 211, 207278839)),
    1813654514351: (7, (2, 5, 5, 7, 113, 45857257)),
    8047106008391: (7, (2, 5, 229, 17573, 199967)),
    71014019750389: (6, (2, 2, 3, 3, 3, 11, 13, 7559, 608303)),
    109076614094479: (3, (2, 3, 29, 857, 731478521)),
    686095906643843: (2, (2, 419, 3169, 258356011)),
    741019334164502879: (23, (2, 17, 61, 197, 1813654514351)),
    3866960234188281541: (7, (2, 2, 3, 5, 491, 6451, 68743, 295993)),
    27599172691870182517: (2, (2, 2, 3, 139, 233, 71014019750389)),
    32356561399076305309: (10, (2, 2, 3, 53, 193, 229, 277, 4155589937)),
    45734483255730295373: (2, (2, 2, 59, 359, 2179399, 247685497)),
    47892487103691083489: (3, (2, 2, 2, 2, 2, 13721, 109076614094479)),
    1097627598137527088953: (5, (2, 2, 2, 3, 45734483255730295373)),
    2996718723504471153913: (5, (2, 2, 2, 3, 127, 1433, 686095906643843)),
    29967187235044711539131: (2, (2, 5, 2996718723504471153913)),
    10842744124133198829477721: (14, (2, 2, 2, 3, 3, 3, 5, 179, 117970747, 475431653693)),
    11472574961994477441469621: (2, (2, 2, 3, 5, 197, 251, 3866960234188281541)),
    54473097204950819531444809: (13, (2, 2, 2, 3, 223, 223, 680267923, 67093602001)),
    293366430131930353811221418233: (10, (2, 2, 2, 3, 3, 3, 31, 199, 4597, 47892487103691083489)),
    190959083096012964325321018273882153: (
        5,
        (2, 2, 2, 3, 3, 17, 739, 7044797, 29967187235044711539131),
    ),
    86695423725589885803695742296342497463: (5, (2, 227, 190959083096012964325321018273882153)),
    7910472403303519101351357006864167738512197705936911: (
        11,
        (2, 5, 307, 331, 63599, 1738612097, 64139865997, 1097627598137527088953),
    ),
    229523806583019160757328140035039965995090154366780957756461054952218263816107757: (
        2,
        (
            2,
            2,
            3,
            223,
            10842744124133198829477721,
            7910472403303519101351357006864167738512197705936911,
        ),
    ),
}

EXTRA = (
    34981,
    17962249,
    2212009,
    147739,
    6350041,
    76159,
    3484093,
    51487,
    20447827,
    167641,
    25561,
    37363,
    145933,
    72931,
    2270131,
    89124631,
)


def supplemented(n):
    labels, rest = t.witnesses(n)
    for q in EXTRA:
        while rest % q == 0:
            labels += (q,)
            rest //= q
    return labels, rest


def layers():
    proven = set()

    def known(q):
        return type(q) is int and (q in proven or (2 <= q < 10**9 and t.prime(q)))

    for q, (g, factors) in sorted(ORDERS.items()):
        if (
            type(q) is not int
            or q < 10**9
            or not all(map(known, factors))
            or not prior.ext.prior.full_order(q, g, factors)
        ):
            raise ValueError("order witness")
        proven.add(q)
    if not all(known(q) and q > 3 for q in EXTRA):
        raise ValueError("supplement")
    rows = {}
    for d, labels in sorted(LAYERS.items()):
        unused, rem = divmod((3**d - 1) // 2, prod(labels))
        if rem or not all(known(q) and q > 3 for q in labels):
            raise ValueError("layer witness")
        row = t.replay(labels, factor_witnesses=supplemented)
        if row["live"]:
            raise ValueError("open layer")
        rows[str(d)] = dict(row, labels=labels, unused=unused)
    return rows


def primes(limit):
    mark = bytearray(limit + 1)
    for q in range(2, isqrt(limit) + 1):
        if not mark[q]:
            mark[q * q :: q] = b"\1" * ((limit - q * q) // q + 1)
    return [q for q in range(5, limit + 1, 2) if not mark[q]]


def graph(limit):
    """All F-edges to targets in [5,limit], with valuations."""
    edges = {s: [] for s in primes(limit)}
    roots = {}
    for q in edges:
        if q % 3 != 1:
            continue
        a = next(x for b in range(2, q) if (x := pow(b, (q - 1) // 3, q)) != 1)
        roots[q] = sorted((a, q - 1 - a))
        for u in roots[q]:
            for s in range(u, limit + 1, q):
                if s in edges:
                    m = t.phi(s)
                    while m % q == 0:
                        edges[s].append(q)
                        m //= q
    return edges, roots


def fringe(edges, halves, limit):
    """Adjoin the unique possible large prime per F-value, one level only."""
    small = [q for q in edges if q <= prior.LIMIT]

    def partial(n):
        out = []
        for q in small:
            while n % q == 0:
                out.append(q)
                n //= q
        return out

    outside = {}
    for s, targets in edges.items():
        q = t.phi(s) // (prod(targets) * (3 if s % 3 == 1 else 1))
        if q == 1:
            continue
        if not limit < q < (limit + 1) ** 2:
            raise ValueError("fringe factor")
        targets.append(q)
        outside[q] = partial(t.phi(q))
        if q % 4 == 1:
            halves[q] = partial((q + 1) // 2)
    edges.update(outside)


def fixed_point(edges, halves, ordinary, eulers, r, p):
    """Parallel deletion. A free Euler may still be outside the graph."""
    history = []
    while True:
        support = ordinary | eulers | {r, p, 3}
        new_o = {s for s in ordinary if all(q in support for q in edges[s])}
        new_e = {s for s in eulers if all(q in ordinary or q in (3, r) for q in halves[s])}
        if (new_o, new_e) == (ordinary, eulers):
            return ordinary, eulers, history
        history.append(
            [
                len(ordinary - new_o),
                len(eulers - new_e),
                sum(s <= LIMIT for s in new_o),
                sum(s <= LIMIT for s in new_e),
            ]
        )
        ordinary, eulers = new_o, new_e


def possible(seed, is_euler, edges, halves, ordinary, eulers, r, p, initial=()):
    """Force one seed. Split only at forced labels with two available roles."""

    def visit(seen, special, incoming):
        while True:
            pending = set(incoming) - seen - {3, r, special}
            if any(incoming[q] > 2 for q in seen):
                return False
            if not pending:
                return True
            q = min(pending)
            if not special and q in eulers:
                if visit(seen.copy(), q, incoming + Counter(halves[q])):
                    return True
            if q not in ordinary:
                return False
            seen.add(q)
            incoming.update(edges[q])

    inc = Counter(initial)
    if is_euler:
        if p or seed not in eulers:
            return False
        inc.update(halves[seed])
        return visit(set(), seed, inc)
    if seed not in ordinary or seed in (p, r):
        return False
    inc.update(edges[seed])
    return visit({seed}, p, inc)


def branch(d, p, r, edges, halves, small):
    # Earlier union and Euler filter are required premises. At 1237
    # the only high 619 has a different fixed Euler.
    if not p and (r % 17 == 1 or pow(r, 13, 53) == 1):
        raise ValueError("small Euler supplier")
    if r < 619 or (p and p <= prior.LIMIT):
        raise ValueError("exceptional floor")
    layer = (3**d - 1) // 2
    if layer not in (p, r):
        raise ValueError("missing repunit role")
    trials = {str(s): t.replay((layer,), s, p, r, factor_witnesses=supplemented) for s in small}
    ordinary = {
        s
        for s in edges
        if s not in (r, p) and (s > prior.LIMIT or (s in small and trials[str(s)]["live"]))
    }
    eulers = set() if p else {s for s in halves if s > prior.LIMIT and s != r}
    # The layer itself hits an exceptional label. Include the fixed
    # Euler half even if its source lies outside the finite graph.
    initial = []
    if p:
        n = (p + 1) // 2
        for q in edges:
            while n % q == 0:
                initial.append(q)
                n //= q
    ordinary, eulers, history = fixed_point(edges, halves, ordinary, eulers, r, p)

    def viable(s, role):
        return possible(s, role, edges, halves, ordinary, eulers, r, p, initial)

    os = sorted(s for s in ordinary if s <= LIMIT and viable(s, False))
    es = sorted(s for s in eulers if s <= LIMIT and viable(s, True))
    rejected = [
        sorted({s for s in candidates if s <= LIMIT} - set(live))
        for candidates, live in [(ordinary, os), (eulers, es)]
    ]
    acc = SCALE
    for s in os:
        acc = (acc * t.phi(s) + s * s - 1) // (s * s)
    return dict(
        d=d,
        p=p,
        r=r,
        trials=trials,
        initial=initial,
        rounds=history,
        rejected=rejected,
        ordinary=len(os),
        eulers=len(es),
        small=[s for s in os if s <= prior.LIMIT],
        first_euler=min(es, default=0),
        digest=t.digest([os, es]),
        rounded=acc,
    ), set(os) | set(es) | {p, r}


def interval(roots, allowed, limit, end):
    """Odd positions 2*i+1. Strike composites and forbidden root pairs."""
    if end <= limit or limit < 5:
        raise ValueError("interval")
    size = (end + 1) // 2
    mark = bytearray(size)

    def strike(i, q):
        mark[i::q] = b"\1" * len(range(i, size, q))

    for q in range(3, isqrt(end) + 1, 2):
        if not mark[q // 2]:
            strike(q * q // 2, q)
    for q, pair in roots.items():
        if q not in allowed:
            for a in pair:
                strike((a if a % 2 else a + q) // 2, q)
    i = (limit + 1) // 2
    acc, count = SCALE, 0
    while (i := mark.find(b"\0", i)) != -1:
        acc += (acc + 2 * i - 1) // (2 * i)
        count += 1
        i += 1
    return count, acc


def envelope(base, middle, cap, end):
    # Regular sources above end, including split sources with F(s)/3.
    x, y = F(1, 24), F(1, 38)
    C = 2 * F(end + 1, end) ** 2
    z = F(end + 1, end**2)
    tail = C / ((1 - x) * (1 - y)) - C
    for d in range(1, 13):
        for i in range(d + 1):
            tail -= max(0, C * x**i * y ** (d - i) - z)
    # F(s) may equal either the monomial or three times it.
    tail *= 2
    # Integrate cumulative counts on successive dyadic intervals.
    blocks = []
    integrated = F(0)
    for level in (1600, 2263, 3200, 4525, 6400, 9051, 12800, 18102, 25600):
        a = end << len(blocks)
        weight = prior.finite_sieve(a, level, 0)["scaled_G"]
        g = F(weight, prior.SCALE) * F(616, 619) ** 2
        contribution = (F(694, 1000) - F(end, 2 * a)) / g + (2 * level + 2 * level**2 / g) / (2 * a)
        blocks.append([a, level, weight, str(contribution)])
        integrated += contribution
        if level == 9051:
            reciprocal = integrated + F(2 * cap, 2 * a)
    uniform = F(end + 1, end) * (integrated + F(40, 24))
    total = tail + F(end + 1, end) * reciprocal
    if not 0 < total < 1:
        raise ValueError("tail")
    # exp(u) <= 1+u+(u^2/2)/(1-u/3) for 0<=u<1.
    bound = (
        F(3, 2)
        * F(619, 618)
        * F(1501, 1500)
        * F(base * middle, SCALE**2)
        * (1 + total + total**2 / (2 * (1 - total / 3)))
    )
    return dict(
        blocks=blocks,
        uniform_log=str(uniform),
        reciprocal=str(reciprocal),
        regular=str(tail),
        total=str(total),
        upper=str(bound),
        margin=str(2 - bound),
    )


def analytic():
    """Rational margins for the real-variable argument in the design report."""
    inert = F(3, 4) * prod(F(q * q - 1, q * q) for q in primes(500) if q % 3 == 2) * F(500, 501)
    base = F(295, 1000) * F(705, 1000) * F(2, 3)
    gain = 1 + F(1, 10) * F(8, 10) ** 2 + F(22, 1000) * F(74, 100) ** 2
    coeff = [base * F(72, 91) ** 2, base * F(618, 619) ** 4 * gain]
    counts = [F(27, 25) / (F(432, 1000) ** 2 * c) + F(2, 5) * 24**2 / 2**12 for c in coeff]
    if inert <= F(705, 1000) or counts[0] >= 67 or counts[1] >= 40:
        raise ValueError("sieve margin")
    return dict(inert=str(inert), coefficients=list(map(str, coeff)), counts=list(map(str, counts)))


def record():
    rows = layers()
    edges, roots = graph(LIMIT)
    halves = {s: prior.factor_list((s + 1) // 2) for s in edges if s % 4 == 1}
    fringe(edges, halves, LIMIT)
    small = [41, 383, 839, 1093, 1097, 1217, 1483]
    branches = []
    allowed = set()
    for d, roles in ROLES.items():
        for p, r in roles:
            row, support = branch(d, p, r, edges, halves, small)
            branches.append(row)
            allowed.update(support)
    count, middle = interval(roots, allowed, LIMIT, END)
    upper = envelope(max(row["rounded"] for row in branches), middle, CAP, END)
    if F(upper["margin"]) <= 0:
        raise ValueError("open envelope")
    return dict(
        analytic=analytic(),
        layers=rows,
        orders={str(q): v for q, v in ORDERS.items()},
        extra=EXTRA,
        branches=branches,
        limit=LIMIT,
        end=END,
        scale=SCALE,
        cap=CAP,
        retained=sorted(allowed.intersection(roots)),
        count=count,
        middle=middle,
        upper=upper,
    )


def verify_sieve(value, previous, extended, *, accepted_premises=()):
    """Require the small seed union, role assignments and Euler filter."""
    try:
        return (
            t.digest(value) == PIN
            and prior.verify_sieve(previous, extended, accepted_premises=accepted_premises)
            and t.canonical(value) == t.canonical(record())
        )
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


def verify_bound(value, previous, extended, original, *, accepted_premises=()):
    try:
        accepted = set(accepted_premises)
        if not (
            verify_sieve(value, previous, extended, accepted_premises=accepted)
            and prior.verify_bound(previous, extended, original, accepted_premises=accepted)
        ):
            return False
        excluded = [
            *original["excluded"],
            *extended["uniform"],
            *previous["uniform"],
            *map(int, value["layers"]),
        ]
        return [n for n in range(223, 242, 2) if all(n % d for d in excluded)] == [241]
    except (TypeError, ValueError, KeyError, ArithmeticError):
        return False


if __name__ == "__main__":
    print(t.canonical(record()))
