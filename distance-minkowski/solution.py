
import numpy as np

def minkowski(x, y, p):
    x = np.asarray(x)
    y = np.asarray(y)

    if x.ndim != 1 or y.ndim != 1:
        raise ValueError("Inputs must be 1-D")

    if len(x) != len(y):
        raise ValueError("Inputs must have same length")

    if p < 1:
        raise ValueError("p must be >= 1")

    diff = np.abs(x - y)

    if p == float('inf'):
        return float(np.max(diff))

    return float(np.sum(diff ** p) ** (1 / p))
