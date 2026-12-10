# Conservation of Unresolved Burden Across Basin Transfers

**Mathematics Record 023-S4 (candidate) · Edition 1.0 · 10 December 2026 · V.A. Proof Estate**

## 1. Source and mathematical question

Source lineage: True Zero → URK → Elements Basin → Lawful Continuance, following the author's requested examination order. The source *Basin Elements Exploration — Formalization v1.0*, Terry Snyder, §§4 and 7 (P1–P3), distinguishes unresolved content, transfer and resolved expression; a drain is not deletion. The [Natural Order public statement](https://github.com/DeagleTWC/va-proof-estate/blob/main/publications/natural-order/NATURAL-ORDER-ONE-GOVERNING-RELATION.md) provides the capacity relation Φ=C−M. This examination extends [Record 023-S2](https://github.com/DeagleTWC/va-proof-estate/blob/124709403b683d86831c15fa90ebe35815ff596b/research/lawful-continuance/PROOF.md) and [Record 023-S3](https://github.com/DeagleTWC/va-proof-estate/blob/4c209b1df1936cdf871e57b53c4520cf82cdf468/research/cross-domain-contradiction/PROOF.md). It uses a declared abstract accounting carrier, not the protected basin geometry or native generator. The mathematics below is an elementary conservation identity and its converse for this carrier, not a priority claim.

Question: Can a closed family of basins preserve unresolved and resolved content, while establishing the custody of each transfer rather than merely the total?

## 2. General theorem — local, boundary and global conservation

Let B be a finite nonempty set of basins. For each i∈B, let u_i≥0 be initial unresolved content, v_i≥0 the final unresolved content and q_i≥0 newly resolved content credited to a distinct account. All are in one common additive accounting unit. For each ordered pair of distinct basins let f_ij≥0 be a declared transfer from i to j, debited and credited once. Put f_ii=0. The local balance condition is

    v_i + q_i − u_i = Σ_j f_ji − Σ_j f_ij.                   (1)

The resolved ledger is a cumulative accounting quantity, not a measured material or energy field. The transfer entries and credited resolution must represent actual content in any application. Local capacities C_i may impose u_i≤C_i and v_i≤C_i; other source admissibility conditions remain separate.

For every subset A⊆B, summing (1) over i∈A gives

    Σ_(i∈A) (v_i+q_i−u_i) = Σ_(j∉A,i∈A) f_ji − Σ_(i∈A,j∉A) f_ij.    (2)

**Proof.** Each transfer whose two endpoints lie in A contributes once with positive sign at the destination and once with negative sign at the source. The two terms cancel exactly. Transfers with both endpoints outside A do not enter the sum. Only the signed cross-boundary transfers remain. QED.

Taking A=B establishes the closed global identity:

    Σ_i v_i + Σ_i q_i = Σ_i u_i.                           (3)

Conversely, if (2) holds for all subsets, it holds for A={i}, which is exactly (1). Local balance is thus equivalent to all subset balances, and implies global balance. The converse from global balance alone is false for two or more basins. With u=(1,0), q=(0,0), all declared transfers zero and v=(0,1), the total agrees but the local balances fail. The capacities may both be 1, so capacity passage does not repair the contradiction.

## 3. Lawful continuation and resolved custody

For a finite sequence of steps obeying (1), write u_i^(t+1)=v_i^(t), and let Q_i^(t+1)=Q_i^(t)+q_i^(t) with Q_i^(0)=0. Summing (3) over successive steps telescopes:

    Σ_i u_i^(T) + Σ_i Q_i^(T) = Σ_i u_i^(0).               (4)

The global unresolved account is nonincreasing, since each credited q_i is nonnegative; reduction in unresolved content is exactly matched by increase in resolved content. If every q_i=0, total unresolved content itself is unchanged. For any subset A, summing (2) over steps gives its exact cumulative boundary-transfer and resolution account. This proves no-loss accounting for a connected history satisfying the declared balance. It does not assert that any arbitrary candidate transfers are admissible, that a step exists, or that conservation alone authenticates a history.

## 4. Contradiction integrity and capacity

Define the local discrepancy δ_i = v_i+q_i−u_i−(Σ_j f_ji−Σ_j f_ij). The global discrepancy equals Σ_i δ_i. Therefore equal-and-opposite errors can cancel globally. Full local balance is equivalent to δ_i=0 for every i, or equivalently Σ_i |δ_i|=0. These tests use comparable accounting units, not an aggregation of heterogeneous physical dimensions. With different native unit spaces, a conserved common accounting value and its correspondence must be supplied before addition.

The local residual Φ_i=C_i−v_i is nonnegative for every admitted final basin in the finite examination. A positive sum of residuals cannot substitute for each mandatory capacity constraint, consistent with Record 023. Endpoint balances cannot determine the individual transfer history uniquely: e.g. adding a permitted balanced cycle leaves every net balance unchanged. The declared transfer history and its witnesses therefore remain separate from the aggregate result. No cyclic physical mechanism is specified here.

## 5. Fresh exact examination

The verifier uses three abstract basins on a directed accounting ring, each initial stock in {0,1,2,3}, each of three transfer entries and three resolution entries in {0,1,2}, and each capacity in {2,3}. This gives 4^3 × 3^6 × 2^3 = 373,248 candidate configurations. The synthetic model adds the restriction that a basin may spend only its initial stock in a step; newly received units cannot fund another outgoing entry in that same step. This is a chosen examination convention, not a general source law.

The formula-based admission and stock update are compared against an independently constructed token ledger that assigns each initial unit exactly once to retained stock, a destination, or a resolved account. For every admitted case, all local equations and all eight subset equations are verified. Two deliberate negative-control classes check (a) an omitted destination credit and (b) a reallocation of a final unit to a different basin without altering the declared transfers or total, while keeping final stock within capacity. They demonstrate global discrepancy and hidden local discrepancy respectively.

| Examination | Result |
|---|---:|
| Candidate classification agreement | 373,248 / 373,248 |
| Admitted | 17,800 |
| Refused for initial capacity, source funding or final capacity | 355,448 |
| Local balance checks | 53,400 |
| Global balance checks | 17,800 |
| Subset balance checks (including empty and full sets) | 142,400 |
| Omitted transfer credit controls detected | 14,425 |
| Total-preserving misallocation controls detected | 17,560 |
| Contradictions to tested identities | 0 |

Negative-control counts overlap and apply only to qualifying admitted cases. Refused configurations are valid negative examination results, not test failures. The general identities are proved independently of enumeration; the enumeration covers a single finite abstract carrier.

    node verify.mjs > fresh.json
    diff receipt.json fresh.json
    sha256sum -c SHA256SUMS

## 6. Standing

Positive mathematical result: local transfer custody implies exact boundary and closed global conservation; complete subset balance conversely implies local balance. A lawful connected history maintains the total across unresolved and resolved accounts. Global conservation alone cannot establish lawful local custody. This formalizes a public mathematical expression of the basin non-deletion and drain-as-transfer propositions. No physical universality, actual native execution, literature priority or independent empirical validation is claimed. The balance law and common additive carrier are stated hypotheses, not a derivation of all physical conservation laws. No protected mathematics is disclosed.

Proof Before Power.
