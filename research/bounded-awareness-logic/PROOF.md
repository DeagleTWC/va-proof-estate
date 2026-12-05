# Bounded-Awareness Logic — corrected depth discipline and guarded soundness

**Mathematics Record 019 · Corrected edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: *Bounded-Awareness Logic (BAL): A Depth-Capped, Invariant-Guarded Modal Calculus*, dated 30 December 2025, and the preserved BAL outline, core, theorem, equality-modality, completeness and geometry drafts within the private URK validation campaign in the supplied NEW K archive. The source paper specifies a cap on every context and conclusion formula, guarded box introduction and reflexive Kripke semantics. This edition restores the paper's depth discipline in the rules, proves the corrected core, and records limitations of the original completeness program. The originals remain unchanged and private.

## 1. Syntax, admissible judgments and rules

Formulas are atoms, top, bottom, conjunction, disjunction, implication and invariant-indexed boxes □_I A. Modal depth d is zero on atoms and constants, the maximum of operand depths on binary connectives, and d(□_I A)=d(A)+1. Context Γ is a finite list. Fix a guard InvOK(I,Γ), independent of the cap k; no monotonicity under context change is assumed.

Define Well_k(Γ,A) to mean every member of Γ and A has depth at most k. A corrected proof is a finite tree of the source's rules in which **every node**, including its context and conclusion, satisfies Well_k. In particular, no deep temporary assumption or unused disjunct can escape the cap.

Rules (all premises and conclusions subject to Well_k):

* ax: A∈Γ gives Γ⊢_k A; topI: Γ⊢_k top.
* andI: proofs of A and B in Γ give A∧B; andE projects either conjunct.
* orI: a proof of one disjunct gives A∨B; orE: Γ proves A∨B, and A::Γ and B::Γ each prove C, yielding Γ⊢_k C.
* impI: A::Γ⊢_k B gives Γ⊢_k A→B; impE: proofs of A→B and A in Γ give B.
* boxI: Γ⊢_k A and InvOK(I,Γ) give Γ⊢_k □_I A.
* boxE: Γ⊢_k □_I A gives Γ⊢_k A.

This retains the source core's listed rules; no extra classical axiom, bottom-elimination constructor or general weakening rule is silently added. Lists and guard contexts remain exact. The all-node cap is a correction to the draft implementation, not a change of the source paper's stated intention.

## 2. Theorem — structural cap, monotonicity and strictness

By the definition of a corrected proof, every judgment and every formula in its context has depth at most k. If k≤k', the same proof tree is admitted at k': all depth inequalities remain true and the fixed guard is unchanged. Hence Prov_k is included in Prov_k'.

Induction on n gives d(□_I^n A)=d(A)+n. If Γ is within cap k, Γ⊢_k A, InvOK(I,Γ) and d(A)+n≤k, iterate boxI n times. Every intermediate judgment fits the cap. Conversely, any corrected proof of □_I^n A at cap k implies d(A)+n≤k. This converse concerns the cap only, not the sufficiency of the inequality for derivability.

For any atom p, Γ=[p] and an index I with InvOK(I,[p]), the judgment [p]⊢_(k+1) □_I^(k+1) p is derivable by ax followed by k+1 introductions, but cannot be derived at k. This is a strict *syntactic* hierarchy conditional on a permitted guard. It does not establish separation of semantic expressivity or strictness for an arbitrary guard with no such context. The original general-formula statement needs the added base-depth condition d(A)+n≤k.

## 3. Theorem — soundness with declared invariant persistence

Use the source paper's reflexive Kripke semantics. A model has nonempty world set W, relations R_I, each reflexive, and atom valuations. Constants and binary connectives have ordinary two-valued truth conditions at a world; w satisfies □_I A exactly when every R_I successor u satisfies A. A context is true if all its members are true. Restrict models to those satisfying the guard-persistence condition:

    InvOK(I,Γ) and w R_I u and w satisfies Γ imply u satisfies Γ.

This is an assumption on the relation, valuation and guard together, not a theorem about arbitrary reflexive relations. For a fixed guard, soundness holds in every compatible model.

Proof by induction on a corrected proof tree, uniformly for all worlds. Ax uses membership, topI uses truth of top. Conjunction rules use pairing and projection; disjunction introductions use either true disjunct; disjunction elimination uses the true disjunct to satisfy its corresponding branch context and then the induction hypothesis. Implication introduction uses the induction hypothesis on the extended context at the same world whenever the antecedent is true. Implication elimination uses the two premise truths. For boxI, assume w satisfies Γ. For every successor u, guard persistence gives u satisfies Γ, so the induction hypothesis yields u satisfies A. Thus w satisfies □_I A. For boxE, reflexivity makes w its own successor, so truth of the box implies truth of A at w. All rules are covered. The cap limits syntax, not the number of worlds or search steps.

Necessity of the modal assumptions: with worlds 0,1, reflexive edges and 0→1, and p true only at 0, p is true at 0 but □p is false there. Unrestricted box introduction from [p] would be unsound. Conversely, with only edges 0→1 and 1→1 and p true only at 1, □p is true at 0 but p is false there; box elimination requires reflexivity (or another sufficient assumption). A strictly level-decreasing relation cannot itself be reflexive on a nonempty set, so the source outline's stratified alternative needs a different rule or relation.

## 4. Theorem — derivability of cut

Given P:Γ⊢_k A and Q:A::Γ⊢_k C, apply impI to Q to obtain Γ⊢_k A→C, then impE with P. All new formulas fit k because d(A→C)=max(d(A),d(C)); the existing proof nodes and their guard contexts are unchanged.

This proves the stated cut *admissibility as derivability* using the source's implication rules, with no substitution of an invariant guard into a changed context. It does not establish normalization, detour elimination, height-preserving substitution or a subformula proof search bound. The original induction sketch attempts to transport InvOK(I,A::Γ) to InvOK(I,Γ) without an axiom warranting that implication. Such transport is unnecessary for the derivability result above, and is not licensed in general.

## 5. Completeness obstruction and equality baseline

The arbitrary-guard completeness claim is false as stated. Fix InvOK(I,Γ)=false for all I,Γ. Every reflexive Kripke model meets the persistence condition vacuously, and □_I top is true at every world. Yet for k≥1 there is no corrected proof of the empty-context judgment ⊢_k □_I top. To see this, use an auxiliary two-valued algebra assigning every boxed formula false, irrespective of its operand, while interpreting all nonmodal connectives classically. All ax/top/propositional rules preserve truth; boxE preserves truth vacuously because its boxed premise is never true; boxI cannot occur because its guard is false. Induction therefore proves truth preservation for every corrected derivation in this auxiliary algebra. □_I top is false there, proving nonderivability. This algebra is a proof-theoretic counterinterpretation, not a compatible Kripke frame. The finite replay checks refusal of direct box introduction; the general nonderivability follows from this induction, not enumeration of proofs.

For the source's separate equality-modality baseline, when R_I is equality for every I, □_I A is equivalent to A at every world. Structural induction shows that deleting every box gives a propositional formula with the same truth at each world. A finite formula with m distinct atoms consequently admits a semantic truth-table decision procedure with 2^m valuations in this equality-only model class (arbitrary valuations), and any semantic counterexample has a one-world witness. This does not prove guarded syntactic completeness, unrestricted fixed-k decidability, or a polynomial-in-input-size complexity bound. The equality-frame constructor in the original draft fixes every atom false and the soundness statement ranges over arbitrary reflexive Frame values instead of enforcing equality; the restricted theorem here quantifies over equality frames with arbitrary valuations.

## 6. Source correction and open obligations

Direct source inspection, not a Lean compiler diagnosis:

* BAL_core.lean omits the all-context cap and the side checks for impI and orI. At k=0 its topI then orI can derive top∨□p, and topI under assumption □p then impI can derive □p→top, violating the declared cap. BAL_theorems.lean's depth-proof cases contain admits and incomplete terms. The corrected calculus enforces the full paper's depth condition at every node.
* BAL_theorems.lean's iterated-box construction accepts a general base formula but omits its depth from the needed inequality. Section 2 supplies the correct bound.
* BAL_core.lean's cut sketch changes contexts under guards without the needed guard-transport law. Section 4 proves the narrower stated admissibility directly, not normalization.
* BAL_completeness.lean uses one-way Hintikka closure and admitted reverse truth-lemma cases. Its maximality axiom concludes only an existential with True, not extension or consistency of the supplied set. Its small-model statement has no actual size bound. Equality relations alone also collapse the box and do not capture general guarded models. Section 5 gives an explicit arbitrary-guard completeness obstruction.
* BAL_duality.lean's theorem concludes True and its structures omit the claimed algebraic/duality laws. BAL_treewidth.lean defines treewidth as zero and uses a placeholder formula type. Neither establishes the advertised geometry theorem.
* Lean was not installed in the examination environment. No successful Lean compilation, full completeness, fixed-k decision algorithm, nontrivial treewidth bound or literature priority is asserted.

## 7. Exact replay and custody

The public-safe, separately authored verifier implements finite proof-tree checking for the listed constructors and a one-index Boolean Kripke example. It exercises every rule, rejects cap violations at roots and interior nodes, rejects a false guard, verifies exact depth boundaries through 12, and tests the modal assumption counterexamples. Across all 4 reflexive relations on two labeled worlds and all 16 valuations of two atoms (64 models), it evaluates 241 declared contexts per model for persistence, evaluates 1,920 formula/world cases and 480 equality-frame cases, and checks 156,920 generated proof certificates for admissibility and truth. In this replay each model's guard is defined by its own context-persistence test. These are model-relative finite witnesses, not 156,920 independent universally valid theorems. All 15 named checks pass. General results are established by the arguments above, not by finite replay.

Run `node verify.mjs > fresh.json` and compare with `receipt.json`. The verifier checks constructed finite proof trees; it is not a complete proof-search algorithm or an adversarial input parser.

The private VERITA NEW K Tool v2.1 corrected reference adapter independently reproduced 44/44 unittest passes, with a nonfatal SQLite connection ResourceWarning. It does not directly implement BAL. The private archive, original Lean drafts and implementation remain in custody. Their source hashes are recorded in the manifest. This is a corrected public mathematical exposition, not authenticated protected GEN execution, formal Lean certification or independent peer review.

Proof Before Power.
