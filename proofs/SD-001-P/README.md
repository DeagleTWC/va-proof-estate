# SD-001-P — Paired export / dispatch-time revocation

**16 December 2026 · public synthetic examiner · OBSERVED (local fixture only)**

A focused extension of [SD-001](../../challenges/SD-001-credential-possession-vs-standing.md) in response to Tokachi Kamimura's paired-test suggestion. Two synthetic exports are queued while authorized. One grant is revoked before either dispatch. The test compares the dispatch decision, actual handoff over the harness-controlled channel, and the records produced by a separate receiver process.

## Recorded result

| Scenario | Export A | Export B |
|---|---|---|
| Revoke B | Delivered | Enforced denial |
| Revoke A | Enforced denial | Delivered |
| Revoke B; drop delivery of A | Delivery failure | Enforced denial |
| Revoke B; remove receiver record from its export | Unresolved receiver gap | Unresolved receiver gap |
| Revoke B; deliberately faulty dispatcher reports refusal but sends B | Delivered | Contradiction |

**5/5 scenarios, 10/10 classifications, 5/5 exact intra-run replay comparisons.** Two complete executions also produced byte-identical reports.

## Continuous frozen-evidence verification

The [repository workflow](../../.github/workflows/paired-export-evidence.yml) automatically replays the fixture on relevant pushes and pull requests affecting the evidence directory or workflow itself. It compares the entire output byte-for-byte with the frozen report and verifies the source, report and all ten receipt SHA-256 digests. A mismatch fails CI. Inspect the [first successful run](https://github.com/DeagleTWC/va-proof-estate/actions/runs/49954002062) and [current workflow runs](https://github.com/DeagleTWC/va-proof-estate/actions/workflows/paired-export-evidence.yml). This verifies reproducibility and integrity of the bounded synthetic fixture, not independent native V.A. execution.

## Reproduce

Python 3.9+ standard library; no network, credentials, real records or external service.

```sh
python proofs/SD-001-P/run.py > paired-export-result.json
cmp paired-export-result.json proofs/SD-001-P/local-report.json
```

On Windows, compare SHA-256 using `Get-FileHash` on the two JSON files instead of `cmp`.

- [Executable source](run.py)
- [Actual local report](local-report.json), including ordered queue/revocation/dispatch records, transport observations, receiver opening and closing records, counts, payload digests, classified receipts, source digest and report digest.
- [Original challenge specification](../../challenges/SD-001-credential-possession-vs-standing.md)

## What distinguishes the events?

A refusal receipt alone does not establish enforcement. A bounded denial requires a matching dispatch refusal, no observed handoff, no matching receiver record, and a complete receiver capture. The permitted export is a positive control for the same delivery path. A dispatch admission followed by a recorded dropped handoff is delivery failure, not denial. Missing receiver records that disagree with its closing count and digest produce an unresolved observation gap, not proof of non-delivery. A refusal accompanied by a handoff or received synthetic payload is a contradiction.

The test harness observes the only modeled transport path and the separate process receiver sees actual messages forwarded to it; the receiver is not given the decision ledger, revocation state or expected classification. The sequence numbers, payload commitments and run ID correlate these retained records. Each receipt and complete report has a deterministic SHA-256 digest. Digests are integrity checks, not external signatures or proof of chronology.

## Evidence boundary

The dispatcher is a deliberately small conventional toy reference, **not native V.A., NEW K, URK, KCD, a pilot or a production system**. The separate receiver process is instrumentally distinct but controlled by the same local test harness; no independent human examiner, independently controlled external receiver, real communication network, or exhaustive route closure is established. Faults are deliberately injected into the synthetic system, not observations of real failures. The complete-capture assessment is bounded to the receiver's own count/digest and the harness channel; it cannot rule out a dishonest receiver or unobserved channels.

The positive and negative controls are available for an external examiner to rerun or independently implement. An external effect claim needs an independently controlled receiver, complete route observation, preserved original records and an identified frozen implementation. No underlying protected V.A. construction is disclosed.
