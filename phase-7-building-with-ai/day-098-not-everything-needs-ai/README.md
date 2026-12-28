# Day 98: Not Everything Needs AI

## The brief

Njeri is excited. The assistant answers questions, so why stop there? She has a list: write the reminders, add up the contributions, decide who gets a loan. "And I'll paste in the members' list, with the phone numbers, so it knows everybody."

Mama Atieno puts her hand on the book. "Those numbers were given to *me*." Today you decide what goes to a model, what stays at home, and what a model shouldn't do at all.

## What you'll use

**Ask first: does this need AI?** Adding up contributions has one right answer, and Python gives it every time, for free. A model gives it most of the time. Use a model for what plain code can't do: understanding a sentence, writing a friendly one.

**What the law says.** Kenya has the **Data Protection Act, 2019**. These are facts from its text, not legal advice:

- **Personal data** is any information about a person who is identified or can be identified (section 2). A name with a phone number is personal data. So is "the tailor who borrowed 9,000 in May".
- Use only what's needed for the purpose, and keep it no longer than needed (section 25).
- People have a right to know what their data is used for, to see it, and to have wrong data corrected (section 26).
- Sending it out of Kenya has conditions of its own (sections 25 and 48). Many AI services run in other countries.
- A person has the right not to be subject to a decision made **only** by a machine, if it affects them strongly. There are exceptions, such as consent (section 35).

The Office of the Data Protection Commissioner answers questions about what applies to a group like Umoja. Other countries have similar laws.

**Hide before you send.** If a hosted model needs the *sentence* but not the *person*, replace names and numbers with labels, and keep the list of labels at home:

```python
from private import hide

text, labels = hide("Kevin (0700000104) pays Njeri.", ["Kevin Mutua", "Njeri Kamau"])
print(text)
print(labels)
```

```output
[PERSON-1] ([PHONE-1]) pays [PERSON-2].
{'[PERSON-1]': 'Kevin Mutua', '[PERSON-2]': 'Njeri Kamau', '[PHONE-1]': '0700000104'}
```

The answer comes back with the labels in it, and you put the names back.

**This lowers the risk. It doesn't remove it.** Our function doesn't know nicknames, typing mistakes, or a last name on its own. It can't hide last names carelessly either: Achieng's is Were, and "we were late" isn't about her. And a story can point to one person without any name. The law still counts such a text as personal data, because you hold the list. The safest data is the data you don't send. The next safest stays on your own computer (Ollama).

**Fair to whom?** A model has read far more English than Kiswahili, and almost no Dholuo. Then it understands some members better than others, and the total hides it: 80% right overall can be 95% for one group and 50% for the other. Measure each group on its own.

## Predict first

```python
labels = {"PERSON-1": "Halima", "PERSON-10": "Zawadi"}
text = "Thank you, PERSON-10."
for label, name in labels.items():
    text = text.replace(label, name)
print(text)
```

<details>
<summary>What it prints</summary>

```output
Thank you, Halima0.
```

`PERSON-1` is the beginning of `PERSON-10`. That's why our labels end with a bracket: `[PERSON-1]` isn't inside `[PERSON-10]`.

</details>

## Steps

All of it goes in `private.py`. The pattern `PHONE` is ready-made.

1. `hide(text, members)`: names first, then phone numbers. `re.subn` works like `re.sub` and also tells you how many it replaced. `\b` marks the edge of a word, so that "Kevinson" stays. `re.escape` makes a name safe inside a pattern.
2. `put_back(text, labels)`.
3. `ask_privately(client, model, text, members)`: hide, send, put back.
4. `advice(task)`: the checklist. The order matters, because the first answer that fits decides.
5. Check your work, then run it:

   ```bash
   python course.py test 98
   python course.py run 98 private.py
   ```

   The first line shows what leaves the computer. The practice AI knows only this one note. A real model sometimes loses a label or changes it to `Person 1`. Then the name doesn't come back, and you see it. That's annoying, but it's safe.

6. Put Njeri's three wishes through your checklist, on paper. Adding up: plain code. Who gets a loan: a person decides. The reminders: hide first, or use a model at home.

## The kata: The Same for Everybody

In `kata.py`, `right_by_group(marks)` takes the marks of an eval, each with a group, and returns the share of right answers for each group. Try it with your own questions from Day 96 in two languages.

## Check your coding helper

A tool that helps you write code is an AI service too. So ask today's question about it: does this need AI, and what may it see? You could write the next change yourself. Asking is fine, as long as you check what comes back. ([Learning with AI tools](../../WORKING-WITH-AI.md) has more on this.)

**The wish.** `hide` should also hide ID numbers. In Mama Atieno's book, an ID number has 7 or 8 digits and always comes right after `ID` and a space. `ID 00000105` becomes `ID [ID-1]`. Nothing else changes.

1. **Keep a copy.** Finish the steps above first. Then copy `private.py` to `private_before.py`, in the same folder.
2. **Write one test that fails.** Make a new file in `starter/`, `test_ids.py`:

   ```python
   import pytest
   from private import hide


   def test_an_id_number_gets_a_label():
       text, labels = hide("Halima, ID 00000105, wants a loan.", ["Halima Yusuf"])
       assert text == "[PERSON-1], ID [ID-1], wants a loan."
       assert labels == {"[PERSON-1]": "Halima Yusuf", "[ID-1]": "00000105"}


   if __name__ == "__main__":
       raise SystemExit(pytest.main([__file__, "-q"]))
   ```

   Run it with `python course.py run 98 test_ids.py`. It fails, because nobody has done the work yet.
3. **Ask a chat app.** A free one is enough. Paste the wish, the `PHONE` line and the function `hide`. Leave out `MEMBERS`: here the names are made up, but in a real program that line would be real people. Don't paste keys or your `.env`. End with "Change nothing else."

   **No chat app?** Use the answer in `chat_answer.py`. It's a made-up example, not a real AI tool's answer, and it has **three mistakes put in on purpose**. It comes with this message: "I've added ID numbers. They're found by the new pattern `ID` and get labels the same way as phone numbers. Everything else works as before." (The practice AI can't help here. It only knows prepared answers.)
4. **Put it into `private.py`**, in place of the old `PHONE` and `hide`. Then answer four questions:
   - **Do the old tests pass?** `python course.py test 98`
   - **Does it hide what it says?** Run `test_ids.py`. Then read the wish again, word by word. What does it promise that your one test doesn't try?
   - **Does it hide too much?** Try a text with other long numbers in it, such as an amount or a date.
   - **Did it change something else?** Put `private.py` and `private_before.py` side by side, and compare them line by line.
5. **Write a test for each mistake you find**, and mend it. If you can't explain a line, don't keep it. Copying `private_before.py` back is always allowed.

<details>
<summary>The three mistakes in chat_answer.py</summary>

All the old tests pass, and so does the new one. Three things are still wrong:

```python
import chat_answer
import private

print(chat_answer.hide("Kevin has ID 0000104.", [])[0])
print(chat_answer.hide("Paid on 09012027.", [])[0])
print(chat_answer.hide("Call 0700-000-104.", [])[0])
print(private.hide("Call 0700-000-104.", [])[0])
```

```output
Kevin has ID 0000104.
Paid on [ID-1].
Call 0700-000-104.
Call [PHONE-1].
```

1. **It hides too little.** The wish says 7 or 8 digits. `\d{8}` finds only 8, so Kevin's number leaves the computer.
2. **It hides too much.** It never looks for the word `ID`. A date written as 8 digits becomes an ID number.
3. **It changed something else.** In `PHONE`, `[ -]?` became ` ?`. Phone numbers with hyphens were hidden before (the last line is our `private.py`), and now they aren't. The message said that everything else works as before.

To mend it, put the old `PHONE` line back, and use this for `ID`. The brackets mean that `findall` gives you only the digits:

```python
import re

ID = re.compile(r"\bID (\d{7,8})\b")
print(ID.findall("ID 0000104 and ID 00000105, paid on 09012027"))
```

```output
['0000104', '00000105']
```

A real answer has other mistakes, or none. The four questions stay the same.

</details>

## When you're stuck

- **`[PERSON-1] Yusuf`**: you replaced the first name before the full name. In a pattern with `|`, put the longer one first.
- **"were" became a person**: you're hiding last names too. Hide only the full name and the first name.
- **The labels have gaps, like 1 and 3**: count only the members you really found.
- **The same number got two labels**: `findall` returns it twice. Skip the ones you already have.
- **A test says a name left the computer**: you sent `text` instead of the hidden one.

## Check yourself

1. You replaced all names with labels. Is the text anonymous now?
2. A model at home runs without the internet. May you now put anything into it?
3. Why shouldn't the model decide who gets a loan, when rule 5 is so clear?

<details>
<summary>Answers</summary>

1. No. You can turn it back, and the story itself can give a person away. The law calls this pseudonymisation, and the data is still personal.
2. It's much safer. But the other questions stay: do you need the data, did the members agree to this use, and who else can open the computer?
3. If the rule is clear, plain code can apply it, the same way for everyone. Where it isn't clear, a member deserves a person who listens and can explain the decision.

</details>

## Sources

- [Kenya Law: the Data Protection Act, 2019](https://new.kenyalaw.org/akn/ke/act/2019/24)
- [The Act as a PDF, from the ICNL library](https://www.icnl.org/wp-content/uploads/Kenya-Data-Protection-Act-No.-24-of-2019.pdf)
- [Data Safi](https://sagebeme.github.io/data-safi-site/): free lessons on using AI without giving away people's details, by the author of this course
- [Python documentation: `re.subn`](https://docs.python.org/3/library/re.html#re.subn)
