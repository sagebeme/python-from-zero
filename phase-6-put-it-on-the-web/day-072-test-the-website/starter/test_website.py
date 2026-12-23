"""My tests for Umoja's website. Run them with: python course.py run 72 test_website.py"""

import sys

import database
import pytest
from app import app
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path):
    """A visitor to the website, with a new database that belongs to this test alone."""
    # 1. path = str(tmp_path / "test.db"), and database.create_if_missing(path)
    # 2. write test_db(): like database.get_db, but it connects to `path`
    # 3. app.dependency_overrides[database.get_db] = test_db
    # 4. yield TestClient(app, follow_redirects=False), and afterwards app.dependency_overrides.clear()


def test_home_shows_members_and_savings(client):
    """The first page has Halima's name and KES 1,500."""


def test_unknown_member(client):
    """/members/99 answers 404."""


def test_join(client):
    """A good form answers 303 to /, and then the new name is on the first page."""


def test_join_with_a_number_we_have(client):
    """Halima's number again answers 422 with a kind message, and the new name is not on the first page."""


if __name__ == "__main__":
    # The last two only make pytest quieter: no folder for its own notes, and no warning about FastAPI's helpers.
    sys.exit(pytest.main([__file__, "-q", "-p", "no:cacheprovider", "-W", "ignore::pytest.PytestAssertRewriteWarning"]))
