# Day 74: What May You See?

## The brief

Halima logged in and saw her own page, at `/members/5`. Then she did what anybody would do. She changed the 5 into a 4, and there was Kevin's page, with every fine.

Logging in answers "who are you?". It doesn't answer "may you see this?". Those are two questions, and forgetting the second is one of the most common mistakes on the web.

## What you'll use

### Two kinds of no

- **403** means: I know who you are, and you may not.
- **404** means: there's no such thing.

Somebody who isn't logged in gets neither. They're sent to the login page, as yesterday.

There's a trap. Suppose Halima gets a 403 for `/members/4` and a 404 for `/members/99`. Then she can find out who exists. So check the permission **first**, and look in the database afterwards. Then she gets a 403 for both.

### A dependency that needs another one

`current_member` finds out who's asking. `current_treasurer` starts from there:

```python
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()


def role(name: str = "nobody") -> str:
    return {"atieno": "treasurer", "halima": "member"}.get(name, "none")


def treasurer_only(who: Annotated[str, Depends(role)]) -> str:
    if who != "treasurer":
        raise HTTPException(status_code=403, detail="Only the treasurer may do this.")
    return who


@app.get("/book")
def book(who: Annotated[str, Depends(treasurer_only)]) -> str:
    return "the whole book"


client = TestClient(app)
print(client.get("/book?name=atieno").status_code, client.get("/book?name=halima").status_code)
```

```output
200 403
```

(A name in the address is no login. It only keeps the example short.) A route that asks for the treasurer can't forget the check, because without it there's no treasurer to get. The best check is one you can't leave out.

And the menu? You may hide the link to the treasurer's page from other members. That's friendly, but it isn't a lock. Anybody can type an address.

### A form that isn't yours

Mama Atieno is logged in. In another tab she opens a page about recipes. Hidden in that page is a form that points to `http://umoja.example/treasurer/fines`, and a script that sends it. Her browser adds her cookie, as it always does. To your server it looks like her.

This is **CSRF**, cross-site request forgery: another site sends a form in her name. Browsers stop many of these cases by themselves, because our cookie says `samesite=lax`. That's one lock. OWASP advises a second one:

1. The server makes up a secret word for this visit, and keeps it in the session.
2. Each of our forms has that word in a hidden box: `<input type="hidden" name="csrf" value="...">`.
3. When a form comes in, both words must be the same.

The recipe page can send a form, but it can't read ours. So it doesn't know the word.

A dependency can do the check for a route that doesn't need its result. Then it goes in the decorator:

```text
@app.post("/logout", dependencies=[Depends(check_csrf)])
```

## Predict first

Halima is a member, and member 99 doesn't exist. Which status does each request get?

```text
Halima   GET  /members/5
Halima   GET  /members/99
Atieno   GET  /members/99
nobody   GET  /members/5
Atieno   POST /treasurer/fines   without the csrf word
```

<details>
<summary>The answers</summary>

`200`, `403`, `404`, `303` (to the login page), `403`.

Halima's 99 is a 403, because we never look whether it exists. Mama Atieno may see everybody, so for her the honest answer is a 404.

</details>

## Steps

Your files are `security.py` and `app.py`, and one line in `templates/treasurer.html`. The login from yesterday is there. The table `logins` has a new column: `role`, which is `member` or `treasurer`.

1. `security.py`, `csrf_token(request)`: give back the word that's in the session. If there's none yet, make one with `secrets.token_urlsafe()` and keep it there.
2. `security.py`, `check_csrf`: a 403 when the word from the form isn't the one in the session. No word in the session is a no as well. Now you can log in.
3. `security.py`, `current_treasurer`: hand on the member when they're the treasurer. Else a 403.
4. `app.py`, `member_page`: for the member and for the treasurer. The order of the checks matters.
5. `app.py`, `GET /treasurer` and `POST /treasurer/fines`, and the hidden box in the template.
6. Check your work. Then give two people a login, and try to be nosy:

   ```bash
   python course.py test 74
   python course.py run 74 add_login.py 0700000101 --treasurer
   python course.py run 74 add_login.py 0700000105
   python course.py serve 74
   ```

## The kata: No by Default

In `kata.py`, `allowed(role, action)` looks in a table who may do what. An action that isn't in the table is forbidden for everybody. So when somebody adds a new page and forgets the rules, the page is closed, and not open.

## When you're stuck

- **Every form gives `This form is too old, or not ours`**: does the form have the hidden box? Is `csrf` in the page's source (right click, "View page source")? Do you *store* the new word in `request.session`?
- **It worked, and after a restart the first form is refused**: the key is new, so the old session is worth nothing. Load the page again.
- **`TypeError: comparing strings with non-ASCII characters is not supported`**: `compare_digest` wants bytes for that. Use `.encode()` on both sides.
- **The treasurer gets a 403 on Kevin's page**: you compare only the ids. The treasurer may see all of them.
- **422 for the fine**: `member_id` and `amount` must be the names of the boxes in the form.

## Check yourself

1. You removed the link to `/treasurer` from Halima's menu. Is the page safe?
2. Why does the recipe page not know the secret word?
3. A `GET` never needs the csrf word. What must be true of your `GET` routes for that to be safe?

<details>
<summary>Answers</summary>

1. No. She can type the address, or send the form without a browser. Only a check on the server is a lock.
2. A page from another site can send a form to yours, but the browser doesn't let it read your pages. The word is only in your pages.
3. They may only show things, and never change anything. A `GET` that deletes something can be started by a picture on a strange page.

</details>

## Sources

- [OWASP: authorization cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [OWASP: cross-site request forgery prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [MDN: 403 Forbidden](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/403)
