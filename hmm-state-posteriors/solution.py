
import numpy as np

def state_posteriors(pi, A, B, obs):
    pi = np.asarray(pi, dtype=float)
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    obs = np.asarray(obs)

    # Validate dimensions
    if pi.ndim != 1 or A.ndim != 2 or B.ndim != 2 or obs.ndim != 1:
        raise ValueError("Invalid dimensions")

    K = len(pi)

    if A.shape != (K, K):
        raise ValueError("Invalid transition matrix shape")

    if B.shape[0] != K:
        raise ValueError("Invalid emission matrix shape")

    if B.shape[1] == 0:
        raise ValueError("Invalid emission matrix")

    if len(obs) == 0:
        raise ValueError("Observation sequence cannot be empty")

    # Validate probabilities
    if (np.any(pi < 0) or np.any(A < 0) or np.any(B < 0)
        or not np.all(np.isfinite(pi))
        or not np.all(np.isfinite(A))
        or not np.all(np.isfinite(B))):
        raise ValueError("Invalid probabilities")

    if not np.isclose(pi.sum(), 1):
        raise ValueError("Initial probabilities must sum to 1")

    if not np.allclose(A.sum(axis=1), 1):
        raise ValueError("Transition rows must sum to 1")

    if not np.allclose(B.sum(axis=1), 1):
        raise ValueError("Emission rows must sum to 1")

    # Validate observation indices
    if not np.issubdtype(obs.dtype, np.integer):
        raise ValueError("Observations must be integers")

    if np.any(obs < 0) or np.any(obs >= B.shape[1]):
        raise ValueError("Invalid observation index")

    obs = obs.astype(int)

    T = len(obs)

    # Forward
    alpha = np.zeros((T, K))
    alpha[0] = pi * B[:, obs[0]]

    for t in range(1, T):
        alpha[t] = (alpha[t-1] @ A) * B[:, obs[t]]

    # Backward
    beta = np.zeros((T, K))
    beta[-1] = 1.0

    for t in range(T-2, -1, -1):
        beta[t] = A @ (B[:, obs[t+1]] * beta[t+1])

    # Posterior
    gamma = alpha * beta

    totals = gamma.sum(axis=1, keepdims=True)

    if np.any(totals == 0):
        raise ValueError("Observation sequence has zero probability")

    gamma /= totals

    return gamma
