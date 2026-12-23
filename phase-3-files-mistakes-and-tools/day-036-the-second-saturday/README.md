# Day 36: The Second Saturday

## The brief

Umoja meets on the second Saturday of each month at 14:00. Kevin came on the third one. Wanjiku's cousin, who joins by phone from London, was three hours late. "Can't the computer tell us?" asks Njeri.

It can, but dates are full of traps: months have different lengths, December is followed by another year, and two o'clock isn't two o'clock everywhere.

## What you'll use

The module **`datetime`** has a type for a day, **`date`**, and one for a length of time, **`timedelta`**. With them you can do sums:

```python
from datetime import date, timedelta

meeting = date(2027, 1, 9)
print(meeting)
print(meeting + timedelta(days=35))
print((meeting - date(2026, 12, 12)).days)
print(meeting > date(2026, 12, 31))
```

```output
2027-01-09
2027-02-13
28
True
```

Python knows how long each month is. One date minus another gives a `timedelta`, and its `.days` is a number. Later dates are "greater".

**`weekday()`** gives the day of the week as a number. Monday is 0 and Saturday is **5**:

```python
from datetime import date

first = date(2027, 1, 1)
print(first.weekday())
print((5 - first.weekday()) % 7)
```

```output
4
1
```

1 January 2027 is a Friday. How many days until Saturday? `5 - 4` is 1. If the month starts on a Sunday, `5 - 6` is -1, which makes no sense, and `% 7` turns it into 6. (`%` gives what's left after dividing, Day 4. It's made for things that go round, like weeks.)

### Dates and text

**`strftime`** makes text from a date. **`strptime`** makes a `datetime` from text (think of the **f** as "format" and the **p** as "parse", which means read). A `datetime` is a day *and* a time; `.date()` keeps only the day.

```python
from datetime import date, datetime

print(date(2027, 1, 9).strftime("%A %d %B %Y"))
print(datetime.strptime("09/01/27", "%d/%m/%y").date())
print(date.fromisoformat("2027-01-09"))
```

```output
Saturday 09 January 2027
2027-01-09
2027-01-09
```

`%d` is the day, `%m` the month as a number, `%y` the year with two digits and `%Y` with four, `%H:%M` hours and minutes. You must tell Python the order. `01/02/27` is 1 February in Kenya and January 2 in America, and nobody can tell by looking. When *you* choose, write `2027-01-09`: everyone reads it the same way, and it sorts correctly (Day 30).

### Time zones

Kenya is on East Africa Time all year, three hours ahead of UTC, the world's common clock. **`ZoneInfo`** knows the rules of each place, summer time included:

```python
from datetime import datetime
from zoneinfo import ZoneInfo

start = datetime(2027, 1, 9, 14, 0, tzinfo=ZoneInfo("Africa/Nairobi"))
print(start)
print(start.astimezone(ZoneInfo("UTC")))
```

```output
2027-01-09 14:00:00+03:00
2027-01-09 11:00:00+00:00
```

Both lines are the same moment. `+03:00` says how far that clock is ahead of UTC.

**On Windows** Python may find no list of time zones, and stops with `ZoneInfoNotFoundError`. Add the list once. Day 38 explains this command:

```bash
python -m pip install tzdata
```

### What day is it today?

`date.today()` tells you. But a function that asks this itself gives another answer tomorrow, so you can't check it. Pass today's date **in**, as in `next_meeting(today)`. Then you can ask about any day you like, and only `main()` looks at the calendar.

## Predict first

```python
from datetime import date, timedelta

day = date(2027, 2, 27)
print(day + timedelta(days=2))
print(date(2028, 2, 27) + timedelta(days=2))
```

<details>
<summary>What it prints</summary>

```output
2027-03-01
2028-02-29
```

2028 is a leap year, with 29 days in February. Python knows that. Your own sum with "30 days in a month" wouldn't.

</details>

## Steps

1. `dates.py`, `second_saturday(year, month)`: start from the first of the month, go to the first Saturday, add a week.
2. `next_meeting(today)`: this month's meeting, or next month's if it's over. On the meeting day itself the answer is that day. Mind December.
3. `read_date(text)`: turn `12/01/27` into a `date`, day first.
4. `meeting_time_in(day, zone)`: the meeting starts at 14:00 in Nairobi. Return that moment in another time zone.
5. Check your work. The first command uses today's real date:

   ```bash
   python course.py run 36 dates.py
   python course.py test 36
   ```

## The kata: How Many Years?

In `kata.py`, `full_years(start, today)` returns how many whole years have passed, as with a birthday. The day before counts as one year less. Don't divide days by 365: leap years would spoil it.

## When you're stuck

- **`ValueError: time data ... does not match format`**: the pattern and the text differ. Compare them piece by piece, also the `/`.
- **`ValueError: month must be in 1..12`**: you added 1 to December. (Newer versions add a few words to this message.)
- **`TypeError: can't compare datetime.datetime to datetime.date`**: one has a time and the other hasn't. Use `.date()`.
- **The answer is one week too early**: you found the first Saturday. Add 7 days.
- **`second_saturday` is wrong when the month starts on a Saturday or Sunday**: is the `% 7` there, around the whole subtraction?

## Check yourself

1. Which dates can a second Saturday fall on?
2. Why does `next_meeting` get `today` from outside?
3. The meeting is at 14:00 in Kenya. Is it always 11:00 in London?

<details>
<summary>Answers</summary>

1. From the 8th to the 14th. A good way to check your answers.
2. So that you can test it with any date, and get the same answer every time.
3. No. In summer the clocks in London are one hour ahead, and it's 12:00. Kenya doesn't change its clocks. Let `ZoneInfo` work it out.

</details>

## Sources

- [Python documentation: `datetime`](https://docs.python.org/3/library/datetime.html)
- [Python documentation: `zoneinfo`](https://docs.python.org/3/library/zoneinfo.html)
