
def f1_micro(y_true, y_pred):
    if len(y_true) != len(y_pred) or len(y_true) == 0:
        raise ValueError("Inputs must have same non-zero length")

    labels = set(y_true) | set(y_pred)

    tp = fp = fn = 0

    for c in labels:
        for true, pred in zip(y_true, y_pred):
            if true == c and pred == c:
                tp += 1
            elif true != c and pred == c:
                fp += 1
            elif true == c and pred != c:
                fn += 1

    denominator = 2 * tp + fp + fn

    return 2 * tp / denominator if denominator else 0.0


def f1_macro(y_true, y_pred):
    if len(y_true) != len(y_pred) or len(y_true) == 0:
        raise ValueError("Inputs must have same non-zero length")

    labels = set(y_true) | set(y_pred)

    scores = []

    for c in labels:
        tp = fp = fn = 0

        for true, pred in zip(y_true, y_pred):
            if true == c and pred == c:
                tp += 1
            elif true != c and pred == c:
                fp += 1
            elif true == c and pred != c:
                fn += 1

        denominator = 2 * tp + fp + fn

        score = 2 * tp / denominator if denominator else 0.0

        scores.append(score)

    return sum(scores) / len(scores)
