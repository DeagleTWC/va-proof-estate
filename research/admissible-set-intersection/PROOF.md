# Admissible Set Intersection and Idempotence

**Mathematics Record 023 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *True Zero / Corrected NEW K / KCD–URK: A Consolidated Three-Dimensional Harmonic–Heat Formalization*, 4 November 2026, §7, equation (15), pp. 5–6. The original states that the fixed-snapshot lawful-state filter is idempotent, that changed evidence or timebase requires re-resolution, and that mandatory capacity residuals cannot be replaced by their sum. This record proves those statements and adds explicitly identified set-theoretic corollaries. The original manuscript and private implementation are preserved, not mirrored.

## 1. Source theorem: the fixed-snapshot filter

Let X be a universe of candidate states. At one fixed evidence snapshot, let L_K⊆X be the states meeting the declared KCD conditions and L_U⊆X those meeting URK admissibility. Define L=L_K∩L_U and

    C_KU(S)=S∩L_K∩L_U=S∩L, for S⊆X.

For fixed L, C_L(C_L(S))=(S∩L)∩L=S∩L. This establishes the source idempotence claim for unchanged conditions.

Additional corollaries: C_L(S)⊆S (contractivity). If S⊆T then C_L(S)⊆C_L(T) (monotonicity). The output is the greatest subset of S lying in L: every T⊆S with T⊆L satisfies T⊆S∩L. The fixed points are precisely the subsets of L. For fixed masks A,B, C_A∘C_B=C_B∘C_A=C_(A∩B), by associativity and commutativity. The filter preserves arbitrary unions and nonempty intersections by distributivity; the empty intersection in the full powerset is X and is preserved only when L=X. The source uses “lawful-state closure” descriptively; in standard order-theoretic terminology this is an interior (contractive), not an extensive closure, operator.

These statements concern selection of a subset. They do not construct a state that was absent from the candidate set, establish a unique next state, or supply a physical time evolution.

## 2. Additional theorem: characterization of fixed masks

A map F:P(X)→P(X) is intersection with a fixed set if and only if it is contractive and preserves arbitrary unions (including the empty union). For the forward direction, intersection distributes over unions and is contractive. Conversely, F({x})⊆{x}, so it is either empty or {x}. Put L={x:F({x})={x}}. Since S=⋃_(x∈S){x}, union preservation gives F(S)=⋃_(x∈S)F({x})=S∩L. In particular L=F(X), so the mask is unique. On finite X, preservation of binary unions suffices together with contractivity, which forces F(∅)=∅.

Idempotence alone, even together with contractivity and monotonicity, does not imply the fixed-mask form. On X={a,b}, F(X)=X and F(S)=∅ for every proper subset is contractive, monotone and idempotent, but does not preserve the union of the two singletons. It cannot be a fixed-mask filter. This added characterization delineates the precise mathematical structure used in equation (15).

## 3. Additional theorem: changed-snapshot custody

At two distinct snapshots let A and B be the corresponding effective admissibility masks. For the same candidate universe S, write O=S∩A and N=S∩B for the independently evaluated old and new outputs. Re-filtering only the old output gives H=O∩B=O∩N. Elementary set identities give

    N\H = S∩B\A,
    O\N = S∩A\B,
    H=N if and only if S∩B⊆A.

Thus re-filtering only the old survivors may omit candidates that now qualify. It is sufficient when the new mask is a subset of the old mask (tightening), but in general equality needs the stated criterion. Example: S={a,b}, A={a}, B={b}. The old output is {a}, the newly resolved output is {b}, and filtering the old output against B gives ∅. This is not a failure of fixed-snapshot idempotence: the masks changed.

A fresh resolution must use the currently declared candidate set and current masks; if the candidate set itself changes, the new formula uses that new set. A new membership result is not a physical command or a proof that the evidence is authentic. Neither old membership nor filtering alone supplies new authority. This theorem is an abstract selection result and not a substitute for the source's changed-condition replay protocol.

## 4. Source capacity condition: conjunction, not a total

The source gives a separate residual Φ_d=C_d−M_d−U_d≥0 for every mandatory domain d. In the reference runtime, a declared required margin m_d is also compared to its residual; subtracting that required margin gives the adjusted residual r_d=Φ_d−m_d. The mathematical test in either notation is componentwise.

If all adjusted residuals are nonnegative then their sum is nonnegative for a finite collection of domains. The converse fails as soon as at least two domains are permitted to have independent signs. The source's illustrative residuals 9 and −1 sum to 8, but the negative domain fails. The implication follows by adding nonnegative numbers; the example disproves its converse. If units differ, an unnormalized sum may not even be meaningful; the illustrative comparison is abstract arithmetic. The mathematical condition does not set real apparatus limits.

## 5. Exact public replay and observed reference tool

The independently authored public-safe BigInt-free finite bitset verifier enumerates every triple of subsets on a four-element universe: 4,096 fixed-snapshot cases and 4,096 changed-snapshot cases (the same triple enumeration interpreted under two declared tasks), checks greatest-subset and distribution laws across each fourth subset, and verifies changed-snapshot loss and recovery identities. It enumerates all 256 functions on the powerset of a two-element universe and finds exactly four contractive binary-union-preserving maps, the four intersection masks. It also examines 125 three-coordinate integer residual vectors. 12 named checks pass. These exact bounded examples illustrate the general proofs; enumeration is not the proof of the infinite-universe statements.

Run `node verify.mjs > fresh.json` and compare with `receipt.json`.

The supplied corrected NEW K reference adapter was reopened; 44/44 tests passed with a nonfatal unclosed SQLite connection ResourceWarning. A separate synthetic replay from its supplied admitted case changed only capacity evidence to produce five domain residuals 9, −1, 9, 9, 9 with zero required margins. The positive abstract total was 35. The reference returned ADMIT before the change and ESCALATE after it, identified the failing thermal domain, and used distinct evidence digests. No physical output or replay authority was produced. See SOURCE_RUNTIME_OBSERVATION.json. This is a software-in-the-loop observation of the source-bound corrected reference, not verification that it computes the general powerset filter or authentication of protected NEW K.

## 6. Standing

Equation (15) and the fixed-mask condition are retained exactly. The additional characterization and changed-mask identities are elementary set mathematics offered as explicit corollaries, with no priority claim. No source implementation, native generator, physical validation, independent referee disposition or unrestricted dynamical theorem is asserted. Source manuscript SHA-256: 8423a98d2ec32dc250d5fa3672423dc085d3832c57df73742cd670962c350df0.

Proof Before Power.
