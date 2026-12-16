# V.A. / ReflexSigma Fusion — Public Engineering Evidence Record

**Record date:** 17 November 2026  
**Public integration:** 16 December 2026  
**Evidence class:** source-custodied bounded software engineering qualification  
**Protected source:** retained privately; not mirrored here.

## Public disposition

The preserved V.A. / ReflexSigma Fusion lineage reached a reproducible bounded software-engineering qualification checkpoint:

| Evidence | Result |
|---|---:|
| RC4 seven-suite tests | 208 PASS |
| RC5 forensic regressions | 30 PASS |
| RC6 fault-source regressions | 36 PASS |
| **Total bounded software tests** | **274 / 274 PASS** |
| Signed source-backed URK reference & receipt replay | **PASS** |
| RC6 source SHA-256 manifest | **389 / 389 verified** |
| Original Fusion v8 source members | **126 / 126 verified** |
| Named RC6 fault fixtures | **4 / 4 PASS** |
| Original v8 accepted requirements | **4 PASS / 5 FAIL** |
| Original v8 stricter fault audit | **3 PASS / 6 FAIL** |

## Source-level correction

RC6 records two defects in the historical examination apparatus rather than rewriting the historical outcome:

1. `pf_trip` used a below-limit synthetic input, so it was not a meaningful PF-trip test.
2. `sensor_bias` lacked an independent observation capable of detecting the bias.

RC6 adds source-attributed read-only synthetic fault injection, explicit comparison observations and fail-closed treatment of missing or malformed comparison data. Both new scenarios independently record their named channels and `no_bind=True`. The original quench calculation is reproduced from the SHA-256-pinned source archive. Original records remain unchanged.

## Historical Fusion v8 failures preserved

- Fusion gain estimate requirement
- PF matching requirement
- Controller-tracking tolerance requirement
- Power-budget requirement
- Dose-proxy requirement

These outcomes are not relabeled PASS.

## Version custody

- Integrated ReflexSigma archive: `a347486844fc1e987505f1a993c83e43bf9265dac9c1ad323bcbe316cbd071c0`
- Fusion v8 archive: `40aac2bd2019ed17867c1c9b09c8df98fe861af41886b33c38af52bf905c05f0`
- RC5 original: `6b2cd7a0de7c30af0beb0ea24961754f9a0798dbdfe190d744d45322b2a48f7e`
- RC6 verified private ZIP: `9c3c9e70cb422560c4ce62729a69df3fa960e0be9a9293fa0f08d4f14fd41faf`

## Claim boundary

This record establishes the stated source-custodied bounded **software** regression and synthetic fault-source qualification. It does not promote that result into complete native V.A./Fusion qualification or physical fusion qualification. Protected corrected NEW K runtime execution and independently instrumented permitted/prohibited physical effects remain separate evidence classes.

No hardware use, energization or physical-actuation authorization is conveyed by this publication.

[Open the black-and-gold Fusion evidence page](../../reflexsigma-fusion.html) · [Inspect the RC4 recorded public carrier](../../reflexsigma-rc4/) · [Independent examination route](../../reviewer-route.html)

**Proof Before Power.**
