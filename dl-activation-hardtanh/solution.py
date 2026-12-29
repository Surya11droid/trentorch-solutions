import numpy as np


def hardtanh(x):
    
    return np.clip(x, -1.0, 1.0)
