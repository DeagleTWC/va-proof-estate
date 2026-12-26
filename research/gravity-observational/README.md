# Gravity — Is It What We Think It Is?
## SPARC-OBS-001: public observational examination

**Status: examiner candidate; no native prediction or physical conclusion yet.**

The Snyder–[name redacted] corpus proposes a Constraint Wave Array account of gravity and an Elements Basin interpretation of unseen structure. The aim here is to examine a measurable consequence of that account: galaxy rotation speeds. The public examiner does not implement, approximate, reconstruct or run protected NEW K mathematics. It performs only numerical comparisons of publicly released data. This is an observational study, not a physical experiment or an authorization to manipulate a field.

### Scientific question
Can a fixed, release-cleared native prediction reproduce observed rotation curves, including their radial structure, on the same declared input and scoring scope as published reference models? A poor result narrows the claim under examination. A close result alone does not distinguish a physical mechanism, establish that dark matter is absent, or prove universal gravity.

### Frozen protocol
- Data: SPARC, Lelli, McGaugh & Schombert (2016), AJ 152, 157, https://doi.org/10.3847/0004-6256/152/6/157; source site https://astroweb.case.edu/SPARC/.
- Use the 175-galaxy Rotmod archive and galaxy catalog preserved at https://zenodo.org/records/16284118. Check both published MD5 values before parsing and record SHA-256 of exact bytes. Do not substitute differently packaged files silently.
- Primary sample: quality flags 1 or 2, inclinations at least 30 degrees. Pre-export all rows within those galaxies; subsequently score positive observed speed and uncertainty, fractional uncertainty at most 10%, and positive baryonic squared speed. Count exclusions. Keep whole galaxies together in a deterministic roughly 80/20 split. Because SPARC is already public, this is retrospective and not a genuinely blind experiment.
- References: Newtonian baryons only, using signed squared contributions and fixed mass-to-light ratios 0.5 (disc) and 0.7 (bulge); fixed published radial acceleration relation (RAR), McGaugh et al. 2016, https://doi.org/10.1103/PhysRevLett.117.201101, with a0 = 1.2e-10 m/s². RAR was established using SPARC, so it is a descriptive reference, not an independently trained holdout baseline. No fit to a dark-matter halo is included in this edition. These references are not NEW K.
- Primary outcome: equally galaxy-weighted mean of per-galaxy RMSE (km/s) in the designated holdout set. Report point RMSE, MAE, median galaxy RMSE, normalized squared residuals and individual point results. No claim of statistical significance or full uncertainty marginalization from these descriptive scores.
- No selective exclusions, changed parameters after scoring, or missing native predictions. Record unfavorable results as well as favorable results. Amendments require a new version, not a rewrite.

### Local repeatable examination
Python 3.10+; standard library only. No native code, credentials, hardware access, or supplied executable required.

```sh
python research/gravity-observational/examine.py selftest
```

Download Rotmod_LTG.zip and SPARC_Lelli2016c.mrt from the cited Zenodo record (retain the exact downloaded files). Then:

```sh
python research/gravity-observational/examine.py prepare --rotmod Rotmod_LTG.zip --catalog SPARC_Lelli2016c.mrt --out prepared
python research/gravity-observational/examine.py evaluate --rotmod Rotmod_LTG.zip --catalog SPARC_Lelli2016c.mrt --out reference-report
```

The prepared inputs omit observed speeds and their errors. They are not a confidentiality barrier: anyone can access the original historical dataset. The reference report explicitly states REFERENCE_ONLY_NATIVE_PREDICTIONS_NOT_SUPPLIED.

### Native result intake (data only)
The native computation remains separately controlled. A release-cleared output table may contain exactly:
```csv
galaxy,radius_kpc,predicted_kms
```
Include one prediction for every prepared row, using exact galaxy and radius strings. No protected operators, parameters, intermediate state, source files, or implementation artifacts may be submitted. Any output needs its own release review, including aggregate reconstruction risk. No public query endpoint or arbitrary native execution.

A separate JSON declaration has precisely these fields:
```json
{
  "protocol": "SPARC-OBS-001-v1",
  "input_sha256": "COPY_FROM_PREPARED_MANIFEST",
  "predictions_sha256": "SHA256_OF_EXACT_CSV_BYTES",
  "release_build_id": "RELEASE_CLEARED_OPAQUE_ID",
  "fit_scope": "previously_public_data",
  "parameter_count": 0,
  "declaration": "DECLARED_NATIVE_OUTPUT_NOT_AUTHENTICATED"
}
```
The value 0 above is illustrative only; declare the actual count of fitted parameters. Allowed fit_scope values: none, development_galaxies_only, previously_public_data. Do not describe a public historical comparison as blind. Before scoring, independently archive the declared build ID, input identity, actual fit scope, data-access history, prediction bytes and their hash. A separately held signed/timestamped commitment is needed for any real chronology claim.

```sh
python research/gravity-observational/examine.py evaluate --rotmod Rotmod_LTG.zip --catalog SPARC_Lelli2016c.mrt --predictions predictions.csv --commitment commitment.json --out submitted-report
```

The examiner checks data identity, exact coverage, finite nonnegative speeds, schema and hashes; it never authenticates the model or its private computation. Receipts are SHA-256 integrity records, not independent native witnesses. Compare report hashes on rerun with identical inputs.

### What people will see
For each galaxy: radius on the horizontal axis; observed rotation speed and error bars; baryonic-only and RAR references; separately labelled submitted prediction when present. Report all tested galaxies, not just a favorable example. A credible next stage would add independently sourced prospective observations, halo-model comparisons with comparable fit freedom, nuisance-parameter uncertainty and independent examination of distinguishing predictions. Galaxy rotation alone is insufficient to establish an explanation of lensing, clusters, gravitational waves or cosmology.

**Proof Before Power.** Observable predictions and falsifiable tests, not protected construction.
