"""Check singlet Schur dimensions and evaluate a finite rejection bound.

Requires only the Python standard library. The displayed failure bounds are
numerical evaluations of an analytic upper bound, using floating-point
binomial probabilities. They are not optimized code yields.
"""

import math
from statistics import NormalDist


def partitions_in_rectangle(total, rows, width):
    """Generate weakly decreasing rows with the given total and width."""
    if rows == 1:
        if 0 <= total <= width:
            yield (total,)
        return
    minimum = (total + rows - 1) // rows
    for first in range(minimum, min(total, width) + 1):
        for rest in partitions_in_rectangle(total - first, rows - 1, first):
            yield (first,) + rest


def multiplicity(rows):
    """Symmetric-group dimension from the shifted-row hook formula."""
    d = len(rows)
    shifted = [row + d - 1 - i for i, row in enumerate(rows)]
    vandermonde = math.prod(
        shifted[i] - shifted[j]
        for i in range(d)
        for j in range(i + 1, d)
    )
    numerator = math.factorial(sum(rows)) * vandermonde
    denominator = math.prod(math.factorial(value) for value in shifted)
    dimension, remainder = divmod(numerator, denominator)
    assert remainder == 0
    return dimension


def block_dimensions(n, d, erased):
    """Yield (survivor multiplicity, erased multiplicity) across a cut."""
    width, remainder = divmod(n, d)
    assert remainder == 0
    for erased_rows in partitions_in_rectangle(erased, d, width):
        survivor_rows = tuple(width - row for row in reversed(erased_rows))
        yield multiplicity(survivor_rows), multiplicity(erased_rows)


def squared_erased_multiplicities(n, d, erased):
    if d == 2 and erased <= n // 2:
        # All two-row partitions fit. Their squared dimensions sum to Catalan_e.
        return math.comb(2 * erased, erased) // (erased + 1)
    return sum(b * b for _, b in block_dimensions(n, d, erased))


def check_schur_dimensions():
    assert list(block_dimensions(8, 2, 3)) == [(5, 2), (4, 1)]
    for n, d in ((8, 2), (18, 2), (18, 3), (24, 4)):
        singlet_dim = multiplicity((n // d,) * d)
        for erased in range(n + 1):
            blocks = list(block_dimensions(n, d, erased))
            assert sum(a * b for a, b in blocks) == singlet_dim
            if d == 2 and erased <= n // 2:
                assert sum(b * b for _, b in blocks) == squared_erased_multiplicities(
                    n, d, erased
                )


def binomial_mass(n, p, erased):
    log_mass = (
        math.lgamma(n + 1)
        - math.lgamma(erased + 1)
        - math.lgamma(n - erased + 1)
        + erased * math.log(p)
        + (n - erased) * math.log1p(-p)
    )
    return math.exp(log_mass)


def rejection_bound(n, d, p, epsilon, cutoff_shift):
    mean = n * p
    sigma = math.sqrt(n * p * (1 - p))
    z = NormalDist().inv_cdf(1 - epsilon)
    cutoff = math.ceil(mean + z * sigma) + cutoff_shift
    singlet_dim = multiplicity((n // d,) * d)
    code_dim = min(singlet_dim, d ** (n - 2 * cutoff))
    assert isinstance(code_dim, int) and code_dim >= 1
    log_rate = math.log2(code_dim)
    log_normalization = math.log(code_dim) - math.log(singlet_dim)

    # A universal complex Gaussian Gram estimate with constant 20 controls
    # the sector filters and the global normalization, separately.
    normalization_deficit = 20 * math.exp(log_normalization / 2)
    below = []
    for erased in range(cutoff + 1):
        squared_mult_sum = squared_erased_multiplicities(n, d, erased)
        sector_deficit = 20 * math.exp(
            (log_normalization + math.log(squared_mult_sum)) / 2
        )
        conditional_bound = min(1, sector_deficit + normalization_deficit)
        below.append(binomial_mass(n, p, erased) * conditional_bound)
    tail = math.fsum(binomial_mass(n, p, e) for e in range(cutoff + 1, n + 1))
    loss_below_cutoff = math.fsum(below)
    return cutoff, log_rate, loss_below_cutoff, tail, sigma


def main():
    check_schur_dimensions()
    print("Schur dimension and block checks passed.")
    print("d=2, p=0.25, target rejection=0.10, cutoff shift=8")
    print("n      cutoff  log2(K)  below cutoff   binomial tail  total bound   sigma * below")
    for n in (128, 512, 2048, 8192):
        cutoff, log_rate, below, tail, sigma = rejection_bound(n, 2, 0.25, 0.1, 8)
        assert below + tail < 0.1
        print(
            f"{n:<6d} {cutoff:>6d}  {log_rate:>7.0f}  {below:>12.8f}"
            f"  {tail:>13.8f}  {below + tail:>11.8f}  {sigma * below:>13.8f}"
        )


if __name__ == "__main__":
    main()
