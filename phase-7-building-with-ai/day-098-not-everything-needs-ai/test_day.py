"""Day 98: Not Everything Needs AI."""

import json

import openai
import pytest

MEMBERS = ["Halima Yusuf", "Kevin Mutua", "Njeri Kamau", "Achieng Were"]


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("private.py")


def test_full_names_and_first_names_get_one_label(day):
    text, labels = day.hide("Halima Yusuf is here. Thank HALIMA, and Njeri.", MEMBERS)
    assert text == "[PERSON-1] is here. Thank [PERSON-1], and [PERSON-2]."
    assert labels == {"[PERSON-1]": "Halima Yusuf", "[PERSON-2]": "Njeri Kamau"}


def test_only_whole_words_are_names(day):
    text, labels = day.hide("Halimas and Kevinson aren't members. We were late.", MEMBERS)
    assert text == "Halimas and Kevinson aren't members. We were late."
    assert labels == {}


def test_phone_numbers(day):
    text, labels = day.hide("Call 0700000105, +254 700 000 104 or 0700000105. Pay 500.", [])
    assert text == "Call [PHONE-1], [PHONE-2] or [PHONE-1]. Pay 500."
    assert labels == {"[PHONE-1]": "0700000105", "[PHONE-2]": "+254 700 000 104"}


def test_put_back(day):
    labels = {"[PERSON-1]": "Halima Yusuf", "[PERSON-10]": "Zawadi Ali", "[PHONE-1]": "0700000105"}
    text = "[PERSON-10] and [PERSON-1]: [PHONE-1]. [PERSON-1]!"
    assert day.put_back(text, labels) == "Zawadi Ali and Halima Yusuf: 0700000105. Halima Yusuf!"


def test_nothing_private_is_sent(day, client, ai):
    ai.say("Habari [PERSON-1]! Your number is [PHONE-1].")
    answer = day.ask_privately(client, "practice", "Greet Kevin, 0700000104.", MEMBERS)
    sent = json.dumps(ai.requests[0])
    assert "Greet" in sent
    assert "Kevin" not in sent and "0700000104" not in sent, "a name or number left the computer"
    assert answer == "Habari Kevin Mutua! Your number is 0700000104."


@pytest.mark.parametrize(
    ("answers", "wanted"),
    [
        ((True, True, True, True, True), "Use plain code."),
        ((False, True, False, True, True), "A person decides. AI may only prepare."),
        ((False, False, False, True, True), "Don't use AI for this."),
        ((False, False, True, True, True), "Hide the private data, or use a model on your own computer."),
        ((False, False, True, True, False), "AI is fine. Check its answers."),
        ((False, False, True, False, True), "AI is fine. Check its answers."),
    ],
)
def test_advice(day, answers, wanted):
    assert day.advice(day.Task(*answers)) == wanted


def test_kata_right_by_group(load):
    right_by_group = load("kata.py").right_by_group
    marks = [
        {"group": "English", "right": True},
        {"group": "Kiswahili", "right": False},
        {"group": "English", "right": True},
        {"group": "Kiswahili", "right": True},
    ]
    assert right_by_group(marks) == {"English": 1.0, "Kiswahili": 0.5}
    assert right_by_group([]) == {}
