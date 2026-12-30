"""A single deletion at n=3, computed inside the 16-dimensional (3,2,1) irrep.

Run with Python 3.10+ and NumPy. Slots 0,1,2 form bag A and 3,4,5 bag B.
Each bag starts in shape (2,1). Slot 2 is lost. The input is uniform on
the two-dimensional joint multiplicity and both permutation factors.
"""
from itertools import combinations

import numpy as np


def tableaux(shape):
    """Yield the contents (column minus row) in label order for each tableau."""
    if not shape:
        yield ()
    for row, width in enumerate(shape):
        if row + 1 == len(shape) or width > shape[row + 1]:
            smaller = list(shape)
            smaller[row] -= 1
            for prefix in tableaux(tuple(filter(None, smaller))):
                yield prefix + (width - 1 - row,)


def generators(shape):
    """Young's orthogonal matrices for the adjacent transpositions."""
    basis = list(tableaux(shape))
    for i in range(sum(shape) - 1):
        matrix = np.zeros((len(basis), len(basis)))
        for j, word in enumerate(basis):
            distance = word[i + 1] - word[i]
            matrix[j, j] = 1 / distance
            if abs(distance) > 1:
                other = word[:i] + (word[i + 1], word[i]) + word[i + 2:]
                matrix[basis.index(other), j] = np.sqrt(1 - distance**-2)
        yield matrix


def main():
    adj = list(generators((3, 2, 1)))
    eye = np.eye(16)

    def class_sum(slots):
        """Conjugate adjacent swaps to sum all transpositions on these slots."""
        total = np.zeros_like(eye)
        for i, j in combinations(slots, 2):
            swap = adj[i]
            for k in range(i + 1, j):
                swap = adj[k] @ swap @ adj[k]
            total += swap
        return total

    def mixed_shape(slots):
        # The S3 class sum has eigenvalues 3, 0, -3. Only (2,1) gives zero.
        x = class_sum(slots) / 3
        return eye - x @ x

    bag_b = mixed_shape((3, 4, 5))
    source = mixed_shape((0, 1, 2)) @ bag_b
    np.testing.assert_allclose(np.trace(source), 8)  # 2 x 2 x 2
    # Removing one box gives (3,2), (3,1,1), (2,2,1), with sums 2, 0, -2.
    y = class_sum((0, 1, 3, 4, 5)) / 2
    shapes = [(y @ y + y) / 2, eye - y @ y, (y @ y - y) / 2]
    probabilities = np.zeros((2, 3))
    for i, sign in enumerate((1, -1)):
        bag_a = (eye + sign * adj[0]) / 2
        for j, shape in enumerate(shapes):
            joint = bag_a @ bag_b @ shape
            np.testing.assert_allclose(joint @ joint, joint, atol=1e-12)
            # The permutation dimensions here are 1 and 2.
            np.testing.assert_allclose(np.trace(joint), 2)
            probabilities[i, j] = np.trace(source @ joint) / 8
    # Each survivor multiplicity has dimension 2/(1 x 2) = 1. The
    # compressed output is classical, so these are all its eigenvalues.
    np.testing.assert_allclose(probabilities, np.array([[7, 6, 3], [3, 6, 7]]) / 32)
    np.testing.assert_allclose(probabilities.sum(axis=1), [0.5, 0.5])
    purity = np.sum(probabilities**2)
    np.testing.assert_allclose(purity, 47 / 256)
    # One lost shape. Each recoupling block has weight 1/2, output-side
    # branching multiplicity one, and input multiplicity dimension two.
    assert purity <= probabilities.max() <= 1 / 4
    print("Probabilities by surviving bag shape and total shape")
    print(probabilities)
    print(f"Purity {purity:.8f}  maximum {probabilities.max():.5f}  bound 0.25")


if __name__ == "__main__":
    main()
