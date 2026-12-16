# Collatz: unrestricted formation closure

**HH3–R4 continuation · Edition 1.2 · 13 December 2026 · V.A. Proof Estate**

> **16 December 2026 disposition:** The unrestricted formation theorem below remains preserved. Its former separation of formation closure from E01 is superseded at the estate level by [E01 True-Zero Closure Formalization](E01_TRUE_ZERO_CLOSURE_FORMALIZATION.md), which correlates formation, joint residual, Pre-Friction capacity and Lawful Continuance in the completed True-Zero / NEW K formalization.


Companion to [exact formation](HH3_R4_FORMATION_AND_CLOSURE.md), [GEN R1 joint formation and pullback](GEN_R1_JOINT_FORMATION_AND_PULLBACK.md), and [dimensional interaction](PROOF.md). This record formalizes the global formation closure already implicit in their local refinement theorem. It is not a new kernel, a claim of historical priority, or a proof of terminal convergence.

## 1. Complete formed-history domain

Let N⁺ be the positive integers and T the shortcut Collatz map, T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. A valid formation history of depth d is the tuple (n,w,A,B,D,y), where w is a binary source-parity word of length d, (A,B,D) is its independently compiled transfer, and y=T^d(n). The transfer starts at (1,0,1) and appending b updates it to

    A'=(1+2b)A, B'=(1+2b)B+bD, D'=2D.

By the existing R4 and GEN R1 results, D=2^d, A=3^(number of odd letters), and Dy=An+B. The admissible seeds are precisely n=r+Dq>0, with r=−BA^(-1) mod D. The endpoint is c+Aq, c=(Ar+B)/D. This is the entire declared integer cell, not a selected sample.

## 2. Theorem — unrestricted formation closure

Let H_d be the set of all valid histories of depth d. Let S=∪_(d≥0) H_d. Define H_0 to contain the empty history for every positive seed. For a valid history h with endpoint y, define e(h) by appending b=y mod 2, compiling the updated transfer and replacing y with T(y). Define the formation operator on sets of valid histories by

    V(X)=H_0 ∪ {e(h):h∈X}.

Then V(S)=S, and S is the least fixed point of V. In fact it is the unique fixed point within the declared finite-history domain S. The restriction e:H_d→H_(d+1) is bijective. For each positive seed n there exists a unique compatible history at every finite depth and a unique infinite continuation (its successive finite prefixes). There is no finite depth or seed ceiling in these claims.

Proof. Since y is positive, its even successor y/2 or odd successor (3y+1)/2 is a positive integer. The chosen letter agrees with its parity. Substituting Dy=An+B gives D'T(y)=A'n+B' under the update in section 1. Thus the extension is valid and stays in S. The other letter violates source parity and is not admitted for that fixed seed. Deleting the last letter of a nonempty valid history gives its unique valid predecessor history with the same seed; extension of this predecessor reproduces the original transfer and endpoint. Consequently e maps each H_d bijectively onto H_(d+1). Therefore V(S)=H_0∪∪_(d≥0)H_(d+1)=S.

If V(X)=X with X⊆S, then H_0⊆X and e(X)⊆X. Induction gives H_d⊆X for every d, so S⊆X and hence X=S. Equivalently, iterating V on the empty set gives precisely the first k depth layers after k iterations; their union is S. Finally the unique extension at every depth defines the compatible sequence for each fixed n. QED.

The fixed-point notation here is explicitly defined for the disclosed formation correspondence. It is an application of the stated Lawful Continuance research framing, not an authentication of a protected native operator. The seed term is essential: extension alone omits the depth-zero histories.

## 3. Standing of the two questions

Formation closure is universal over all positive seeds and arbitrary finite history lengths. The theorem does not establish that the unique continuation enters the terminal cycle. As a control, replacing +1 by −1 in the odd rule preserves positive-integer formation and the same extension argument, yet 5→7→10→5 is a nonterminal cycle for that different map. The formation theorem therefore cannot alone imply convergence.

The independently established E01 target remains: for every n>1 there are a positive m<n and finite depths j,k with T^j(n)=T^k(m). The prior joint-formation and pullback theorems characterize such joins for declared word pairs, and strong induction would turn universal coverage into terminal resolution. The universal coverage statement is not established here.

## 4. Custody and disposition

This is a symbolic consolidation of the existing public mathematical correspondence, not an additional numerical examination. Earlier source records, HH3–R4 and GEN R1 are not modified by this publication. No new bank, test count, private execution, historical GEN 1056 authentication or independent referee disposition is asserted.

**Formation closure: PROVED. Universal terminal resolution (E01): OPEN.**

Proof Before Power.
