"""Day 36: The Second Saturday."""

from datetime import date, datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import pytest


def test_second_saturday(load):
    second_saturday = load("dates.py").second_saturday
    known = [(2026, 10, 10), (2026, 11, 14), (2026, 12, 12), (2027, 1, 9), (2027, 2, 13), (2027, 3, 13)]
    for year, month, day in known:
        assert second_saturday(year, month) == date(year, month, day)


def test_second_saturday_at_the_edges(load):
    second_saturday = load("dates.py").second_saturday
    assert second_saturday(2027, 5) == date(2027, 5, 8), "May 2027 starts on a Saturday, so the second one is the 8th"
    assert second_saturday(2026, 11) == date(2026, 11, 14), "November 2026 starts on a Sunday: the latest it can be"


def test_next_meeting(load):
    next_meeting = load("dates.py").next_meeting
    assert next_meeting(date(2027, 1, 1)) == date(2027, 1, 9)
    assert next_meeting(date(2027, 1, 9)) == date(2027, 1, 9), "on a meeting day, the answer is today"
    assert next_meeting(date(2027, 1, 10)) == date(2027, 2, 13)
    assert next_meeting(date(2026, 12, 13)) == date(2027, 1, 9), "after the December meeting comes January"


def test_read_date(load):
    read_date = load("dates.py").read_date
    assert read_date("12/01/27") == date(2027, 1, 12), "the day comes first in Kenya"
    assert type(read_date("12/12/26")) is date, "return a date, not a datetime: use .date()"
    with pytest.raises(ValueError):
        read_date("31/02/27")


def test_meeting_time_in(load):
    try:
        ZoneInfo("Africa/Nairobi")
    except ZoneInfoNotFoundError:
        pytest.fail("This computer has no list of time zones. Type: python -m pip install tzdata", pytrace=False)
    meeting_time_in = load("dates.py").meeting_time_in
    winter = meeting_time_in(date(2027, 1, 9), "Europe/London")
    assert isinstance(winter, datetime), "return a datetime"
    assert f"{winter:%Y-%m-%d %H:%M}" == "2027-01-09 11:00"
    summer = meeting_time_in(date(2027, 7, 10), "Europe/London")
    assert f"{summer:%H:%M}" == "12:00", "in July the clocks in London are one hour ahead"
    assert f"{meeting_time_in(date(2027, 1, 9), 'Pacific/Auckland'):%Y-%m-%d %H:%M}" == "2027-01-10 00:00"


def test_kata_how_many_years(load):
    full_years = load("kata.py").full_years
    start = date(2007, 11, 10)
    assert full_years(start, date(2026, 11, 9)) == 18, "the day before the birthday"
    assert full_years(start, date(2026, 11, 10)) == 19
    assert full_years(start, date(2027, 1, 5)) == 19
    assert full_years(start, start) == 0
    assert full_years(date(2008, 2, 29), date(2027, 2, 28)) == 18, "someone who joined on 29 February"
