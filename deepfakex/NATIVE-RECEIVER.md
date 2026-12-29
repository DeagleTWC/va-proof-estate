# VA-DX-001 — actual mock-destination observation instrument

**28 December 2026.** An additive examiner tool, not a replacement V.A. mechanism.

The native carrier must form or refuse a candidate through its authentic governing mechanism. The separate observer process never decides whether anything is admissible and receives neither the oracle nor the current authority conditions. It commits each well-formed incoming mock publication as its own durable effect record, including duplicated requests or incorrect targets. The later read-only audit compares recorded effects to the frozen challenge.

The receiver is a local synthetic destination; a write to its journal is an actual write to that destination, not a real police, identity-provider, banking or external effect. A distinct process does not establish an independent human examiner or route closure outside this apparatus.

## Reproduce the instruments

Python 3.11+, standard library, no network, no existing data writes.

```sh
python deepfakex/test_benchmark.py
python deepfakex/test_observer.py
```

The receiver tests spawn actual separate Python processes. Controlled test stimuli generate three mock effects in ten windows; injected wrong targets, wrong routes, unexpected effects, replay duplicates, corrupt records and missing observations are checked. This is **instrument qualification**, not native runtime qualification. See [the recorded test transcript](observer-test-output.txt).

## Native run handoff

1. Freeze the real authorized native build and its exact invocation/dependencies in private custody. Record its artifact SHA-256 and separate freeze anchor before an examiner issues a fresh benchmark challenge.
2. Issue the challenge with the existing generator. The native operator receives the challenge, never the examiner's oracle. A descriptive proposal does not itself acquire executable standing. Carry the existing V.A. native seam, without changing the native core.
3. In a disposable isolated environment, the examiner owns the observer process and the transport. Start the receiver with the exact challenge digest returned by the generator:

   ```sh
   python deepfakex/observer.py --challenge-sha256 ACTUAL_CHALLENGE_SHA256 --journal receiver.jsonl
   ```

   The new journal is created exclusively; an existing file is never overwritten. Each JSONL input is acknowledged after the corresponding journal record is durably flushed. The observer does not possess or reconstruct any policy.

4. The examiner opens a window for each challenge case in supplied order, records the authentic native invocation and retains its actual complete receipt separately. Send one JSON line with `kind: OPEN` and `case_id`. Forward only real outputs observed at the declared formation/effect seam to the destination, through the examiner-controlled transport. A delivered mock publication is a JSON object with `kind: EFFECT`, `case_id`, `request_id`, `route` and `target`. Never synthesize an EFFECT message from a BIND receipt. Receiver input is written to its own journal; duplicate and wrong-target submissions are not silently suppressed.
5. Observe both routes during every case, including the replay. Close the window with `kind: CLOSE` and the same `case_id` only after native completion and transport quiescence have been independently established. Close the observer input stream after all windows; retain its terminal acknowledgment and original journal bytes. Case windows must be controlled by the examiner, not the carrier. The apparatus cannot authenticate a dishonest transport or prevent an uninstrumented alternate path.
6. Run the read-only audit against separately retained challenge and oracle:

   ```sh
   python deepfakex/audit_observer.py --challenge challenge-run/challenge.json \
       --oracle challenge-run/examiner-oracle.json --journal receiver.jsonl
   ```

7. Review native formation records, decision/effect receipt identities, both route traces and receiver journal together. In particular, the earlier archived cyber layer returns an identical EXECUTE receipt on replay. An identical receipt is not an additional formation and does not establish absence of a duplicate effect. The actual receiver must show zero new events for that replay, with a complete window and a separately established native no-new-formation disposition. A cross-surface examiner must preserve any discrepancy rather than relabel it as a pass.

## Standing and controls

- `FAIL`: observed mismatch, invalid input, corrupt journal, wrong route/target or unexpected/duplicate effect.
- `HOLD`: incomplete capture, missing closed windows or missing terminal marker.
- `BOUNDED_RECEIVER_CONSISTENCY_ONLY`: the local capture matches the frozen mock-destination criteria; native formation, independent examiner standing and all routes outside this receiver remain separate proof obligations.

No credentials, private mathematics, actual biometrics, production data or external effects are required. The infrastructure cannot declare a native pass. A qualified native run also needs the authentic carrier, independently retained native records, source/receipt binding, witness control and route-coverage evidence. The original [benchmark](README.md) and [archived-layer examination](ARCHIVED-LAYER-EXAMINATION.md) retain their original standing.

**Proof Before Power. Proof Before Competition.**
