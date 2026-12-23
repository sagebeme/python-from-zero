"""Day 48: Less Typing."""

import dataclasses

import pytest


def test_a_payment(load):
    Payment = load("payments.py").Payment
    payment = Payment("TLC4K7QX2M", "Halima Yusuf", 500)
    assert (payment.code, payment.name, payment.amount) == ("TLC4K7QX2M", "Halima Yusuf", 500)
    assert payment.note == "", "without a note, it's an empty text"
    assert Payment("TLC4K7QX2M", "Halima Yusuf", 500, note="welfare").note == "welfare"


def test_equal_payments_are_equal(load):
    Payment = load("payments.py").Payment
    assert Payment("A1", "Halima Yusuf", 500) == Payment("A1", "Halima Yusuf", 500)
    assert Payment("A1", "Halima Yusuf", 500) != Payment("A2", "Halima Yusuf", 500)
    assert "Halima Yusuf" in repr(Payment("A1", "Halima Yusuf", 500))


def test_a_payment_cannot_be_changed(load):
    payment = load("payments.py").Payment("A1", "Halima Yusuf", 500)
    with pytest.raises(dataclasses.FrozenInstanceError):
        payment.amount = 5000
    assert payment.amount == 500


@pytest.mark.parametrize("amount", [0, -500])
def test_a_payment_of_nothing_is_refused(load, amount):
    Payment = load("payments.py").Payment
    with pytest.raises(ValueError):
        Payment("A1", "Halima Yusuf", amount)


def test_members_have_their_own_payments(load):
    module = load("payments.py")
    halima, kevin = module.Member("Halima Yusuf", "0700000105"), module.Member("Kevin Mutua", "0700000104")
    assert halima.total() == 0
    halima.payments.append(module.Payment("A1", "Halima Yusuf", 500))
    halima.payments.append(module.Payment("A2", "Halima Yusuf", 100))
    assert halima.total() == 600
    assert kevin.payments == [], "Halima's payments show up at Kevin's"
    assert halima.phone == "0700000105"


def test_without_repeats(load):
    module = load("payments.py")
    a, b = module.Payment("A1", "Halima Yusuf", 500), module.Payment("B2", "Kevin Mutua", 500)
    again = module.Payment("A1", "Halima Yusuf", 500)
    payments = [b, a, again, b]
    assert module.without_repeats(payments) == [b, a]
    assert payments == [b, a, again, b], "the list that was passed in has changed"
    assert module.without_repeats([]) == []


def test_corrected(load):
    module = load("payments.py")
    wrong = module.Payment("A1", "Halima Yusuf", 50, "December")
    assert module.corrected(wrong, 500) == module.Payment("A1", "Halima Yusuf", 500, "December")
    assert wrong.amount == 50, "the old payment has changed"
    with pytest.raises(ValueError):
        module.corrected(wrong, 0)


def test_kata_the_shopping_list(load):
    module = load("kata.py")
    rice = module.Item("rice, 5 kg", 850, 3)
    cake = module.Item("cake", 2500)
    assert rice.cost() == 2550
    assert cake.count == 1
    assert module.bill([rice, cake]) == 5050
    assert module.bill([]) == 0
    assert module.Item("cake", 2500) == cake, "is @dataclass there?"
