# Congruent numbers and Euler bricks — coupled face correspondence

**Mathematics Record 011 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

This record formalizes a classical arithmetic consequence of the rational face geometry in [Perfect Cuboid, Bank 17](../perfect-cuboid/PROOF.md) and relates it to the elliptic-curve research in [BSD-K1](../birch-swinnerton-dyer/PROPOSED_ANSWER_AND_CUMULATIVE_DERIVATION_2026-12-04.md). It does not claim priority for the classical congruent-number correspondence.

## 1. Definitions

An Euler brick is a triple of positive rational edges a,b,c for which all three face diagonals are rational. Multiplying all six lengths by a common denominator gives an integer Euler brick. A perfect cuboid additionally has a rational space diagonal. A positive rational number N is congruent if it is the area of a rational right triangle. Each positive rational N can uniquely be expressed as n r², with n a positive squarefree integer and r a positive rational. Scaling the triangle by 1/r gives area n.

## 2. Theorem 1 — exact face-to-curve correspondence

Let u,v,w be positive rational numbers, u²+v²=w², and N=uv/2. Set

    x = u(w+u)/2,  y = ux.

Then x>N, y>0 and y²=x³−N²x. Indeed,

    x²−N² = u²[(w+u)²−v²]/4
            = u³(w+u)/2 = u²x.

Multiplication by x gives the claimed curve equation. Moreover x>N since w+u>v. Conversely if x>N and y>0 are rational and y²=x³−N²x, set

    u=(x²−N²)/y,  v=2Nx/y,  w=(x²+N²)/y.

These are positive rational lengths. Expansion gives u²+v²=w²; the area is uv/2=Nx(x²−N²)/y²=N. Substitution shows that these two maps are inverse on the stated positive branch. Other rational points with nonzero y give positive triangles by taking absolute values of the formulas. For N=n r², the substitution (x,y)→(x/r²,y/r³) gives a point on Y²=X³−n²X.

Consequently each of the three face areas of an Euler brick is congruent; its squarefree area class is congruent as well. This is the classical right-triangle/elliptic-curve correspondence applied simultaneously to the faces, not a general BSD theorem.

## 3. Theorem 2 — shared-edge compatibility is a separate condition

Let A,B,C be proposed positive rational face areas ab/2, ac/2, bc/2 respectively. Define

    S_a = 2AB/C,  S_b = 2AC/B,  S_c = 2BC/A.

There exists a positive rational Euler brick with precisely those ordered face areas if and only if each of the six positive rational numbers

    S_a, S_b, S_c, S_a+S_b, S_a+S_c, S_b+S_c

is a rational square.

Necessity follows by substituting the three area products: S_a=a², S_b=b² and S_c=c², and the other three numbers are the squared face diagonals. For sufficiency take the positive rational roots a,b,c. Then ab=√(4A²)=2A, ac=2B, bc=2C, and the last three conditions give the rational diagonals. The positive ordered triple is unique. A perfect cuboid with those areas exists if and only if the seventh number S_a+S_b+S_c is also a rational square. This is an equivalent exact criterion in area coordinates, not a claim of universal nonexistence.

Individual congruence of A,B,C is necessary but insufficient. For A=B=C=6, every area is congruent (triangle 3,4,5), but S_a=S_b=S_c=12 is not a rational square. Thus independently admissible faces need not compose into a single rational brick. This example is an exact obstruction to inferring global compatibility from three independent congruent-number witnesses.

## 4. Worked witness

The integer Euler brick (44,117,240) has face diagonals (125,244,267). Its face areas are 2574=286·3², 5280=330·4² and 14040=390·6². Thus 286, 330 and 390 are congruent numbers. The exact points are in the receipt, including squarefree normalization and inverse identities. The space diagonal squared is 73,225, strictly between 270²=72,900 and 271²=73,441. Hence this brick is not perfect.

## 5. Reproduction and standing

Run `node verify.mjs` from this directory and compare stdout with `receipt.json`. The exact BigInt witness replay contains 19 checks, including an altered point refusal and a three-congruent-areas incompatibility example. No floating-point arithmetic is used. These checks demonstrate the examples; the algebra above proves the stated theorems for their complete rational domains.

Classical reference: [William Stein, Motivation: The Congruent Number Problem](https://wstein.org/edu/Spring2003/21n/notes/021103/02-11-03.old/node8.html). No priority claim, protected NEW K execution, unrestricted congruent-number classification, BSD proof or perfect-cuboid resolution is asserted.

Proof Before Power.
