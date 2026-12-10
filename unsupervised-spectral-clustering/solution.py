
import numpy as np

def spectral_clustering(W, k):

    W = np.asarray(W, dtype=float)
    n = W.shape[0]

    # 1. Validate input
    if W.ndim != 2 or W.shape[0] != W.shape[1]:
        raise ValueError("W must be square")

    if not np.allclose(W, W.T):
        raise ValueError("W must be symmetric")

    if np.any(W < 0):
        raise ValueError("W must be nonnegative")

    if not 1 <= k <= n:
        raise ValueError("Invalid k")

    # 2. Degree matrix
    degrees = np.sum(W, axis=1)

    # 3. Inverse square root of degrees
    inv_sqrt = np.zeros(n)

    nonzero = degrees > 0
    inv_sqrt[nonzero] = 1.0 / np.sqrt(degrees[nonzero])

    # 4. Normalized Laplacian
    L = np.eye(n) - (
        inv_sqrt[:, None] * W * inv_sqrt[None, :]
    )

    # 5. Eigen decomposition
    eigenvalues, eigenvectors = np.linalg.eigh(L)

    # Select k smallest eigenvectors
    U = eigenvectors[:, :k].copy()

    # 6. Normalize rows
    norms = np.linalg.norm(U, axis=1, keepdims=True)

    U = np.divide(
        U,
        norms,
        out=np.zeros_like(U),
        where=norms != 0
    )

    # 7. Farthest-first initialization
    centers = [U[0].copy()]

    for _ in range(1, k):

        distances = np.array([
            np.min([
                np.sum((point - center) ** 2)
                for center in centers
            ])
            for point in U
        ])

        # Select farthest point
        idx = np.argmax(distances)
        centers.append(U[idx].copy())

    centers = np.array(centers)

    # 8. Lloyd iterations
    labels = np.zeros(n, dtype=int)

    for _ in range(100):

        # Assignment step
        distances = np.sum(
            (U[:, None, :] - centers[None, :, :]) ** 2,
            axis=2
        )

        new_labels = np.argmin(distances, axis=1)

        # Stop if labels don't change
        if np.array_equal(labels, new_labels):
            break

        labels = new_labels

        # Update step
        for c in range(k):

            members = U[labels == c]

            if len(members) > 0:
                centers[c] = np.mean(members, axis=0)

    return labels
