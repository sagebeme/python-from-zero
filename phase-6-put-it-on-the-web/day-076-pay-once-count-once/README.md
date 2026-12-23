# Day 76: Pay Once, Count Once

## The brief

Members want to pay from the website, by M-Pesa. "And what if", asks Mzee Ouma, "M-Pesa tells you two times that I paid?" He's right to ask. It does happen: messages between computers get lost, so the sender sends them again.

This is the most careful day of the course. A wrong colour is a pity. Money that's counted twice ends a friendship.

## What you'll use

### How a payment goes

Safaricom's service for this is called **Daraja**. You don't wait on the line until the member has paid. It goes in two halves:

1. Your app asks M-Pesa: "Please ask 0700000105 for KES 500." M-Pesa answers at once with a number for this question, the **CheckoutRequestID**. Nothing is paid yet.
2. A window opens on Halima's phone. She types her PIN, or she doesn't. Then M-Pesa sends a `POST` to *your* app, to an address you gave it. That's a **callback**.

So your app remembers each question in the table `mpesa_requests`, with the status `waiting`, until the callback comes.

### What a callback looks like

```text
{"Body": {"stkCallback": {
    "CheckoutRequestID": "ws_CO_1",
    "ResultCode": 0,
    "CallbackMetadata": {"Item": [
        {"Name": "Amount", "Value": 500},
        {"Name": "MpesaReceiptNumber", "Value": "TA94K7QX2M"},
        {"Name": "Balance"} ]}}}}
```

- `ResultCode` 0 means paid. Anything else means not paid, for example 1032: the member cancelled. Then there's **no** `CallbackMetadata` at all.
- The items come in **no fixed order**, and one can lack its `Value`. Look them up by name, never by place.
- `ResultCode` can be the number `0` or the text `"0"`.

### What must never happen

Before you write code that touches money, write down what must *never* happen. Such a rule is called an **invariant**. We have three:

1. A payment is never counted twice.
2. A payment is never counted with another amount than the one we asked for.
3. A payment that failed never counts.

They stand at the top of `payments.py`. The tests send callbacks repeated, mixed up and all at once, and look at the three rules after each of them.

### The heart of it: only a waiting request can change

"Look whether it's been paid, and if not, count it" isn't enough. Two callbacks can both look before either of them writes. Let the database look and write in one move:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE requests (id TEXT, status TEXT)")
db.execute("INSERT INTO requests VALUES ('ws_CO_1', 'waiting')")
for _ in range(2):
    done = db.execute("UPDATE requests SET status = 'paid' WHERE id = 'ws_CO_1' AND status = 'waiting'")
    print(done.rowcount)
db.close()
```

```output
1
0
```

`rowcount` says how many rows changed. The first callback gets 1, and may write the payment. Each later one gets 0, and does nothing. Doing something twice with the same result as doing it once has a name: **idempotent**.

The `UPDATE` and the `INSERT` of the payment belong in one transaction (Day 57). Else the app can stop between them, and the request is `paid` while the money is nowhere in the book.

### Is it really M-Pesa?

Anybody can send a `POST`. Daraja's callbacks have no signature, so nothing in them proves who sent them. Three things help:

- The address ends in a long **secret** that only you and M-Pesa know. That's why it's in `.env`. (uvicorn prints addresses in its log, with this secret. So keep that log to yourself.)
- The CheckoutRequestID must be one that you've asked for, and the amount must fit.
- On the real internet, you also let in only Safaricom's own computers. Ask them for the current list.

And whatever comes in, your answer is **always** the same: 200, and `{"ResultCode": 0, "ResultDesc": "Accepted"}`. With another answer, M-Pesa would send it again and again. A stranger who's guessing would learn something from it. What went wrong goes in your log.

## Predict first

We asked Halima for KES 500. These callbacks arrive, one after the other. What's the status after each, and how much is in the book at the end?

```text
1. ResultCode 1032, cancelled
2. ResultCode 0, KES 500
3. ResultCode 0, KES 500
```

<details>
<summary>The answer</summary>

`failed`, `failed`, `failed`, and nothing is in the book.

The first answer closes the request. For the second, the log gets a warning with the receipt, and Mama Atieno can look for it in her M-Pesa messages. A program that isn't sure about money shouldn't guess. It should call a person.

</details>

## Steps

Your files are `payments.py` and `app.py`. `mpesa.py` asks for a payment, and is finished. So is `pretend_mpesa.py`, a small server on your own laptop that plays M-Pesa. No money moves, and nothing leaves your computer.

1. `payments.py`, `read_callback(body)`: take out what we need. Anything that isn't a callback raises a `ValueError`.
2. `payments.py`, `record_callback(db, callback, today)`: the docstring lists the five things that can happen, and the comment the four steps.
3. `app.py`, `POST /mpesa/callback/{secret}`: check the secret, read, record, write in the log. The answer is always `ACCEPTED`.
4. Check your work:

   ```bash
   python course.py test 76
   ```

5. Now prove that the tests can fail. Take ` AND status = 'waiting'` out of your `UPDATE`, and run them again. Put it back.
6. Add a line `UMOJA_CALLBACK_SECRET=` with a new random text to `.env`, as yesterday. Then open **two** terminals. The second one is Halima's phone:

   ```bash
   python course.py serve 76
   python course.py run 76 pretend_mpesa.py
   ```

   Pay in the browser, and answer on "the phone". Try `t`, for a callback that comes two times, and `w`, for a wrong amount.

**What the pretend M-Pesa leaves out.** The real one wants you to log in first, with a key and a token, and to send a password made from your shortcode and the time. It only reaches addresses on the internet that start with `https`. It hasn't been tried with this code. Safaricom has a practice environment, the *sandbox*: use that first, before any real shilling.

## The kata: Who's Still Waiting?

Sometimes no callback comes at all. In `kata.py`, `forgotten(waiting, now)` returns the requests that have waited longer than ten minutes, the oldest first, so that a person can look them up.

## When you're stuck

- **`KeyError: 'CallbackMetadata'`**: this payment failed. Look at `ResultCode` first, and return before you ask for the items.
- **`KeyError: 'Value'`**: one item has no value. Use `item.get("Value")`.
- **It's paid, but your code says it isn't**: `"0" == 0` is `False`. Turn the code into a number with `int(...)` first.
- **`sqlite3.OperationalError: database is locked`**: a connection has started to write, and never finished. Do all writing inside `with db:`.
- **The status stays `waiting`**: did you answer on "the phone"? Is there a warning in the website's terminal?
- **`M-Pesa can't be reached right now.`**: the pretend M-Pesa isn't running in the second terminal.

## Check yourself

1. The website asked M-Pesa, and got a CheckoutRequestID. Has Halima paid?
2. A callback comes with the right CheckoutRequestID, and KES 5 instead of 500. What do you do, and what do you answer?
3. Mama Atieno typed the M-Pesa message in by hand. Then the callback for the same payment comes. Which line in `schema.sql` saves you?

<details>
<summary>Answers</summary>

1. No. M-Pesa has only agreed to ask her. Only a callback with `ResultCode` 0 means money.
2. Mark it `check`, count nothing, and write it in the log. The answer is 200 and "Accepted", as always.
3. `code TEXT UNIQUE` in `payments`. The second payment with the same code is refused, the transaction is undone, and the request becomes `check`.

</details>

## Sources

- [Safaricom: the Daraja developer portal](https://developer.safaricom.co.ke/)
- [SQLite: transactions](https://sqlite.org/lang_transaction.html)
- [Python documentation: `hmac.compare_digest`](https://docs.python.org/3/library/hmac.html)
