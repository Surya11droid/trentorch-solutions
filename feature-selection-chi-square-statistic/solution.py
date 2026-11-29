import numpy as np

def chi2_statistic(x, y):

    x = np.asarray(x)
    y = np.asarray(y)

    # Validate dimensions, lengths and empty inputs
    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("Inputs must be one-dimensional")

    if len(x) != len(y) or len(x) == 0:
        raise ValueError("Arrays must have equal non-zero length")

    categories = np.unique(x)
    labels = np.unique(y)

    O = np.zeros((len(categories), len(labels)))

    for i, category in enumerate(categories):
        for j, label in enumerate(labels):
            O[i, j] = np.sum((x == category) & (y == label))

    row_totals = O.sum(axis=1)
    col_totals = O.sum(axis=0)

    E = np.outer(row_totals, col_totals) / len(x)

    chi2 = np.sum((O - E) ** 2 / E)

    return float(chi2)
