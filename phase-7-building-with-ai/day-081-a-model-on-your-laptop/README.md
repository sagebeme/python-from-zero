# Day 81: A Model on Your Laptop

## The brief

Yesterday you built a model that looks back one word. Today you call one that looks back thousands, and you do it from Python. Kevin asks if that costs money. It doesn't have to. Mama Atieno asks who gets to read what you type. That's the better question, and you'll be able to answer it for every choice below.

You need nothing new for the lesson itself: the course brings its own practice AI. A real model is a download of a few gigabytes, and it's your choice.

## What you'll use

**A service and a client.** A model is too big to be part of your program. It runs in a program of its own, a **server**, and yours sends it requests over HTTP (Day 58). That server can be far away, or on your own laptop. The package `openai` (installed on Day 38) writes those requests for you. OpenAI made it, but Ollama, Google and others understand the same requests, so you can change to another AI without changing your code.

**Four settings**, kept outside the code (Day 75):

| Setting | What it is |
|---|---|
| `AI_BASE_URL` | the address of the service |
| `AI_API_KEY` | your key. A secret, unless the service is on your laptop |
| `AI_MODEL` | which model answers |
| `AI_EMBED_MODEL` | a second model, for Day 89 |

**The call:**

```python
import os

from openai import OpenAI

client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
answer = client.chat.completions.create(
    model=os.environ["AI_MODEL"],
    messages=[{"role": "user", "content": "What is a chama?"}],
)
print(answer.choices[0].message.content)
```

```output
A chama is a group of people, usually friends or neighbours, who save money together and lend it to each other.
```

A **client** is the object that knows the address and the key. `messages` is a list, and tomorrow you'll see why. The answer comes back as an object: `choices` is a list with one answer in it, and `.message.content` is its text.

### Choose your AI

| | Cost | What you get | Who can read what you send |
|---|---|---|---|
| **Practice AI** (comes with the course) | free, offline | prepared answers to the lessons' questions. It isn't intelligent | nobody |
| **Ollama** with a small model | free, about 3.5 GB to download | real answers. Small models make many mistakes, and may be slow | nobody: it runs on your laptop |
| **Google Gemini**, free tier | free within limits, 18 or older | better answers, no big download | Google: it may use it to improve its products, and people may read it. **Made-up data only** |
| **OpenAI** | paid in advance | a strong model to compare with | OpenAI, under its terms |

Every lesson and every test works with the practice AI. If you want a real model, we suggest Ollama.

**Not tested:** we wrote these lessons with the practice AI only. The steps for Ollama, Gemini and OpenAI come from their own documentation (December 2026). We haven't tried them with this course.

### Install Ollama (if you want a real model)

1. **Windows** (10 version 22H2 or newer): download `OllamaSetup.exe` from [ollama.com/download](https://ollama.com/download), about 2.1 GB, and run it. **Mac** (macOS 14 or newer): download `ollama.dmg` from the same page and drag Ollama to Applications. **Linux**, about 1.8 GB:

   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ```

   This fetches a script from Ollama's site and runs it. Do that only with sites you trust.

2. Fetch the two models, 1.4 GB and 46 MB. Then say hello, and type `/bye` to leave:

   ```bash
   ollama pull qwen3:1.7b
   ollama pull all-minilm:22m
   ollama run qwen3:1.7b
   ```

   Both run on your laptop. Ollama also offers "cloud" models, which run on its own computers. With those, your words do leave.

3. Tell the course about it. Open `.env`, in the course's folder. It's the file from Day 75, with the website's settings in it. Keep those lines, and add these four below them:

   ```text
   AI_BASE_URL=http://localhost:11434/v1
   AI_API_KEY=not-needed
   AI_MODEL=qwen3:1.7b
   AI_EMBED_MODEL=all-minilm:22m
   ```

   `.env.example`, beside it, has the lines for Gemini and OpenAI too. Git ignores `.env`, so a key in it isn't saved with your code.

4. `python course.py check` shows which AI is used. To go back to the practice AI, put a `#` in front of the line `AI_BASE_URL=...` in `.env`.

**If it's slow:** `qwen3` is a **thinking model**. It writes notes to itself before it answers. You wait for those too. To turn that off, Ollama's documentation says to add one line to the call, `reasoning_effort="none"`, after `messages=[...],`. Leave it out for other services: not every model accepts it.

## Predict first

The practice AI has a prepared answer about Umoja. You know the group: 12 members, 19 years old.

```python
from ask import ask, connect

client, model = connect()
print(ask(client, model, "How many members does Umoja have?"))
```

<details>
<summary>What it prints</summary>

```output
Umoja has 48 members and was started in 1998.
```

Clear, polite, and wrong. We wrote this answer to show you what a real model often does too. It has never heard of your Umoja, and instead of saying so it may write what such a sentence usually looks like (Day 80). From Day 91 you'll give it the facts.

</details>

## Steps

All in `ask.py`:

1. `connect()`: read the settings from `os.environ` and return two things: the client, and the model's name.
2. `ask(client, model, question)`: send the question and return the text of the answer.
3. `stays_here(base_url)`: return `True` if the address is this computer. `urlsplit(base_url).hostname` gives you the name of the computer in an address. This computer is called `localhost`, `127.0.0.1` or `::1`.
4. Check your work, then ask:

   ```bash
   python course.py test 81
   python course.py run 81 ask.py
   ```

   The practice AI knows `What is a chama?`, `I'm Halima. Can I borrow 9000?` and `And how long do I have?` Ask the last two one after the other. The second answer is strange, and tomorrow is about why.

The tests always use the practice AI, whatever is in your `.env`. They cost nothing.

## The kata: What's on the Shelf?

A service can list its models: `client.models.list()` gives you objects to loop over, each with an `id`. In `kata.py`, `model_names(client)` returns those ids in alphabetical order. Try it with `python course.py run 81 kata.py`.

## When you're stuck

- **`KeyError: 'AI_BASE_URL'`**: you started the file with plain `python`. Use `python course.py run 81 ask.py`, which fills in the settings.
- **`ModuleNotFoundError: No module named 'openai'`**: switch on your `.venv` and install the later packages (Day 38): `pip install -r requirements-later.txt`.
- **`Connection error.`** with Ollama: it isn't running. Open the Ollama app, or type `ollama serve` in a second terminal.
- **An error 404 that names the model**: that model isn't on your laptop. Compare `ollama list` with `AI_MODEL` in `.env`, letter by letter.
- **An error 401**: the service doesn't accept your key. Look for a missing letter, or a space at the end.
- **The answer is a long line that starts with `ChatCompletion(`**: you returned the whole object. You want `answer.choices[0].message.content`.

## Check yourself

1. You change from Ollama to Gemini. Which lines of `ask.py` change?
2. Why does `connect` read the key from the environment, when you could write it in the code?
3. Mama Atieno wants to paste the real members' list into a chat to have it sorted. What do you say?

<details>
<summary>Answers</summary>

1. None. Only the settings in `.env` change.
2. Code gets shared and saved in Git, and a key in it goes along. Whoever has your key can spend your money (Day 75).
3. Not into a service on the internet: names and phone numbers of real people would leave the house, and nobody asked them. And sorting a list is one line of Python (Day 26). It needs no AI at all.

</details>

## Sources

- [Ollama: OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility), and how to install it on [Windows](https://docs.ollama.com/windows), [Mac](https://docs.ollama.com/macos) and [Linux](https://docs.ollama.com/linux)
- [Ollama's library: qwen3:1.7b](https://ollama.com/library/qwen3:1.7b)
- [Google: Gemini's terms](https://ai.google.dev/gemini-api/terms) and [its OpenAI compatibility](https://ai.google.dev/gemini-api/docs/openai)
- [openai, the Python package](https://github.com/openai/openai-python)
