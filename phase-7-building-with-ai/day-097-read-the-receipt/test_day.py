"""Day 97: Read the Receipt."""

import base64
import json

import openai
import pydantic
import pytest

GOOD = {
    "shop": "DUKA LA MFANO",
    "date": "12/12/2026",
    "items": [
        {"name": "Sugar", "quantity": 2, "unit_price": 180, "amount": 360},
        {"name": "Bread", "quantity": 4, "unit_price": 70, "amount": 280},
    ],
    "total": 640,
}


@pytest.fixture
def client(ai):
    return openai.OpenAI(base_url=ai.url, api_key="practice", max_retries=0)


@pytest.fixture
def day(load):
    return load("receipt.py")


def changed(day, **changes):
    return day.Receipt.model_validate({**GOOD, **changes})


def test_data_url_holds_the_whole_picture(day, work):
    start, data = day.data_url("receipt.jpg").split(",")
    assert start == "data:image/jpeg;base64"
    assert base64.b64decode(data) == (work / "receipt.jpg").read_bytes()


def test_data_url_knows_png(day, work):
    (work / "scan.png").write_bytes(b"not really a picture")
    assert day.data_url("scan.png").startswith("data:image/png;base64,")


def test_data_url_refuses_other_files(day, work):
    (work / "notes.txt").write_text("private", encoding="utf-8")
    with pytest.raises(ValueError):
        day.data_url("notes.txt")


def test_picture_message(day):
    assert day.picture_message("Read this.", "data:image/png;base64,AAAA") == {
        "role": "user",
        "content": [
            {"type": "text", "text": "Read this."},
            {"type": "image_url", "image_url": {"url": "data:image/png;base64,AAAA"}},
        ],
    }


def test_read_receipt(day, client, ai):
    ai.say(json.dumps(GOOD))
    receipt = day.read_receipt(client, "practice", "receipt.jpg")
    assert receipt.total == 640 and receipt.items[1].name == "Bread"
    sent = ai.requests[0]
    assert sent["messages"][-1]["content"][1]["image_url"]["url"] == day.data_url("receipt.jpg")
    assert sent["response_format"]["type"] == "json_schema", "ask for data, not chat (Day 86)"


def test_a_reply_that_isnt_a_receipt(day, client, ai):
    ai.say("It's a lovely receipt from a shop.")
    with pytest.raises(pydantic.ValidationError):
        day.read_receipt(client, "practice", "receipt.jpg")


def test_a_right_receipt_has_no_problems(day):
    assert day.problems(changed(day)) == []


def test_a_wrong_total(day):
    assert day.problems(changed(day, total=460)) == ["The items add up to 640, but the total says 460."]


def test_a_wrong_line(day):
    bread = {**GOOD["items"][1], "amount": 230}
    assert day.problems(changed(day, items=[GOOD["items"][0], bread])) == [
        "Bread: 4 x 70 is 280, not 230.",
        "The items add up to 590, but the total says 640.",
    ]


def test_no_items(day):
    assert day.problems(changed(day, items=[])) == ["There are no items."]


def test_kata_fit(load):
    fit = load("kata.py").fit
    assert fit(4000, 3000) == (1000, 750)
    assert fit(3000, 4000) == (750, 1000)
    assert fit(440, 470) == (440, 470), "never make a picture bigger"
    assert fit(5000, 2, longest=1000) == (1000, 1)
