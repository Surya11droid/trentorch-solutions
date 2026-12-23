
def brier_score(y_true, y_prob):
    if len(y_true) != len(y_prob) or len(y_true) == 0:
        raise ValueError("Inputs must have same non-zero length")

    for y in y_true:
        if y not in (0, 1):
            raise ValueError("Labels must be 0 or 1")

    for p in y_prob:
        if not 0 <= p <= 1:
            raise ValueError("Probabilities must be between 0 and 1")

    total = 0

    for y, p in zip(y_true, y_prob):
        total += (p - y) ** 2

    return total / len(y_true)
