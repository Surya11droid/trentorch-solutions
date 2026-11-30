
import numpy as np

def forward_selection(X, y, k):
    X = np.asarray(X)
    y = np.asarray(y).reshape(-1)

    n, d = X.shape

    if k < 1 or k > d:
        raise ValueError("Invalid k")

    selected = []
    remaining = list(range(d))

    y_mean = np.mean(y)
    ss_tot = np.sum((y - y_mean) ** 2)

    for _ in range(k):
        best_feature = None
        best_score = -np.inf

        for feature in remaining:
            features = selected + [feature]
            X_part = X[:, features]
            A = np.column_stack([
                np.ones(n),
                X_part
            ])
            weights = np.linalg.lstsq(
                A, y, rcond=None
            )[0]
            y_pred = A @ weights
            ss_res = np.sum((y - y_pred) ** 2)

            if ss_tot == 0:
                score = 0.0
            else:
                score = 1 - ss_res / ss_tot
            if score > best_score:
                best_score = score
                best_feature = feature

        selected.append(best_feature)
        remaining.remove(best_feature)

    return selected
