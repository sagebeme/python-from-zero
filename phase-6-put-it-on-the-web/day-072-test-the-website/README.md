# Day 72: Test the Website

## The brief

Yesterday evening you changed one word in a template, and the list of members was empty. Nobody noticed until Mama Atieno rang.

After each change you *could* click through every page: add a member, forget a digit, use a number twice. You'll do that once, maybe two times. A test does it every time, in seconds, and never gets bored. You've written tests since Day 43. Today they visit a website.

## What you'll use

**`TestClient`** is a visitor made of Python. It calls your app directly, without a browser, without uvicorn, and without the internet:

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/")
def home() -> dict[str, str]:
    return {"message": "Karibu!"}


client = TestClient(app)
answer = client.get("/")
print(answer.status_code)
print(answer.json())
print(client.get("/nothing").status_code)
```

```output
200
{'message': 'Karibu!'}
404
```

It feels like `requests` (Day 59). `answer.text` is the page as text, and `answer.headers["location"]` is where a redirect points. To send a form, use `client.post("/join", data={"name": "Juma Ali"})`.

**Redirects.** Like a browser, the client follows a redirect at once, and you only see the last page. To see the 303 itself, make it with `TestClient(app, follow_redirects=False)`.

### Never test on the real book

A test that adds "Juma Ali" adds him to *your* database. After ten runs the book is full of rubbish, and the second run fails because his number is taken. So each test needs its own new database.

This is where yesterday's dependency pays off. The routes don't open the database themselves, they *ask* for it. So a test can bring them another one:

```python
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


def which_book() -> str:
    return "the real book"


@app.get("/")
def home(book: Annotated[str, Depends(which_book)]) -> str:
    return book


app.dependency_overrides[which_book] = lambda: "a practice book"
print(TestClient(app).get("/").json())
app.dependency_overrides.clear()
print(TestClient(app).get("/").json())
```

```output
a practice book
the real book
```

`dependency_overrides` is a dictionary: the old function is the key, the new one is the value. Clear it afterwards, or the next test inherits it.

A **fixture** (Day 44) is the right place for all this. What's before its `yield` prepares the test, and what's after it tidies up. `tmp_path` is a new, empty folder for each test.

### What's worth testing?

Not every word on a page. Test what would hurt: can people see their money, is a new member really saved, and does the website say no when it should? Look for the few words that matter (`"KES 1,500" in page.text`). A test that compares the whole page breaks with every new comma.

## Predict first

The app is the one from Day 70: after a good form it answers 303 to `/`.

```text
A = TestClient(app)
B = TestClient(app, follow_redirects=False)
A.post("/join", data=good).status_code
B.post("/join", data=good).status_code
```

<details>
<summary>The answers</summary>

`A` gives 200, and `B` gives 303. `A` went on to `/` by itself, and tells you about that page. If you want to know *that* there was a redirect, use `B`.

</details>

## Steps

The website is finished, and today you don't change it. Your file is `test_website.py`.

1. Write the fixture `client`. The four steps are in the comment. `test_db` looks like `get_db` from yesterday, with another path.
2. Write the four tests. Each docstring says what must be true. Run your own tests like this:

   ```bash
   python course.py run 72 test_website.py
   ```

3. Now ask: would they notice? Open `templates/members.html`, change `{{ member.name }}` to `Member`, and run your tests. One must fail. Change it back.
4. Let the course do the same. `test_day.py` tests your tests. First they must pass on the good website. Then it breaks a copy of the website in seven ways, and each time at least one of yours must fail. This takes up to a minute:

   ```bash
   python course.py test 72
   ```

A test that can't fail protects nothing. Breaking the thing on purpose is how you find out.

## The kata: Broken Links

In `kata.py`, `broken_links(client, start)` walks through a website. It opens the first page, finds all links with BeautifulSoup (Day 61), opens those, and so on, each page once. It returns the addresses that didn't answer 200.

Keep a list of pages to visit, and a set of pages you've seen (Day 24). Without the set, two pages that link to each other keep you walking forever.

## When you're stuck

- **`fixture 'client' not found`**: the function is called `client` and has `@pytest.fixture` above it?
- **`'NoneType' object has no attribute 'get'`**: the fixture has no `yield TestClient(...)`.
- **`sqlite3.IntegrityError` or 422 on the second run**: your tests write in the real `umoja.db`. The key in `dependency_overrides` must be `database.get_db`, the function itself, without brackets.
- **`assert 200 == 303`**: the client followed the redirect. Use `follow_redirects=False`.
- **"We broke the website, and all your tests still passed"**: read what was broken. Which of your tests should have seen it, and what does it really compare?

## Check yourself

1. Why does each test get a new database, and not one for all of them?
2. You test that `/members/99` gives a 404. Why is that worth a test?
3. All your tests pass. Is the website free of mistakes?

<details>
<summary>Answers</summary>

1. So that the order doesn't matter. If one test adds Juma and another counts the members, they'd disturb each other.
2. It's a "no" that somebody can break without seeing it: the good pages still work. Day 74 is all about such answers.
3. No. Tests show mistakes in what they look at, and nothing about the rest. That's why you choose with care what to test.

</details>

## Sources

- [FastAPI: testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [FastAPI: testing dependencies with overrides](https://fastapi.tiangolo.com/advanced/testing-dependencies/)
- [Starlette: test client](https://starlette.dev/testclient/)
