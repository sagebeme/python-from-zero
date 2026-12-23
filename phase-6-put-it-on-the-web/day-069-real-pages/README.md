# Day 69: Real Pages

## The brief

You showed Mama Atieno your app. She saw `{"number":5,"name":"Halima Yusuf"}`, and gave the laptop back. JSON is for programs. She wants a page with a heading, a table, and names she can touch.

A page is HTML, which you read on Day 61. Today you write it, with gaps in it that Python fills.

## What you'll use

You could build a page with f-strings. It gets ugly fast, and it's dangerous, as you'll see below. A **template** is an HTML file with gaps. **Jinja2** is the package that fills them:

```python
from jinja2 import Template

row = Template("<li>{{ name }} saved {{ amount }}</li>")
print(row.render(name="Halima", amount=500))
```

```output
<li>Halima saved 500</li>
```

There are two kinds of brackets:

- `{{ ... }}` **shows** something: a name, `member.name` or `member["name"]` (the same thing in a template), or `amount | kes`, which sends the amount through a function called `kes` first. Such a function is a **filter**.
- `{% ... %}` **does** something: a loop or a decision. HTML has no indentation rule, so you say where it ends:

```python
from jinja2 import Template

page = Template("{% for name in names %}<li>{{ name }}</li>{% else %}<p>Nobody yet.</p>{% endfor %}")
print(page.render(names=["Halima", "Kevin"]))
print(page.render(names=[]))
```

```output
<li>Halima</li><li>Kevin</li>
<p>Nobody yet.</p>
```

You can use `{% if names %} ... {% else %} ... {% endif %}` too.

### One frame for all pages

Every page needs the same top. So `base.html` has the frame, with named holes: `{% block content %}{% endblock %}`. Another page starts with `{% extends "base.html" %}` and says what goes in each hole. Change the frame once, and all pages change. Open `templates/base.html` now, and find its two holes. The line with `viewport` makes the page fit a phone.

### In the app

```python
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")


@app.get("/hello", response_class=HTMLResponse)
def hello(request: Request):
    return templates.TemplateResponse(request, "members.html", {"members": [], "total": 0})
```

`TemplateResponse` wants three things: the request (FastAPI gives it to you when you ask for it like this), the name of the file, and a dictionary with the values for the gaps.

Looks go in a separate file, `static/style.css`. **Static** files are sent as they are, with nothing filled in. The line with `app.mount` in `app.py` does that. The style sheet is finished, and you'll keep it until Day 78.

### A name that is a program

Somebody joins with the name `<script>steal()</script>`. If you paste it into a page, the browser doesn't show it. It *runs* it, on the phone of everybody who opens the list. This is called **cross-site scripting**, or XSS.

The cure is **escaping**: `<` becomes `&lt;`, which a browser shows as `<` and never reads as HTML. In files that end in `.html`, `Jinja2Templates` does this for every `{{ }}`. You only have to leave it on. If you ever see `| safe` in somebody's template, ask what it lets through.

## Predict first

```python
from html import escape

name = "Ouma & <b>Sons</b>"
print(f"<p>{name}</p>")
print(f"<p>{escape(name)}</p>")
```

<details>
<summary>What it prints, and what a browser shows</summary>

```output
<p>Ouma & <b>Sons</b></p>
<p>Ouma &amp; &lt;b&gt;Sons&lt;/b&gt;</p>
```

For the first, a browser shows "Ouma & **Sons**": the name changed the page. For the second it shows `Ouma & <b>Sons</b>`, exactly as it was typed.

</details>

## Steps

1. `app.py`, `kes(amount)`: 12500 becomes `KES 12,500`. The line under it makes it a filter for the templates.
2. `app.py`, `GET /`: show `members.html` with `members` and `total`. Then finish `templates/members.html`: a table with a row for each member, the name as a link to `/members/5`, the savings through the filter, and the total under the table. When there are no members, no table, but `No members yet.`
3. `app.py`, `GET /members/{number}`: show `member.html` with `member`. No such member: a 404, as on Day 67. Then write the whole of `templates/member.html`: it starts from `base.html`, and the name is both the title and the `<h1>`.
4. Look at it, also in a narrow window. Then check your work:

   ```bash
   python course.py serve 69
   python course.py test 69
   ```

   After a change in a template, load the page again in the browser. The app itself doesn't need a restart.

A table row looks like this. `class="money"` puts the amounts on the right, under each other:

```text
<tr>
  <td><a href="/members/5">Halima Yusuf</a></td>
  <td class="money">KES 12,500</td>
</tr>
```

## The kata: Escape It Yourself

In `kata.py`, write `escape(text)` with `replace` (Day 25). Five characters have to change: the docstring lists them. The order matters. Try `&lt;` as a test: somebody typed exactly those four characters, and wants to see them.

## When you're stuck

- **`jinja2.exceptions.TemplateNotFound`**: the file must be in `templates/`, and its name spelled the same.
- **`jinja2.exceptions.TemplateSyntaxError: Encountered unknown tag 'endblock'`** or **`Unexpected end of template`**: a `{% for %}`, `{% if %}` or `{% block %}` isn't closed, or they're closed in the wrong order.
- **An empty place where a value should be**: Jinja2 shows nothing for a name it doesn't know. Compare the name in the template with the one in the dictionary.
- **The page has no colours**: open `http://127.0.0.1:8000/static/style.css`. If that's a 404, look at `app.mount`. If it works, your page doesn't start with `{% extends "base.html" %}`.
- **The text between `{#` and `#}` isn't on the page**: that's right. It's a comment in a template, and the browser never gets it.

## Check yourself

1. Why does the escaping belong in the template, and not where the name is saved?
2. You want a new link at the top of every page. How many files do you change?
3. What's the difference between `{{ total }}` and `{% total %}`?

<details>
<summary>Answers</summary>

1. The name itself isn't dangerous. It's only dangerous inside HTML. In a text message or in Excel, `&amp;` would be wrong. So keep what was typed, and escape it where it becomes HTML.
2. One: `base.html`.
3. The first shows the value of `total`. The second is an error: `{% %}` is for `for`, `if`, `block` and the like.

</details>

## Sources

- [Jinja: template designer documentation](https://jinja.palletsprojects.com/en/stable/templates/)
- [FastAPI: templates](https://fastapi.tiangolo.com/advanced/templates/)
- [MDN: structuring content with HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content)
