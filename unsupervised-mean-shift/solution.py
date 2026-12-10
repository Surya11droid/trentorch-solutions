
import numpy as np

def mean_shift(X, bandwidth, max_iter=300, tol=1e-6):
    X = np.asarray(X, dtype=float)

    if bandwidth <= 0:
        raise ValueError("bandwidth must be positive")

    # Step 1: Start each point at its original position
    points = X.copy()
    modes = points.copy()

    # Step 2: Shift each point toward the weighted mean
    for _ in range(max_iter):
        distances = modes[:, None, :] - points[None, :, :]

        squared_distances = np.sum(distances ** 2, axis=2)

        weights = np.exp(
            -squared_distances / (2 * bandwidth ** 2)
        )

        new_modes = (weights @ points) / np.sum(
            weights, axis=1, keepdims=True
        )

        # Maximum movement of any point
        movement = np.linalg.norm(new_modes - modes, axis=1)

        modes = new_modes

        if np.max(movement) < tol:
            break

    # Step 3: Merge nearby converged positions
    unique_modes = []

    labels = np.zeros(len(X), dtype=int)

    for i, point in enumerate(modes):
        assigned = False

        for j, mode in enumerate(unique_modes):
            if np.linalg.norm(point - mode) <= bandwidth / 2:
                labels[i] = j
                assigned = True
                break

        if not assigned:
            labels[i] = len(unique_modes)
            unique_modes.append(point.copy())

    # Step 4: Return cluster labels
    return labels
