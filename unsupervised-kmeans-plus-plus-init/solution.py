
import numpy as np

def kmeans_plus_plus_init(X, k, seed=0):
    X = np.asarray(X)
    n, d = X.shape

    if k < 1 or k > n:
        raise ValueError("k must be between 1 and n")

    rng = np.random.default_rng(seed)
    centers = [X[rng.integers(n)].copy()]
    for _ in range(1, k):

        # Squared distance from each point to nearest center
        distances = np.min(
            np.sum((X[:, None, :] - np.array(centers)[None, :, :]) ** 2, axis=2),
            axis=1
        )
        total = np.sum(distances)

        if total == 0:
            idx = rng.integers(n)
        else:
            probabilities = distances / total
            idx = rng.choice(n, p=probabilities)

        centers.append(X[idx].copy())

    return np.array(centers)
