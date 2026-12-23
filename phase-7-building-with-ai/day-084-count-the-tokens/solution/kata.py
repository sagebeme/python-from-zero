def tokens_sent(rounds: int, question: int, answer: int) -> int:
    """Return how many tokens a chat sends in total when nothing is trimmed.

    Every question has `question` tokens and every answer has `answer` tokens. In each of the `rounds`, the program
    sends all the questions so far, the new one included, and all the answers so far.
    """
    total = 0
    for number in range(1, rounds + 1):
        total += number * question + (number - 1) * answer
    return total
