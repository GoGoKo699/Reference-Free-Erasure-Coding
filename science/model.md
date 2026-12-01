# Channel model and coding theorem

A source transmits an abstract logical system through a block of distinguishable, labelled physical carriers. Each carrier is a $`d`$-level system, and the same unknown rotation $`U\in SU(d)`$ acts on every carrier. The block has no shared alignment token, preshared entanglement, classical feedback or separate quantum channel. The sender and receiver may each apply joint local operations in their own lab.

Each carrier is erased independently with fixed probability $`p`$. The erasure process is independent of the input and of the rotation. The receiver sees the surviving systems and the erased subset $`E\subseteq[n]`$. Write $`B=E^c`$, $`e=|E|`$, and $`b=|B|=n-e`$. The channel for a fixed rotation is

```math
\mathcal N_U(\rho)=\bigoplus_{E\subseteq[n]} p^e(1-p)^b
     \operatorname{Tr}_E\!\left[U^{\otimes n}\rho(U^{\dagger})^{\otimes n}\right].
```

An encoder maps a $`K`$-dimensional logical system to the block. The flag lets the receiver choose a recovery on $`B`$. Let $`\Phi_K`$ be the normalized maximally entangled projector between the logical system and an inaccessible reference. Let $`\mathcal C_U`$ be the encoded and decoded channel, including the average over flags. We measure entanglement infidelity by

```math
\varepsilon_U=1-\operatorname{Tr}\left[\Phi_K
    (\operatorname{id}\otimes\mathcal C_U)(\Phi_K)\right].
```

The uniform requirement is $`\sup_U\varepsilon_U\le\varepsilon`$. The overlap above is the squared fidelity against the pure maximally entangled target. It is distinct from an error measured with a supremum over every logical-reference input.

## Coding theorem

Let $`d\ge 2`$, $`0\lt p\lt 1/2`$ and $`0\lt\varepsilon\lt 1`$ be fixed. Write $`K^*_{\rm rf}(n,\varepsilon)`$ for the largest code dimension under the uniform condition above, and define

```math
G_n=n(1-2p)\log_2 d+2\sqrt{np(1-p)}(\log_2 d)\,\Phi^{-1}(\varepsilon).
```

Then

```math
G_n-O(1)\ \le\ \log_2 K^*_{\rm rf}(n,\varepsilon)\ \le\ G_n+O((\log n)^2).
```

The lower bound follows from an isometric singlet code and [erasure-conditioned recovery](achievability.md). The upper bound follows by taking $`U=I`$ and applying the [ordinary erasure converse](../references/RELATED_WORK.md#wilde2026). Applying that converse and the same lower bound for arbitrary fixed error gives capacity per physical carrier $`(1-2p)\log_2d`$. The upper and lower bounds also identify the dispersion, with remainders smaller than $`\sqrt n`$. They bound the gap between the two channel optima by $`O((\log n)^2)`$.

## Why the frame drops out

For $`n=dm`$, let $`P`$ denote the projector onto the $`SU(d)`$ singlet sector. An isometry into its range has $`U^{\otimes n}V=V`$ for all $`U\in SU(d)`$. On a unitary in $`U(d)`$, the rectangular representation produces a common determinant phase, which disappears from the density operator. The reference and surviving carriers remain jointly invariant under rotations of the survivors, since the rotation on the erased factors disappears under the partial trace. Thus a decoder can be averaged over rotations of its input without changing the decoded state. The logical register carries the trivial frame action.

When $`n`$ is not divisible by $`d`$, run the construction on the largest multiple of $`d`$ below $`n`$ and count all $`n`$ carriers. Ignoring at most $`d-1`$ unused positions changes the attainable logarithmic code size by a bounded amount at fixed parameters.

## Proof route

The [Schur–Weyl calculation](spectrum.md) gives the exact spectrum of the survivor marginal and its largest eigenvalue. The [coding proof](achievability.md) combines that bound with a Haar second moment, a separate decoder for each flag, and binomial averaging. The [encoder and recovery construction](encoder-and-recovery.md) specifies the quantum operations and their resource boundaries.
