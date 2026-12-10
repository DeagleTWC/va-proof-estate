# Public publication maintenance

The public evidence estate is maintained without modifying protected mathematics,
historical releases, original proofs or archived receipts.

## Publication transaction

- Update navigation, new carriers and their release manifests in the same commit.
- When changing index.html, compute its SHA-256 from the exact proposed bytes and
  update currentSiteIndexSHA256 in proof-estate-manifest.json in that commit.
  Do not change mainFileSHA256 or sealed release history to clear a mutable-site failure.
- Bind each new hash-addressed manifest entry to its actual Git blob.
- Run the applicable original verifier and compare the fresh receipt byte for byte
  with the archived receipt. Do not overwrite an archived receipt to make replay pass.
- Run python scripts/verify_recent_publications.py for the December 10 publications.
  Python 3.12 and Node.js 24 are the CI reference environments.
- Check GitHub Actions results for the exact candidate commit before declaring
  successful integrity verification. Deployment success alone is not enough.

The recent-publication workflow checks the homepage, flagship article, six Record
023 supplements, SCB-K1 and Record 026, with missing and altered carrier controls.
SCB-K1 has an existing SHA-256-bound public verifier and receipt plus a file inventory;
the remaining selected research manifests bind their listed Git blobs.
Future records should be added to coverage deliberately, using their own source
manifest and reproducibility contract.

2026-12-10 maintenance: repaired the stale mutable homepage checksum identified in
GitHub Actions job 149515683750; preserved the original frozen release digest.
No evidence-standing changes, no protected construction changes.
