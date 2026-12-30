import numpy as np

def softplus(x: np.ndarray, beta: float = 1.0) -> np.ndarray:
   
    return np.logaddexp(0, beta * x) / beta
