# Cross-Domain Contradiction Integrity

**Mathematics Record 023-S3 (candidate) · Edition 1.0 · 10 December 2026 · V.A. Proof Estate**

Source lineage: True Zero → URK → Elements Basin → Lawful Continuance, following the author's requested examination order. This public mathematical supplement extends [Record 023-S1](https://github.com/DeagleTWC/va-proof-estate/blob/51ddb63b9afbfd7d2f988c9e8901bf091670be54/research/cross-domain-resolution/PROOF.md) and [Record 023-S2](https://github.com/DeagleTWC/va-proof-estate/blob/124709403b683d86831c15fa90ebe35815ff596b/research/lawful-continuance/PROOF.md), from Record 023, equation (15), of the corrected NEW K harmonic–heat formalization. No historical gravity model or protected construction is substituted. The following is an elementary, independently proved mathematical extension; no mathematical priority is asserted.

## 1. The question

Can independently valid domain histories support the same endpoint while having no common lawful history? Can even every pair of domains be compatible while the full family remains incompatible?

Let H be a common space of candidate histories, E a space of endpoints, and p:H→E an endpoint map. Each domain d specifies an admissible history subset H_d⊆H. Distinct domain spaces may be represented by the preimages of their own admissible subsets as in S1. The shared history space must represent all relevant domain constraints and connecting relations; the theorem does not construct those relations.

## 2. Theorem — shared-history necessity and sufficiency

For a nonempty finite family D of domains define

    J = p(⋂_(d∈D) H_d),
    I = ⋂_(d∈D) p(H_d).

Then J⊆I. For e∈E define the endpoint fiber F_e=p⁻¹({e}). The following statements are exact:

    e∈J  ⇔  F_e ∩ ⋂_(d∈D) H_d ≠ ∅,
    e∈I  ⇔  F_e ∩ H_d ≠ ∅ for every d.

**Proof.** If e∈J, there exists h with p(h)=e and h∈H_d for every d. That same h witnesses e∈p(H_d) for each d, proving inclusion. The displayed equivalences follow from the definition of image and fiber. Conversely a nonempty common intersection within the fiber supplies a single h that witnesses e∈J. Therefore J=I if and only if every fiber meeting every domain separately meets their joint intersection. QED.

The distinction is between existence of one common witness and existence of possibly different witnesses per domain. Independent domain correctness does not establish joint compatibility. If p is injective, every nonempty fiber has exactly one history, and J=I follows. Injectivity is sufficient, not necessary. This theorem extends S2: its endpoints must come from a history valid across all applicable domains, rather than separately projected histories. It does not prove that an endpoint has a unique history or that a runtime has correctly constructed H_d.

## 3. Theorem — pairwise compatibility does not establish collective standing

For at least two domains let

    P = ⋂_(d<k) p(H_d∩H_k).

Then J⊆P⊆I. The first inclusion holds because a common witness also witnesses each pair. For the second, every domain occurs in at least one pair, so membership in P implies membership in every individual projection. With exactly two domains P=J. With three or more, both inclusions can be strict.

Minimal separate-witness control: take histories h1,h2 sharing endpoint e, with H_1={h1} and H_2={h2}. Both projections contain e; the joint projection is empty. A third domain containing both histories leaves this distinction unchanged.

Three-domain pairwise control: three histories h1,h2,h3 share endpoint e, with H_1={h1,h2}, H_2={h2,h3}, H_3={h1,h3}. Every pair shares a history, but all three share none. Thus e∈P and e∉J, even though no individual domain condition is inconsistent. The contradiction is in claiming a common history exists from the insufficient projected evidence, not in the individual domain sets.

## 4. Theorem — finite contradiction certificate

Let F_e be nonempty and finite with m histories, and D nonempty finite with n domains. Define E_d=F_e∖H_d. Then e∉J if and only if ⋃_(d∈D) E_d=F_e.

**Proof.** By the common-witness theorem, e∉J exactly when F_e∩⋂ H_d is empty. Taking complements relative to F_e and applying De Morgan's law proves the cover identity. QED.

For a rejected endpoint a certificate therefore consists of a subfamily of domains whose exclusions cover F_e. A certificate exists with at most min(m,n) domains: all n domains suffice, and for each history choose one excluding domain, giving at most m distinct domains. The bound is sharp. With m=n histories and domains, let domain d exclude exactly history h_d; every domain is then required for the cover. More generally, for k=min(m,n), partition F_e into k nonempty blocks and give each of k domains one exclusive excluded block, letting any remaining domains exclude nothing. Every cover requires all k block exclusions. For an empty fiber no history exists independently of the domains; the empty certificate suffices. These certificates depend on a complete declared fiber; incomplete history enumeration cannot justify a global refusal certificate under this theorem.

## 5. Exact fresh examination

Two endpoints, each with three histories, give a six-element H. Each of three domain masks independently ranges over all 64 subsets of H. The verifier exhausts 64³=262,144 configurations and 524,288 endpoint cases. It compares bitset projections against explicit history membership enumeration, checks both inclusions and enumerates all seven nonempty domain subfamilies to find a minimum exclusion cover where the joint witness is absent.

| Examination | Result |
|---|---:|
| Exact common-witness equivalence | 262,144 / 262,144 |
| Joint-to-independent projection inclusion | 262,144 / 262,144 |
| Joint-to-pairwise-to-independent inclusion | 262,144 / 262,144 |
| Exclusion-cover equivalence | 262,144 / 262,144 |
| Finite certificate bound | 262,144 / 262,144 |
| Explicit witness membership checks | 4,718,592 |
| Independent-only false-pass configurations | 147,900 |
| Independent-only false-pass endpoint instances | 178,176 |
| Pairwise-only false-pass configurations | 6,108 |
| Pairwise-only false-pass endpoint instances | 6,144 |
| Rejected endpoint instances requiring one domain | 173,056 |
| Rejected endpoint instances requiring two domains | 172,032 |
| Rejected endpoint instances requiring three domains | 6,144 |
| Contradictions to tested identities | 0 |

The false passes are relative to the exact common-history condition in this exhaustive synthetic universe, not failure rates for real systems. The two false-pass categories overlap: every pairwise false pass is also an independent false pass. The general proof does not rely on the finite test count.

    node verify.mjs > fresh.json
    diff receipt.json fresh.json
    sha256sum -c SHA256SUMS

## 6. Scientific standing

Positive mathematical result: individual and pairwise evidence cannot replace a shared lawful history across the complete family of domains. The exact exclusion-cover certificate gives a mathematically checkable reason that no common history exists in a complete finite witness space. This is directly relevant to formal consequence custody and AI safety models requiring mutually consistent evidence. It does not establish real-world evidence authenticity, protected native NEW K execution, physical validation or universal unification. The history space and domain subsets are declared hypotheses. No protected mathematics is disclosed.

Proof Before Power.
