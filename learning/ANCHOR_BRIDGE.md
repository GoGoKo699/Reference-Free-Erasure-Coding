# Watrous bridge

John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), supplies the mathematical language for tensor symmetry, channel recovery, and random coding. The author’s public standard-layout manuscript has the section and theorem numbering used here. [Book and chapter downloads](https://cs.uwaterloo.ca/~watrous/TQI/)

| Read in Watrous | Use in this project |
| --- | --- |
| 2.1.3, “Reductions and purifications of quantum states” | Read a partial trace as discarding actual carriers. Construct the joint purification of the logical reference, erased carriers, and survivors. |
| 2.2.2, “Representations and characterizations of channels” | Use the Kraus and Choi representations to read a rank-one accepted Choi matrix as a scalar identity channel. The Stinespring representation gives the contraction used in the heralded decoder. |
| 3.2.1, “Elementary properties of the fidelity function,” and 3.2.2, “Characterizations of the fidelity function” | Distinguish the root fidelity from squared operational fidelity. Apply Uhlmann’s theorem (Theorem 3.22) to find a recovery isometry acting on the survivors. |
| 3.2.3, “Further properties of the fidelity function” | Convert trace-norm decoupling into a bound on entanglement infidelity using the Fuchs–van de Graaf inequalities. |
| 7.1.1, “The subspace of permutation-invariant vectors,” and 7.1.2, “The algebra of permutation-invariant operators” | Identify the actions of permutations and tensor powers. Follow the symmetric and antisymmetric projectors and the two-copy swap used in the random-code calculation. |
| 7.2.1, “Uniform spherical measure and Haar measure” | Interpret a Haar-distributed code as an isometry obtained by applying a uniformly random unitary to a fixed set of basis vectors. |
| 8.2.1, “Definitions of quantum capacity and related notions” | Interpret an entanglement-transmission test and its logical dimension. The ordinary erasure finite-blocklength converse is supplied separately in the scientific account. |

## Translate the notation

| Source concept | Project object |
| --- | --- |
| One system and its purifying register | The code half of a maximally entangled state and its untouched reference register $`R`$. After encoding, the joint pure state is on $`RBE`$, where $`B`$ survives and $`E`$ is erased. |
| $`F(\rho,\sigma)=\lVert\sqrt{\rho}\sqrt{\sigma}\rVert_1`$ | The square of Watrous’s fidelity is the operational score when the target is pure. The project uses entanglement infidelity $`1-\langle\Phi_K\rvert\rho_{R\hat L}\lvert\Phi_K\rangle`$. |
| Unitary transformations on a purifying register | For the actual reduction on $`RE`$, the purifying system is $`B`$. An isometry on $`B`$, with ancilla space if needed, is therefore a legal decoding operation for the known erasure flag. |
| $`U^{\otimes n}`$ and permutations of the $`n`$ factors | The unknown frame acts on every carrier by the same $`U`$. Permutations relabel the carriers and commute with that common rotation. |
| Haar measure on a unitary group | Haar measure for selecting the encoder acts on the singlet multiplicity space. The physical rotation acts on each carrier. Coding performance is uniform over that rotation. |

## Steps supplied by the project

1. **Resolve the two actions.** The [singlet spectrum](../science/spectrum.md) introduces the Schur–Weyl decomposition and the rectangular sector. The irreducible representation in that sector transforms by a power of the determinant, which equals one for $`SU(d)`$. Its separate permutation multiplicity supports the logical states.
2. **Calculate what survives.** The same proof pairs complementary Young diagrams across the erased and surviving subsets. A hook-length and Weyl dimension calculation identifies the largest marginal eigenvalue. Its constant-factor comparison with the fully mixed survivor state for extensive loss is what keeps the random-code dimension at the ordinary erasure scale.
3. **Build a recovery from decoupling.** The [achievability proof](../science/achievability.md) uses the two-copy moment to bound the part of the erased state that is correlated with $`R`$. Uhlmann’s theorem then identifies an isometry on $`B`$ that recovers the logical state. The [encoder and recovery](../science/encoder-and-recovery.md) specify this operation for each erasure flag.
4. **Average over losses.** Conditional error decays geometrically below the design threshold. The binomial tail above it accounts for the leading contribution to the fixed infidelity, and the ordinary erasure converse applies by setting the unknown rotation to the identity. See the [channel model and result](../science/model.md) and the [worked examples](WORKED_EXAMPLES.md).

## Exact recovery as a flagged operation

Write each encoded logical basis vector in an erased basis, with its surviving vectors as columns of a synthesis matrix. Use the Kraus and Choi representations to show that a successful decoder must send each erased column block to a scalar multiple of the logical identity. Stack the accepted Kraus operators into a contraction to obtain the Gram inequality. In a singlet sector, the receiver can discard the Schur representation factor and run this filter on its multiplicity register. The minimum singular value supplies a feasible filter, and a Schur-weighted Gaussian bound keeps its total rejection concentrated near the binomial quantile. [Exact heralded coding](../science/exact-heralded-erasure.md) · [Gram-matrix recovery criterion](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/main/science/exact_recovery.md)

Follow the [30-milestone map](MILESTONES.md) for the full reading order.

## A common frame on two unordered bags

Apply Watrous §§7.1–7.2 to two independent permutation actions and a single unitary action. Use §2.2.2 to dilate the [two-bag channel](../science/two-bag-purity.md). The register E in the two-copy calculation now indexes the Kraus list. Only the retained survivor register can be used for the purification isometry in §3.2. A receiver cannot condition on either the erased positions or the lost diagram. Work through the [two-bag exercise](MILESTONES.md#two-bag-exercise).
