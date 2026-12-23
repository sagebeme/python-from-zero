# Day 96: Is It Any Good?

## The brief

You changed one line in the assistant, tried two questions, and both answers were better. "So it's better now?" asks Mama Atieno. "And what if the other eight got worse?" asks Mzee Ouma.

You can't answer him. On Day 43 you wrote tests so that you'd know whether code still works. An assistant needs the same, with one difference: it won't get everything right, so you count.

## What you'll use

An **eval** (from "evaluation") is a list of questions with the marks worked out in advance, like a teacher's answer sheet. You run all of them against the assistant, and code gives the marks. In `questions.json`, each question says what a right answer must have:

```text
{"question": "How much can I borrow?", "rule": 5, "must": ["three times"]}
{"question": "What is the wifi password?", "rule": null, "must": []}
```

- `rule`: the answer must name this rule.
- `must`: the texts that must stand in it. Not the whole sentence, because a good answer can be said in many ways. Only the fact that matters.
- `rule: null` (`None` in Python): the rules don't answer this. A right answer says "I don't know". **Always have such questions.** Without them, an assistant that never refuses looks perfect.

**Compare two versions with the same questions.** Then look at *which* answers changed, not only at the total. "From 70% to 90%" sounds like good news only. The list may say: three fixed, and one broken that used to work.

**Read the answers too.** The marks are given by code, and you wrote that code. If the marking is wrong, the percentage is wrong, and it looks as exact as ever. You'll meet such a mistake today.

**A few questions tell you little.** Imagine an assistant that's right 70% of the time in the long run. Give it ten questions, and it gets nine or ten right about one time in seven, only because the questions happened to suit it. That's luck, and it looks like progress. With a hundred questions, luck almost never lifts it to 90. So with ten questions, don't believe small differences. Collect more, above all real ones that members asked.

Some answers can't be marked by looking for words: is it polite, is it clear? People then ask a second model to give the marks. That can help. But that model makes mistakes too, so mark some by hand and compare.

## Predict first

```python
answer = "Coming late costs 500 shillings."
print("50" in answer)
print("50 shillings" in answer)
```

<details>
<summary>What it prints</summary>

```output
True
False
```

`"50"` stands inside `"500"`. An answer that's ten times too high would get full marks. Remember this one.

</details>

## Steps

`assistant.py` is ready-made: Days 91 and 92 in short form. Your work is in `evals.py`.

1. `is_right(expected, answer)`: `True` or `False`, by the rules in the docstring.
2. `run_evals(ask, questions)`: the mark for each question. If the assistant crashes, that's a wrong answer, and the next question still gets asked. Here `except Exception` is right for once: whatever broke, the member got no answer. Print the error so that you see it.
3. `score(marks)`: like `7 of 10 (70%)`. Always show both numbers. "70%" alone hides how few questions there were.
4. `compare(old, new)`: which questions were fixed, and which were broken?
5. Run it:

   ```bash
   python course.py run 96 evals.py
   ```

   ```text
   A, no minimum:  7 of 10 (70%)
   B, minimum 0.3: 9 of 10 (90%)
     fixed: What is the weather in Kisumu?
     fixed: What is the wifi password?
     fixed: Is there a dress code?
     broken: Who pays for a funeral?
   ```

   Version B refuses what it can't know. The price is one good question.

6. Now don't believe it. The practice AI says "Coming late costs **500** shillings [3]", and that got a mark. Mend that question in `questions.json`. Afterwards it's 6 and 8 of 10: both versions were worse than you thought.
7. Check your work:

   ```bash
   python course.py test 96
   ```

Would you switch to B? Two more right out of ten could be luck. But look at the list. The three fixed ones were *inventions*, and the broken one now says "ask Njeri". That's a good trade for a chama. The numbers help you decide. They don't decide.

The practice AI gives the same answers each time. A real model doesn't always, even with `temperature=0`. Run a real eval a few times before you trust a difference.

## The kata: How Lucky?

In `kata.py`, `chance_of_at_least(right, total, quality)` works out how often luck alone gives such a good result. `comb(10, 9)` from `math` is the number of ways to choose which 9 of the 10 are right. For 9 or more of 10 with a quality of 0.7, you should get about 0.149: the "one in seven" from above.

## When you're stuck

- **`AttributeError: 'NoneType' object has no attribute 'lower'`**: the assistant function must return a dictionary with a text. Is it your `ask` in the test, or a real answer without text?
- **Questions with `null` are always wrong**: JSON's `null` becomes `None`, and `answer["rule"]` must be `None` too. Compare them with `==`.
- **One crash ends everything**: the `try` belongs *inside* the loop.
- **`ZeroDivisionError` in `score`**: there are no marks. Raise your own `ValueError` first.
- **A right answer gets no mark**: read it. Perhaps it says "3 times" and you look for "three times". Change the marking, not the assistant.

## Check yourself

1. Why must some questions have no answer in the rules?
2. You improve the assistant until all ten questions are right. How good is it with the eleventh?
3. Both versions get 80%. Are they equally good?

<details>
<summary>Answers</summary>

1. Otherwise you never measure whether it can refuse. Inventing an answer is the mistake that hurts most.
2. You don't know. You've fitted it to those ten. Keep some questions aside that you never look at while improving, like the test data on Day 79.
3. Not necessarily. They can fail on different questions, and one kind of failure can be much worse than another. Look at the list.

</details>

## Sources

- [OpenAI: evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [Python documentation: `math.comb`](https://docs.python.org/3/library/math.html#math.comb)
