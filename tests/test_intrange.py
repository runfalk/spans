import pytest

from spans import intrange


def test_len():
    assert len(intrange(0, 5)) == 5


def test_scalar_in_empty_range():
    assert 5 not in intrange.empty()
    assert not intrange.empty().contains(5)
