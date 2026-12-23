# Day 87: Confident and Wrong

## The brief

Kevin forwarded his M-Pesa message, with a few words of his own around it. The AI filled in the form perfectly: right code, right name, amount 24,400. Njeri nearly wrote it in the book. Kevin had paid 1,000. The 24,400 was the *balance* of the group's account, a few words further on.

The form was valid (Day 86). The number was even in the message. It was still wrong, and nothing in the answer sounded unsure. Today your program stops believing. Every answer has to be **proven** from the message, by plain Python, before it counts as money.

## What you'll use

A model that states something false as if it were true is said to **hallucinate**. You know why it happens since Day 80: it writes what usually comes next. It isn't lying, and asking "are you sure?" doesn't help much, because the answer to that is a guess too.

What helps is a check that doesn't need AI. Here the message itself is the proof:

| The model says | Your code asks |
|---|---|
| the code is TLC8N3RW5D | does that exact word stand in the message? |
| the amount is 24400 | is it one of the amounts that were **paid** in the message? |
| the sender is KEVIN MUTUA | does that name stand in the message? |

Look at the second one. "Is the number somewhere in the text?" would let the balance through. A check is worth as much as the question it asks. So `amounts_in` first removes the part with the balance, and then finds the amounts with a pattern (Day 41):

```python
from payments import amounts_in

print(amounts_in("You have received Ksh1,000.00 from KEVIN MUTUA. New M-PESA balance is Ksh24,400.00."))
print(amounts_in("Baraka paid Ksh500, and KES 1,500 for his brother"))
```

```output
[1000]
[500, 1500]
```

**Never let the model do the sums.** A language model writes numbers the way it writes words: what looks right. Python adds up. The same goes for counting, comparing dates, and working out interest. The model reads messy text, and that's all it does here.

**When the proof fails,** don't repair and don't guess. Give the message to a person, with the reason.

**Do you need AI for this at all?** For a clean M-Pesa message: no. It always has the same form, and your pattern from Day 41 reads it faster, for nothing, and without mistakes. AI earns its place with messages like "Baraka paid, code TLC2B9VT7H, Ksh500 on Saturday", which everybody writes differently.

**Private data.** Real messages hold names and phone numbers. The ones in `messages.txt` are made up. Never send real ones to a service on the internet. Tomorrow you'll take the phone numbers out before anything is sent.

## Predict first

```python
from payments import Payment, problems

text = "Njeri here. Baraka paid, code TLC2B9VT7H, Ksh500 on Saturday"
print(problems(Payment(code="TLC2B9VT7H", amount=500, sender="Baraka"), text))
print(problems(Payment(code="TLC2B9VT7H", amount=5000, sender="baraka"), text))
```

<details>
<summary>What it prints</summary>

```output
[]
["5000 isn't an amount that was paid in the message"]
```

An empty list means that nothing is wrong. In the second, "500" is a part of "5000", but as numbers they aren't equal. The small `b` in the name is forgiven.

</details>

## Steps

All in `payments.py`. The instructions, the `Payment` class and the call to the model are ready.

1. `amounts_in(text)`: return the paid amounts as a list of whole numbers. Leave out the balance, and any amount with cents that aren't `00`.
2. `problems(payment, text)`: return a list with a line for each thing that isn't proven. The code must be a **whole word** of the text. `None` is never proven.
3. In `read_payment`, replace the last line. If the answer has the wrong shape, raise `NotProven`. If `problems` finds anything, raise `NotProven` with the reasons. Otherwise return the payment.
4. `total(payments)`: add up the amounts. The same code twice is the same payment, sent to you twice. It counts once.
5. Check your work, then run it on the five messages:

   ```bash
   python course.py test 87
   python course.py run 87 payments.py
   ```

You should get this. We prepared two of the practice AI's answers to be wrong, so that you can see them being caught:

```text
1. TLC4K7QX2M: KES 500 from HALIMA YUSUF
2. For a person: 24400 isn't an amount that was paid in the message
3. TLC2B9VT7H: KES 500 from Baraka
4. TLC4K7QX2M: KES 500 from HALIMA YUSUF
5. For a person: the code TLC5M1SA0K isn't in the message; 500 isn't an amount that was paid in the message
Total, each code once: KES 1,000
```

In the fifth, there was no code in the message. The model made one up, and it looks exactly like a real one. **Not tested:** which mistakes a real model makes with these five. Try it if you have one.

**What this still doesn't prove:** that the money arrived. Anybody can type a message with a code in it. For that you compare with the group's own statement (Day 42).

## The kata: Numbers from Nowhere

You ask an AI to write a friendly summary for the group: "12 members paid KES 6,000 in December." You know the facts, because Python counted them. In `kata.py`, `strange_numbers(summary, facts)` returns every number in the text that isn't one of your facts. If the list isn't empty, you don't send the summary.

`strange_numbers("12 members paid KES 6,500", {12, 6000})` returns `[6500]`.

## When you're stuck

- **`ValueError: invalid literal for int() with base 10: '1,000'`**: take the comma out first.
- **`findall` gives pairs instead of texts**: your pattern has two groups `( )`, so every match is a tuple. Unpack it, or write `(?: )` for a group you don't want back.
- **The code "TLC4" is accepted**: `"TLC4" in text` is also true for a *part* of a word. Compare with the list of whole words.
- **`AttributeError: 'NoneType' object has no attribute 'lower'`**: the model wrote `null` for the sender. Check for `None` first.
- **The total is 1,500**: the same code came twice, and you counted it twice. Think of a dictionary with the code as its key.

## Check yourself

1. The code, the amount and the name are all really in the message. Can the answer still be wrong?
2. Couldn't you ask a second model whether the first one is right?
3. What should happen to a message that fails the check?

<details>
<summary>Answers</summary>

1. Yes. If a message has two payments in it, the model could take the amount of one and the name of the other. Each check makes mistakes rarer, not impossible. For large sums, a person looks too.
2. You can, and it finds some mistakes. But the second one guesses too, and may make the same mistake. A check in plain code gives the same answer every time, and you can test it.
3. A person reads it, with the reason beside it. It must never disappear quietly, and never be counted quietly.

</details>

## Sources

- [OpenAI: structured outputs (see "Handling mistakes")](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Google: Gemini's terms (what it says about personal data)](https://ai.google.dev/gemini-api/terms)
- [Python documentation: regular expressions](https://docs.python.org/3/library/re.html)
