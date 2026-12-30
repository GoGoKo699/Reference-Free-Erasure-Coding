# Related work and attribution

The result combines two established lines of work: using invariant sectors for communication without a shared reference frame, and coding for ordinary flagged erasures. The new coding step is that the reduced singlet projector has sufficient effective dimension after extensive loss to retain the ordinary erasure channel's Gaussian rate. The proof uses standard Schur branching, second-moment decoupling, and binomial smoothing.

## Bartlett2003

Stephen D. Bartlett, Terry Rudolph, and Robert W. Spekkens, [Classical and Quantum Communication without a Shared Reference Frame](https://arxiv.org/abs/quant-ph/0302111), *Physical Review Letters* **91**, 027901 (2003).

They encode quantum information in invariant multiplicity degrees of freedom to eliminate a collective frame mismatch and attain the noiseless leading rate. The present code instead selects a subspace that can withstand independent physical loss and tracks the fixed-error correction at positive loss probability.

## MigdalBanaszek2011

Piotr Migdał and Konrad Banaszek, [Immunity of Information Encoded in Decoherence-Free Subspaces to Particle Loss](https://arxiv.org/abs/1107.3786), *Physical Review A* **84**, 052318 (2011).

They use the same collective $`SU(d)`$ symmetry and prove exact protection of the full invariant subspace against removal of one physical qudit. They give an example showing why multiple losses require a different argument. The present code selects a subspace of that invariant sector, handles a linear number of independent flagged losses at fixed infidelity, and quantifies the resulting code size.

## Rectangular Schur marginals

Matthias Christandl, Robert König, Graeme Mitchison, and Renato Renner, [One-and-a-Half Quantum de Finetti Theorems](https://arxiv.org/abs/quant-ph/0602130), *Communications in Mathematical Physics* **273**, 473–498 (2007), give the Schur branching and rectangular Werner marginal formulas in Section III. The spectral decomposition of the maximally mixed singlet follows from that framework. We use the largest eigenvalue and the purity of the reduction as decoupling parameters. The coding statement depends on cancellation of the polynomial dimension factors at extensive loss.

## KongLiu2022

Linghang Kong and Zi-Wen Liu, [Near-Optimal Covariant Quantum Error-Correcting Codes from Random Unitaries with Symmetries](https://arxiv.org/abs/2112.01498), *PRX Quantum* **3**, 020314 (2022).

They use symmetric random unitaries and partial decoupling to study approximate covariant error correction, including a single logical qudit transforming nontrivially under $`SU(d)`$ and a single lost qudit. In the present model the logical representation is trivial, the code dimension grows exponentially with block length, and the receiver handles independent physical erasures at a fixed positive rate.

## Wilde2026

Mark M. Wilde, [Second-Order Asymptotics for the Quantum and Private Capacities of the Erasure Channel](https://arxiv.org/abs/2611.32395), arXiv:2611.32395v1 (2026).

Theorem 3.1 gives the ordinary erasure channel's normal approximation under unassisted parallel entanglement transmission. Its entanglement infidelity is one minus the overlap with the maximally entangled target. The converse has an $`O((\log n)^2)`$ upper remainder. Proposition C.1 and Corollary C.2 give the ordinary Haar-code lower bound and bounded-backoff binomial smoothing. The present construction proves a comparable transition inside the singlet sector. Fixing the unknown rotation to the identity makes the ordinary converse applicable.

## Encoder and recovery tools

- Dave Bacon, Isaac Chuang, and Aram Harrow, [Efficient Quantum Circuits for Schur and Clebsch-Gordan Transforms](https://arxiv.org/abs/quant-ph/0407082), *Physical Review Letters* **97**, 170502 (2006), provide the efficient change of basis.
- Robert König and John A. Smolin, [How to Efficiently Select an Arbitrary Clifford Group Element](https://arxiv.org/abs/1406.2170), *Journal of Mathematical Physics* **55**, 122202 (2014), give uniform Clifford sampling and discuss the exact second moment.
- John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press (2018), provides the purification and fidelity tools for the deterministic decoder.

[Model](../science/model.md) · [Spectrum](../science/spectrum.md) · [Coding proof](../science/achievability.md)

## Two bags and a common frame

The [two-bag result](../science/two-bag-purity.md) combines a common reference frame mismatch with independent permutations and an extensive worst-case loss. Its [companion proof](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/main/science/two-bags.md) supplies the common multiplicity, fixed-cut reduction and both branching indices.

- I. Pak, G. Panova and D. Yeliussizov, [On the largest Kronecker and Littlewood–Richardson coefficients](https://arxiv.org/abs/1804.04693), JCTA 165 (2019), 44–77, study the size of large multiplicities. Dimension estimates motivate the encoding. A separate weighted recoupling estimate is needed after deletion.
- Y. Ouyang, [Permutation-invariant quantum coding for quantum deletion channels](https://arxiv.org/abs/2102.02494), connects permutation invariance to deletion correction. Here locally mixed permutation registers allow general shapes and a shared unitary acts across the bags.
- J. Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.2, 3.2, 7.1–7.2, supplies channel dilations, fidelity and Haar integration.
