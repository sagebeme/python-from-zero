"""Day 47: An Account That Can't Go Wrong."""

import random

import pytest


def test_money_in_and_out(load):
    account = load("account.py").Account("Halima Yusuf")
    assert account.balance == 0, "balance is read without brackets: it needs @property"
    account.deposit(1500)
    account.withdraw(400)
    assert account.balance == 1100
    assert account.history == (1500, -400)


def test_the_last_shilling_can_go_but_not_one_more(load):
    module = load("account.py")
    account = module.Account("Halima Yusuf")
    account.deposit(500)
    with pytest.raises(module.NotEnoughMoney):
        account.withdraw(501)
    assert account.balance == 500, "a refused withdrawal has changed the balance"
    account.withdraw(500)
    assert account.balance == 0


@pytest.mark.parametrize("amount", [0, -1, -500])
def test_nothing_and_less_than_nothing_are_refused(load, amount):
    account = load("account.py").Account("Halima Yusuf")
    account.deposit(1000)
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.history == (1000,), "something refused is in the history"


def test_nobody_can_change_it_from_outside(load):
    account = load("account.py").Account("Halima Yusuf")
    account.deposit(500)
    with pytest.raises(AttributeError):
        account.balance = 1000000
    assert isinstance(account.history, tuple), "hand out a tuple, or somebody can append to your list"
    assert account.balance == 500


def test_transfer(load):
    module = load("account.py")
    halima, kevin = module.Account("Halima Yusuf"), module.Account("Kevin Mutua")
    halima.deposit(1000)
    module.transfer(halima, kevin, 300)
    assert (halima.balance, kevin.balance) == (700, 300)


def test_a_refused_transfer_changes_nothing(load):
    module = load("account.py")
    halima, kevin = module.Account("Halima Yusuf"), module.Account("Kevin Mutua")
    halima.deposit(1000)
    for amount in (1001, 0, -300):
        with pytest.raises(ValueError):
            module.transfer(halima, kevin, amount)
        assert (halima.balance, kevin.balance) == (1000, 0), f"a refused transfer of {amount} has moved money"


def test_a_thousand_random_actions(load):
    """Whatever happens, in whatever order: no balance below 0, and no shilling lost."""
    module = load("account.py")
    chance = random.Random(47)  # the same "random" numbers each time, so the test is steady
    accounts = [module.Account("Halima Yusuf"), module.Account("Kevin Mutua")]
    inside = 0
    for _ in range(1000):
        amount = chance.randint(-100, 1000)
        source, target = chance.sample(accounts, 2)
        action = chance.choice(["deposit", "withdraw", "transfer"])
        try:
            if action == "deposit":
                source.deposit(amount)
                inside += amount
            elif action == "withdraw":
                source.withdraw(amount)
                inside -= amount
            else:
                module.transfer(source, target, amount)
        except ValueError:
            pass
        balances = [account.balance for account in accounts]
        assert min(balances) >= 0, f"a balance went below 0 after {action} {amount}: {balances}"
        assert sum(balances) == inside, f"money appeared or disappeared after {action} {amount}"
        assert balances == [sum(account.history) for account in accounts]


def test_kata_the_hall(load):
    hall = load("kata.py").Hall(50)
    assert hall.free == 50
    hall.book(30)
    assert hall.free == 20
    for wrong in (21, 0, -5):
        with pytest.raises(ValueError):
            hall.book(wrong)
    for wrong in (31, 0, -5):
        with pytest.raises(ValueError):
            hall.cancel(wrong)
    assert hall.free == 20, "something refused has changed the number of free seats"
    hall.book(20)
    assert hall.free == 0
    hall.cancel(50)
    assert hall.free == 50
    with pytest.raises(AttributeError):
        hall.free = 1000
