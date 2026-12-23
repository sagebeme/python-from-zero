# Day 67: Hello, Browser

## The brief

"Can I look up a member on my phone?" asks Mzee Ouma. Your programs so far run in a terminal, on one laptop. He doesn't have that laptop, and he shouldn't need one. What every phone does have is a browser.

On Day 58 you saw how the web talks: a browser asks for an address, and a server answers. Then you wrote a server by hand, line by line. From today a package does the boring part, and you write only the answers.

## What you'll use

**FastAPI** is a package for making web apps in Python. You installed it on Day 38. This is a whole web app:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Karibu Umoja!"}
```

- `app` is your web app. The helper `course.py` looks for exactly this name in `app.py`.
- `@app.get("/")` is a decorator (Day 53). It tells the app: when somebody asks (`GET`) for the address `/`, call the function below.
- An address with its function is called a **route**.
- You return a dictionary, and FastAPI sends it as JSON (Day 32).

Who calls `home`? Not you. A second program, **uvicorn**, waits for browsers and passes each request to your app. This starts it:

```bash
python course.py serve 67
```

Open `http://127.0.0.1:8000`. `127.0.0.1` means "this computer", so only you can see it. (Mzee Ouma has to wait until Day 77.) Each time you save a file, the app starts again by itself. `Ctrl+C` stops it.

### Two ways to ask for something

**In the path.** A name in curly brackets catches one piece of the address. Asking for `/meetings/12` calls `meeting(12)`:

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/meetings/{month}")
def meeting(month: int):
    return {"month": month, "next": month % 12 + 1}


print(meeting(12))
```

```output
{'month': 12, 'next': 1}
```

The decorator leaves your function as it was, so you can still call it yourself. That's what the last line does.

**After a question mark.** `/fines?late=2&absent=1` is the address `/fines` with two **query parameters** (Day 59). A parameter of your function that isn't in the path is one of those. Give it a default value, and people may leave it out.

### The type hints do real work here

On Day 51 Python ignored your type hints. FastAPI reads them. An address is always text, so for `month: int` it turns `"12"` into `12`. When somebody asks for `/meetings/soon`, your function isn't called at all. They get the status **422**: "I understand the request, but the values are wrong".

### When it isn't there

Return a normal value, and the status is 200, "fine". To answer something else, raise (Day 34) an `HTTPException`:

```python
from fastapi import HTTPException

problem = HTTPException(status_code=404, detail="There is no meeting in that month.")
print(problem.status_code, problem.detail)
```

```output
404 There is no meeting in that month.
```

### A page you get for nothing

Open `http://127.0.0.1:8000/docs` while your app is running. FastAPI has read your routes and made a page where you can try each of them. (The page loads its looks from the internet. Without internet it stays white.)

## Predict first

The app has the route `/meetings/{month}` from above, and nothing else. What status does each of these get: 200, 404 or 422?

```text
/meetings/3
/meetings/march
/meeting/3
/meetings
```

<details>
<summary>The answers</summary>

`200`, `422`, `404`, `404`.

`march` fits the route, but it isn't an `int`. `/meeting/3` has no `s`, so no route fits. `/meetings` is missing a piece, so no route fits either.

</details>

## Steps

All four routes go in `app.py`. The list `NAMES` is there already.

1. `GET /` answers `{"message": "Karibu Umoja!"}`. Start the app and look at it in your browser before you go on.
2. `GET /fines` with `late` and `absent`, both numbers, both 0 when left out. It answers `{"total": ...}`: 50 shillings for each time late, and 100 for each time absent. Try `/fines?late=2&absent=1`.
3. `GET /members` answers `{"members": [...]}`, the names that contain `search`. Capital letters don't matter. Without `search`, all twelve.
4. `GET /members/{number}` answers `{"number": 5, "name": "Halima Yusuf"}`. The first member is number 1, not 0. For a number we don't have: status 404 and the detail `There is no member with that number.`
5. Check your work, then try everything again at `/docs`:

   ```bash
   python course.py test 67
   ```

## The kata: Be the Router

How does FastAPI know that `/members/5` belongs to `/members/{number}`? In `kata.py`, write `match(pattern, path)`. Cut both at every `/`, and compare piece by piece. A piece in curly brackets fits anything that isn't empty, and catches it.

`match("/members/{number}", "/members/5")` returns `{"number": "5"}`. When it doesn't fit, return `None`. When it fits and there was nothing to catch, return `{}`.

## When you're stuck

- **`Error loading ASGI app. Attribute "app" not found in module "app"`**: the name `app` is missing in `app.py`, or it's spelled differently.
- **`{"detail":"Not Found"}` for a route you did write**: compare the address letter by letter. Did you save the file? Is there a red error in the terminal?
- **`address already in use`**: your app is still running in another terminal. Stop it there with `Ctrl+C`.
- **`/members/0` shows Musa Hassan**: `NAMES[0 - 1]` is the last one (Day 20). Check the number before you use it.
- **`{"detail":"Method Not Allowed"}`**: the address is right, but the method isn't. Is it `@app.get`?

## Check yourself

1. Why does `/fines?late=two` answer 422, when you never wrote a check?
2. What's the difference between `/members/5` and `/members?search=5`?
3. Your app runs on your laptop. Can Mzee Ouma open `http://127.0.0.1:8000` on his phone?

<details>
<summary>Answers</summary>

1. Because you wrote `late: int`. FastAPI turns the text into that type, and refuses when it can't.
2. The first is one thing: member 5. The second is the whole list of members, made smaller by a search. Use the path for *which one*, and the query for *how you want to see it*.
3. No. `127.0.0.1` always means "the computer I'm on". On his phone, that's the phone.

</details>

## Sources

- [FastAPI: first steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [FastAPI: path parameters](https://fastapi.tiangolo.com/tutorial/path-params/)
- [FastAPI: query parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
