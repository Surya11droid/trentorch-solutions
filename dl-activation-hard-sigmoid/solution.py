import numpy as np


def hard_sigmoid(x):
    
    return (np.clip(x, -2.5, 2.5) + 2.5) / 5.0
