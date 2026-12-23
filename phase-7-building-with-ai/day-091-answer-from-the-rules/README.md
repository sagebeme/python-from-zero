# Day 91: Answer from the Rules

## The brief

Halima asked an AI on her phone: "How much can I borrow from my chama?" It answered at once, politely and in detail: up to **ten** times her savings. It had never seen Umoja's rules. It gave her what sounds likely for a savings group somewhere in the world.

Your assistant should do what Njeri does. She opens the rules, finds the right one, answers from it, and puts her finger on the line: "Here. Rule 5."

## What you'll use

A model knows only what was in its training texts, and what you send it now. Umoja's rules aren't in its training. So send them. The method has three steps and a long name, **retrieval-augmented generation**, or **RAG**:

1. **Retrieve**: search for the pieces that fit the question (Day 90).
2. **Augment**: put them into the message, next to the question.
3. **Generate**: let the model write the answer from them.

You don't train anything, and you don't change the model. You write a better message.

```python
from assistant import build_messages

found = [{"number": 3, "text": "Lateness. A member who comes late pays a fine of 50 shillings."}]
print(build_messages("What if I'm late?", found)[1]["content"])
```

```output
Rules:
[3] Lateness. A member who comes late pays a fine of 50 shillings.

Question: What if I'm late?
```

**Why not send all twelve rules?** Here you could. They're short. But the bylaws of a big cooperative have 80 pages. You'd pay for all of them with each question (Day 84), and a small model gets lost in long texts. Sending the best three works for both.

**The source is the point.** We ask the model to write the rule's number after each fact, like `[5]`. Then your *program* shows the text of rule 5, from the file. The member reads the real rule and not only the model's version of it. Anyone can check the answer in five seconds.

But the number is written by the model, and a model can write any number. So the program checks it: a source counts only if you sent that rule. This is Day 87's habit: **never believe it, check it in code**.

`temperature=0` asks for the most likely words each time (Day 80). For answers about rules, you don't want surprises. It makes the answers steadier. It doesn't make them right.

## Predict first

```python
import re

text = "Up to three times your savings [5]. That's 3 times, see [5] and [12]."
print(re.findall(r"\[(\d+)\]", text))
```

<details>
<summary>What it prints</summary>

```output
['5', '5', '12']
```

The backslashes make `[` and `]` ordinary characters. The round brackets say which part you want back. The 3 isn't between square brackets, so it doesn't count. You get *text*, not numbers, and `5` comes twice. Your function has to deal with both.

</details>

## Steps

`search.py` is Day 90's work, ready-made. Everything today goes in `assistant.py`.

1. `build_messages(question, found)`: the system message and one user message, in the form its docstring shows.
2. `named_sources(text, found)`: the rules the answer names, in its order, each once. Leave out any number that isn't in `found`.
3. `ask(...)`: search, send, and return an `Answer` with the text and its sources.
4. `show(answer)`: the text, and under it the rules themselves. If there's no source, say so.
5. Check your work, then ask:

   ```bash
   python course.py test 91
   python course.py run 91 assistant.py
   ```

   Try `How much can I borrow?`, `What is the penalty for coming late?` and `How long do I have to pay back a loan?`

6. Now ask `How do we vote?` The practice AI is prepared to lie here: "Every member has two votes [15]." It looks like a real answer with a real source. There is no rule 15. Your check catches it:

   ```text
   Every member has two votes [15].
     (No source. Check this with Njeri.)
   ```

   The wrong sentence is still on the screen, though. Tomorrow it won't be.

The practice AI has prepared answers to those four questions, to `What does it cost to join?` and to one about the weather. A real model answers in its own words, and a small one sometimes forgets the square brackets. Then you'll see "No source" under a correct answer. That's the right way round: a warning too many is better than one too few.

## The kata: Click on the Source

On the website, `[5]` should be a link that jumps to rule 5. In `kata.py`, `link_sources(text)` turns `[5]` into `<a href="#rule-5">[5]</a>`. Make the text safe with `html.escape` **first** (Day 69), and then add your links. The other way round, `escape` would break your own links too. You'll need this on Day 99.

## When you're stuck

- **The sources list is always empty**: `re.findall` gives `"5"`, the rules have `5`. Text and number are never equal (Day 5).
- **`KeyError: 15`**: you looked a made-up number up with `[ ]`. Use `get`, or check with `in` first.
- **`TypeError: can only concatenate str (not "NoneType") to str`**: `content` can be `None`. `message.content or ""` gives you empty text instead.
- **The test of `build_messages` fails, but it looks right**: count the empty lines. There's one between the rules and `Question:`.
- **The answer names the right rule, but the fact is wrong**: possible. The number shows where the model *says* it looked. Read the rule. Day 92 checks more.

## Check yourself

1. Search finds the wrong three rules. Can the model still answer correctly?
2. You change rule 3 to 100 shillings. What do you have to do so that the assistant knows?
3. Does a source prove that the answer is right?

<details>
<summary>Answers</summary>

1. No, except by luck. That's why you measure the search on its own first (Day 90). When an answer is wrong, look at what was *found* before you blame the model.
2. Change `rules.md` and build the index again. Nothing needs training. This is the main advantage of RAG.
3. No. It proves that such a rule was sent. It makes the answer easy to check, which is a different and very useful thing.

</details>

## Sources

- [Lewis and others, 2020: the paper that named RAG](https://arxiv.org/abs/2005.11401)
- [OpenAI: embeddings, with a question-answering example](https://developers.openai.com/api/docs/guides/embeddings)
- [Python documentation: `html.escape`](https://docs.python.org/3/library/html.html)
