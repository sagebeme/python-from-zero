from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

SATURDAY = 5  # weekday() counts from Monday, which is 0


def second_saturday(year, month):
    """Return the date of the second Saturday of that month."""


def next_meeting(today):
    """Return the date of the first meeting on or after `today`. On a meeting day, that's `today` itself."""


def read_date(text):
    """Return the date in an M-Pesa message: "12/01/27" is 12 January 2027. Raises ValueError if it isn't a date."""


def meeting_time_in(day, zone):
    """Return the start of the meeting on `day`, 14:00 in Kenya, as a datetime in another time zone.

    zone: a name such as "Europe/London".
    """


def main():
    """Print the next meeting, counted from today. Only here does the program look at the calendar."""
    today = date.today()
    meeting = next_meeting(today)
    print(f"Next meeting: {meeting}, in {(meeting - today).days} days")


if __name__ == "__main__":
    main()
