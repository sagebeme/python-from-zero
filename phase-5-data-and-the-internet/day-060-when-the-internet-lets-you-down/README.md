# Day 60: When the Internet Lets You Down

## The brief

Yesterday's program worked. Then it rained in Kisumu, the connection came and went, and Njeri's server restarted in the middle of it all. The program crashed four times in one evening. Kevin's cure was a loop that asked again at once, as fast as it could, until somebody answered. It asked three thousand times in a minute, and the server went down again.

Networks fail. That's normal, and it isn't your fault. What your program does next is up to you.

## What you'll use

Three things can go wrong, and `requests` tells them apart:

| What happened | What you see |
|---|---|
| nobody there, or the line is broken | `requests.ConnectionError` |
| no answer in time | `requests.Timeout` |
| an answer with a bad status | a response. `raise_for_status()` turns it into `requests.HTTPError` |

All three are kinds of `requests.RequestException`, so you can catch them together or one by one (Day 33).

**When is it worth trying again?** When the same request may work a moment later:

- **a timeout or a broken connection**: yes
- **429**, "too many requests": yes, but later. The server is asking you to slow down
- **5xx**, the server's mistake: yes
- **any other 4xx**, our own mistake: no. An address that doesn't exist won't exist in two seconds either

**Wait, and wait longer each time.** Trying again is called a **retry**. Between tries, wait 1 second, then 2, then 4. A server that's struggling gets room to recover. This is called **exponential backoff**. And **stop** after a few tries: a program that never gives up looks like one that's stuck.

Look at the finished `fetch` with a server that fails twice. It takes the waiting function as a parameter. Here that's `print`, so you see the waits without waiting:

```python
import threading

from fetch import fetch
from server import make_server

server = make_server(0)
threading.Thread(target=server.serve_forever, daemon=True).start()

response = fetch(f"http://127.0.0.1:{server.server_port}/flaky", sleep=print)
print(response.json())
```

```output
1
2
{'savings': 23400}
```

Your program uses `time.sleep`. The tests hand in a function that only takes notes, so they're quick. Passing in what a function depends on is a good trick to remember.

**Never repeat a payment blindly.** You send `POST /payments` and get a timeout. Did the payment arrive? You can't know. Perhaps the request got lost on the way. Perhaps the money moved, and only the *answer* got lost. Send it again, and Halima may pay twice. So retry `GET`, which only looks. After a failed payment, first **ask** whether it's in the book. On Day 76 you'll see a better way: give each payment its own number, so that the server recognises it the second time.

**Keep the last good answer.** Save each good answer in a file. If the server is down all evening, yesterday's figures are better than none, as long as you **say** that they're old.

## Predict first

```python
def ask(answers):
    for number, status in enumerate(answers, start=1):
        if status == 200:
            return f"good after {number}"
        if status == 404:
            return f"stop after {number}"
    return "gave up"


print(ask([503, 503, 200]))
print(ask([503, 404, 200]))
print(ask([503, 503, 503]))
```

<details>
<summary>What it prints</summary>

```output
good after 3
stop after 2
gave up
```

There are three ways out of a retry loop: it worked, there's no point in going on, or the tries are used up. Your `fetch` needs all three.

</details>

## Steps

All in `fetch.py`:

1. `worth_retrying(status, method)`: `True` for 429 and 500 to 599, but only if the method is `GET`.
2. `waits(tries, first)`: `waits(4)` is `[1, 2, 4]`. Between four tries there are only three waits.
3. `fetch(url, tries, timeout, sleep)`: put the two together. Call `sleep(...)`, not `time.sleep(...)`. After the last try, don't wait: raise.
4. `fetch_or_saved(url, path, sleep)`: fetch and save. If that fails, read the file from last time. The second value it returns says whether the data is fresh.
5. Check your work. Then start the server with bad days in a **second terminal**, and watch your program deal with it:

   ```bash
   python course.py test 60
   python course.py run 60 server.py
   python course.py run 60 fetch.py
   ```

   While it waits, stop the server with Ctrl+C and see what happens.

## The kata: The Sign on the Door

A polite server says when to come back, in a header: `Retry-After: 2` means in 2 seconds. In `kata.py`, `retry_after(headers, usual, longest)` returns how long to wait. If the header is missing, or isn't a whole number from 0 up (it may be a date), return `usual`. If it's more than `longest`, return `longest`.

## When you're stuck

- **The tests take very long**: you call `time.sleep` instead of the `sleep` that was passed in.
- **It waits once too often**: after the last try there's nothing to wait for. Check whether tries are left before you call `sleep`.
- **`fetch` returns `None`**: the loop ended without a `return` or a `raise`. The last try has to do one of the two.
- **A 404 is tried four times**: `raise_for_status()` is inside the `try`, and your `except` catches too much. Catch only `Timeout` and `ConnectionError` there.
- **`requests.Timeout` never comes**: the `timeout` is how long the server may stay **silent**, not how long everything may take. A slow answer that keeps trickling in can take longer.

## Check yourself

1. Why wait longer each time, and not always one second?
2. A thousand phones lose the connection at the same moment, and all of them retry after exactly 1, 2 and 4 seconds. What's wrong with that?
3. Your payment got a timeout. What do you do?

<details>
<summary>Answers</summary>

1. If the trouble is short, you're back quickly. If it's long, you don't make it worse.
2. They all come back at the same moment, again and again. Real programs add a little chance to each wait, such as `random.uniform(0, 1)`. That's called **jitter**.
3. Ask first whether it arrived, for example by looking at the member's payments. Only if it isn't there, send it again.

</details>

## Sources

- [Requests: timeouts](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts)
- [Requests: errors and exceptions](https://requests.readthedocs.io/en/latest/user/quickstart/#errors-and-exceptions)
- [MDN: `Retry-After`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)
- [AWS: timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
