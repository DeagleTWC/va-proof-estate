# Lawful Continuance Across Changing Conditions

**Mathematics Record 023-S2 (candidate) · Edition 1.0 · 10 December 2026 · V.A. Proof Estate**

Source: [Record 023-S1](https://github.com/DeagleTWC/va-proof-estate/blob/51ddb63b9afbfd7d2f988c9e8901bf091670be54/research/cross-domain-resolution/PROOF.md), extending Record 023, equation (15), from the 4 November 2026 corrected NEW K harmonic–heat formalization. Public mathematical extension only; the source's protected mathematics remains intact. The examination follows True Zero → URK → Elements Basin → Lawful Continuance.

## 1. General continuation theorem

Let X_t be the candidate space at snapshot t, L_t the intersection of all current domain admissibility preimages in X_t (as in S1), and G_t the invariant-admissible subset. Let S⊆X_0 be the original candidate set. For each t≥1, let R_t⊆X_(t−1)×X_t be a declared transition relation; R_t[V] denotes the relational image of V. No physical transition law is supplied by the theorem.

Define

    V_0 = S ∩ L_0 ∩ G_0
    V_t = R_t[V_(t−1)] ∩ L_t ∩ G_t.

**Theorem.** For every finite t, V_t is exactly the set of endpoints of histories (x_0,…,x_t) beginning in S, satisfying all snapshot admissibility and invariant conditions, and satisfying (x_(j−1),x_j)∈R_j at every step. Every prefix of such a history satisfies the same conditions at its respective snapshot. V_t is thus the greatest endpoint set supported by such histories.

**Proof.** At t=0, this is precisely the definition of V_0. Suppose the claim holds at t−1. If y∈V_t, by the definition of relational image there exists x∈V_(t−1) with (x,y)∈R_t. The induction hypothesis supplies a valid history ending at x. Appending y gives a valid history because y∈L_t∩G_t. Conversely, any valid history of length t has a valid prefix ending at x∈V_(t−1); its last edge puts y∈R_t[V_(t−1)], and the final conditions put y∈L_t∩G_t. Hence y∈V_t. Every prefix retains the constraints of its own snapshot by restriction of the original history. The endpoint characterization also gives maximality. QED.

## 2. Invariant continuity and limits

Each admitted history satisfies its local invariant predicates. If there is additionally a common value space Z and maps q_t:X_t→Z, and every applicable edge preserves q_t(y)=q_(t−1)(x), repeated equality gives q_t(x_t)=q_0(x_0). Thus even differing state spaces can preserve a common invariant value. This is a conditional conservation result; the edge preservation premise must be established separately for a physical application.

An empty V_t implies every later V is empty along this same history, since a relational image of the empty set is empty. This does not prohibit a separately qualified fresh formation. New current admissibility alone is not evidence of continued standing from the original history.

The endpoint set does not by itself store the path or establish operational receipt custody. The theorem supplies existence of a path, not a unique path, a persistence guarantee, or an actual physical history. Snapshot indices are an abstract ordering of observations, not a physical time law.

## 3. Distinguishing current standing and continuance

The current admissible set L_t∩G_t can strictly contain V_t. For two states a,b, let S={a}, G_0=G_1={a,b}, L_0={a}, L_1={b}. With R_1={(a,b)}, the continuation reaches b. With R_1 empty, b has current admissibility but no continuation from a. Both situations have identical endpoint conditions. The connecting relation is essential.

## 4. Exhaustive fresh examination

The verifier uses two states, three snapshots, all four subsets for the initial set, invariant mask and each of three snapshot masks, and all sixteen binary relations for each of two transitions. There are 4^5 × 16^2 = 262,144 configurations. The finite invariant mask is held fixed as a special case of the general theorem. Every one of eight candidate length-two paths is independently enumerated per configuration, for 2,097,152 total path checks.

| Check | Result |
|---|---:|
| Exact reachable sets at all snapshots | 262,144 / 262,144 |
| Invariant membership | 262,144 / 262,144 |
| Valid prefix restriction | 262,144 / 262,144 |
| Empty-history absorption | 262,144 / 262,144 |
| Complete paths admitted | 10,240 |
| Configurations with current-only false passes relative to continuity | 108,071 |
| Current-only false-pass state instances | 121,872 |
| Contradictions to tested identities | 0 |

The false-pass counts describe this exhaustive synthetic universe, not a failure rate for real systems. Three additional explicit controls test connected change, disconnected change, and empty history. The general theorem is proved independently of enumeration.

    node verify.mjs > fresh.json
    diff receipt.json fresh.json
    sha256sum -c SHA256SUMS

## 5. Standing

Positive mathematical result: a single relational continuation rule preserves each declared domain condition along a connected history; current admissibility alone does not imply that continuity. The supplied invariant masks and transition relations are mathematical hypotheses, not authenticated protected NEW K outputs. No priority, physical validation, or unrestricted universal unification proof is asserted. No protected source disclosed.

Proof Before Power.
