from fractions import Fraction
from itertools import combinations

import pytest

from sigmagraph import CyclotomicBlowup, DESCARTES_SPOOF, SigmaGraph
from sigmagraph.arith import abundancy
from sigmagraph.cuts import extended_cut, opn_cut, opn_balance, opn_capacity, formal_abundancy, valuation_balance, opn_layer_capacity


@pytest.mark.parametrize("n", [6, 28, 120, 945, 13**2, 3**4, 7**8, 15, 45])
def test_extended_all_subsets(n):
    b = CyclotomicBlowup(n)
    g = SigmaGraph(n)
    for k in range(len(b.vertices)+1):
        for subset in combinations(b.vertices, k):
            c = extended_cut(b, subset)
            assert c.complete
            assert c.recovered_abundancy == c.abundancy
            from math import prod
            M = prod(r**b.a[r] for r in subset)
            assert c.abundancy == abundancy(M)
            assert c.incoming == prod(r**w for (s,r),w in g.W.items()
                                      if s not in subset and r in subset)
            assert c.outgoing == prod(r**w for (s,r),w in g.W.items()
                                      if s in subset and r not in subset)


def test_opn_cut_both_sides():
    # Euler form but NOT perfect: 45 = 3^2 * 5.
    b = CyclotomicBlowup(45)
    c = opn_cut(b, {3})
    assert c.euler_prime == 5 and c.epsilon == 0
    assert (c.cut.incoming, c.cut.outgoing) == (3, 1)
    assert c.cut.abundancy == Fraction(13, 9)
    assert c.predicted_abundancy == Fraction(1, 3)
    assert c.equality.status == c.inequalities.status == "fail"
    c = opn_cut(b, {5})
    assert c.epsilon == 1
    assert c.predicted_abundancy == 6
    assert c.cut.abundancy == Fraction(6, 5)
    assert c.equality.status == c.inequalities.status == "fail"


def test_capacity():
    b = CyclotomicBlowup(5 * 7**2 * 11**2)
    checks = {x.name: x.status for x in opn_capacity(b)}
    assert checks["ordinary_3_capacity"] == "fail"
    assert checks["toy_capacity"] == "fail"
    assert checks["mod3_capacity"] == "fail"
    checks = {x.name: x.status for x in opn_balance(b)}
    assert checks["odd_closure"] == "fail"
    assert checks["incoming_2"] == "pass"


def test_partial(monkeypatch):
    import sigmagraph.layers as layers
    monkeypatch.setattr(layers, "factorint", lambda value, **kw: {value: 1})
    b = CyclotomicBlowup(5 * 13**2)
    assert not b.complete
    c = extended_cut(b, {13})
    assert not c.complete and c.recovered_abundancy is None
    c = opn_cut(b, {13})
    assert c.equality.status == c.inequalities.status == "unresolved"
    checks = {x.name: x.status for x in opn_balance(b)}
    assert checks["odd_closure"] == "unresolved"
    assert checks["incoming_13"] == "unresolved"
    assert {x.name: x.status for x in opn_capacity(b)}["ordinary_3_capacity"] == "fail"


def test_partial_known_oversupply_and_boundary(monkeypatch):
    import sigmagraph.layers as layers
    # 13^2 gives 183 unresolved; 5^2 is not allowed alongside special 13.
    # Instead use 5^1, 7^2, 13^2: 7^2 supplies 3 and 19.
    from sympy import factorint
    monkeypatch.setattr(layers, "factorint",
                        lambda value, **kw: {value: 1} if value == 183 else factorint(value))
    b = CyclotomicBlowup(5 * 7**2 * 13**2)
    assert not b.complete
    assert {x.name: x.status for x in opn_balance(b)}["odd_closure"] == "fail"


def test_spoof_is_not_prime_graph():
    from math import prod
    assert formal_abundancy(DESCARTES_SPOOF) == 2
    n = prod(s**a for s,a in DESCARTES_SPOOF.items())
    assert abundancy(n) != 2
    assert any(x.status == "fail" for x in opn_balance(CyclotomicBlowup(n)))


def test_scope():
    b = CyclotomicBlowup(6)
    with pytest.raises(ValueError):
        opn_cut(b, {2})
    assert opn_balance(b)[0].status == "fail"
    assert opn_capacity(b)[0].status == "fail"
    assert opn_layer_capacity(b)[0].status == "fail"
    b = CyclotomicBlowup(45)
    for A in [set(), {3,5}, {13}]:
        with pytest.raises(ValueError):
            opn_cut(b, A)
    with pytest.raises(ValueError):
        extended_cut(b, {999})
    with pytest.raises(ValueError):
        formal_abundancy({1:2})


@pytest.mark.parametrize("n,k", [(6,2),(28,2),(120,3),(945,2),(6,10)])
def test_general_balance(n, k):
    b = CyclotomicBlowup(n)
    result = valuation_balance(b, k)
    assert all(x.status == "pass" for x in result) == (abundancy(n) == k)
    if k == 10:
        assert any(x.name == "incoming_5" and x.status == "fail" for x in result)


def test_local_cut_pass_does_not_prove_opn():
    b = CyclotomicBlowup(5 * 3**2 * 13**2)
    c = opn_cut(b, {3})
    assert c.predicted_abundancy == c.cut.abundancy == Fraction(13,9)
    assert c.equality.status == c.inequalities.status == "pass"
    assert any(x.status == "fail" for x in opn_balance(b))


def test_partial_oversupply(monkeypatch):
    import sigmagraph.layers as layers
    from sympy import factorint
    monkeypatch.setattr(layers, "factorint",
                        lambda value, **kw: {value: 1} if value == 57 else factorint(value))
    b = CyclotomicBlowup(13 * 3**2 * 29**2 * 7**2)
    assert not b.complete
    checks = {x.name: x.status for x in opn_balance(b)}
    assert checks["incoming_13"] == "fail"


def test_primitive_capacity(monkeypatch):
    b = CyclotomicBlowup(5 * 3**2 * 13**2)
    checks = {x.name: x.status for x in opn_layer_capacity(b)}
    assert checks["primitive_3_3"] == "pass"
    assert checks["primitive_13_3"] == "fail"
    import sigmagraph.layers as layers
    from sympy import factorint
    monkeypatch.setattr(layers, "factorint",
                        lambda value, **kw: {value: 1} if value == 183 else factorint(value))
    b = CyclotomicBlowup(5 * 3**2 * 13**2)
    checks = {x.name: x.status for x in opn_layer_capacity(b)}
    assert checks["primitive_13_3"] == "unresolved"


def test_cut_metadata_and_independent_bounds():
    from sigmagraph import Status, any_fail
    b = CyclotomicBlowup(45)
    c = extended_cut(b, {3})
    assert c.scope == "extended" and c.exact
    assert c.incoming_factors == ((3, 1),)
    assert c.outgoing_factors == ((13, 1),)
    r = opn_cut(b, {3})
    assert r.cut.scope == "internal_odd"
    assert r.abundancy_bounds.status is Status.PASS
    assert r.ratio_bounds.status is Status.FAIL
    assert any_fail((r.equality, r.abundancy_bounds, r.ratio_bounds))


def test_condensation_cache_defensive_copy():
    b = CyclotomicBlowup(45)
    w = b.condense()
    w.clear()
    assert b.condense() == SigmaGraph(45).W
    assert b.condense(extended=False, odd_only=True) == {(5, 3): 1}
