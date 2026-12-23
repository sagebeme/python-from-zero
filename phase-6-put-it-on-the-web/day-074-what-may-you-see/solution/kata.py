RULES = {
    "see own savings": {"member", "secretary", "treasurer"},
    "add a member": {"secretary", "treasurer"},
    "record a payment": {"treasurer"},
}


def allowed(role: str | None, action: str, rules: dict[str, set[str]] = RULES) -> bool:
    """May somebody with this role do this? What the rules don't mention, nobody may do.

    `role` is None for somebody who isn't logged in: they may do nothing, whatever the rules say.
    """
    return role is not None and role in rules.get(action, set())
