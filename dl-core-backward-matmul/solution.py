import numpy as np

def matmul_backward(grad_output, a, b):
    grad_a = grad_output @ b.T
    grad_b = a.T @ grad_output

    return grad_a, grad_b
