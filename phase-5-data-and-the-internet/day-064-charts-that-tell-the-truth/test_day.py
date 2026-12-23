"""Day 64: Charts That Tell the Truth."""

import matplotlib
import pytest

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402

AMOUNTS = {"Jan": 5500, "Feb": 5700, "Mar": 6000}


@pytest.fixture(autouse=True)
def close_all():
    yield
    plt.close("all")


@pytest.fixture
def charts(load):
    return load("charts.py")


def test_running_total(charts):
    assert charts.running_total(AMOUNTS) == {"Jan": 5500, "Feb": 11200, "Mar": 17200}
    assert charts.running_total({}) == {}


def test_bar_chart_shows_the_numbers(charts):
    axes = charts.bar_chart(AMOUNTS, "A title").axes[0]
    assert [bar.get_height() for bar in axes.patches] == [5500, 5700, 6000]
    assert [label.get_text() for label in axes.get_xticklabels()] == ["Jan", "Feb", "Mar"]


def test_bar_chart_says_what_it_is(charts):
    axes = charts.bar_chart(AMOUNTS, "Our contributions").axes[0]
    assert axes.get_title() == "Our contributions"
    assert axes.get_ylabel() == "KES", "nobody knows what the numbers at the side mean"


def test_bar_chart_starts_at_zero(charts):
    bottom, top = charts.bar_chart(AMOUNTS, "A title").axes[0].get_ylim()
    assert bottom == 0
    assert top >= 6000, "the highest bar is cut off"


def test_line_chart(charts):
    lines = {"Contributions": AMOUNTS, "Welfare": {"Jan": 1100, "Feb": 1100, "Mar": 1200}}
    axes = charts.line_chart(lines, "Paid in").axes[0]
    assert [list(line.get_ydata()) for line in axes.lines] == [[5500, 5700, 6000], [1100, 1100, 1200]]
    assert all(line.get_marker() == "o" for line in axes.lines), "each month should have a marker"
    assert (axes.get_title(), axes.get_ylabel(), axes.get_ylim()[0]) == ("Paid in", "KES", 0)
    assert axes.get_legend() is not None, "with two lines, people need a legend"
    assert [text.get_text() for text in axes.get_legend().get_texts()] == ["Contributions", "Welfare"]


def test_two_charts_do_not_mix(charts):
    first, second = charts.bar_chart(AMOUNTS, "First"), charts.bar_chart({"Apr": 6000}, "Second")
    assert len(first.axes[0].patches) == 3
    assert len(second.axes[0].patches) == 1, "the second chart was drawn on top of the first. Use plt.subplots()"


def test_save(charts, work):
    figure, axes = plt.subplots()
    axes.plot([1, 2, 3])
    charts.save(figure, work / "test.png")
    assert (work / "test.png").read_bytes().startswith(b"\x89PNG"), "test.png isn't a picture"
    assert not plt.fignum_exists(figure.number), "the figure is still open: close it after saving"


def test_fix_me(load):
    axes = load("fix_me.py").kevins_chart(AMOUNTS).axes[0]
    assert axes.get_ylim()[0] == 0, "the bars should start at 0"
    assert axes.get_ylim()[1] >= 6000, "the highest bar is cut off"
    assert axes.get_title() and "crash" not in axes.get_title().lower(), "the title should say what the chart shows"
    assert axes.get_ylabel(), "the numbers at the side have no label"


def test_the_program(run, work):
    run("charts.py", timeout=30).ok()
    assert (work / "bars.png").stat().st_size > 5000
    assert (work / "lines.png").stat().st_size > 5000


def test_kata_complaints(load):
    complaints = load("kata.py").complaints
    _, axes = plt.subplots()
    axes.bar(["Jan", "Feb"], [5500, 6000])
    axes.set_ylim(5400, 6100)
    assert complaints(axes) == ["no title", "no label at the side", "bars don't start at 0"]
    axes.set_title("Contributions")
    axes.set_ylim(0, 6500)
    assert complaints(axes) == ["no label at the side"]
    axes.set_ylabel("KES")
    assert complaints(axes) == []


def test_kata_a_line_may_start_elsewhere(load):
    _, axes = plt.subplots()
    axes.plot([24.1, 24.9])
    axes.set(title="Temperature in Kisumu", ylabel="°C", ylim=(20, 30))
    assert load("kata.py").complaints(axes) == []
