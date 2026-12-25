import numpy as np

def s3vm_objective(w, b, X_l, y_l, X_u, C, C_u):

    w = np.asarray(w)
    X_l = np.asarray(X_l)
    y_l = np.asarray(y_l)
    X_u = np.asarray(X_u)

    # Validate penalties
    if C < 0 or C_u < 0:
        raise ValueError("C and C_u must be nonnegative")

    # Validate shapes
    if w.ndim != 1:
        raise ValueError("w must be 1-D")

    if X_l.ndim != 2 or X_u.ndim != 2:
        raise ValueError("X_l and X_u must be 2-D")

    if y_l.ndim != 1:
        raise ValueError("y_l must be 1-D")

    if X_l.shape[1] != len(w) or X_u.shape[1] != len(w):
        raise ValueError("Feature dimensions must match")

    if len(y_l) != len(X_l):
        raise ValueError("Label count must match X_l")

    if not np.all(np.isin(y_l, [-1, 1])):
        raise ValueError("Labels must be -1 or +1")

    # Part 1: Regularization
    regularization = 0.5 * np.sum(w ** 2)

    # Part 2: Labelled hinge loss
    scores_l = X_l @ w + b
    loss_l = np.maximum(0, 1 - y_l * scores_l)
    labelled_loss = C * np.sum(loss_l)

    # Part 3: Unlabelled hinge loss
    scores_u = X_u @ w + b
    loss_u = np.maximum(0, 1 - np.abs(scores_u))
    unlabelled_loss = C_u * np.sum(loss_u)

    # Total objective
    return float(
        regularization + labelled_loss + unlabelled_loss
    )
