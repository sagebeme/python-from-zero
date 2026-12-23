# Day 89: Meaning as Numbers

## The brief

Kevin was late again, and he wants to know what it costs him. He opens the rules on his phone, searches for "penalty", and finds nothing. He's delighted: there's no penalty. Then Mzee Ouma shows him rule 3, "a **fine** of 50 shillings".

The search looked for the same letters. Kevin was looking for the same **meaning**. Today you turn meaning into numbers, because numbers can be compared.

## What you'll use

An **embedding** is a list of numbers that stands for a text. An **embedding model** makes it. It's a different kind of model from the one you chat with: text goes in, numbers come out, and it never writes an answer. It has learned from a great many texts to give similar lists to texts with similar meanings.

How do you compare two lists? Start small, with two numbers for each text. Imagine the first says "how much is this about money?" and the second "how much is this about time?":

| Text | money | time |
|---|---|---|
| "Pay the fine" | 4 | 1 |
| "Pay your contribution" | 8 | 2 |
| "Come at two o'clock" | 0 | 5 |

Draw each one as an arrow on paper: so many steps to the right, so many up. The first two arrows point the **same way**, although one is longer. The third points somewhere else. The **direction** is the meaning. **Cosine similarity** measures how close two directions are:

1. Multiply first by first, second by second, and add up. That's the **dot product**.
2. Work out each arrow's length: the square root of its dot product with itself.
3. Divide the dot product by both lengths, so that long arrows get no advantage.

By hand, for `[3, 4]` and `[4, 3]`: the dot product is 3×4 + 4×3 = 24. Both lengths are √(9 + 16) = 5. So 24 / (5 × 5) = 0.96, nearly the same direction.

| Result | Meaning |
|---|---|
| 1 | the same direction |
| 0 | nothing in common |
| -1 | opposite directions |

A real list is longer: several hundred numbers instead of two, and nobody can say what one of them means. The sum stays the same.

```python
import os

from openai import OpenAI

client = OpenAI(base_url=os.environ["AI_BASE_URL"], api_key=os.environ["AI_API_KEY"])
answer = client.embeddings.create(model=os.environ["AI_EMBED_MODEL"], input=["late", "a loan"])
print(len(answer.data))
print(len(answer.data[0].embedding))
```

```output
2
256
```

Two texts went in, in one call, and two lists of 256 numbers came back.

### What the practice AI does, and a real model doesn't

The practice AI has no real understanding. It counts words, and it has a short list of words that mean the same, like "fine" and "penalty". That's enough to see how the method works. A real embedding model differs:

- It handles words nobody put in a list, and whole sentences said in another way.
- Texts with nothing in common rarely get exactly 0. They get some small number, and each model has its own idea of "small".
- Many small models learned mostly from English. Try your Kiswahili questions before you trust them.

With Ollama (Day 81), `all-minilm:22m` makes lists of 384 numbers. This course hasn't been tried with it yet, so your numbers will be different from the ones printed here.

## Predict first

`similarity` is the function you'll write today. What do these three lines print?

```python
from similar import similarity

print(round(similarity([1, 0], [5, 0]), 2))
print(round(similarity([1, 0], [0, 5]), 2))
print(round(similarity([4, 1], [8, 2]), 2))
```

<details>
<summary>What it prints</summary>

```output
1.0
0.0
1.0
```

The first two arrows point the same way, and length doesn't count. The second pair stands at a right angle: nothing in common. The third pair is "Pay the fine" and "Pay your contribution" from the table: twice as long, same direction.

</details>

## Steps

All of it goes in `similar.py`.

1. `dot(a, b)`: the sum of the products. `zip` (Day 21) with `strict=True` raises `ValueError` for you when the lists have different lengths.
2. `length(a)`: `math.sqrt` of the dot product of `a` with itself.
3. `similarity(a, b)`: the dot product divided by both lengths. If a length is 0, return `0.0`, because you can't divide by zero.
4. `embed(client, model, texts)`: send all the texts in one call, and return a list of lists of numbers.
5. `closest(wanted, others)`: the index of the list most like `wanted`.
6. Check your work, then run it:

   ```bash
   python course.py test 89
   python course.py run 89 similar.py
   ```

   Change `QUESTION` to `What does it cost to borrow?` and run it again.

## The kata: The Odd One Out

Three members wrote about lateness, and one wrote about goats. In `kata.py`, `odd_one_out(vectors)` returns the index of the list that is least like the others. For each list, add up its similarity to all the *others*. The smallest total is the odd one.

## When you're stuck

- **`similarity([3, 4], [30, 40])` gives 10**: you divided by one length only. Divide by `length(a) * length(b)`.
- **`ZeroDivisionError`**: a list of only zeros has length 0. Check for that before you divide.
- **`TypeError: 'Embedding' object is not iterable`**: `answer.data` holds objects. The numbers are in `item.embedding`.
- **I get 0.9999999999999998 instead of 1**: normal for `float` (Day 4). Round when you print, and never compare floats with `==`.
- **`KeyError: 'AI_EMBED_MODEL'`**: start it with `python course.py run 89 similar.py`, which fills in the settings.

## Check yourself

1. Can you turn an embedding back into the exact text?
2. "I have paid" and "I have not paid" get a very high similarity. How can that be?
3. Why do we divide by the lengths?

<details>
<summary>Answers</summary>

1. No. It's made for comparing. Keep the text beside the numbers. But don't treat the numbers as secret-proof either: they still tell something about the text.
2. Both are about the same thing: a person and a payment. Similar means "about the same subject", not "says the same" and not "is true". The practice AI even gives exactly 1, because it skips the word "not". Real models do better, but they make this mistake too. Never use similarity to decide *whether* somebody paid.
3. So that only the direction counts. Otherwise a long arrow would win against everything.

</details>

## Sources

- [OpenAI: embeddings](https://developers.openai.com/api/docs/guides/embeddings)
- [Ollama: embeddings](https://docs.ollama.com/capabilities/embeddings)
- [Sentence Transformers: how similar are two sentences?](https://sbert.net/docs/sentence_transformer/usage/semantic_textual_similarity.html)
- [Python documentation: `math`](https://docs.python.org/3/library/math.html)
