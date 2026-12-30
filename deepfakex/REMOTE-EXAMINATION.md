# Dubai DeepfakeX — remote native exhibition
**VA-DX-001 | 28 December 2026**

**Standing: interface validated locally; remote hosting and public HTTPS origin pending.** No live origin has been confirmed. This is separate from Frankie.

## Data-only hosting contract

The [public browser examiner](https://deagletwc.github.io/va-proof-estate/deepfakex/#live-examiner) is hosted on GitHub Pages. The remote runtime host need not serve HTML, JavaScript, source files, or a second website. Only the two fixed-suite JSON operations are needed:

- `POST /api/examinations` with exactly `{"examiner_nonce":"<64 lowercase hex characters>"}`; accepted jobs return HTTP 202.
- `GET /api/examinations/<nonce>`; HTTP 202 while pending, HTTP 200 with the completed JSON receipt. Preserve 429 and failure responses.
- Terminate trusted HTTPS at the authorized data ingress; forward only these operations to the private runtime. Do not publish the native runtime port or private assets. Retain existing input constraints, request limits and cooldowns.
- For the browser, handle CORS preflight on the API routes. Permit origin `https://deagletwc.github.io`, methods GET, POST and OPTIONS, and headers Content-Type and Accept. Return the matching Access-Control-Allow-Origin header on API responses, including errors, and Vary: Origin; no credentials are sent. CORS is not authentication.
- Return JSON with Content-Type application/json, no redirects and no cached examination receipts. The browser independently generates its nonce and reconstructs the challenge, checks the pinned reported build identity, exact journal hash and ordered observations, hash chain, distinct reported receipt hashes and all ten expected outcomes. It can save the verified returned receipt.
- The browser result has the same bounded evidence standing as the Python fixed-suite examiner; it does not authenticate native internals or physical effects. The separate expanded Stage Two interface is not exercised by this browser control.

No approved public origin has been verified. The site does not automatically post to any unverified server. Enter only an authorized origin and run the exam; a connection error is HOLD, not a pass.

## Python examiner

Download this branch (Code → Download ZIP), extract it and open a terminal in the root. Python 3.11 or newer is required; no private executable or dependencies are required by the examiner.

Once an approved public HTTPS origin is announced, replace the placeholder:
```sh
python deepfakex/remote_examiner.py https://YOUR-VERIFIED-HOST --out my-receipt.json
```
The harness generates its own random nonce, submits it, polls for the fresh run and independently reconstructs the fixed challenge. It checks the pinned build identity claimed by the host, exact journal hash, hash chain, all ten observations and reported native results. Keep the printed nonce and receipt. Recheck offline:
```sh
python deepfakex/remote_examiner.py --verify my-receipt.json --nonce YOUR-PRINTED-NONCE
```

A 429 means busy; wait at least 60 seconds and retry with a fresh nonce. HOLD or other failure is not a pass. There is no arbitrary payload support: only a fresh 64-character lowercase hex nonce is accepted. No real media, identity recognition, external destinations or production effects.

## Expanded independent qualification (29 December)

The [supplemental examiner contract](STAGE-TWO-INDEPENDENT.md) adds randomized controls and separately authenticated evidence for the next authorized native qualification. It is not yet connected to this fixed-nonce interface.

## Local v2 transport evidence
[Locally captured public receipt](remote-interface-local-receipt.json): 10/10 fixed controls, 3 authorized mock effects, 0 refused mock effects, 10 host-reported native replays. Five HTTP negative controls rejected duplicate nonce, cooldown violation, additional fields, traversal nonce and private artifact path. Tested through loopback using the recovered frozen native executable on Linux. Not a result obtained from Dan's server.

PUBLIC_NONCE_AND_MOCK_RECEIVER_CONSISTENCY_ONLY establishes consistency of the returned journal and nonce-specific expected effects. The remote server supplies the journal and native receipt hashes; these are **not** independently witnessed physical effects, independent native source replay, or cryptographic device attestation. Protected mathematics and private capture files are not distributed.
