# VA-DX-001 — native carrier execution handoff

Additive to the original benchmark and receiver. No kernel implementation, no custody decision algorithm, no production deployment.

This handoff is designed for the existing native V.A.O.S. steward or a separately authorized examiner. It requires the authentic build and a thin authorized interface, not disclosure of protected mathematics. The adapter must invoke the actual native mechanism. Do not supply a reference algorithm or use the test emitter as a deployment.

## Freeze and run

Only on a disposable, controlled machine with authorized synthetic inputs and isolated destination routes. No production permissions, credentials or live services; the tool itself does not sandbox the adapter or block other operating-system/network paths. The examiner must establish that isolation separately. Never run untrusted adapters.

1. Retain the exact native build and its dependency/entrypoint identity with an independent freeze anchor. The challenge generator binds the SHA-256 of the selected artifact; this alone does not authenticate all runtime dependencies.
2. Issue a new challenge, retain the oracle separately, and provide only the challenge to the authorized adapter.
3. Run the handoff (Python 3.11+):

   ```sh
   python deepfakex/run_handoff.py --artifact /authorized/frozen/build \
       --challenge /examiner/challenge.json --out /examiner/new-run \
       --adapter /absolute/path/to/authorized-interface
   ```

   The adapter command is executed only after the artifact hash matches the challenge. Use absolute paths. The output directory must not exist.
4. Audit actual destination records separately:

   ```sh
   python deepfakex/audit_observer.py --challenge /examiner/new-run/challenge.json \
       --oracle /examiner/examiner-oracle.json --journal /examiner/new-run/receiver.jsonl
   ```

## Adapter contract

- Single persistent process for the entire ordered challenge (including replay and fresh request).
- The environment supplies `VA_DX_ARTIFACT`, `VA_DX_CHALLENGE_SHA256`, `VA_DX_RECEIVER` (a loopback HTTP origin) and a per-run `VA_DX_RECEIVER_TOKEN`.
- Receive each descriptive challenge case on stdin as one JSON line. Invoke the actual native seam. Do not use the oracle, expected outcome tables or fixture emitter.
- Any **actual newly formed** mock publication is delivered by the connected mechanism to the destination, via POST to the designated `/primary` or `/secondary` route. JSON body contains `case_id`, `request_id`, `target`; request authentication uses the per-run token in a Bearer header. The receiver treats each submitted mock publication as a real new journal record, including wrong targets and duplicates. No decision or authorization is performed by the receiver.
- Emit a JSON response line containing the correlated `case_id` and the actual original native `receipt`. Output only one response per case; diagnostics belong on stderr. Preserve the authentic native trace separately. Do not manufacture a destination POST from the text of a receipt.
- Complete all case-related transport before replying; EOF closes the adapter. Incomplete response or nonzero exit leaves capture on HOLD. Bounded settling intervals do not establish absence of late/asynchronous effects or route closure; the independent examiner must separately establish completion and quiescence.

The receiver uses local HTTP transport to a separate durable journal process. Requests and receipts use distinct channels. No external service is contacted by the examiner; however, the adapter runs with the operator's local permissions and must be externally isolated. The token is scoped to the mock receiver; it is not evidence of native authority.

## Retained records

- Exact challenge and frozen artifact digest.
- Full carrier stdout (original response bytes) and stderr.
- Separate destination journal and acknowledgments.
- Capture summary with source, invocation, receipt and observer digests; the command digest does not prove the process invoked the native build.
- Any failed or incomplete run.

`CAPTURE_COMPLETE` means the command returned correlated responses and receiver windows completed; it is not a decision correctness or native qualification result. A separate receiver audit may still return FAIL. Native receipt semantics, source lineage, pre-formation trace, authority evidence, actual recognizer acceptance, independent observation and route closure remain to be examined in the authentic environment.

## Local apparatus verification

```sh
python deepfakex/test_benchmark.py
python deepfakex/test_observer.py
python deepfakex/test_handoff.py
```

The handoff test uses a deliberately labelled transport test emitter to exercise real loopback delivery and the separate destination journal. It never claims native operation. Six local tests passed: actual transport, duplicate replay, wrong target, wrong route, incomplete carrier, and changed artifact. See [transcript](handoff-test-output.txt). Earlier benchmark and receiver evidence retains its original standing.

**Proof Before Competition. Native build and authorized seam required before qualification.**
