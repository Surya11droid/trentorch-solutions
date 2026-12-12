
import numpy as np

def lle_weights(X, k, reg=1e-3):

    X = np.asarray(X, dtype=float)

    if X.ndim != 2:
        raise ValueError("X must be 2-D")

    n, d = X.shape

    if not 1 <= k < n:
        raise ValueError("Invalid k")

    W = np.zeros((n, n))

    for i in range(n):

        # Calculate distances from point i
        distances = np.linalg.norm(X - X[i], axis=1)

        # Exclude itself
        distances[i] = np.inf

        # Get k nearest neighbours
        neighbors = np.argsort(distances)[:k]

        # Neighbours minus current point
        Z = X[neighbors] - X[i]

        # Gram matrix
        G = Z @ Z.T

        # Regularization
        trace = np.trace(G)

        eps = reg * trace if trace != 0 else reg

        # Solve linear system
        A = G + eps * np.eye(k)

        w = np.linalg.solve(A, np.ones(k))

        # Normalize weights
        w /= np.sum(w)

        # Store weights
        W[i, neighbors] = w

    return W


def lle_embedding(W, dim):

    W = np.asarray(W, dtype=float)

    if W.ndim != 2 or W.shape[0] != W.shape[1]:
        raise ValueError("W must be square")

    n = W.shape[0]

    if not 1 <= dim < n:
        raise ValueError("Invalid dim")

    # Identity matrix
    I = np.eye(n)

    # Calculate reconstruction matrix
    M = (I - W).T @ (I - W)

    # Eigenvalue decomposition
    eigenvalues, eigenvectors = np.linalg.eigh(M)

    # Select eigenvectors after the first
    Y = eigenvectors[:, 1:dim + 1]

    return Y
