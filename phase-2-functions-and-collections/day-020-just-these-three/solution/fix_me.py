# It should print [500, 700, 600], but a zero survives.
def remove_zeros(amounts):
    """Take every zero out of `amounts`. This changes `amounts`, and returns nothing."""
    for amount in amounts.copy():
        if amount == 0:
            amounts.remove(amount)


paid = [500, 0, 0, 700, 0, 600]
remove_zeros(paid)
print(paid)
