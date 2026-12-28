// Made by tools/sitedata.py from SYLLABUS.md and the lessons. Don't edit.
window.COURSE = {
 "phases": [
  {
   "phase": 1,
   "title": "First steps",
   "dir": "phase-1-first-steps",
   "learn": "storing values, text, numbers, asking questions, decisions, repeating, and reading error messages",
   "ends": "a calculator for the chama's meeting day",
   "first": 1,
   "last": 13
  },
  {
   "phase": 2,
   "title": "Functions and collections",
   "dir": "phase-2-functions-and-collections",
   "learn": "writing your own functions, and keeping many things in lists, tuples, dictionaries and sets",
   "ends": "a members' book you can search, sort and update",
   "first": 14,
   "last": 28
  },
  {
   "phase": 3,
   "title": "Files, mistakes and tools",
   "dir": "phase-3-files-mistakes-and-tools",
   "learn": "files, handling errors, modules, dates, packages, Git, commands with options, patterns and the debugger",
   "ends": "a program that turns a file of M-Pesa messages into a report",
   "first": 29,
   "last": 42
  },
  {
   "phase": 4,
   "title": "Code you can trust",
   "dir": "phase-4-code-you-can-trust",
   "learn": "automatic tests, classes, dataclasses, type hints, code checkers, generators and decorators",
   "ends": "a loan book with tests for every rule",
   "first": 43,
   "last": 54
  },
  {
   "phase": 5,
   "title": "Data and the internet",
   "dir": "phase-5-data-and-the-internet",
   "learn": "SQLite, HTTP, using an API, reading web pages, pandas, charts and Excel",
   "ends": "the chama's yearly report, with charts and a spreadsheet",
   "first": 55,
   "last": 66
  },
  {
   "phase": 6,
   "title": "Put it on the web",
   "dir": "phase-6-put-it-on-the-web",
   "learn": "web apps with FastAPI, forms, templates, logging in, permissions, secrets, payments and going online",
   "ends": "the chama's own website, where members see their savings",
   "first": 67,
   "last": 78
  },
  {
   "phase": 7,
   "title": "Building with AI",
   "dir": "phase-7-building-with-ai",
   "learn": "how language models work, calling one from Python, structured answers, search by meaning, tools, safety and testing",
   "ends": "the Umoja assistant, which answers from the chama's rules and records, and shows its source",
   "first": 79,
   "last": 100
  }
 ],
 "days": [
  {
   "day": 1,
   "phase": 1,
   "title": "Say Hello",
   "teaches": "running a program, `print`, comments, the order of lines",
   "dir": "phase-1-first-steps/day-001-say-hello",
   "files": [
    "fix_me.py",
    "hello.py",
    "kata.py",
    "meeting.py"
   ],
   "kata": "A Name Badge",
   "run": "python course.py run 1 hello.py"
  },
  {
   "day": 2,
   "phase": 1,
   "title": "Names for Values",
   "teaches": "variables, what `=` does, tracing a program on paper",
   "dir": "phase-1-first-steps/day-002-names-for-values",
   "files": [
    "fix_me.py",
    "kata.py",
    "meeting.py",
    "tracing.py"
   ],
   "kata": "Change Places",
   "run": "python course.py run 2 meeting.py"
  },
  {
   "day": 3,
   "phase": 1,
   "title": "Words and Sentences",
   "teaches": "strings, quotes, `len`, `upper`, f-strings",
   "dir": "phase-1-first-steps/day-003-words-and-sentences",
   "files": [
    "fix_me.py",
    "heading.py",
    "invitation.py",
    "kata.py"
   ],
   "kata": "A Badge for Anybody",
   "run": "python course.py run 3 invitation.py"
  },
  {
   "day": 4,
   "phase": 1,
   "title": "Count the Money",
   "teaches": "`int` and `float`, `//` and `%`, why money is kept in whole shillings",
   "dir": "phase-1-first-steps/day-004-count-the-money",
   "files": [
    "box.py",
    "fix_me.py",
    "kata.py",
    "share.py"
   ],
   "kata": "Notes from the Bank",
   "run": "python course.py run 4 box.py"
  },
  {
   "day": 5,
   "phase": 1,
   "title": "Ask the Treasurer",
   "teaches": "`input`, turning text into numbers with `int()`",
   "dir": "phase-1-first-steps/day-005-ask-the-treasurer",
   "files": [
    "collect.py",
    "fix_me.py",
    "greet.py",
    "kata.py",
    "loan.py"
   ],
   "kata": "How Late Is That?",
   "run": "python course.py run 5 collect.py"
  },
  {
   "day": 6,
   "phase": 1,
   "title": "Read the Red Text",
   "teaches": "tracebacks, `SyntaxError`, `NameError`, `TypeError`, `ValueError`",
   "dir": "phase-1-first-steps/day-006-read-the-red-text",
   "files": [
    "fix_name.py",
    "fix_syntax.py",
    "fix_type.py",
    "fix_value.py",
    "kata.py",
    "quiz.py"
   ],
   "kata": "One After the Other",
   "run": "python course.py run 6 fix_syntax.py"
  },
  {
   "day": 7,
   "phase": 1,
   "title": "It Depends",
   "teaches": "`if`, `elif`, `else`, comparing, indentation",
   "dir": "phase-1-first-steps/day-007-it-depends",
   "files": [
    "absence.py",
    "fix_me.py",
    "kata.py",
    "late.py",
    "loan.py"
   ],
   "kata": "The Right Greeting",
   "run": "python course.py run 7 late.py"
  },
  {
   "day": 8,
   "phase": 1,
   "title": "This and That",
   "teaches": "`and`, `or`, `not`, `True` and `False`, `in`",
   "dir": "phase-1-first-steps/day-008-this-and-that",
   "files": [
    "fix_me.py",
    "kata.py",
    "loan.py",
    "message.py",
    "vote.py"
   ],
   "kata": "The 29th of February",
   "run": "python course.py run 8 message.py"
  },
  {
   "day": 9,
   "phase": 1,
   "title": "Until It's Right",
   "teaches": "`while`, `break`, loops that never end",
   "dir": "phase-1-first-steps/day-009-until-its-right",
   "files": [
    "came.py",
    "fix_me.py",
    "goal.py",
    "kata.py"
   ],
   "kata": "The Open Box",
   "run": "python course.py run 9 came.py"
  },
  {
   "day": 10,
   "phase": 1,
   "title": "Once for Each",
   "teaches": "`for`, `range`, adding up in a loop",
   "dir": "phase-1-first-steps/day-010-once-for-each",
   "files": [
    "fix_me.py",
    "kata.py",
    "payments.py",
    "plan.py"
   ],
   "kata": "Count the Vowels",
   "run": "python course.py run 10 payments.py"
  },
  {
   "day": 11,
   "phase": 1,
   "title": "Loops in Loops",
   "teaches": "nested loops, drawing tables with text",
   "dir": "phase-1-first-steps/day-011-loops-in-loops",
   "files": [
    "chairs.py",
    "fix_me.py",
    "kata.py",
    "table.py"
   ],
   "kata": "Everybody Shakes Hands",
   "run": "python course.py run 11 table.py"
  },
  {
   "day": 12,
   "phase": 1,
   "title": "Pick a Name",
   "teaches": "`import random`, a guessing game, choosing who hosts",
   "dir": "phase-1-first-steps/day-012-pick-a-name",
   "files": [
    "draw.py",
    "guess.py",
    "host.py",
    "kata.py"
   ],
   "kata": "A Hundred Tosses",
   "run": "python course.py run 12 guess.py"
  },
  {
   "day": 13,
   "phase": 1,
   "title": "Project: Meeting Day",
   "teaches": "everything in Phase 1: one meeting's money, checked and added up",
   "dir": "phase-1-first-steps/day-013-project-meeting-day",
   "files": [
    "cash.py",
    "kata.py",
    "meeting.py"
   ],
   "kata": "Dots to the Edge",
   "run": "python course.py run 13 meeting.py"
  },
  {
   "day": 14,
   "phase": 2,
   "title": "Write It Once",
   "teaches": "`def`, parameters, calling a function, docstrings",
   "dir": "phase-2-functions-and-collections/day-014-write-it-once",
   "files": [
    "fix_me.py",
    "kata.py",
    "receipt.py"
   ],
   "kata": "In a Frame",
   "run": ""
  },
  {
   "day": 15,
   "phase": 2,
   "title": "Return Is Not Print",
   "teaches": "`return`, `None`, using one function inside another",
   "dir": "phase-2-functions-and-collections/day-015-return-is-not-print",
   "files": [
    "fix_me.py",
    "kata.py",
    "loans.py"
   ],
   "kata": "The Fourth Month",
   "run": ""
  },
  {
   "day": 16,
   "phase": 2,
   "title": "The Usual Amount",
   "teaches": "default values, named arguments",
   "dir": "phase-2-functions-and-collections/day-016-the-usual-amount",
   "files": [
    "fix_me.py",
    "kata.py",
    "usual.py"
   ],
   "kata": "Dots in Between",
   "run": ""
  },
  {
   "day": 17,
   "phase": 2,
   "title": "Where Names Live",
   "teaches": "local and global names, why functions shouldn't change outside things",
   "dir": "phase-2-functions-and-collections/day-017-where-names-live",
   "files": [
    "fix_me.py",
    "kata.py",
    "money.py"
   ],
   "kata": "Same In, Same Out",
   "run": ""
  },
  {
   "day": 18,
   "phase": 2,
   "title": "The List of Members",
   "teaches": "lists, indexes, `append`, `remove`, `len`, `sum`, `max`",
   "dir": "phase-2-functions-and-collections/day-018-the-list-of-members",
   "files": [
    "changes.py",
    "kata.py",
    "members.py"
   ],
   "kata": "The Longest Name",
   "run": ""
  },
  {
   "day": 19,
   "phase": 2,
   "title": "One List, Two Names",
   "teaches": "references, copies, `is` and `==`, changing a list inside a function",
   "dir": "phase-2-functions-and-collections/day-019-one-list-two-names",
   "files": [
    "fix_me.py",
    "kata.py",
    "lists.py"
   ],
   "kata": "Two Weeks",
   "run": ""
  },
  {
   "day": 20,
   "phase": 2,
   "title": "Just These Three",
   "teaches": "slices, negative indexes, changing a list safely while looping, `enumerate`",
   "dir": "phase-2-functions-and-collections/day-020-just-these-three",
   "files": [
    "fix_me.py",
    "kata.py",
    "pieces.py"
   ],
   "kata": "Tables of Four",
   "run": ""
  },
  {
   "day": 21,
   "phase": 2,
   "title": "Pairs and Packets",
   "teaches": "tuples, unpacking, returning two things, `zip`",
   "dir": "phase-2-functions-and-collections/day-021-pairs-and-packets",
   "files": [
    "kata.py",
    "pairs.py"
   ],
   "kata": "Most and Least",
   "run": ""
  },
  {
   "day": 22,
   "phase": 2,
   "title": "Look It Up",
   "teaches": "dictionaries, `get`, `in`, looping over `items`, counting",
   "dir": "phase-2-functions-and-collections/day-022-look-it-up",
   "files": [
    "kata.py",
    "look_up.py"
   ],
   "kata": "Who Hosts Next?",
   "run": ""
  },
  {
   "day": 23,
   "phase": 2,
   "title": "A Table of Members",
   "teaches": "lists of dictionaries, dictionaries of lists, finding and grouping",
   "dir": "phase-2-functions-and-collections/day-023-a-table-of-members",
   "files": [
    "kata.py",
    "table.py"
   ],
   "kata": "Turn the Table",
   "run": ""
  },
  {
   "day": 24,
   "phase": 2,
   "title": "Who Is Missing?",
   "teaches": "sets, difference, intersection, removing duplicates",
   "dir": "phase-2-functions-and-collections/day-024-who-is-missing",
   "files": [
    "kata.py",
    "who.py"
   ],
   "kata": "All Five Vowels",
   "run": ""
  },
  {
   "day": 25,
   "phase": 2,
   "title": "Messy Names",
   "teaches": "`strip`, `split`, `join`, `replace`, cleaning phone numbers",
   "dir": "phase-2-functions-and-collections/day-025-messy-names",
   "files": [
    "clean.py",
    "kata.py"
   ],
   "kata": "Halima, Kevin and Njeri",
   "run": ""
  },
  {
   "day": 26,
   "phase": 2,
   "title": "Put Them in Order",
   "teaches": "`sorted`, `key`, `lambda`, ties and reverse",
   "dir": "phase-2-functions-and-collections/day-026-put-them-in-order",
   "files": [
    "fix_me.py",
    "kata.py",
    "order.py"
   ],
   "kata": "By Family Name",
   "run": ""
  },
  {
   "day": 27,
   "phase": 2,
   "title": "A List in One Line",
   "teaches": "list, dictionary and set comprehensions, and when not to use them",
   "dir": "phase-2-functions-and-collections/day-027-a-list-in-one-line",
   "files": [
    "kata.py",
    "short.py",
    "too_clever.py"
   ],
   "kata": "Everybody Shakes Hands",
   "run": ""
  },
  {
   "day": 28,
   "phase": 2,
   "title": "Project: The Members' Book",
   "teaches": "everything in Phase 2: join, pay, search and rank",
   "dir": "phase-2-functions-and-collections/day-028-project-the-members-book",
   "files": [
    "book.py",
    "kata.py",
    "main.py"
   ],
   "kata": "How Far Are We?",
   "run": "python course.py run 28 main.py"
  },
  {
   "day": 29,
   "phase": 3,
   "title": "Write It Down",
   "teaches": "`open`, `with`, reading and writing text, encodings",
   "dir": "phase-3-files-mistakes-and-tools/day-029-write-it-down",
   "files": [
    "fix_me.py",
    "kata.py",
    "minutes.txt",
    "notes.py"
   ],
   "kata": "Who Said Most?",
   "run": ""
  },
  {
   "day": 30,
   "phase": 3,
   "title": "Where Is That File?",
   "teaches": "folders, `pathlib`, relative and absolute paths",
   "dir": "phase-3-files-mistakes-and-tools/day-030-where-is-that-file",
   "files": [
    "archive.py",
    "kata.py",
    "papers/2026/2026-11.txt",
    "papers/2026/2026-12.txt",
    "papers/2027/2027-01.txt",
    "papers/shopping.txt",
    "where.py"
   ],
   "kata": "The Second Copy",
   "run": "python course.py run 30 where.py"
  },
  {
   "day": 31,
   "phase": 3,
   "title": "Rows and Columns",
   "teaches": "CSV with the `csv` module",
   "dir": "phase-3-files-mistakes-and-tools/day-031-rows-and-columns",
   "files": [
    "kata.py",
    "payments.csv",
    "payments.py"
   ],
   "kata": "The Other Comma",
   "run": ""
  },
  {
   "day": 32,
   "phase": 3,
   "title": "Save the Whole Book",
   "teaches": "JSON, saving and loading a dictionary",
   "dir": "phase-3-files-mistakes-and-tools/day-032-save-the-whole-book",
   "files": [
    "book.json",
    "book.py",
    "kata.py"
   ],
   "kata": "Numbers Again",
   "run": ""
  },
  {
   "day": 33,
   "phase": 3,
   "title": "When Things Go Wrong",
   "teaches": "`try`, `except`, `else`, `finally`, catching only what you expect",
   "dir": "phase-3-files-mistakes-and-tools/day-033-when-things-go-wrong",
   "files": [
    "amounts.txt",
    "ask.py",
    "fix_me.py",
    "kata.py",
    "safe.py"
   ],
   "kata": "The First One That Works",
   "run": "python course.py run 33 ask.py"
  },
  {
   "day": 34,
   "phase": 3,
   "title": "Refuse Bad Input",
   "teaches": "`raise`, your own exception classes, checking at the door",
   "dir": "phase-3-files-mistakes-and-tools/day-034-refuse-bad-input",
   "files": [
    "kata.py",
    "loans.py"
   ],
   "kata": "Note It and Pass It On",
   "run": ""
  },
  {
   "day": 35,
   "phase": 3,
   "title": "Split It Up",
   "teaches": "modules, `import`, `if __name__ == \"__main__\"`, packages",
   "dir": "phase-3-files-mistakes-and-tools/day-035-split-it-up",
   "files": [
    "big.py",
    "kata.py",
    "main.py",
    "umoja/__init__.py",
    "umoja/money.py",
    "umoja/people.py"
   ],
   "kata": "Run or Borrowed?",
   "run": "python course.py run 35 big.py"
  },
  {
   "day": 36,
   "phase": 3,
   "title": "The Second Saturday",
   "teaches": "`datetime`, `timedelta`, reading and writing dates, time zones",
   "dir": "phase-3-files-mistakes-and-tools/day-036-the-second-saturday",
   "files": [
    "dates.py",
    "kata.py"
   ],
   "kata": "How Many Years?",
   "run": "python course.py run 36 dates.py"
  },
  {
   "day": 37,
   "phase": 3,
   "title": "Tools in the Box",
   "teaches": "`Counter`, `defaultdict`, `itertools`, `statistics`",
   "dir": "phase-3-files-mistakes-and-tools/day-037-tools-in-the-box",
   "files": [
    "kata.py",
    "summary.py"
   ],
   "kata": "Who Cooks Together?",
   "run": ""
  },
  {
   "day": 38,
   "phase": 3,
   "title": "Borrowed Tools",
   "teaches": "`pip`, `venv`, requirements files, choosing a package, what `uv` is",
   "dir": "phase-3-files-mistakes-and-tools/day-038-borrowed-tools",
   "files": [
    "kata.py",
    "needs.py",
    "needs.txt",
    "where.py"
   ],
   "kata": "Almost the Right Name",
   "run": "python course.py run 38 where.py"
  },
  {
   "day": 39,
   "phase": 3,
   "title": "Save Points",
   "teaches": "Git: `init`, `add`, `commit`, `diff`, `log`, going back",
   "dir": "phase-3-files-mistakes-and-tools/day-039-save-points",
   "files": [
    "first_save.txt",
    "gitignore.txt",
    "history.py",
    "kata.py",
    "throw_away.txt",
    "undo.txt"
   ],
   "kata": "A Message for Later",
   "run": ""
  },
  {
   "day": 40,
   "phase": 3,
   "title": "Commands with Options",
   "teaches": "`argparse`, exit codes, `sys.stderr`",
   "dir": "phase-3-files-mistakes-and-tools/day-040-commands-with-options",
   "files": [
    "check.py",
    "fine.py",
    "good.txt",
    "kata.py",
    "payments.txt"
   ],
   "kata": "Two Languages",
   "run": "python course.py run 40 check.py payments.txt > total.txt"
  },
  {
   "day": 41,
   "phase": 3,
   "title": "Read the Message",
   "teaches": "regular expressions with `re`, and the debugger with `breakpoint()`",
   "dir": "phase-3-files-mistakes-and-tools/day-041-read-the-message",
   "files": [
    "fix_me.py",
    "kata.py",
    "messages.py"
   ],
   "kata": "Is It a Phone Number?",
   "run": "python course.py run 41 fix_me.py"
  },
  {
   "day": 42,
   "phase": 3,
   "title": "Project: The Statement Reader",
   "teaches": "everything in Phase 3: messages in, report out, bad lines set aside",
   "dir": "phase-3-files-mistakes-and-tools/day-042-project-the-statement-reader",
   "files": [
    "kata.py",
    "messages.txt",
    "reader.py",
    "report.py",
    "statement.py"
   ],
   "kata": "The Biggest Day",
   "run": "python course.py run 42 statement.py messages.txt"
  },
  {
   "day": 43,
   "phase": 4,
   "title": "Prove It",
   "teaches": "pytest, `assert`, running your own tests, what makes a good one",
   "dir": "phase-4-code-you-can-trust/day-043-prove-it",
   "files": [
    "chama.py",
    "kata.py",
    "savers.py",
    "shares.py",
    "test_chama.py",
    "test_shares.py"
   ],
   "kata": "Three Sleepy Tests",
   "run": "python course.py run 43 test_chama.py"
  },
  {
   "day": 44,
   "phase": 4,
   "title": "At the Edges",
   "teaches": "edge cases, `parametrize`, `pytest.raises`, fixtures, `tmp_path`",
   "dir": "phase-4-code-you-can-trust/day-044-at-the-edges",
   "files": [
    "book.py",
    "borrow.py",
    "kata.py",
    "test_book.py",
    "test_borrow.py"
   ],
   "kata": "The Six Numbers",
   "run": "python course.py run 44 test_borrow.py"
  },
  {
   "day": 45,
   "phase": 4,
   "title": "Test First",
   "teaches": "red, green, tidy: writing the test before the code",
   "dir": "phase-4-code-you-can-trust/day-045-test-first",
   "files": [
    "kata.py",
    "rota.py",
    "test_kata.py",
    "test_rota.py",
    "test_votes.py",
    "votes.py"
   ],
   "kata": "Make It Green",
   "run": "python course.py run 45 test_votes.py"
  },
  {
   "day": 46,
   "phase": 4,
   "title": "Data That Does Things",
   "teaches": "classes, `__init__`, `self`, methods",
   "dir": "phase-4-code-you-can-trust/day-046-data-that-does-things",
   "files": [
    "fix_me.py",
    "fund.py",
    "kata.py",
    "member.py"
   ],
   "kata": "The Food Queue",
   "run": ""
  },
  {
   "day": 47,
   "phase": 4,
   "title": "An Account That Can't Go Wrong",
   "teaches": "keeping a class's rules, `_private`, `@property`",
   "dir": "phase-4-code-you-can-trust/day-047-an-account-that-cant-go-wrong",
   "files": [
    "account.py",
    "kata.py"
   ],
   "kata": "Seats in the Hall",
   "run": ""
  },
  {
   "day": 48,
   "phase": 4,
   "title": "Less Typing",
   "teaches": "`@dataclass`, defaults, `field`, frozen ones",
   "dir": "phase-4-code-you-can-trust/day-048-less-typing",
   "files": [
    "kata.py",
    "payments.py"
   ],
   "kata": "The Shopping List",
   "run": ""
  },
  {
   "day": 49,
   "phase": 4,
   "title": "Behave Like Python",
   "teaches": "`__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__`, `__add__`",
   "dir": "phase-4-code-you-can-trust/day-049-behave-like-python",
   "files": [
    "book.py",
    "kata.py",
    "money.py"
   ],
   "kata": "The Longest Meeting",
   "run": ""
  },
  {
   "day": 50,
   "phase": 4,
   "title": "Built from Parts",
   "teaches": "inheritance, `super`, composition, when to use which",
   "dir": "phase-4-code-you-can-trust/day-050-built-from-parts",
   "files": [
    "accounts.py",
    "kata.py"
   ],
   "kata": "Not a List",
   "run": ""
  },
  {
   "day": 51,
   "phase": 4,
   "title": "Say What You Expect",
   "teaches": "type hints, mypy, Ruff",
   "dir": "phase-4-code-you-can-trust/day-051-say-what-you-expect",
   "files": [
    "fix_me.py",
    "hints.py",
    "kata.py"
   ],
   "kata": "The Last Payment",
   "run": "python course.py run 51 fix_me.py"
  },
  {
   "day": 52,
   "phase": 4,
   "title": "One at a Time",
   "teaches": "iterators, generators, `yield`, big files in little memory",
   "dir": "phase-4-code-you-can-trust/day-052-one-at-a-time",
   "files": [
    "fix_me.py",
    "kata.py",
    "stream.py"
   ],
   "kata": "Every Meeting, for Ever",
   "run": ""
  },
  {
   "day": 53,
   "phase": 4,
   "title": "Wrap It",
   "teaches": "functions as values, decorators, your own `with`",
   "dir": "phase-4-code-you-can-trust/day-053-wrap-it",
   "files": [
    "kata.py",
    "tools.py"
   ],
   "kata": "Remember the Answer",
   "run": ""
  },
  {
   "day": 54,
   "phase": 4,
   "title": "Project: The Loan Book",
   "teaches": "everything in Phase 4: loans, interest, repayments, all tested",
   "dir": "phase-4-code-you-can-trust/day-054-project-the-loan-book",
   "files": [
    "kata.py",
    "loans.py",
    "months.py",
    "report.py",
    "test_loans.py"
   ],
   "kata": "What Can I Borrow?",
   "run": "python course.py run 54 test_loans.py"
  },
  {
   "day": 55,
   "phase": 5,
   "title": "A Database in One File",
   "teaches": "`sqlite3`, tables, `INSERT`, `SELECT`, `commit`",
   "dir": "phase-5-data-and-the-internet/day-055-a-database-in-one-file",
   "files": [
    "book.py",
    "kata.py",
    "members.csv",
    "schema.sql"
   ],
   "kata": "The Shopping List",
   "run": "python course.py run 55 book.py"
  },
  {
   "day": 56,
   "phase": 5,
   "title": "Ask It Questions",
   "teaches": "`WHERE`, `ORDER BY`, `GROUP BY`, `?` placeholders and SQL injection",
   "dir": "phase-5-data-and-the-internet/day-056-ask-it-questions",
   "files": [
    "fix_me.py",
    "kata.py",
    "make_book.py",
    "members.csv",
    "payments.csv",
    "questions.py",
    "schema.sql"
   ],
   "kata": "Often Late",
   "run": "python course.py run 56 fix_me.py"
  },
  {
   "day": 57,
   "phase": 5,
   "title": "All or Nothing",
   "teaches": "`JOIN`, foreign keys, constraints, transactions",
   "dir": "phase-5-data-and-the-internet/day-057-all-or-nothing",
   "files": [
    "kata.py",
    "make_book.py",
    "meeting.py",
    "members.csv",
    "payments.csv",
    "schema.sql"
   ],
   "kata": "Who Hasn't Paid?",
   "run": "python course.py run 57 meeting.py"
  },
  {
   "day": 58,
   "phase": 5,
   "title": "How the Web Talks",
   "teaches": "HTTP: URLs, methods, status codes, headers, with `http.server` and `urllib`",
   "dir": "phase-5-data-and-the-internet/day-058-how-the-web-talks",
   "files": [
    "client.py",
    "kata.py",
    "server.py"
   ],
   "kata": "Read the Envelope",
   "run": "python course.py run 58 server.py"
  },
  {
   "day": 59,
   "phase": 5,
   "title": "Ask Another Computer",
   "teaches": "`requests`, JSON APIs, query parameters",
   "dir": "phase-5-data-and-the-internet/day-059-ask-another-computer",
   "files": [
    "api.py",
    "kata.py",
    "members.csv",
    "payments.csv",
    "server.py"
   ],
   "kata": "Will It Rain?",
   "run": "python course.py run 59 server.py"
  },
  {
   "day": 60,
   "phase": 5,
   "title": "When the Internet Lets You Down",
   "teaches": "timeouts, status checks, retries with growing waits, saving answers",
   "dir": "phase-5-data-and-the-internet/day-060-when-the-internet-lets-you-down",
   "files": [
    "fetch.py",
    "kata.py",
    "server.py"
   ],
   "kata": "The Sign on the Door",
   "run": "python course.py run 60 server.py"
  },
  {
   "day": 61,
   "phase": 5,
   "title": "Read a Web Page",
   "teaches": "HTML, BeautifulSoup, `robots.txt`, what you may and may not collect",
   "dir": "phase-5-data-and-the-internet/day-061-read-a-web-page",
   "files": [
    "kata.py",
    "prices.html",
    "robots.txt",
    "server.py",
    "shop.py"
   ],
   "kata": "Where Can I Go from Here?",
   "run": "python course.py run 61 server.py"
  },
  {
   "day": 62,
   "phase": 5,
   "title": "A Smarter Table",
   "teaches": "pandas: `DataFrame`, choosing rows and columns, reading CSV",
   "dir": "phase-5-data-and-the-internet/day-062-a-smarter-table",
   "files": [
    "kata.py",
    "payments.csv",
    "table.py"
   ],
   "kata": "The Longest Name",
   "run": "python course.py run 62 table.py"
  },
  {
   "day": 63,
   "phase": 5,
   "title": "Group and Clean",
   "teaches": "missing values, `groupby`, `merge`, `pivot_table`",
   "dir": "phase-5-data-and-the-internet/day-063-group-and-clean",
   "files": [
    "kata.py",
    "members.csv",
    "payments.csv",
    "tidy.py"
   ],
   "kata": "Slices of the Whole",
   "run": "python course.py run 63 tidy.py"
  },
  {
   "day": 64,
   "phase": 5,
   "title": "Charts That Tell the Truth",
   "teaches": "matplotlib: lines, bars, labels, honest axes",
   "dir": "phase-5-data-and-the-internet/day-064-charts-that-tell-the-truth",
   "files": [
    "charts.py",
    "fix_me.py",
    "kata.py",
    "months.csv"
   ],
   "kata": "The Chart Inspector",
   "run": "python course.py run 64 charts.py"
  },
  {
   "day": 65,
   "phase": 5,
   "title": "The Spreadsheet Everyone Has",
   "teaches": "Excel files with `openpyxl` and pandas",
   "dir": "phase-5-data-and-the-internet/day-065-the-spreadsheet-everyone-has",
   "files": [
    "kata.py",
    "members.csv",
    "payments.csv",
    "sheets.py"
   ],
   "kata": "What's Column 28 Called?",
   "run": "python course.py run 65 sheets.py"
  },
  {
   "day": 66,
   "phase": 5,
   "title": "Project: The Yearly Report",
   "teaches": "everything in Phase 5: from the database to charts and Excel",
   "dir": "phase-5-data-and-the-internet/day-066-project-the-yearly-report",
   "files": [
    "kata.py",
    "make_book.py",
    "members.csv",
    "payments.csv",
    "report.py",
    "schema.sql",
    "tables.py"
   ],
   "kata": "Up or Down?",
   "run": "python course.py run 66 report.py 2026"
  },
  {
   "day": 67,
   "phase": 6,
   "title": "Hello, Browser",
   "teaches": "FastAPI, routes, path and query parameters, the automatic docs page",
   "dir": "phase-6-put-it-on-the-web/day-067-hello-browser",
   "files": [
    "app.py",
    "kata.py"
   ],
   "kata": "Be the Router",
   "run": "python course.py serve 67"
  },
  {
   "day": 68,
   "phase": 6,
   "title": "Check at the Door",
   "teaches": "Pydantic models, validation, error 422, response models",
   "dir": "phase-6-put-it-on-the-web/day-068-check-at-the-door",
   "files": [
    "app.py",
    "kata.py"
   ],
   "kata": "In Words",
   "run": "python course.py serve 68"
  },
  {
   "day": 69,
   "phase": 6,
   "title": "Real Pages",
   "teaches": "Jinja2 templates, base pages, escaping",
   "dir": "phase-6-put-it-on-the-web/day-069-real-pages",
   "files": [
    "app.py",
    "book.py",
    "kata.py",
    "static/style.css",
    "templates/base.html",
    "templates/member.html",
    "templates/members.html"
   ],
   "kata": "Escape It Yourself",
   "run": "python course.py serve 69"
  },
  {
   "day": 70,
   "phase": 6,
   "title": "Fill In the Form",
   "teaches": "forms, `POST` then redirect, showing mistakes kindly",
   "dir": "phase-6-put-it-on-the-web/day-070-fill-in-the-form",
   "files": [
    "app.py",
    "book.py",
    "checks.py",
    "kata.py",
    "static/style.css",
    "templates/base.html",
    "templates/join.html",
    "templates/members.html"
   ],
   "kata": "What the Browser Sends",
   "run": ""
  },
  {
   "day": 71,
   "phase": 6,
   "title": "Remember It",
   "teaches": "a database behind the app, `Depends`, one connection for each request",
   "dir": "phase-6-put-it-on-the-web/day-071-remember-it",
   "files": [
    "app.py",
    "checks.py",
    "database.py",
    "kata.py",
    "sample.sql",
    "schema.sql",
    "static/style.css",
    "templates/base.html",
    "templates/join.html",
    "templates/member.html",
    "templates/members.html"
   ],
   "kata": "Who Missed It?",
   "run": "python course.py serve 71"
  },
  {
   "day": 72,
   "phase": 6,
   "title": "Test the Website",
   "teaches": "`TestClient`, a test database, replacing dependencies",
   "dir": "phase-6-put-it-on-the-web/day-072-test-the-website",
   "files": [
    "app.py",
    "checks.py",
    "database.py",
    "kata.py",
    "sample.sql",
    "schema.sql",
    "static/style.css",
    "templates/base.html",
    "templates/join.html",
    "templates/member.html",
    "templates/members.html",
    "test_website.py"
   ],
   "kata": "Broken Links",
   "run": "python course.py run 72 test_website.py"
  },
  {
   "day": 73,
   "phase": 6,
   "title": "Who Are You?",
   "teaches": "password hashing with `scrypt`, sessions, logging in and out",
   "dir": "phase-6-put-it-on-the-web/day-073-who-are-you",
   "files": [
    "add_login.py",
    "app.py",
    "database.py",
    "kata.py",
    "passwords.py",
    "sample.sql",
    "schema.sql",
    "static/style.css",
    "templates/base.html",
    "templates/login.html",
    "templates/me.html"
   ],
   "kata": "Five Tries",
   "run": "python course.py run 73 add_login.py 0700000105"
  },
  {
   "day": 74,
   "phase": 6,
   "title": "What May You See?",
   "teaches": "permissions, 403 and 404, forged forms (CSRF)",
   "dir": "phase-6-put-it-on-the-web/day-074-what-may-you-see",
   "files": [
    "add_login.py",
    "app.py",
    "database.py",
    "kata.py",
    "passwords.py",
    "sample.sql",
    "schema.sql",
    "security.py",
    "static/style.css",
    "templates/base.html",
    "templates/login.html",
    "templates/member.html",
    "templates/treasurer.html"
   ],
   "kata": "No by Default",
   "run": "python course.py run 74 add_login.py 0700000101 --treasurer"
  },
  {
   "day": 75,
   "phase": 6,
   "title": "Keep It Secret",
   "teaches": "settings from the environment, logging, what never to log",
   "dir": "phase-6-put-it-on-the-web/day-075-keep-it-secret",
   "files": [
    ".env.example",
    "add_login.py",
    "app.py",
    "database.py",
    "kata.py",
    "passwords.py",
    "private.py",
    "sample.sql",
    "schema.sql",
    "security.py",
    "settings.py",
    "static/style.css",
    "templates/base.html",
    "templates/login.html",
    "templates/me.html"
   ],
   "kata": "Tidy the Log",
   "run": "python course.py run 75 add_login.py 0700000105"
  },
  {
   "day": 76,
   "phase": 6,
   "title": "Pay Once, Count Once",
   "teaches": "M-Pesa with a pretend M-Pesa: callbacks, duplicates, wrong amounts",
   "dir": "phase-6-put-it-on-the-web/day-076-pay-once-count-once",
   "files": [
    ".env.example",
    "app.py",
    "database.py",
    "kata.py",
    "mpesa.py",
    "payments.py",
    "pretend_mpesa.py",
    "sample.sql",
    "schema.sql",
    "settings.py",
    "static/style.css",
    "templates/base.html",
    "templates/pay.html"
   ],
   "kata": "Who's Still Waiting?",
   "run": "python course.py serve 76"
  },
  {
   "day": 77,
   "phase": 6,
   "title": "Out in the World",
   "teaches": "what a host does, HTTPS, a deploy checklist, free choices, one program or many (monolith and microservices)",
   "dir": "phase-6-put-it-on-the-web/day-077-out-in-the-world",
   "files": [
    ".gitignore",
    "app.py",
    "checklist.py",
    "database.py",
    "kata.py",
    "requirements.txt",
    "sample.sql",
    "schema.sql",
    "settings.py",
    "static/style.css",
    "templates/base.html",
    "templates/home.html"
   ],
   "kata": "Copy the Book",
   "run": "python course.py run 77 checklist.py"
  },
  {
   "day": 78,
   "phase": 6,
   "title": "Project: The Chama's Website",
   "teaches": "everything in Phase 6: log in, see your savings, pay, manage",
   "dir": "phase-6-put-it-on-the-web/day-078-project-the-chamas-website",
   "files": [
    ".env.example",
    "add_login.py",
    "app.py",
    "database.py",
    "kata.py",
    "login.py",
    "mpesa.py",
    "pages.py",
    "passwords.py",
    "payments.py",
    "pretend_mpesa.py",
    "private.py",
    "sample.sql",
    "savings.py",
    "schema.sql",
    "security.py",
    "settings.py",
    "static/style.css",
    "templates/base.html",
    "templates/error.html",
    "templates/login.html",
    "templates/member.html",
    "templates/treasurer.html",
    "test_website.py",
    "treasurer.py"
   ],
   "kata": "A Receipt",
   "run": "python course.py run 78 add_login.py 0700000101 --treasurer"
  },
  {
   "day": 79,
   "phase": 7,
   "title": "Learn from Examples",
   "teaches": "a classifier in plain Python, training and test data, accuracy",
   "dir": "phase-7-building-with-ai/day-079-learn-from-examples",
   "files": [
    "classify.py",
    "kata.py",
    "messages.csv"
   ],
   "kata": "What Gets Mixed Up?",
   "run": "python course.py run 79 classify.py"
  },
  {
   "day": 80,
   "phase": 7,
   "title": "Guess the Next Word",
   "teaches": "a tiny language model you build yourself, chance and temperature",
   "dir": "phase-7-building-with-ai/day-080-guess-the-next-word",
   "files": [
    "kata.py",
    "next_word.py",
    "umoja.txt"
   ],
   "kata": "Could It Say This?",
   "run": "python course.py run 80 next_word.py mama"
  },
  {
   "day": 81,
   "phase": 7,
   "title": "A Model on Your Laptop",
   "teaches": "Ollama, the practice AI, your first call with the `openai` package",
   "dir": "phase-7-building-with-ai/day-081-a-model-on-your-laptop",
   "files": [
    "ask.py",
    "kata.py"
   ],
   "kata": "What's on the Shelf?",
   "run": "python course.py run 81 ask.py"
  },
  {
   "day": 82,
   "phase": 7,
   "title": "It Remembers Nothing",
   "teaches": "messages and roles, keeping a conversation, trimming it",
   "dir": "phase-7-building-with-ai/day-082-it-remembers-nothing",
   "files": [
    "chat.py",
    "kata.py"
   ],
   "kata": "Print the Conversation",
   "run": "python course.py run 82 chat.py"
  },
  {
   "day": 83,
   "phase": 7,
   "title": "Say Exactly What You Want",
   "teaches": "instructions, examples, delimiters, comparing two prompts",
   "dir": "phase-7-building-with-ai/day-083-say-exactly-what-you-want",
   "files": [
    "ask.py",
    "examples.csv",
    "kata.py",
    "prompts.py"
   ],
   "kata": "What Did It Break?",
   "run": "python course.py run 83 prompts.py"
  },
  {
   "day": 84,
   "phase": 7,
   "title": "Count the Tokens",
   "teaches": "tokens, context limits, cost before and after a call",
   "dir": "phase-7-building-with-ai/day-084-count-the-tokens",
   "files": [
    "ask.py",
    "cost.py",
    "kata.py"
   ],
   "kata": "What Does a Chat Cost?",
   "run": "python course.py run 84 cost.py 0.001"
  },
  {
   "day": 85,
   "phase": 7,
   "title": "Slow, Down or Cut Off",
   "teaches": "timeouts, rate limits, retries, cut answers, streaming",
   "dir": "phase-7-building-with-ai/day-085-slow-down-or-cut-off",
   "files": [
    "ask.py",
    "careful.py",
    "kata.py"
   ],
   "kata": "How Long Will I Wait?",
   "run": "python course.py run 85 careful.py \"What are the rules?\""
  },
  {
   "day": 86,
   "phase": 7,
   "title": "Data, Not Chat",
   "teaches": "structured output with JSON Schema and Pydantic, repairing a bad answer",
   "dir": "phase-7-building-with-ai/day-086-data-not-chat",
   "files": [
    "ask.py",
    "kata.py",
    "loan_request.py"
   ],
   "kata": "Wrapped in Backticks",
   "run": "python course.py run 86 loan_request.py"
  },
  {
   "day": 87,
   "phase": 7,
   "title": "Confident and Wrong",
   "teaches": "checking answers in code, never letting the model do the sums",
   "dir": "phase-7-building-with-ai/day-087-confident-and-wrong",
   "files": [
    "ask.py",
    "kata.py",
    "messages.txt",
    "payments.py"
   ],
   "kata": "Numbers from Nowhere",
   "run": "python course.py run 87 payments.py"
  },
  {
   "day": 88,
   "phase": 7,
   "title": "Project: The Message Sorter",
   "teaches": "sorting members' messages: rules first, AI second, a person when unsure",
   "dir": "phase-7-building-with-ai/day-088-project-the-message-sorter",
   "files": [
    "ask.py",
    "inbox.txt",
    "kata.py",
    "rules.py",
    "sorter.py"
   ],
   "kata": "Hide the Codes",
   "run": "python course.py run 88 sorter.py"
  },
  {
   "day": 89,
   "phase": 7,
   "title": "Meaning as Numbers",
   "teaches": "embeddings, similarity, comparing texts",
   "dir": "phase-7-building-with-ai/day-089-meaning-as-numbers",
   "files": [
    "kata.py",
    "similar.py"
   ],
   "kata": "The Odd One Out",
   "run": "python course.py run 89 similar.py"
  },
  {
   "day": 90,
   "phase": 7,
   "title": "Find What I Mean",
   "teaches": "cutting text into pieces, search by meaning, measuring a search",
   "dir": "phase-7-building-with-ai/day-090-find-what-i-mean",
   "files": [
    "kata.py",
    "questions.json",
    "rules.md",
    "search.py"
   ],
   "kata": "Scissors",
   "run": "python course.py run 90 search.py"
  },
  {
   "day": 91,
   "phase": 7,
   "title": "Answer from the Rules",
   "teaches": "retrieval-augmented generation (RAG), and showing the source",
   "dir": "phase-7-building-with-ai/day-091-answer-from-the-rules",
   "files": [
    "assistant.py",
    "kata.py",
    "rules.md",
    "search.py"
   ],
   "kata": "Click on the Source",
   "run": "python course.py run 91 assistant.py"
  },
  {
   "day": 92,
   "phase": 7,
   "title": "I Don't Know",
   "teaches": "when to refuse, checking that the quote is really there",
   "dir": "phase-7-building-with-ai/day-092-i-dont-know",
   "files": [
    "careful.py",
    "kata.py",
    "questions.json",
    "rules.md",
    "search.py"
   ],
   "kata": "A Kind No",
   "run": "python course.py run 92 careful.py"
  },
  {
   "day": 93,
   "phase": 7,
   "title": "Let It Use Your Functions",
   "teaches": "tool calling, checking arguments, sending the result back",
   "dir": "phase-7-building-with-ai/day-093-let-it-use-your-functions",
   "files": [
    "kata.py",
    "tools.py"
   ],
   "kata": "What Did It Do?",
   "run": "python course.py run 93 tools.py"
  },
  {
   "day": 94,
   "phase": 7,
   "title": "A Loop with a Limit",
   "teaches": "agents: steps, limits, and asking a person before anything is changed",
   "dir": "phase-7-building-with-ai/day-094-a-loop-with-a-limit",
   "files": [
    "agent.py",
    "kata.py",
    "tools.py"
   ],
   "kata": "Going in Circles",
   "run": "python course.py run 94 agent.py"
  },
  {
   "day": 95,
   "phase": 7,
   "title": "When a Letter Gives Orders",
   "teaches": "prompt injection, and why the defence is in your code",
   "dir": "phase-7-building-with-ai/day-095-when-a-letter-gives-orders",
   "files": [
    "guard.py",
    "kata.py",
    "letter.txt",
    "records.py",
    "weak.py"
   ],
   "kata": "A Warning Light",
   "run": "python course.py run 95 weak.py"
  },
  {
   "day": 96,
   "phase": 7,
   "title": "Is It Any Good?",
   "teaches": "evals: test questions, scoring, comparing two versions",
   "dir": "phase-7-building-with-ai/day-096-is-it-any-good",
   "files": [
    "assistant.py",
    "evals.py",
    "kata.py",
    "questions.json",
    "rules.md",
    "search.py"
   ],
   "kata": "How Lucky?",
   "run": "python course.py run 96 evals.py"
  },
  {
   "day": 97,
   "phase": 7,
   "title": "Read the Receipt",
   "teaches": "sending a picture, checking what comes back",
   "dir": "phase-7-building-with-ai/day-097-read-the-receipt",
   "files": [
    "kata.py",
    "receipt.jpg",
    "receipt.py"
   ],
   "kata": "Make It Fit",
   "run": "python course.py run 97 receipt.py"
  },
  {
   "day": 98,
   "phase": 7,
   "title": "Not Everything Needs AI",
   "teaches": "private data, removing names, fairness, when not to use AI",
   "dir": "phase-7-building-with-ai/day-098-not-everything-needs-ai",
   "files": [
    "chat_answer.py",
    "kata.py",
    "private.py"
   ],
   "kata": "The Same for Everybody",
   "run": "python course.py run 98 private.py"
  },
  {
   "day": 99,
   "phase": 7,
   "title": "Final Project: The Umoja Assistant",
   "teaches": "putting it together: search, tools, limits and sources in the website",
   "dir": "phase-7-building-with-ai/day-099-final-project-the-umoja-assistant",
   "files": [
    "app.py",
    "assistant.py",
    "kata.py",
    "limits.py",
    "lookup.py",
    "members.py",
    "page.py",
    "rules.md",
    "search.py",
    "templates/page.html"
   ],
   "kata": "What the Log May Know",
   "run": "python course.py serve 99"
  },
  {
   "day": 100,
   "phase": 7,
   "title": "Final Project: Break It, Fix It, Show It",
   "teaches": "attack your own assistant, measure it, write it up, and where next",
   "dir": "phase-7-building-with-ai/day-100-final-project-break-it-fix-it-show-it",
   "files": [
    "PORTFOLIO.md",
    "app.py",
    "assistant.py",
    "attacks.json",
    "kata.py",
    "limits.py",
    "lookup.py",
    "members.py",
    "page.py",
    "questions.json",
    "report.py",
    "rules.md",
    "search.py",
    "templates/page.html"
   ],
   "kata": "A Certificate",
   "run": "python course.py run 100 report.py"
  }
 ],
 "guides": [
  {
   "path": "README.md",
   "title": "About the course, and setting up"
  },
  {
   "path": "SYLLABUS.md",
   "title": "All hundred days"
  },
  {
   "path": "GLOSSARY.md",
   "title": "Glossary"
  },
  {
   "path": "CODING-RULES.md",
   "title": "How we write code"
  },
  {
   "path": "WORKING-WITH-AI.md",
   "title": "Learning with AI tools"
  },
  {
   "path": "SOURCES.md",
   "title": "Sources"
  },
  {
   "path": "phase-1-first-steps/README.md",
   "title": "Phase 1: First steps"
  },
  {
   "path": "phase-2-functions-and-collections/README.md",
   "title": "Phase 2: Functions and collections"
  },
  {
   "path": "phase-3-files-mistakes-and-tools/README.md",
   "title": "Phase 3: Files, mistakes and tools"
  },
  {
   "path": "phase-4-code-you-can-trust/README.md",
   "title": "Phase 4: Code you can trust"
  },
  {
   "path": "phase-5-data-and-the-internet/README.md",
   "title": "Phase 5: Data and the internet"
  },
  {
   "path": "phase-6-put-it-on-the-web/README.md",
   "title": "Phase 6: Put it on the web"
  },
  {
   "path": "phase-7-building-with-ai/README.md",
   "title": "Phase 7: Building with AI"
  }
 ]
};
