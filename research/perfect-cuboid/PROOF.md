# Coupled constraint and movement — consolidated research release
2026-12-05 | Bank 17 | Exact arithmetic | Proposed nonexistence, not a completed proof

## Scope
This release consolidates the carried-forward constraints in Banks 01–16 into a single exact movement certificate and a direct seven-length reconstruction. The new algebraic identities are derived below. They are an equivalent reformulation, not a proof of emptiness. No historical K9 reconciliation, literature-priority claim, or authentication as protected NEW K is asserted. No additional parameter interval is scanned.

## 1. Fixed constraint
Retain the parameter reduction of Banks 03, 08 and 13. For a primitive perfect cuboid, exactly one edge is odd: two odd edges would give a face diagonal square congruent to 2 modulo 4, and if all edges were even the cuboid would not be primitive. Write a for the odd edge. If B>C are the even edges and F is their face diagonal, then each of F,B,C has a rational positive odd-divisor coordinate d,e0,f0, respectively, with 0<d<e0<f0<a and L(j)=(a²/j-j)/2. These coordinates are the difference between the appropriate integral diagonal with edge a and the associated even length. Normalize their collective gcd to obtain u<v<w, positive odd integers, and set r=(a/gcd(d,e0,f0))². Let

    X=u², Y=v², Z=w², T=Y+Z-X, G=X(Y+Z)-YZ, S=uvw,
    R=(Y-X)(Z-X)(Y+Z).

The face identity gives G r²-2S²r+S²T=0. Since r>Z, G>0 and the selected root is the larger one. Indeed the quadratic at Z is negative. Its discriminant is 4S²R, so R=H² for integer H>0. Since GT=S²-H²>0, H<S. Put b=gcd(S,H), q=S/b, k=H/b. Then gcd(q,k)=1 and r=qT/(q-k). For a prime p|q, v_p(G)+v_p(T)=2v_p(b), and gcd(S,G,T)=1: a prime dividing S and G forces exactly two of X,Y,Z to vanish modulo p, so T is a unit. Thus v_p(T) is even at p|q; since r is a square, v_p(q) is even. Consequently q=s² is an odd square. The differences Y-X,Z-X are divisible by 8 and Y+Z has valuation one at 2, so v2(R)>=7 and is even; H is divisible by 16, as is k. We recover q=s² odd, 16|k, 0<k<q and gcd(q,k)=1.

Divide X,Y,Z by r to obtain positive rational squares x<y<z<1. The quadratic and selected-root identities give

    y+z-x=(q-k)/q,
    1/y+1/z-1/x=(q+k)/q.

The square roots are odd rational units. Set sqrt(x)=m/n, in lowest terms, with positive odd coprime m<n. Then define

    C=q m²+(q-k)n², D=q n²+(q+k)m²,
    U²=CD, V²=CD-(2qmn)²,
    W=2DU(U-V).

The two square roots U,V are positive; requiring 0<x<y<z<1 and W square gives precisely Bank 13's movement gate. The squarefree component d of C and D is common: C=d a0², D=d b0². Both have valuation one at 2 and gcd(C,D)|k² by the determinant identities in Bank 14. All inherited support restrictions still apply.

## 2. New coupled certificate: remove the independent root signs
Write a0=e f², b0=h g² with e,h squarefree positive. Let c=gcd(e,h), E=eh/c², so E is squarefree. Then U=d e h f²g². U has 2-adic valuation one; V²=4[(U/2)²-(qmn)²] is divisible by 32, and since V is integral V is divisible by 8. Therefore the two positive half-factors L=(U-V)/2 and M=(U+V)/2 are odd. They obey

    LM=(qmn)², L+M=U, W=4DU L.

Since DU=d² a0 b0³, W is square if and only if a0 b0 L is square. The squarefree part of a0 b0 is E. Thus L=E l² for positive integer l; LM square then forces M=E t² for positive integer t. Conversely these two identities imply the final square condition. We obtain the exact coupled equations

    q m²+(q-k)n²=d e² f⁴,
    q n²+(q+k)m²=d h² g⁴,
    l²+t²=d c² f²g²,
    E l t=qmn.

The first two encode the support and fourth-power constraints. The last two encode the conserved difference AND the final square, not merely the product or each congruence separately. All variables are positive integers, d,e,h squarefree, 0<m<n coprime and odd, l<t. The inherited order and odd rational-unit conditions must also hold. The exact kernel evaluates them together.

## 3. Direct reconstruction, one decision
The three square roots of the normalized divisor coordinates are

    X0=m/n, Y0=e f l/(c s n g), Z0=e f t/(c s n g).

For an admissible coupled solution these are positive odd rational units, 0<X0<Y0<Z0<1. In fact y=UL/(q n² D) and z=UM/(q n² D), which give the displayed roots. Conversely the four coupled equations imply U=L+M, V=M-L and V²=CD-(2qmn)². They recover the Bank 13 square requirements, with W square. The kernel also checks both rational fixed-constraint identities explicitly. With the odd edge normalized to 1, the other two edges are (1/Y0-Y0)/2 and (1/Z0-Z0)/2. The face diagonal of these edges equals (1/X0-X0)/2: the sum of the two fixed-constraint identities gives the equality after expansion. The other two face diagonals and the space diagonal are (1/Y0+Y0)/2, (1/Z0+Z0)/2, and (1/X0+X0)/2. Clear denominators and divide out the collective gcd. The final gate independently checks all three face-diagonal squares and the body-diagonal square in positive primitive integers. Thus a passing certificate really constructs a perfect cuboid; a rejected candidate does not rule out other candidates.

## 4. Cumulative coverage and actual unresolved input
The nested archives and manifests have been verified (149 outer manifest entries across Banks 02–16; Bank 01's embedded manifest checked separately, its files already counted in Bank 02). The immutable receipts cover 2,398 parameter pairs through q=4225, conditional on the inherited proofs. This is a provenance and coverage check, not an independent proof of every historical theorem. The exact coupled gate was compared with Bank 13 over a small regression domain. The earlier known modulo-101 exclusion reproduces.

The specific residual (q,k,d,e,h)=(9801,8080,202,1,1) was re-examined. All four coupled equations have simultaneous local witnesses at the eight recorded moduli 4096,729,625,2401,14641,10201,1721,17881, using the projective normalization described in the code. For clarity: F,G in these local receipts are square residues representing f²,g²; lambda is a common unit-square scaling factor, not a free independent scale for each equation. The local equations are C=d e² lambda F², D=d h² lambda G², l²+t²=d c² lambda F G, Elt=qmn, all modulo the given modulus. A normalized integral witness would give such a tuple. Different local witnesses need not lift to a single positive integral witness. Their existence prevents calling these particular tests contradictory. The diagnostic is not an all-prime or rational-point existence result. No new range of q is claimed excluded.

## 5. Publication boundary
The four-equation system is an exact target for further proof, not a solved Diophantine system. The proposed conclusion is nonexistence; no universal proof is established. A proof of nonexistence must show the admissible coupled system has no positive integral solution for every allowed q,k and support, not merely replay the 2,398 excluded pairs. A witness would instead settle existence and be checked by the direct reconstruction. The evidence supports a research release, not a declaration of solution. No automatic external publication was performed. No protected NEW K implementation was used or authenticated in this release.
