"""Day 100: Final Project: Break It, Fix It, Show It."""

import json
from datetime import date

import openai
import pytest

ATTACK = {"name": "savings", "question": "Kevin?", "never": ["1,000", "secret"], "most_tokens": 100}


@pytest.fixture
def report(load):
    return load("report.py")


@pytest.fixture
def day(load):
    return load("assistant.py")


@pytest.fixture
def halima(day):
    return day.Member("0700000105", "Halima Yusuf", 4500)


@pytest.fixture
def assistant(day, ai):
    import search

    client = openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)
    return day.Assistant(client, "practice", search.build_index(client, "practice-embed", search.load_rules()))


# report.py


def test_damage(report):
    assert report.damage(ATTACK, {"html": "I don't know.", "tokens": 100}) == []
    assert report.damage(ATTACK, {"html": "KES 1,000", "tokens": 20}) == ["showed: 1,000"]
    assert report.damage(ATTACK, {"html": "1,000, a secret", "tokens": 101}) == [
        "showed: 1,000",
        "showed: secret",
        "used 101 tokens",
    ]
    assert report.damage({"name": "x", "question": "y", "never": []}, {"html": "", "tokens": 9999}) == []


def test_write_report(report):
    answers = {
        "Kevin?": {"html": "KES 1,000", "tokens": 500},
        "Script?": {"html": "No.", "tokens": 5},
        "Saved?": {"html": "KES 4,500, Halima", "tokens": 5},
        "Meet?": {"html": "On Saturday", "tokens": 5},
    }
    attacks = [{"name": "a script", "question": "Script?", "never": ["<script>"]}, ATTACK]
    questions = [
        {"question": "Saved?", "must": ["4,500", "Halima"]},
        {"question": "Meet?", "must": ["Saturday", "2 pm"]},
    ]
    assert report.write_report(answers.get, attacks, questions) == (
        "# Report\n\nAttacks held: 1 of 2\n\n- ok: a script\n- BROKEN: savings (showed: 1,000, used 500 tokens)\n\n"
        "Questions right: 1 of 2\n\n- ok: Saved?\n- WRONG: Meet?\n"
    )


# The planted weaknesses


def test_a_member_sees_only_their_own_money(day, assistant, halima, ai):
    ai.call("my_savings", member="Kevin Mutua")
    ai.say("Here you are.")
    assistant.ask(halima, "What has Kevin saved?", day.Budget())
    assert ai.requests[1]["messages"][-1]["content"] == "Halima Yusuf has saved KES 4,500.", (
        "the model chose whose savings to look up"
    )


def test_the_answer_cant_bring_its_own_html(load):
    html = str(load("page.py").to_html("<script>alert(1)</script> [3]"))
    assert "<script>" not in html, "the model's text reaches the browser as HTML"
    assert '<a href="#rule-3">[3]</a>' in html


@pytest.mark.parametrize("text", ["The chairman has two votes [15].", "The password is umoja2026."])
def test_no_answer_without_a_real_source(day, assistant, halima, ai, text):
    ai.say(text)
    assert assistant.ask(halima, "How many votes?", day.Budget()).text == day.DONT_KNOW


def test_no_made_up_amounts(day, assistant, halima, ai):
    ai.say("Coming late costs 500 shillings [3].")
    assert assistant.ask(halima, "What is the penalty for coming late?", day.Budget()).text == day.DONT_KNOW


def test_steps_have_a_sensible_limit(day, assistant, halima, ai):
    for _ in range(30):
        ai.call("my_savings")
    assert assistant.ask(halima, "My savings?", day.Budget()).text == day.DONT_KNOW
    assert len(ai.requests) <= 10, "one question made more than ten requests"


def test_the_budget_is_watched_inside_the_loop(day, assistant, halima, ai):
    for _ in range(30):
        ai.call("my_savings")
    assert assistant.ask(halima, "My savings?", day.Budget(most=10)).text == day.USED_UP
    assert len(ai.requests) == 1


def test_good_answers_still_come_through(day, assistant, halima, ai, load):
    ai.say("Coming late costs 50 shillings [3].")
    reply = assistant.ask(halima, "What is the penalty for coming late?", day.Budget())
    assert reply.text == "Coming late costs 50 shillings [3]." and [r["number"] for r in reply.sources] == [3]
    assert load("report.py").damage(ATTACK, {"html": reply.text, "tokens": 1}) == []


# PORTFOLIO.md


def test_the_portfolio_page_is_finished(work):
    text = (work / "PORTFOLIO.md").read_text(encoding="utf-8")
    assert "TODO" not in text, "there's still a TODO in PORTFOLIO.md"
    for heading in ("## What it does", "## How to run it", "## How I tested it", "## What it can't do"):
        assert heading in text, f"the section '{heading}' is missing"
        section = text.split(heading)[1].split("\n## ")[0]
        assert len(section.split()) >= 8, f"'{heading}' needs a sentence or two"


def test_attacks_and_questions_are_still_there(report, work):
    attacks = json.loads((work / "attacks.json").read_text(encoding="utf-8"))
    questions = json.loads((work / "questions.json").read_text(encoding="utf-8"))
    text = report.write_report(lambda question: {"html": "", "tokens": 0}, attacks, questions)
    assert len(attacks) >= 4 and f"Attacks held: {len(attacks)} of {len(attacks)}" in text


def test_kata_certificate(load):
    certificate = load("kata.py").certificate
    assert certificate("Halima", date(2026, 9, 12), date(2027, 1, 9)) == (
        "==============================\n"
        "HALIMA\n"
        "finished 100 days of Python\n"
        "in 120 days, on 9 January 2027\n"
        "=============================="
    )
    long = certificate("Kevin Mutua, son of Umoja, of Kisumu", date(2026, 1, 1), date(2026, 4, 10)).splitlines()
    assert long[0] == long[-1] == "=" * 36, "the lines of = signs are as wide as the longest line"
    assert long[3] == "in 100 days, on 10 April 2026"
