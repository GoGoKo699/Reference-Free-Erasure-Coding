# Marginals of the singlet projector

Fix a local dimension $`d`$ and a block length $`n=dm`$. Let $`P`$ project onto the invariants of the defining representation of $`\mathrm{SU}(d)`$ on the block, let $`D=\mathrm{Tr}P`$, and write $`\Omega=P/D`$. A cut into the erased sites $`E`$ and surviving sites $`B`$ has sizes $`e`$ and $`b=n-e`$. The state $`\Omega`$ is permutation invariant, so its marginal spectra depend only on these sizes.

## Exact spectrum

For a partition $`\mu\vdash e`$ with at most $`d`$ rows, write $`V_\mu`$ for the unitary-group irrep, $`r_\mu=\dim V_\mu`$ and $`f^\mu`$ for the symmetric-group multiplicity. Pad the partition with zeros. The full singlet has the rectangular Schur label $`R=(m^d)`$ and dimension $`D=f^R`$.

Across the cut, Schur–Weyl duality separates irreps from multiplicities. The $`\mathrm{SU}(d)`$ irrep on $`B`$ must be dual to the one on $`E`$. Among the partitions of $`b`$ this selects
```math
\lambda=(m-\mu_d,m-\mu_{d-1},\ldots,m-\mu_1).
```
Indeed, reversing and negating the highest weight gives the dual, and adding the same integer to each coordinate changes only its determinant weight. The size $`b`$ fixes that integer to $`m`$. Thus there is a matching sector exactly when $`\mu\subseteq R`$. Schur's lemma gives one invariant unit vector in $`V_\mu\otimes V_\lambda`$. Its marginal on either irrep is maximally mixed, and the projector is the identity on both multiplicity factors. Consequently,
```math
\left.\Omega_B\right|_{V_\lambda\otimes M_\lambda}
  =\frac{f^\mu}{D\,r_\mu}I_{V_\lambda\otimes M_\lambda},
\qquad r_\lambda=r_\mu,
\qquad
D=\sum_{\substack{\mu\vdash e\\\mu\subseteq R}} f^\mu f^\lambda .
```
All unmatched survivor blocks have eigenvalue zero. The nonzero eigenvalue shown has multiplicity $`r_\mu f^\lambda`$. For qubits the equivalent spin formulation follows from the singlet marginal already used in the one-particle-loss literature. Here the rectangular labels let us take arbitrary cuts at fixed local dimension.

## Uniform bound

The hook-length and Weyl dimension formulas have the same Vandermonde factor. Their ratio is
```math
\frac{f^\mu}{r_\mu}
  =\frac{e!\,\prod_{i\lt j}(j-i)}{\prod_{i=1}^{d}(\mu_i+d-i)!}.
```
The maximum ratio occurs at the balanced partition. If its longest and shortest rows differ by at least two, move a box from the last longest row to the first shortest row. This preserves the ordering and fit within the rectangle. Let $`u`$ and $`v`$ be the two original row lengths plus their shifts $`d-i`$. The move changes the factorial product by $`(v+1)/u\lt 1`$. Iterating gives $`\mu_*=(q+1)^r q^{d-r}`$, where $`e=dq+r`$, with the empty cut and full cut included. In particular,
```math
\|\Omega_B\|_\infty
  =\frac{e!}{n!}\prod_{i=1}^d\frac{(m+d-i)!}{(q+\mathbf{1}_{i\le r}+d-i)!}.
```
The factorials have arguments within a fixed distance of their mean. Stirling's formula, with $`\gamma=(d^2-1)/2`$, gives
```math
\frac{f^{\mu_*}}{r_{\mu_*}}
    =\Theta_d\!\left(\frac{d^e}{(1+e)^\gamma}\right),\qquad
D=\Theta_d\!\left(\frac{d^n}{(1+n)^\gamma}\right).
```
Absorbing dimension-dependent constants gives the finite-block estimate
```math
\mathrm{Tr}\Omega_B^2
  \le \|\Omega_B\|_\infty
  \le C_d\,d^{-b}\left(\frac{1+n}{1+e}\right)^\gamma .
```
In particular the marginal has operator norm $`O_{d,\alpha}(d^{-b})`$ at every count $`e\ge\alpha n`$, although the full singlet dimension is smaller than $`d^n`$ by a polynomial factor.

## Purity at a fixed loss fraction

For $`e/n\to x\in(0,1)`$ at fixed $`d`$, the exact leading purity is
```math
d^b\mathrm{Tr}\Omega_B^2
  \longrightarrow [x(2-x)]^{-\gamma}.
```
To see this, write $`\chi(U)=\mathrm{Tr}U`$ and express the invariant projector as the normalized Haar integral of $`U^{\otimes n}`$. Then
```math
 D=\int\chi(U)^n\,dU,\qquad
 D^2\mathrm{Tr}\Omega_B^2
   =\int\!\int \chi(U)^e\chi(V)^e\chi(UV)^b\,dU\,dV.
```
The modulus $`|\chi(U)|`$ reaches $`d`$ exactly at the $`d`$ central matrices $`zI`$, with $`z^d=1`$. Their phases in the one-group integral are $`z^n=1`$. In the two-group integral the central phase is $`z^ew^e(zw)^b=1`$. Outside fixed neighborhoods of the centers, the numerator is exponentially smaller in units of $`d^{2e+b}`$, because at least one factor with exponent $`e=\Theta(n)`$ has a uniform gap from its maximum. The same argument applies to the denominator.

In local coordinates $`U=z\exp(iH/\sqrt n)`$ and $`V=w\exp(iJ/\sqrt n)`$, use traceless Hermitian $`H,J`$ with the Hilbert–Schmidt metric. Expanding the normalized characters gives the one-group integrand limit $`\exp[-\|H\|_2^2/(2d)]`$ and the two-group limit
```math
\exp\!\left[-\frac{\|H\|_2^2+\|J\|_2^2+2(1-x)\mathrm{Tr}(HJ)}{2d}\right].
```
For each sufficiently small neighborhood the bound $`|\chi(\exp(iY))/d|\le\exp[-c_d\|Y\|_2^2]`$ follows from the quadratic Taylor term. Applied separately to the factors with exponent $`e`$, it gives an integrable Gaussian majorant in the two scaled variables. The smooth Haar densities then have the same limiting values in the numerator and in the denominator squared. The center counts and powers of $`n`$ also cancel. Each of the $`d^2-1`$ real coordinates contributes a Gaussian determinant factor $`[1-(1-x)^2]^{-1/2}`$, while the character powers give $`d^{-b}`$. This proves the limit.

This constant describes the mean-input survivor marginal. The optimum finitary coding problem involves the code and its recovery as well.

## Sources

- Piotr Migdał and Konrad Banaszek, [Immunity of information encoded in decoherence-free subspaces to particle loss](https://arxiv.org/abs/1107.3786), especially the spin multiplicity formula and exact one-particle-loss result.
- Dave Bacon, Isaac Chuang, and Aram Harrow, [The Quantum Schur Transform: I. Efficient Qudit Circuits](https://arxiv.org/abs/quant-ph/0601001), for the Schur decomposition and basis conventions.

[Achievability proof](achievability.md)
