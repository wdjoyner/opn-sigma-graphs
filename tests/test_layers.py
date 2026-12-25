import pytest
from math import prod

from sigmagraph import SigmaGraph
from sigmagraph.layers import CyclotomicBlowup
from sigmagraph.arith import local_sigma, order


@pytest.mark.parametrize("n", [6, 28, 120, 945, 13**2, 3**4, 3**11, 7**8, 2**5, 15])
def test_condensation(n):
    b = CyclotomicBlowup(n)
    assert b.complete
    g = SigmaGraph(n)
    assert b.vertices == g.vertices
    assert b.a == g.a
    assert b.boundary() == g.boundary()
    assert b.condense() == g.W
    internal = SigmaGraph(n, extended=False)
    assert b.condense(extended=False) == internal.W
    assert b.condense(extended=False, odd_only=True) == {
        (s, r): w for (s, r), w in internal.W.items() if s != 2 and r != 2}
    for s, a in internal.a.items():
        assert prod(l.value for l in b.layers if l.source == s) == local_sigma(s, a)
    for l in b.layers:
        assert l.value == prod(c.target**c.valuation for c in l.contributions)
        assert (l.source, l.vertex, 1) in b.edges()
        for c in l.contributions:
            assert c.primitive == (order(c.source, c.target) == c.level)


def test_primitive_and_nonprimitive():
    l, = CyclotomicBlowup(13**2).layers
    assert [(c.target, c.valuation, c.primitive) for c in l.contributions] == [
        (3, 1, False), (61, 1, True)]
    l, = CyclotomicBlowup(3**4).layers
    assert [(c.target, c.valuation, c.primitive) for c in l.contributions] == [
        (11, 2, True)]


def test_repeated_targets_and_two():
    b = CyclotomicBlowup(3**11)
    assert [l.level for l in b.layers] == [2, 3, 4, 6, 12]
    assert b.condense()[3, 2] == 3  # Phi_2(3)=4 and Phi_4(3)=10
    assert b.condense()[3, 7] == 1
    c = CyclotomicBlowup(7**8)
    assert c.condense()[7, 3] == 2
    assert [l.level for l in c.layers if any(x.target == 3 for x in l.contributions)] == [3, 9]
    assert all(not c.primitive for l in b.layers for c in l.contributions if c.target == 2)
    assert CyclotomicBlowup(6).condense() == {(2, 3): 1, (3, 2): 2}


def test_partial_with_known_factor(monkeypatch):
    import sigmagraph.layers as layers
    monkeypatch.setattr(layers, "factorint", lambda value, **kw: {2: 1, 15: 1})
    b = CyclotomicBlowup(29)
    assert not b.complete
    assert b.layers[0].cofactor == 15
    assert b.condense(allow_partial=True) == {(29, 2): 1}
    assert 15 not in b.vertices


def test_partial(monkeypatch):
    import sigmagraph.layers as layers
    # Simulate a bounded factorization that returns an unresolved composite.
    monkeypatch.setattr(layers, "factorint", lambda value, **kw: {value: 1})
    b = CyclotomicBlowup(13**2)  # Phi_3(13)=183=3*61
    assert not b.complete
    assert b.layers[0].cofactor == 183
    assert b.vertices == [13]
    with pytest.raises(ValueError, match="unresolved"):
        b.condense()
    assert b.condense(allow_partial=True) == {}


@pytest.mark.parametrize("n", [1, 0, -2, 2.5, True])
def test_bad_input(n):
    with pytest.raises(ValueError):
        CyclotomicBlowup(n)
