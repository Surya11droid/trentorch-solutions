
import numpy as np

def fuzzy_c_means(X, c, m=2.0, max_iter=100, tol=1e-5):

    X = np.asarray(X, dtype=float)
    n, d = X.shape

    if m <= 1:
        raise ValueError("m must be greater than 1")

    if c < 1 or c > n:
        raise ValueError("c must be between 1 and n")
    centers = [X[0].copy()]

    for _ in range(1, c):
        dist = np.linalg.norm(
            X[:, None, :] - np.array(centers)[None, :, :],
            axis=2
        )

        nearest = np.min(dist, axis=1)
        idx = np.argmax(nearest)

        centers.append(X[idx].copy())

    centers = np.array(centers)
    U = np.zeros((n, c))

    for _ in range(max_iter):

        old_U = U.copy()
        dist = np.linalg.norm(
            X[:, None, :] - centers[None, :, :],
            axis=2
        )
        for i in range(n):

            zero_idx = np.where(dist[i] == 0)[0]

            if len(zero_idx) > 0:
                U[i] = 0
                U[i, zero_idx] = 1.0 / len(zero_idx)

            else:
                power = 2.0 / (m - 1)
                ratios = dist[i, :, None] / dist[i, None, :]
                U[i] = 1.0 / np.sum(ratios ** power, axis=1)

        weights = U ** m

        centers = (
            weights.T @ X
        ) / weights.sum(axis=0)[:, None]

        if np.max(np.abs(U - old_U)) < tol:
            break

    return centers, U
