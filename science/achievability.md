# Finite-block coding theorem

Fix $`d`$ and use parallel transmission of $`n=dm`$ physical qudits. Each site is erased independently with probability $`p`$ and the decoder receives the erased set. All nonerased qudits undergo the same unknown $`U\in\mathrm{SU}(d)`$. The logical register has trivial group action and its task is entanglement transmission. For each erasure flag $`E`$, let $`F_E`$ be the overlap with the target maximally entangled state after the flag-conditioned decoder. The mean infidelity averages $`1-F_E`$ over every flag. Encoding in the singlet sector makes each joint state of the surviving sites and logical reference independent of $`U`$. This is true even for a different choice of $`U`$ at each flag. The remaining problem is recovery from the indicated partial trace.

For fixed $`p\in(0,1/2)`$ and $`\varepsilon\in(0,1)`$, the largest achievable logarithmic code dimension satisfies
```math
\begin{aligned}
G_n-O_{d,p,\varepsilon}(1)
 &\le \log_2 K^*_{\rm rf}(n,\varepsilon)\le G_n+O_{d,p,\varepsilon}((\log n)^2),\\
G_n&=(n-2np)\log_2d
 +2\sqrt{np(1-p)}\log_2d\,\Phi^{-1}(\varepsilon).
\end{aligned}
```
Here $`\Phi`$ is the standard normal distribution function. The lower bound can use the [polynomial-size encoder](encoder-and-recovery.md). The converse takes $`U=I`$ and uses [Wilde's Theorem 3.1 and entanglement-transmission criterion](https://arxiv.org/abs/2611.32395). This is a parallel, unassisted protocol with the same squared-fidelity convention as that theorem. The two bounds determine the Gaussian correction. The bounded achievability remainder is relative to $`G_n`$. For arbitrary block lengths with fixed $`d`$, padding and ignoring at most $`d-1`$ physical uses gives the same asymptotic statement.

## Second moment at a fixed cut

Let $`P`$ be any fixed projector of rank $`D\ge 2`$ within the singlet sector and put $`\Omega=P/D`$. Draw $`K\le D`$ orthonormal code vectors $`|v_a\rangle`$ as the first $`K`$ columns of a Haar unitary on its range. The encoded maximally entangled state and the decoupling difference for erased sites $`E`$ are
```math
 |\Psi\rangle=\frac{1}{\sqrt K}\sum_{a=1}^K |a\rangle_R|v_a\rangle_{EB},
 \qquad
 \Delta=\mathrm{Tr}_B |\Psi\rangle\langle\Psi|
               -\frac{I_R}{K}\otimes\Omega_E .
```
The expected environment-reference state is $`I_R/K\otimes\Omega_E`$. For a fixed $`a`$ the two-copy average of $`|v_a\rangle\langle v_a|^{\otimes2}`$ is $`(I+F)/(D(D+1))`$, with identity and swap on the two projector ranges. For $`a\ne c`$, the average of $`|v_a\rangle\langle v_c|\otimes|v_c\rangle\langle v_a|`$ is $`(F-I/D)/(D^2-1)`$. These expressions follow by invariance, since the traces against identity and swap of the respective untwirled operators are $`(1,1)`$ and $`(0,1)`$.

In the purity of the environment-reference state the $`a,c`$ term is the trace of the corresponding twirled operator against the swap on $`E`$. The identity term gives $`D^2\mathrm{Tr}\Omega_E^2`$, and the full swap turns the swap on $`E`$ into the swap on $`B`$, giving $`D^2\mathrm{Tr}\Omega_B^2`$. Summing the $`K`$ diagonal and $`K(K-1)`$ off-diagonal terms and subtracting the purity of the mean gives the exact identity
```math
\mathbb E\|\Delta\|_2^2
 =\frac{KD^2-D}{K(D^2-1)}\mathrm{Tr}\Omega_B^2
  -\frac{KD-1}{K(D^2-1)}\mathrm{Tr}\Omega_E^2
 \le \mathrm{Tr}\Omega_B^2 .
```
The upper bound uses $`K\le D`$. Cauchy–Schwarz on the environment-reference dimension and Jensen's inequality give
```math
 \mathbb E\|\Delta\|_1\le
     \sqrt{K d^e\mathrm{Tr}\Omega_B^2},
 \qquad e=|E|.
```
The [flag-conditioned recovery](encoder-and-recovery.md) converts $`\|\Delta\|_1`$ into an upper bound on branch entanglement infidelity, with a cap of one. The moment calculation also applies to any exact unitary 2-design on the projector range.

For the [full singlet projector](spectrum.md) the resulting branch bound is
```math
\mathbb E_{\rm code}(1-F_E)\le
 \min\!\left\{1,\,
    C_d\left(\frac{1+n}{1+e}\right)^{\gamma/2}
        \sqrt{K d^{2e-n}}\right\},
 \qquad\gamma=\frac{d^2-1}{2}.
```
The power-of-two truncation used for the encoder changes only $`C_d`$. Its normalized projector is at most twice the full normalized projector in positive-semidefinite order. The same order holds for every reduced state, so its purity is bounded by twice the full projector marginal's operator-norm bound. The branch guarantee is uniform over the site choices even if the truncation breaks permutation symmetry. Averaging over all flags and the encoder ensemble gives an infidelity bound for at least one fixed encoder, equipped with a recovery for each flag.

## Binomial smoothing

Write $`X\sim\mathrm{Bin}(n,p)`$, $`\mu=np`$, $`\sigma^2=np(1-p)`$ and $`z=\Phi^{-1}(1-\varepsilon)`$. Take
```math
 t=\lceil\mu+\sigma z\rceil+a,qquad
 K\le d^{n-2t}\left(\frac{1+t}{1+n}\right)^\gamma
```
with a constant integer $`a\ge0`$. The analysis applies for fixed $`p\in(0,1/2)`$ or for varying $`p\to0`$ with $`\mu\to\infty`$. In each case $`t/\mu\to1`$. The displayed value of $`K`$ is eventually below either chosen projector rank, since the singlet dimension is of order $`d^n/(1+n)^\gamma`$ while $`d^{-2t}(1+t)^\gamma\to0`$. We take the largest power of two below this value for the circuit implementation.

For $`\mu/2\le e\le t`$, inserting the chosen $`K`$ into the branch bound leaves at most $`C'_d d^{e-t}`$, because $`(1+t)/(1+e)`$ is bounded. For $`e\gt t`$ use the upper bound one. For $`e\lt \mu/2`$, a binomial Chernoff bound gives total contribution at most $`\exp(-\mu/8)`$. In the middle region, the maximum binomial point mass is at most $`C/\sigma`$ by Stirling's formula, so summing the geometric series gives
```math
 \mathbb E(1-F_E)
 \le \Pr\{X\gt t\}+\frac{C'_d}{\sigma(1-1/d)}+\exp(-\mu/8).
```
The binomial Berry–Esseen bound has a universal $`O(1/\sigma)`$ error, since the sum of third absolute centered moments is at most $`\sigma^2`$. For any fixed $`z`$, the increase in $`\Phi`$ from $`z`$ to $`z+a/\sigma`$ is at least $`a\phi(z)/(2\sigma)`$ for large $`\sigma`$, where $`\phi(z)\gt 0`$ is the normal density. A sufficiently large constant $`a`$ therefore makes the bound at most $`\varepsilon`$. This constant shift is enough because near the cutoff each erasure count has probability $`O(1/\sigma)`$ and the conditional bound decays geometrically away from it.

For fixed positive $`p`$, the factor $`((1+t)/(1+n))^\gamma`$ costs only a constant in $`\log_2 K`$. For the sparse regime $`p\to0`$ with $`np\to\infty`$, the same calculation gives the achievable bound
```math
 \log_2 K
 \ge (n-2np)\log_2d
      +2\sqrt{np(1-p)}\log_2d\,\Phi^{-1}(\varepsilon)
      -\gamma\log_2(1/p)-O_{d,\varepsilon}(1).
```
The sparse formula is an achievability statement. At $`p=0`$ the full invariant subspace gives exact noiseless transmission of $`\log_2 D=n\log_2d-\gamma\log_2 n+O_d(1)`$ qubits within this sector.

[Exact spectrum](spectrum.md) · [Encoder and recovery](encoder-and-recovery.md)
