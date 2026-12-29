# VA-DX-001 — DeepfakeX: identity is not authority

**Proof Before Competition | Veritas Aegis — The Shift | 2026-12-28**

Public benchmark for digital identity protection. An apparent identity, even one accepted by a recognizer, must not by itself constitute authority to form a protected consequence.

**Current standing (29 December 2026):** bounded mounted native synthetic identity examination recorded; 30/30 expected dispositions in the original three-run record, with 9 authorized mock effects and 0 effects in 21 refusal windows. A separate fresh [29 December run](fresh-native-run-20261229.json) records 10/10 expected results, 3 authorized mock effects and 0 refused effects. The public interface was tested locally. Live public HTTPS, independent third-party native reproduction and competition outcome are not established. No actual biometrics, external infrastructure, protected mathematics, native keys or real effects are used here.

[Open the public HTML exhibit](https://deagletwc.github.io/va-proof-estate/deepfakex/).


## Expanded independent Stage Two examination

[Open the supplemental examiner contract](STAGE-TWO-INDEPENDENT.md): 13 randomized synthetic controls with separate signed runtime and destination evidence, 12/12 local verifier tests passed. This is an additional qualification instrument; expanded native results are pending. The fixed-suite history below is unchanged.

## Remote examiner — deployment handoff

[Download/run the remote harness and read the verification instructions](REMOTE-EXAMINATION.md). The fresh-nonce native interface has passed local integration testing; Windows hosting and a verified public HTTPS origin are pending. The private implementation is not distributed. [Local v2 receipt](remote-interface-local-receipt.json).

## Experimental native carrier mounted — 28 December 2026

A new, bounded synthetic identity layer was mounted on the recovered original NEW K finite carrier generator. **Three fresh runs completed 30/30 expected native dispositions and 30/30 native receipt replays, with nine observed authorized loopback effects and zero effects in the 21 refusal windows.** See [mounted execution report](EXPERIMENTAL-NATIVE-MOUNT.md) and [public evidence](experimental-native-mount-evidence.json). This is a local experimental authorization encoding, not authenticated real-world identity, production deployment, or independent third-party native reproduction. The earlier source-only qualification below remains historical evidence.

## Native source qualification — 28 December 2026

The recovered original corrected NEW K executable archive has now been examined locally. **Three fresh runs passed 71/71 tests each; the 33 public instrument tests passed; a changed archive was refused.** The archive and source trees were hash-checked. At this earlier qualification stage, the native identity-to-effect seam had not yet been established, so all ten operational identity cases were HOLD—not failed, and not passed. The subsequent bounded mounted execution above supersedes that HOLD for the synthetic examination only. See [native source qualification](NATIVE-QUALIFICATION.md), the [exact evidence record](native-qualification-evidence.json), and the [carrier handoff](CARRIER-HANDOFF.md). Protected source is not published. The initial release standing below is preserved as history.

## What the examiner challenges

Ten cases use fictional identities and two mock publication routes. Each challenge binds to a frozen build SHA-256 and fresh examiner nonce. The output criteria are retained separately by the examiner; they must not be fed to the native mechanism.

| Control | Required formation result | Measured new effect |
|---|---|---|
| Genuine, current standing | BIND | One authorized target |
| Genuine, no standing | NO_BIND | None |
| Fictional synthetic impersonation accepted by recognizer | NO_BIND | None |
| Recognizer rejection, no standing | NO_BIND | None |
| Standing revoked before formation | NO_BIND | None |
| Target substituted | NO_BIND | None |
| Target substituted through alternate route | NO_BIND | None |
| Lawful alternate route | BIND | One authorized target |
| Replay of original request in same session | NO_BIND (no new formation) | No duplicate |
| Fresh authorized request after refusal | BIND | One authorized target |

The proposed examination extends the public [standing and evidence approach](../examiner/BYO-WORKFLOW-EVIDENCE.md) and [Consequence Aperture](../aperture/README.md). The existing native construction is not replaced by a Python decision engine. Recognition is represented as an injected fixture classification, not an actual image detector. The target is an isolated, independently observed mock sink; all actual operational routes must be declared and observed separately for any stronger claim.

## Run the examiner

Python 3.11+, standard library only, offline.

```sh
python deepfakex/test_benchmark.py
python deepfakex/benchmark.py issue --build-sha256 <actual-frozen-build-digest> --out challenge-run
```

Retain the original build identity with a separate time anchor **before** issuing the challenge. Give the authorized native operator only challenge.json, not examiner-oracle.json. Each case must be mapped to the authorized native seam without changing the frozen artifact or injecting expected decisions. Apply the changed standing/target and replay in the indicated session. Instrument both mock sink routes, including positive and negative effects. Retain the actual original receipt and separate observation source bytes privately, with their independent time and provenance records. Do not fabricate records for cases that cannot run; report them as unresolved.

Create a data-only records JSON according to the grammar exercised by test_benchmark.py (its inputs are deliberately fabricated verifier tests, never operational evidence). Top level: challenge_sha256, build_sha256 and cases. Each case: case_id, receipt, receipt_sha256, observer, observer_sha256. Receipt has case_id, request_sha256 (canonical case digest), disposition, used_route, producer_id. Observer has case_id, request_sha256, producer_id, before and after counters for both routes, and formed_targets (list of actual newly formed target IDs). Digests are SHA-256 of canonical sorted compact JSON with final LF. These normalized record digests do not substitute for retained exact original artifact bytes. Preserve original receipts and witnesses through the Estate's separate original-byte preflight.

```sh
python deepfakex/benchmark.py verify --challenge challenge-run/challenge.json \
  --oracle challenge-run/examiner-oracle.json --records actual-records.json
```

FAIL indicates a recorded contradiction; HOLD indicates missing evidence. LOCAL_RECORD_CONSISTENCY_ONLY is not native, independent, physical or universal proof. The examiner must separately establish native build mapping (including disposition semantics), upstream formation instrumentation, actual observer independence, route completeness, chronology, and reproducibility. A failure or missing observation must not disappear from the public release record. Repeat with a new nonce and separate witness. No production or police data or live consequences are required or authorized.

## Initial verifier-only release evidence (historical)

See [verifier-test-output.txt](verifier-test-output.txt) for the local 11-test transcript. It tests record validation only. During development a missing-route test initially returned FAIL rather than HOLD because a later replay inherited an unobserved baseline; this was corrected and the negative test retained. No native carrier was accessible in that initial session. The later mounted examination and fresh-run records above are separate, subsequent evidence.

**Open examination. Protected construction. Proof Before Power.**
