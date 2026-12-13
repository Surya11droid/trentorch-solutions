
import numpy as np

def contrastive_loss(distances, is_similar, margin=1.0):

    distances = np.asarray(distances)
    is_similar = np.asarray(is_similar)

    if distances.shape != is_similar.shape:
        raise ValueError("Shapes must match")

    if np.any(distances < 0):
        raise ValueError("Negative distances")

    if margin < 0:
        raise ValueError("Negative margin")

    if np.any((is_similar != 0) & (is_similar != 1)):
        raise ValueError("Invalid similarity values")

    loss = (
        is_similar * distances**2
        + (1 - is_similar) * np.maximum(0, margin - distances)**2
    )

    return loss
