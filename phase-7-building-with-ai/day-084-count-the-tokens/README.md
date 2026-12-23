# Day 84: Count the Tokens

## The brief

"A model on the internet costs almost nothing," says Kevin. "A few cents." Mama Atieno puts down her pen. "A few cents for what? For one question? For all of us, every day? And if somebody's program asks all night by mistake?"

She's right to ask. A loop that never ends (Day 9) used to cost you nothing. With a paid service it costs money until you notice. Today your program works out the price **before** it sends, and stops by itself at a limit.

## What you'll use

**Tokens.** A model doesn't read letters or words. It reads **tokens**: pieces of text, often a word or part of one. On Day 80 yours were whole words. For English, count about **4 characters for a token**, or 75 words for 100 tokens. That's an estimate. Kiswahili, names, numbers and code usually need more tokens for the same length, because the model saw less of them when the pieces were chosen.

**What they're for:**

- **Price.** Services ask a price for a million tokens. There are two prices: for what you send (**in**) and for what the model writes (**out**). Out is usually dearer.
- **Room.** Every model has a **context**: the most tokens it can handle at once, your messages and its answer together. If it's too much, you get an error, or part of your text is left out. Ollama's context on most laptops is about 4,000 tokens, unless you change it.

**The real numbers** come with every answer, in `usage`:

```python
from ask import connect

client, model = connect()
answer = client.chat.completions.create(model=model, messages=[{"role": "user", "content": "What is a chama?"}])
print(answer.usage.prompt_tokens, "in,", answer.usage.completion_tokens, "out")
```

```output
8 in, 20 out
```

(The practice AI estimates them. A real service counts.)

**Money smaller than a cent.** One call can cost $0.000044. Whole shillings don't work here, and neither do floats (Day 4). Python has a number type for this, `Decimal`, which calculates the way you do on paper. Make one from **text**:

```python
from decimal import Decimal

print(0.1 + 0.2)
print(Decimal("0.1") + Decimal("0.2"))
print(Decimal("0.50") * 1200 / 1_000_000)
```

```output
0.30000000000000004
0.3
0.0006
```

You can mix a `Decimal` with an `int`, but not with a `float`.

**A limit for the answer.** `max_completion_tokens=100` stops the model after 100 tokens. Without it you can't know the price beforehand, because you don't know how long it will talk. An answer that hits the limit is cut off in the middle. Tomorrow you'll handle that.

## Predict first

Prices: $0.50 for a million tokens in, $2.00 for a million out. You send 1,200 tokens and get 300 back. Which part costs more?

```python
from decimal import Decimal

from cost import cost

print(cost(1200, 0, Decimal("0.50"), Decimal("2.00")))
print(cost(0, 300, Decimal("0.50"), Decimal("2.00")))
```

<details>
<summary>What it prints</summary>

```output
0.0006
0.0006
```

The same. You sent four times as many tokens, at a quarter of the price. Together that's $0.0012, so about 800 such calls for a dollar.

</details>

## Steps

All in `cost.py`. The prices in it are **made up**. Prices change, so they're never written inside a function: they're passed in.

1. `estimate_tokens(messages)`: one token for every 4 characters, rounded **up**, and 4 more for each message.
2. `fits(messages, max_answer, context)`: is there room for the messages and the answer together?
3. `cost(tokens_in, tokens_out, price_in, price_out)`: the exact price, as a `Decimal`.
4. `Budget.ask(...)`: before sending, work out what the call could cost at most. If that and `spent` are more than the limit together, raise `OverBudget` and **send nothing**. Otherwise send it with `max_completion_tokens`, and add the real cost from `usage` to `spent`. If `usage` is `None`, add the highest cost.
5. Check your work. Then run it with a limit in dollars, first a large one, then a small one:

   ```bash
   python course.py test 84
   python course.py run 84 cost.py 0.001
   python course.py run 84 cost.py 0.0003
   ```

The second time, the third question isn't sent.

Your limit is a good lock, not a perfect one, because the tokens in are an estimate. So keep some room, and also set a limit on the service's own website. If you pay beforehand and automatic top-up is off, the damage has an end. With Ollama no money is spent, but the limit on tokens still matters: long texts are slow, and they may not fit.

## The kata: What Does a Chat Cost?

On Day 82 you saw that every question sends the whole conversation again. In `kata.py`, `tokens_sent(rounds, question, answer)` returns how many tokens you send **in total** if nothing is trimmed. For 3 rounds with questions of 20 tokens and answers of 80:

```text
round 1:  20                          = 20
round 2:  20 + 80 + 20                = 120
round 3:  20 + 80 + 20 + 80 + 20      = 220
                                total = 360
```

Then try 10 rounds and 20 rounds. Twice as many rounds isn't twice the price.

## When you're stuck

- **`TypeError: unsupported operand type(s) for *: 'decimal.Decimal' and 'float'`**: a price or a number is a float. Write `Decimal("0.50")`, and `1_000_000`, not `1e6`.
- **A price turns into `0.1000000000000000055511...`**: you wrote `Decimal(0.1)`. The float was already inexact. Put quotes around it.
- **A text of 5 characters gives 1 token**: `5 // 4` rounds down. Add 3 first.
- **The test says a request was sent**: check the budget before `create`, not after.
- **A thinking model gives an empty answer**: its notes to itself count towards `max_completion_tokens` too. They used up all the room. Allow more, or turn thinking off (Day 81).

## Check yourself

1. Why does the budget use `max_answer` before the call, and `usage` after it?
2. Your text is 6,000 characters of English. Does it fit in 4,000 tokens, with 500 for the answer?
3. The model writes: "This answer cost $0.02." Do you use that number?

<details>
<summary>Answers</summary>

1. Before, nobody knows how long the answer will be, so you count the worst. Afterwards you know what it really was.
2. Yes, probably. 6,000 / 4 is 1,500 tokens, plus 500 is 2,000. That's far enough from 4,000 to trust an estimate.
3. No. It's a guess in the form of a sentence. Sums are done in Python, with the numbers from `usage`.

</details>

## Sources

- [OpenAI: what are tokens and how to count them?](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- [Google: tokens in Gemini](https://ai.google.dev/gemini-api/docs/tokens)
- [Ollama: context length](https://docs.ollama.com/context-length)
- [Python documentation: `decimal`](https://docs.python.org/3/library/decimal.html)
