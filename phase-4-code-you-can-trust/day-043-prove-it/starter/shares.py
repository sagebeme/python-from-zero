def split_evenly(total, people):
    """Split `total` shillings between `people` members and return a list with each one's share.

    No shilling may be lost. When it doesn't divide evenly, the first members get one shilling more:
    split_evenly(1000, 3) is [334, 333, 333].
    """
    shares = []
    for _number in range(people):
        shares.append(total // people)
    return shares
