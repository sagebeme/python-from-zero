# Day 70: Fill In the Form

## The brief

Juma Ali has joined Umoja. To add him, somebody has to open your Python file. That somebody is always you.

Njeri wants to do it herself, from a page. So it has to be a form that forgives: when a digit is missing from the phone number, it should say so, next to the box, and keep everything else she typed.

## What you'll use

### What a form is

```text
<form method="post" action="/join">
  <label for="name">Name</label>
  <input id="name" name="name" value="">
  <button>Add</button>
</form>
```

- `action` is the address it goes to, and `method="post"` says how.
- `name` is what your program will call this value. Without a `name`, the browser doesn't send the box at all.
- `value` is what's in the box already.
- The **label** belongs to the box with the `id` that stands in `for`. Then touching the word also opens the box, and a blind person's phone reads the word aloud. A box without a label is a riddle.

### How it arrives

On Day 68 the body was JSON. A form sends something else: `name=Juma+Ali&phone=0700000113`. So you have to say that a value comes from a form:

```python
from typing import Annotated

from fastapi import FastAPI, Form

app = FastAPI()


@app.post("/join")
def join(name: Annotated[str, Form()] = "", phone: Annotated[str, Form()] = "") -> dict[str, str]:
    return {"name": name, "phone": phone}
```

Why the default `""`? FastAPI treats an empty box as one that's missing. Without a default, somebody who forgets the name gets a white page with JSON. With it, your function runs, and you can say it kindly yourself.

### Show the mistakes, keep the rest

Collect the mistakes in a dictionary, with the name of the box as the key:

```python
mistakes = {}
phone = "0700"
if len(phone) != 10:
    mistakes["phone"] = "A phone number has 10 digits."
print(mistakes)
print("fine" if not mistakes else "show the form again")
```

```output
{'phone': 'A phone number has 10 digits.'}
show the form again
```

Then you show the same page again, with three things: what was typed, the mistakes, and the status 422. The template puts each message under its own box.

### When all is well: send them away

After a good form, don't answer with a page. If you do, and Njeri presses "reload", the browser sends the form **again**, and Juma is in the list two times.

Answer with a **redirect** instead: the status **303** and an address. It means "Done. Now go and look there." The browser asks for that page with a normal `GET`, and reloading it does no harm. This is called *Post/Redirect/Get*, and good websites do it everywhere.

```python
from fastapi.responses import RedirectResponse

answer = RedirectResponse("/", status_code=303)
print(answer.status_code, answer.headers["location"])
```

```output
303 /
```

## Predict first

```python
import re

for phone in ["0700000113", "0700 000 113", "07000001130"]:
    print(bool(re.fullmatch(r"0[17][0-9]{8}", phone)))
```

<details>
<summary>What it prints</summary>

```output
True
False
False
```

`fullmatch` (Day 41) wants the whole text to fit: a 0, then a 1 or a 7, then exactly eight digits. The second has spaces in it. The third has a digit too many, which `re.match` would have let through.

</details>

## Steps

1. `checks.py`, `find_mistakes(name, phone, taken)`: return a dictionary with a message for each box that's wrong. The four messages are in the comment. Spaces around a value are fine: ignore them. If the number isn't a phone number at all, don't also look whether it's taken.
2. `templates/join.html`: the box for the name is finished. Make the one for the phone number: label, box and message. Look at it with `python course.py serve 70`.
3. `app.py`, `POST /join`: call `find_mistakes`. With mistakes, show `join.html` again with status 422. It needs `name`, `phone` and `mistakes`. Without mistakes, add the member to `book.MEMBERS` (without spaces around), and send the browser to `/` with a 303.
4. Try it like Njeri: leave everything empty, forget a digit, use Halima's number, and at last do it right. Then reload the page. Is Juma in the list once?

   ```bash
   python course.py test 70
   ```

## The kata: What the Browser Sends

In `kata.py`, `read_form(body)` turns `"name=Juma+Ali&phone=0700000113"` into a dictionary. In this text a `+` is a space, and special characters are written as `%26` and the like, because `&` and `=` already have a job. `unquote_plus` turns a piece back. Think about the order: first cut, then turn back.

## When you're stuck

- **A white page with `"Field required"`**: a parameter has no default. Write `= ""` after `Annotated[str, Form()]`.
- **`Form data requires "python-multipart" to be installed`**: install the later packages again (Day 38).
- **The phone number never arrives**: the `<input>` has an `id`, but no `name="phone"`.
- **`{"detail":"Method Not Allowed"}`**: the page exists for `GET`, but not for `POST`. Did you write `@app.post("/join")`?
- **After a mistake the box is empty**: put `value="{{ phone }}"` in the box, and `"phone": phone` in the dictionary for the template.
- **After the redirect the browser says `Method Not Allowed`**: you used `RedirectResponse("/")` without a status. Its own choice, 307, sends the form on to the next page. Use 303.

## Check yourself

1. The box has `type="tel"`, and you could add `required`. Why check again in Python?
2. What goes wrong when you answer a good form with a page and a 200?
3. Why is `find_mistakes` a function of its own, and not part of the route?

<details>
<summary>Answers</summary>

1. The browser's checks are help for the person typing. Anybody can send a form without a browser, as your tests do. What arrives at the server is only checked if the server checks it.
2. Reloading sends the form again, and the same thing happens two times. With money, that's bad.
3. So you can test it with plain text, without a website. And tomorrow another route can use it.

</details>

## Sources

- [FastAPI: form data](https://fastapi.tiangolo.com/tutorial/request-forms/)
- [MDN: 303 See Other](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/303)
- [MDN: the label element](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/label)
