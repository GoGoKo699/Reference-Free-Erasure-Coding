# Project understanding map

The map has **30 milestones**. The first 12 introduce the communication task, tensor symmetry, and recovery tools. The remaining 18 follow the proof from the singlet spectrum to finite-blocklength coding and resource costs. The [Watrous bridge](ANCHOR_BRIDGE.md) connects the textbook to the project. The [worked examples](WORKED_EXAMPLES.md) illustrate the key calculations.

## Background and preliminaries

### M01 Labelled qudit carriers

**Question.** What travels from sender to receiver?  
**Target.** Identify the $`n`$ tensor factors of $`(\mathbb C^d)^{\otimes n}`$ with separate labelled carriers and distinguish them from the logical register.  
**Prerequisites.** None.  
**Connection.** Known carrier labels make an erasure flag a subset of tensor factors. [Channel model](../science/model.md)

### M02 A common unknown frame

**Question.** What makes frame uncertainty collective?  
**Target.** Read $`U^{\otimes n}`$ as the same unknown basis rotation on every carrier and distinguish a uniform performance guarantee from a Haar average over physical rotations.  
**Prerequisites.** M01.  
**Connection.** Exact invariance under the common rotation permits the same encoder for every value of $`U`$. [Channel model](../science/model.md)

### M03 Flagged independent erasure

**Question.** What information does the receiver learn about a loss?  
**Target.** Associate an erasure flag with a subset $`E`$ of discarded carriers, its complement $`B`$, and its probability $`p^{|E|}(1-p)^{|B|}`$.  
**Prerequisites.** M01.  
**Connection.** The decoder may adapt to the subset while the encoder is fixed before the losses occur. [Channel model](../science/model.md)

### M04 Entanglement transmission

**Question.** How does the performance test detect loss of quantum coherence?  
**Target.** Prepare $`|\Phi_K\rangle`$ between an untouched reference $`R`$ and the logical input, then measure the squared overlap of the decoded pair with that initial state.  
**Prerequisites.** M01, M03.  
**Connection.** The test checks preservation of correlations with the reference and defines the error averaged over flags. [Channel model](../science/model.md)

### M05 Partial trace and the complementary state

**Question.** What do the discarded carriers learn about the encoded input?  
**Target.** Read $`\rho_{RE}=\mathrm{Tr}_B\rho_{RBE}`$ and understand why closeness to a product with the maximally mixed reference signifies little reference leakage.  
**Prerequisites.** M03, M04.  
**Connection.** The proof bounds this leakage to establish what the surviving carriers can recover. [Decoupling argument](../science/achievability.md)

### M06 Purifications and recovery

**Question.** How can a comparison on $`RE`$ give an operation on $`B`$?  
**Target.** Apply Uhlmann’s theorem to the actual and target reductions. Identify the purifying register as the receiver’s input and translate root fidelity into the squared recovery score.  
**Prerequisites.** M04, M05.  
**Connection.** The resulting isometry, followed by disposal of a register, defines a physical recovery channel. [Watrous bridge](ANCHOR_BRIDGE.md) · [Recovery](../science/encoder-and-recovery.md)

### M07 Permutations commute with common rotations

**Question.** Why is it possible to separate these two actions?  
**Target.** Check on product vectors that a carrier permutation and applying the same $`U`$ on each factor give the same answer in either order.  
**Prerequisites.** M01, M02.  
**Connection.** Their commuting actions lead to sector and multiplicity labels. [Watrous bridge](ANCHOR_BRIDGE.md) · [Singlet spectrum](../science/spectrum.md)

### M08 Schur sectors and multiplicity

**Question.** Where can information be stored when many copies of an irreducible representation occur?  
**Target.** Interpret a Schur block $`V_\lambda\otimes M_\lambda`$. The common rotation acts on $`V_\lambda`$ and permutations act on $`M_\lambda`$.  
**Prerequisites.** M07.  
**Connection.** The rectangular block will have a one-dimensional rotation representation and a large logical multiplicity. [Singlet spectrum](../science/spectrum.md)

### M09 Partitions and dimension counts

**Question.** What do the rows of a Young diagram count here?  
**Target.** Read a partition of a carrier count, pad it by zeros to $`d`$ rows, and distinguish the tableau count $`f^\lambda`$ from the unitary representation dimension.  
**Prerequisites.** M08.  
**Connection.** Both dimensions enter the surviving spectrum, with different roles in eigenvalues and degeneracies. [Singlet spectrum](../science/spectrum.md)

### M10 Haar-distributed encoders

**Question.** Which operation is randomized in the proof?  
**Target.** Construct a random $`K`$-column isometry by applying a Haar unitary on the encoding space to a fixed $`K`$-dimensional domain.  
**Prerequisites.** M04, M08.  
**Connection.** One analyzes the ensemble before fixing one encoder for the actual communication protocol. [Watrous bridge](ANCHOR_BRIDGE.md) · [Achievability](../science/achievability.md)

### M11 Two-copy swap and purity

**Question.** How does a second moment measure the size of a reduction?  
**Target.** Use $`\mathrm{Tr}[(A\otimes A)F]=\mathrm{Tr}(A^2)`$, with $`F`$ the swap, and relate the Hilbert–Schmidt norm to trace norm on a finite support.  
**Prerequisites.** M05, M07, M10.  
**Connection.** A two-copy average provides a computable bound on the first-moment recovery error. [Achievability](../science/achievability.md)

### M12 Binomial counts and normal quantiles

**Question.** What are the typical range and upper tail of the total number of erasures?  
**Target.** Obtain the mean $`np`$ and variance $`np(1-p)`$ of $`|E|`$ and interpret the Gaussian quantile attached to a fixed upper-tail probability.  
**Prerequisites.** M03.  
**Connection.** The quantile controls the finite-blocklength correction to the code size. [Achievability](../science/achievability.md)

## Scientific argument

### M13 Rectangular sector and exact frame invariance

**Question.** Which sector can carry a whole quantum message through every common frame?  
**Target.** For $`n=dm`$, identify $`(m^d)`$ as the rectangular sector and explain why its one-dimensional unitary representation acts as the identity on $`SU(d)`$.  
**Prerequisites.** M02, M08, M09.  
**Connection.** Every encoded superposition in the sector has the same invariance. [Singlet spectrum](../science/spectrum.md)

### M14 The maximally mixed singlet

**Question.** Which state governs average leakage of a random singlet code?  
**Target.** Introduce the singlet projector $`P`$, its rank $`D`$, and the reductions $`\Omega_B`$ and $`\Omega_E`$ of $`P/D`$.  
**Prerequisites.** M05, M10, M13.  
**Connection.** These reductions describe the ensemble and supply the purity entering the decoupling bound. [Singlet spectrum](../science/spectrum.md) · [Achievability](../science/achievability.md)

### M15 Complementary Young diagrams

**Question.** Which erased and surviving sectors can contribute to the global singlet?  
**Target.** Given an erased diagram $`\mu`$ inside the rectangle, form the survivor diagram by reversing the row order of its complement. Relate the resulting representations by duality.  
**Prerequisites.** M03, M09, M13.  
**Connection.** Each compatible pair has one invariant vector in its two representation factors. [Singlet spectrum](../science/spectrum.md)

### M16 The eigenvalues and degeneracies

**Question.** What does tracing a singlet block over its erased factors produce?  
**Target.** Show that a maximally entangled vector in a pair of dual irreducible representations leaves the maximally mixed state on the surviving representation. Include the erased and retained multiplicities in the eigenvalue and its repetition count.  
**Prerequisites.** M05, M14, M15.  
**Connection.** This gives the full nonzero spectrum before any bounds or approximations. [Singlet spectrum](../science/spectrum.md) · [Worked examples](WORKED_EXAMPLES.md)

### M17 Hook and Weyl cancellation

**Question.** Why does a ratio of dimensions reduce to a factorial product?  
**Target.** Use the common Vandermonde factor in the tableau and representation dimensions to express the sector eigenvalue through shifted-row factorials.  
**Prerequisites.** M09, M16.  
**Connection.** The resulting scalar product makes the comparison across allowed diagrams explicit. [Singlet spectrum](../science/spectrum.md)

### M18 Balancing the erased diagram

**Question.** Which sector has the largest eigenvalue?  
**Target.** Move a box from a longest row to a shortest row while maintaining partition order. Show that the factorial product decreases until the row lengths differ by at most one.  
**Prerequisites.** M15, M17.  
**Connection.** A deterministic optimizer replaces a bound that would have paid for all possible diagrams. [Singlet spectrum](../science/spectrum.md)

### M19 The erased-fraction dependence

**Question.** When does the surviving reduction have eigenvalues of order $`d^{-|B|}`$?  
**Target.** Use the balanced factorial ratio to trace the factor $`[(n+1)/(|E|+1)]^{(d^2-1)/2}`$. See why an extensive number of erasures keeps this factor bounded.  
**Prerequisites.** M12, M18.  
**Connection.** This scale is what preserves the ordinary fixed-loss dispersion. The same factor grows at sparse loss. [Singlet spectrum](../science/spectrum.md) · [Achievability](../science/achievability.md)

### M20 A second moment within the singlet

**Question.** Which quantities survive the Haar average?  
**Target.** Use identity and swap on two copies of the encoding space to identify how $`\mathrm{Tr}\Omega_B^2`$ and $`\mathrm{Tr}\Omega_E^2`$ enter the averaged squared leakage.  
**Prerequisites.** M10, M11, M14.  
**Connection.** State-dependent fluctuations reduce to a purity calculation for the fixed singlet projector. [Achievability](../science/achievability.md)

### M21 From purity to conditional error

**Question.** Why does the exponent contain the difference between surviving and erased carrier counts?  
**Target.** Combine the trace-norm conversion factor $`\sqrt{Kd^{|E|}}`$ with the purity bound on $`\Omega_B`$ and the fidelity guarantee.  
**Prerequisites.** M06, M11, M19, M20.  
**Connection.** This yields the conditional scale $`\sqrt{K\,d^{2|E|-n}}`$ up to a constant in the extensive-loss regime. [Achievability](../science/achievability.md)

### M22 Recovery for a known flag

**Question.** How does the receiver obtain a channel for a particular subset?  
**Target.** Form an overlap operator between purifications of the actual complementary state and a target product state. Use its polar factor on the survivor register and discard the auxiliary output.  
**Prerequisites.** M03, M06, M14, M21.  
**Connection.** The decoder can be specified from the code and flag using classical matrix data. [Recovery](../science/encoder-and-recovery.md)

### M23 One encoder and many flags

**Question.** Why does an ensemble bound certify a single code?  
**Target.** Average the error of each flag-dependent decoder over flags, interchange the two expectations, and select an encoder with averaged error at most the bound.  
**Prerequisites.** M03, M10, M22.  
**Connection.** The conclusion uses a single fixed encoder and the channel’s actual flag probabilities. [Achievability](../science/achievability.md)

### M24 A threshold and its geometric error profile

**Question.** How does choosing $`K\approx d^{n-2t}`$ organize the finite-blocklength proof?  
**Target.** Interpret the loss count $`t`$ as a design threshold. For $`|E|\le t`$, locate the factor $`d^{|E|-t}`$ in the conditional error. For larger erasures use the universal error bound of one.  
**Prerequisites.** M12, M21, M23.  
**Connection.** The average splits into an upper tail and a controlled contribution from below the threshold. [Achievability](../science/achievability.md) · [Worked examples](WORKED_EXAMPLES.md)

**Exact-recovery exercise.** Derive the filter from the least singular value of each Schur synthesis block. Apply Cauchy–Schwarz with the Schur weights to recover the geometric rejection profile for the exact accepted operation. [Exact heralded coding](../science/exact-heralded-erasure.md)

### M25 Local binomial smoothing

**Question.** Why is a constant shift of the threshold sufficient at fixed loss probability?  
**Target.** Multiply the geometric profile by the largest binomial point mass and sum. Relate the resulting $`O(n^{-1/2})`$ contribution to the probability removed by shifting a fixed Gaussian quantile by a constant number of carriers.  
**Prerequisites.** M12, M24.  
**Connection.** This preserves an $`O(1)`$ achievability remainder in the log code dimension. [Achievability](../science/achievability.md)

### M26 Capacity and dispersion

**Question.** How do the two leading terms arise from the choice of threshold?  
**Target.** Substitute the binomial quantile into $`(n-2t)\log_2d`$ and obtain the capacity and the square-root correction under the fixed-infidelity convention.  
**Prerequisites.** M04, M12, M25.  
**Connection.** The mean loss fixes the first-order rate, and fluctuations determine the Gaussian coefficient. [Channel model](../science/model.md) · [Achievability](../science/achievability.md)

### M27 Converse by fixing the reference frame

**Question.** Why can ordinary erasure bound any reference-free code?  
**Target.** Specialize a uniform rotation guarantee to $`U=I`$ and apply the finite-blocklength ordinary erasure converse with the same fidelity criterion.  
**Prerequisites.** M02, M04, M26.  
**Connection.** This matches the capacity and dispersion. The stated achievability and available converse have different remainder bounds. [Channel model](../science/model.md)

### M28 Turning the ensemble into a circuit

**Question.** How can a finite random circuit replace the Haar encoder?  
**Target.** Embed a power-of-two basis subspace into the rectangular sector, use a uniform Clifford for the required two-copy average, and identify the role of coherent tableau unranking and inverse Schur conversion.  
**Prerequisites.** M09, M13, M20, M23.  
**Connection.** The dimension rounding and restriction affect the purity bound by a constant factor, allowing a circuit implementation at the same asymptotic scale. [Encoder and recovery](../science/encoder-and-recovery.md)

### M29 Scope of the guarantees

**Question.** Which changes require further proofs?  
**Target.** Distinguish independent averaged flags from a worst-flag guarantee, maximally entangled input infidelity from diamond error, and a polynomial encoder from the complexity of the specified recovery. Interpret any sparse-loss result in its own parameter regime.  
**Prerequisites.** M04, M19, M23, M27, M28.  
**Connection.** Each guarantee belongs to a specific test, limit, and resource model. [Channel model](../science/model.md) · [Achievability](../science/achievability.md) · [Encoder and recovery](../science/encoder-and-recovery.md)

### M30 The complete reference-free code

**Question.** Why can the same ordinary-erasure dispersion survive the added frame uncertainty?  
**Target.** Explain the chain from the rectangular singlet through the balanced marginal, fixed-code decoupling, recovery, and binomial smoothing to the ordinary-erasure comparison.  
**Prerequisites.** M16, M19, M22, M25, M26, M27, M28, M29.  
**Connection.** Attribute exact frame elimination to the encoding sector and the fixed-error finite-blocklength guarantee to its spectrum and the coding argument. [Project overview](../README.md) · [Scientific model](../science/model.md)

## Apply the final milestone

**Compare singlet and multiplicity codes.** For six qubits the multiplicities at spins 3, 2, 1 and 0 are 1, 5, 9 and 5. Verify them by successive differences of binomial coefficients. At spin 1 an unknown rotation acts on the three-dimensional spin factor, leaving the nine-dimensional multiplicity usable. Trace one carrier to see why a diagram label and a branching path must be distinguished.

[Full derivation](../science/extension.md) · [Overview](../README.md)

## Two-bag exercise

- **M07–M09.** Replace labelled erasures with [two unordered bags](../science/two-bag-purity.md). Couple the two unitary factors under their common action. Decide which diagram labels the receiver can obtain without slot identities.
- **M16 and M20–M21.** In the [one-deletion example](../science/two-bag-purity.md#one-deletion-can-destroy-a-no-loss-qubit) each of six output blocks has multiplicity one. Square the six probabilities and sum them to get 47/256. Explain why the input qubit cannot survive even though the classical result has six values.
- **M22–M23 and M29–M30.** For large n replace the flag-dependent decoders by a single recovery for the reduced channel. Show why using the lost partition as a flag would change the receiver's information. Compare the threshold per n with the threshold per 2n transmitted packets. The latter is half as large.
