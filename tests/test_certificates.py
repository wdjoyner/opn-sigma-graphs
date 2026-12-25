"""Regression and negative tests for the exact certificate checker."""

import pytest
from fractions import Fraction
from sigmagraph.certificates import toy_certificate, verify_certificate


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
