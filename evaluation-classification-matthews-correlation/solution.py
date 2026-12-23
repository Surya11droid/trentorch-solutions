
import math

def matthews_corrcoef(y_true, y_pred, positive=1):

    if len(y_true) != len(y_pred):
        raise ValueError("Lengths must be equal")

    tp = tn = fp = fn = 0

    for actual, predicted in zip(y_true, y_pred):

        actual_pos = actual == positive
        predicted_pos = predicted == positive

        if actual_pos and predicted_pos:
            tp += 1

        elif not actual_pos and not predicted_pos:
            tn += 1

        elif not actual_pos and predicted_pos:
            fp += 1

        else:
            fn += 1

    den = math.sqrt(
        (tp + fp) *
        (tp + fn) *
        (tn + fp) *
        (tn + fn)
    )

    if den == 0:
        return 0.0

    return (tp * tn - fp * fn) / den
