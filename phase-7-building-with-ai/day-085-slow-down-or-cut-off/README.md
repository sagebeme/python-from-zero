# Day 85: Slow, Down or Cut Off

## The brief

The meeting starts in five minutes. Mama Atieno asks the assistant for the rule about fines, and nothing happens. Is it thinking? Is it broken? She presses again, and again. Later an answer arrives that stops in the middle of a sentence: "Every member pays". Pays what?

An AI service is another computer, often far away, that many people use at once. It will be slow, busy or broken some day. You met this on Day 60 with ordinary websites. Today you do it for AI, where one new thing can go wrong: an answer that looks finished and isn't.

## What you'll use

**Errors have names.** The `openai` package turns each problem into an exception:

| Exception | What happened | Try again? |
|---|---|---|
| `APIConnectionError` | no connection | yes |
| `APITimeoutError` (a kind of `APIConnectionError`) | no answer in time | yes |
| `RateLimitError` | status 429: too many requests | yes, after a pause |
| `InternalServerError` | status 500 or more: the service is broken | yes |
| `AuthenticationError` | status 401: wrong key | no |
| `BadRequestError` | status 400: your request makes no sense to it | no |

All of them are kinds of `openai.OpenAIError`. The ones with a status code are kinds of `openai.APIStatusError`, and have `error.status_code`. A wrong key is still wrong in ten seconds, so trying again only wastes time.

**How long to wait?** A busy service can say so in its answer, in a **header** (Day 58) called `Retry-After`: the number of seconds. If it does, do what it says. If not, wait 1 second, then 2, then 4, so that you don't make a crowd worse.

**Handing in `sleep`.** A test for "wait 60 seconds" shouldn't take 60 seconds. So `ask` gets the waiting function as a parameter. Normally it's `time.sleep`. A test hands in one that only writes the number down:

```python
def try_twice(sleep):
    print("first try")
    sleep(60)
    print("second try")


waited = []
try_twice(waited.append)
print(waited)
```

```output
first try
second try
[60]
```

**Why did it stop?** Each answer has a `finish_reason`. `"stop"` means that the model was done. `"length"` means that it ran into the token limit (Day 84), so the end is missing. There's no error, and half a sentence can look like a whole one. You have to check.

**Streaming.** With `stream=True`, the answer comes in small pieces, called **chunks**, while the model is still writing. The whole answer doesn't come sooner, but a person sees something at once. You loop over the chunks. The new text is in `chunk.choices[0].delta.content`, which can be `None`. A generator (Day 52) is made for this.

**The package already tries again.** By default it makes 2 more tries by itself, and waits up to 10 minutes for an answer. `ask.py` sets `max_retries=0` and a timeout of 60 seconds, so that you can see and decide. In your own programs, the package's own retries are often enough. Don't use both: 3 tries of yours times 3 of its own is 9 requests.

## Predict first

```python
import openai

from ask import connect
from careful import ask

client, model = connect()
waited = []
try:
    ask(client, model, [{"role": "user", "content": "broken"}], tries=3, sleep=waited.append)
except openai.InternalServerError:
    print("gave up after waiting", waited)
```

<details>
<summary>What it prints</summary>

```output
gave up after waiting [1, 2]
```

Three tries, but only two waits. After the last try there's nothing left to wait for.

</details>

## Steps

All in `careful.py`. The exception `CutOff` is ready: it keeps the text that did arrive.

1. `worth_retrying(error)`: `True` for the "yes" rows of the table.
2. `wait_time(error, attempt)`: what `Retry-After` says if it's there and a whole number, otherwise 1, 2, 4... You find it in `error.response.headers.get("Retry-After", "")`. Only an `APIStatusError` has a `response`.
3. `ask(...)`: call the model in a loop of `tries`. After an error that's worth it, sleep and go round again. After the last try, or an error that isn't worth it, let the error go on (`raise`). If `finish_reason` is `"length"`, raise `CutOff(text)`.
4. `stream(...)`: `yield` each piece of text. If the last `finish_reason` was `"length"`, raise `CutOff` with everything that arrived. Skip a chunk whose `choices` is empty.
5. Check your work, then watch it go wrong:

   ```bash
   python course.py test 85
   python course.py run 85 careful.py "What are the rules?"
   python course.py run 85 careful.py busy
   python course.py run 85 careful.py "wrong key"
   python course.py run 85 careful.py cut
   python course.py run 85 careful.py slow 1
   ```

   The 1 at the end is the timeout in seconds. The practice AI takes 3 seconds for "slow".

The practice AI fails on purpose when a question starts with those words. A real model would answer them. **Not tested:** real failures, because nobody can order one. With Ollama you can make one yourself: stop it, and ask something.

**When a stream breaks in the middle,** don't try again by yourself. The person has already read half, and the second answer may be different. Say that it broke, and let them ask again.

## The kata: How Long Will I Wait?

Before you choose `tries=8`, know what that means. In `kata.py`, `waits(tries, longest)` returns the list of waits between the tries: 1, 2, 4, 8 and so on, but never more than `longest`. `waits(6, 10)` returns `[1, 2, 4, 8, 10]`.

## When you're stuck

- **It tries again with a wrong key**: `except openai.OpenAIError` catches everything. Ask `worth_retrying` inside it.
- **`AttributeError: 'APITimeoutError' object has no attribute 'response'`**: there was no answer, so there are no headers either. Check for `APIStatusError` first.
- **It sleeps after the last try**: check `attempt == tries` before you sleep.
- **`IndexError: list index out of range`** in `stream`: a chunk had no `choices`. Some services send one at the end, with the token numbers.
- **It says 429 for hours**: that can also mean that your free quota or your money is used up. Waiting a few seconds doesn't mend that. Read the message in the error.

## Check yourself

1. Which is worse for Mama Atieno: an error, or an answer that was cut off without a word about it?
2. Why not 100 tries?
3. Your request timed out. Did the service do the work?

<details>
<summary>Answers</summary>

1. The cut one. She can see an error. "Every member pays" may be read as the whole rule.
2. If the service is down for an hour, your program hangs for an hour, and the person doesn't know why. A few tries, then say so honestly.
3. Perhaps. You only know that no answer came in time. It may have finished, and you may have to pay for it. That's one more reason to limit the tries.

</details>

## Sources

- [openai, the Python package: errors, retries and timeouts](https://github.com/openai/openai-python#handling-errors)
- [OpenAI: error codes](https://developers.openai.com/api/docs/guides/error-codes)
- [OpenAI: streaming](https://developers.openai.com/api/docs/guides/streaming-responses)
- [MDN: Retry-After](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)
