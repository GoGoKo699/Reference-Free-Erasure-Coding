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

## Read the science

| Question | Source |
| --- | --- |
| What does a frame-independent code transmit, and how is error measured? | [Channel and theorem](science/model.md) |
| Why does the singlet sector's smaller dimension avoid a logarithmic rate loss? | [Survivor spectrum](science/spectrum.md) |
| How do conditional recovery and the erasure-count quantile combine? | [Coding bound and loss regimes](science/achievability.md) |
| How are the encoder and flag-dependent recovery specified? | [Encoder and recovery](science/encoder-and-recovery.md) |
| Which ingredients come from prior work? | [Related work](references/RELATED_WORK.md) · [Bibliography](references/references.bib) |

The [Watrous bridge](learning/ANCHOR_BRIDGE.md), [30 milestones](learning/MILESTONES.md) and [worked examples](learning/WORKED_EXAMPLES.md) form the self-directed learning route. The [reading guide](llms.txt) maps questions to authoritative results. See [reproduction instructions](verification/README.md) for the finite checks.

## Scope

Carrier identities and erasure flags are available. The unknown rotation is common to a block and can change between blocks. The guarantee is entanglement infidelity averaged over loss patterns, uniformly over the rotation. The construction uses joint local operations at the encoder and decoder. The Clifford and inverse Schur transform give a polynomial-size encoder at controlled synthesis accuracy. The recovery's gate complexity and the optimal overhead as the loss rate vanishes remain open.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
