# Learning with AI tools

An AI chat app can write most of this course's answers in seconds. That makes it a good tutor, and a bad way to skip the work: the point is that *you* can do it afterwards. You don't need an AI tool to finish the course, and you never have to pay for one.

**The short version:** try first, ask for a hint and not the answer, never paste secrets, and don't keep code you can't explain.

This page is about using AI *while you code*. Building programs that use an AI model is [Phase 7](phase-7-building-with-ai/README.md).

## Why try by yourself first

Anthropic, the company that makes the AI called Claude, [tested this](https://www.anthropic.com/research/AI-assistance-coding-skills) in a study published in January 2026. 52 developers, most of them early in their careers, did a small job with a Python library that was new to them. One group could ask an AI, the other couldn't. Then everyone took a quiz. The group with AI got about 50%, and the group without it 67%.

How they used the AI mattered too. People who let it do the work scored under 40% on average. People who asked it to explain things scored 65% or more.

Don't read too much into it. The study was small, it covered one library, and the quiz came straight afterwards. Nobody in it was a beginner. It also can't prove that asking for explanations *causes* better scores: perhaps those people were more curious to begin with.

It does fit how this course works. Give each task a real try, say 15 minutes. Read the error from the bottom up (Day 6), and look at "When you're stuck". Then ask.

## Good questions, and ones that cheat you

| Ask this | Why it helps |
|---|---|
| "Explain this traceback in plain words. Don't fix my code." | you learn to read the next one yourself |
| "Here's my code and what I expected. Give me one hint, not the answer." | the last step stays yours |
| "My function works for 5 and for 100. What did I forget to try?" | you find the missing test |
| "What's the difference between a list and a tuple? Don't use my task as the example." | you get the idea, not the solution |
| "Quiz me on dictionaries, one question at a time. Wait for my answer." | remembering is what makes it stick |

These feel quick and teach you little:

- "Write `fine_for` for me", before you've tried.
- Pasting every error and copying every fix until the tests pass.
- "Is this right?" Run `python course.py test N` instead. It tries your code. A chat app can only give its opinion.

If you do take an answer, treat it like the `solution/` folder: read it, close it, and write your own from memory.

## The tools

Prices and limits change often, so follow the links for those. Checked on 29 December 2026.

| Tool | What it is | Free or paid |
|---|---|---|
| A chat app, such as [Claude](https://claude.com/pricing) or [ChatGPT](https://chatgpt.com/pricing) | You type or paste a question. It sees only what you give it. | Both have a free version, and that's enough. [Claude is for 18 and over](https://support.claude.com/en/articles/8114491-get-started-with-claude). [ChatGPT is for 13 and over](https://help.openai.com/en/articles/8313401-is-chatgpt-safe-for-all-ages), with a parent's permission until 18. |
| [Claude Code](https://code.claude.com/docs/en/setup) | A coding tool: it reads and changes files in your folder, and runs commands. | Paid: a paid Claude plan or a Console account |
| [Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) | OpenAI's coding tool. | Included with free ChatGPT, says that page. The [pricing page](https://learn.chatgpt.com/docs/pricing) lists only the desktop app under Free. |
| [GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans) | A coding helper that works inside your editor. | A limited free version, and a free plan for students who prove they are |
| [OpenCode](https://opencode.ai/docs/) | An open source coding tool. You connect it to an AI model you choose. | The tool is free. The model may not be. |

In Claude Code, `/output-style learning` turns on a [style](https://code.claude.com/docs/en/output-styles) that leaves some pieces of the code for you to write.

**A note to the tool.** Coding tools look for a file with instructions in the folder. Ours is [AGENTS.md](AGENTS.md), and [CLAUDE.md](CLAUDE.md) points Claude Code to it. It asks the tool to be your tutor and to stay out of `solution/`. **It's a request, not a lock.** The tool may not always follow it. If it starts writing your answer, stop it and say "only a hint, please". A chat app doesn't see the file, so tell it yourself: "Be my tutor. One hint at a time, and don't write the answer."

## What never to paste

- **Passwords, keys and `.env` files.** What you paste goes to another company's computers. If it has happened, change the password or key now (Day 75).
- **Other people's data:** names, phone numbers, ID numbers, M-Pesa messages. Use made-up ones. [Day 98](phase-7-building-with-ai/day-098-not-everything-needs-ai/README.md) explains why, and what the law says.

A coding tool can open files without any pasting. Don't start one in a folder with real secrets or real people's data in it.

## How to check its work

An answer can be tidy, sound sure of itself, and be wrong. Before you keep it:

1. **Read every line**, and say what it does.
2. **Run the tests.** Then try what the tests don't: nothing, one, many, and something that should be refused.
3. **Look up what you don't know.** AI tools sometimes make up functions that don't exist. Search for the name in the [Python documentation](https://docs.python.org/3/).
4. **Check every package before you install it.** Those get made up too, and a stranger can publish something bad under the made-up name. Open its real page on [PyPI](https://pypi.org/) and go through the list in [Day 38](phase-3-files-mistakes-and-tools/day-038-borrowed-tools/README.md#is-it-safe-to-borrow).
5. **Ask for small changes.** Ten lines you can check. Two hundred you'll only skim. Look for changes you didn't ask for.
6. **Can't explain it? Don't keep it.** Ask about that line, or write it in a way you understand.

Day 98 has an [exercise in this](phase-7-building-with-ai/day-098-not-everything-needs-ai/README.md#check-your-coding-helper).

## Sources

Opened on 29 December 2026: every page linked above, and

- instruction files: [Claude Code](https://code.claude.com/docs/en/memory), [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting/response-customization) (not in all its features), [OpenCode](https://opencode.ai/docs/instructions/)
- made-up packages: [a study of 16 AI models](https://arxiv.org/abs/2406.10279)

This is what the pages say. Not tested: how each tool behaves with this course.
