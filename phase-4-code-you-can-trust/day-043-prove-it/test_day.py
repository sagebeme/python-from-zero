"""Day 43: Prove It.

Your tests are tested too: they run against the right code, and then against code with a mistake put in on purpose.
"""





def test_your_tests_of_the_money_rules(check_their_tests):
    check_their_tests("test_chama.py", "chama.py", {
        "coming late costs 100 instead of 50": ('"late": 50', '"late": 100'),
        "staying away costs 50 instead of 100": ('"absent": 100', '"absent": 50'),
        "a member who told the secretary pays a fine": ('"told": 0', '"told": 100'),
        "a member who's on time pays a fine": ('"present": 0', '"present": 50'),
        "what a member has paid isn't taken off": ("months * 500 - paid", "months * 500"),
        "a member who paid too much owes less than nothing": ("max(0, months * 500 - paid)", "months * 500 - paid"),
    })  # fmt: skip


def test_your_tests_of_the_shares(check_their_tests):
    check_their_tests("test_shares.py", "shares.py", {
        "the shillings left over are lost (the mistake you were given)": ("if number < left_over", "if False"),
        "one member gets everything that's left over": (
            "if number < left_over:\n            shares.append(total // people + 1)",
            "if number == 0:\n            shares.append(total // people + left_over)",
        ),
        "everybody gets one shilling too many": ("if number < left_over", "if True"),
    })  # fmt: skip


def test_shares_is_mended(load):
    split_evenly = load("shares.py").split_evenly
    assert split_evenly(1000, 3) == [334, 333, 333]
    assert split_evenly(6000, 12) == [500] * 12
    assert split_evenly(2, 3) == [1, 1, 0]
    assert sum(split_evenly(23400, 11)) == 23400, "some shillings are lost"


def test_kata_three_sleepy_tests(check_their_tests):
    check_their_tests("kata.py", "savers.py", {
        "the smallest saver wins": ("amount > book[best]", "amount < book[best]"),
        "after a tie, the last one wins": ("amount > book[best]", "amount >= book[best]"),
        "an empty book gives an empty text": ("return best", 'return best or ""'),
    })  # fmt: skip
