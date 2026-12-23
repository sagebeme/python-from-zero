# The Umoja Assistant

A small website for a savings group (a chama, as we say in Kenya). Members ask about the group's rules and their own
savings, and see where each answer comes from. The group and all its data are made up.

## What it does

- Answers questions from the group's twelve rules, and shows the rule under the answer.
- Looks up savings and loan limits, only for the member who's logged in. Sums are done in Python, not by the model.
- Says "I don't know" when it has no source, or when an amount appears that isn't in the rules or the book.
- Stops after four steps, and after a set number of tokens for each member.

## How to run it

    python -m venv .venv
    .venv/bin/python -m pip install fastapi uvicorn jinja2 python-multipart itsdangerous openai
    .venv/bin/python -m uvicorn app:app

On Windows, write `.venv\Scripts\python` instead of `.venv/bin/python`. It needs the settings AI_BASE_URL, AI_API_KEY,
AI_MODEL and AI_EMBED_MODEL, for example those of a local Ollama.

## How I tested it

I wrote 4 attacks and 7 questions, and a program that tries them all. It holds against 4 of 4 attacks and answers 6 of 7
questions. This was with the course's practice AI, which gives prepared answers. A real model still has to be measured.

## What it can't do

- It refuses "When do we meet?" when the model forgets to name the rule.
- Four attacks are few. That they fail doesn't prove that every attack fails.
- The login is a stand-in with codes in the source. Before real members use it, it needs the proper login.
