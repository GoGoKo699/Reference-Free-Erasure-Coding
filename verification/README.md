# Verification

Run the script from the repository root with Python 3.11 or later. The reference run used Python 3.12.14, NumPy 2.3.5, and SciPy 1.17.0.

```sh
python -m pip install numpy scipy
python verification/verify.py
python verification/verify_quantile.py
```

| Check | Calculation |
| --- | --- |
| Exact spectrum | Enumerate the erased partitions and their complementary survivor partitions for $d=2,3,4,5$. Check exact rational trace normalization and compare the largest eigenvalue with the balanced-partition factorial formula. |
| Dense spectrum | Build the singlet projector in the computational basis by imposing zero weight and annihilation by the collective simple raising operators. Trace out the erased sites and compare every eigenvalue with the Schur calculation. |
| Haar moments | Enumerate subspaces from complete families of mutually unbiased bases in sector dimensions two and five. Compare their projector second moment with the Haar formula, then evaluate the mean squared Hilbert–Schmidt decoupling error independently through explicit partial traces. |
| Binomial smoothing | Compare the direct binomial average of the clipped conditional error bound with its two tails and geometric middle bound. Compute the maximum integer $\log_d M$ certified by the direct average for each tested parameter set. |

The [exact heralded quantile check](verify_quantile.py) uses the Python standard library. It checks that the Schur multiplicity products sum to the singlet dimension, reproduces the two eight-qubit blocks, and evaluates the exact-heralded failure bound on a fixed-loss numerical grid. The output separates the probability of counts above the cutoff from the bound on rejected mass below it. The reported values evaluate a sufficient bound with floating-point binomial probabilities. The [proof](../science/exact-heralded-erasure.md) gives the asymptotic estimate.

The Haar comparison uses a deterministic ensemble. For each basis, take all subsets of the specified cardinality with equal weight. The projector second moment tests the one- and two-column terms supplied by the complete mutually unbiased bases. The decoupling norm is invariant under the choice of basis within each selected subspace.

The finite-size calculation covers $d=2,3$, five block sizes from 192 to 3072, three erasure probabilities, and four infidelities. Its Gaussian shortfalls describe that grid and the stated sufficient bound. The proof supplies the asymptotic estimate.

## Bounded expected losses and the largest multiplicity space

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.

## Two unordered bags

Run `python3 verification/check_two_bags.py` using NumPy. The [test](check_two_bags.py) builds adjacent transpositions in Young's orthogonal basis for (3,2,1). It uses the class sum eigenvalues, equal to the sum of box contents for a shape, to form the initial and final projectors. The six probabilities for a maximally mixed multiplicity are (7,6,3,3,6,7)/32. Check that the purity is 47/256 and the largest probability is 7/32, below the row bound 1/4. This [finite example](../science/two-bag-purity.md#one-deletion-can-destroy-a-no-loss-qubit) has one deletion in three first-bag slots. It tests the reduction independently of the asymptotic entropy estimate.
