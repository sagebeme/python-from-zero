# Day 86: Data, Not Chat

## The brief

Halima writes: "It's Halima. Can I borrow 9,000 for a sewing machine? I'll pay back in two months." Mama Atieno needs four things for her book: who, how much, for how long, and what for. A chat answer like "Halima would like to borrow some money!" is friendly, and no use to a program.

On Day 83 you got one word back. Today you get a whole form, filled in, that your Python can calculate with. And when the form is filled in badly, your program sends it back, **once**.

## What you'll use

**A form for the answer.** On Day 68 you described what a web form must look like with a Pydantic model. The same class works here:

```python
from pydantic import BaseModel


class LoanRequest(BaseModel):
    member: str | None
    amount: int | None


request = LoanRequest.model_validate_json('{"member": "Halima", "amount": 9000}')
print(request.amount * 2)
```

```output
18000
```

`model_validate_json` reads the JSON text and checks it in one step. If something is wrong, it raises a `ValidationError`.

**JSON Schema** is a standard way to describe the shape of JSON, itself written as JSON. Pydantic makes it from your class with `LoanRequest.model_json_schema()`. You send it along with the setting `response_format`, and that's called **structured output**.

**What a service does with it differs.** Some force the model to keep to the schema. Others only pass it on as advice, and small models may ignore it. The practice AI ignores it completely. So the rule is: **always check the answer yourself**, whoever made it. Ollama's documentation also suggests putting the schema in the instructions, and `instructions()` does that for you.

**One repair.** The complaints from Pydantic are clear enough for a model to use. So you send three things back: its own bad answer, what's wrong with it, and "send the corrected JSON". Often that's enough. If it isn't, stop. A third try rarely does better, it costs money, and a person can read the message in five seconds.

**Leave a way to say "it doesn't say".** Kevin forgets to mention the months. If the form demands a number, the model will write one, and it will look like all the others. That's why every field can be `None` (`null` in JSON). A form without room for "I don't know" teaches the model to invent.

## Predict first

A form can be perfect and still wrong. What does this print?

```python
from loan_request import LoanRequest

# The message was: "It's Halima. Can I borrow 9,000?"
answer = '{"member": "Kevin", "amount": 90000, "months": null, "purpose": null}'
print(LoanRequest.model_validate_json(answer).amount)
```

<details>
<summary>What it prints</summary>

```output
90000
```

No error. It's the right shape: a text, a number, two nulls. Pydantic checks the form, not the truth. The wrong name and the extra zero go straight through. Tomorrow you'll catch those.

</details>

## Steps

All in `loan_request.py`. The class and the instructions are ready.

1. `response_format(form)`: return this dictionary, made for the class `form`. A class knows its own name, `form.__name__`:

   ```text
   {"type": "json_schema",
    "json_schema": {"name": the class's name, "strict": True, "schema": the class's JSON schema}}
   ```

2. `complaints(error)`: one line for each problem, `field: message`. `error.errors()` is a list of dictionaries. `"loc"` is a tuple that says where, `"msg"` says what. If `loc` is empty, the whole answer wasn't JSON: write `answer`.
3. `extract(client, model, message)`: ask, check, and return the `LoanRequest`. If it's wrong, add the model's answer (as `assistant`) and your complaints (as `user`) to the messages, and ask once more. Still wrong? Raise `NoGoodAnswer`.
4. Check your work, then try it:

   ```bash
   python course.py test 86
   python course.py run 86 loan_request.py
   ```

The practice AI knows these. The second one goes wrong the first time and is repaired, without you seeing it:

```text
It's Halima. Can I borrow 9,000 for a sewing machine? I'll pay back in two months.
Kevin here, I need three thousand for a phone
Musa wants a loan
```

Anything else gets an answer that isn't JSON, twice, and goes to a person. **Not tested:** how often a real small model needs the repair. Count it, if you have one.

## The kata: Wrapped in Backticks

Many models put a line of three backticks, or three backticks and `json`, before the JSON, and three backticks after it. In `kata.py`, `read_absence(answer)` takes those off, checks the rest with the `Absence` class, and returns the result, or `None` if it isn't valid. `Absence` has a real date in it: Pydantic turns `"2027-01-09"` into a `date`.

## When you're stuck

- **`Invalid JSON: ...`**: the model wrote a sentence, or the backticks from the kata. Print the raw text to see it.
- **`Field required`** for something that can be `None`: "can be null" isn't "can be missing". The model has to write `"months": null`. That's on purpose, because then you know that it looked.
- **The repair makes the same mistake again**: did you send its bad answer back too? Without it, "that has mistakes" is about nothing.
- **`IndexError: tuple index out of range`** in `complaints`: `loc` is empty when the whole text isn't JSON.
- **An error 400 about the schema** from a hosted service: some accept only a part of JSON Schema. The message names the part. Take it out of the class and check it in Python.

## Check yourself

1. The service promises to keep to your schema. Why do you still check?
2. A member asks for six months, and the rules allow three. Should the class say `le=3` for `months`?
3. Why at most one repair?

<details>
<summary>Answers</summary>

1. The next service may not promise it, an answer can be cut off in the middle (Day 85), and the check costs one line.
2. No. The message says six, and six is what the form should say. With `le=3` you push the model to write 3, and nobody hears about the six. First read what's there. Then apply the rules, in Python.
3. A model that got it wrong twice will probably go on that way. Without a limit you'd have a loop that costs money and may never end.

</details>

## Sources

- [Ollama: structured outputs](https://docs.ollama.com/capabilities/structured-outputs)
- [OpenAI: structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Pydantic: JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/)
