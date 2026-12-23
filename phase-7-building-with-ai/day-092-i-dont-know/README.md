# Day 92: I Don't Know

## The brief

Njeri has been secretary for eleven years, and members trust her answers. Ask her why, and she says: "Because I say *I don't know* twice a week."

Yesterday's assistant never says it. Ask it about Christmas, and it finds three rules about meetings and makes something up. A wrong answer about money, said with confidence, is worse than no answer. Today the assistant learns to refuse, and your code decides when.

## What you'll use

You'll build two gates: one **before** the model, one **after** it.

**Gate 1: is anything close enough?** Search always returns three rules, even for "What is the wifi password?". Look at the scores (Day 90). If the best one is under a **minimum**, stop there. The model isn't asked, so it can't invent anything, and it costs nothing.

Which minimum? Don't guess. Collect questions the rules do answer and questions they don't, and count the mistakes each minimum makes:

```python
from careful import count_mistakes

answerable = [0.69, 0.47, 0.24]
unanswerable = [0.45, 0.19, 0.0]
for minimum in (0.1, 0.3, 0.5):
    print(minimum, count_mistakes(minimum, answerable, unanswerable))
```

```output
0.1 (0, 2)
0.3 (1, 1)
0.5 (2, 0)
```

The first count is good questions refused, the second bad questions let through. No minimum gives `(0, 0)` here. That's normal. Moving the gate trades one mistake for the other, and *you* choose which one hurts less. For a chama's money, refusing too often is the smaller harm.

These numbers belong to **one** embedding model. When you change the model, count again.

**Gate 2: is the quote really there?** Ask the model for three things as JSON (Day 86): the answer, the rule's number, and a **quote**, the exact words from the rule that prove it. Then look for the quote in the rule. That's the `in` you know from Day 8. A model that invents a rule must also invent a quote, and an invented quote isn't in the file.

**What gate 2 can't do.** The quote can be real and the answer still wrong: "Coming late costs 500 shillings", with the quote "pays a fine of 50 shillings". So always show the quote to the member, next to the answer. People notice a 50 beside a 500.

## Predict first

```python
rule = "A member who comes late pays a fine of 50 shillings."
print("fine of 50" in rule)
print("Fine of 50" in rule)
print("" in rule)
```

<details>
<summary>What it prints</summary>

```output
True
False
True
```

`in` compares letter by letter, so a capital `F` spoils it. That's why the ready-made function `tidy` makes both texts small first. And the last line is the trap of today: the **empty** text is "in" every text. Without a check, a model that sends no quote at all would pass.

</details>

## Steps

Everything goes in `careful.py`. Read `ask_model` first. It's ready-made, and it's Day 86 again: a Pydantic model, its schema in the request, and `model_validate_json` on the reply.

1. `count_mistakes(minimum, answerable, unanswerable)`: the two counts. A score equal to the minimum is let through.
2. `quote_is_there(quote, rule_text)`: compare after `tidy`. Fewer than three words prove nothing.
3. `ask(...)`: both gates. For each refusal, return `Answer(DONT_KNOW, why="...")` with the reason from the docstring. The member sees the same kind sentence each time. You see the reason.
4. Check your work, then run it:

   ```bash
   python course.py test 92
   python course.py run 92 careful.py
   ```

   It prints the table first, for the sixteen questions in `questions.json`:

   ```text
   minimum  wrongly refused  wrongly let through
       0.1                0                    4
       0.2                0                    2
       0.3                1                    2
       0.4                2                    1
       0.5                4                    0
   ```

   Then ask these, and read the reason each time:

   - `How much can I borrow?` is answered, with its quote.
   - `What is the wifi password?` stops at gate 1.
   - `Can I borrow money for a car?` passes gate 1, and the model says it doesn't know.
   - `Do we meet on Christmas?` passes gate 1, and the practice AI invents a quote. Gate 2 stops it.
   - `Who pays for a funeral?` is refused, although rule 9 answers it. That's the 1 in the table.

We chose 0.3. With 0.2, the funeral question would come through and nothing else would change in this table. So why not 0.2? With only sixteen questions, that's one question's luck. Collect more real questions, and then decide. Day 96 is about exactly this.

## The kata: A Kind No

"I don't know" is honest, but a member still has a question. In `kata.py`, `kind_no(found)` names the nearest rules, so that they can look for themselves:

`I'm not sure. These rules may help: Loans (5), Interest (6). Or ask Njeri.`

The title of a rule is its text up to the first full stop.

## When you're stuck

- **The test says the chat model was asked**: check the scores *before* you call `ask_model`, and return at once if nothing is left.
- **`AttributeError: 'NoneType' object has no attribute 'replace'`**: the quote can be `None`. Use `reply.quote or ""`.
- **`ValidationError` stops my program**: catch it around `ask_model` only (Day 33), and turn it into a refusal.
- **`KeyError` for rule 15**: the model named a rule you didn't send. Check with `in` before you look it up.
- **Every quote is refused with a real model**: small models like to shorten or "improve" quotes. Print the quote and the rule under each other. Don't loosen the check before you've seen why it fails.

## Check yourself

1. Why check the scores before asking the model, when the instructions already say "use null if the rules don't answer"?
2. The quote is really in the rule. Is the answer proved right?
3. What would happen with a minimum of 0.0?

<details>
<summary>Answers</summary>

1. Because an instruction is a request, and the model may not follow it. The `if` in your code always does what it says. It's also faster and free.
2. No. It proves the words exist. The answer can still say something else. Show both.
3. Every question gets through gate 1, even one about the wifi. Everything then depends on the model and gate 2.

</details>

## Sources

- [OpenAI: structured outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Ollama: structured outputs](https://docs.ollama.com/capabilities/structured-outputs)
- [Pydantic: models](https://docs.pydantic.dev/latest/concepts/models/)
