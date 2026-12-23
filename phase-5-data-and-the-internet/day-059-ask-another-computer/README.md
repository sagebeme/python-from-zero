# Day 59: Ask Another Computer

## The brief

Njeri's book now runs on a small server. Mama Atieno wants a list of the fines, Kevin wants an app, and Musa has an idea for a spreadsheet. If each of them gets a copy of the file, there will be four different books by Friday.

There's a better way. The server keeps the one true book, and other programs ask it for what they need. The door they ask at is called an **API**. Today you write a program that uses one.

## What you'll use

An **API** is a list of addresses made for programs, not for people. Instead of pages, most of them answer with JSON (Day 32). Yesterday you spoke HTTP with `urllib`. Most Python programmers use the package **`requests`** instead (Day 38), because it takes less writing.

`server.py` is ready to use. Its docstring is its instructions: read it first. Then start it in a **second terminal**, and leave it running:

```bash
python course.py run 59 server.py
```

Open <http://127.0.0.1:8059/members> in your browser to see the raw JSON. In Python:

```python
import threading

import requests

from server import make_server

server = make_server(0)
threading.Thread(target=server.serve_forever, daemon=True).start()
address = f"http://127.0.0.1:{server.server_port}"

response = requests.get(f"{address}/payments", params={"member": 4, "kind": "fine"}, timeout=10)
print(response.status_code)
print(response.url.removeprefix(address))
answer = response.json()
print(answer["payments"][0])
print(answer["next"])
```

```output
200
/payments?member=4&kind=fine
{'id': 9, 'member': 4, 'paid_on': '2026-10-10', 'kind': 'fine', 'amount': 50}
None
```

(The first lines start the server inside the example. Your own program doesn't need them, because the server runs in the other terminal.)

- **`params`** becomes the query after the `?`. Spaces and other odd characters are taken care of. A value of `None` is left out.
- **`timeout=10`** gives up after 10 seconds of silence. Without it, `requests` may wait for ever. Always write it.
- **`response.json()`** turns the JSON text into dictionaries and lists.

**A bad status is not an error by itself.** `requests` hands you a 404 as if nothing had happened. Call `raise_for_status()`, which does nothing for a good answer and raises `requests.HTTPError` for 400 and above. Do it before you use the answer.

**Pages.** A big answer comes in pieces. Here, each answer has up to 20 payments and a `next`: the number of the next page, or `null` (in Python `None`) on the last one. Forget this, and your program quietly works with the first 20 only. Every API does pages in its own way, so read its instructions.

**Sending.** `requests.post(url, json=data, timeout=10)` turns `data` into JSON and sends it in the body. This server answers 201 (created) with the new id, or 400 with an explanation: `{"error": "no such member"}`.

## Predict first

Many APIs give back things inside things. What does this print?

```python
answer = {
    "meeting": {"date": "2027-01-09", "place": {"name": "Njeri's house", "town": "Kisumu"}},
    "coming": [{"name": "Halima", "guests": 0}, {"name": "Kevin", "guests": 2}],
}
print(answer["meeting"]["place"]["town"])
print(answer["coming"][1]["guests"])
print(len(answer["coming"]))
```

<details>
<summary>What it prints</summary>

```output
Kisumu
2
2
```

Go one step at a time, from the left. `answer["coming"]` is a list, `[1]` is its second dictionary, and `["guests"]` is a value in that one. When you're lost in an answer, print `answer.keys()` and go down from there.

</details>

## Steps

All in `api.py`. The parameter `server` is the address without a `/` at the end, such as `http://127.0.0.1:8059`.

1. `get_json(url, params)`: send a `GET` with a timeout, check the status, and return the data. The other functions can use this one.
2. `member_names(server)`: a dictionary such as `{1: "Atieno Odhiambo", ...}`.
3. `all_payments(server, kind)`: ask for page 1, then for the page that `next` names, until it's `None`. Return one list.
4. `send_payment(server, payment)`: `POST` it and return the new id. For a 400, raise a `ValueError` with the server's own explanation, so that the person at the keyboard learns what's wrong.
5. Check your work, then run it with the server on:

   ```bash
   python course.py test 59
   python course.py run 59 api.py
   ```

   Run it twice: the number of payments goes up. The server keeps them until you stop it.

## The kata: Will It Rain?

Umoja meets outside. In `kata.py`, `dry_days(answer, limit)` gets a weather API's answer and returns the dates with less than `limit` millimetres of rain. The shape is a common one: two lists, side by side.

```text
{"daily": {"time": ["2027-01-08", "2027-01-09"], "precipitation_sum": [7.5, 0.0]}}
```

A value can be `None` when nobody knows. Leave that day out.

**Needs the internet** (an extra, not tested): that's the real shape of [Open-Meteo](https://open-meteo.com/), a weather service that's free for non-commercial use and needs no account. Kisumu is at about -0.09, 34.77:

```python
import requests

from kata import dry_days

place = {"latitude": -0.09, "longitude": 34.77, "daily": "precipitation_sum", "timezone": "Africa/Nairobi"}
response = requests.get("https://api.open-meteo.com/v1/forecast", params=place, timeout=10)
response.raise_for_status()
print(dry_days(response.json()))
```

## When you're stuck

- **`requests.exceptions.ConnectionError`**: nobody's listening. Is `server.py` running in the other terminal, and is the port 8059?
- **`requests.exceptions.JSONDecodeError`**: the answer isn't JSON. Print `response.status_code` and `response.text[:200]`. It's often an error page made for people.
- **`TypeError: list indices must be integers or slices, not str`**: you have a list where you expected a dictionary. `/members` answers with a list.
- **I only get 20 payments**: you read the first page. Look at `next`.
- **It never stops**: `page` never becomes `None`. Set it from the answer, in the loop.
- **The server answers 400 to my `POST`**: did you write `data=` instead of `json=`?

## Check yourself

1. `requests.get(...)` gave no error. Did it work?
2. `/members` sends names, but no phone numbers. Why might that be on purpose?
3. Why use `params=` instead of an f-string with `?kind=...`?

<details>
<summary>Answers</summary>

1. You only know that a server answered. It may have said 404 or 500. `raise_for_status()` tells you.
2. An API should give away only what its users need. A phone number that isn't sent can't leak.
3. Because of values such as `Mama Atieno & sons`. The `&` would start a new parameter. `params` writes it as `%26`.

</details>

## Sources

- [Requests: quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)
- [MDN: working with JSON](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON)
- [Open-Meteo: documentation](https://open-meteo.com/en/docs)
