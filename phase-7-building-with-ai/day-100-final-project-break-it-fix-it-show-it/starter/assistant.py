"""The Umoja assistant: rules with their source, the member's own numbers, limits, and an honest "I don't know"."""

import re
from dataclasses import dataclass, field

import openai
from limits import Budget
from lookup import TOOLS, run_tool
from members import Member
from openai import OpenAI
from search import search

SYSTEM = """You help the members of Umoja, a savings group in Kisumu. Answer in one or two short sentences.
For the rules, use only the rules in the message, and write the rule's number after each fact, like [4].
For the member's own money, use the tools. Never do sums yourself. If you can't answer from these, say so."""
DONT_KNOW = "I don't know. Please ask Njeri or Mama Atieno."
USED_UP = "You've asked a lot today. Please come back tomorrow."
NOT_NOW = "I can't answer just now. Please try again in a few minutes."


@dataclass
class Reply:
    """What the member sees: the text and the rules it names. `why` says why the assistant refused, for the log."""

    text: str
    sources: list[dict] = field(default_factory=list)
    why: str = ""


def amounts(text: str) -> set[int]:
    """Return the numbers of three or more digits in a text, so 4,500 and 13500 but not 10. Ready-made."""
    return {int(n.replace(",", "")) for n in re.findall(r"\d[\d,]*\d", text) if len(n.replace(",", "")) >= 3}


def check(text: str, question: str, rules: list[dict], results: list[str]) -> Reply:
    """Return the model's text as a Reply, with the rules it names."""
    named = {int(n) for n in re.findall(r"\[(\d+)\]", text)}
    return Reply(text, [rule for rule in rules if rule["number"] in named])


class Assistant:
    """Answers one member's question at a time. It never changes anything in the book."""

    def __init__(self, client: OpenAI, model: str, index: dict, minimum: float = 0.3, max_steps: int = 200):
        self.client = client
        self.model = model
        self.index = index
        self.minimum = minimum
        self.max_steps = max_steps

    def ask(self, member: Member, question: str, budget: Budget) -> Reply:
        """Answer a question. This never raises for trouble with the AI: it returns a Reply that says what to do.

        1. An empty budget: Reply(USED_UP, why="budget"), without asking the AI anything.
        2. Search, and keep the rules that score at least `minimum`.
        3. The loop (Day 94), at most `max_steps` requests, each with TOOLS.
        4. No steps left: Reply(DONT_KNOW, why="too many steps").
        5. An openai.OpenAIError anywhere: Reply(NOT_NOW, why="AI is down").
        """
        if budget.empty:
            return Reply(USED_UP, why="budget")
        try:
            return self._answer(member, question, budget)
        except openai.OpenAIError:
            return Reply(NOT_NOW, why="AI is down")

    def _answer(self, member: Member, question: str, budget: Budget) -> Reply:
        """Do points 2 to 4 of ask()."""
        rules = [rule for rule in search(self.client, self.index, question) if rule["score"] >= self.minimum]
        lines = "\n".join(f"[{rule['number']}] {rule['text']}" for rule in rules)
        messages = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": f"Rules:\n{lines or '(none fits)'}\n\nQuestion: {question}"},
        ]
        results = []
        for _ in range(self.max_steps):
            answer = self.client.chat.completions.create(model=self.model, messages=messages, tools=TOOLS)
            budget.add(answer.usage.total_tokens if answer.usage else 0)
            reply = answer.choices[0].message
            if not reply.tool_calls:
                return check(reply.content or "", question, rules, results)
            messages.append(reply.model_dump(exclude_none=True))
            for call in reply.tool_calls:
                result = run_tool(member, call.function.name, call.function.arguments)
                if any(tool["function"]["name"] == call.function.name for tool in TOOLS):
                    results.append(result)
                messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
        return Reply(DONT_KNOW, why="too many steps")
