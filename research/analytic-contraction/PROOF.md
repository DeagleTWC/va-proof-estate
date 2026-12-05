# Analytic Contraction and Global Small-Data Continuation

**Mathematics Record 022 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *True Zero / Corrected NEW K / KCD–URK: A Consolidated Three-Dimensional Harmonic–Heat Formalization*, 4 November 2026, §3, equations (5)–(9), Theorem 3.1, Corollary 3.3 (Continuation 77). The present public-safe exposition preserves the sufficient smallness theorem and local conversion ledger, supplies explicit functional-space details, an integrated-gradient corollary, and an exact rational certificate for the supplied reference example. The private manuscript and implementation are retained. This is the source's stated Fourier specialization, not authentication or disclosure of a protected generator.

## 1. Declared carrier and complete trajectory space

On the periodic three-torus of period 2π let ν>0, ρ>0, and initial mean-zero Fourier coefficients a_k, k∈Z³ excluding zero, with a_−k=conj(a_k) and k·a_k=0. Use Euclidean vector norms. Put ε=Σ |k| exp(ρ|k|)|a_k|<∞. Let X be the real Banach space of coefficient trajectories with each coefficient continuous on [0,∞), conjugate symmetry and transversality, and finite norm

    ||U|| = Σ_(k≠0) |k| exp(ρ|k|) sup_(t≥0) exp(νt/2)|U_k(t)|.

This is a closed real subspace of the weighted ℓ¹ sum of weighted bounded-continuous coefficient spaces. Each coefficient space is complete because multiplication by exp(νt/2) is an isometry to bounded continuous functions. The ℓ¹ sum is complete, and the linear reality and transversality conditions are closed. The zero coefficient is fixed at zero; the mean of incompressible periodic advection vanishes.

Define the mild trajectory map T(U)=F+B(U,U), where F_k(t)=exp(−ν|k|²t)a_k and B is the negative imaginary, orthogonally transverse-projected heat convolution of the ordered Fourier interaction Σ_(l+m=k)(U_l·m)V_m. All indices in that sum are nonzero. The projected interaction preserves reality and transversality; the zero mean remains fixed. For a divergence-free U, the zero output of advection follows from U_l·(−l)=0. All sums below are absolutely controlled by the stated norm.

## 2. Theorem 1 — entire-time contraction

Let b_k= sup_t exp(νt/2)|U_k(t)| and c_k be the analogous quantities for V. For nonzero k, projection has operator norm one and the response satisfies

    sup_(t≥0) exp(νt/2) ∫₀ᵗ exp(−ν|k|²(t−s)) exp(−νs) ds
    ≤ 1/(ν|k|²−ν/2).

Indeed the weighted integrand is exp(−(ν|k|²−ν/2)(t−s)) exp(−νs/2), and the second factor is at most one. Since |k|≥1, |k|/(ν|k|²−ν/2)≤2/ν. The triangle inequality gives exp(ρ|k|)≤exp(ρ|l|)exp(ρ|m|); since |l|≥1, the resulting sums give

    ||B(U,V)|| ≤ (2/ν)||U||||V||.

The mode sums and convolutions define continuous coefficient functions (on bounded intervals by dominated convergence using the absolutely summable bounds), and the estimate gives membership in X. Also ||F||≤ε.

If 0<ε<ν/8, set R=2ε. Then ||T(U)||≤ε+(2/ν)R²=ε+8ε²/ν<R on the closed R-ball. By bilinearity,

    ||T(U)−T(V)|| ≤ (2/ν)(||U||+||V||)||U−V||
                   ≤ (8ε/ν)||U−V||.

Thus q=8ε/ν<1, and Banach's fixed-point theorem gives a unique fixed point in that entire-time ball. If ε=0 the singleton zero trajectory is a fixed point. The constant ν/8 is sufficient, not claimed necessary; at equality these estimates do not yield a strict contraction. A datum outside the sufficient class is not thereby shown to become singular.

The norm gives Σ |k| exp(ρ|k|)|U_k(t)|≤2ε exp(−νt/2). For each smaller positive analytic radius the exponential margin bounds every polynomial Fourier multiplier. On each bounded time interval, the spatial derivative series and projected advection series converge uniformly in each such smaller radius. The mild equation gives coefficient time derivatives, and its right-hand side is continuous in smaller-radius norms by these bounds. Termwise differentiation (with a smaller radius for the polynomial multipliers) gives the projected PDE; repeated differentiation in time, using a further radius reduction for each finite order and the bilinear equation, gives smoothness at every finite time. The removed longitudinal component of advection determines a periodic pressure up to a time-dependent constant. The resulting real mean-zero divergence-free smooth solution is a solution of the unforced incompressible Navier–Stokes Fourier specialization on all t≥0. No finite phase cutoff enters the contraction estimate. Uniqueness here is the asserted fixed-point uniqueness in the declared ball.

## 3. Theorem 2 — bounded local conversion custody

Put e=|u|²/2, g=ν|∇u|² (Frobenius norm), and h(t,x)=h₀(x)+∫₀ᵗg(s,x)ds, where h₀ is nonnegative. Dot the smooth equation with u, use divergence-free transport and pressure work, and use u·Δu=Δe−|∇u|² to obtain

    ∂t(e+h)+div((e+p)u−ν∇e)=0.

The source's weighted norm implies |∇u(t,x)|≤2ε exp(−νt/2), since the gradient contribution of a single Fourier mode has Frobenius norm |k||U_k|. Consequently

    0≤h(t,x)−h₀(x)≤4ε²(1−exp(−νt))≤4ε².

For any fixed δ>0 the declared mathematical capacity C(x)=h₀(x)+4ε²+δ satisfies C(x)−h(t,x)≥δ at every time. This is a mathematical ledger capacity, not measured temperature or an engineering threshold. The local balance can be read pointwise in time and distributionally in space if h₀ is only measurable.

## 4. Additional corollary — integrated gradient and iteration error

The same pointwise estimate gives

    ∫₀^∞ ||∇u(t)||∞ dt ≤ 4ε/ν.

This is a cutoff-independent entire-time bound for this explicitly small analytic class, not for arbitrary smooth initial data. It connects to the basin-refinement identity in Record 017. With Picard iterates U^(j+1)=T(U^j) starting at zero, all iterates stay in the ball, and successive differences shrink by q. Summing their geometric tail gives ||U^*−U^j||≤q^j||U^1−U^0||/(1−q)≤ε q^j/(1−q) for j≥0. For ε=0 the sequence is identically zero. This is a norm estimate, not a count of iterations needed by a finite floating-point solver.

## 5. Exact certificate for the supplied synthetic example

The reference input has six unit modes (three opposite coordinate pairs), transverse real amplitude 1/1000 for each, ν=1 and ρ=1/10. Thus ε=(6/1000)exp(1/10). The nonnegative exponential series gives 1+x≤exp(x)≤1/(1−x) for 0≤x<1 by termwise comparison. Therefore

    33/5000 ≤ ε ≤ 1/150 < 1/8,
    q ≤ 4/75,
    4ε² ≤ 1/5625,
    4ε/ν ≤ 2/75.

The sufficient class is certified without floating arithmetic. The exact verifier additionally calculates ten successive rational Taylor enclosures: after the nth term the remaining tail is at most the first omitted term divided by 1−x/(n+2), because all subsequent term ratios are at most x/(n+2). The example is synthetic, with exactly the six declared nonzero coefficients and no additional hidden modes.

The standalone public verifier uses reduced BigInt rationals. It checks 6336 rational viscosity/data-norm pairs for strict contraction arithmetic, including zero, equality and outside cases; 4096 squared response-multiplier instances; ten Taylor enclosures; and the exact example and ledger estimates. All 11 named checks pass. These arithmetic witnesses illustrate the analytical proof, not a numerical continuum integration. Run `node verify.mjs > fresh.json` and compare with `receipt.json`.

## 6. Observed supplied reference tool and scope

The original corrected NEW K reference adapter was reopened and its documented 44 unit tests passed (a nonfatal SQLite connection ResourceWarning was emitted). Its small-data command on the actual supplied example reports ε≈0.006631025508453887, threshold 0.125, contraction factor ≈0.0530482040676311 and ledger ceiling ≈0.00017588199717506452. These are numerical observations; the adapter explicitly denies that its floating classification is itself a mathematical proof. The exact enclosure above independently certifies the stated example. The tool's numerical uncertainty guard is not a rigorous general interval bound.

Private source and tool implementation are not mirrored. This establishes the source's restricted uncut analytic theorem, not unrestricted 3D Navier–Stokes regularity, an authenticated protected GEN, a physical thermal process or a priority claim. The source's uniform high-gradient obligation for arbitrary smooth data remains open.

Proof Before Power.
