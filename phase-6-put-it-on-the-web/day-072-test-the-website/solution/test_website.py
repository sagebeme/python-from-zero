"""My tests for Umoja's website. Run them with: python course.py run 72 test_website.py"""

import sys

import database
import pytest
from app import app
from fastapi.testclient import TestClient


@pytest.fixture
def client(tmp_path):
    """A visitor to the website, with a new database that belongs to this test alone."""
    path = str(tmp_path / "test.db")
    database.create_if_missing(path)

    def test_db():
        db = database.connect(path)
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[database.get_db] = test_db
    yield TestClient(app, follow_redirects=False)
    app.dependency_overrides.clear()


def test_home_shows_members_and_savings(client):
    """The first page has Halima's name and KES 1,500."""
    page = client.get("/")
    assert page.status_code == 200
    assert "Halima Yusuf" in page.text
    assert "KES 1,500" in page.text


def test_unknown_member(client):
    """/members/99 answers 404."""
    assert client.get("/members/99").status_code == 404


def test_join(client):
    """A good form answers 303 to /, and then the new name is on the first page."""
    answer = client.post("/join", data={"name": "Juma Ali", "phone": "0700000113"})
    assert answer.status_code == 303
    assert answer.headers["location"] == "/"
    assert "Juma Ali" in client.get("/").text


def test_join_with_a_number_we_have(client):
    """Halima's number again answers 422 with a kind message, and the new name is not on the first page."""
    answer = client.post("/join", data={"name": "Juma Ali", "phone": "0700000105"})
    assert answer.status_code == 422
    assert "We already have a member with this number." in answer.text
    assert "Juma Ali" not in client.get("/").text


if __name__ == "__main__":
    # The last two only make pytest quieter: no folder for its own notes, and no warning about FastAPI's helpers.
    sys.exit(pytest.main([__file__, "-q", "-p", "no:cacheprovider", "-W", "ignore::pytest.PytestAssertRewriteWarning"]))
