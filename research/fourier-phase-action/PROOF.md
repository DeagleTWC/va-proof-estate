# Fourier Phase Action and Continuum Convergence

**Mathematics Record 024 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *True Zero / Corrected NEW K / KCD–URK: A Consolidated Three-Dimensional Harmonic–Heat Formalization*, 4 November 2026, §6, Theorems 6.1–6.2, equation (14), Remark 6.3 (Continuations 86–87). This public-safe exposition preserves those source results, expands the compactness argument and adds explicit rational shear bounds. It uses the fully admitted downstream Fourier specialization, not a disclosure of protected NEW K generation.

## 1. Declared carrier and uniform energy account

Use normalized volume measure on the periodic three-torus of period 2π. Let ν>0 and a be one fixed mean-zero, divergence-free, real finite-energy initial field. Let Λ_N be nested finite symmetric nonzero mode sets exhausting the integer lattice without zero, for example full cubes. Each Galerkin initial field is the orthogonal projection of the same a. Extend its coefficients U_k^(N) by zero outside Λ_N. They obey the source finite system in Record 020,

    dU_k/dt = −ν|k|²U_k + N_k(U),
    N_k(U) = −i P_k Σ_(l+m=k) (U_l·m)U_m,

where P_k is orthogonal transverse projection and every retained interaction is included (source α≡1). Reality and transversality hold. Put K_N=½Σ|U_k|², D_N=Σ|k|²|U_k|², and K_0=½||a||²₂. The finite global existence and exact energy identity give

    K_N(t)+ν∫₀ᵗ D_N(s)ds=K_N(0)≤K_0.
    ∫₀^∞ D_N(s)ds≤K_0/ν.

D_N here does not include viscosity; Record 020's viscous ledger rate is νD_N.

## 2. Theorem 6.1 — refinement-independent entire-future weighted phase action

For p>3 put W_p=Σ_(k≠0)(1+|k|)^(-p). The shell ||k||∞=n has exactly (2n+1)^3−(2n−1)^3=24n²+2 elements. As |k|≥n, W_p≤26Σ_(n≥1)n^(2−p)<∞. In particular W_4≤52 by the integral comparison for Σ n^(-2).

Transversality gives U_l·m=U_l·k when l+m=k. By projection norm one, triangle inequality and Cauchy–Schwarz,

    |N_k|≤|k| Σ_(l+m=k)|U_l||U_m|≤2|k|K_N.

For every contributing pair at least one parent has norm ≥|k|/2. Cover the pairs by these two conditions (overlap only increases the upper bound). On the first group |k||U_l|≤2|l||U_l|, so Cauchy–Schwarz bounds its contribution by 2 sqrt(2K_N D_N). On the second group the identical estimate charges the m parent instead. Thus

    |N_k|≤4 sqrt(2K_N D_N),     |N_k|²≤32K_N D_N.

Since |k|⁴/(1+|k|)^p≤|k|² for |k|≥1, p>3, the squared derivative estimate gives

    Σ_k |dU_k/dt|²/(1+|k|)^p
       ≤ 64 K_N D_N W_p + 2ν² D_N.

Integrating over the entire positive time axis proves the source equation (14):

    ∫₀^∞ Σ_k |dU_k/dt|²/(1+|k|)^p dt
       ≤ 64 K_0² W_p/ν + 2νK_0.

The right side is independent of the cutoff. The p=4 bound with W_4≤52 is one explicit, nonoptimal numerical corollary. This is a negative-order weighted time-derivative estimate, not a bound on the unweighted fine-phase action or supremum gradient.

## 3. Theorem 6.2 — strong space–time convergence of a subsequence

Fix T<∞ and R>0. The amplitudes of the finitely many low modes |k|≤R are uniformly bounded by the kinetic identity. Their time derivatives are bounded in L²(0,T) because each inverse action weight is at most (1+R)^p. Cauchy–Schwarz in time yields a common modulus of continuity proportional to |t−s|^(1/2) for the finite-dimensional low-mode vector. Arzelà–Ascoli therefore yields uniform convergence on [0,T] along a subsequence. Diagonal selection over integer radii and integer time horizons gives a single subsequence N_j with this property on every finite radius and horizon.

Independently the source heat/dissipation identity gives

    ∫₀ᵀ Σ_(|k|>R)|U_k^(N)(t)|² dt ≤ K_0/(νR²).

Indeed |k|²>R² on the tail. For two members of the diagonal subsequence, their low-mode L² difference tends to zero, while the squared L² difference of their tails is bounded by 4K_0/(νR²). Taking R large and then both subsequence indices large proves the full sequence along this subsequence is Cauchy in L²((0,T);ℓ²). Completeness supplies a limit; its coefficients coincide with the uniform low-mode limits. Limits on overlapping horizons agree. Parseval gives strong L² convergence of the physical fields. In particular,

    ||u_j⊗u_j−u⊗u||_L¹
      ≤ (||u_j||_L²+||u||_L²)||u_j−u||_L² → 0.

For each finite T the gradients are bounded in L² by the energy account and converge weakly along a further diagonal subsequence, with distributional limit ∇u by the strong velocity convergence. The limit inherits zero mean and divergence freedom. For smooth divergence-free finite-Fourier test fields compactly supported in time (allowing initial-time values), their modes belong to Λ_N for all sufficiently large N. Integrating the finite equations against them, pass to the limit using strong velocity and product convergence, weak gradient convergence and strong initial projection convergence. This yields the usual incompressible weak formulation with initial data a. Smooth periodic divergence-free test fields are approximated by finite Fourier projections with their derivatives uniformly converging on the compact time support, so the formulation holds for them as well.

At each time, uniform convergence of the low modes and the uniform ℓ² bound give weak ℓ² convergence to the coefficient limit, with norm bounded by sqrt(2K_0). The limit is weakly continuous in time by approximating any ℓ² test vector with finite-support vectors and using the uniform bound. At t=0 all coefficients agree with a; weak convergence as t↓0 and the energy bound give strong initial attainment. Lower semicontinuity at each time and for the gradient integral gives

    ½||u(t)||²₂ + ν∫₀ᵗ||∇u||²₂ ds ≤ K_0.

This proves existence of a global finite-energy weak solution in the declared periodic setting, including the initial-time energy inequality. It does not assert smoothness, uniqueness, equality of limiting dissipation or convergence of the entire Galerkin sequence. These are standard Galerkin compactness arguments expanded from the source, not a priority claim.

## 4. Source Remark 6.3 — the unresolved dissipation limit

Take the exact shear family U_±(n,0,0)(t)=exp(−ν n²t)(0,1,0), all other modes zero. Advection vanishes because the velocity direction is orthogonal to the only wave vector direction. Each member has K(0)=1. Direct integration gives, for T>0,

    ∫₀ᵀ ||u_n||²₂ dt = (1−exp(−2ν n²T))/(ν n²),
    H_n(T)−H_n(0) = 1−exp(−2ν n²T),
    ∫₀^∞ Σ_k |dU_k/dt|²/(1+|k|)^p dt = ν n²/(1+n)^p.

Thus the velocities tend strongly to zero in L² space–time, the weighted action tends to zero for p>3, and yet the heat increment tends to one on every positive fixed interval. For ν=T=1, the elementary inequality exp(x)≥1+x gives heat ≥2n²/(1+2n²), while the squared velocity norm is ≤1/n². At p=4 the entire-time action is ≤ν/n². This is a family with varying initial data, not the fixed-datum Galerkin sequence of Theorem 6.2. It proves that the stated convergence and action estimates alone cannot identify the heat limit; it is not a blowup construction or a counterexample to fixed-datum regularity.

## 5. Exact public replay and observed tool

The separately authored public-safe verifier checks the lattice shell count by enumerating 68920 nonzero points in the cube of radius 20; 768 mode inequalities across 64 integer transverse real-coefficient carriers, including 768 nonzero projected nonlinear outputs; 256 squared-radius tail tests; and 512 rational shear parameter cases. The two nonlinear norm bounds are checked after squaring, using twice the orthogonal projection to keep integer arithmetic. The rational shear checks exercise bounds on the exact formulas above, not numerical time integration. All 9 named checks pass. The general proofs establish the infinite-dimensional results, not finite enumeration. Run `node verify.mjs > fresh.json` and compare with `receipt.json`.

The actual supplied corrected VERITA NEW K reference adapter was reopened and its documented 44/44 unit tests passed (a nonfatal SQLite connection ResourceWarning was emitted). Its eight-mode harmonic-step example converged in two iterations, with numerical equation residual 2.6305190512133534e−17 and signed closure residual −4.235164736271502e−22 (before − after − heat). The tool performs a finite step, not the continuum compactness construction. These numerical observations are separate from the mathematical proof. No protected source or implementation is mirrored.

## 6. Standing and remaining boundary

The source's Theorems 6.1 and 6.2 are retained, with the low-mode compactness, weak limit and initial-data argument made explicit. The remaining arbitrary-data high-gradient estimate is not established. Related records: 017 (nested-basin gradient recovery), 020 (finite harmonic energy account), 022 (uncut analytic small-data continuation). No unrestricted Navier–Stokes regularity, independent referee disposition, physical validation, protected GEN authentication or literature priority is asserted. Private manuscript SHA-256: 8423a98d2ec32dc250d5fa3672423dc085d3832c57df73742cd670962c350df0.

Proof Before Power.
