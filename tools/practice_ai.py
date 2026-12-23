"""The practice AI: a small web server that answers like an AI service, with prepared answers.

It speaks the same language as Ollama, OpenAI and Gemini's compatible address ("Chat Completions"), so a program
written for it works with a real model after changing three settings. It isn't intelligent. It exists so that every
lesson and every test works without a key, a download or the internet.

Two ways to use it:

- course.py run: answers come from the day's practice_ai.json, a list of rules tried in order:
      {"when": "loan", "reply": "You can borrow three times your savings."}
      {"when": "balance", "tool": {"name": "get_balance", "arguments": {"member": "Halima"}}}
      {"role": "tool", "reply": "The record says: {last}"}
  "when" is a pattern looked for in the last message, "system" one looked for in the instructions, and "role" the
  last message's role ("user" if left out). {last} is the last message's text.
- tests: ai.say("..."), ai.call("tool", x=1), ai.fail(429), ai.cut("..."), ai.slow(2, "...") queue what comes next,
  and ai.requests holds what your program sent.
"""

from __future__ import annotations

import json
import math
import re
import threading
import time
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

DEFAULT = (
    "I'm the practice AI, and I have no prepared answer for that. Try the questions in the lesson, "
    "or connect a real model (Day 81)."
)
# Words with one meaning get one number, so that "borrow" is close to "loan", as with a real embedding model.
SAME_MEANING = [
    {"loan", "loans", "borrow", "borrowed", "borrowing", "lend", "mkopo", "credit"},
    {"late", "lateness", "delay", "delayed", "overdue", "tardy", "chelewa"},
    {"fine", "fines", "penalty", "penalties", "punishment", "faini"},
    {"meeting", "meetings", "meet", "gather", "gathering", "mkutano"},
    {"contribution", "contributions", "contribute", "deposit", "deposits", "savings", "save", "saving", "mchango"},
    {"leave", "leaves", "leaving", "quit", "exit", "resign", "withdraw", "withdraws"},
    {"funeral", "death", "died", "dies", "bereavement", "burial", "msiba"},
    {"sick", "ill", "illness", "hospital", "hospitalised", "medical", "ugonjwa"},
    {"interest", "riba"},
    {"repay", "repaid", "repayment", "payback", "return", "returned"},
    {"vote", "votes", "voting", "elect", "election", "elected", "choose", "chosen"},
    {"join", "joins", "joining", "new", "admission", "admitted"},
    {"money", "cash", "shillings", "ksh", "kes", "pesa"},
    {"chair", "chairperson", "leader", "leaders", "official", "officials"},
]
MEANING = {word: f"group-{n}" for n, words in enumerate(SAME_MEANING) for word in words}
SMALL_WORDS = set(
    "a an and are as at be been before by can do does for from had has have how i if in is it its may me must my no not "
    "of on or our shall so than that the their them then there they this to up was we what when where which who will "
    "with you your much many".split()
)
DIMENSIONS = 256


def embed(text: str) -> list[float]:
    """A list of numbers for a text. Texts that share words, or words with one meaning, get similar lists."""
    numbers = [0.0] * DIMENSIONS
    for word in re.findall(r"[a-z]+|\d+", text.lower()):
        if word not in SMALL_WORDS:
            meaning = MEANING.get(word) or word.removesuffix("s")
            numbers[zlib.crc32(meaning.encode()) % DIMENSIONS] += 1.0
    length = math.sqrt(sum(n * n for n in numbers)) or 1.0
    return [n / length for n in numbers]


def text_of(message: dict) -> str:
    """A message's text. Messages with pictures hold a list of parts."""
    content = message.get("content") or ""
    if isinstance(content, list):
        return " ".join(part.get("text", "") for part in content)
    return content


class PracticeAI:
    """The server. It listens on this computer only, on any free port, until close()."""

    def __init__(self, rules: Path | None = None):
        self.rules = json.loads(rules.read_text(encoding="utf-8")) if rules and rules.is_file() else None
        self.queue: list[dict] = []
        self.requests: list[dict] = []
        self.embedded: list[str] = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                try:
                    outer.answer(self, body)
                except (BrokenPipeError, ConnectionResetError):
                    pass  # the program gave up waiting, which some lessons ask it to

            def do_GET(self):
                models = [{"id": name, "object": "model"} for name in ("practice", "practice-embed")]
                self.send_json(200, {"object": "list", "data": models})

            def send_json(self, status, data, headers=None):
                raw = json.dumps(data).encode()
                self.send_response(status)
                for name, value in {"Content-Type": "application/json", **(headers or {})}.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

            def log_message(self, *args):
                pass

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.server.daemon_threads = True
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}/v1"
        threading.Thread(target=self.server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True).start()

    def settings(self) -> dict[str, str]:
        """The settings a program needs to talk to this server."""
        return {
            "AI_BASE_URL": self.url,
            "AI_API_KEY": "practice",
            "AI_MODEL": "practice",
            "AI_EMBED_MODEL": "practice-embed",
        }

    def close(self) -> None:
        """Stop listening."""
        self.server.shutdown()
        self.server.server_close()

    # What tests queue up, answered in this order.

    def say(self, *texts: str) -> None:
        """Answer the next requests with these texts, one each."""
        self.queue += [{"reply": text} for text in texts]

    def call(self, name: str, **arguments) -> None:
        """Ask the program to use one of its tools."""
        self.queue.append({"tool": {"name": name, "arguments": arguments}})

    def call_raw(self, name: str, arguments: str) -> None:
        """Ask for a tool with this exact text as arguments, for testing broken JSON."""
        self.queue.append({"tool": {"name": name, "arguments": arguments}})

    def fail(self, status: int, times: int = 1, retry_after: int | None = None) -> None:
        """Answer the next requests with an error, like 429 (too many) or 500 (broken)."""
        self.queue += [{"status": status, "retry_after": retry_after}] * times

    def cut(self, text: str) -> None:
        """Answer with a text that stopped because it reached the limit (finish_reason "length")."""
        self.queue.append({"reply": text, "finish": "length"})

    def slow(self, seconds: float, text: str) -> None:
        """Wait before answering."""
        self.queue.append({"reply": text, "wait": seconds})

    # Answering.

    def choose(self, messages: list[dict]) -> dict:
        """The next queued answer, or the first of the day's rules that fits."""
        if self.queue:
            return self.queue.pop(0)
        if self.rules is None:
            return {"status": 400, "message": "The test didn't expect another request to the AI."}
        last = messages[-1]
        system = " ".join(text_of(m) for m in messages if m["role"] in ("system", "developer"))
        for rule in self.rules:
            if (
                rule.get("role", "user") == last["role"]
                and re.search(rule.get("when", ""), text_of(last), re.I | re.S)
                and re.search(rule.get("system", ""), system, re.I | re.S)
            ):
                return rule
        return {"reply": DEFAULT}

    def answer(self, http, body: dict) -> None:
        """Send one answer, in the shape an AI service uses."""
        if http.path.endswith("/embeddings"):
            texts = [body["input"]] if isinstance(body["input"], str) else body["input"]
            self.embedded += texts
            data = [{"object": "embedding", "index": i, "embedding": embed(t)} for i, t in enumerate(texts)]
            used = sum(len(t) // 4 + 1 for t in texts)
            usage = {"prompt_tokens": used, "total_tokens": used}
            http.send_json(200, {"object": "list", "model": body["model"], "data": data, "usage": usage})
            return
        self.requests.append(body)
        rule = self.choose(body["messages"])
        time.sleep(rule.get("wait", 0))
        if "status" in rule:
            message = rule.get("message") or f"The practice AI was told to fail with {rule['status']}."
            wait = {"Retry-After": str(rule["retry_after"])} if rule.get("retry_after") is not None else {}
            http.send_json(rule["status"], {"error": {"message": message, "type": "practice"}}, wait)
            return
        message = {"role": "assistant", "content": None}
        finish = rule.get("finish", "stop")
        if "tool" in rule:
            finish = "tool_calls"
            asked = rule["tool"]["arguments"]
            function = {
                "name": rule["tool"]["name"],
                "arguments": asked if isinstance(asked, str) else json.dumps(asked),
            }
            message["tool_calls"] = [
                {"id": f"call_{len(self.requests)}", "type": "function", "function": function}
            ]
        else:
            message["content"] = rule["reply"].replace("{last}", text_of(body["messages"][-1]))
        read = sum(len(text_of(m)) // 4 + 4 for m in body["messages"])
        wrote = len(message["content"] or json.dumps(message.get("tool_calls"))) // 4 + 1
        usage = {"prompt_tokens": read, "completion_tokens": wrote, "total_tokens": read + wrote}
        common = {"id": f"practice-{len(self.requests)}", "created": int(time.time()), "model": body["model"]}
        if body.get("stream"):
            self.stream(http, common, message, finish, usage, body)
            return
        choice = {"index": 0, "message": message, "finish_reason": finish, "logprobs": None}
        http.send_json(200, {**common, "object": "chat.completion", "choices": [choice], "usage": usage})

    def stream(self, http, common: dict, message: dict, finish: str, usage: dict, body: dict) -> None:
        """Send the answer word by word, as real services do with stream=True."""
        http.send_response(200)
        http.send_header("Content-Type", "text/event-stream")
        http.send_header("Connection", "close")
        http.end_headers()
        http.close_connection = True

        def send(choices, **more):
            data = {**common, "object": "chat.completion.chunk", "choices": choices, **more}
            http.wfile.write(f"data: {json.dumps(data)}\n\n".encode())
            http.wfile.flush()

        for word in re.findall(r"\s*\S+\s*$|\s*\S+", message["content"] or ""):
            send([{"index": 0, "delta": {"role": "assistant", "content": word}, "finish_reason": None}])
            if self.rules is not None:
                time.sleep(0.03)
        send([{"index": 0, "delta": {}, "finish_reason": finish}])
        if (body.get("stream_options") or {}).get("include_usage"):
            send([], usage=usage)
        http.wfile.write(b"data: [DONE]\n\n")
