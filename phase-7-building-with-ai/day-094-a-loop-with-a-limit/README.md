# Day 94: A Loop with a Limit

## The brief

"Can Halima borrow 9,000, and what will it cost her?" One question, but two lookups: first her savings, then the cost. Yesterday's program allowed only one round trip.

Mama Atieno also wants to say "Halima paid 500" and have it written in the book. That's a different kind of request. Reading the book is harmless. Writing in it isn't. "The machine may look," she says. "Before it *writes*, it asks me."

## What you'll use

You'll hear the word **agent** everywhere. It means this: a model that uses tools in a **loop**, and chooses the next step itself, until the job is done. In words:

```text
repeat, at most 5 times:
    ask the model
    if it wants no tool: that's the answer, stop
    do what it asks for, and add the results to the messages
if we get here: give up, and say so
```

That's all. The interesting parts are the two things around it.

**A limit.** The model decides when it's finished, and sometimes it never is. It asks for the same thing again and again. Each round costs time, and with a paid service, money. A `for` with `range(max_steps)` always ends. A `while True` ends only when the model wants it to.

**A person's yes.** Sort your tools into two kinds:

| Kind | Example | Who decides |
|---|---|---|
| only looks | `get_savings`, `loan_cost` | the program, after checking the arguments |
| changes something | `record_payment` | a person, each time |

The question to the person must come from your *code*, with the checked arguments: "record_payment: member = Halima Yusuf, amount = 500". Don't show the model's own description of what it's about to do. It may say 500 and ask for 5,000.

How does the loop ask? It gets a function, `confirm`, handed in from outside. In the terminal, `confirm` uses `input`. On a website it would show a button. In a test it says yes or no by itself. You've passed functions around since Day 53.

```python
from agent import do_call
from tools import Book, make_tools

book = Book()
arguments = '{"member": "Halima Yusuf", "amount": 500}'
print(do_call(make_tools(book), "record_payment", arguments, lambda name, checked: False))
print(book.payments)
```

```output
{'error': "The treasurer said no. Don't try again."}
[]
```

The no goes back to the model as a result, so it can tell the person that nothing was recorded.

## Predict first

```python
replies = ["tool", "tool", "answer", "tool"]
max_steps = 2
for step in range(max_steps):
    if replies[step] == "answer":
        print("done in step", step + 1)
        break
else:
    print("gave up after", max_steps)
```

<details>
<summary>What it prints</summary>

```output
gave up after 2
```

The answer would have come in the third step, but the limit was two. A `for` can have an `else`: it runs when the loop ended without `break`. In a function you don't need it. `return` leaves the loop, and the line after the loop is reached only if nothing returned.

</details>

## Steps

`tools.py` is ready-made. Read it first: the book, and three tools, one of them with `changes=True`. Your work is in `agent.py`.

1. `do_call(tools, name, arguments, confirm)`: one request from the model. Follow the order in its docstring. A person is asked only about something that can really be done, and always *before* it's done.
2. `run_agent(...)`: the loop. If you like, print each call, so you can watch it work.
3. Check your work, then run it:

   ```bash
   python course.py test 94
   python course.py run 94 agent.py
   ```

   - `Can Halima borrow 9000?` takes three steps: savings, cost, answer.
   - `Halima paid 500` asks you first. Say `no`, look at the book, then try again with `yes`.
   - `Check on Kevin` never ends by itself. The practice AI was told to keep asking. Your limit stops it after five steps.

The practice AI follows a script for these three. A real model chooses its own path. A small one often takes needless steps, or stops too early. Give an agent few tools with clear descriptions, and prefer plain code when you know the steps in advance. "Look up the savings, then work out the cost" is two function calls. It doesn't need an agent at all.

## The kata: Going in Circles

The limit stops a loop after five steps. You can notice sooner. In `kata.py`, `in_circles(calls, times)` returns `True` if the last `times` calls are all the same.

## When you're stuck

- **The payment is written although I said no**: you ran the function before you asked. The order is check, ask, run.
- **`confirm` is called for `get_savings`**: only ask when `tool.changes` is `True`.
- **It raises `TooManySteps` although the answer came**: the `raise` stands inside the loop. It belongs after it, with the same indentation as `for`.
- **The model asks the same thing forever**: did you add the tool's result to `messages`? Without it, the model sees the same conversation each time.
- **`400` and something about `tool_call_id`**: each request needs its own result message. Two requests in one reply mean two results.

## Check yourself

1. Would "Always ask before you change anything" in the instructions be enough?
2. `max_steps` was reached. Can something have been changed already?
3. Mama Atieno is asked forty times a day, and always types yes. What's wrong?

<details>
<summary>Answers</summary>

1. No. The model may forget it, or be talked out of it (tomorrow). The `if` in `do_call` can't be talked out of anything.
2. Yes. Earlier steps may have written payments she agreed to. That's why the program shows what's in the book after each job.
3. She doesn't read it any more, so the question protects nobody. Ask only where it matters, and show the few facts that count: who, and how much.

</details>

## Sources

- [OpenAI: function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Ollama: tool calling, with an agent loop](https://docs.ollama.com/capabilities/tool-calling)
- [Python tutorial: `else` on loops](https://docs.python.org/3/tutorial/controlflow.html#else-clauses-on-loops)
