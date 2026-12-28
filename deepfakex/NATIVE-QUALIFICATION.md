# VA-DX-001 — Native source qualification
**28 December 2026 | Proof Before Competition**

## Examination standing

| Evidence surface | Result | Scope |
|---|---:|---|
| Preserved corrected NEW K v0.6 archive | PASS | Exact downloaded bytes pinned to SHA-256 |
| Original native suite, three fresh extractions | 213/213 | 71 distinct tests, 3 runs; finite mathematical carrier |
| Original source tree after each run | 3/3 unchanged | Exact path/content digest, not timestamps |
| Modified archive | REFUSED | Actual single-byte mutation rejected before extraction |
| Public challenge verifier | 11/11 | Normalized record checking |
| Separate receiver observer | 10/10 | Mock-sink records and negative controls |
| Actual loopback transport handoff | 6/6 | Test stimulus only; duplicate, wrong route, wrong target, missing carrier and wrong artifact |
| Qualification instrument controls | 6/6 | Wrong artifact, changed bytes, path escape, source mutation, false-pass and short-suite |
| Native identity-to-consequence examination | **HOLD (0/10)** | No authenticated domain seam in this recovered archive |
| Production / independent external witnessing | NOT ESTABLISHED | No live infrastructure or production effect |

246 successful test executions in the recorded run (213 native repeated executions + 33 instrument tests). These are not 246 different operational scenarios. The tampered-archive control is separate.

## Original source and scope

The private source archive is `VERITA_NATIVE_NEW_K_ONLY_v0_6_NETWORK_GEN_EXECUTABLE_VERIFIED.zip` (115,130 bytes), with exact SHA-256:

`0f5501db9404c07e022ef1917a5a888c48b80cf612cf77b3cf1990771193a7a1`

The recovered archive implements a finite exact mathematical carrier and source-derived child generation. Its documented boundaries do not establish authenticated digital identity standing or authority-to-effect mapping. We have neither substituted a conventional decision engine nor assigned identity semantics to the mathematical carrier without native derivation. Proprietary source and mathematical content remain private.

[Machine-readable examination record and exact test transcripts](native-qualification-evidence.json) include per-run source-tree identity, elapsed wall-clock time, recorded status and SHA-256. The three native run times were approximately 1.84, 1.72 and 1.60 seconds, measured for the complete suite on the recorded environment, **not** native formation latency or throughput.

## Reproduction

Public instrumentation can run without access to the native archive:

```sh
python deepfakex/test_benchmark.py
python deepfakex/test_observer.py
python deepfakex/test_handoff.py
python deepfakex/test_native_qualification.py
```

For an examiner already authorized to possess the original private archive, use a dedicated disposable environment with no production credentials or external network access. This runner does not itself provide an OS-level sandbox.

```sh
python deepfakex/native_qualification.py \
  --archive /private/path/to/VERITA_NATIVE_NEW_K_ONLY_v0_6_NETWORK_GEN_EXECUTABLE_VERIFIED.zip \
  --out local-native-qualification
```

The runner verifies the exact byte identity before extraction, rejects unsafe archive paths, creates three fresh extracted copies, checks source tree identity before and after each suite, records original test transcripts in the requested private directory and writes a canonical SHA-256-bound report. It returns nonzero while identity qualification is HOLD. No credentials, protected source or physical effects are needed. An externally repeated test is required before describing the results as independently reproduced by a third party.

## Remaining formation boundary

To advance the existing [carrier handoff](CARRIER-HANDOFF.md), an authenticated native identity child or documented derivation must establish the meaning of identity evidence, current lawful standing, authorized target, revocation, new formation and replay across routes. Preserve candidate formation and receiving-system evidence as distinct observations. The challenge generator, separate mock receiver, transport and evidence verifier are already available; no expected outcome is to enter the operator's decision process.

Only then can the ten frozen digital identity examination cases run against that child. Absent this connection, absence of a measured effect is not demonstrated non-formation. A valid archive qualification is not a deployed DeepfakeX result.

**Proof Before Power. Evidence Before Conclusion.**
