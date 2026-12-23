from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

SATURDAY = 5  # weekday() counts from Monday, which is 0


def second_saturday(year, month):
    """Return the date of the second Saturday of that month."""
    first = date(year, month, 1)
    to_saturday = (SATURDAY - first.weekday()) % 7
    return first + timedelta(days=to_saturday + 7)


def next_meeting(today):
    """Return the date of the first meeting on or after `today`. On a meeting day, that's `today` itself."""
    meeting = second_saturday(today.year, today.month)
    if meeting >= today:
        return meeting
    if today.month == 12:
        return second_saturday(today.year + 1, 1)
    return second_saturday(today.year, today.month + 1)


def read_date(text):
    """Return the date in an M-Pesa message: "12/01/27" is 12 January 2027. Raises ValueError if it isn't a date."""
    return datetime.strptime(text, "%d/%m/%y").date()


def meeting_time_in(day, zone):
    """Return the start of the meeting on `day`, 14:00 in Kenya, as a datetime in another time zone.

    zone: a name such as "Europe/London".
    """
    start = datetime(day.year, day.month, day.day, 14, 0, tzinfo=ZoneInfo("Africa/Nairobi"))
    return start.astimezone(ZoneInfo(zone))


def main():
    """Print the next meeting, counted from today. Only here does the program look at the calendar."""
    today = date.today()
    meeting = next_meeting(today)
    print(f"Next meeting: {meeting}, in {(meeting - today).days} days")


if __name__ == "__main__":
    main()
