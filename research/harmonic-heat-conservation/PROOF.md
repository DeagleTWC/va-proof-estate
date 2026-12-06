# Harmonic Energy-to-Heat Conservation

**Mathematics Record 020 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *True Zero / Corrected NEW K / KCD–URK: A Consolidated Three-Dimensional Harmonic–Heat Formalization*, 4 November 2026, §2 and §5, Theorems 5.1–5.2, equations (12)–(13). The source establishes finite-mode global continuation and exact implicit-midpoint kinetic-to-heat accounting. This public-safe exposition gives the proofs, an additional residual identity and decay corollary, and exact synthetic rational witnesses. The original manuscript and implementation remain private. The equations are the source's downstream unforced incompressible Fourier specialization, not a disclosure or authentication of a protected native generator.

## 1. Declared mathematical carrier

On the periodic three-torus with normalized volume measure, let Λ be a nonempty finite subset of nonzero integer wave vectors, symmetric under k→−k. Let ν>0, and let U_k be complex three-vectors with U_−k=conj(U_k) and k·U_k=0. Modes outside Λ are zero. Let P_k be the orthogonal projection onto the transverse subspace. The real trigonometric field u is the finite Fourier sum with coefficients U_k. Define the finite nonlinear source N(U) as the Fourier coefficients of the negative orthogonal projection of (u·∇)u onto the retained divergence-free subspace. This includes all retained interaction outputs, not an independently masked nonlinear operator.

The mathematical evolution is F_k(U)=−ν|k|²U_k+N_k(U). Use the real inner product ⟨V,W⟩=Re Σ conj(V_k)·W_k. Define E(U)=½Σ|U_k|² and D(U)=νΣ|k|²|U_k|².

## 2. Theorem 1 — finite continuation and continuous conservation

For admissible U, the nonlinear source obeys ⟨U,N(U)⟩=0. Indeed Parseval and self-adjointness of the orthogonal retained projection reduce the pairing to −∫u·(u·∇)u=−∫div(u|u|²/2)=0 by incompressibility and periodicity. The vector field F preserves reality and transversality: both the real Fourier advection and the retained projection preserve the conjugate relation, and the projection enforces the transverse constraint while viscosity preserves it. On this finite-dimensional real subspace, F is polynomial and locally Lipschitz. The chain rule gives dE/dt=−D. Consequently E(t)≤E(0); all mode amplitudes remain bounded. The finite-dimensional ODE continuation theorem extends the unique local solution to every finite forward time; polynomial smoothness yields smooth time dependence. Define H(t)=H(0)+∫₀ᵗD(U(s))ds. Then E(t)+H(t)=E(0)+H(0), and H is nondecreasing.

Additional decay corollary: put λ=min_{k∈Λ}|k|²>0. Since D≥2νλ E, Grönwall's inequality gives E(t)≤E(0)exp(−2νλt). Thus E(t)→0 and H(t)−H(0)→E(0). The accumulated ledger has exactly the initial kinetic energy as its limiting increment. These are statements about this unforced finite mean-zero system, not a proof of apparatus heat transfer.

## 3. Theorem 2 — exact midpoint no-loss accounting

Let X,Y be admissible endpoint carriers and M=(X+Y)/2. Suppose the implicit midpoint equation Y−X=Δt F(M) holds exactly for Δt>0. Polarization gives E(Y)−E(X)=⟨M,Y−X⟩. Substitution and nonlinear cancellation yield

    Q=Δt D(M)≥0,
    E(Y)+Q=E(X).

For any sequence of such exact steps, set H_(n+1)=H_n+Q_n. Induction gives E(U_n)+H_n=E(U_0)+H_0; every receipt increment is nonnegative. No assertion of uniqueness or convergence of an arbitrary nonlinear midpoint solver follows just from this conditional identity. The continuous ODE existence result is distinct from that step-solver question.

## 4. Additional theorem — residual custody

For any admissible endpoint pair, define r=Y−X−Δt F(M), using the same midpoint, step and carrier. Without assuming r=0, the same polarization yields the exact identity

    E(Y)+Δt D(M)−E(X)=⟨M,r⟩.

By Cauchy–Schwarz the absolute closure defect is at most ||M||₂||r||₂, with the real Fourier-carrier norm. Over finitely many steps the signed total defect equals the sum of these pairings; the absolute total defect is bounded by the sum of their norm bounds. A small balance defect alone does not certify the equation residual, since r may be orthogonal to M. The bound is an exact mathematical statement for admissible endpoints; floating computations and approximate reality/transversality require their own error allowances.

## 5. Exact public-safe replay

The independent executable verifier uses Gaussian integers and integer-scaled rational quantities, not the private implementation. Its 12-mode finite symmetric carrier has squared wave numbers 1 or 2. For each of 32 deterministic transverse conjugate-symmetric integer midpoint fields M it calculates the full retained Fourier advection and orthogonal projection exactly, with common projection denominator 2. It verifies that individual mode energy transfers are nonzero for every such field while the summed nonlinear energy pairing vanishes exactly.

For each field it chooses ν∈{1,2,3}, Δt∈{1,1/2,1/3,1/4}, and constructs endpoints X=M−Δt F(M)/2 and Y=M+Δt F(M)/2. This supplies 384 exact nonlinear midpoint solutions. Their midpoint, equations, symmetry and energy/heat accounts are checked in integer-scaled arithmetic. Constructing solutions from a chosen midpoint does not prove that arbitrary prescribed initial carriers admit a unique solution of the implicit step.

The first field at ν=1, Δt=1/4 gives:

| Account | Exact value |
|---|---:|
| Initial kinetic energy | 42727/8 |
| Final kinetic energy | 28067/8 |
| Heat increment | 3665/2 |
| Closure defect | 0 |

The receipt includes the per-mode energy pairings multiplied by the projection denominator. They sum to zero but are not individually zero.

A separate single-wave shear pair has zero advection; with |k|=m, νΔt=a/b the exact amplification is (2b−am²)/(2b+am²). Its squared magnitude is at most one; the difference of the squared denominator and numerator is 8abm². This is checked for 200 positive integer parameter triples. Negative controls reject a missing conjugate, a longitudinal coefficient and a heat receipt altered by one energy unit. An admissible but inexact shear step from coefficient 2 to 1 on each of two opposite unit modes, ν=Δt=1, has midpoint 3/2, per-mode residual 1/2, and closure defect 3/2, exactly equal to the residual pairing. All 10 named checks pass.

Run `node verify.mjs > fresh.json` and compare with `receipt.json`. The exact replay illustrates the proofs; it is not a cutoff-independent regularity argument.

## 6. Actual supplied tool replay and scope

The private VERITA NEW K Tool v2.1 was reopened and its documented unittest suite passed 44/44 tests, with a nonfatal unclosed SQLite ResourceWarning. Its existing finite 3D example (eight retained modes, ν=1, Δt=0.05) converged in two iterations, reporting:
- equation residual 2.6305190512133534e−17;
- kinetic energy before 3e−6; after 2.714455681144683e−6;
- heat increment 2.8554431885531745e−7;
- closure residual (before − after − heat) −4.235164736271502e−22;
- reported divergence and reality residuals zero.

These are floating-point tool observations, not exact zeros or physical calorimetry. The exact public verifier is separate. No private implementation or original manuscript is mirrored. The source identifies the executable as a downstream reference specialization, not an authenticated protected GEN.

The source's finite-mode theorem does not establish a cutoff-independent supremum-gradient bound or unrestricted three-dimensional Navier–Stokes regularity. The scalar H is a mathematical conversion custody ledger, not a measured temperature or a heat-transport constitutive equation. No literature priority, independent referee disposition or physical validation is asserted.

Proof Before Power.
