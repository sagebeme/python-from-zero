"""Your tests for rota.py. Run them with: python course.py run 45 test_rota.py"""

import pytest
from rota import next_host


def test_the_next_name_in_the_list():
    assert next_host(["Halima", "Kevin", "Njeri"], "Halima") == "Kevin"


def test_after_the_last_name_comes_the_first():
    assert next_host(["Halima", "Kevin", "Njeri"], "Njeri") == "Halima"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
