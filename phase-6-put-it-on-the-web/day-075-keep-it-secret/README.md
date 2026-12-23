# Day 75: Keep It Secret

## The brief

You want to show Musa your code, so you put it on GitHub. In `app.py` stands the key that signs the cookies. Whoever has that key can write "I'm member 1" and sign it themselves. They don't need a password any more.

And Njeri sends you the app's log, "because something didn't work". In it are her phone number and, a line further, a password. Two leaks, and nobody broke in anywhere.

## What you'll use

### Settings come from outside

Things that are secret, or that differ between your laptop and the real website, don't belong in the code. They go in **environment variables**: names with values that a program gets when it starts. Python has them in `os.environ`, which works like a dictionary of text.

To save you from typing them each time, `course.py` reads a file called `.env` in the course's folder. It has lines like `NAME=value`. Git ignores it (look in `.gitignore`). What you *do* put in Git is `.env.example`: the names, and an explanation, without the values.

Read all settings **in one place**, when the app starts. If something is missing, stop right there, with a clear message:

```python
def port(env: dict[str, str]) -> int:
    text = env.get("PORT", "8000")
    if not text.isdigit():
        raise ValueError("PORT must be a number.")
    return int(text)


print(port({}))
print(port({"PORT": "9000"}))
port({"PORT": "ninety"})
```

```output
8000
9000
ValueError: PORT must be a number.
```

An app that doesn't start is a small problem: you see it at once. An app that starts and fails on Saturday, when a member logs in, is a big one. This is called **failing early**. The message says which setting is wrong, but never shows its value.

The function gets `env` as a parameter. So a test can hand it a small dictionary, and leave the real settings alone.

### A log instead of `print`

A **log** is the app's diary. The module `logging` writes the time and a **level** with each line:

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
log = logging.getLogger("umoja")

log.debug("too small to mention")
log.info("member %s logged in", 5)
log.warning("wrong login for %s", "*******105")
```

```output
INFO umoja: member 5 logged in
WARNING umoja: wrong login for *******105
```

`INFO` is for normal things, `WARNING` for odd ones, and `ERROR` for what's broken. With `level=logging.INFO`, anything smaller is left out. The value goes in at `%s`, and stands after the comma.

### What never goes in a log

People copy logs, mail them, and keep them for years. So write down enough to find a problem, and no more:

| Never | Instead |
|---|---|
| passwords, also wrong ones (often a typo away from the right one) | nothing |
| keys, cookies, csrf words | nothing |
| whole phone numbers | the last three digits, or the member's id |
| a whole form or request | the one thing you need |

## Predict first

```python
from dataclasses import dataclass, field


@dataclass
class Settings:
    database: str
    secret_key: str = field(repr=False)


settings = Settings("umoja.db", "7f3a")
print(settings)
print(f"key: {settings.secret_key}")
```

<details>
<summary>What it prints</summary>

```output
Settings(database='umoja.db')
key: 7f3a
```

`repr=False` leaves the field out when somebody prints the whole object, which is how most secrets end up in a log. It's no safe: whoever asks for the key by name gets it.

</details>

## Steps

1. `settings.py`, `Settings` and `read_settings(env)`: the docstring lists the three settings. Collect **all** problems, and raise one `SettingsError` with all of them in one message. Printing a `Settings` must not show the key.
2. `private.py`, `mask_phone(phone)`: `0700000105` becomes `*******105`. Anything that isn't 10 digits becomes `(not a number)`. People do type their password in the wrong box.
3. `app.py`: read the settings from `os.environ`, and use them for the database, the key and the cookie. Then write two lines in the log: who logged in, and which number had a wrong login.
4. Make a key of your own. This prints 64 random characters:

   ```bash
   python -c "import secrets; print(secrets.token_hex(32))"
   ```

   Open the file `.env` in the course's folder, next to `course.py`. If it isn't there, make it. Add one line, with your own characters after the `=`:

   ```text
   UMOJA_SECRET_KEY=your-64-characters
   ```

5. Check your work. Then start the app, once with the line and once without. After a restart you should still be logged in:

   ```bash
   python course.py test 75
   python course.py run 75 add_login.py 0700000105
   python course.py serve 75
   ```

`UMOJA_HTTPS=yes` is for the real website on Day 77. The browser then only sends the cookie over HTTPS. Leave it out on your laptop, or some browsers won't keep you logged in.

## The kata: Tidy the Log

Somebody wants to help, and asks for your log. In `kata.py`, `tidy_log(text)` masks every phone number in a piece of text: `0700000105`, `254700000105` and `+254700000105` all become `*******105`. Longer and shorter numbers aren't phone numbers, so leave them. `re.sub` replaces what a pattern finds. `(?<![0-9])` in front means "with no digit before it", and `(?![0-9])` behind means "with no digit after it".

## When you're stuck

- **`SettingsError: UMOJA_SECRET_KEY is missing.` when you start the app**: well done, that's your own message. Is the line in `.env`, in the folder where `course.py` is? On Windows, check that the file isn't called `.env.txt`.
- **`KeyError: 'UMOJA_HTTPS'`**: use `env.get("UMOJA_HTTPS", "no")` for a setting that may be missing.
- **`https` is always true**: `bool("no")` is `True`, because it's text that isn't empty. Compare: `https == "yes"`.
- **`TypeError: not all arguments converted during string formatting`**: each value after the comma needs its own `%s` in the message.
- **The key was in Git for a day**: then it's known, also after you delete it, because Git remembers. Make a new key. Everybody has to log in again, and that's all.

## Check yourself

1. Why does `.env.example` go in Git, and `.env` not?
2. Is it safe to log a *wrong* password?
3. You change `UMOJA_SECRET_KEY`. What do the members notice?

<details>
<summary>Answers</summary>

1. The example only has names and explanations, so somebody new knows what the app needs. The real one has the secrets.
2. No. It's usually the right one with a typo, or the right one for another website.
3. They're all logged out. Their cookies were signed with the old key. Nothing else changes: passwords don't depend on it.

</details>

## Sources

- [The Twelve-Factor App: config](https://12factor.net/config)
- [Python: logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [OWASP: logging cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
