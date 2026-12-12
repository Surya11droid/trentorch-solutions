
import numpy as np

def classical_mds(D, k):

    D = np.asarray(D, dtype=float)

    n = D.shape[0]

    # Validate distance matrix
    if D.ndim != 2 or D.shape[1] != n:
        raise ValueError("D must be square")

    if not np.allclose(D, D.T):
        raise ValueError("D must be symmetric")

    if not np.allclose(np.diag(D), 0):
        raise ValueError("Diagonal must be zero")

    if not (1 <= k <= n):
        raise ValueError("Invalid k")

    #Square distances
    S = D ** 2

    #Create centering matrix
    J = np.eye(n) - np.ones((n, n)) / n

    # Double centering
    B = -0.5 * J @ S @ J

    # Eigenvalue decomposition
    eigenvalues, eigenvectors = np.linalg.eigh(B)

    # Sort eigenvalues in descending order
    idx = np.argsort(eigenvalues)[::-1]

    eigenvalues = eigenvalues[idx][:k]
    eigenvectors = eigenvectors[:, idx][:, :k]

    # Negative eigenvalues become zero
    eigenvalues = np.maximum(eigenvalues, 0)

    # Calculate coordinates
    coordinates = eigenvectors * np.sqrt(eigenvalues)

    return coordinates
