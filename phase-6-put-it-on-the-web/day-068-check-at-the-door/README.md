# Day 68: Check at the Door

## The brief

Njeri now sends payments to your app from her own little program. On Saturday she sent `"amount": "five hundred"`, then an amount of 0, then a payment of the kind `contributoin`. She makes honest mistakes, like everybody.

You could write an `if` for each of these. On Day 34 you did. Today you describe what a good payment looks like, once, and the door checks every visitor against that description.

## What you'll use

Yesterday people asked for things with `GET`. To *send* something, a program uses `POST`, and puts JSON in the **body** of the request (Day 58).

**Pydantic** is a package that came along with FastAPI. You describe your data as a class, and it checks the data for you. It looks like a dataclass (Day 48), but it really looks at the types:

```python
from pydantic import BaseModel, ValidationError


class Loan(BaseModel):
    member_id: int
    amount: int
    reason: str = "not said"


print(Loan(member_id=5, amount="3000"))
try:
    Loan(member_id=5, amount="a lot")
except ValidationError as error:
    print(error.errors()[0]["loc"], error.errors()[0]["type"])
```

```output
member_id=5 amount=3000 reason='not said'
('amount',) int_parsing
```

- `reason` has a default, so it may be left out. The other two may not.
- The text `"3000"` became the number `3000`. Pydantic changes a value when nothing gets lost. `"a lot"` can't become a number, so it raises a `ValidationError`.

**More than a type.** `Annotated` ties an extra rule to a type:

```python
from typing import Annotated, Literal

from pydantic import BaseModel, Field


class Loan(BaseModel):
    amount: Annotated[int, Field(gt=0, le=30000)]
    months: Literal[1, 2, 3]
    guarantor: Annotated[str | None, Field(pattern=r"^07[0-9]{8}$")] = None


print(Loan(amount=3000, months=3))
```

```output
amount=3000 months=3 guarantor=None
```

- `gt` means greater than, `le` means less than or equal. `ge` and `lt` exist too.
- `Literal` lists the only values that are allowed.
- `pattern` is a regular expression (Day 41). `^` and `$` make sure that the whole text fits.

**In a route**, use the class as the type of a parameter. FastAPI reads the body, checks it, and hands you a finished `Loan`:

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Loan(BaseModel):
    member_id: int
    amount: int


@app.post("/loans", status_code=201)
def ask(loan: Loan) -> dict[str, int]:
    return {"with_interest": loan.amount + loan.amount // 10}
```

If the body is wrong, your function never runs. The sender gets a **422** with a list of every mistake, and where it is. **201** means "created": use it when something new was made.

**The way out needs a check too.** Our member has a phone number, and that's nobody's business. With `response_model=PublicMember`, FastAPI sends only the fields of `PublicMember`, even when your function returns more. It works like a list of guests: what isn't on it stays inside.

`loan.model_dump()` turns a model into a dictionary. `Payment(id=1, **new.model_dump())` therefore copies all fields into another model and adds the `id` (`**` unpacks a dictionary into named arguments).

## Predict first

```python
from pydantic import BaseModel, ValidationError


class Fine(BaseModel):
    amount: int


for amount in [50, "50", 50.0, 50.5]:
    try:
        print(Fine(amount=amount))
    except ValidationError:
        print("refused")
```

<details>
<summary>What it prints</summary>

```output
amount=50
amount=50
amount=50
refused
```

`50.0` is a whole number that happens to have a dot, so nothing gets lost. From `50.5` half a shilling would have to disappear. Pydantic doesn't round money behind your back.

</details>

## Steps

Everything is in `app.py`. The members and the empty list `PAYMENTS` are there.

1. Fill in the class `NewPayment`: `member_id`, `amount` above 0, `kind` (one of the five in the comment) and `code` (10 capital letters and digits, or left out).
2. `Payment` starts from `NewPayment` (inheritance, Day 50), so it has those four fields already. Add the `id`.
3. Fill in `PublicMember`: only `id` and `name`. Then write `GET /members/{member_id}` with it. No such member: 404, `There is no member with that number.`
4. Write `POST /payments`. No such member: the same 404. Else give the payment the next number (1 for the first), add it to `PAYMENTS` as a dictionary, and return it with status 201.
5. Check your work. Then start the app, open `/docs`, choose `POST /payments`, click **Try it out**, and send all of Njeri's mistakes:

   ```bash
   python course.py test 68
   python course.py serve 68
   ```

## The kata: In Words

The 422 answer is made for programs. People want a sentence. In `kata.py`, `in_words(errors)` gets the list that stands under `"detail"`. Each mistake has a `loc` (where) and a `msg` (what). Leave out the first piece of `loc`, which says `body`.

`{"loc": ["body", "amount"], "msg": "Field required"}` becomes `amount: Field required`.

## When you're stuck

- **`Input should be a valid dictionary or object to extract fields from`**: the body must be JSON like `{"amount": 500}`, not a bare number or text.
- **422, and the mistake is in `["query", "new"]`**: FastAPI looks for `new` in the address. The parameter's type isn't a `BaseModel` class.
- **`code` is "required", though it says `| None`**: `| None` only means that `None` is allowed. To leave it out, it needs a default: `= None`.
- **The phone number still shows**: did you put `response_model=PublicMember` in the decorator?
- **A code of 11 letters gets in**: the pattern needs `^` in front and `$` at the end.

## Check yourself

1. Member 99 doesn't exist. Why is that a 404 that you write yourself, and not a 422 from Pydantic?
2. Your function returns a dictionary with `name` and `phone`. The response model has only `name`. What does the visitor get?
3. The list `PAYMENTS` is empty again after each restart. Why?

<details>
<summary>Answers</summary>

1. Pydantic checks the *form* of the data. 99 is a fine whole number. Whether that member exists, only your data knows.
2. Only `name`. The rest is dropped on the way out.
3. It's a list in the program's memory, and that's gone when the program stops. On Day 71 it moves to a database.

</details>

## Sources

- [FastAPI: request body](https://fastapi.tiangolo.com/tutorial/body/)
- [FastAPI: response model](https://fastapi.tiangolo.com/tutorial/response-model/)
- [Pydantic: fields](https://pydantic.dev/docs/validation/latest/concepts/fields/)
