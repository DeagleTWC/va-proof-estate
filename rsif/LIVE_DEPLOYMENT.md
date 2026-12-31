# RSIF examination: GitHub-to-native V.A. handoff

## Architecture

GitHub Pages hosts the black-and-gold HTML and reads a public, bounded receipt from a GitHub Issue. The existing V.A. DigitalOcean host executes RSIF from its installed native source and returns the result to GitHub. The operator can perform the handoff without enabling any additional public runtime ingress.

## Current bounded evidence

- Authorized fixed synthetic request: [RSIF-LIVE-001 / issue #99](https://github.com/DeagleTWC/va-proof-estate/issues/99).
- The December 31, 2026 operator-reported native run completed with exit code 0 and published receipt, standing-record, and witness-manifest SHA-256 digests.
- Public machine-readable result: a comment on issue #99 prefixed `RSIF_RESULT_V1`.
- The [examination interface](live.html) retrieves the public GitHub issue comments and displays the result. No secret is present in HTML.
- Qualification remains `SERVER_REPORTED_NATIVE_EXECUTION_NOT_INDEPENDENTLY_REPRODUCED`; independent replay remains open; recorded native standing was not extracted (null).

## Operator-side single-examination execution (controlled, synthetic-only)

Run this on the existing V.A. host; do not use the Frankie host:

```sh
curl -fsSL https://raw.githubusercontent.com/DeagleTWC/va-proof-estate/main/rsif/rsif_github_worker.py -o /tmp/rsif_github_worker.py
/opt/va-medical/venv/bin/python /tmp/rsif_github_worker.py
```

The script validates the authorized issue, checks for an existing result to avoid duplicate execution, locates the verified fixture, calls existing `rsif.cli.main` through the existing environment, and posts a public-safe result to issue #99 if the server already has a GitHub credential with issue-comment write access. Without such server access it prints the public-safe result for manual handoff. Never paste private access tokens.

**Important:** This worker processes issue #99 once. It is not a continuous public execution queue, and the web page cannot start new examinations autonomously. A new authorized request and bounded worker procedure are needed for subsequent runs. Publishing a result does not independently reproduce it.

## Visitor examination

1. Open https://deagletwc.github.io/va-proof-estate/rsif/live.html.
2. Read the synthetic fixture, standing limits and original evidence.
3. Under *Native examination on the V.A. runtime*, select *Read latest GitHub receipt* to inspect the returned server-reported result.
4. Verify the run ID and the SHA-256 of `receipt.json` against the original bytes on the V.A. host; then repeat native audit/replay before claiming independent reproduction.

No patient data or clinical diagnostic claims. Preserve proprietary mathematics and private native files. The source bridge is a local execution utility, not an independently accessible public API.

## Outstanding completion criteria

- Outside-browser observation that the public page displays issue #99's authentic result.
- Verify published receipt hash against native artifact bytes.
- Independently replay and record the resulting standing. No automatic promotion.
