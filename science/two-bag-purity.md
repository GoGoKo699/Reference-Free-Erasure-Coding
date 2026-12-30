# A survivor-purity test without slot labels

Two labelled bags each start with $`n`$ packets of dimension $`2n`$. The bags are independently scrambled. All packets experience the **same** unknown unitary. Any $`t`$ packets in the first bag disappear. Only the bag identities and surviving counts are available. We allow joint local channels without preshared resources, alignment tokens or side communication. The task is deterministic transmission of half a maximally entangled state, uniformly over the frame, permutations and cut.

At $`t=\lfloor n/8\rfloor`$, one can transmit $`\lfloor n/10\rfloor`$ logical qubits with exponentially vanishing entanglement infidelity. This joint result uses the [two-bag reduction in Unordered Quantum Packets](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/main/science/two-bags.md). Here we derive the purity bound, apply the random subspace argument and test the necessity of examining the output.

## What replaces the erasure flag?

In the [labelled model](model.md) a recovery can use the erased subset. Here the sender eliminates the dependence on that subset. In Schur coordinates choose one shape $`\lambda`$ for the first bag, $`\mu`$ for the second, and $`\nu`$ for their coupled unitary representation. The logical subspace lies inside their Littlewood–Richardson multiplicity of dimension $`D=c_{\lambda\mu}^\nu`$. Mix the two permutation factors and the total unitary factor independently to normalized identities. This leaves the code and its reference invariant under each allowed symmetry. Every loss set of size $`t`$ gives the same state on the surviving bags, up to a reordering that leaves the state invariant.

Write $`s=n-t`$, $`m=2n-t`$. The receiver keeps the multiplicity for the two surviving bags in each measured block $`(\alpha,\gamma)`$ of sizes $`s,m`$. The lost shape $`\beta`$ of size $`t`$ is summed out. Write $`f_a`$ for the Specht dimension and set

```math
P_{\alpha\beta}=c_{\alpha\beta}^\lambda,\qquad
Q_{\gamma\beta}=c_{\gamma\beta}^\nu,\qquad
w_{\alpha\beta}=\frac{f_\alpha f_\beta}{f_\lambda}.
```

The first multiplicity splits the first bag. The second splits all packets into survivors and losses. For each $`\alpha,\beta`$, recoupling is an isometry from the original multiplicity times the first copy space into the direct sum, over $`\gamma`$, of the survivor multiplicity times the second copy space. Let $`W_{\alpha\beta\gamma}`$ be its component at $`\gamma`$. On input $`I_D/D`$ the [channel reduction](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/main/science/two-bags.md#two-branchings-for-the-same-lost-shape) gives the compressed survivor state

```math
\Omega_{\alpha,\gamma}
=\frac{1}{D}\sum_\beta w_{\alpha\beta}
 \mathrm{Tr}_{Q_{\gamma\beta}}
 (W_{\alpha\beta\gamma}W_{\alpha\beta\gamma}^\dagger).
```

Here the partial trace removes the second copy space. The first copy space already carries an identity in the product $`WW^\dagger`$. This distinction determines the error exponent.

## The row bound

A partial row of an isometry satisfies $`WW^\dagger\le I`$. Tracing the second copy space costs $`Q`$, regardless of the number $`P`$ of incoming columns. Distinct observed blocks form a direct sum, so one takes their maximum. For the unobserved $`\beta`$ one must sum. Thus

```math
\begin{aligned}
\mathrm{Tr}\,\Omega^2 &\le \|\Omega\|_\infty\\
&\le\max_{\alpha,\gamma}
 \frac{f_\alpha}{D f_\lambda}\sum_\beta f_\beta Q_{\gamma\beta}\\
&\le\frac{\sqrt{s!\,t!\binom{2n}{t}}}{D f_\lambda}.
\end{aligned}
```

The last line uses $`f_\alpha^2\le s!`$, $`\sum_\beta f_\beta^2=t!`$ and $`\sum_{\gamma,\beta}Q_{\gamma\beta}^2\le\binom{2n}{t}`$. The squared-sum inequality follows by multiplying the induction bound $`Q_{\gamma\beta}f_\nu\le\binom{2n}{t} f_\gamma f_\beta`$ by $`Q_{\gamma\beta}`$, summing, and using restriction. The same argument gives $`\sum P^2\le\binom{n}{t}`$.

The Kraus list uses both indices and has length $`r=\sum_{\alpha,\beta,\gamma}P_{\alpha\beta}Q_{\gamma\beta}`$. Cauchy–Schwarz gives $`r^2\le p(s)p(m)\binom{n}{t}\binom{2n}{t}`$, with $`p`$ the partition count. Combining this with the row bound cancels the factor $`\binom{n}{t}`$ via $`s!\,t!=n!/\binom{n}{t}`$. Bounding purity by $`r/D`$ would lose that cancellation.

## A single recovery

Dilate the **compressed channel** to an isometry from the $`D`$-dimensional input into the retained system $`B`$ and a Kraus register $`E`$ of dimension $`r`$. This register is mathematical. The receiver never accesses it. The image of $`I_D/D`$ has marginals $`\Omega`$ on $`B`$ and $`\Omega_E`$ on $`E`$.

Choose $`K\le D`$ orthonormal Haar columns on the input. Applying the dilation preserves inner products and gives a random frame in its image. For the resulting Bell state with reference $`A`$, put $`\Delta=\rho_{AE}-I_A/K\otimes\Omega_E`$. The [two-column identity](achievability.md#second-moment-at-a-fixed-cut) only uses orthonormality and the image projector. For $`D\ge 2`$ it gives

```math
\mathbb E\|\Delta\|_2^2
 =\frac{KD^2-D}{K(D^2-1)}\mathrm{Tr}\,\Omega^2
 -\frac{KD-1}{K(D^2-1)}\mathrm{Tr}\,\Omega_E^2
 \le\mathrm{Tr}\,\Omega^2 .
```

For completeness, let $`S`$ swap two copies of the image space. The diagonal column pairs in the purity calculation average to $`(I+S)/(D(D+1))`$. The off-diagonal pairs $`|i\rangle\langle j|\otimes|j\rangle\langle i|`$ average to $`(S-I/D)/(D^2-1)`$. These follow from unitary invariance by taking traces against identity and swap. Tracing against the environment swap sends the identity term to $`D^2\mathrm{Tr}\,\Omega_E^2`$ and the swap term to $`D^2\mathrm{Tr}\,\Omega^2`$. Sum the $`K`$ diagonal and $`K(K-1)`$ off-diagonal terms with weight $`1/K^2`$, then subtract the mean state's purity $`\mathrm{Tr}\,\Omega_E^2/K`$. The first coefficient is at most one since $`K\le D`$.

By Cauchy–Schwarz and Jensen, some fixed subcode has $`\|\Delta\|_1\le\sqrt{Kr\,\mathrm{Tr}\,\Omega^2}`$. Purify the product state by a Bell pair and a purification of $`\Omega_E`$. Uhlmann's theorem supplies an isometry on $`B`$, with local ancillas if needed, attaining the fidelity of the two reductions. Discarding the ancillary output and applying the fidelity–trace distance bound gives $`1-F_e\le\|\Delta\|_1`$, where $`F_e`$ is squared Bell overlap. The [polar construction](encoder-and-recovery.md#recovery-from-a-known-flag) applies to this one dilation. There is no averaging over erasure flags or choice of decoder by hidden path.

Take $`\lambda=\mu`$ maximizing $`f_\lambda`$ and then $`\nu`$ maximizing $`D`$. The [dimension bounds](https://github.com/GoGoKo699/Unordered-Quantum-Packets/blob/main/science/two-bags.md#the-common-multiplicity) give $`f_\lambda^2\ge n!/p(n)`$ and $`D^2\ge\binom{2n}{n}/(p(n)^2p(2n))`$. Hence

```math
r\,\mathrm{Tr}\,\Omega^2
\le\sqrt{p(s)p(m)p(n)^3p(2n)}
 \frac{\binom{2n}{t}}{\sqrt{\binom{2n}{n}}} .
```

At $`t=\lfloor xn\rfloor`$ the base-two logarithm of the right side is $`[2h_2(x/2)-1]n+o(n)`$ by Stirling's formula and subexponential partition growth. Every positive rate below $`1-2h_2(x/2)`$ qubits per $`n`$ is achievable. At one eighth loss the bound is 0.3254198668. Optimality, efficient implementation and exact accepted recovery in this model are separate questions.

## One deletion can destroy a no-loss qubit

Take $`n=3`$, $`t=1`$, $`\lambda=\mu=(2,1)`$, $`\nu=(3,2,1)`$. This stress test uses a larger loss fraction. The input multiplicity is two. The surviving first bag has a row or a column of length two. By Pieri's rule its product with the second shape is multiplicity-free. With the mixed factors, all that remains is a classical block label and a fixed state per label. The channel breaks entanglement, so a qubit's squared Bell overlap is at most one half.

For the maximally mixed input I₂/2, the [Young-matrix calculation](../verification/check_two_bags.py) gives the following probabilities. The columns are the three possible total survivor shapes.

| First survivor shape | (3,2) | (3,1,1) | (2,2,1) |
| --- | ---: | ---: | ---: |
| (2) | 7/32 | 6/32 | 3/32 |
| (1,1) | 3/32 | 6/32 | 7/32 |

The input projector within the 16-dimensional Specht representation has trace eight. The script constructs the initial and final projectors from sums of transpositions and evaluates their trace overlap divided by eight. The six eigenvalues give purity $`47/256`$, maximum $`7/32`$ and row bound $`1/4`$. A nontrivial input multiplicity alone would miss the loss of entanglement.

[Learning exercise](../learning/MILESTONES.md#two-bag-exercise) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
