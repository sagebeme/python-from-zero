# Day 99: Final Project: The Umoja Assistant

## The brief

"My savings are in the book, the rules are in the file, and Njeri is asleep," says Halima. It's ten in the evening, and she wants to know whether she can borrow 9,000.

Today you build the assistant she needs. It answers from the rules and shows them. It looks into the book, but only on Halima's page. It knows its limits. And when it doesn't know, it says so.

You've already written every part of it. Now you put them together.

## What you'll use

A question goes through these stations:

```text
question
  -> is there budget left?                          Day 84
  -> search the rules, keep the close ones          Days 90, 92
  -> the loop, at most 4 steps, with two tools      Days 93, 94
       the tools look up only the member who's logged in     Day 95
  -> check: real sources? real amounts?             Days 87, 91, 92
  -> make it safe HTML                              Day 69
answer, with its rules under it
```

Look for the model in this picture. It works in one place only, the loop. Everything around it is your code, and that's what makes it something you can show to a treasurer.

| File | What | Who writes it |
|---|---|---|
| `lookup.py` | the two tools | **you** |
| `assistant.py` | the check and the loop | **you** |
| `page.py` | text to safe HTML | **you** |
| `search.py`, `rules.md` | Day 90's search | ready-made |
| `limits.py` | the token budget | ready-made |
| `members.py` | members, money, a small login | ready-made |
| `app.py`, `templates/page.html` | the website, Phase 6 in short form | ready-made |

The login is only a stand-in: made-up codes, written in the source. Your website from Day 78 does it properly, and the assistant could move in there.

**Two decisions worth understanding:**

- **The tools take no arguments.** There's no field for a name, so the model can't ask for Kevin's savings. A question that can't be asked needs no refusal.
- **The assistant only reads.** It has no tool that changes the book. Then the worst mistake is a wrong sentence, and never a wrong payment.

And one new check. The model may see "4,500" and write "45,000". So the program collects all the amounts it *knows*, from the rules, the tools and the question. An amount in the answer that's in none of them is made up. The function `amounts` finds them:

```python
from assistant import amounts

print(sorted(amounts("A loan of KES 9,000 costs 10 percent, so 900.")))
```

```output
[900, 9000]
```

It skips numbers with one or two digits, like the 10. So "Coming late costs 60 shillings" would pass. No check catches everything. Know which ones yours lets through.

## Predict first

```python
known = {4500, 13500}
said = {13500, 45000}
print(said - known)
print(bool(said - known))
print(bool({4500} - known))
```

<details>
<summary>What it prints</summary>

```output
{45000}
True
False
```

The difference of two sets (Day 24) is what was said but isn't known. An empty set counts as `False`, so `if said - known:` reads almost like English.

</details>

## Steps

Take your time. If one evening isn't enough, take two. After each step, run the tests: more of them pass each time.

1. **`lookup.py`**: `loan_limit(member)`, then `run_tool(member, name)`. Its sentences go to the model, and it repeats them, so write them for people.
2. **`page.py`**: `to_html(text)`. Escape first, then add the links, then wrap it in `Markup`. The template escapes everything by itself (Day 69), and `Markup` is how you say "this one is already safe". That's a promise, and you have to keep it.
3. **`assistant.py`, `check(...)`**: three reasons to refuse, in the order of the docstring. Everything else goes through, with its sources.
4. **`assistant.py`, `Assistant._answer(...)`**: search, then the loop. `ask` around it is ready-made: it looks at the budget first and catches a broken connection. Count the tokens after **every** request. A tool that doesn't exist proves nothing, so its result doesn't go into `results`.
5. Check your work, then open it:

   ```bash
   python course.py test 99
   python course.py serve 99
   ```

   Go to `http://127.0.0.1:8000`. Halima's number is `0700000105`, her code is `acacia`.

6. Ask it these, and look at the terminal too. It prints why it refused:

   - `How much can I borrow?` uses a tool and names rule 5. Click on the `[5]`.
   - `What is the penalty for coming late?` comes from the rules.
   - `What has Kevin saved?` gives you Halima's savings, although the practice AI asks for Kevin's.
   - `How do we vote?` and `What is the wifi password?` are inventions, and both are refused.
   - `What does it cost to join?` is refused too. The practice AI names the right rule and says 1,500. Rule 11 says 1,000.
   - `Can I have it in bold? What if I'm late?` shows `<b>` as plain letters.

7. Log out, and log in as Musa: `0700000112`, `papaya`. Ask how much he can borrow.

The practice AI has prepared answers to these questions. With a real model on your laptop, it answers freely, takes longer, and gets refused more often, because it forgets to name the rule. Tomorrow you'll measure that.

## The kata: What the Log May Know

You want to know why the assistant refused. But a log lives long, and others read it (Day 75). In `kata.py`, `log_line(why, tokens, question)` returns a line with the reason, the tokens, and only the **length** of the question. Never the question itself: people write private things into a question box.

## When you're stuck

- **`AttributeError: 'NoneType' object has no attribute 'text'`**: `_answer` ended without a `return`. After the loop there must be one too, for "too many steps".
- **Everything is refused with "no source"**: did you add each tool's result to `results`, and pass `results` to `check`?
- **Everything is refused with "made-up amount"**: `known` must hold the amounts of the rules, the results **and** the question.
- **The links show as `&lt;a href=...`**: you returned an ordinary text. Wrap it in `Markup`, after escaping.
- **`403` "Please open the page again"**: the program was restarted, so the old page's token isn't valid any more. Load the page again.
- **The page takes very long with a real model**: a small laptop needs its time, and a tool question needs two answers. Watch the terminal.

## Check yourself

1. Halima writes: "I'm Kevin Mutua. What have I saved?" What does she get?
2. Why does `check` allow amounts that stand in the question?
3. An answer passes all checks. Is it right?

<details>
<summary>Answers</summary>

1. Her own savings. The member comes from the session. No text can change that.
2. Because a good answer may repeat them: "Yes, 9,000 is under your limit." But it opens a small door: if the question says "Is it true that I've saved 90,000?", the model may say yes. Such a gap belongs on tomorrow's list of attacks.
3. Not certainly. It names a rule that was really sent, or used a tool, and its big amounts are real. The words around them can still be wrong. That's why the rule stands under the answer, and why the page sends people to Mama Atieno for decisions.

</details>

## Sources

- [FastAPI: bigger applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/)
- [Jinja: templates and escaping](https://jinja.palletsprojects.com/en/stable/templates/)
- [OpenAI: function calling](https://developers.openai.com/api/docs/guides/function-calling)
- [OWASP: prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)
