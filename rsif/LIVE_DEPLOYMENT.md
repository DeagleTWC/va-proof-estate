# RSIF repeatable native examination — GitHub ↔ V.A.

## Identity and boundaries

- **Public HTML**: https://deagletwc.github.io/va-proof-estate/rsif/live.html
- **Native execution**: existing V.A. DigitalOcean droplet, existing RSIF v2.9.0 source, fixed synthetic fixture.
- **Public request/receipt registry**: GitHub issues in `DeagleTWC/va-proof-estate`. Issue #99 and its V1 receipt remain frozen historical evidence.
- **New requests**: `RSIF_REQUEST_V2` with fixed `fixture_id=RSIF-SYNTHETIC-001` and a unique 64-character lowercase hex nonce. Each distinct GitHub issue is one examination.
- **Native execution**: `rsif_github_queue_v2.py` scans for new requests, executes the existing native `rsif.cli.main()`, stores execution custody in a persistent SQLite register, and posts `RSIF_RESULT_V2` to the matching issue.
- **Displayed receipt**: the public HTML retrieves issue comments from GitHub and checks issue ID, nonce, author, fixture digest and receipt format before displaying.
- **No new public runtime entrance** is required: only outbound HTTPS from the V.A. host to GitHub. No extra hosting service.

## Bounded public operation

The worker accepts ONLY the hardcoded synthetic fixture, no arbitrary uploads, commands, user-provided file paths or patient data. For cost and load protection it accepts at most 8 new runs per rolling 24 hours, 2 per GitHub author per 24 hours, and a minimum interval of 120 seconds between runs. Native execution has a 240-second subprocess limit. These are operator-configurable resource caps, not scientific proof limits.

Run state is recorded before native execution. On interruption, the worker marks or retains an unresolved/unknown state; it does not automatically rerun an uncertain attempt. Each issue has at most one native attempt; new issues request new examinations. Receipt publication may be retried from locally recorded public-safe results without repeating native execution. The public site never stores write credentials.

## Install and start on the existing V.A. host

The previously installed bridge script `/tmp/rsif_live_bridge.py` supplies the existing native execution helper, but its local HTTP listener is not needed for the GitHub queue.

```sh
curl -fsSL https://raw.githubusercontent.com/DeagleTWC/va-proof-estate/main/rsif/rsif_github_queue_v2.py -o /tmp/rsif_github_queue_v2.py
/opt/va-medical/venv/bin/python -m py_compile /tmp/rsif_github_queue_v2.py
/opt/va-medical/venv/bin/python /tmp/rsif_github_queue_v2.py --once
```

**No GitHub credentials are required on V.A. to execute examinations.** The queue reads public requests. Without write authorization, it prints a bounded `RSIF_RESULT_V2` result for handoff by the operator or connected GitHub account; the HTML will display it after that result is published to the matching issue. Optional existing write authorization allows automatic posting, but is not required for native RSIF execution. Never paste private credentials.

After a successful one-poll test, run the same Python command without `--once` in a terminal/session intended to stay active. Continuous operation or restart-on-reboot requires an operator-managed persistent service and verification; this file does not claim the worker is running permanently.

## Examiner procedure

1. Open the live RSIF page and click *Create fresh examination request*.
2. Sign into GitHub if necessary; submit the prefilled new issue unchanged.
3. Return to the RSIF page; choose *Refresh examination register*, select that issue, then *Inspect selected receipt*.
4. If the worker is operating, native execution proceeds without GitHub credentials. With no server-side write authorization, the result appears in the console for a public-safe handoff to the matching issue; then the public HTML can display it. The worker may defer requests under resource caps.
5. Audit original native artifact bytes and independently repeat the examination before any promotion to independently reproduced standing.

## Evidence classification

- Issue #99 records an earlier operator-reported completed native synthetic run and three SHA-256 digests.
- New V2 requests and receipt returns are separate examinations and must never inherit #99's result.
- `SERVER_REPORTED_NATIVE_EXECUTION_NOT_INDEPENDENTLY_REPRODUCED` is the maximum standing of a bare V2 server receipt.
- Independent replay, physical observations, clinical qualification and unrestricted real-world deployment are **not established** by this interface.

## Outstanding operator verification

- Use existing ChatGPT-connected GitHub account or operator GitHub session to post manually returned public-safe results; do not create a server credential.
- Start the repeatable worker and process a NEW V2 request (test request: issue #101).
- Observe a fresh result comment and its corresponding display in the public site.
- Verify native receipt SHA-256 against original bytes and perform independent replay.
