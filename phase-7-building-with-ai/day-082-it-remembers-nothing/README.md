# Day 82: It Remembers Nothing

## The brief

Halima asked yesterday's program: "I'm Halima. Can I borrow 9000?" It answered. Then she typed "And how long do I have?" and it said: "How long for what?" It had forgotten her, the loan and the question, all within ten seconds.

It isn't broken. A model remembers **nothing** between two calls. If you want a conversation, your program has to do the remembering.

## What you'll use

Yesterday you sent one message. `messages` is a list because you can send the whole conversation so far. Each message is a dictionary with a **role**:

| Role | Who says it |
|---|---|
| `system` | you, the programmer: how the assistant should behave. It comes first, and the member doesn't see it |
| `user` | the person who's typing |
| `assistant` | the model's own earlier answers |

So a conversation is a list you already know how to build (Day 18): add the question, send **everything**, add the answer.

```python
history = [{"role": "system", "content": "You help the members of Umoja. Answer in one sentence."}]
history.append({"role": "user", "content": "Can I borrow 9000?"})
history.append({"role": "assistant", "content": "Yes, if you've saved at least 3000."})
history.append({"role": "user", "content": "And how long do I have?"})
print([message["role"] for message in history])
```

```output
['system', 'user', 'assistant', 'user']
```

The model reads all four, so "how long" makes sense.

**This has a price.** The tenth question sends the nine before it again. The conversation gets slower and dearer, and at some point it no longer fits (Day 84). The simple cure is to **trim**: keep the system message and the last few, and drop the oldest.

**When a call fails, tidy up.** If the question is in the list and no answer came, the next call sends two questions in a row. Take the question out again before you pass the error on.

## Predict first

```python
history = ["system", "q1", "a1", "q2", "a2", "q3"]
print(history[:1] + history[-3:])
```

<details>
<summary>What it prints</summary>

```output
['system', 'q2', 'a2', 'q3']
```

The first one, and the last three (slices, Day 20). `q1` and `a1` are forgotten. The assistant won't know they were ever said.

</details>

## Steps

1. `chat.py`, `trim(messages, keep)`: return a new list with the system message and the last `keep` of the others. After the system message, a `user` message must come first: if the cut leaves an `assistant` message in front, drop that too. The old list doesn't change.
2. `Conversation.ask(question)`: add the question, send the trimmed conversation, add the answer, and return its text. `client` is the `OpenAI` object from yesterday, handed in from outside. That way a test can hand in its own.
3. If the call raises an `openai.OpenAIError`, take the question out of `messages` again, and let the error go on with a bare `raise` (Day 34).
4. Check your work, then talk to it. Type nothing and press `Enter` to stop:

   ```bash
   python course.py test 82
   python course.py run 82 chat.py
   ```

   Ask: `I'm Halima. Can I borrow 9000?` and then `And how long do I have?`

The practice AI has prepared answers to those two. A real model (Day 81) answers anything, in its own words.

## The kata: Print the Conversation

In `kata.py`, `transcript(messages)` returns the conversation as text for the secretary's file. Leave the system message out. One line for each message: `Member: ...` for `user` and `Umoja: ...` for `assistant`.

## When you're stuck

- **It still forgets**: you added the question, but not the answer. Both have to go in.
- **`'ChatCompletionMessage' object is not subscriptable`**: the answer is an object: `answer.choices[0].message.content`. In your own list, save a dictionary.
- **`trim` with 0 returns everything**: `messages[-0:]` is `messages[0:]`, the whole list. Think about how many to *skip*: `len(messages) - keep`.
- **`KeyError: 'AI_BASE_URL'`**: start it with `python course.py run 82 chat.py`, which fills in the settings.

## Check yourself

1. Where is a conversation stored while you're chatting?
2. Why is the tenth question dearer than the first?
3. You trimmed the message where Halima said her name. What does the assistant call her now?

<details>
<summary>Answers</summary>

1. In your program's list. Nothing is remembered on the model's side. Close the program, and it's gone, unless you save it (Day 32).
2. Because the nine questions and answers before it are sent again.
3. It doesn't know her name any more. If something must never be forgotten, put it in the system message.

</details>

## Sources

- [Ollama: OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [OpenAI: conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- [openai, the Python package](https://github.com/openai/openai-python)
