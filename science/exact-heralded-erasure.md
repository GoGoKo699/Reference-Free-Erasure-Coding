# Exact accepted recovery at the erasure quantile

Fix the carrier dimension $`d\geq2`$, erasure probability $`0\lt p\lt1/2`$, and allowed rejection $`0\lt\varepsilon\lt1`$. Erasures are independent with labelled locations. Use one singlet isometry for all flags, with trivial logical action, no alignment token, and no other assistance. Each flag $`E`$ admits an accepted operation satisfying

```math
\mathcal R_E^{\mathrm{acc}}\circ\mathrm{Tr}_E(V(\cdot)V^\dagger)
=p_E\mathrm{id}_K.
```

The equality holds on all operators, and continues to hold after tensoring with the identity on an external reference. The rejection probability counts every trial and equals $`1-\sum_E p^{|E|}(1-p)^{n-|E|}p_E`$.

## Coding theorem

For $`d\mid n`$ let $`K^*_{\mathrm{ex}}(n,\varepsilon)`$ be the optimal logical dimension under this contract. With $`\Phi`$ the standard normal cumulative distribution function, set

```math
G_n=n(1-2p)\log_2d
    +2\sqrt{np(1-p)}\log_2d\,\Phi^{-1}(\varepsilon).
```

Then

```math
G_n-O_{d,p,\varepsilon}(1)\leq\log_2 K^*_{\mathrm{ex}}(n,\varepsilon)
\leq G_n+O_{d,p,\varepsilon}((\log n)^2).
```

The lower bound uses a Haar isometry into the singlet sector. For the upper bound take the physical rotation to be the identity and complete rejection with a fixed logical output. The resulting deterministic decoder has entanglement fidelity at least the accepted probability. It satisfies the hypothesis of [Wilde, Theorem 3.1](https://arxiv.org/abs/2611.32395), with the same rejection allowance as squared entanglement infidelity. The coefficient of $`n`$ gives capacity, and the dispersion is $`4p(1-p)(\log_2d)^2`$. The achievability bound is bounded backoff below $`G_n`$.

## Exact filter on a Schur cut

Write $`e=|E|`$, $`n=dm`$ and $`D=f^{(m^d)}`$. The [rectangular Schur decomposition](spectrum.md#exact-spectrum) pairs each erased partition $`\mu\subseteq(m^d)`$ with survivor partition $`\lambda=(m-\mu_d,\ldots,m-\mu_1)`$. Put $`a_\mu=f^\mu`$, $`b_\mu=f^\lambda`$ and $`r_\mu=\dim V_\mu`$. A basis for the code sector consists of the unit invariant irrep vector in $`V_\lambda\otimes V_\mu`$ tensored with the two multiplicity factors. After erasure the receiver may measure the Schur label and discard the survivor irrep, whose state is maximally mixed and independent of the multiplicity output. The label and multiplicity operations are invariant under the physical group action.

Flatten the code coefficients in block $`\mu`$ to a synthesis matrix $`T_\mu\colon\mathbb C^K\otimes\mathbb C^{a_\mu}\to\mathbb C^{b_\mu}`$. The erased-basis Kraus operator indexed by $`j`$ is the column group $`T_\mu(\,\cdot\otimes|j\rangle)`$. The fixed-encoder Gram criterion from [Covariant-Erasure-Yield](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/main/science/exact_recovery.md) applies at any $`K`$: a positive matrix $`X_\mu`$ with

```math
I_K\otimes X_\mu\preceq T_\mu^\dagger T_\mu
```

gives accepted probability $`\mathrm{Tr}X_\mu`$. Indeed, the filter $`(I_K\otimes\sqrt{X_\mu})T_\mu^+`$ is a contraction and, composed with $`T_\mu`$, equals $`I_K\otimes\sqrt{X_\mu}`$. Discarding its second output gives the stated scalar identity channel. Conversely each accepted composite Kraus matrix is proportional to the logical identity by the rank-one Choi matrix. Stacking the decoder Kraus matrices gives the same Gram inequality. The spin-sector obstruction and the matched Haar benchmark are worked out in [the eight-qubit comparison](https://github.com/GoGoKo699/Covariant-Erasure-Yield/blob/main/science/singlet-erasure.md).

## One Haar encoder and the expected rejected mass at each count

Draw a $`D\times K`$ coefficient matrix $`W`$ with independent standard complex Gaussian entries in a singlet basis. Put $`S=W^\dagger W/D`$ and $`V=W S^{-1/2}/\sqrt D`$. This is a Haar isometry. For a fixed cut the coordinate change on the singlet is unitary. Before the logical normalization, the flattened block is $`Z_\mu/\sqrt D`$, with $`Z_\mu`$ a $`b_\mu\times K a_\mu`$ standard complex Gaussian matrix.

Let $`u_\mu=\min\{1,\lambda_{\min}(Z_\mu^\dagger Z_\mu)/b_\mu\}`$, assigning zero to a singular Gram matrix, and $`h=\max\{1,\|S\|_\infty\}`$. For normalized $`V`$, its synthesis matrix is $`(Z_\mu/\sqrt D)(S^{-1/2}\otimes I_{a_\mu})`$. Its Gram matrix dominates $`b_\mu u_\mu I/(Dh)`$. The scalar choice $`X_\mu=b_\mu u_\mu I/(Dh)`$ therefore gives a summed accepted probability at least $`h^{-1}\sum_\mu w_\mu u_\mu`$, where $`w_\mu=a_\mu b_\mu/D`$ and $`\sum_\mu w_\mu=1`$. In particular the flag rejection is at most $`\sum_\mu w_\mu(1-u_\mu)+(h-1)`$.

For a standard complex Gaussian $`s\times\ell`$ matrix $`Z`$,

```math
\mathbb E\left\|Z^\dagger Z/s-I\right\|_\infty
\leq C\left(\sqrt{\ell/s}+\ell/s\right).
```

For fixed unit $`x`$, $`\|Zx\|^2`$ is a sum of $`s`$ independent mean-one exponential variables. The centered sum has a two-sided Chernoff tail bounded by $`2e^{-u}`$ at $`\sqrt{2su}+u`$. A $`1/4`$-net of the complex sphere has size at most $`9^{2\ell}`$ and controls the Hermitian operator norm by twice its largest net quadratic form. By the union bound, the norm is stochastically bounded by $`2(\sqrt{2U/s}+U/s)`$ for $`U=2\ell\ln9+\ln2+Y`$, with $`Y`$ unit exponential. Jensen's inequality gives the displayed estimate, with constant 20 multiplying $`\sqrt{\ell/s}`$ when $`\ell\leq s`$. Thus $`\mathbb E(1-u_\mu)\leq20\min\{1,\sqrt{K a_\mu/b_\mu}\}`$, using $`1-u_\mu\leq1`$ for the wide blocks, and $`\mathbb E(h-1)\leq20\sqrt{K/D}`$.

The weight of each block is essential. Cauchy–Schwarz and the exact spectrum of $`\Omega_B`$ give

```math
\begin{aligned}
\sum_\mu w_\mu\sqrt{K a_\mu/b_\mu}
&\leq\sqrt{\frac K D\sum_\mu a_\mu^2},\\
\frac1D\sum_\mu a_\mu^2
&\leq \|\Omega_B\|_\infty\sum_\mu r_\mu a_\mu
\leq d^e\|\Omega_B\|_\infty .
\end{aligned}
```

The first line uses $`\sum w_\mu=1`$. The second uses $`a_\mu/(D r_\mu)\leq\|\Omega_B\|_\infty`$ in every matched block and the full erased-space dimension. At least one $`a_\mu`$ is positive, so the first square root also bounds $`\sqrt{K/D}`$. The [uniform spectral estimate](spectrum.md#uniform-bound) at $`\gamma=(d^2-1)/2`$ proves

```math
\mathbb E_V(1-p_E)\leq
\min\left\{1,C_d\left(\frac{1+n}{1+e}\right)^{\gamma/2}\sqrt{K d^{2e-n}}\right\}.
```

This argument retains the full logical Gram matrix. Rank-deficient blocks can be rejected, and no relative bound across all flags is required. Draw the encoder once and average its loss over the iid flags. Interchanging two bounded expectations proves existence of one deterministic code attaining the averaged bound with flag-dependent recovery.

## Bounded backoff

Let $`N\sim\mathrm{Bin}(n,p)`$, $`\sigma=\sqrt{np(1-p)}`$, $`z=\Phi^{-1}(1-\varepsilon)`$ and $`t=\lceil np+\sigma z\rceil+A`$, where $`A`$ is a constant nonnegative integer. Take $`K=\lfloor d^{n-2t}\rfloor`$, eventually between $`1`$ and $`D`$. For $`np/2\leq e\leq t`$, the last flag bound is at most $`C_{d,p}d^{e-t}`$. Hence

```math
\sum_{e\leq t}\Pr(N=e)\,\mathbb E_V(1-p_E)
\leq e^{-np/8}+\frac{C_{d,p}}{\sigma(1-1/d)}.
```

Here $`p_E`$ inside the count sum may itself be averaged over flags of that count. The two terms follow from a binomial lower-tail bound and the maximum binomial point mass, respectively. Add $`\Pr(N\gt t)`$ for the remaining counts. Berry–Esseen gives $`\Pr(N\gt t)\leq1-\Phi(z+A/\sigma)+O(1/\sigma)`$. For fixed $`A`$, the change in this Gaussian tail is at least $`A\phi(z)/(2\sigma)`$ for sufficiently large $`n`$, where $`\phi`$ is the normal density. Choosing $`A`$ large enough absorbs both $`1/\sigma`$ terms and yields rejection at most $`\varepsilon`$. This fixed shift changes $`\log_2 K`$ by a bounded number of bits. For any fixed rate below capacity, a linear cutoff above $`np`$ with room below $`(n-\log_d K)/2`$ makes the rejection vanish.

## Scope and attribution

The literal singlet construction uses $`d\mid n`$, as follows from the action of the center of $`SU(d)`$. If $`n`$ instead denotes a budget of available uses, one may leave up to $`d-1`$ slots unused and still charge them. At $`p=0`$ the largest singlet code has $`\log_2 D=n\log_2d-\gamma\log_2 n+O_d(1)`$, so the positive-loss bounded backoff is not uniform to zero. The Haar construction and exact filter are existence results for joint operations. The [efficient design encoder](encoder-and-recovery.md) is for the original entanglement-infidelity guarantee.

The singlet spectrum and binomial smoothing come from this repository. The fixed-encoder Gram filter comes from [Covariant-Erasure-Yield](https://github.com/GoGoKo699/Covariant-Erasure-Yield) and the general probabilistic-correction framework of [Kukulski, Pawela and Puchała](https://arxiv.org/abs/2206.05232). [Migdał and Banaszek](https://arxiv.org/abs/1107.3786) establish exact single-loss protection in the invariant sector. [Alhejji et al.](https://arxiv.org/abs/2607.17319) give general exact recovery-profile constraints. The added achievability step bounds the Schur-weighted Gram deficit for exact accepted recovery at an extensive iid loss quantile.
