
import numpy as np

def omp(D, y, k):
    n, d = D.shape

    if k < 0 or k > d:
        raise ValueError("k must be between 0 and d")
    support = []
    r = y.copy()
    for _ in range(k):
        correlations = D.T @ r
        correlations[support] = 0
        j = np.argmax(np.abs(correlations))

        support.append(j)
        A = D[:, support]
        x, *_ = np.linalg.lstsq(A, y, rcond=None)
        r = y - A @ x

    coef = np.zeros(d)

    if support:
        coef[support] = x

    return coef
