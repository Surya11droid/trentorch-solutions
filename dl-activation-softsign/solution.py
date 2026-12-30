import numpy as np


def softsign(x):
    return x / (1.0 + np.abs(x))
