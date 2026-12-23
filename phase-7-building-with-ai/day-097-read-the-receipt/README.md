# Day 97: Read the Receipt

## The brief

After the December party, Njeri has a plastic bag full of receipts. She types each one into the computer, and at eleven at night a 280 becomes a 230.

Some models can look at a picture. One of them could read the receipts for her. It also makes mistakes at eleven at night, and at noon. But a receipt has a gift for you: the sums are printed on it, so your code can check.

## What you'll use

A model that accepts pictures is called a **vision model**. You send the picture inside the message. Until now, `content` was a text. It can also be a **list of parts**:

```python
from receipt import picture_message

message = picture_message("Read this receipt.", "data:image/png;base64,iVBORw0...")
for part in message["content"]:
    print(part["type"])
```

```output
text
image_url
```

A message is JSON, and JSON holds text, not the raw bytes of a picture. **Base64** writes any bytes with 64 harmless characters: letters, digits, `+` and `/`. It makes the picture about a third bigger. It's **not** encryption: anyone can turn it back. A **data URL** puts the kind of file in front, so that the picture and its description travel as one text: `data:image/png;base64,` and then the data.

**Then check, as on Day 87.** Ask for data that fits a Pydantic model. After that, let your code do the sums:

- quantity × unit price = amount, on each line
- all the amounts together = the total

If the model reads 230 instead of 280, two sums go wrong at once. Then a person looks at the paper. But the check has a hole: if the model leaves out a whole line and lowers the total to fit, everything adds up. And it can't tell you that the shop's name is wrong. It catches many mistakes, not all.

That's also why the prompt says "copy the numbers exactly, even if they look wrong". You don't want a model that kindly repairs the shop's mistake, so that you never hear of it.

**A photo shows more than you think.** There may be a phone number, a card number or a face on it. Many phones also store *where* it was taken, inside the file. Before you send photos to a service on the internet, remember tomorrow's lesson. A model on your own computer keeps them at home.

## Predict first

```python
import base64

text = base64.b64encode(b"Umoja").decode("ascii")
print(text)
print(base64.b64decode(text))
```

<details>
<summary>What it prints</summary>

```output
VW1vamE=
b'Umoja'
```

Five bytes became eight characters, and came back without any key or password. The `=` at the end only fills up the length. `b64encode` returns bytes, and `.decode("ascii")` makes a normal text out of them.

</details>

## Steps

Look at `receipt.jpg` in your starter folder first. It's from a made-up shop. Your work is in `receipt.py`.

1. `data_url(path)`: `mimetypes.guess_type(path)` returns the kind of file, like `image/png`, and a second value you don't need. Refuse anything that isn't PNG or JPEG.
2. `picture_message(text, url)`: the message with its two parts.
3. `read_receipt(client, model, path)`: send it with a `response_format` as on Day 86, and check the reply with `Receipt.model_validate_json`.
4. `problems(receipt)`: do the sums, and say in words what doesn't fit.
5. Check your work, then run it:

   ```bash
   python course.py test 97
   python course.py run 97 receipt.py
   ```

The practice AI can't see. Its answer is prepared, with one mistake in it, and your code finds it:

```text
A person must look at this:
Bread: 4 x 70 is 280, not 230.
The items add up to 1005, but the total says 1055.
```

### With a model that can really see (optional)

**Not tested:** nobody has tried this step with this lesson yet. With Ollama (Day 81), a small vision model is `qwen3.5:0.8b`, about 1.2 GB to download:

```bash
ollama pull qwen3.5:0.8b
```

In your `.env`, set `AI_MODEL=qwen3.5:0.8b`, and run the same file again. Expect mistakes from such a small model. Then try your own photo: lay the receipt flat, with good light, and put the file in the starter folder: `python course.py run 97 receipt.py photo.jpg`. On most services, a bigger picture costs more tokens. That's what the kata is for.

## The kata: Make It Fit

A phone's photo is 4000 by 3000 dots. For reading a receipt, a quarter of that is plenty. In `kata.py`, `fit(width, height, longest)` works out the new size, so that the longer side is at most `longest` and the shape stays the same. `fit(4000, 3000)` is `(1000, 750)`. A small picture is never made bigger.

## When you're stuck

- **`TypeError: Object of type bytes is not JSON serializable`**: `b64encode` gives bytes. Add `.decode("ascii")`.
- **`UnicodeDecodeError` when reading the picture**: a picture isn't text. Use `Path(path).read_bytes()`.
- **`400` from Ollama with a web address as `url`**: it takes pictures only as base64, and not as a link.
- **The model says it can't see a picture**: `qwen3:1.7b` reads only text. You need a vision model.
- **`problems` finds nothing, but the receipt is wrong**: the sums fit. Compare it with the paper. Some mistakes only a person can find.

## Check yourself

1. Is base64 a way to keep a picture secret?
2. The sums are right. Is the receipt read correctly?
3. Why does the program ask a person, instead of correcting 230 to 280 itself?

<details>
<summary>Answers</summary>

1. No. It's another way of writing the same bytes. Everyone can turn it back.
2. Probably, not surely. A left-out line with a matching total, or a wrong date, passes the check.
3. Because it doesn't know which number is wrong. Perhaps 280 is right. Perhaps it was three loaves and another price. The paper knows.

</details>

## Sources

- [Ollama: vision](https://docs.ollama.com/capabilities/vision)
- [Ollama: OpenAI compatibility](https://docs.ollama.com/api/openai-compatibility)
- [OpenAI: images and vision](https://developers.openai.com/api/docs/guides/images-vision)
- [Python documentation: `base64`](https://docs.python.org/3/library/base64.html)
