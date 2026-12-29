# Bounded expected losses and the largest multiplicity space

## Fixed expected loss changes which representation to choose

Consider [labelled carriers](model.md) of fixed dimension d ≥ 2 with an unknown collective rotation and independent flagged erasures of probability p_n. Assume n p_n ≤ A for a constant A. Fix entanglement infidelity tolerance 0 < ε < 1, averaged over the flags and uniform over rotations. There is no auxiliary channel or pre-shared entanglement. If K★ denotes the optimal logical dimension, then

    log₂ K★ = n log₂ d − ((d−1)(d+2)/4) log₂ n + O_(d,A,ε)(1).

This is approximate transmission. The [heralded exact task](exact-heralded-erasure.md) has a different acceptance criterion. For a positive fixed loss rate the [singlet argument](achievability.md) gives the capacity and dispersion. For a bounded expected number of losses, choosing a wider range of representation shapes changes the logarithmic coefficient. The proof gives an existence construction without a circuit complexity claim.

## 1. The no-loss obstruction

In Schur–Weyl coordinates the n carriers decompose into an orthogonal sum of V_λ ⊗ M_λ over partitions of n with at most d rows. The collective unitary acts on V_λ, permutations on M_λ. Let D be the largest dimension f_λ of the M_λ. Haar averaging the unknown rotation kills inequivalent cross terms and replaces the representation register by the normalized identity at fixed λ. For SU(d) the same conclusion holds since two distinct partitions of the same n cannot differ by a nonzero full column shift.

Any code meeting the uniform requirement also succeeds after this average. For half of a logical maximally entangled input the resulting state has Schmidt number at most D between the reference and the carriers. Indeed conditional on λ the only entangled output factor can be M_λ, and adding an independent maximally mixed factor does not increase the Schmidt number. Receiver-side erasures, flag creation and recovery preserve this bound by applying local Kraus operators to a pure decomposition. A vector of Schmidt rank at most D has squared overlap at most D/K with a rank-K maximally entangled state by Cauchy–Schwarz, and the same holds for mixtures. Thus K ≤ D/(1−ε).

## 2. Size of the largest sector

Pad rows with zeros, put c = d(d−1)/2 and let α = (d−1)/2+c/2. The hook formula gives

    f_λ = [n! / Π_i λ_i!] [Π_(i<j) (λ_i−λ_j+j−i)] /
          [Π_i Π_(r=1,…,d−i) (λ_i+r)].

Here α = (d−1)(d+2)/4. We show D = Θ_d(dⁿ n^(−α)). For the lower bound take rows n/d + a_i √n rounded to integers with total n, for distinct decreasing fixed a_i of sum zero. Stirling's bounds give a multinomial factor of order dⁿ n^(−(d−1)/2), the positive differences give order n^(c/2), and the denominator order nᶜ.

For the upper bound first take rows all at least n/(2d) and put R = max_i |λ_i−n/d|/√n. Stirling bounds the multinomial by C_d dⁿ n^(−(d−1)/2) exp(−c_d R²) using the relative entropy of λ/n from uniform and Pinsker's inequality. The positive differences contribute at most C_d n^(c/2)(1+R)ᶜ and the denominator at least c_d nᶜ. The Gaussian factor absorbs the polynomial. If a row is smaller, the multinomial is at most dⁿ exp(−c_d n) by the entropy bound, while the remaining factors grow at most polynomially. This establishes the claimed order. When d = 2, the largest multiplicity occurs at spin of order √n, rather than in the invariant sector.

## 3. Losing a bounded number of carriers

Choose one maximizing λ. Encode a logical state into M_λ and append I on V_λ divided by its dimension. This gauge state is prepared locally and its purification can be discarded. The transmitted state is invariant under every collective rotation. Alternatively one may append a fixed pure gauge and twirl the survivors at reception. Partial trace commutes with the collective action, giving the same state.

For a particular loss set of size t, mathematically permute the erased carriers to the end. The permutation acts by a known unitary on M_λ. It need not be physically applied before the flags are known. The resulting channel can be used in designing a recovery on the actual survivors in their known order.

Consider removal of the last carrier. Under restriction to permutations of the first n−1 sites,

    M_λ = ⊕_(μ obtained by one legal box removal) M_μ.

Choose the Schur path basis. The embedding on branch μ acts by the canonical isometry V_λ → V_μ ⊗ Cᵈ and the identification of this multiplicity summand with M_μ. Existence and multiplicity one follow from the one-box branching rule. Applying these isometries on the two sides of the normalized gauge and tracing the last carrier gives an intertwiner from V_ν to V_μ on an off-diagonal block μ,ν. It vanishes for μ ≠ ν by Schur's lemma. On a diagonal block it is the normalized identity on V_μ by the same lemma and preservation of trace. There is **no extra dimension factor** multiplying a multiplicity block.

Iterating t times leaves a channel on multiplicities with one Kraus operator A_π per allowed removal path π. Each projects onto the corresponding initial summand and identifies it with the final M_μ, after the known permutation. Different paths ending at the same μ contribute incoherently to the same output block. The normalized gauge in each block can be discarded. There are at most r = dᵗ paths, and Σ A_π† A_π = I. Since A_π A_π† is a projection, the output Ω_B from I/D has

    ‖Ω_B‖ ≤ r/D,       Tr Ω_B² ≤ r/D.

The effective complementary channel therefore needs dimension at most r by storing the path index. Decoding this reduced channel already suffices for physical recovery.

## 4. One encoder, many flag-dependent recoveries

Choose a Haar random K-dimensional subspace of M_λ and a corresponding random frame. The [second-moment identity](achievability.md) applies to its image under the Stinespring isometry of the path channel. If R is the logical reference and E the path environment, it implies

    E_code ‖ρ_RE − (I_R/K) ⊗ Ω_E‖₁
        ≤ √(K r Tr Ω_B²) ≤ r √(K/D).

Indeed the swap calculation bounds the expected squared Hilbert–Schmidt norm by Tr Ω_B², and the reference-environment rank is at most Kr. Uhlmann recovery gives entanglement infidelity at most this trace norm, capped at one. This is an average over candidate codes for a fixed flag. The decoder can depend on the flag.

Choose a fixed integer t₀ with A/(t₀+1) ≤ ε/2. The probability of more than t₀ losses is at most ε/2 by Markov's inequality. For t ≤ t₀ take K at most D ε²/(4d^(2t₀)), rounding down to a power of two. For all sufficiently large n this retains a fixed positive fraction of D. The expected infidelity after averaging over flags is at most ε, so one encoder achieves it. A union bound over loss sets is unnecessary. The proof also allows any known, input-independent flagged loss distribution with this same expected-count bound.

The [related work](../references/RELATED_WORK.md) discusses frame-independent coding. The multiplicity idea and branching rules belong to the standard representation theory of reference frames, as reviewed by Bartlett, Rudolph and Spekkens in [Reference frames, superselection rules, and quantum information](https://arxiv.org/abs/quant-ph/0610030). The key here is that bounded loss spends only a bounded factor of the largest multiplicity, which is also the no-loss converse. The regime p_n → 0 with n p_n → ∞ requires a different estimate because a factor dᵗ then grows.

Run `python verification/check_extension.py` with Python 3 to check the hook and branching identities, the multiplicity purity bound and the qubit scaling.
