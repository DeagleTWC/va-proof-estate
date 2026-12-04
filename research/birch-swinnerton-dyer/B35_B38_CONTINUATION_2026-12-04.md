# BSD-K1 — B35–B38 continuation and examination disposition

**4 December 2026 · V.A. Proof Estate · Mathematics Record 009**

The [original B13–B34 proposed answer and cumulative derivation](PROPOSED_ANSWER_AND_CUMULATIVE_DERIVATION_2026-12-04.md) remains unchanged. This continuation reports the full known scope of the four subsequent examinations, including successful derivations, conditional results, and the limitation exposed by the final examination. No previous rank or order data are discarded or recalculated.

## Cumulative result

The four original rational-rank/analytic-order pairs remain (0,0), (1,1), (2,2), (2,2), with zero difference. The proposed unrestricted answer remains rank E(Q) = ord L(E,s) at s=1. This is the standard rank-equality part of BSD, not its full leading-coefficient formula.

| Generation | Recorded execution | Mathematical or engineering result |
| --- | --- | --- |
| B35 | 18/18 tests | Registered-gap dispatcher; general rational Weierstrass input domain; exact conditional determinant comparison |
| B36 | 12/12 tests | Rank/order discrepancy invariant under rational isogeny; seven transported outputs, not new independent cases |
| B37 | 11/11 tests; 18 exact model diagnostics | General Mellin sign-change bound |
| B38 | 12/12 tests; 56 exact model diagnostics | Conditional rank/order equality and proof of the limitation of sign-count information alone |

These are reported local executions from private custody, not new independent reproduction. The continuation uses newly authored mathematical templates in the recovered GEN interface; protected NEW K formation is not authenticated by these executions.

## B35 — arbitrary rational curve domain

Every elliptic curve over Q admits a nonsingular rational Weierstrass model. Completing the square and translating yields the short form Y²=X³+AX+B with A=-c4/48 and B=-c6/864. The change is invertible over Q; nonsingularity is equivalent to 4A³+27B² not being zero. B35 accepts this general domain and carries certificates only for recognized equivalent models. Unknown curves are unassessed, not assigned a fabricated result.

The B34 analytic pencil H_E and positive definite arithmetic height Gram matrix G_E give det H_E(t)=t^d U_E(t), U_E(0)>0, and det(t G_E)=t^r det G_E. The quotient has valuation d-r, hence a finite positive limit exactly when d=r. This is a universal equivalence, not an unconditional proof of the equality.

## B36 — isogeny transport

For a rational isogeny f:E→E', its dual satisfies f̂f=[deg f]. Tensoring with Q gives an isomorphism of the Mordell–Weil spaces. Rational Tate modules give equal Euler factors and L-functions. Thus rational rank and analytic order, and their difference, are invariant under rational isogeny. The implementation verifies four scaled models and three rational degree-two isogenies from B16, retaining the source pairs. This transport does not cover every isogeny class.

## B37 — analytic bound

Let w=(-1)^e be the root number, e=0 or 1, and f the normalized weight-two real newform of conductor N. The split Mellin representation is

    Lambda(E,1+t) = integral_0^infinity g(u) [exp(tu)+w exp(-tu)] du,
    g(u)=exp(u) f(i exp(u)/sqrt(N)).

The completion factor is a nonvanishing analytic unit at 1. The matching-parity Taylor coefficients are 2 M_k/(2k+e)!, where

    M_k = integral_0^infinity u^(2k+e) g(u) du.

The exponential decay permits differentiation. The function g is analytic, eventually positive by the leading Fourier term, and has finitely many sign-changing zeros u_i in (0,infinity). If their number is m, the polynomial P(X)=product_i(X-u_i²) makes u^e g(u) P(u²) of constant sign and nonzero on a set of positive measure. Its integral is nonzero and is a linear combination of M_0 through M_m. Consequently

    d = ord_(s=1) L(E,s) <= 2m+e.

This is an analytic bound independent of rank. No new curve-specific sign counts were certified.

## B38 — rank-conditioned candidate set

Let r be the independently established rank, e the root parity, and m a certified Mellin sign-change count. The bound and functional equation restrict d to e,e+2,...,e+2m. Gross–Zagier and Kolyvagin imply that d=0 or 1 entails r=d. Using only that direction,

    S(r,e,m) = { j in {e,e+2,...,e+2m} : j>=2 or j=r }.

If S={r}, equality follows. In particular this establishes conditional equality for (r,e,m)=(0,0,0), (1,1,0), (2,0,1), (3,1,1). An empty S means the proposed certificates are inconsistent. A nonempty S excluding r would imply inequality if the inputs were valid for a real elliptic curve; no such curve is exhibited.

### Exact limitation of the sign-count method

Under the positive measure u^e du on [0,1], let p_j(X) be the monic orthogonal polynomials in X=u². The degree-m polynomial p_m has exactly m simple interior sign-changing roots. Its matching moments through index m-1 vanish and its moment at m is positive by orthogonality.

For any k<m, choose sufficiently small positive rational lambda and replace p_m with p_m+lambda p_k. Alternating signs at m+1 rational points within the sign intervals are retained, so the degree-m polynomial still has precisely m sign changes. Its moments below k vanish by orthogonality, while the moment at k is lambda times the positive squared norm of p_k. For k=m use p_m alone.

Thus the same sign count can support every matching order e+2k with 0<=k<=m in these exact abstract models. B38 reports 56 such rational diagnostics across both parities and m<=6. These are not elliptic newforms and are not BSD counterexamples. They prove that the sign-count information alone cannot determine the rank-indexed first nonzero moment; an elliptic-curve-specific arithmetic constraint is needed.

## Examination disposition

- The cumulative B13–B38 research record contains 26 generations.
- All four original exact curve pairs retain their standing; the seven transported outputs are not additional independent pairs.
- The determinant comparison, isogeny invariance, sign-change bound, conditional rank corridors, and limitation above are explicitly documented.
- The present examination is complete through B38. Unrestricted arithmetic-to-analytic equality remains unproved by this record.
- The standard BSD rank-equality question is well-defined. The proved limitation concerns the sufficiency of the attempted sign-count method, not a defect in the conjecture itself.
- No private executable source, protected operators, or raw archives are mirrored. No research priority or independent proof certification is asserted.

## Private archive identities (SHA-256)

| Archive | SHA-256 |
| --- | --- |
| B35 universal domain | ba5346c711fda241d1f112d63b13262db587ff2ba70b7db75e3b5e206c2854e3 |
| B36 isogeny carry | dfda912addb54f93de9fe9594a85651eb22759c67ddd44c734803f6123563384 |
| B37 Mellin sign | dde37e2bcbacdb9bbfda3439673123c3691b66e5712bab1323f6366d562dffaf |
| B38 rank Mellin | 7fa7e6a453946bc41f80a73b0d2b80b08a8b3f5177f573ec3ebb807e62c91d19 |

Proof Before Power.
