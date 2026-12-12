
import numpy as np

def truncated_svd(X, k):
    n, d = X.shape

    if k < 1 or k > min(n, d):
        raise ValueError("Invalid k")

    U, s, Vt = np.linalg.svd(
        X, full_matrices=False
    )

    Uk = U[:, :k]
    sk = s[:k]
    Vtk = Vt[:k, :]

    return Uk, sk, Vtk
