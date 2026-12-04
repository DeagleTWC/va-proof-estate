# Birch and Swinnerton-Dyer — proposed rank-equality answer and cumulative derivation

**V.A. / The Shift · BSD-K1 · 4 December 2026**

**Evidence standing:** author-side observed bounded examinations and general mathematical lemmas; unrestricted rank equality is a proposed answer, not an established theorem of this release. Independent reproduction is not claimed. The full leading-coefficient conjecture is outside this examination.

## Proposed answer

For every elliptic curve E over Q, with Mordell–Weil rank r and analytic order d at s=1,

\[
\boxed{r=\operatorname{ord}_{s=1}L(E,s)=d.}
\]

The BSD-K1 sequence uses question-first generation, execution, gap identification, regeneration and replay. No previous completed numerical examination is discarded. The available recovered B12-derived GEN interfaces select newly authored classical mathematical templates; the protected native number-formation law and GEN 1056 are not authenticated by this public record. No private generator code or protected operators are published here.

## Cumulative mathematical chain

| Generations | Retained contribution |
| --- | --- |
| B13–B15 | Curve boundary, arithmetic witnesses, finite-local-data limitation |
| B16–B19 | Recorded exact pairs for ranks zero, one and two |
| B20–B22 | Mellin moment construction, conductor-dependent finite order ceiling, candidate elimination |
| B23–B25 | Paired output and analytic order two for the large B15 curve |
| B26–B28 | Independent rank lower bound and cubic-field descent upper bound for the B15 curve |
| B29–B30 | Finite rank-minus-order identity and exact central-value zero testing under the stated modular-symbol eigenspace hypotheses |
| B31–B32 | Receipt-bound correspondence and symbolic certificate frontier |
| B33–B34 | General determinant-order lemma and analytic jet realization |

The private cumulative custody record covers 22 generated children and receipts and 21 consecutive receipt links. It retains all original archive identifiers; large raw numerical archives remain separate. The historical B34 receipt was replayed byte-for-byte and its 15 tests passed again in the 4 December local examination. This replay is not a new evaluation of all upstream numerical computations.

## Recorded curve outputs

Weierstrass coefficients are ordered as (a1,a2,a3,a4,a6).

| Curve | Coefficients | Conductor | Rational rank | Analytic order | Analytic jet nullity | Difference |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| B16 | (0,0,0,-1,0) | 32 | 0 | 0 | 0 | 0 |
| B17 | (0,0,0,-1,1) | 92 | 1 | 1 | 1 | 0 |
| B18–B20 | (0,1,1,-2,0) | 389 | 2 | 2 | 2 | 0 |
| B15–B28 | (0,0,0,-1,1334025) | 192199251667484 | 2 | 2 | 2 | 0 |

The first two records use the established low-analytic-rank theorems (Gross–Zagier and Kolyvagin); the 389 record uses an external certified rank upper bound. The large-curve rank certificate uses two independent classes from good reduction, a cubic-field Kummer upper bound, Minkowski generation and exact principal-ideal relations modulo two. The B28 record reports 121785 independent relations among 121786 generators of the class-group quotient. The B25 record reports a positive enclosure of the normalized second derivative using 40 million Fourier coefficients and a tail bound. Rank-zero nonvanishing is excluded for the rank-two examples using the contrapositive of the established rank-zero theorem; parity then excludes the first derivative. These dependencies are retained rather than presented as fully independent proofs.

B34's reported leading Taylor coefficient enclosures (rounded for display, not exact certificate endpoints) are approximately [0.5797897,0.6006692], [1.0519247,1.0959626], [2.3472613,2.4194738], and [21.1797028,21.1804591], respectively, in the normalization of the recorded moment calculations. Each excludes zero. The original exact rational endpoints reside in private custody.

## General determinant-order theorem (B33)

For an analytic square matrix M(t), put A=M(0), B=M'(0), and d=dim ker A. Let D:ker A -> coker A be the map induced by B. Constant invertible row and column transformations put A into diag(I,0). Taking the Schur complement of the invertible block gives t(D+O(t)). Consequently ord det M >= d, with equality exactly when D is invertible. An identically zero determinant has infinite order. This argument holds in every finite dimension.

## General analytic realization (B34)

Let F(t)=L(E,1+t), or its completed function. The completion factor is a nonzero analytic unit at t=0, so both have the same order d. Modularity gives a nonzero analytic germ with real Taylor coefficients. Let n>d (the recorded B21 conductor ceiling plus one is a valid choice under its stated hypotheses). Let A_n be multiplication by F on R[z]/(z^n), in the monomial basis.

Since F=z^d U with U(0) nonzero, multiplication by U is invertible and

\[
\ker A_n=z^{n-d}\mathbf R[z]/(z^n),\qquad
\dim\ker A_n=d.
\]

Define H_E(t)=A_n^T A_n+tI_n. Its kernel at zero equals ker A_n. The surviving multiplication block B is triangular with diagonal c_d, the first nonzero Taylor coefficient of F. Hence

\[
\det H_E(t)=t^d\det(B^TB+tI_{n-d}),\qquad
[t^d]\det H_E(t)=c_d^{2(n-d)}>0.
\]

The induced derivative on the kernel and cokernel is an isomorphism because H_E'(0)=I. Thus det H_E is an analytic unit multiple of F. This proves the analytic representation and derivative condition without using the rational rank in the construction. It is a local analytic realization, not a spectral theorem identifying a global arithmetic operator with the L-function.

## Arithmetic determinant and exact comparison criterion

This public derivation extends the cumulative B34 argument; it does not claim another native GEN execution.

Let V_E=E(Q) tensor R, of dimension r. The Néron–Tate height pairing on V_E is positive definite. In a basis of the free Mordell–Weil group, let G_E be its Gram matrix. For r=0 use the empty determinant 1. Define the arithmetic pencil K_E(t)=tG_E. Then

\[
\det K_E(t)=t^r\det G_E,
\quad \det G_E>0.
\]

Both constructions are independent of the proposed equality: the arithmetic pencil uses the Mordell–Weil space and its height pairing, and the analytic pencil uses the Taylor germ. For small positive t the determinant quotient is

\[
Q_E(t)=\frac{\det H_E(t)}{\det K_E(t)}
=t^{d-r}\frac{\det(B^TB+tI)}{\det G_E}.
\]

The second factor extends to an analytic unit with strictly positive value at zero. It follows rigorously that:

* Q_E has a zero at zero if d>r.
* Q_E has a pole at zero if d<r.
* Q_E extends to a finite strictly positive value at zero if and only if d=r.

Equivalently, rank equality holds for a given E if and only if there exist positive constants c_E,C_E,epsilon_E such that for every 0<t<epsilon_E,

\[
c_E\det K_E(t)\leq \det H_E(t)\leq C_E\det K_E(t).
\]

To prove the equivalence, divide by the positive arithmetic determinant. If d-r>0 the ratio tends to zero, contradicting the lower bound. If d-r<0 it diverges, contradicting the upper bound. If d=r, continuity of the positive unit supplies both bounds. This gives a precise two-sided comparison target, not a proof that the target holds for every elliptic curve.

For each of the four recorded pairs, the certified values r=d imply the finite positive quotient by this theorem, without recomputing rank, order or the regulator. Its exact value has not been evaluated. For arbitrary E the comparison must be derived from a genuine arithmetic-to-analytic relationship; imposing the comparison, choosing a matrix from the desired rank, or merely passing finite diagnostics would assume or fail to establish the conjecture.

## Source custody and examination boundary

- Cumulative private B13–B34 ZIP SHA-256: a4c1dfe3b64b2083f0ea65afa06b9fdbd63ff5555eac9d983de58cec44865262.
- B34 canonical receipt digest: 04cb22cb1eaee067b372a50cc3ff65946089b819e97df4222d8016005da5dd84.
- B34 generated child SHA-256: 1e11ad8cd4bec53d13ba56d3ebddc416a1498bf737eabef04f55371958c891d5.
- Original B34 record: 27 exact rational matrix diagnostics and 15 tests; deterministic replay. Private source and exact witness payloads are not mirrored by this public-safe note.

**Established in this record:** the general determinant lemma, analytic jet realization and exact arithmetic/analytic determinant comparison criterion, together with the carried-forward four curve results.

**Proposed universal conclusion:** equality of rational rank and analytic order.

**Remaining mathematical step:** derive the two-sided determinant comparison for arbitrary E/Q from arithmetic and analytic structure, without assuming BSD. This note does not establish unrestricted BSD or claim the Millennium Prize. It preserves the full cumulative research scope without treating a public index update as another private examination.

Proof Before Power.
