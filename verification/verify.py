"""Check singlet spectra, Haar decoupling moments, and finite-block bounds."""

from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import factorial, log, prod

import numpy as np
from scipy.linalg import eigvalsh, null_space
from scipy.special import gammaln
from scipy.stats import binom, norm


@cache
def schur_dimensions(partition):
    """Return the Specht multiplicity and the unitary irrep dimension."""
    dimension = len(partition)
    shifted = [part + dimension - 1 - i for i, part in enumerate(partition)]
    vandermonde = prod(
        left - right for left, right in combinations(shifted, 2)
    )
    specht = Fraction(
        factorial(sum(partition)) * vandermonde,
        prod(factorial(value) for value in shifted),
    )
    irrep = Fraction(vandermonde, prod(factorial(i) for i in range(dimension)))
    assert specht.denominator == irrep.denominator == 1
    return int(specht), int(irrep)


def partitions(total, rows, max_part):
    if rows == 0:
        if total == 0:
            yield ()
        return
    for head in range(min(total, max_part), -1, -1):
        for tail in partitions(total - head, rows - 1, head):
            yield (head, *tail)


def retained_spectrum(dimension, size, erasures):
    """Return a map from positive eigenvalue to total multiplicity."""
    width = size // dimension
    rank, _ = schur_dimensions((width,) * dimension)
    spectrum = {}
    for erased in partitions(erasures, dimension, width):
        retained = tuple(width - part for part in reversed(erased))
        erased_multiplicity, erased_irrep = schur_dimensions(erased)
        retained_multiplicity, retained_irrep = schur_dimensions(retained)
        assert erased_irrep == retained_irrep
        value = Fraction(erased_multiplicity, rank * erased_irrep)
        spectrum[value] = spectrum.get(value, 0) + retained_multiplicity * retained_irrep
    return spectrum


def exact_marginal_norm(dimension, size, erasures):
    width = size // dimension
    quotient, remainder = divmod(erasures, dimension)
    return Fraction(
        factorial(erasures) * prod(factorial(width + i) for i in range(dimension)),
        factorial(size) * prod(
            factorial(quotient + dimension - 1 - i + (i < remainder))
            for i in range(dimension)
        ),
    )


def check_exact_spectra():
    cases = 0
    for dimension in (2, 3, 4, 5):
        for width in range(1, 9):
            size = dimension * width
            for erasures in range(size + 1):
                spectrum = retained_spectrum(dimension, size, erasures)
                assert sum(value * count for value, count in spectrum.items()) == 1
                assert max(spectrum) == exact_marginal_norm(dimension, size, erasures)
                cases += 1
    return cases


@cache
def dense_singlet_basis(dimension, size):
    """Find the zero-weight kernel of the collective simple raising operators."""
    digits = list(product(range(dimension), repeat=size))
    width = size // dimension
    balanced = [
        index for index, word in enumerate(digits)
        if all(word.count(symbol) == width for symbol in range(dimension))
    ]
    strides = [dimension ** (size - 1 - i) for i in range(size)]
    raising = np.zeros((len(digits), len(balanced)))
    for column, index in enumerate(balanced):
        for symbol, stride in zip(digits[index], strides):
            if symbol:
                raising[index - stride, column] += 1
    # The simple generators have different output weights and disjoint row sets.
    kernel = null_space(raising[np.any(raising, axis=1)])
    basis = np.zeros((len(digits), kernel.shape[1]))
    basis[balanced, :] = kernel
    return basis


def marginal(state, dimension, size, erasures):
    erased_size = dimension ** erasures
    kept_size = dimension ** (size - erasures)
    tensor = state.reshape(erased_size, kept_size, erased_size, kept_size)
    return np.trace(tensor, axis1=0, axis2=2)


def check_dense_spectra():
    cases = 0
    maximum_difference = 0.0
    for dimension, size in ((2, 2), (2, 4), (2, 6), (2, 8), (3, 3), (4, 4)):
        basis = dense_singlet_basis(dimension, size)
        rank, _ = schur_dimensions((size // dimension,) * dimension)
        assert basis.shape[1] == rank
        state = basis @ basis.T / rank
        for erasures in range(size + 1):
            observed = eigvalsh(marginal(state, dimension, size, erasures))
            spectrum = retained_spectrum(dimension, size, erasures)
            positive = [float(value) for value, count in spectrum.items() for _ in range(count)]
            expected = sorted(positive + [0.0] * (observed.size - len(positive)))
            difference = float(np.max(np.abs(observed - expected)))
            assert difference < 1e-12
            maximum_difference = max(maximum_difference, difference)
            cases += 1
    return cases, maximum_difference


def mutually_unbiased_bases(rank):
    """Generate complete basis families for the two sector ranks used below."""
    yield np.eye(rank)
    if rank == 2:
        yield np.array([[1, 1], [1, -1]]) / np.sqrt(2)
        yield np.array([[1, 1], [1j, -1j]]) / np.sqrt(2)
        return
    assert rank == 5
    rows = np.arange(rank)[:, None]
    columns = np.arange(rank)[None, :]
    for slope in range(rank):
        phase = (slope * rows**2 + rows * columns) % rank
        yield np.exp(2j * np.pi * phase / rank) / np.sqrt(rank)


def reduced_code_state(code, erasures, size):
    """Trace out the surviving qubits from the encoded maximally entangled state."""
    message_size = code.shape[1]
    erased_size, kept_size = 2**erasures, 2 ** (size - erasures)
    amplitudes = code.reshape(erased_size, kept_size, message_size).transpose(2, 0, 1)
    flattened = amplitudes.reshape(message_size * erased_size, kept_size)
    return flattened @ flattened.conj().T / message_size


def check_haar_moments():
    cases = 0
    projector_difference = 0.0
    decoupling_difference = 0.0
    for size in (4, 6):
        singlet = dense_singlet_basis(2, size)
        rank = singlet.shape[1]
        sector_state = singlet @ singlet.T / rank
        bases = tuple(mutually_unbiased_bases(rank))
        swap = np.eye(rank**2).reshape(rank, rank, rank, rank).swapaxes(2, 3)
        swap = swap.reshape(rank**2, rank**2)
        for message_size in range(1, rank + 1):
            # A uniformly chosen subset from a complete family of unbiased bases
            # has the same projector second moment as a Haar subspace.
            codes = [
                basis[:, columns] for basis in bases
                for columns in combinations(range(rank), message_size)
            ]
            projectors = [code @ code.conj().T for code in codes]
            ensemble_moment = np.mean([np.kron(p, p) for p in projectors], axis=0)
            identity_weight = (message_size**2 - message_size / rank) / (rank**2 - 1)
            swap_weight = (message_size - message_size**2 / rank) / (rank**2 - 1)
            haar_moment = identity_weight * np.eye(rank**2) + swap_weight * swap
            difference = float(np.max(np.abs(ensemble_moment - haar_moment)))
            assert difference < 1e-12
            projector_difference = max(projector_difference, difference)

            physical_codes = [singlet @ code for code in codes]
            for erasures in range(size + 1):
                omega_b = marginal(sector_state, 2, size, erasures)
                omega_e = marginal(sector_state, 2, size, size - erasures)
                target = np.kron(np.eye(message_size) / message_size, omega_e)
                squared_norms = [
                    np.linalg.norm(reduced_code_state(code, erasures, size) - target) ** 2
                    for code in physical_codes
                ]
                coefficient = (rank**2 - rank / message_size) / (rank**2 - 1)
                theory = coefficient * (np.sum(omega_b**2) - np.sum(omega_e**2) / rank)
                difference = abs(float(np.mean(squared_norms)) - theory)
                assert difference < 1e-12
                decoupling_difference = max(decoupling_difference, difference)
                cases += 1
    return cases, projector_difference, decoupling_difference


def log_marginal_norms(dimension, size):
    erased = np.arange(size + 1)
    width = size // dimension
    quotient, remainder = divmod(erased, dimension)
    row = np.arange(dimension)
    offsets = dimension - 1 - row
    numerator = gammaln(width + offsets + 1).sum()
    denominator = gammaln(quotient[:, None] + offsets + (row < remainder[:, None]) + 1)
    log_norms = gammaln(erased + 1) - gammaln(size + 1) + numerator - denominator.sum(axis=1)
    spots = [0, 1, size // 2, size]
    exact = [exact_marginal_norm(dimension, size, erasures) for erasures in spots]
    exact_logs = [log(value.numerator) - log(value.denominator) for value in exact]
    assert np.allclose(log_norms[spots], exact_logs, rtol=0, atol=1e-10)
    return log_norms


def check_binomial_smoothing():
    cases = 0
    maximum_shortfall = {}
    settings = product((2, 3), (192, 384, 768, 1536, 3072), (0.1, 0.25, 0.4))
    for dimension, size, probability in settings:
        erased = np.arange(size + 1)
        log_d = np.log(dimension)
        log_norms = log_marginal_norms(dimension, size)
        log_conditional = (erased * log_d + log_norms) / 2
        masses = binom.pmf(erased, size, probability)
        sector_rank, _ = schur_dimensions((size // dimension,) * dimension)
        maximum_logical_qudits = int(log(sector_rank, dimension))
        if dimension ** maximum_logical_qudits > sector_rank:
            maximum_logical_qudits -= 1
        if dimension ** (maximum_logical_qudits + 1) <= sector_rank:
            maximum_logical_qudits += 1

        def bounded_infidelity(logical_qudits):
            log_bound = log_conditional + logical_qudits * log_d / 2
            return float(np.dot(masses, np.exp(np.minimum(0, log_bound))))

        minimum_erased = int(np.ceil(size * probability / 2))
        log_scaled_norms = log_norms + (size - erased) * log_d
        marginal_prefactor = np.exp(np.max(log_scaled_norms[minimum_erased:]) / 2)
        low_tail = binom.cdf(minimum_erased - 1, size, probability)
        for infidelity in (0.05, 0.2, 0.6, 0.9):
            threshold = int(binom.ppf(1 - infidelity, size, probability))
            logical_qudits = size - 2 * threshold
            upper_tail = binom.sf(threshold, size, probability)
            geometric_bound = marginal_prefactor * masses.max() * dimension / (dimension - 1)
            assert bounded_infidelity(logical_qudits) <= low_tail + upper_tail + geometric_bound + 1e-12

            lower, upper = 0, maximum_logical_qudits + 1
            assert bounded_infidelity(lower) <= infidelity
            while upper - lower > 1:
                middle = (upper + lower) // 2
                if bounded_infidelity(middle) <= infidelity:
                    lower = middle
                else:
                    upper = middle
            gaussian = size * (1 - 2 * probability)
            gaussian += 2 * np.sqrt(size * probability * (1 - probability)) * norm.ppf(infidelity)
            shortfall = gaussian - lower
            maximum_shortfall[dimension] = max(maximum_shortfall.get(dimension, 0), shortfall)
            cases += 1
    return cases, maximum_shortfall


def main():
    print(f"Exact rational spectral checks: {check_exact_spectra()}")
    cases, difference = check_dense_spectra()
    print(f"Independent dense spectral comparisons: {cases} (maximum error {difference:.3e})")
    cases, projector_difference, decoupling_difference = check_haar_moments()
    print(f"Haar decoupling moment comparisons: {cases} "
          f"(maximum error {decoupling_difference:.3e})")
    print(f"Maximum projector second-moment error: {projector_difference:.3e}")
    cases, shortfalls = check_binomial_smoothing()
    print(f"Finite-size smoothing comparisons: {cases}")
    for dimension, shortfall in shortfalls.items():
        print(f"Largest Gaussian benchmark minus certified log_d M for d={dimension}: "
              f"{shortfall:.3f}")


if __name__ == "__main__":
    main()
