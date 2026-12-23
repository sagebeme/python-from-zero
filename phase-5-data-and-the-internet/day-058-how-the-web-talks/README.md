# Day 58: How the Web Talks

## The brief

Kevin wants to see the next meeting's date on his phone, without calling Njeri. "Put it on the internet," he says. Everybody nods. Then Halima asks: "What happens when I open a page? Who's talking to whom?"

It's a good question, and the answer is shorter than you'd think. Two programs send each other text, in a fixed form. Today you write both of them. No internet is needed: they talk to each other inside your computer.

## What you'll use

The program that asks is the **client**: a browser, an app, or your Python program. The one that answers is the **server**. The form they follow is called **HTTP**. The client sends a **request**:

```text
GET /hello?name=Halima HTTP/1.1
Host: 127.0.0.1:8058
```

The server sends back a **response**:

```text
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 15

Karibu, Halima!
```

- **The method** comes first. `GET` asks for something and changes nothing. `POST` sends something, such as a form or a payment.
- **The headers** are notes about the message, one on each line: `Name: value`. `Content-Type` says what kind of thing the answer is. A browser shows `text/html` as a page, and `text/plain` as it is.
- **The body** comes after an empty line. It's the thing itself.
- **The status code** says how it went. Look at the first digit:

| Code | Meaning | Examples |
|---|---|---|
| 2xx | fine | 200 OK, 201 Created |
| 3xx | look elsewhere | 301 Moved Permanently |
| 4xx | the client made a mistake | 400 Bad Request, 404 Not Found |
| 5xx | the server made a mistake | 500 Internal Server Error |

**A URL is an address with parts.** `urllib.parse` takes it apart:

```python
from urllib.parse import parse_qs, urlsplit

parts = urlsplit("http://127.0.0.1:8058/hello?name=Mama%20Atieno&lang=sw")
print(parts.scheme, parts.hostname, parts.port, parts.path)
print(parse_qs(parts.query))
```

```output
http 127.0.0.1 8058 /hello
{'name': ['Mama Atieno'], 'lang': ['sw']}
```

- **The host** is which computer. `127.0.0.1` always means "this one here", and so does the name `localhost`.
- **The port** is which program on that computer, like a room number in a building.
- **The query** comes after `?`: names and values, with `&` between them. A space can't be in a URL, so it travels as `%20`. The values come in lists, because a name may come twice.

**Asking from Python.** `urllib.request.urlopen(url)` sends a `GET`. This example starts today's server beside itself, in a **thread** (a second worker in the same program), and asks it something:

```python
import threading
from urllib.request import urlopen

from server import make_server

server = make_server(0)
threading.Thread(target=server.serve_forever, daemon=True).start()

with urlopen(f"http://127.0.0.1:{server.server_port}/next-meeting", timeout=10) as response:
    print(response.status, response.headers["Content-Type"])
    print(response.read())
```

```output
200 text/plain; charset=utf-8
b'2027-01-09 14:00'
```

The `b` in front means **bytes**, the raw form in which everything travels. `.decode("utf-8")` turns bytes into text (Day 29).

For 400 and above, `urlopen` raises an `HTTPError`. That error is also a response: it has a `status`, `headers` and `read()`, like any other.

## Predict first

```python
from urllib.parse import urlsplit

parts = urlsplit("https://umoja.example/members?sort=name#halima")
print(parts.path)
print(parts.query)
print(parts.port)
```

<details>
<summary>What it prints</summary>

```output
/members
sort=name
None
```

There's no port in the address, so you get `None`. The client then uses the usual one: 443 for `https`, 80 for `http`. The part after `#` is for the browser only, to jump to a place on the page. It's never sent to the server.

</details>

## Steps

1. `server.py`, `answer(address)`: return the status, the content type and the text for each address in the docstring. Use `urlsplit`, so that `/next-meeting?from=njeri` works too. The rest of the file is ready.
2. Start your server. It runs until you stop it, so it needs a terminal of its own:

   ```bash
   python course.py run 58 server.py
   ```

   Open <http://127.0.0.1:8058> in your browser, then try `/hello?name=Halima` and `/loans`. Watch the terminal: each request writes a line. After a change in `server.py`, stop it with Ctrl+C and start it again.
3. `client.py`: write `take_apart(url)`, `explain(status)` and `get(url)`. For a 404, `get` returns the answer like any other.
4. Leave the server running. In a **second** terminal:

   ```bash
   python course.py run 58 client.py
   python course.py test 58
   ```

   The tests start their own servers, so they work with yours switched off.

## The kata: Read the Envelope

In `kata.py`, `read_request(text)` takes a raw request apart into `method`, `path`, `headers` and `body`. In HTTP each line ends with `\r\n`, and the first **empty** line ends the headers. A header's value may have a `:` in it, and the body may have empty lines of its own. `partition` (it cuts at the first match only) helps with both.

## When you're stuck

- **`URLError` with `Connection refused`** (on Windows: `actively refused it`): no program is listening at that port. Start `server.py` in another terminal.
- **`OSError: ... Address already in use`** (on Windows: `Only one usage of each socket address`): the server is already running somewhere. Find that terminal and press Ctrl+C.
- **The browser says it can't open the page**: check that the address begins with `http://`, not `https://`. Your small server doesn't speak `https`.
- **My change does nothing**: the server still runs the old code. Stop it and start it again.
- **`HTTP Error 404: Not Found` stops the program**: catch `urllib.error.HTTPError` in `get`. It's a kind of `URLError`, so if you catch both, put `HTTPError` first.

## Check yourself

1. You see a 404. Is the server down?
2. Can people on the internet open `http://127.0.0.1:8058` and see your page?
3. Should `GET /pay?amount=500` record a payment?

<details>
<summary>Answers</summary>

1. No. It's up, and it answered: there's nothing at that address. If it were down, you'd get no status at all.
2. No. For everybody, `127.0.0.1` is their own computer. Getting your page onto the internet is Day 77.
3. No. `GET` is for looking. Browsers may load an address twice, or before you've even clicked on it. Anything that changes something is a `POST`.

</details>

## Sources

- [MDN: an overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
- [MDN: HTTP status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
- [Python documentation: `http.server`](https://docs.python.org/3/library/http.server.html)
- [Python documentation: `urllib.request`](https://docs.python.org/3/library/urllib.request.html)
