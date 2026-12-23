# Day 78: Project: The Chama's Website

## The brief

It's the evening before the January meeting. Everything you need lies on the table, in pieces: a login, pages, a book that remembers, payments that count once. Tomorrow Mama Atieno will open one website, and not eleven.

Today you put the pieces together. Members log in, see their own savings, and pay. The treasurer sees everybody, and writes cash payments in the book. This day is bigger than the others, so take two evenings if you like.

## What you'll use

Nothing new, except how a website is cut into **modules** (Day 35). One `app.py` with everything would be more than 500 lines long. So each part has its own file:

| File | What it does | Who writes it |
|---|---|---|
| `app.py` | puts the parts together, and shows errors as pages | finished |
| `settings.py`, `database.py`, `pages.py` | settings, all SQL, filling in templates | finished |
| `login.py`, `passwords.py`, `security.py`, `private.py` | Days 73 to 75 | finished |
| `payments.py`, `mpesa.py`, `pretend_mpesa.py` | Day 76 | finished |
| `savings.py` | the member's page, paying, the callback | **you** |
| `treasurer.py` | the treasurer's page, writing payments in the book | **you** |
| `test_website.py` | your own tests | **you** |

`savings.py` can't use `@app.get`, because `app` lives in another file, and that file imports `savings.py`. A **router** solves this. It's a small collection of routes, and `app.py` takes them all in with `include_router`:

```python
from fastapi import APIRouter, FastAPI
from fastapi.testclient import TestClient

router = APIRouter()


@router.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Karibu!"}


app = FastAPI()
app.include_router(router)
print(TestClient(app).get("/hello").json())
```

```output
{'message': 'Karibu!'}
```

Three things in the finished files are worth a look before you start:

- `pages.py`: `page(request, "member.html", me=me, ...)` fills in a template, and adds the csrf word. `me` is who's logged in. `base.html` needs it for the menu.
- `security.py`: `me: Member` in a route means "somebody who's logged in". `me: Treasurer` means "only the treasurer".
- `login.py`: after five wrong tries, a phone number waits 15 minutes. That's your kata from Day 73, with a table to remember the tries.

### The rules of this website

Write them down first, as on Day 76. The tests check each of them.

1. A member sees their own savings, and nobody else's.
2. Only the treasurer writes in the book by hand.
3. Who pays by M-Pesa is who's logged in. The form can't say otherwise.
4. A payment counts once, with the right amount, or not at all.
5. What doesn't fit goes to a person, and not in the book.

## Predict first

Halima is logged in. She changes the form on her page, and sends `amount=500&member_id=4` to `/pay`. Your route has these parameters:

```text
def pay(request: Request, db: Database, me: Member, amount: Annotated[int, Form(gt=0, le=250_000)])
```

Who gets the question on their phone, Halima or Kevin?

<details>
<summary>The answer</summary>

Halima. The route never asks the form who's paying, so `member_id=4` is ignored. The safest way to handle a value that nobody should send is not to read it.

</details>

## Steps

1. Look at the two settings in `.env` from Days 75 and 76, `UMOJA_SECRET_KEY` and `UMOJA_CALLBACK_SECRET`. Both must be there. `.env.example` explains the others.
2. `savings.py`: start with `GET /`, and log in to see it. Then `GET /members/{member_id}`. Both show the same template, so write one function that both use.

   ```bash
   python course.py run 78 add_login.py 0700000101 --treasurer
   python course.py run 78 add_login.py 0700000105
   python course.py serve 78
   ```

3. `savings.py`: `POST /pay` and the callback, as on Day 76. Try it with the pretend M-Pesa in a second terminal:

   ```bash
   python course.py run 78 pretend_mpesa.py
   ```

4. `treasurer.py`: first `find_mistakes`, which has nothing to do with the web and is easy to test. Then the page, and at last `POST /treasurer/payments`.
5. `test_website.py`: three tests. The fixtures `db` and `halima` are finished. As on Day 72, the course breaks the website on purpose to see whether yours notice.

   ```bash
   python course.py run 78 test_website.py
   python course.py test 78
   ```

6. Play the evening once through. Halima pays 500. Mama Atieno writes down Kevin's 500 in cash. Then a wrong amount comes from M-Pesa (`w`), and it shows up on the treasurer's page.

To run only the tests for one part, add `-k` and a word from their names, for example `python course.py test 78 -k treasurer`.

### Before real people use it

This website is a good start, and it isn't finished. It has no way for members to change their password, no second step at login, no daily copy of the database (Day 77 has the kata for it), and nobody but you has looked at it. The real M-Pesa was never tried. Ask somebody with experience to read it before real money goes through.

## The kata: A Receipt

In `kata.py`, `receipt(name, amount, kind, paid_on)` returns a sentence to send to a member:

`Umoja received KES 1,500 from Halima Yusuf on 5 December 2026 (contribution). Asante!`

The date comes as text, `"2026-12-05"`, and the day has no zero in front.

## When you're stuck

- **`SettingsError: UMOJA_CALLBACK_SECRET is missing or too short`**: add it to `.env`, as on Day 76.
- **Every page is "Not Found"**: your routes must use `@router`, not `@app`, and stand under the line `router = APIRouter()`.
- **`ImportError: cannot import name ... (most likely due to a circular import)`**: `savings.py` imports `app.py`, which imports `savings.py`. You don't need `app` there: the settings are in `request.app.state.settings`.
- **The menu is missing at the top**: pass `me=me` to `page()`.
- **The treasurer sees a "Pay" form on Kevin's page**: `me` is who's looking, and `member` is whose page it is. Don't mix them up.
- **The callback gets a 303**: it asks for a `Member`. M-Pesa has no login. Its key is the secret in the address.
- **`sqlite3.OperationalError: no such column` or `no such table`**: an older `umoja.db` is in the folder. Stop the app, delete it, and give the logins again.

## Check yourself

1. Why does the callback route need no csrf word, when all other forms do?
2. Mama Atieno types a code that's in the book already. Which part of the program notices, and what does she see?
3. You want members to see their fines apart. Which files do you change?

<details>
<summary>Answers</summary>

1. The csrf word protects against a browser that sends its cookie along. M-Pesa has no browser and no cookie, and this route doesn't look at one. The secret in the address protects it.
2. The database, through `UNIQUE`. The route catches the `IntegrityError`, and shows the form again with her values and the message under the box.
3. `database.py` for the question, `savings.py` to pass on the answer, and `templates/member.html` to show it. If a change touches three files and you know which ones, the parts are cut well.

</details>

## Sources

- [FastAPI: bigger applications, multiple files](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [FastAPI: handling errors](https://fastapi.tiangolo.com/tutorial/handling-errors/)
- [OWASP: session management cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
