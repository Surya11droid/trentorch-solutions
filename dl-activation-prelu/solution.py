import numpy as np


def prelu(x, alpha):
    return np.where(x < 0, alpha * x, x)
