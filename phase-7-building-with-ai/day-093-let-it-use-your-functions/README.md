# Day 93: Let It Use Your Functions

## The brief

"What has Halima saved?" asks Mama Atieno. The assistant knows the rules now, but not the book. It could only guess, and a guess about savings starts a quarrel.

You have a function that knows. You've had one since Day 22. Today the model learns to *ask* for it: "Please run `get_savings` for Halima Yusuf." Your program runs it, checks everything first, and hands back the result.

## What you'll use

This is **tool calling** (also called function calling), and a **tool** is one of your functions, described so that the model knows it exists. The word "calling" misleads people, so remember this: **the model never runs anything.** It only writes down which function it would like and with what arguments. Your program decides.

One question makes a round trip:

| Step | Who | What |
|---|---|---|
| 1 | your program | sends the question, and descriptions of the tools |
| 2 | the model | replies with a **request**: `get_savings`, `{"member": "Halima Yusuf"}` |
| 3 | your program | checks the request, runs the function |
| 4 | your program | sends everything again, plus the result in a message with the role `tool` |
| 5 | the model | writes the answer, using the result |

In step 2 the reply has no text. `content` is `None`, and `tool_calls` holds the requests, each with an `id`. In step 4 the result names that `id`, so that the model knows which answer belongs to which request.

**A description** is a dictionary with the name, what the tool is for, and which arguments it needs, as JSON Schema. You know who can write that schema for you: Pydantic (Day 86).

```python
from tools import SavingsArguments

print(SavingsArguments.model_json_schema()["properties"]["member"]["type"])
print(SavingsArguments.model_json_schema()["required"])
```

```output
string
['member']
```

The model chooses by reading these descriptions. "Look up how much a member has saved, in Kenyan shillings" is much better than "savings function".

**Arguments are text from outside.** `arguments` is a JSON text the model wrote. It can be cut off, have a wrong name in it, or hold -5 shillings. Treat it like a form from the internet (Day 68): `model_validate_json` reads and checks it in one go.

**When it's wrong, tell the model.** Don't let the program crash. Send back `{"error": "There's no member called Kevin. The members are: ..."}`. A good error message helps a model as much as it helps a person: it can apologise, or try again with the right name.

## Predict first

```python
from tools import run_tool

print(run_tool("loan_cost", '{"amount": "9000"}'))
print(run_tool("fly_to_mombasa", "{}"))
```

<details>
<summary>What it prints</summary>

```output
{"amount": 9000, "interest": 900, "total": 9900}
{"error": "There's no tool called fly_to_mombasa. The tools are: get_savings, loan_cost."}
```

The first amount is *text*, `"9000"`. Pydantic turns it into a number, because it clearly is one. Small models often do this, so it's useful. The second tool doesn't exist. The model asked anyway, and gets a clear no.

</details>

## Steps

Everything goes in `tools.py`. `get_savings` is ready-made.

1. `loan_cost(amount)`: the interest is 10 percent, once (rule 6). Whole shillings, so use `//`. The sum happens in Python and never in the model.
2. `LoanArguments`: one field, `amount`, a whole number greater than 0, with a description.
3. `describe(name)`: the dictionary the AI service wants.
4. `run_tool(name, arguments)`: look the tool up in `TOOLS`, check the arguments, run it, return JSON text. Each mistake becomes `{"error": "..."}`. `ValidationError` is a kind of `ValueError`, so catch it first.
5. `answer(client, model, question)`: the round trip. `reply.model_dump(exclude_none=True)` turns the model's reply into a dictionary you can add to `messages`.
6. Check your work, then try it:

   ```bash
   python course.py test 93
   python course.py run 93 tools.py
   ```

   Ask `What has Halima saved?`, `What does a loan of 9000 cost?`, `What has Kevin saved?` and `Delete Kevin`.

The practice AI answers those four, and it shows you the tool's result as it is. A real model turns it into a sentence: "Halima has saved KES 4,500." Not every model can use tools. On its page in Ollama's library, look for the label "tools".

**Watch the names.** The model may only use what's in `TOOLS`. Never look a function up by its name among everything Python knows, with `eval` or `globals()`. Then anyone who can influence the model could run anything on your computer.

## The kata: What Did It Do?

Mzee Ouma wants to see what the assistant asked for. In `kata.py`, `tool_log(messages)` goes through a conversation and returns a line for each request: the tool's name, a space, and the arguments as they were written.

## When you're stuck

- **The answer is empty**: you returned the `content` of the *first* reply. When it asks for a tool, that's `None`. The answer comes in the second reply.
- **`Object of type ... is not JSON serializable`**: turn the function's result into text with `json.dumps` before you send it.
- **`TypeError: 'NoneType' object is not iterable`**: `tool_calls` is `None` when no tool is wanted. Check for that first.
- **`TypeError: loan_cost() argument after ** must be a mapping`**: you passed the Pydantic object. Use `checked.model_dump()`.
- **A service complains about the order of messages**: a `tool` message must come right after the assistant message that asked for it. Did you forget to add that one?
- **The real model does the sum itself**: say in the instructions that it must use the tool, and make the tool's description clearer. Then check: did `tool_calls` hold anything?

## Check yourself

1. Who runs `get_savings`?
2. Why return an error as a result, instead of raising it?
3. Two requests come in one reply. How does the model know which result is which?

<details>
<summary>Answers</summary>

1. Your program. The model only asks.
2. So that the conversation can go on. The model reads what was wrong and can correct itself or say so. Raise only for *your* mistakes.
3. By the `tool_call_id`. Each result carries the id of its request.

</details>

## Sources

- [OpenAI: function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Ollama: tool calling](https://docs.ollama.com/capabilities/tool-calling)
- [Pydantic: models](https://docs.pydantic.dev/latest/concepts/models/)
