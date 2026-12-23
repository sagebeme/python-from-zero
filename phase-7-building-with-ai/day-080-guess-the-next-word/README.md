# Day 80: Guess the Next Word

## The brief

Kevin has been using a chat assistant on his phone. "It knows everything," he says. "How does it do that?" Mzee Ouma asks the better question: "And what if it doesn't know? Does it say so?"

The honest way to answer them is to build one. A **language model** is a program that guesses which word comes next, again and again. Today you make a tiny one from 31 short sentences about Umoja. It will write new sentences by itself, and some will be nonsense, said with perfect calm. After today you'll know why the big ones do that too.

## What you'll use

**One guess at a time.** Yesterday you counted words for each label. Today you count which word came **right after** which:

```python
from next_word import train

model = train("Kevin is late. Kevin is here. Kevin pays.")
print(model["kevin"])
print(model["is"])
```

```output
Counter({'is': 2, 'pays': 1})
Counter({'late': 1, 'here': 1})
```

That table is the whole model. To write, start with a word, choose one that has followed it, and do the same with the new word. The full stop counts as a word too, so the model also learns where sentences end. The pieces a model reads and writes are called **tokens**. Here a token is a word or a full stop.

**Chances.** After "kevin" came "is" twice and "pays" once. So "is" has a chance of 2 in 3, and "pays" of 1 in 3.

**Temperature.** Must it always take the likeliest word? That's safe, and dull: you get the same sentence every time. **Temperature** says how much luck is allowed:

| Temperature | What happens |
|---|---|
| 0 | always the likeliest word |
| below 1 | likely words get even likelier |
| 1 | the chances as they were counted |
| above 1 | rare words get more of a turn |

The sum behind it: divide each chance by the biggest one, and raise the result to the power `1 / temperature`. Those are the weights for `choices`, which picks one by weight:

```python
chances = {"is": 0.6, "pays": 0.3}
for temperature in (0.5, 1, 2):
    print(temperature, [round((c / 0.6) ** (1 / temperature), 2) for c in chances.values()])
```

```output
0.5 [1.0, 0.25]
1 [1.0, 0.5]
2 [1.0, 0.71]
```

At 0.5, "pays" has a quarter of the weight of "is". At 2 it has almost three quarters.

**What do the big ones do differently?** They guess the next token too, and temperature works the same way. But yours looks back at **one** word. A big model looks back at thousands of tokens, and instead of a table of counts it has billions of numbers, tuned on an enormous amount of text. That makes it far better. The job is still "what usually comes next?", not "what is true?".

## Predict first

The model learned from these three sentences. All three are true. Which of the two sentences below could it write?

```python
from kata import can_say
from next_word import train

model = train("A fine is fifty shillings. A loan is for three months. A loan costs ten percent.")
print(can_say(model, ["a", "loan", "is", "fifty", "shillings"]))
print(can_say(model, ["a", "fine", "costs", "ten", "percent"]))
```

<details>
<summary>What it prints</summary>

```output
True
False
```

"a loan", "loan is", "is fifty", "fifty shillings": each step was seen, so it can write that **a loan is fifty shillings**. It read only true sentences, and it can still say something false. Nobody lied to it.

"fine costs" was never seen, so the second one is impossible.

</details>

## Steps

All in `next_word.py`. The function `tokens` is ready.

1. `train(text)`: return a dictionary with a `Counter` for each token: what came right after it, and how often. `zip(words, words[1:])` gives you the neighbours (Day 21).
2. `chances(model, word)`: turn the counts into chances. An unknown word gives an empty dictionary.
3. `pick(options, temperature, rng)`: choose the next word. `rng` is a chance machine, `random.Random(...)`, handed in from outside. That way a test can repeat your luck. `rng.choices(words, weights)` returns a **list** with one word in it.
4. `write(model, start, temperature, rng, limit)`: build a sentence. Stop at a full stop, at a word with no followers, or at `limit` words, and put one full stop at the end.
5. Check your work, then let it write. The last word is where it starts:

   ```bash
   python course.py test 80
   python course.py run 80 next_word.py mama
   python course.py run 80 next_word.py a
   ```

With temperature 0 and "mama", you get "mama atieno counts the meeting." every time. No step in it had a likelier choice, and the sentence makes no sense. **Temperature 0 means "no luck", not "correct".**

Then open `umoja.txt`, add three sentences of your own, and run it again. You've just trained a model on new data.

## The kata: Could It Say This?

In `kata.py`, `can_say(model, sentence)` gets a list of words. Return `True` if the model could write them in that order: every word was seen right after the one before it. The first word must be in the model too. An empty list gives `False`.

## When you're stuck

- **`ZeroDivisionError`** in `pick`: with temperature 0, `1 / temperature` can't be worked out. Deal with 0 first, on its own.
- **`KeyError: 'habari'`**: the word was never seen. `model.get(word, Counter())` gives an empty `Counter` instead.
- **`TypeError: unhashable type: 'list'`**, or a list inside your sentence: `choices` returns a list. Take its first item with `[0]`.
- **The program never stops**: "the book is on the book is on the..." can go round forever. Check `limit` in your `while`.
- **The test says it isn't repeatable**: you used `random.choices`. Use the `rng` you were given.

## Check yourself

1. Your model wrote "a loan is fifty shillings." Which line of your code is wrong?
2. Would temperature 0 make it tell the truth?
3. What would your model answer to "How much is a loan?"

<details>
<summary>Answers</summary>

1. None. It did its job: joining words that often stand together. Truth was never part of the job.
2. No. It would say the same thing every time. The same wrong thing, sometimes.
3. It can't answer at all. It can only go on from the last word. Big models were trained further, on many examples of questions with good answers, so that going on *looks like* answering.

</details>

## Sources

- [Jurafsky and Martin: Speech and Language Processing (free online, see the chapter on n-gram language models)](https://web.stanford.edu/~jurafsky/slp3/)
- [Python documentation: `random.choices`](https://docs.python.org/3/library/random.html#random.choices)
