# Encoder and recovery

## Polynomial-size encoder

The singlet sector is the multiplicity register of the rectangle $`(m^d)`$ in the Schur basis of $`n=dm`$ qudits. Let its dimension be $`D`$, put $`L=\lfloor\log_2 D\rfloor`$, and fix the first $`2^L`$ rectangular standard Young tableaux in an ordered list. The corresponding basis states span a singlet subspace. Its normalized projector is bounded in positive-semidefinite order by twice the normalized projector of the full singlet sector, because $`D/2^L\lt 2`$. This is enough to use the [same cut bound](achievability.md#second-moment-at-a-fixed-cut) with a fixed change in the constant.

For $`K=2^k`$ logical dimensions, append $`L-k`$ zero qubits and apply a Clifford on the resulting $`L`$ qubits. Uniform Clifford sampling gives an exact unitary 2-design. The first $`K`$ input basis vectors used by the encoder can be any fixed orthonormal set, since the Haar moment and its Clifford counterpart do not depend on the labels used as columns.

The binary index of each resulting basis vector can be converted coherently to its Young tableau. Sort the removable corners of the current partition in a reproducible order. The block of tableaux with largest entry in a given corner has size $`f^\nu`$, where $`\nu`$ is the partition after removing that corner. Compute each block size with the hook-length formula, locate the block containing the index, subtract the earlier block sizes, and repeat. There are $`n`$ removal steps and at most $`d`$ choices per step. Counts and thresholds are bounded by $`d^n`$ and have $`O(n\log d)`$ bits. Ranking runs the same recursion in reverse, so reversible arithmetic can erase the input-index register and temporary work registers after unranking. The sequence of added boxes is the required Schur path label. Fix the irrep label to the rectangle and its one-dimensional internal register to the trivial-representation basis vector. Invoke the inverse Schur transform on these labels to produce the physical qudits.

For fixed $`d`$, Clifford sampling and synthesis, coherent tableau unranking, and approximate inverse Schur transformation use polynomial resources. Bacon, Chuang, and Harrow's Schur transform has size polynomial in $`n,d,\log(1/\eta)`$ at precision $`\eta`$. The ideal encoder lies exactly in the singlet sector. An implementation with induced trace-distance error $`O(\eta)`$ on the encoded reference state adds at most $`O(\eta)`$ to the final entanglement infidelity, uniformly in $`U`$ and the flag, by contractivity. Taking $`\eta=O(1/\sigma)`$ or smaller preserves the constant backoff in the [binomial argument](achievability.md#binomial-smoothing). A receiver and sender can fix one successful Clifford description in advance. Sampling establishes its existence and gives a polynomial-size description. Certifying a selected code by evaluating its flag-conditioned recoveries can require exponential resources.

All $`n`$ physical channel uses are charged. The logical qubits, local workspace and the Clifford description are local code resources. The decoder uses the channel's erasure flags. The protocol uses neither a shared frame nor auxiliary communication or preshared entanglement.

## Recovery from a known flag

Fix the selected encoder and an erasure flag $`E`$. Let $`B`$ be the survivor system and $`|\Psi\rangle_{REB}`$ the encoded maximally entangled state with reference $`R`$. Choose a purification $`|\omega\rangle_{EF}`$ of the mean erased-system state $`\Omega_E`$ from the coding proof, and use the ideal purification
```math
 |\Theta\rangle_{RELF}=|\Phi_K\rangle_{RL}\otimes|\omega\rangle_{EF}.
```
Ancilla $`F`$ may be enlarged so that $`LF`$ can contain an isometric copy of $`B`$. Write $`A`$ for the coefficient matrix of $`|\Psi\rangle`$ with row index $`RE`$ and column index $`B`$, and $`T`$ for the coefficient matrix of $`|\Theta\rangle`$ with column index $`LF`$. A polar decomposition
```math
 \overline{T^\dagger A}=Q\,|\overline{T^\dagger A}|
```
provides a partial isometry $`Q`$. Extend it to an isometry $`V:B\to LF`$ by completing orthonormal bases. The overlap of the two purifications after this isometry is
```math
 \big|\langle\Theta|(I_{RE}\otimes V)|\Psi\rangle\big|
   =\|T^\dagger A\|_1
   =\sqrt{F(\rho_{RE},\,I_R/K\otimes\Omega_E)}.
```
The first equality uses the polar maximizing identity for the matrix overlap. The second is Uhlmann's theorem, with $`F`$ denoting squared fidelity. The recovery is the deterministic channel $`\rho_B\mapsto\mathrm{Tr}_F(V\rho_BV^\dagger)`$. Tracing out $`EF`$ can only increase the fidelity, so the resulting entanglement infidelity is at most $`1-F(\rho_{RE},I_R/K\otimes\Omega_E)`$. The fidelity–trace distance inequality bounds this by $`\|\rho_{RE}-I_R/K\otimes\Omega_E\|_1`$, as used in the [second-moment calculation](achievability.md#second-moment-at-a-fixed-cut).

This construction uses only the code and the erased set. An unknown collective rotation drops out of the surviving reference state because the full encoded state is invariant. The receiver can therefore apply the recovery in its own frame. In a formulation with explicitly invariant receiver operations, the recovery can be composed with the survivor twirl without changing its action on all such inputs. Equivalently, a survivor Schur transform can discard the irrep register and keep the sector and multiplicity information.

The polar computation constructs a general decoder on a potentially exponentially large survivor space. Efficient decoder synthesis and implementation remain open.

## Sources

- Dave Bacon, Isaac Chuang, and Aram Harrow, [Efficient Quantum Circuits for Schur and Clebsch-Gordan Transforms](https://arxiv.org/abs/quant-ph/0407082) and [The Quantum Schur Transform: I. Efficient Qudit Circuits](https://arxiv.org/abs/quant-ph/0601001).
- Robert Koenig and John A. Smolin, [How to efficiently select an arbitrary Clifford group element](https://arxiv.org/abs/1406.2170), for uniform sampling and the exact 2-design property.
- John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/), for Uhlmann's theorem and the fidelity–trace distance inequality.

[Achievability proof](achievability.md)
