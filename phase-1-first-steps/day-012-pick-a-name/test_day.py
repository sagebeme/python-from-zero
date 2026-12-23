"""Day 12: Pick a Name.

Luck makes tests unsteady. So these tests choose the seed themselves, or check what must be true whatever comes up.
"""

import random
import re
import runpy

import pytest


@pytest.fixture
def play(work, capsys):
    """Run a file with a chosen seed, and give back the lines it printed."""

    def play(file, seed):
        random.seed(seed)
        runpy.run_path(str(work / file), run_name="__main__")
        return [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]

    return play


def test_host_is_one_of_the_four(play):
    hosts = set()
    for seed in range(100):
        lines = play("host.py", seed)
        assert len(lines) == 1, "one line each time, with one host"
        assert lines[0].endswith(" hosts the June meeting."), f"it printed: {lines[0]}"
        hosts.add(lines[0].removesuffix(" hosts the June meeting."))
    assert hosts == {"Halima", "Kevin", "Zawadi", "Musa"}, "in 100 runs, each of the four should come up"


def test_draw_can_be_repeated(run):
    first = run("draw.py", stdin="2027\n").ok().out
    assert " gets the first loan." in first
    assert run("draw.py", stdin="2027\n").ok().out == first, "the same number should give the same member"


def test_draw_uses_the_seed(run):
    for seed in [1, 7, 2027]:
        wanted = random.Random(seed).randint(1, 12)
        assert f"Member {wanted} gets the first loan." in run("draw.py", stdin=f"{seed}\n").ok().out, (
            f"with the seed {seed} as an int, one randint(1, 12) gives {wanted}"
        )


def test_guess_from_below(run):
    out = run("guess.py", stdin="".join(f"{n}\n" for n in range(1, 21))).ok().out
    needed = re.search(r"Right\. You needed (\d+) guesses\.", out)
    assert needed, "the test guessed 1, 2, 3 and so on up to 20. One of them must be right"
    assert out.count("Too low.") == int(needed[1]) - 1, "every guess before the right one was too low"
    assert "Too high." not in out


def test_guess_from_above(run):
    out = run("guess.py", stdin="".join(f"{n}\n" for n in range(20, 0, -1))).ok().out
    needed = re.search(r"Right\. You needed (\d+) guesses\.", out)
    assert needed, "the test guessed 20, 19, 18 and so on down to 1. One of them must be right"
    assert out.count("Too high.") == int(needed[1]) - 1, "every guess before the right one was too high"
    assert "Too low." not in out


def test_guess_picks_a_new_secret(run):
    guesses = "".join(f"{n}\n" for n in range(1, 21))
    found = {re.search(r"needed (\d+)", run("guess.py", stdin=guesses).ok().out)[1] for _ in range(12)}
    assert len(found) > 1, "in 12 games the secret was always the same number"


def test_kata_a_hundred_tosses(play):
    seen = set()
    for seed in range(30):
        lines = play("kata.py", seed)
        assert len(lines) == 2, "two lines: one for heads and one for tails"
        heads, tails = re.fullmatch(r"Heads: (\d+)", lines[0]), re.fullmatch(r"Tails: (\d+)", lines[1])
        assert heads and tails, f"it printed: {lines}"
        assert int(heads[1]) + int(tails[1]) == 100, "heads and tails together should be 100"
        assert 20 <= int(heads[1]) <= 80, "a fair coin doesn't do that in 100 tosses"
        seen.add(heads[1])
    assert len(seen) > 1, "30 times a hundred tosses, and always the same number of heads"
