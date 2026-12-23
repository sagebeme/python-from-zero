# Day 61: Read a Web Page

## The brief

Umoja buys tea, sugar and milk for its meetings. Every month Njeri opens the page of Jamii Wholesalers (a made-up shop) and copies the prices into her notebook. The shop has no API. It has a page, made for eyes.

A program can read a page too. But being able to is not the same as being allowed to. "And what if they don't want it?" asks Mzee Ouma. Today you learn to read a page, and how to ask first.

## What you'll use

A web page is text in **HTML**. It's made of **elements**: a start, something inside, and an end. Elements sit inside each other, like boxes.

```text
<table id="prices">
  <tr><td>Sugar</td><td>2 kg</td><td>KES 320</td></tr>
</table>
```

`table` is a table, `tr` a row, `td` a cell, `th` a heading cell, and `a` a link. An element can have **attributes**, like `id="prices"`. An `id` is meant to be used once on a page, so it's a good handle.

Don't take HTML apart with `split` or `re`. One extra space or line, and it breaks. The package **BeautifulSoup** reads it the way a browser does. You install it as `beautifulsoup4` and import it from `bs4`:

```python
from bs4 import BeautifulSoup

html = "<table id='prices'><tr><td><b>Sugar</b></td><td>\n KES 320 </td></tr></table><p>Karibu</p>"
soup = BeautifulSoup(html, "html.parser")
for cell in soup.select("#prices td"):
    print(cell.get_text(strip=True))
```

```output
Sugar
KES 320
```

- **`select`** takes a **CSS selector**, a short way to say which elements you want, and gives a list. `td` means all cells. `#prices` means the element with that `id`. `#prices td` means cells somewhere inside it. `a[href]` means links that have an `href`.
- **`get_text(strip=True)`** gives the text without the tags and the spaces around it.
- **`"html.parser"`** is the reader that comes with Python.

Getting data out of pages like this is called **web scraping**.

**Ask first: `robots.txt`.** Many sites have a file at `/robots.txt` that says what programs should leave alone. Python can read it:

```python
from urllib.robotparser import RobotFileParser

rules = RobotFileParser()
rules.parse(["User-agent: *", "Disallow: /customers"])
print(rules.can_fetch("UmojaPriceReader", "http://jamii.example/prices.html"))
print(rules.can_fetch("UmojaPriceReader", "http://jamii.example/customers"))
```

```output
True
False
```

`User-agent: *` means "every program". `robots.txt` isn't a lock. It's a sign on the door, and decent people read signs.

**What you may and may not collect.** Before you point a program at somebody's site, check:

1. **Is there an API or a file to download?** Use that. It's easier for both sides.
2. **`robots.txt` and the terms of use.** If either says no, it's no. You can write and ask for permission.
3. **People.** Names, phone numbers and photos are **personal data**, also when anybody can see them. Laws such as Kenya's Data Protection Act protect them. "It was on the internet" isn't a reason to collect them.
4. **Other people's work.** Prices are facts. Articles and pictures belong to somebody. Copying them to your own site is a different matter from reading them.
5. **Be a quiet guest.** Say who you are in the `User-Agent` header, go slowly (`Crawl-delay: 2` asks for 2 seconds between pages), and don't fetch the same page again and again: save it (Day 60).

## Predict first

```python
from bs4 import BeautifulSoup

html = """
<ul id="food"><li>Tea</li><li>Sugar</li></ul>
<ul id="tools"><li>Pen</li></ul>
"""
soup = BeautifulSoup(html, "html.parser")
print(len(soup.select("li")))
print(len(soup.select("#food li")))
print(len(soup.select("#drinks li")))
```

<details>
<summary>What it prints</summary>

```output
3
2
0
```

Nothing found is an empty list and not an error. So when a site changes its page, your program may go on happily with nothing. Always check that you found as much as you expected.

</details>

## Steps

Open `prices.html` in your **editor** first, not only in the browser. Look at the two tables, the heading row, and the price that isn't a number.

1. `shop.py`, `read_prices(html)`: return an `Item` for each row of the table `prices`. The heading row has no `td`, so skip it. `"KES 1,150"` becomes `1150`, and `"sold out"` becomes `None`.
2. `allowed(robots, url)`: `True` when the text of a `robots.txt` lets our `AGENT` read this address. `parse` wants a list of lines.
3. `get_page(site, path)`: ask for `/robots.txt` first. With a 404 there are no rules. With another bad status, stop. If the rules say no, raise a `PermissionError` and don't ask for the page. Send `headers={"User-Agent": AGENT}` with every request.
4. Check your work. Then start the shop's site in a **second terminal**, and visit it:

   ```bash
   python course.py test 61
   python course.py run 61 server.py
   python course.py run 61 shop.py
   ```

## The kata: Where Can I Go from Here?

In `kata.py`, `links(html, page)` returns the links on a page as full addresses. `page` is the page's own address. Links are often short, like `delivery.html`. `urljoin(page, "delivery.html")` makes them complete, and `urldefrag(address).url` takes off a part after `#`. Keep each address once, in order, and only those on the same site (compare the `netloc` of `urlsplit`).

## When you're stuck

- **`ModuleNotFoundError: No module named 'bs4'`**: is your `.venv` switched on? The package is called `beautifulsoup4` when you install it (Day 38).
- **`ValueError: not enough values to unpack`**: a row doesn't have three `td` cells. It's the heading row, or a row of the other table.
- **`select` finds nothing, but I can see it in the browser**: some pages are filled in later by JavaScript, a language that runs in the browser. `requests` gets only the first HTML. Print it and search in it. Often there's an API behind such a page.
- **`AttributeError: 'NoneType' object has no attribute 'get_text'`**: `select_one` found nothing and gave `None`.
- **`ValueError: invalid literal for int()`**: a comma, a space or `sold out` is still in the text.

## Check yourself

1. `robots.txt` allows everything. May you collect the names of all the customers?
2. Why does the program tell the shop its name?
3. Your program worked for months. Today it returns an empty list. What's the most likely reason?

<details>
<summary>Answers</summary>

1. No. `robots.txt` is only one of the questions. These are people, and nobody asked them.
2. So the owner can see who's visiting, and can object. A program that pretends to be a browser has something to hide.
3. The shop changed its page. A page is made for people and can change on any day without a warning. That's the price of scraping, and one more reason to prefer an API.

</details>

## Sources

- [BeautifulSoup documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Python documentation: `urllib.robotparser`](https://docs.python.org/3/library/urllib.robotparser.html)
- [RFC 9309: the rules for `robots.txt`](https://www.rfc-editor.org/rfc/rfc9309.html)
- [Office of the Data Protection Commissioner, Kenya](https://www.odpc.go.ke/)
