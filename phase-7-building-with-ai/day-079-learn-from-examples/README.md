# Day 79: Learn from Examples

## The brief

Njeri's phone never rests. Members write to Umoja all day: "Can I borrow 5000?", "I have sent 500", "I can't come on Saturday". She'd like them sorted into piles before she opens them.

You could write a rule for every sentence with `if` (Day 7). But people always find a new way to say it. So today you do the opposite: you show the program 36 messages that Njeri has already sorted, and it works out for itself which words belong to which pile.

This is what people mean by **machine learning**. There's no AI service today. It's all plain Python, and you'll see every part of it.

## What you'll use

**Labels and examples.** The file `messages.csv` holds 48 made-up messages. Each has a **label**, the pile it belongs to: `loan`, `payment`, `absence` or `other`. A program that chooses a label is called a **classifier**.

**Training** means going through the examples and keeping what's useful. Yours will count words, with a `Counter` (Day 37) for each label:

```python
from collections import Counter

model = {"loan": Counter(), "payment": Counter()}
model["loan"].update(["can", "i", "borrow", "5000"])
model["payment"].update(["i", "have", "sent", "500"])
model["payment"].update(["sent", "500", "today"])
print(model["payment"]["sent"], model["loan"]["sent"])
```

```output
2 0
```

What comes out of training is called the **model**. Here it's nothing more than a table of counts. A `Counter` answers 0 for a word it never saw, so you don't have to check first.

**Guessing.** Every word of a new message has one point to give. It shares its point between the labels, by how often it was seen in each:

| Word | Seen in `loan` | Seen in `payment` | Points for `loan` | Points for `payment` |
|---|---|---|---|---|
| i | 1 | 1 | 0.5 | 0.5 |
| sent | 0 | 2 | 0 | 1 |
| 9000 | 0 | 0 | 0 | 0 |

The label with the most points wins. "i" is in every kind of message, so it helps nobody. "sent" says a lot.

**Test on messages it has never seen.** This is the most important idea of the day. If you test a pupil with the exact questions you practised together, a good mark proves only a good memory. So before training, put some examples aside. The **training data** is what it learns from. The **test data** stays hidden until the end.

**Accuracy** is the share it gets right: 9 out of 12 is 0.75, or 75%.

**Shuffle, but the same way each time.** The file is in order, all loans first. Cut it as it is, and the test data has one kind only. `random.Random(7)` makes a chance machine that starts from the number 7, its **seed**. The same seed gives the same shuffle, so you can repeat your test.

```python
import random

print(random.Random(7).random() == random.Random(7).random())
```

```output
True
```

## Predict first

```python
from classify import classify, train

model = train([("Can I borrow money", "loan"), ("I sent money", "payment")])
print(classify(model, "I have not sent it"))
print(classify(model, "Habari ya asubuhi"))
```

<details>
<summary>What it prints</summary>

```output
payment
other
```

The first message says that the money was **not** sent, and still lands in `payment`. The program counts words. It doesn't understand them, and "not" was never in an example.

In the second, no word was ever seen, so your own rule gives `other`.

</details>

## Steps

All in `classify.py`. Loading the file and cutting text into words are already done.

1. `split(examples, test_size, seed)`: shuffle a **copy** with `random.Random(seed)`. Return the training list and the test list. No message may be in both, and none may get lost.
2. `train(examples)`: return a dictionary with a `Counter` for each label.
3. `scores(model, text)`: return the points of every label, as in the table. Then `classify(model, text)`: return the winner, or `other` when nobody has a point.
4. `accuracy(model, examples)`: return the share it gets right, between 0.0 and 1.0.
5. Check your work, then run it:

   ```bash
   python course.py test 79
   python course.py run 79 classify.py
   ```

On our computer it got 100% of the training messages right, and only 58% of the test messages. The first number looks wonderful and means nothing. The second is the honest one.

Look at the wrong guesses it prints. "What time do we start?" went to `loan`. In its training messages, the words "what" and "do" were only ever in loan questions, so it learned that they belong to loans. Nobody would teach a person that.

**Now change the seed in `main`** to 5, then to 18. You'll see quite different numbers, because 12 messages is a small test: one message more or less is 8 points. We tried 60 seeds and the average was 79%. Don't choose the seed with the best score and tell Njeri that one. The model hasn't got better, only your luck.

## The kata: What Gets Mixed Up?

"58%" doesn't say *what* goes wrong. In `kata.py`, `mix_ups(right, guessed)` gets two lists of labels in the same order. Return a list of `(right label, guessed label, how often)` for the mistakes only, the most frequent first, and equal ones in alphabetical order.

`mix_ups(["loan", "other", "other"], ["loan", "loan", "loan"])` returns `[("other", "loan", 2)]`.

## When you're stuck

- **`ZeroDivisionError: division by zero`**: a word was never seen, so `seen` is 0. Check it before you divide. The same can happen in `accuracy` with an empty list.
- **`KeyError: 'loan'`** in `train`: the first time a label comes, it has no `Counter` yet. `setdefault` (or `defaultdict`, Day 37) makes one.
- **The test says my list has changed**: `shuffle` changes the list it gets, and returns `None` (Day 19). Copy first.
- **The two halves are different every time**: you called `random.shuffle`. Call `random.Random(seed).shuffle` instead.
- **The test accuracy is 100% straight away**: be suspicious before you're happy. Did you train on all 48, test messages included?

## Check yourself

1. Why isn't 100% on the training messages good news?
2. Where in your program is the rule "borrow means loan"?
3. Njeri adds 200 more messages, all payments. What could go wrong?

<details>
<summary>Answers</summary>

1. It has seen those messages with their answers. Only messages it has never seen show how it will do tomorrow.
2. Nowhere. It's in the counts, which came from the examples. With other examples you'd get another program without changing a line.
3. Common words like "i" and "the" would be seen mostly in payments, so they'd start to vote for `payment`. A model copies whatever is lopsided in its examples. That matters more when the labels are about people (Day 98).

</details>

## Sources

- [Python documentation: `Counter`](https://docs.python.org/3/library/collections.html#collections.Counter)
- [Python documentation: `random`](https://docs.python.org/3/library/random.html)
- [Google's machine learning course: dividing your data](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets)
- [Google's machine learning course: accuracy and its limits](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
