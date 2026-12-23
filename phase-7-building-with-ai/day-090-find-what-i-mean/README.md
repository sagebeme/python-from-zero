# Day 90: Find What I Mean

## The brief

Yesterday you compared one question with three sentences. The chama has twelve rules, and next year perhaps thirty. Njeri wants to type a question in her own words and see the rule it's about.

And Mzee Ouma asks what he always asks: "How do you know it finds the right one?" So today you build the search, and then you measure it.

## What you'll use

**1. Cut the document into pieces.** If you embed all the rules as one text, you get one list of numbers for everything, and every question finds "the rules". Cut it into **chunks**: pieces that each say one thing. Our document is kind to us, because each numbered rule is a good piece. A regular expression (Day 41) finds them. With `re.M`, `^` and `$` mean the start and end of each *line*:

```python
import re

text = """# Rules

1. Meetings. We meet once a month.
2. Lateness. Late members pay a fine."""
print(re.findall(r"^(\d+)\. (.+)$", text, re.M))
```

```output
[('1', 'Meetings. We meet once a month.'), ('2', 'Lateness. Late members pay a fine.')]
```

**2. Make an index.** An **index** is the prepared list you search in: each piece with its numbers. You make it once and save it as JSON (Day 32), because embedding everything again for each question would be slow, and with a paid service it would cost money. For a few thousand pieces, a list in memory is enough. Beyond that people use a vector database, which does the same job faster.

**3. Search.** Embed the question, compare it with every piece, sort, and take the first few. "The best three" is often called **top-k**, with k = 3.

**Never mix two models.** Each model has its own way of turning meaning into numbers. Comparing the numbers of two models is like comparing a price in shillings with one in dollars: you get an answer, and it's nonsense. There may be no error at all. So the index remembers which model made it, and refuses any other.

**4. Measure.** Write down questions with the rule that should be found. The **hit rate** is the share of questions whose right rule is among the first k. Without it, you only have a feeling that the search is good.

The questions are in `questions.json`. We wrote them the way members talk, not by copying words from the rules. A test made of the rules' own words would only prove that the search can find equal words.

## Predict first

```python
found = [("rule 3", 0.42), ("rule 7", 0.61), ("rule 5", 0.58)]
best = sorted(found, key=lambda pair: pair[1], reverse=True)[:2]
print(best)
```

<details>
<summary>What it prints</summary>

```output
[('rule 7', 0.61), ('rule 5', 0.58)]
```

`key` says what to sort by (Day 26), `reverse=True` puts the biggest first, and the slice keeps two. If you forget `reverse=True`, you get the two *worst* answers, and it looks like a bad model.

</details>

## Steps

All of it goes in `search.py`. `embed` and `similarity` from Day 89 are there already.

1. `split_rules(text)`: a list of dictionaries with `number` (an `int`) and `text`.
2. `build_index(client, model, rules)`: a dictionary with the model's name and the pieces, each with its `vector`. A **vector** is the usual name for such a list of numbers. Send all the texts in one call.
3. `save_index` and `load_index`: to a JSON file and back. `load_index` raises `ValueError` if the index was made with another model.
4. `search(client, index, question, k)`: the best `k` pieces with their scores, best first.
5. `hit_rate(client, index, questions, k)`: a number from 0.0 to 1.0.
6. Check your work, then run it:

   ```bash
   python course.py test 90
   python course.py run 90 search.py
   ```

   It measures first:

   ```text
   Right rule in the first 1: 70% of 10 questions
   Right rule in the first 3: 90% of 10 questions
   ```

   Then type your own searches. Try `What is the penalty for coming late?` and `How do we vote?`

The second one finds nothing useful. Rule 10 speaks of "decisions" and never of a "vote", and the practice AI doesn't know that the two belong together. A real embedding model probably does. Measure it instead of believing us: switch to a real model (Day 81) and run the same ten questions. The program sees that the model has changed, and builds a new index.

**What does the difference between 70% and 90% tell you?** The right rule is often second or third. So tomorrow you'll give the chat model three rules, not one.

## The kata: Scissors

Not every document has numbered rules. For a long text, people cut every so many words, and let the pieces **overlap** a little, so that a sentence on the border isn't lost. In `kata.py`, `cut(text, size, overlap)` returns pieces of `size` words. Each piece begins with the last `overlap` words of the piece before.

With size 3 and overlap 1, `one two three four five six seven` becomes `one two three`, `three four five`, `five six seven`.

## When you're stuck

- **`split_rules` returns an empty list**: `re.M` is missing, so `^` only matches at the very start of the text.
- **`ValueError: zip() argument 2 is shorter than argument 1`**: you sent fewer texts than you have rules, or sent one text as a plain string instead of a list.
- **`KeyError: 'vector'` in `search`**: the pieces come from `index["pieces"]`, not from the rules you started with.
- **`TypeError: '<' not supported between instances of 'dict' and 'dict'`**: `sorted` needs to know what to sort by: `key=lambda piece: piece["score"]`.
- **The kata never ends**: when `overlap` equals `size`, you never move forward. That's why it must be smaller.
- **I changed `rules.md`, and the search still finds the old text**: the index is a copy. Delete `index.json` and run it again.

## Check yourself

1. You change to a better embedding model. What must you do with the index?
2. Would k = 12 give a hit rate of 100% here? Would that be a good search?
3. Why is it cheating to write the test questions by copying words from the rules?

<details>
<summary>Answers</summary>

1. Build it again, all of it. The question and the pieces must be embedded by the same model.
2. Yes, because all twelve rules come back every time. And no: that's not searching any more. The person, or the chat model, has to read everything.
3. Because members don't talk like the rules. You'd measure an easier job than the real one.

</details>

## Sources

- [OpenAI: embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [Ollama: embeddings](https://docs.ollama.com/capabilities/embeddings)
- [Python documentation: `re`](https://docs.python.org/3/library/re.html)
