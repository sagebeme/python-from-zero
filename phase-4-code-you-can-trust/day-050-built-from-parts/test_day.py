"""Day 50: Built from Parts."""

import pytest


def test_a_goal_account_is_an_account(load):
    module = load("accounts.py")
    kevin = module.GoalAccount("Kevin Mutua", 3000)
    assert isinstance(kevin, module.Account)
    assert (kevin.owner, kevin.goal, kevin.balance) == ("Kevin Mutua", 3000, 0)
    kevin.deposit(800)
    assert kevin.balance == 800
    with pytest.raises(ValueError):
        kevin.deposit(-5)


def test_nothing_comes_out_before_the_goal(load):
    kevin = load("accounts.py").GoalAccount("Kevin Mutua", 3000)
    kevin.deposit(2999)
    with pytest.raises(ValueError):
        kevin.withdraw(100)
    assert kevin.balance == 2999
    kevin.deposit(1)
    kevin.withdraw(1000)
    assert kevin.balance == 2000, "exactly the goal is enough"


def test_after_the_goal_the_money_stays_free(load):
    kevin = load("accounts.py").GoalAccount("Kevin Mutua", 3000)
    kevin.deposit(3000)
    kevin.withdraw(1000)
    kevin.withdraw(500)
    assert kevin.balance == 1500, "the goal was reached once, so the second withdrawal is fine too"
    with pytest.raises(ValueError):
        kevin.withdraw(1501)


def test_describe_uses_the_line_of_account(load, monkeypatch):
    module = load("accounts.py")
    kevin = module.GoalAccount("Kevin Mutua", 3000)
    kevin.deposit(800)
    assert kevin.describe() == "Kevin Mutua: KES 800 (goal: KES 3,000)"
    monkeypatch.setattr(module.Account, "describe", lambda self: "A new line")
    assert kevin.describe() == "A new line (goal: KES 3,000)", "ask Account for its line with super().describe()"


def test_the_treasury_has_two_accounts(load):
    module = load("accounts.py")
    treasury = module.Treasury()
    assert not isinstance(treasury, module.Account), "a treasury has accounts, it isn't one"
    treasury.receive(600)
    treasury.receive(1600)
    assert treasury.savings.describe() == "Umoja savings: KES 2,000"
    assert treasury.welfare.describe() == "Umoja welfare: KES 200"
    assert treasury.total == 2200


def test_the_treasury_refuses_too_little(load):
    treasury = load("accounts.py").Treasury()
    for amount in (599, 100, 0, -600):
        with pytest.raises(ValueError):
            treasury.receive(amount)
    assert (treasury.savings.balance, treasury.welfare.balance) == (0, 0), "something refused has changed an account"


def test_kata_not_a_list(load):
    names = ["Halima", "Kevin", "Njeri"]
    rota = load("kata.py").Rota(names)
    assert not isinstance(rota, list), "a Rota has a list, it isn't one"
    names.clear()
    assert [rota.next_cook() for _ in range(4)] == ["Halima", "Kevin", "Njeri", "Halima"]
    rota.swap("Kevin", "Halima")  # it was Kevin, Njeri, Halima
    assert [rota.next_cook() for _ in range(3)] == ["Halima", "Njeri", "Kevin"]
    with pytest.raises(ValueError):
        rota.swap("Kevin", "Baraka")
