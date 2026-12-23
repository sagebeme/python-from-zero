# How we write code in this course

Ten habits. The solutions keep to them, and so should you. Each one says where you learn it.

**1. Know what "done" means before you start.** Say it in one sentence: "`fee(0)` returns 0, and a minus number is refused." Then you know what to test (Day 45).

**2. Do only what was asked.** No extra options "for later". Less to read means less to break.

**3. Names say what things are.** `savings`, not `s`. `is_late`, not `flag`. If you need a comment to explain a name, find a better name (Day 2).

**4. One function, one job.** If you describe it with "and", it's probably two (Day 14).

**5. A docstring says how to use it.** What goes in, what comes out, what can go wrong. Not how it works inside (Day 14).

**6. Comments say why, not what.** `# M-Pesa sends the same message twice sometimes` helps. `# add one` doesn't.

**7. Catch only the mistake you expect.** `except ValueError`, never a bare `except:`. A hidden error comes back later, and bigger (Day 33).

**8. Money is a whole number.** Whole shillings, or whole cents. Never `float` (Day 4).

**9. No secrets in code.** Passwords and keys live in `.env` or in the environment, and never in Git. If one gets out, change it. Deleting it isn't enough (Day 75).

**10. The AI proposes, your code decides.** Check what comes back. Do the sums in Python. Ask a person before anything is changed (Days 87 and 94).

## Before you say "it works"

- You tried it with nothing, with one, and with many.
- You tried what should *not* work: a minus number, an empty name, a missing file.
- `python course.py test N` passes.
- You could explain each line to Halima.

## Tools

[Ruff](https://docs.astral.sh/ruff/) checks the style and finds common mistakes, and [mypy](https://mypy.readthedocs.io/) checks the type hints. You meet both on Day 51.
