
import numpy as np


def responsibilities(X, means, covs, priors):
    X = np.asarray(X, dtype=float)
    means = np.asarray(means, dtype=float)
    covs = np.asarray(covs, dtype=float)
    priors = np.asarray(priors, dtype=float)

    N, d = X.shape
    K = means.shape[0]

    if means.shape != (K, d):
        raise ValueError("Invalid means shape")

    if covs.shape != (K, d, d):
        raise ValueError("Invalid covariances shape")

    if priors.shape != (K,):
        raise ValueError("Invalid priors shape")

    if not np.allclose(covs, covs.transpose(0, 2, 1)):
        raise ValueError("Covariances must be symmetric")

    if any(np.linalg.eigvalsh(cov).min() <= 0 for cov in covs):
        raise ValueError("Covariances must be positive definite")

    if np.any(priors <= 0) or not np.isclose(priors.sum(), 1):
        raise ValueError("Invalid priors")

    log_prob = np.zeros((N, K))

    for k in range(K):
        diff = X - means[k]

        sign, log_det = np.linalg.slogdet(covs[k])

        if sign <= 0:
            raise ValueError("Invalid covariance")

        inv = np.linalg.inv(covs[k])

        mahalanobis = np.sum((diff @ inv) * diff, axis=1)

        log_prob[:, k] = (
            np.log(priors[k])
            - 0.5 * (
                d * np.log(2 * np.pi)
                + log_det
                + mahalanobis
            )
        )

    # Stable log-sum-exp normalization
    max_log = np.max(log_prob, axis=1, keepdims=True)

    log_sum = max_log + np.log(
        np.sum(np.exp(log_prob - max_log), axis=1, keepdims=True)
    )

    return np.exp(log_prob - log_sum)


def semi_supervised_e_step(X, y, means, covs, priors):
    X = np.asarray(X)
    y = np.asarray(y)

    K = np.asarray(means).shape[0]

    if y.shape != (X.shape[0],):
        raise ValueError("Invalid labels shape")

    if not np.issubdtype(y.dtype, np.integer):
        raise ValueError("Labels must be integers")

    if np.any((y < -1) | (y >= K)):
        raise ValueError("Invalid label")

    # Calculate normal responsibilities
    resp = responsibilities(X, means, covs, priors)

    # Clamp labeled points to one-hot vectors
    for i in range(len(y)):
        if y[i] != -1:
            resp[i] = 0
            resp[i, y[i]] = 1

    return resp
