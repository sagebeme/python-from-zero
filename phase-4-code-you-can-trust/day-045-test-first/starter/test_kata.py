"""Somebody wrote the tests, and nobody wrote the code. Run them with: python course.py run 45 test_kata.py"""

import pytest
from kata import short_name


@pytest.mark.parametrize(
    "name, short",
    [
        ("Halima Yusuf", "Halima Y."),
        ("Musa Ali Hassan", "Musa H."),
        ("  Kevin   Mutua ", "Kevin M."),
        ("njeri kamau", "njeri K."),
        ("Zawadi", "Zawadi"),
        ("", ""),
    ],
)
def test_short_name(name, short):
    assert short_name(name) == short


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
