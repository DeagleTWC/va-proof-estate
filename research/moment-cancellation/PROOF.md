# Moment Cancellation and Multiplicity of Zeros — exact sign-change bound and sharpness

**Mathematics Record 014 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Cross-corollary 04 separates the analytic result in [BSD-K1 B37–B38](../birch-swinnerton-dyer/B35_B38_CONTINUATION_2026-12-04.md) from the elliptic-curve-specific arithmetic question. This is a general classical sign-change/orthogonality argument and its sharpness in an explicit model family, not a new claim of priority or an unrestricted BSD theorem.

## 1. Theorem — finite sign changes bound moment cancellation

Let g:(0,∞)→R be continuous and not identically zero. Suppose there are m ordered separators 0<u_1<...<u_m<∞ such that on the intervening open intervals g has alternating weak signs, is nonzero somewhere in each interval, and does not change sign within any interval. Zeros without a sign reversal are permitted. If a zero interval separates successive signs, a separator may be chosen anywhere in that zero interval. Take e∈{0,1}. Assume the absolute weighted moments ∫_0^∞ u^(2j+e)|g(u)|du are finite for 0≤j≤m.

Define M_j=∫_0^∞ u^(2j+e)g(u)du. Then at least one of M_0,...,M_m is nonzero.

Proof. Put P(X)=∏_{i=1}^m(X−u_i²), with P=1 for m=0. The function P(u²) changes sign at each separator. Thus u^e g(u)P(u²) has one weak sign everywhere. Continuity and the nonzero hypothesis give an open subinterval where the product is nonzero; its integral is finite by the moment assumptions and is strictly nonzero. Write P(X)=Σ_{j=0}^m a_j X^j. The same integral equals Σ a_j M_j. If all m+1 moments vanished, the integral would vanish, a contradiction. This proves the statement over the full declared function domain.

## 2. Corollary — analytic parity transform

Additionally assume ∫_0^∞ |g(u)| exp(δu)du<∞ for some δ>0. For complex |t|<δ, define

    F_e(t) = ∫_0^∞ g(u)[exp(tu)+(-1)^e exp(-tu)]du.

The exponential integrability permits termwise integration on every smaller disk (dominated by 2 exp(r u)|g(u)| for r<δ). Consequently F_e is analytic, with Taylor expansion

    F_e(t)=2 Σ_{j≥0} M_j t^(2j+e)/(2j+e)!.

All other parity coefficients vanish. By Theorem 1 the first nonzero matching moment occurs at some k≤m. Hence

    ord_(t=0) F_e = 2k+e ≤ 2m+e.

Multiplication by an analytic factor nonzero at zero preserves this order. In the elliptic-curve Mellin representation in B37, this gives the same analytic-order bound, provided the specified sign-count and integrability hypotheses hold. No rank equality follows merely from this inequality.

## 3. Theorem — sharpness and insufficiency of the sign count

For every e∈{0,1}, integer m≥0 and 0≤k≤m, there exists a continuous compactly supported model on the positive half-line with exactly m sign changes whose parity transform has order exactly 2k+e. (Here compact support is understood in [0,∞), allowing the endpoint zero.)

Use the positive inner product on real polynomials in X

    <p,q> = ∫_0^1 u^e (1−u²) p(u²)q(u²)du.

It is positive definite because the weight is positive on (0,1) and a nonzero polynomial is nonzero except at finitely many points. Monic orthogonal polynomials p_j of every degree j exist by Gram–Schmidt on 1,X,X²,... . Their coefficients are rational because all monomial inner products are rational:

    <X^i,X^j> = 2/[(2i+2j+e+1)(2i+2j+e+3)].

The polynomial p_m has exactly m simple roots in (0,1). Indeed if it had fewer than m sign-changing roots there, form the product Q of the corresponding linear factors (or Q=1). Then deg Q<m and p_m Q has a constant weak sign on (0,1), not identically zero. Its inner product with 1 is nonzero, contradicting <p_m,Q>=0. Degree m forces all m roots to be simple and interior.

For k=m take r=p_m. For k<m take r=p_m+εp_k with sufficiently small positive rational ε. Choose m+1 increasing rational sample points in the alternating sign intervals of p_m. By continuity in ε, their signs persist for all sufficiently small ε>0. Thus r has at least m distinct sign-changing interior roots, and exactly m by its degree. The lower moments <r,X^j> vanish for j<k by orthogonality. For k<m,

    <r,X^k> = ε<p_k,p_k> >0,

since X^k−p_k has lower degree. For k=m, <p_m,X^m>=<p_m,p_m>>0. Define g(u)=(1−u²)r(u²) on 0<u≤1 and g(u)=0 on u>1. This is continuous on (0,∞), has exactly m sign reversals, and meets the exponential integrability assumption. Its matching moments are precisely <r,X^j>. The corollary proves the desired order. In particular every admissible order occurs at the same fixed sign count m. The bound is sharp, and sign count alone cannot determine the first nonzero matching moment.

These functions are abstract polynomial models, not modular forms. Their existence does not provide an elliptic-curve counterexample or prove any rank statement.

## 4. Worked example and exact replay

For e=0, m=1, p_1(X)=X−1/5. With g(u)=(1−u²)p_1(u²) on (0,1) and zero beyond, M_0=0 and M_1=16/525>0, hence order 2. Adding ε=1/16 (a positive rational constant) preserves the single sign change and makes M_0=1/24>0, giving order 0. Both assertions follow directly by integration of polynomials. These illustrative choices need not equal the verifier's automatically selected perturbation.

The standalone BigInt verifier constructs exact monic orthogonal polynomials and rational sign samples for e=0,1, m=0,...,4 and every k=0,...,m. It verifies 30 model cases and 43 named checks, including an altered-moment negative control. Alternating signs at m+1 ordered rational points plus degree m certify exactly m sign reversals; the exact rational moments certify the first nonzero coefficient. The finite replay illustrates the universal proof; it is not the proof of the theorem.

Run `node verify.mjs` in this directory and compare the output with `receipt.json`.

## 5. Standing

The original BSD record remains unchanged. The mathematical scope is the analytic sign-change bound and explicit sharpness construction, not the unrestricted rank-equality conjecture. No protected NEW K execution, priority claim or independent referee disposition is asserted.

Proof Before Power.
