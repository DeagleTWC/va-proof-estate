# RSIF native live examination — bounded deployment

This is a synthetic-only authenticated bridge between the GitHub Pages \`rsif/live.html\` interface and the existing RSIF v2.9.0 command-line application. It does not replace or modify RSIF, Nginx, operating-system ports, or the Frankie deployment.

## Preconditions
- Existing RSIF source must be at \`/opt/va-medical/RSIF_v2_9_0_EXTERNAL_APPROVAL_CAMPAIGN_OPERATIONS/app/src/rsif/cli.py\`.
- Existing Python is \`/opt/va-medical/venv/bin/python\`.
- An authentic \`sample.png\` with SHA-256 \`6007542b1ea0bb2cc7cf04bb51232f4447b837049e7397a091397b97a442b4e1\` must be located under \`/opt/va-medical\` or supplied using \`--fixture\`.
- A separately controlled HTTPS tunnel must carry requests to 127.0.0.1:8765. Never use the HTTP IP directly from GitHub Pages.
- The tunnel is *not* a production security boundary. The bearer token is private and temporary. Use only the bounded synthetic fixture.

## Start on the DigitalOcean RSIF server
\`\`\`sh
curl -fsSL https://raw.githubusercontent.com/DeagleTWC/va-proof-estate/main/rsif/rsif_live_bridge.py -o /tmp/rsif_live_bridge.py
/opt/va-medical/venv/bin/python /tmp/rsif_live_bridge.py
\`\`\`
The bridge verifies the fixture SHA-256 before listening, binds exclusively to localhost, and prints a one-session bearer token. It runs \`rsif.cli.main()\` through the existing venv with \`PYTHONPATH\` pointing to its existing source.

## HTTPS tunnel
A preinstalled \`cloudflared\` can provide an *ephemeral, non-production* outbound tunnel without opening incoming ports or changing Nginx:
\`\`\`sh
cloudflared tunnel --url http://127.0.0.1:8765
\`\`\`
Record the printed \`https://...trycloudflare.com\` origin and the separately printed token. If cloudflared is absent, do not assume an HTTPS tunnel exists. Use an approved HTTPS method instead. Do not publish the token.

## Examination
Open https://deagletwc.github.io/va-proof-estate/rsif/live.html, enter the HTTPS tunnel origin and temporary token, test connection, then run the approved fixture. Each request generates a new native output directory, native execution, and receipt. The user interface does not itself make a deployment-passed claim; replay is still required.

## Evidence status and limits
- The old published synthetic baseline is evidence of an earlier bounded run, not evidence that this bridge works.
- This bridge is not validated on the target server until the operator completes the real end-to-end test.
- The frontend can return the native receipt plus the SHA-256 of its exact on-disk JSON bytes. For independent verification, compare that hash against the output file on the server, then rerun native audits/replay according to the RSIF version actually installed.
- No patient data. No external diagnostics. No claims of universal, clinical, or independent certification.
