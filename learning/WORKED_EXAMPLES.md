# Worked examples

## Encode one logical qubit in four carriers and lose one

The normalized qubit singlet is $`|s\rangle=(|01\rangle-|10\rangle)/\sqrt2`$. Define the triplets by $`|t_+\rangle=|00\rangle`$, $`|t_0\rangle=(|01\rangle+|10\rangle)/\sqrt2`$, and $`|t_-\rangle=|11\rangle`$. The following two states form an orthonormal basis of the four-qubit singlet space. Each tensor product groups carriers $`1,2`$ and $`3,4`$.

```math
\begin{aligned}
|c_0\rangle&=|s\rangle|s\rangle,\\
|c_1\rangle
&=\frac{|t_+\rangle|t_-\rangle-|t_0\rangle|t_0\rangle
           +|t_-\rangle|t_+\rangle}{\sqrt3}.
\end{aligned}
```

The first state pairs two spin-zero states. The second pairs two spin-one representations into total spin zero. Both states, and every superposition of them, are invariant under a common rotation.

Erase carrier 1 and call its register $`E`$. Write $`|c_j\rangle=\sum_{q=0}^1|q\rangle_E|v_{q,j}\rangle_B/\sqrt2`$. In terms of the previously defined singlet and triplets on carriers 3 and 4, the four normalized survivor vectors are

```math
\begin{aligned}
|v_{0,0}\rangle &= |1\rangle|s\rangle, &
|v_{1,0}\rangle &= -|0\rangle|s\rangle,\\
|v_{0,1}\rangle &= \sqrt{2/3}|0\rangle|t_-\rangle
                  -|1\rangle|t_0\rangle/\sqrt3, &
|v_{1,1}\rangle &= \sqrt{2/3}|1\rangle|t_+\rangle
                  -|0\rangle|t_0\rangle/\sqrt3 .
\end{aligned}
```

They are pairwise orthogonal. The receiver maps $`|v_{q,j}\rangle_B`$ to $`|j\rangle_{\hat L}|q\rangle_G`$ and extends that map isometrically on the orthogonal complement by enlarging $`G`$ if needed. On the initially encoded logical state $`\alpha|0\rangle+\beta|1\rangle`$, this isometry leaves $`\alpha|0\rangle_{\hat L}+\beta|1\rangle_{\hat L}`$ tensored with a maximally entangled state of $`E`$ and $`G`$. Discarding $`G`$ recovers the logical state exactly, even when it was entangled with an external reference. Permute the carrier labels to obtain the decoder for any single loss.

This example shows the content of the recovery step directly. The erased carrier is maximally mixed and has no logical information. Its purification remains in the auxiliary output, while the decoder recovers the logical state coherently. [Recovery construction](../science/encoder-and-recovery.md)

## Compare the sectors after two qutrit losses

Take $`d=3`$, six carriers, and two losses. The rectangular shape is $`(2,2,2)`$. Its five standard tableaux give the singlet dimension $`D=5`$. The erased partitions are $`(2,0,0)`$ and $`(1,1,0)`$. Each has one standard tableau, while their unitary representation dimensions are six and three, respectively. The survivor partitions follow by subtracting the erased row lengths from two in reverse order.

| Erased partition | Survivor partition | Survivor tableau count | Eigenvalue | Repetition count |
| --- | --- | ---: | ---: | ---: |
| $`(2,0,0)`$ | $`(2,2,0)`$ | 2 | $`1/30`$ | 12 |
| $`(1,1,0)`$ | $`(2,1,1)`$ | 3 | $`1/15`$ | 9 |

For the first row, the invariant pair is maximally entangled in dimension six. Tracing out the erased representation therefore contributes a factor $`1/6`$ to the block eigenvalue. Dividing by $`D=5`$ gives $`1/30`$. The surviving representation dimension times its tableau count is $`6\cdot 2=12`$. The second row follows by replacing these dimensions by three and three.

The trace check is $`12/30+9/15=1`$. The balanced erased partition $`(1,1,0)`$ gives the largest eigenvalue, $`1/15`$. The smaller eigenvalue is more frequent, which shows why maximizing eigenvalues and maximizing sector dimensions give different answers. [Spectral argument](../science/spectrum.md)

## Choose a threshold for a finite block

Let $`d=2`$, $`n=100`$, and $`p=0.2`$. Choose the design threshold $`t=29`$ and the logical dimension $`K=2^{n-2t}=2^{42}`$. The full singlet dimension is $`D=\binom{100}{50}/51`$, larger than $`K`$. For an erased count $`e`$, the balanced diagram has row lengths $`\lceil e/2\rceil`$ and $`\lfloor e/2\rfloor`$. In dimension two, its tableau-to-representation ratio is

```math
A_2(e)=\frac{\binom{e}{\lfloor e/2\rfloor}}{\lceil e/2\rceil+1}.
```

For $`e\le t`$, substitute the exact eigenvalue $`A_2(e)/D`$ into the Haar decoupling estimate and clip the resulting infidelity bound at one. For $`e\gt t`$, charge the entire binomial tail. This gives the finite sum

```math
\begin{aligned}
&\sum_{e=0}^{29}\binom{100}{e}(0.2)^e(0.8)^{100-e}
    \min\!\left\{1,\sqrt{K\,2^e A_2(e)/D}\right\}\\
&\qquad+\Pr\{\mathrm{Bin}(100,0.2)\gt29\}
\;\approx\;0.06698+0.01125=0.07823 .
\end{aligned}
```

The calculation certifies the existence of a fixed 42-logical-qubit encoder with flag-averaged entanglement infidelity below $`0.08`$, uniformly over the common frame. It uses the full Haar singlet ensemble. Evaluating the tail alone would omit the recovery error from the more frequent flags with at most 29 erased carriers. [Finite-blocklength achievability](../science/achievability.md)
