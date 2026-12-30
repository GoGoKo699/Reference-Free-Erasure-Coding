# Reference-Free Erasure Coding

**Does an unknown collective rotation change how much quantum information a lossy block can carry?** For labelled carriers with independent flagged erasures, a code in the singlet sector attains the ordinary erasure channel's capacity and Gaussian dispersion.

Encode in the subspace invariant under a common rotation, transmit the physical carriers, and use the reported erasure pattern to choose a recovery. The encoding removes the rotation exactly. A bound on the survivor marginal keeps the error transition narrow as the number of losses varies.

| Quantity | Value | Regime |
| --- | --- | --- |
| Capacity per carrier | $`(1-2p)\log_2 d`$ | Fixed erasure probability $`0\lt p\lt 1/2`$ |
| Dispersion | $`4p(1-p)(\log_2 d)^2`$ | Fixed local dimension $`d\ge 2`$ |
| Achievable deficit from the normal expression | $`O(1)`$ bits | Fixed entanglement infidelity $`0\lt\varepsilon\lt 1`$ |

For a code of dimension $`K`$ using $`n`$ physical carriers, the achievable bound is

```math
\log_2 K \ge n(1-2p)\log_2 d
  + 2\sqrt{np(1-p)}\log_2 d\,\Phi^{-1}(\varepsilon)-O(1).
```

Here $`\Phi`$ is the standard normal cumulative distribution function. The ordinary erasure converse gives the same two leading terms with an $`O((\log n)^2)`$ upper remainder. The unknown rotation can therefore cost at most that remainder at fixed loss, while the singlet construction already attains the Gaussian expression to bounded backoff.

## Bounded expected losses and the largest multiplicity space

When the expected number of erasures stays bounded, [a code in a large Schur multiplicity space](science/extension.md) has optimal redundancy ((d−1)(d+2)/4) log₂ n + O(1) bits at fixed entanglement infidelity. For qubits the coefficient falls from 3/2 for the singlet construction to 1. The loss pattern is flagged and the guarantee is averaged over it.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Exact recovery with a success flag

A single singlet encoder also attains the same capacity and Gaussian term with bounded achievability backoff when each accepted recovery must be the logical identity times its success probability. This condition preserves every logical state entangled with an external reference. Failure is averaged over the iid erasure flags, and the decoder uses a separate trace-nonincreasing operation for each flag. The proof uses random singlet isometries and Schur multiplicity filters. [Exact heralded coding](science/exact-heralded-erasure.md)

[Covariant-Erasure-Yield](https://github.com/GoGoKo699/Covariant-Erasure-Yield) supplies the Gram-matrix criterion for exact recovery. The [eight-qubit sister example](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/main/science/singlet-erasure.md) applies it to two singlet Schur blocks at logical dimension three and compares their yield with an unconstrained Haar encoder.

## Two bags without slot labels

An unknown common rotation and independent scrambling within two bags leave a joint multiplicity available. With n packets of dimension 2n in each bag, any ⌊n/8⌋ deletions from the first bag still allow ⌊n/10⌋ logical qubits with exponentially small entanglement infidelity. A single decoder uses bag identities and sizes alone.

[Unordered Quantum Packets](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/main/science/two-bags.md) derives the two branching multiplicities of this channel. The [survivor-purity proof](science/two-bag-purity.md) shows why only one of them enters the spectral bound. A [six-packet calculation](verification/README.md#two-unordered-bags) illustrates how a single deletion can destroy a no-loss qubit. [Learning exercise](learning/MILESTONES.md#two-bag-exercise)

## Read the science

| Question | Source |
| --- | --- |
| What does a frame-independent code transmit, and how is error measured? | [Channel and theorem](science/model.md) |
| Why does the singlet sector's smaller dimension avoid a logarithmic rate loss? | [Survivor spectrum](science/spectrum.md) |
| How do conditional recovery and the erasure-count quantile combine? | [Coding bound and loss regimes](science/achievability.md) |
| Can the accepted map preserve every input and its reference exactly? | [Exact heralded coding](science/exact-heralded-erasure.md) |
| How are the encoder and flag-dependent recovery specified? | [Encoder and recovery](science/encoder-and-recovery.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |

The [Watrous bridge](learning/ANCHOR_BRIDGE.md), [30 milestones](learning/MILESTONES.md) and [worked examples](learning/WORKED_EXAMPLES.md) form the self-directed learning route. The [reading guide](llms.txt) maps questions to authoritative results. See [reproduction instructions](verification/README.md) for the finite checks.

## Scope

For the labelled-carrier results, carrier identities and erasure flags are available. The unknown rotation is common to a block and can change between blocks. The labelled guarantees average over loss patterns and hold uniformly over the rotation. The two-bag variant has growing packet dimension and a uniform guarantee over fixed cuts. For the original entanglement-infidelity guarantee, the Clifford and inverse Schur transform give a polynomial-size encoder at controlled synthesis accuracy. The exact heralded construction uses a Haar encoder and joint local recovery operations. Gate complexity for the exact construction and the optimal overhead for vanishing loss rates with diverging expected loss remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
