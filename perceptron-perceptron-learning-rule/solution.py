
import numpy as np

def perceptron_train(X, y, lr=1.0, epochs=100):

    w = np.zeros(X.shape[1], dtype=float)
    b = 0.0
    for epoch in range(epochs):

        mistakes = 0

        for xi, target in zip(X, y):

            prediction = 1 if np.dot(w, xi) + b > 0 else 0

            if prediction != target:

                error = target - prediction

                w += lr * error * xi
                b += lr * error

                mistakes += 1

        if mistakes == 0:
            break

    return w, float(b)
