# VA-DX-001 — independent Stage Two qualification
**29 December 2026 | Proof Before Competition**

The completed local native examination is preserved unchanged. This supplemental examination raises the evidence standard for the next live qualification. It is not a replacement custody engine, nor a report of additional native execution.

## Examiner-controlled expanded challenge

The public tool generates 13 synthetic cases using independently generated identifiers and randomized group ordering, retaining causal ordering within replay/recovery groups. Four are eligible positive controls and nine are refusal controls under the specified test contract. The examiner retains the expected results privately; the runtime receives only the challenge.

The original fixed-suite controls remain, with additional same-request replay across a different route and a different session, and a new authorized request after replay. The benchmark establishes expected effects only for these defined fictional identity cases. The request ID is the protected operation identity across both permitted mock routes and sessions; a new session must not renew a consumed request. Changed standing is explicitly represented, and fresh authorization requires a new request. A native operator must map these semantics to the actual seam and record any unsupported mapping as HOLD.

## Before execution

1. Freeze the native artifact and seam mapping; independently retain its digest, time anchor and declared complete route list.
2. The examiner issues the challenge, retains the oracle privately and supplies only challenge.json to the operator. No actual personal data, real media, payments or real effects.
3. Arrange two separately administered Ed25519 signing keys: one for the native runtime receipt collector, one for the destination observer. Independently obtain and pin the public keys before execution, not from the returned report. Keep signing keys off the public repository. The observer must observe both routes at the destination, not rely on a reported native decision.
4. Execute only in an authorized isolated environment. Preserve actual original receipt and destination witness bytes, timings, evidence of their provenance, distinct signing custody and the native mapping; publish only approved safe records. Record missing observations as unknown. Do not substitute generated fixtures for native outputs.
5. Each case signs a normalized runtime payload and a separate observer payload. Both carry challenge_sha256, build_sha256, case_id, request_sha256 and sequence (zero-based challenge order). Each includes original_sha256 of its separately retained original bytes. Runtime adds disposition (BIND/NO_BIND) and route. Observer adds before and after global mock-destination counters for primary and secondary and formed_targets. Both counters start at zero and remain cumulative across sessions. Each case entry has case_id, runtime, observer, runtime_signature and observer_signature; signatures are base64 Ed25519 over canonical sorted compact UTF-8 JSON plus LF. Top-level records: schema, challenge_sha256, cases. The verifier checks the signed digest references, not the original bytes themselves; the examiner must compare those separately.
6. Repeat on a new examiner challenge and reconcile every discrepancy before reporting the new native results. A verified HTTPS origin and bounded remote examination must be established separately.

## Run locally

Python 3.11+ and OpenSSL with Ed25519 support:

```sh
python deepfakex/stage2_examiner.py issue --build FROZEN_BUILD_SHA256 --out my-challenge
python deepfakex/stage2_examiner.py verify --challenge my-challenge/challenge.json \
  --oracle my-challenge/oracle-private.json --records signed-records.json \
  --runtime-key trusted-runtime.pub --observer-key trusted-observer.pub
python -m unittest discover -s deepfakex -p test_stage2_examiner.py -v
```

See [verifier source](stage2_examiner.py), [fabricated test fixtures](test_stage2_examiner.py) and [local test transcript](stage2-verifier-test-output.txt).

**Standing:** 12/12 supplemental verifier tests passed using fabricated signed test fixtures. New native execution, real independent observer/key custody, remote deployment, native receipt authentication and physical/production qualification remain pending for this expanded contract. The existing fixed-suite remote endpoint accepts only a nonce and has not been modified to accept this challenge. This suite is an offline examiner preparation and authorized integration target.

A passing status is SIGNED_BOUNDED_RECORD_CONSISTENCY_ONLY. It establishes consistency relative to the retained challenge, private oracle and independently provisioned public keys, not device attestation, authenticity of the claimed native artifact or proof that the destination actually produced the signed record. Those obligations must be established independently. A missing record yields HOLD; contradictions yield FAIL.

Open evidence. Protected construction. Proof Before Competition.
