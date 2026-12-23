# Syllabus

One hundred days, seven phases, about an hour a day: from your first line of Python to a website with an AI assistant that shows where its answers come from. Each phase ends with a project that uses everything before it.

Every day has two parts: **the job**, with your files in `starter/` and tests that check them, and **the kata**, a small puzzle at the end.

All explanations and exercises were written for this course.

## Phase 1: First steps

Learn: storing values, text, numbers, asking questions, decisions, repeating, and reading error messages  
Ends with: a calculator for the chama's meeting day

| Day | The job | What it teaches |
|---|---|---|
| 1 | Say Hello | running a program, `print`, comments, the order of lines |
| 2 | Names for Values | variables, what `=` does, tracing a program on paper |
| 3 | Words and Sentences | strings, quotes, `len`, `upper`, f-strings |
| 4 | Count the Money | `int` and `float`, `//` and `%`, why money is kept in whole shillings |
| 5 | Ask the Treasurer | `input`, turning text into numbers with `int()` |
| 6 | Read the Red Text | tracebacks, `SyntaxError`, `NameError`, `TypeError`, `ValueError` |
| 7 | It Depends | `if`, `elif`, `else`, comparing, indentation |
| 8 | This and That | `and`, `or`, `not`, `True` and `False`, `in` |
| 9 | Until It's Right | `while`, `break`, loops that never end |
| 10 | Once for Each | `for`, `range`, adding up in a loop |
| 11 | Loops in Loops | nested loops, drawing tables with text |
| 12 | Pick a Name | `import random`, a guessing game, choosing who hosts |
| 13 | Project: Meeting Day | everything in Phase 1: one meeting's money, checked and added up |

## Phase 2: Functions and collections

Learn: writing your own functions, and keeping many things in lists, tuples, dictionaries and sets  
Ends with: a members' book you can search, sort and update

| Day | The job | What it teaches |
|---|---|---|
| 14 | Write It Once | `def`, parameters, calling a function, docstrings |
| 15 | Return Is Not Print | `return`, `None`, using one function inside another |
| 16 | The Usual Amount | default values, named arguments |
| 17 | Where Names Live | local and global names, why functions shouldn't change outside things |
| 18 | The List of Members | lists, indexes, `append`, `remove`, `len`, `sum`, `max` |
| 19 | One List, Two Names | references, copies, `is` and `==`, changing a list inside a function |
| 20 | Just These Three | slices, negative indexes, changing a list safely while looping, `enumerate` |
| 21 | Pairs and Packets | tuples, unpacking, returning two things, `zip` |
| 22 | Look It Up | dictionaries, `get`, `in`, looping over `items`, counting |
| 23 | A Table of Members | lists of dictionaries, dictionaries of lists, finding and grouping |
| 24 | Who Is Missing? | sets, difference, intersection, removing duplicates |
| 25 | Messy Names | `strip`, `split`, `join`, `replace`, cleaning phone numbers |
| 26 | Put Them in Order | `sorted`, `key`, `lambda`, ties and reverse |
| 27 | A List in One Line | list, dictionary and set comprehensions, and when not to use them |
| 28 | Project: The Members' Book | everything in Phase 2: join, pay, search and rank |

## Phase 3: Files, mistakes and tools

Learn: files, handling errors, modules, dates, packages, Git, commands with options, patterns and the debugger  
Ends with: a program that turns a file of M-Pesa messages into a report

| Day | The job | What it teaches |
|---|---|---|
| 29 | Write It Down | `open`, `with`, reading and writing text, encodings |
| 30 | Where Is That File? | folders, `pathlib`, relative and absolute paths |
| 31 | Rows and Columns | CSV with the `csv` module |
| 32 | Save the Whole Book | JSON, saving and loading a dictionary |
| 33 | When Things Go Wrong | `try`, `except`, `else`, `finally`, catching only what you expect |
| 34 | Refuse Bad Input | `raise`, your own exception classes, checking at the door |
| 35 | Split It Up | modules, `import`, `if __name__ == "__main__"`, packages |
| 36 | The Second Saturday | `datetime`, `timedelta`, reading and writing dates, time zones |
| 37 | Tools in the Box | `Counter`, `defaultdict`, `itertools`, `statistics` |
| 38 | Borrowed Tools | `pip`, `venv`, requirements files, choosing a package, what `uv` is |
| 39 | Save Points | Git: `init`, `add`, `commit`, `diff`, `log`, going back |
| 40 | Commands with Options | `argparse`, exit codes, `sys.stderr` |
| 41 | Read the Message | regular expressions with `re`, and the debugger with `breakpoint()` |
| 42 | Project: The Statement Reader | everything in Phase 3: messages in, report out, bad lines set aside |

## Phase 4: Code you can trust

Learn: automatic tests, classes, dataclasses, type hints, code checkers, generators and decorators  
Ends with: a loan book with tests for every rule

| Day | The job | What it teaches |
|---|---|---|
| 43 | Prove It | pytest, `assert`, running your own tests, what makes a good one |
| 44 | At the Edges | edge cases, `parametrize`, `pytest.raises`, fixtures, `tmp_path` |
| 45 | Test First | red, green, tidy: writing the test before the code |
| 46 | Data That Does Things | classes, `__init__`, `self`, methods |
| 47 | An Account That Can't Go Wrong | keeping a class's rules, `_private`, `@property` |
| 48 | Less Typing | `@dataclass`, defaults, `field`, frozen ones |
| 49 | Behave Like Python | `__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__`, `__add__` |
| 50 | Built from Parts | inheritance, `super`, composition, when to use which |
| 51 | Say What You Expect | type hints, mypy, Ruff |
| 52 | One at a Time | iterators, generators, `yield`, big files in little memory |
| 53 | Wrap It | functions as values, decorators, your own `with` |
| 54 | Project: The Loan Book | everything in Phase 4: loans, interest, repayments, all tested |

## Phase 5: Data and the internet

Learn: SQLite, HTTP, using an API, reading web pages, pandas, charts and Excel  
Ends with: the chama's yearly report, with charts and a spreadsheet

| Day | The job | What it teaches |
|---|---|---|
| 55 | A Database in One File | `sqlite3`, tables, `INSERT`, `SELECT`, `commit` |
| 56 | Ask It Questions | `WHERE`, `ORDER BY`, `GROUP BY`, `?` placeholders and SQL injection |
| 57 | All or Nothing | `JOIN`, foreign keys, constraints, transactions |
| 58 | How the Web Talks | HTTP: URLs, methods, status codes, headers, with `http.server` and `urllib` |
| 59 | Ask Another Computer | `requests`, JSON APIs, query parameters |
| 60 | When the Internet Lets You Down | timeouts, status checks, retries with growing waits, saving answers |
| 61 | Read a Web Page | HTML, BeautifulSoup, `robots.txt`, what you may and may not collect |
| 62 | A Smarter Table | pandas: `DataFrame`, choosing rows and columns, reading CSV |
| 63 | Group and Clean | missing values, `groupby`, `merge`, `pivot_table` |
| 64 | Charts That Tell the Truth | matplotlib: lines, bars, labels, honest axes |
| 65 | The Spreadsheet Everyone Has | Excel files with `openpyxl` and pandas |
| 66 | Project: The Yearly Report | everything in Phase 5: from the database to charts and Excel |

## Phase 6: Put it on the web

Learn: web apps with FastAPI, forms, templates, logging in, permissions, secrets, payments and going online  
Ends with: the chama's own website, where members see their savings

| Day | The job | What it teaches |
|---|---|---|
| 67 | Hello, Browser | FastAPI, routes, path and query parameters, the automatic docs page |
| 68 | Check at the Door | Pydantic models, validation, error 422, response models |
| 69 | Real Pages | Jinja2 templates, base pages, escaping |
| 70 | Fill In the Form | forms, `POST` then redirect, showing mistakes kindly |
| 71 | Remember It | a database behind the app, `Depends`, one connection for each request |
| 72 | Test the Website | `TestClient`, a test database, replacing dependencies |
| 73 | Who Are You? | password hashing with `scrypt`, sessions, logging in and out |
| 74 | What May You See? | permissions, 403 and 404, forged forms (CSRF) |
| 75 | Keep It Secret | settings from the environment, logging, what never to log |
| 76 | Pay Once, Count Once | M-Pesa with a pretend M-Pesa: callbacks, duplicates, wrong amounts |
| 77 | Out in the World | what a host does, HTTPS, a deploy checklist, free choices, one program or many (monolith and microservices) |
| 78 | Project: The Chama's Website | everything in Phase 6: log in, see your savings, pay, manage |

## Phase 7: Building with AI

Learn: how language models work, calling one from Python, structured answers, search by meaning, tools, safety and testing  
Ends with: the Umoja assistant, which answers from the chama's rules and records, and shows its source

| Day | The job | What it teaches |
|---|---|---|
| 79 | Learn from Examples | a classifier in plain Python, training and test data, accuracy |
| 80 | Guess the Next Word | a tiny language model you build yourself, chance and temperature |
| 81 | A Model on Your Laptop | Ollama, the practice AI, your first call with the `openai` package |
| 82 | It Remembers Nothing | messages and roles, keeping a conversation, trimming it |
| 83 | Say Exactly What You Want | instructions, examples, delimiters, comparing two prompts |
| 84 | Count the Tokens | tokens, context limits, cost before and after a call |
| 85 | Slow, Down or Cut Off | timeouts, rate limits, retries, cut answers, streaming |
| 86 | Data, Not Chat | structured output with JSON Schema and Pydantic, repairing a bad answer |
| 87 | Confident and Wrong | checking answers in code, never letting the model do the sums |
| 88 | Project: The Message Sorter | sorting members' messages: rules first, AI second, a person when unsure |
| 89 | Meaning as Numbers | embeddings, similarity, comparing texts |
| 90 | Find What I Mean | cutting text into pieces, search by meaning, measuring a search |
| 91 | Answer from the Rules | retrieval-augmented generation (RAG), and showing the source |
| 92 | I Don't Know | when to refuse, checking that the quote is really there |
| 93 | Let It Use Your Functions | tool calling, checking arguments, sending the result back |
| 94 | A Loop with a Limit | agents: steps, limits, and asking a person before anything is changed |
| 95 | When a Letter Gives Orders | prompt injection, and why the defence is in your code |
| 96 | Is It Any Good? | evals: test questions, scoring, comparing two versions |
| 97 | Read the Receipt | sending a picture, checking what comes back |
| 98 | Not Everything Needs AI | private data, removing names, fairness, when not to use AI |
| 99 | Final Project: The Umoja Assistant | putting it together: search, tools, limits and sources in the website |
| 100 | Final Project: Break It, Fix It, Show It | attack your own assistant, measure it, write it up, and where next |
