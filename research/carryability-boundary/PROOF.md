# Carryability and the True-Zero Boundary

**Mathematics Record 021 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Source: URK Formal Validation Campaign v1.1, preserved within VERITA NEW K Tool v2.1; `formal/CarryabilityCollapse.lean`, source README, Formal Trust Ledger, and public consequence resolver. This record formalizes the public-safe binding consequences, not the protected mechanism that computes carryability. The original source is unchanged, held in custody. The source credits Terry Allen Snyder and Samantha Revita for the underlying source custody; this record is presented in the V.A. mathematics estate.

## 1. Declared predicate

The original Lean Witness has six propositional gates: invariant lock I, valid standing S, strictly positive local margin L, positive capacity C, receipt existence R, and verified replay P. Carryability χ is an integer in that source. Define

    B(w) ⇔ I ∧ S ∧ L ∧ C ∧ (χ>0) ∧ R ∧ P.

The consequences below also hold for real χ, as an explicitly declared ordered-scalar extension. The order on χ is used only to test its sign. No formula computing χ from a physical or mathematical carrier is introduced.

## 2. Theorem 1 — strict zero boundary

If B(w), conjunction elimination gives χ>0 and each of the six other gates. Thus χ≤0 implies ¬B(w), even when C is true. In particular χ=0 implies ¬B(w) exactly, without a tolerance or substitution of capacity for carryability. Conversely, χ>0 with all six other gates true implies B(w) by conjunction introduction. These are necessary and sufficient conditions in the declared predicate.

Each gate is independently necessary in the abstract model: assign it false and all others true, with χ positive unless testing χ itself. Then B is false. In the reverse example, make all seven tests true; B is true. Positive capacity alone is therefore insufficient, as are positive carryability alone and any proper subset of the seven required tests. This is a logical result about possible witnesses, not a claim that every abstract combination is physically realizable.

Receipt existence and verified replay are required for B; the static predicate does not by itself prove chronological ordering, atomic persistence, receipt authenticity or the correctness of replayed evidence. The source's theorem names about precedence are read in this necessary-condition sense. Those additional operational properties require separate evidence.

## 3. Theorem 2 — exact sign-class sufficiency and necessity

Let sgn(χ) be −1, 0, or +1 according as χ is negative, zero, or positive. For fixed remaining gates g, B(g,χ)=B(g,sgn(χ)), because the truth of χ>0 is unchanged. Thus disclosure of the sign class is sufficient to reproduce the public logical consequence, without disclosing the exact value of χ. This is not proof that an asserted sign is correct or confidentially computed.

For the binary binding decision the two classes {χ≤0} and {χ>0} suffice. They are also necessary if the same disclosure must reproduce B for all six-gate assignments: at the assignment where all other gates pass, any negative or zero value is refused while any positive value is admitted. A disclosure that identified a positive value with a nonpositive value could not reproduce both decisions.

The source's public resolver distinguishes negative carryability (collapse) from zero (boundary no-bind), and treats positive carryability as passage of that gate, subject to the other gates. When all other gates pass, these three diagnostics are distinct. Hence a diagnostic disclosure sufficient for all such contexts cannot merge any two sign classes. The three-class sign is sufficient and minimal for that restricted diagnostic purpose. This is a partition/factorization result, not a cryptographic or zero-knowledge protocol.

## 4. Theorem 3 — ordered consequence and changed-condition resolution

For a fixed snapshot the source resolver tests receipt context, invariant lock, standing and authority, local margin, capacity, carryability, and replay basis, in that order. It returns the first failed gate's diagnostic, distinguishing negative and zero carryability if reached. If all pass it returns a bindable classification. A finite ordered scan has exactly one first failure when the failure set is nonempty; otherwise it completes with all tests true. Thus its Boolean classification equals the conjunction of its gate tests. An earlier failure may mask the carryability diagnostic; that is not evidence of positive carryability.

The abstract Lean receipt-existence and replay-verifies propositions are stronger semantic statements than the runtime's receipt-context-present and replay-basis-present flags. The equivalence is between the runtime classification and its own flags; equating the flags to authenticated evidence would require an additional validation premise. Likewise the runtime defines standing passage as nonnegative standing and valid authority, not strictly positive standing. Local and target capacity margins are strictly positive in this source's public resolver; this is not a replacement for the separate later KCD capacity-domain rules.

If any required test becomes false in a changed snapshot, the new conjunction is false regardless of prior binding. In particular a change from positive χ to zero invalidates the previous positive classification when evaluated on the new snapshot. The theorem requires evaluation of the new conditions; it is not a proof that a deployed system has detected every change or atomically prevented a consequence.

## 5. Exact public replay

The separately authored public-safe verifier uses six Boolean gates and three synthetic integer signs, exhaustively enumerating 64×3=192 combinations. Exactly one combination passes all gates; 128 nonpositive-sign combinations refuse; 64 combinations have positive capacity and nonpositive carryability. It also compares seven synthetic magnitudes to their sign classes across every enumerated row (1344 comparisons, with repeated coverage of each fixed-gate assignment), demonstrates independent gate necessity, tests diagnostic separation, first-failure precedence and changed-condition refusal. All 12 named checks pass.

Run `node verify.mjs > fresh.json` and compare against `receipt.json`. The mathematical proofs above establish the general predicate conclusions; the finite replay illustrates and checks the executable representation. No private implementation is included.

## 6. Observed source runtime examination

The preserved URK validation resolver was actually executed on 3,456 synthetic input combinations: all Boolean values for the three invariant flags, authority flag, receipt-context flag and replay-basis flag; standing at −1 or 0; local and capacity margins each at negative, zero or positive binary-exact values; carryability −1, 0 or +1. An independently stated conjunction and first-failure specification was compared to each returned classification. All matched, with the nine diagnostic counts in `SOURCE_RUNTIME_OBSERVATION.json`. The original URK suite passed 22/22; the corrected NEW K adapter passed 44/44 (a nonfatal SQLite connection ResourceWarning was emitted).

These are observations of a supplied public-consequence software reference, not independent reproduction of the hidden χ(s,T) calculation or verification of claimed physical measurements. The original formal trust ledger marks the Lean source closed and compilation pending. Lean was unavailable in the examination environment; no new mechanized certification is asserted. Provider attestation can bind a declared sign to an authorized signer and challenge; it does not alone establish scientific correctness of the protected mechanism.

The mathematical record establishes the strict zero boundary **of this carryability predicate**, not a proof of all properties of the broader True Zero computational foundation. No physical deployment, protected native GEN authentication, literature priority or independent referee disposition is claimed. Private source, implementation and protected mathematics remain in custody.

Proof Before Power.
