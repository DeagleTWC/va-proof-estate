# Nested Basin Refinement and Gradient Recovery

**Mathematics Record 017 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *True Zero / Corrected NEW K / KCD–URK: A Consolidated Three-Dimensional Harmonic–Heat Formalization*, 4 November 2026, §4, equations (10)–(11), Proposition 4.1 (Continuations 88–89). This public-safe mathematical exposition preserves the source's nested-basin identity, with an independently authored exact example and a quantitative continuity corollary. The private manuscript and implementation are retained in custody, not published here.

## 1. Exact local geometry correction

Let u be a smooth divergence-free vector field on a compact three-dimensional domain, ν>0, and let B be a positive-volume regular cell for which the divergence theorem applies. Use the Frobenius norm for matrices and D(u)=(∇u+∇uᵀ)/2. Define J_geom=ν(u·∇)u. Then

    2ν|D(u)|² = ν|∇u|² + div J_geom.

Indeed 2|D|²−|∇u|²=Σ_i,j (∂_i u_j)(∂_j u_i). The divergence of (u·∇)u equals this sum plus u·∇(div u), whose second term vanishes. Integrating and applying the divergence theorem gives

    Q(B,t) = ∫_B 2ν|D(u)|² dx − ∫_∂B J_geom·n dS
           = ν ∫_B |∇u|² dx ≥ 0.

This is a kinematic identity; it does not require the vector field to solve a fluid evolution. Boundary flux is part of the local accounting, not an optional correction.

## 2. Nested-basin theorem (source Proposition 4.1)

Let P_n be nested finite partitions of a compact domain (in particular the periodic three-torus in the source) into positive-volume regular cells, covering the domain up to null boundaries, with maximum cell diameter δ_n→0. Assume the gradient is continuous in space. At each time t define

    G_n(t) = max_{B∈P_n} sqrt[ Q(B,t)/(ν|B|) ].

For every parent, its squared burden density is the volume-weighted average of its children's squared burden densities. This follows from additivity of the volume integral above; adjacent internal boundary fluxes cancel. At least one child has density at least its parent's density. Taking the maximum and the nonnegative square root yields G_{n+1}≥G_n.

Write M(t)=max_x |∇u(t,x)| and ω_t(r)=sup{| |∇u(t,x)|−|∇u(t,y)| | : dist(x,y)≤r}. Every cell average of the squared norm is ≤M². For a cell whose closure contains a maximizer, every point in the cell has norm at least max(0,M−ω_t(δ_n)). Hence

    0 ≤ M(t)−G_n(t) ≤ ω_t(δ_n).

Continuity on the compact domain gives ω_t(δ_n)→0. Thus G_n increases to the exact supremum gradient norm. This quantitative continuity estimate is a direct corollary of the source theorem, not an independent uniform regularity estimate. For a noncompact domain or partitions failing the stated coverage and diameter assumptions, additional hypotheses are required.

## 3. Time-integrated refinement identity

For a measurable time-dependent family with the spatial properties above at almost every time, assume the cell averages and G_n are measurable. Nonnegative increments telescope:

    G_N(t)=G_0(t)+Σ_{n=0}^{N−1}(G_{n+1}(t)−G_n(t)).

Monotone convergence therefore gives, as an equality of extended nonnegative integrals,

    ∫_0^T ||∇u(t)||_∞ dt
      = ∫_0^T G_0(t) dt + Σ_{n≥0} ∫_0^T (G_{n+1}(t)−G_n(t)) dt.

Every surcharge is nonnegative. If the right side is finite, it gives the gradient integral exactly. The identity alone cannot bound its own infinite sum. A refinement-independent estimate for an entire family of Galerkin solutions requires a separate uniform argument; the source expressly leaves this all-data closure obligation open. No unrestricted Navier–Stokes regularity theorem is asserted.

## 4. Exact public-safe worked example

On [0,1]³ use u=(x²,−2xy,0), ν=1. This smooth divergence-free polynomial is a kinematic example, not a claimed periodic solution of Navier–Stokes.

    |∇u|²=8x²+4y²,
    2|D(u)|²=16x²+4y²,
    J_geom=(2x³,2x²y,0),
    div J_geom=8x².

On a dyadic cell indexed by i,j,k with width 1/q, q=2^n, let A=(i+1)^3−i^3 and B=(j+1)^3−j^3. The common denominator of the volume and boundary integrals is 3q^5. Their numerators are:

    strain: 16A+4B; x-face flux: 6A; y-face flux: 2A;
    corrected burden and direct gradient integral: 8A+4B.

The z-face flux is zero. Subtracting both face fluxes recovers the exact direct gradient integral. Summing all cells gives the global gradient integral 4 at every level. Each parent's corrected integral equals the sum of its eight children's integrals.

The maximum density occurs at i=j=q−1. Consequently

    G_n² = 12(1−1/q+1/(3q²)),
    ||∇u||_∞² = 12,
    12−G_n² = 12/q−4/q².

This formula explicitly recovers the supremum at all refinement scales. No limit is inferred solely from the finite numerical replay.

## 5. Tool examination and source custody

The supplied VERITA NEW K Tool v2.1 reference adapter was reopened from its November 29 archive. The documented unittest invocation reproduced 44/44 passing tests. Its downstream finite harmonic-step example converged; recorded floating equation residual 2.6305190512133534e−17 and energy/heat closure residual −4.235164736271502e−22. These are separate tool-health checks, not proofs of the basin theorem. The supplied harmonic module does not directly implement nested-basin refinement.

A newly authored public-safe BigInt verifier checks the example at depths 0–4: 4681 cells, 585 parent-child conservation cases and 8 named checks including omitted/altered boundary-flux negative controls. The general identities are proved above. Run `node verify.mjs > fresh.json` and compare against `receipt.json`.

The source manuscript, native operators and private tool archive are not mirrored. Source identity: private manuscript SHA-256 8423a98d2ec32dc250d5fa3672423dc085d3832c57df73742cd670962c350df0. The examined tool is explicitly a corrected reference adapter, not an authenticated protected GEN. No physical validation, literature priority, independent referee disposition or all-data regularity claim is made.

Proof Before Power.
