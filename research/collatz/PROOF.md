# Collatz: dimensional interaction and exact formation

12 December 2026 · V.A. Proof Estate · Consolidated public-safe research record

> **16 December 2026 disposition:** This checkpoint is preserved as historical working state. Its E01 OPEN disposition is superseded by [E01 True-Zero Closure Formalization](E01_TRUE_ZERO_CLOSURE_FORMALIZATION.md), which correlates the subsequently consolidated NEW K / URK / Pre-Friction / Lawful Continuance relationships. The mathematics below is retained for lineage.


**Status: partial mathematical results; the unrestricted Collatz conjecture remains open.** No new kernel, duplicate bank, or claim of mathematical priority. This note consolidates the established dimensional child results; the supplied NEW K v0.6 parent is unchanged. The arithmetic proofs below use exact integer and rational mathematics, not an authenticated native universal integer-formation operator.

## 1. One synchronized state

For positive odd x, define A(x)=(3x+1)/2^a(x), where a(x)=v₂(3x+1). For a word of k positive exponents with sum S, put D=2^S and C=3^k. The endpoint satisfies D y=C x+B, where D₀=1, B₀=0, Dᵢ=2^aᵢ Dᵢ₋₁ and Bᵢ=3Bᵢ₋₁+Dᵢ₋₁. The magnitude, binary and ternary coordinates are therefore coupled exactly, including the additive formation displacement.

**Exact inverse range.** For a prescribed word and positive odd endpoint y, a positive odd inverse history exists if and only if D y≡B (mod C). Necessity follows from the transfer equation. For sufficiency reduce modulo 3 to obtain 2^aₖ y≡1 (mod 3); then z=(2^aₖ y−1)/3 is a positive odd integer. The shorter congruence follows from Dₖ₋₁ z−Bₖ₋₁=(D y−B)/3. Induction recovers every source state. Each prescribed division is exact because its endpoint is odd. No additional magnitude cutoff within the compatible positive odd residue class is needed.

## 2. A uniform summability bound

Use the shortcut map T(n)=n/2 for even n, (3n+1)/2 for odd n. If a subset of positive integers ≤X is injective under T^d, d=floor(log₂ X), its size is at most 5 X^(29/30). Here is the Bank 24 argument. Each length-d parity word occupies one residue class modulo 2^d (by induction, lifting a word by one step chooses exactly one of its two residue lifts). For a word with s odd steps the multiplier is 3^s/2^d; the additive term is at most (3/2)^d−1. If s≤14d/23, the multiplier is ≤2^(−d/30), using 3^420<2^667. Injectivity therefore bounds the number of these inputs by X·2^(−d/30)+(3/2)^d−1. The number of remaining words is at most (5/2)^d(3/2)^(−14d/23) by the binomial generating function. Each occurs at most 2X/2^d times, and 5^690·2^443<4^690·3^420 gives at most 2X·2^(−d/30) remaining inputs. The combined bound is ≤5 X^(29/30).

On a never-repeating orbit, or on a least-period cycle, T^d is injective on the orbit set U. Thus # {x∈U:x≤X}≤5 X^(29/30). Integrating this count gives, for N≥1,

    sum_{x∈U, x≥N} 1/x ≤ 150 N^(−1/30).

The same bound applies to the odd states of such an orbit. This is a bound on one orbit, not the population of all counterexamples.

## 3. Joint minimum with unequal-depth histories

On a hypothetical divergent component define

    F(x)=x ∏_{i≥0}(1+1/(3 A^i(x))).

The preceding reciprocal bound and log(1+t)≤t give convergence and F(x)>x. Direct cancellation yields F(A(x))=(3/2^a(x))F(x). If A^l(u)=A^k(v), with cumulative binary exponents U and V, respectively, then

    F(u)/F(v)=2^(U−V)3^(k−l).

The ratio couples both scales and the magnitude without discarding displacement. Every such component has an F-minimizer v: for any member w only finitely many positive odd integers satisfy x≤F(w), so the nonempty sublevel F(x)≤F(w) has a minimum.

Every positive forward prefix from v consequently has 2^V<3^k; every positive-length inverse history into v has 2^U>3^l. Every alternative coalescent history has ratio at least one. Strictness for the two one-sided conditions follows from the multiplicative independence of 2 and 3. For any fixed Q>0, the histories with F(u)/F(v)≤Q have only finitely many possible starts, since u<F(u)≤QF(v). This applies at arbitrary relative depths.

These are necessary restrictions on a hypothetical divergent component, not its exclusion.

## 4. Periodic components and the common transfer identity

Let h(x) be the first entry time into a periodic core, or infinity if none exists. Define J(x)=x times the product in section 3 over 0≤i<h(x). Then J≥x and J=x on the core. Write d(x)=1 off the core and d(x)=1+1/(3x) on it. For a history of length k with binary sum S,

    2^S/3^k = [J(x)/J(y)] ∏_{i=0}^{k−1} d(A^i(x)).

The product over a full cycle is 2^S/3^k>1. Thus a defect-free positive multiplicative coordinate on all cyclic edges is impossible; this fact does not exclude cycles. A rational control is 5/7 → 11/7 → 5/7 with exponents 1,3, satisfying the same transfer but outside the positive-integer domain. The terminal odd cycle 1 → 1 also has a nonzero periodic defect.

## 5. Evidence and single remaining gate

Local custody recheck on 12 December: 20/20 indexed lattice source hashes and 60/60 manifest entries across seven dimensional archives matched. Stored receipt/replay bytes match in all seven archives. Fresh exact-arithmetic verifier runs for the joint minimum, periodic bridge and modular return each matched their original receipts byte for byte. Historical synchronized child data recorded 56,187 transitions and 3,235 distinct source states; the earlier finite-network parent test record was 71/71. These are finite checks, not the proof of a universal theorem. Protected parent implementation and raw private evidence are not included in this public note; no new native execution is claimed for this consolidation.

**E01 (OPEN):** Every positive integer n>1 must coalesce under T with some positive integer m<n. If this holds, strong induction gives convergence to 1; conversely convergence to 1 gives the required witness. The exact dimensional laws above do not yet establish universal witness existence. In particular, neither finite residue coverage, the density of abstract powers of two and three, nor minimum-coordinate existence supplies a lawful integer history with smaller cost.

No unrestricted Collatz proof or independent referee disposition is asserted.

Proof Before Power.
