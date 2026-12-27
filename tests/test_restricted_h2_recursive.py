"""Author checks for M7b.7, including independent finite role enumeration."""

from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
import json
from math import prod, factorial
from pathlib import Path

import pytest
from sympy import primerange, factorint, isprime

from sigmagraph import restricted_h2_recursive as m

V, U, P, O = [
    json.loads((Path(__file__).parents[1] / "notes" / f"m7b-{file}.json").read_text())
    for file in ("7-arithmetic-record", "6-arithmetic-record", "5-arithmetic-record", "4-sieve")
]
simple = m.prior.ext.prior.SIEVE_PREMISES


def test_gates():
    assert not m.verify_sieve(V, U, P)
    assert not m.verify_sieve(V, {}, P, accepted_premises=simple)
    assert not m.verify_bound(V, U, P, O, accepted_premises=simple)
    assert m.verify_bound(m.record(), U, P, O, accepted_premises=m.t.PREMISES)
    assert not m.verify_bound(V, U, P, {}, accepted_premises=m.t.PREMISES)


@pytest.mark.parametrize(
    "path",
    [
        ("branches",),
        ("branches", 1, "rounds"),
        ("orders",),
        ("layers", "223", "unused"),
        ("upper", "blocks"),
        ("retained",),
        ("middle",),
        ("analytic", "counts"),
        ("extra",),
    ],
)
def test_mutations(path, monkeypatch):
    v = deepcopy(V)
    node = v
    for key in path[:-1]:
        node = node[key]
    if isinstance(node[path[-1]], list):
        node[path[-1]].pop()
    else:
        del node[path[-1]]
    monkeypatch.setattr(m, "record", lambda: v)
    assert not m.verify_sieve(v, U, P, accepted_premises=simple)


def test_layers(monkeypatch):
    for d, row in V["layers"].items():
        assert all(isprime(q) for q in row["labels"])
        assert prod(row["labels"]) * row["unused"] == (3 ** int(d) - 1) // 2
        assert not row["live"]
        assert all(n % rest == 0 for n, rest in row["partial"])
    assert m.t.replay(m.LAYERS[227])["live"]
    assert m.t.replay(m.LAYERS[169])["live"]
    assert m.t.replay(m.LAYERS[223][:1])["live"]
    assert sum(sum(z["counts"].values()) for z in V["layers"].values()) == 2102
    with monkeypatch.context() as patch:
        patch.setitem(m.ORDERS, max(m.ORDERS), (2, (4,)))
        with pytest.raises(ValueError, match="order"):
            m.layers()
    monkeypatch.setattr(m, "EXTRA", (49,))
    with pytest.raises(ValueError, match="supplement"):
        m.layers()


def test_coverage():
    D = set(O["excluded"] + P["uniform"] + U["uniform"]) | set(map(int, V["layers"]))
    assert len(D) == 57
    assert [n for n in range(9, 242, 2) if all(n % d for d in D)] == [13, 71, 103, 241]
    assert [(b["d"], b["p"], b["r"]) for b in V["branches"]] == [
        (d, p, r) for d, roles in m.ROLES.items() for p, r in roles
    ]
    for b in V["branches"]:
        if not b["p"]:
            assert b["r"] % 17 != 1 and pow(b["r"], 13, 53) != 1
            assert b["first_euler"] == 3217
            assert b["rejected"][0] == [6229, 13103]
        assert b["small"] == ([1093] if b["r"] == 398581 else [])


@pytest.mark.parametrize("limit", [5, 7, 50, 97, 100, 199, 512])
def test_graph_and_interval(limit):
    edges, roots = m.graph(limit)
    assert list(edges) == list(primerange(5, limit + 1))
    for q, pair in roots.items():
        assert pair == [s for s in range(q) if (s * s + s + 1) % q == 0]
    halves = {}
    m.fringe(edges, halves, limit)
    for s, v in edges.items():
        assert isprime(s)
        assert Counter(v) == {
            q: e
            for q, e in factorint(s * s + s + 1).items()
            if q != 3 and (s <= limit or q <= min(limit, 1500))
        }
    for end in (limit + 1, 2 * limit + 5, 4 * limit):
        acc, count = m.SCALE, 0
        for s in primerange(limit + 1, end + 1):
            if all((s * s + s + 1) % q for q in roots if q != 7):
                count += 1
                acc = -(-(acc * s) // (s - 1))
        assert m.interval(roots, {7}, limit, end) == (count, acc)


def brute(seed, role, edges, halves, ordinary, eulers):
    # Enumerate even unforced labels as absent, ordinary or Euler.
    for states in product(range(3), repeat=len(edges)):
        labels = dict(zip(edges, states))
        if states.count(2) > 1 or labels[seed] != role:
            continue
        if any(
            (v == 1 and q not in ordinary) or (v == 2 and q not in eulers)
            for q, v in labels.items()
        ):
            continue
        inc = Counter(
            q for s, v in labels.items() if v for q in (edges[s] if v == 1 else halves[s])
        )
        if all(labels[q] and (labels[q] == 2 or n <= 2) for q, n in inc.items()):
            return True
    return False


def test_recursive_roles():
    edges = {7: [13, 17], 13: [19], 17: [19], 19: [31], 31: [19]}
    halves = {13: [], 17: [7]}
    for ordinary in (set(edges), {7, 19, 31}, {7, 13, 17, 19}):
        for eulers in (set(), {13}, {13, 17}):
            a, b, _ = m.fixed_point(edges, halves, ordinary, eulers, 101, 0)
            assert m.fixed_point(edges, halves, a, b, 101, 0) == (a, b, [])
            for seed, role in product(edges, (1, 2)):
                assert m.possible(seed, role == 2, edges, halves, a, b, 101, 0) == brute(
                    seed, role, edges, halves, ordinary, eulers
                )


def test_capacity_and_role_conflict():
    edges = {7: [13, 13, 13], 13: []}
    assert not m.possible(7, False, edges, {}, set(edges), set(), 101, 0)
    assert m.possible(7, False, edges, {13: []}, {7}, {13}, 101, 0)
    assert m.possible(7, False, edges, {}, set(edges), set(), 101, 13)
    assert not m.possible(7, False, edges, {}, set(edges), set(), 101, 17)
    edges[7] = [13, 13]
    assert m.possible(7, False, edges, {}, set(edges), set(), 101, 17)
    assert not m.possible(7, False, edges, {}, set(edges), set(), 101, 17, [13])


def test_constants():
    for x, y in [
        ("0.694", 2),
        ("1.1", 3),
        ("1.4", 4),
        ("1.62", 5),
        ("2.4", 11),
        ("3.14", 23),
        ("2.6", 13),
    ]:
        assert sum(F(x) ** j / factorial(j) for j in range(20)) > y
    assert F(11, 4) ** 24 < 10**8 * 512
    for k, target in [(5, 550), (11, 575), (23, 590)]:
        assert sum(F(1, j) - F(1, j + 1) for j in range(1, k, 3)) >= F(target, 1000)
    a, b = map(F, V["analytic"]["counts"])
    assert a < 67 and b < 40
    for q, delta in [(7, F(1, 10)), (13, F(22, 1000))]:
        assert F(q, q - 3) * F(q - 1, q) ** 3 > 1 + delta


def test_envelope():
    base = max(b["rounded"] for b in V["branches"])
    assert m.envelope(base, V["middle"], V["cap"], V["end"]) == V["upper"]
    assert F("1.99653") < F(V["upper"]["upper"]) < F("1.99654")
    assert F(V["upper"]["uniform_log"]) < F("1.893")
    assert F(m.envelope(base, V["middle"], 110_000_000, V["end"])["upper"]) > 2
    assert V["count"] == 890748 and len(V["retained"]) == 322
    with pytest.raises(ValueError):
        m.interval({}, set(), 50, 50)


def test_free_branches_without_outside_vertices():
    """Section 5 comparison with only targets through the graph cutoff."""
    edges, _ = m.graph(m.LIMIT)
    halves = {s: m.prior.factor_list((s + 1) // 2) for s in edges if s % 4 == 1}
    free = [row for row in V["branches"] if not row["p"]]
    assert [row["d"] for row in free] == [13, 71, 103]
    for row in free:
        reduced, _ = m.branch(row["d"], 0, row["r"], edges, halves, U["small"])
        assert (reduced["ordinary"], reduced["eulers"]) == (1500, 234)
        assert (row["ordinary"], row["eulers"]) == (560, 74)
