# Public summary — Consequence Formation Uniqueness

**Record 023-S5 (candidate) · 10 December 2026**

A unique consequence does not require identical histories or identical terminal states. In a well-founded declared resolution relation, a single terminal outcome is equivalent to pairwise overlap of successor outcome sets at every reachable branching state. Successful uniqueness additionally excludes refusal. Initial branch agreement alone is insufficient.

The exact examination covered 1,024 graphs, 248,832 graph/label assignments, 1,244,160 starting-state cases and 1,881,792 complete terminal-path examinations. All three primary equivalence checks passed for every starting-state case; 1,039,068 applicable actual-join sufficiency checks passed. 158,136 cases had multiple histories with the same successful outcome, of which 43,116 had distinct terminal states. In 20,952 cases, initial branch compatibility concealed subsequent disagreement. Zero contradictions to the tested identities; byte-identical replay verified.

[Proof](PROOF.md) · [Verifier](verify.mjs) · [Receipt](receipt.json) · [SHA-256 checksums](SHA256SUMS)

These are synthetic enumeration counts, not operational statistics. The general theorem assumes a well-founded declared relation and complete outcome labels; no protected native execution, priority claim or physical validation is asserted.

Proof Before Power.
