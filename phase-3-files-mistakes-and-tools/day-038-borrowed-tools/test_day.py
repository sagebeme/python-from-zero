"""Day 38: Borrowed Tools."""


def test_describe(load):
    describe = load("where.py").describe
    assert describe("/usr", "/usr") == "the computer's own Python"
    assert describe("/course/trial", "/usr") == "in a virtual environment: /course/trial"


def test_clean_name(load):
    clean_name = load("needs.py").clean_name
    assert clean_name(" Jinja2 ") == "jinja2"
    assert clean_name("python_multipart") == "python-multipart"


def test_read_requirements(load):
    read_requirements = load("needs.py").read_requirements
    assert read_requirements("needs.txt") == {"requests": "2.34.2", "jinja2": "3.1.6", "python-multipart": "0.0.37"}


def test_read_requirements_skips_the_rest(load, work):
    read_requirements = load("needs.py").read_requirements
    (work / "small.txt").write_text("# old==1.0\n\npytest\nruff == 0.17.8\n", encoding="utf-8")
    assert read_requirements("small.txt") == {"ruff": "0.17.8"}


def test_version_key(load):
    version_key = load("needs.py").version_key
    assert version_key("3.1.10") == (3, 1, 10)
    assert max(["3.1.9", "3.1.10", "3.0.99"], key=version_key) == "3.1.10"


def test_to_install(load):
    to_install = load("needs.py").to_install
    needs = {"ruff": "0.17.8", "pandas": "3.1.2", "openai": "3.76.1"}
    installed = {"pandas": "3.1.2", "ruff": "0.9.0", "pip": "26.1"}
    assert to_install(needs, installed) == ["openai==3.76.1", "ruff==0.17.8"]
    assert to_install(needs, needs) == []


def test_kata_almost_the_right_name(load):
    did_you_mean = load("kata.py").did_you_mean
    known = ["requests", "pandas", "matplotlib", "openpyxl"]
    assert did_you_mean("requets", known) == "requests"
    assert did_you_mean("reqeusts", known) == "requests"
    assert did_you_mean("matplotlab", known) == "matplotlib"
    assert did_you_mean("pandas", known) is None, "the right name isn't suspicious"
    assert did_you_mean("fastapi", known) is None, "it doesn't look like any of them"
