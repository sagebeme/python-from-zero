# Day 77: Out in the World

## The brief

"And when can I open it on my phone?" It's the third time Mzee Ouma asks. The website runs on your laptop. When you close the lid, it's gone.

To be there for everybody, it has to run on a computer that's always on, has an address, and is looked after. Moving it there is called **deploying**. Most trouble on that day comes from small forgotten things, so today you write a program that remembers them for you.

## What you'll use

### What a host does

A **host** is a company that runs your program on its computers. It gets your code (often from GitHub), installs your packages, starts your app, and starts it again when it falls over. You need to give it three things:

1. **`requirements.txt`** (Day 38), with fixed versions. `fastapi==0.168.4` gives the host what you tested. `fastapi` alone gives it whatever is newest that day.
2. **A start command.** `course.py serve` is for your laptop. On a host it's something like this:

   ```bash
   uvicorn app:app --host 0.0.0.0 --port 8000
   ```

   `0.0.0.0` means "listen to everybody", and not only to this computer. Many hosts choose the port themselves, and say how to pass it on. There's no `--reload`: that's for writing code.
3. **The settings** (Day 75). Every host has a page where you type them in. They never go in Git.

### HTTPS, and the padlock

With plain `http`, everybody on the way can read along: the phone company, or the café with the free wifi. **HTTPS** locks the messages, and also proves that the site is the one in the address bar. It needs a **certificate**. Many hosts arrange one for you, and Let's Encrypt gives them out for free. No website with a login should be without it. Then set `UMOJA_HTTPS=yes`, so the cookie never travels unlocked.

### Three things that change out there

- **The disk may forget.** On some hosts, files that your app writes are gone after each restart. Your `umoja.db` is such a file. Ask this first: *where is my database, and who makes copies of it?*
- **Strangers visit.** `/docs` shows every route. That's handy for you, and for them. Switch it off.
- **Nobody is looking.** So many hosts ask your app again and again: are you well? For that you make a **health route**. It doesn't only say "I'm alive", it also asks the database something small. When that fails, it answers **503**, "not able to right now".

```python
from fastapi.responses import JSONResponse

answer = JSONResponse({"status": "no database"}, status_code=503)
print(answer.status_code, answer.body.decode())
```

```output
503 {"status":"no database"}
```

### Where? What three hosts say

**Not tested.** We didn't put this website on any host. This is what we read on their own pages on 24 December 2026. Prices and rules change, so read them again before you choose.

| Host | Free plan | Look out for |
|---|---|---|
| [Render](https://render.com/docs/free) | yes, for web services | Sleeps after 15 minutes without visitors, and takes about a minute to wake up. Its disk forgets: an SQLite file is lost at each restart, deploy or sleep. A disk that stays needs a paid service |
| [PythonAnywhere](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) | yes: one web app, 512 MiB of disk | A free web app expires after one month. FastAPI is possible, but they call that kind of website [experimental](https://help.pythonanywhere.com/pages/ASGICommandLine/), and don't promise it for free accounts |
| [FastAPI Cloud](https://fastapicloud.com/pricing) | yes, without a bank card: up to 3 apps | Apps are switched off when nobody visits. We found nothing about whether files stay, so ask before you trust it with `umoja.db` |

For the made-up members of this course, any of them is fine to try. For real people's savings, you want a disk that stays, copies every day, and the yes of the members. A small paid service can be the honest answer.

### One program or many?

Sooner or later somebody will ask you: "Is it microservices?" Here's what that means.

- A **monolith** is one program that does everything: pages, login, payments. The chama's website (Days 67 to 78) is one.
- **Microservices** are several small programs, each with one job, that talk to each other over the network.

Splitting sounds tidy, but it has a price:

- A call to a function in your own program always arrives. A request to another program can be slow, or fail. So each one needs a timeout, and a plan for when it goes wrong (Day 60).
- One transaction (Day 57) no longer covers both sides. The payment can be saved in one program, and lost in the other.
- There's more to deploy, to watch, and to keep safe.

| One program when... | Split when... |
|---|---|
| the team is small, or you're just starting | several teams keep waiting for each other |
| you're still finding out what it should do | one part needs far more computers than the rest |
| money must be saved together, or not at all | one part must keep working when another breaks |

**The chama's website.** Twelve members, one database, one person who mends it. A payment and its M-Pesa request must change together. One program, without a doubt.

**A matatu booking app** (made up). At rush hour it sends thousands of text messages: "Your seat is booked." Sending is slow, and a passenger shouldn't stare at the screen until it's done. When the SMS company is down, booking must go on. So the sender is a good first piece to split off. The app writes down "send this", and another program does the sending in its own time.

The rule of thumb: start with one tidy program, cut into modules (Day 35). Split off a part only when you can name the problem that it solves. Clean modules are also what makes a later split possible.

## Predict first

```python
packages = ["fastapi==0.168.4", "jinja2>=3", "# uvicorn", "uvicorn"]
print([line for line in packages if "==" not in line and not line.startswith("#")])
```

<details>
<summary>What it prints</summary>

```output
['jinja2>=3', 'uvicorn']
```

`>=3` means "3 or anything newer". That isn't a fixed version: next month it can be another one.

</details>

## Steps

1. `app.py`, `GET /health`: `{"status": "ok"}`, or `{"status": "no database"}` with a 503. Nothing private goes in there, because everybody can open it.
2. `app.py`: no docs when `settings.https` is true. `openapi_url=None` switches off all three pages.
3. `checklist.py`, `lines_of` and `find_problems`: read two files and three settings, and return a sentence for each problem. The docstring has the exact sentences.
4. Run it on your own folder, and mend the two files that it complains about. The versions are in `requirements-later.txt`, in the course's folder. It'll go on complaining about settings: on your laptop, that's right.

   ```bash
   python course.py run 77 checklist.py
   python course.py test 77
   ```

What a program can't check, you do by hand on the day itself:

- Open the website on a phone, with the wifi off. Is there a padlock?
- Log in, and log out. Open another member's page: 403?
- Restart it at the host. Is everything still in the database?
- Make a copy of the database, and open the copy. A copy that you've never opened is only a hope.

## The kata: Copy the Book

Copying `umoja.db` like any other file can go wrong when somebody is just writing in it. `sqlite3` has a safe way: `source.backup(target)`, with two open connections. In `kata.py`, write `back_up(database, folder, today)`, which makes `umoja-2026-12-24.db`.

## When you're stuck

- **`/health` crashes with `sqlite3.OperationalError`**: put the question to the database inside the `try`, and catch `sqlite3.Error`, the parent of all of them.
- **`/docs` is still there**: the choice belongs in `FastAPI(...)`, where the app is made, and not further down.
- **`FileNotFoundError` in the checklist**: a missing file is something to report, not a crash. Look with `path.is_file()` first.
- **The comment `# .env` counts as `.env`**: compare whole lines, after you've thrown the comments out. `".env" in text` finds it anywhere.
- **On the host: "no open ports" or "can't connect"**: the app listens on `127.0.0.1`, or on another port than the host expects.

## Check yourself

1. The website is on a host whose disk forgets. When will you notice?
2. Why does the health route ask the database, and not only say "ok"?
3. A friend builds a website for one bakery, alone. She wants five microservices: for bread, orders, customers, payments and mail. Which fits, and why?

<details>
<summary>Answers</summary>

1. After the first restart: every payment since the start is gone, and the made-up sample is back. Try it before you put anything real in.
2. An app that's alive and can't reach its database shows an error on each page. The host must hear about that too.
3. One program. She's alone, she's still finding out what it should do, and an order and its payment must be saved together. If sending mail becomes slow one day, that's a problem with a name, and the first part to split off.

</details>

## Sources

- [FastAPI: deployment concepts](https://fastapi.tiangolo.com/deployment/concepts/)
- [FastAPI: about HTTPS](https://fastapi.tiangolo.com/deployment/https/)
- [Martin Fowler: MonolithFirst](https://martinfowler.com/bliki/MonolithFirst.html)
- [Martin Fowler: microservice trade-offs](https://martinfowler.com/articles/microservice-trade-offs.html)
