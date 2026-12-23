# Day 73: Who Are You?

## The brief

Halima opened the website, and saw what everybody has saved. "So everybody sees mine too?" Yes. That has to stop.

Before you can show people only their own savings, you must know who's asking. That takes two things: a password that nobody can steal from your database, and a way to remember a visitor from one page to the next.

## What you'll use

### Never keep a password

If `umoja.db` ever gets into the wrong hands, every password in it is known, and many people use the same one for their email. So you don't keep it. You keep a **hash**: text made from the password by a calculation that only goes one way. When Halima logs in, you do the same calculation again, and compare the results.

Two things make a good password hash:

- It's **slow**, on purpose. A thief wants to try a million passwords a second. `hashlib.scrypt` can be told how much work to do. We use `n=2**14, r=8, p=5`, one of the settings that OWASP (a group that writes advice on web security) recommends. A login takes a fraction of a second. A million guesses take a laptop days.
- It has **salt**: some random bytes, new for each password, stored next to the hash. Without salt, two members with the same password would have the same hash.

```python
import hashlib

for salt in [b"salt-for-halima!", b"salt-for-kevin!!"]:
    print(hashlib.scrypt(b"karibu", salt=salt, n=2**14, r=8, p=5).hex()[:16])
```

```output
174dd484346b61ed
ccc879c3176f1ed3
```

Same password, different salt, different hash. (`.hex()` writes bytes as text.) Real salt comes from `secrets.token_bytes(16)`. The module `secrets` makes random values that can't be guessed. `random` (Day 12) can be guessed, so it's only for games.

What we store is one piece of text: `scrypt$16384$8$5$salt$hash`. The costs are in it, so you can raise them in a few years and still check old passwords.

To compare two secrets, use `hmac.compare_digest(a, b)` and not `==`. `==` stops at the first difference, so it answers a tiny bit faster the more is wrong at the start. With patience, that can be measured.

### Remembering a visitor

Each request stands alone. The server doesn't know that the one who asks for `/` is the one who logged in a second ago. A **cookie** solves that: a short text that the server gives to the browser, and the browser sends back with each request.

What stops Kevin from writing "I'm member 1" in his cookie? A **signature**. `SessionMiddleware` puts a code behind the text, made with a secret key that only the server has. Change one letter, and the code no longer fits. (**Middleware** is a layer around your app: every request passes through it on the way in, and every answer on the way out.)

In a route it's a dictionary, `request.session`. Put something in, and it's there on the next request:

```text
request.session["member_id"] = 5        remember
request.session.get("member_id", 0)     who is it? 0 when nobody is logged in
request.session.clear()                 forget
```

## Predict first

This is a cookie that our app gave to a browser. Can the person who has it read what's inside?

```python
import base64

cookie = "eyJtZW1iZXJfaWQiOiA1fQ==.aUvT0A.Qk3xYf0r9"
print(base64.b64decode(cookie.split(".")[0]).decode())
```

<details>
<summary>What it prints</summary>

```output
{"member_id": 5}
```

Yes. **Signed isn't secret.** The visitor can read the cookie, but can't change it. So put only a number in it, and never a password or anything private.

</details>

## Steps

1. `passwords.py`: write `hash_password` and `check_password`. In `check_password`, take the costs and the salt from `stored`, not from `N`, `R` and `P`.
2. `app.py`, `current_member`: find the member whose id is in the session. Nobody there? Then `raise HTTPException(status_code=303, headers={"Location": "/login"})`. It's a redirect that you can raise from inside a dependency.
3. `app.py`, `login`: the four steps are in the comment. Two of them need a word more:
   - A wrong phone number and a wrong password give **the same** message. Otherwise the page tells strangers who is a member. For the same reason you check against `NOBODY` when there's no such login: an answer that comes at once would tell it too.
   - Clear the session before you put the new member in it. What was in it belongs to an earlier visitor.
4. `app.py`, `POST /logout`. It's a form and not a link, because it changes something.
5. Give Halima a password, and log in as her. A password that's asked with `getpass` stays invisible while you type:

   ```bash
   python course.py test 73
   python course.py run 73 add_login.py 0700000105
   python course.py serve 73
   ```

`add_login.py` wants 15 letters or more. Length helps more than strange characters: `my goat eats blue maize` is easy to remember and hard to guess.

## The kata: Five Tries

A slow hash helps, but somebody can still sit and guess. In `kata.py`, `must_wait(wrong, now)` gets the times of the wrong tries for one phone number. Return `True` when five or more of them were in the last 15 minutes. You'll meet this rule again in the project on Day 78.

## When you're stuck

- **`TypeError` about `str` and `bytes`**: `scrypt` works with bytes. Text becomes bytes with `.encode()`. Hex becomes bytes with `bytes.fromhex(...)`.
- **The right password is refused**: print `stored.split("$")`. There are six pieces, and the first is `scrypt`. Are you hashing with the salt from `stored`, or with a new one?
- **`AssertionError: SessionMiddleware must be installed to access request.session`**: the line `app.add_middleware(...)` is missing.
- **The browser says "too many redirects"**: `/login` itself asks for a member who's logged in. It must be open to everybody.
- **You're logged out each time you save a file**: that's true, and on purpose for today. The app makes a new key each time it starts. Day 75 mends it.

## Check yourself

1. Kevin forgot his password. Can Mama Atieno look it up for him?
2. Why is a fast hash like SHA-256 a bad choice for passwords?
3. Somebody copies `umoja.db`. What can they do with the table `logins`?

<details>
<summary>Answers</summary>

1. No, and nobody can. She can only give him a new one, with `add_login.py`.
2. Because it's fast. A thief with the database can try billions of passwords a second. With scrypt, each try costs time and memory.
3. Guess, one password at a time, slowly, for each member apart. Short and common passwords still fall. That's why length matters.

</details>

## Sources

- [OWASP: password storage cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [OWASP: authentication cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [Python documentation: `hashlib.scrypt`](https://docs.python.org/3/library/hashlib.html#hashlib.scrypt)
- [Starlette: SessionMiddleware](https://starlette.dev/middleware/)
