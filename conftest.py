"""What every day's tests share.

work   a copy of the folder being tested: the day's starter/ (yours), or solution/ when COURSE_TARGET=solution.
       Each test gets a new copy, so a test can never spoil your files
run    run("hello.py", "arg", stdin="5\\n") runs a file the way you do, and gives back what it printed
load   load("members.py") opens a file as a module, to call its functions
change change("meeting.py", "members", 10) gives a name another value in the copy, to see whether it's really used
run_their_tests, check_their_tests
       run the tests you wrote, against right code and against code with mistakes put in (Days 43-54)
ai     the practice AI (Days 81-100). See tools/practice_ai.py
"""

import json
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from importlib import import_module, invalidate_caches
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent / "tools"))
sys.dont_write_bytecode = True


def pytest_configure(config):
    config.addinivalue_line("markers", "passes_on_starter: may pass before you've written anything")


@dataclass
class Result:
    """What a program did: `out` is what it printed, `err` its error messages, `code` 0 if it ended well."""

    out: str
    err: str
    code: int

    @property
    def lines(self) -> list[str]:
        """The printed lines, without spaces at the ends and without empty lines."""
        return [line.strip() for line in self.out.splitlines() if line.strip()]

    def ok(self) -> "Result":
        """Fail the test with the program's own error message if it crashed."""
        assert self.code == 0, f"The program stopped with an error:\n{self.err}"
        return self


@pytest.fixture
def work(request, tmp_path) -> Path:
    which = os.environ.get("COURSE_TARGET", "starter")
    folder = tmp_path / "work"
    ignore = shutil.ignore_patterns("__pycache__", "*.db")
    shutil.copytree(Path(request.path).parent / which, folder, ignore=ignore)
    return folder


@pytest.fixture
def run(work):
    def run(file: str, *args: str, stdin: str = "", timeout: float = 30, **env: str) -> Result:
        command = [sys.executable, "-B", file, *args]
        settings = {**os.environ, "PYTHONUTF8": "1", "MPLBACKEND": "Agg", **env}
        try:
            p = subprocess.run(
                command, cwd=work, input=stdin, capture_output=True, text=True, encoding="utf-8",
                timeout=timeout, env=settings,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            pytest.fail(f"{file} was still running after {timeout:.0f} seconds. Is there a loop that never ends?")
        return Result(p.stdout, p.stderr, p.returncode)

    return run


@pytest.fixture
def change(work):
    def change(file: str, name: str, value: object) -> None:
        path = work / file
        line = re.compile(rf"^{name} *=.*$", re.M)
        code, found = line.subn(lambda _: f"{name} = {value}", path.read_text(encoding="utf-8"), count=1)
        assert found, f"{file} needs a line that starts with: {name} ="
        path.write_text(code, encoding="utf-8")

    return change


@pytest.fixture
def load(work, monkeypatch):
    monkeypatch.chdir(work)
    monkeypatch.syspath_prepend(str(work))
    monkeypatch.setenv("MPLBACKEND", "Agg")

    def forget():
        for name, module in list(sys.modules.items()):
            if str(getattr(module, "__file__", None) or "").startswith(str(work)):
                del sys.modules[name]

    def load(file: str):
        invalidate_caches()
        forget()
        return import_module(file.removesuffix(".py").replace("/", "."))

    yield load
    forget()


@pytest.fixture
def run_their_tests(work):
    def run_their_tests(file: str, folder: Path = work) -> subprocess.CompletedProcess:
        """Run the learner's test file in `folder` with pytest, away from the course's own settings."""
        (folder / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
        options = ["-q", "-x", "--tb=short", "-p", "no:cacheprovider", "--basetemp", str(folder.parent / "inner")]
        env = {k: v for k, v in os.environ.items() if k not in ("PYTEST_ADDOPTS", "COURSE_REPORT")}
        env |= {"PYTHONUTF8": "1", "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"}  # without other plugins, it starts faster
        command = [sys.executable, "-B", "-m", "pytest", file, *options]
        try:
            return subprocess.run(
                command, cwd=folder, env=env, capture_output=True, text=True, encoding="utf-8", timeout=60
            )
        except subprocess.TimeoutExpired:
            pytest.fail(f"{file} was still running after 60 seconds. Is there a loop that never ends?")

    return run_their_tests


@pytest.fixture
def check_their_tests(request, work, run_their_tests):
    def check_their_tests(file: str, code_file: str, mistakes: dict[str, tuple[str, str]]) -> None:
        """The tests in `file` must pass with our right `code_file`, and fail with each mistake put into it.

        `mistakes` maps a description to (what the right code says, what the wrong code says instead).
        """
        right = (Path(request.path).parent / "solution" / code_file).read_text(encoding="utf-8")
        (work / code_file).write_text(right, encoding="utf-8")
        p = run_their_tests(file)
        if p.returncode == 5:
            pytest.fail(f"There are no tests in {file} yet. A test is a function whose name starts with test_", False)
        if p.returncode != 0:
            pytest.fail(f"{code_file} is right here, but your tests in {file} don't pass:\n{p.stdout}{p.stderr}", False)
        missed = []
        for mistake, (old, new) in mistakes.items():
            assert old in right, f"the course has a mistake: {old!r} isn't in {code_file}"
            (work / code_file).write_text(right.replace(old, new), encoding="utf-8")
            if run_their_tests(file).returncode == 0:
                missed.append(f"  - {mistake}")
        if missed:
            said = f"We put mistakes into {code_file}, and your tests in {file} still passed. They didn't notice:\n"
            pytest.fail(said + "\n".join(missed), False)

    return check_their_tests


@pytest.fixture
def ai(monkeypatch):
    from practice_ai import PracticeAI

    server = PracticeAI()
    for name, value in server.settings().items():
        monkeypatch.setenv(name, value)
    yield server
    server.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Write each test's outcome to the file named by COURSE_REPORT, for tools/verify.py."""
    report = (yield).get_result()
    path = os.environ.get("COURSE_REPORT")
    if path and (report.when == "call" or report.outcome != "passed"):
        entry = {
            "nodeid": item.nodeid,
            "outcome": report.outcome,
            "when": report.when,
            "passes_on_starter": item.get_closest_marker("passes_on_starter") is not None,
        }
        with open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
