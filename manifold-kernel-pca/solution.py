
import numpy as np

def kernel_pca(X, n_components, gamma=None):

    X = np.asarray(X)
    n = X.shape[0]

    # Validate inputs
    if not 1 <= n_components <= n:
        raise ValueError("Invalid n_components")

    if gamma is not None and gamma <= 0:
        raise ValueError("gamma must be positive")

    #  Build kernel matrix
    if gamma is None:
        K = X @ X.T
    else:
        sq_dist = np.sum(X**2, axis=1)[:, None] \
                + np.sum(X**2, axis=1)[None, :] \
                - 2 * (X @ X.T)

        sq_dist = np.maximum(sq_dist, 0)

        K = np.exp(-gamma * sq_dist)

    #  Center kernel matrix
    one = np.ones((n, n)) / n

    Kc = K - one @ K - K @ one + one @ K @ one

    # Eigenvalue decomposition
    eigenvalues, eigenvectors = np.linalg.eigh(Kc)

    # Sort in descending order
    idx = np.argsort(eigenvalues)[::-1]

    eigenvalues = eigenvalues[idx][:n_components]
    eigenvectors = eigenvectors[:, idx[:n_components]]

    # Calculate scores
    scores = eigenvectors * np.sqrt(
        np.maximum(eigenvalues, 0)
    )

    scores[:, eigenvalues <= 0] = 0

    return scores
