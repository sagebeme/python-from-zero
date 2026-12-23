import re


def strange_numbers(summary: str, facts: set[int]) -> list[int]:
    """Return the numbers in `summary` that aren't in `facts`, in the order they come.

    1,500 is one number. Numbers written as words ("three") aren't found.
    """
    numbers = [int(number.replace(",", "")) for number in re.findall(r"\d+(?:,\d{3})*", summary)]
    return [number for number in numbers if number not in facts]
