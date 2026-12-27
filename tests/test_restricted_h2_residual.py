"""M7b.8 author replay and independent small-interval tests."""

from copy import deepcopy
from fractions import Fraction as F
from math import factorial, prod
from pathlib import Path
import json

import pytest
from sympy import factorint, isprime, primerange

from sigmagraph import restricted_h2_residual as m

W, V, U, P = [
    json.loads((Path(__file__).parents[1] / f"notes/m7b-{i}-arithmetic-record.json").read_text())
    for i in (8, 7, 6, 5)
]
SIMPLE = m.prior.prior.ext.prior.SIEVE_PREMISES


def test_gate():
    assert not m.verify_sieve(W, V, U, P)
    assert not m.verify_sieve(W, V, {}, P, accepted_premises=SIMPLE)
    assert m.verify_sieve(W, V, U, P, accepted_premises=SIMPLE)
    with pytest.raises(ValueError):
        m.record({})


@pytest.mark.parametrize("key", list(W))
def test_pin(key, monkeypatch):
    broken = deepcopy(W)
    del broken[key]
    monkeypatch.setattr(m, "record", lambda _: broken)
    assert not m.verify_sieve(broken, V, U, P, accepted_premises=SIMPLE)


def test_exponent_layers(monkeypatch):
    assert isprime(m.Q11) and m.Q11 == (619**11 - 1) // 618
    assert prod(m.FACTORS) == m.Q11 - 1
    assert len(W["exponents"]) == 7
    for row, missing in zip(W["exponents"], [17, None, None, 7, 5, None, None]):
        assert row["excluded"] == [k for k in primerange(3, 32) if k != missing]
        b = row["base"]
        for k in primerange(3, 32):
            trial = row["trials"][str(k)]
            n = prod(trial["labels"]) * int(trial["unused"])
            assert all(isprime(q) for q in trial["labels"])
            step = b * b if b == row["p"] else b
            assert n == sum(step**j for j in range(k))
            assert bool(trial["counts"].get("open")) == (k == missing)
    monkeypatch.setattr(m, "FACTORS", (4, *m.FACTORS[2:]))
    with pytest.raises(ValueError):
        m.exponent_rows()


def test_direct_factorization():
    end = 120001
    allowed = set(V["retained"])
    got = m.residuals(allowed, end)
    absent = set(primerange(5, 1501)) - {619, 1093}

    def ordinary(s):
        return all(q == 3 or q > 100000 or q in allowed for q in factorint(s * s + s + 1))

    def target(q):
        if q <= 100000:
            return q in allowed
        return (
            q in m.HIGHS
            or ordinary(q)
            or (q % 4 == 1 and not absent.intersection(factorint((q + 1) // 2)))
        )

    expected = {}
    for s in primerange(100001, end + 1):
        if ordinary(s):
            expected[s] = prod(
                q**e
                for q, e in factorint(s * s + s + 1).items()
                if q != 3 and (q > end or not target(q))
            )
    assert expected == got and len(got) > 100
    for q in got.values():
        if q > end and isprime(q):
            assert m.viable(q) == (
                q in m.HIGHS
                or (q % 4 == 1 and all((q + 1) % u for u in absent))
                or all((q * q + q + 1) % u for u in absent)
            )
    with pytest.raises(ValueError):
        m.residuals(allowed, 100000)


def test_products():
    assert W["middle"]["before"] == V["count"]
    assert W["middle"]["after"] == 241702
    assert W["middle"]["rounded"] < V["middle"]
    assert F(W["upper"]["uniform_log"]) < F("1.485") < F(V["upper"]["uniform_log"])
    assert F("1.99443") < F(W["upper"]["upper"]) < F("1.99444")
    assert F(m.envelope(V, W["middle"]["rounded"], 400_000_000)["margin"]) < 0


def test_sampling():
    for L, k, h, _, _ in m.STEPS:
        assert sum(F(h, 100) ** i / factorial(i) for i in range(20)) > k
    assert sum(F(1, factorial(j)) for j in range(7)) + F(8, 7 * factorial(7)) < F(68, 25)
    assert F(68, 25) ** 32 < m.Y << 20
    assert list(map(F, W["analytic"]["uniform"])) == [F("59.1"), F("35.35")]
    blocks = [(37, 32, 48), (34, 48, 80), (32, 80, 160)]
    assert F(W["analytic"]["remainder"]) == F(30, 160) + sum(
        c * (F(1, a) - F(1, b)) for c, a, b in blocks
    )
    levels = [10, 100, 1600, 3200]
    assert list(m.weights(levels)) == [
        m.prior.prior.finite_sieve(m.Y, d, 0)["scaled_G"] for d in levels
    ]
