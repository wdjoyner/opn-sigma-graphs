"""Regression and negative tests for the exact certificate checker."""

import pytest
from fractions import Fraction
from sigmagraph.certificates import (toy_certificate, verify_certificate,
                                     verify_sparse_certificate)


def test_companion_toy_certificate():
    assert toy_certificate()


def test_fractional_and_signed_equality_multipliers():
    # x+y >= 1, y=2 imply x/2 >= -1/2.
    assert verify_certificate(
        [((1, 1), 1)], [((0, 1), 2)], (Fraction(1, 2), 0),
        "-1/2", ("1/2",), ("-1/2",)
    )


def test_infeasibility_certificate():
    # x >= 1 and -x >= 0 imply 0 >= 1.
    assert verify_certificate([((1,), 1), ((-1,), 0)], [],
                              (0,), 1, (1, 1), ())


def test_invalid_sign_and_false_bound():
    assert not verify_certificate([((1,), 1)], [], (-1,), -1, (-1,), ())
    assert not verify_certificate([((1,), 1)], [], (1,), 2, (1,), ())
    assert not verify_certificate([((1,), 1)], [], (2,), 1, (1,), ())


def test_malformed_shape():
    with pytest.raises(ValueError):
        verify_certificate([((1,), 0)], [], (1, 0), 0, (1,), ())
    with pytest.raises(ValueError):
        verify_certificate([((1,), 0)], [], (1,), 0, (), ())


@pytest.mark.parametrize("bad", [0.5, True])
def test_nonexact_scalar_rejected(bad):
    with pytest.raises(TypeError):
        verify_certificate([((1,), 0)], [], (1,), 0, (bad,), ())


def test_sparse_matches_dense_and_rejects_corruption():
    rows = [(">=", [(0, 1), (1, 1)], 1), ("=", [(1, 1)], 2)]
    c, b, w = ("1/2", 0), "-1/2", ("1/2", "-1/2")
    assert verify_sparse_certificate(rows, c, b, w)
    assert verify_sparse_certificate(rows, c, b, w) == verify_certificate(
        [((1, 1), 1)], [((0, 1), 2)], c, b, w[:1], w[1:])
    assert not verify_sparse_certificate(rows, c, 0, w)
    assert not verify_sparse_certificate(rows, c, b, ("-1/2", "-1/2"))
    with pytest.raises(ValueError):
        verify_sparse_certificate(rows, c, b, (1,))
    for entries in ([(2, 1)], [(-1, 1)], [(True, 1)], [(0, 1), (0, 0)]):
        with pytest.raises(ValueError):
            verify_sparse_certificate([("=", entries, 0)], c, b, (0,))
    for bad in (True, 0.5):
        with pytest.raises(TypeError):
            verify_sparse_certificate([("=", [(0, bad)], 0)], c, b, (0,))
        with pytest.raises(TypeError):
            verify_sparse_certificate([("=", [], bad)], c, b, (0,))
        with pytest.raises(TypeError):
            verify_sparse_certificate(rows, c, b, (bad, 0))
    with pytest.raises(ValueError):
        verify_sparse_certificate([("<=", [], 0)], c, b, (0,))
