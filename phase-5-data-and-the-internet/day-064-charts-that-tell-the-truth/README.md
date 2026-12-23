# Day 64: Charts That Tell the Truth

## The brief

Kevin came to the meeting with a chart. Red bars, some very tall and some very short, and the title "Contributions crash again and again!" The room went quiet. Two members asked for their savings back.

Then Mama Atieno read the numbers out loud: 5,500 in one month, 6,000 in the next. One member hadn't paid. Every number in Kevin's chart was right, and the chart still lied. Today you learn to draw charts, and to spot one like his.

## What you'll use

**matplotlib** draws charts. Everybody shortens the name of its part `pyplot` to `plt`. A chart has two pieces: the **figure** is the sheet of paper, and the **axes** are the drawing on it, with its scales. `plt.subplots()` gives you a new one of each:

```python
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")

figure, axes = plt.subplots(figsize=(8, 4.5))
axes.bar(["Jan", "Feb", "Mar"], [5500, 5500, 6000])
axes.set_title("Contributions, January to March 2026")
axes.set_ylabel("KES")
axes.set_ylim(bottom=0)
figure.savefig("try.png", dpi=150)
plt.close(figure)
print(Path("try.png").exists())
```

```output
True
```

- **`matplotlib.use("Agg")`** means: draw into files, open no window. Then it works on every computer, also on a server without a screen.
- **`figsize`** is the size in inches, and **`dpi`** is how many dots go into each inch. This picture is 1200 dots wide.
- **`bar(names, heights)`** draws bars. **`plot(names, heights, marker="o", label="Welfare")`** draws a line with a dot at each point.
- **`set_ylabel`** says what the numbers at the side are. Without it, nobody knows if it's shillings, dollars or people.
- **`legend()`** makes a small box that says which line is which. It uses each line's `label`.
- **`close`** throws the figure out of memory. If you don't, a program that draws hundreds of them gets slower and slower.

**Which chart?**

| You want to show | Use |
|---|---|
| how big things are, next to each other | bars |
| how something changes over time | a line |
| exact numbers | a table. Not everything needs a chart |

**How charts lie.** People don't read a bar's number. They see its **length**. In Kevin's chart, the side axis starts at 5,400 instead of 0. So the bar for 5,500 is a stub, and the bar for 6,000 is a tower. This is called a **truncated axis**, a cut-off scale. You'll see it in newspapers and adverts, now that you know about it. The rules:

1. **Bars start at 0.** Always.
2. A line may start somewhere else if 0 makes no sense, as with temperatures. Then it should be easy to see.
3. The title says what's **shown**, not what people should feel. "Contributions in each month of 2026", not "Crash!"
4. Label the side, and say which time it's about.
5. Don't leave out the months that don't suit you.

## Predict first

In Kevin's chart, the axis starts at 5,400. How many times taller does the bar for 6,000 look than the one for 5,500? And how many times bigger is the amount really?

```python
start = 5400
print((6000 - start) / (5500 - start))
print(round(6000 / 5500, 2))
```

<details>
<summary>What it prints</summary>

```output
6.0
1.09
```

It looks six times as big. In truth, it's 9 percent more: one member's 500 shillings.

</details>

## Steps

`months.csv` has the contributions and the welfare money for each month of 2026. `read_column` in `charts.py` is ready, and gives you a dictionary such as `{"Jan": 5500, "Feb": 5500}`.

1. `running_total(amounts)`: for each month, everything up to then. `{"Jan": 5, "Feb": 3}` gives `{"Jan": 5, "Feb": 8}`.
2. `bar_chart(amounts, title)`: one bar for each month. Return the **figure**. Title, `"KES"` at the side, start at 0.
3. `line_chart(lines, title)`: one line for each name in the dictionary `lines`, with `marker="o"` and a legend.
4. `save(figure, path)`: save the picture, then close the figure.
5. Run `charts.py`. It makes `bars.png` and `lines.png` in your `starter` folder. Open them and **look**. A test can check that there's a title. Only you can see whether it's a good one.

   ```bash
   python course.py run 64 charts.py
   ```

6. `fix_me.py`: run it, open `kevin.png`, and see what the members saw. Then mend `kevins_chart`: the axis, the title, and the label that's missing. Run it again and compare.
7. Check your work:

   ```bash
   python course.py test 64
   ```

The first time, matplotlib looks through the fonts on your computer. That can take a minute.

## The kata: The Chart Inspector

In `kata.py`, `complaints(axes)` looks at somebody's finished chart and returns a list of what's wrong: `"no title"`, `"no label at the side"` and `"bars don't start at 0"`, in this order. You can ask an axes object about itself: `get_title()`, `get_ylabel()`, and `get_ylim()`, which gives the bottom and the top. `axes.patches` is the list of its bars. If it's empty, the third rule doesn't count.

## When you're stuck

- **`'NoneType' object has no attribute 'axes'`** in a test: your function draws, but doesn't `return figure`.
- **The second chart has the bars of the first in it**: you used `plt.bar(...)`, which draws on the chart that's open. Call `plt.subplots()` for each chart, and `axes.bar(...)`.
- **The picture is empty**: you saved before drawing, or made a new figure right before saving.
- **`No artists with labels found to put in legend`**: give each `plot` a `label=`, and call `legend()` after drawing.
- **The highest bar is cut off**: with `set_ylim(bottom=0)`, matplotlib finds the top by itself. Call it **after** drawing.

## Check yourself

1. A chart shows a company's profit "doubling". What do you look at first?
2. Why does `bar_chart` return the figure and not save it?
3. All 12 members' savings, for each month, make 12 lines in one chart. Good idea?

<details>
<summary>Answers</summary>

1. The numbers at the side. Where does the axis start, and what does it count? Then the time: which months are shown, and which aren't?
2. Then the caller decides what happens to it: a picture, a PDF, or a test that looks at it.
3. No. Nobody can follow 12 lines. Show one total, or one member against the average. A chart should answer one question.

</details>

## Sources

- [matplotlib: quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [matplotlib: `Axes`, everything you can draw and set](https://matplotlib.org/stable/api/axes_api.html)
- [Calling Bullshit: misleading axes on graphs](https://callingbullshit.org/tools/tools_misleading_axes.html), by two university teachers, with real examples
