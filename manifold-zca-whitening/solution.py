import numpy as np

def zca_whiten(X, eps=1e-8):

    if X.shape[0] < 2:
        raise ValueError("X must have at least 2 rows")

    if eps < 0:
        raise ValueError("eps must be nonnegative")

    # Center the data
    X_centered = X - np.mean(X, axis=0)

    # Calculate covariance
    n = X.shape[0]
    C = X_centered.T @ X_centered / (n - 1)

    # Eigendecomposition
    eigenvalues, V = np.linalg.eigh(C)

    # Whitening matrix
    W = V @ np.diag(
        1.0 / np.sqrt(eigenvalues + eps)
    ) @ V.T

    # Transform data
    return X_centered @ W
