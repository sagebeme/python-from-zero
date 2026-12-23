# Three payments: 500, 1,500 and 700. The total should be KES 2,700, but it isn't.
# Put breakpoint() on a line of its own under `match = ...`, run it, and look inside. Then mend the program,
# and take the breakpoint() out again.
import re

MESSAGES = [
    "Confirmed. You have received Ksh500.00 from HALIMA YUSUF",
    "Confirmed. You have received Ksh1,500.00 from KEVIN MUTUA",
    "Confirmed. You have received Ksh700.00 from NJERI KAMAU",
]

total = 0
for message in MESSAGES:
    match = re.search(r"Ksh([\d,]+)", message)
    total = total + int(match.group(1).replace(",", ""))
print(f"Total: KES {total:,}")
