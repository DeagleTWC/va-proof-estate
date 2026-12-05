# Euler Brick Reciprocity — exact transformation and primitive normalization

**Mathematics Record 012 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Cross-corollary 02, derived from the face equations in [Perfect Cuboid, Bank 17](../perfect-cuboid/PROOF.md) and the shared-edge criterion in [Record 011](../congruent-number-correspondence/PROOF.md). The product transformation is classical; see [Wolfram MathWorld, Euler Brick](https://mathworld.wolfram.com/EulerBrick.html) and [Euler brick, derived brick identity](https://en.wikipedia.org/wiki/Euler_brick). This record makes the normalization and scope explicit; no priority is claimed.

## 1. Definitions

A rational Euler brick is an ordered triple of positive rational edges (a,b,c) with rational face diagonals d_ab, d_ac, d_bc, satisfying d_ab²=a²+b², d_ac²=a²+c², d_bc²=b²+c². A perfect cuboid additionally has a rational space diagonal. Positive rational common scaling preserves these properties. Each ordered rational scale class has a unique primitive positive integer representative, obtained by clearing denominators and dividing the common gcd.

## 2. Theorem 1 — reciprocal brick transformation

Define T(a,b,c)=(bc,ac,ab). If (a,b,c) is a rational Euler brick, its transformed triple is also a rational Euler brick, with ordered face diagonals (c d_ab, b d_ac, a d_bc). Indeed,

    (bc)²+(ac)²=c²(a²+b²)=(c d_ab)²,
    (bc)²+(ab)²=b²(a²+c²)=(b d_ac)²,
    (ac)²+(ab)²=a²(b²+c²)=(a d_bc)².

The transformation equals abc times (1/a,1/b,1/c). It respects common scaling because T(λa,λb,λc)=λ²T(a,b,c). Direct multiplication gives T(T(a,b,c))=abc(a,b,c). Thus T defines a bijective involution on ordered positive rational scale classes, restricts to Euler-brick classes, and commutes with coordinate permutations. In particular applying it twice to a primitive representative and removing the common gcd each time recovers the original ordered representative. There is no fixed ordered Euler-brick class: if T(a,b,c)=λ(a,b,c), then a²=b²=c², hence a=b=c and the face diagonal a√2 is irrational. This assertion concerns ordered classes; no claim about fixed classes after identifying permutations is made.

## 3. Theorem 2 — exact primitive normalization

For a primitive positive integer triple, gcd(a,b,c)=1, define G=gcd(bc,ac,ab). Then

    G = gcd(a,b) gcd(a,c) gcd(b,c).

Proof: for each prime p, sort the three valuations as 0≤v≤w, with the smallest zero by primitivity. The three pair-product valuations are v+w,w,v; their minimum is v. The three pairwise-gcd valuations are 0,0,v; their sum is v. Therefore the two sides have identical valuations at every prime.

The primitive reciprocal is R(a,b,c)=(bc/G,ac/G,ab/G). Its integral face diagonals are (c d_ab/G, b d_ac/G, a d_bc/G): their squares are integers by Theorem 1 and the normalized edges; a rational number whose square is an integer is an integer (write it in lowest terms). Therefore the exact primitive transformation maps primitive integer Euler bricks to primitive integer Euler bricks, and R² is the identity on these ordered triples. The gcd identity also applies to arbitrary primitive positive integer triples, not only bricks.

## 4. Theorem 3 — separate space-diagonal condition

For any Euler brick, the primitive reciprocal is perfect if and only if

    a²b²+a²c²+b²c²

is a rational square, because its squared space diagonal is that expression divided by G² (or the corresponding common scale squared for rational edges). The original is perfect precisely when a²+b²+c² is a rational square. Neither the face-square conditions nor the involution alone establish the additional reciprocal body-square condition. The worked example below shows that face admissibility is insufficient. We do not assert that perfection of the original implies or excludes perfection of the reciprocal.

## 5. Exact example

Start with the Euler brick (44,117,240), diagonals (125,244,267). Its raw reciprocal edges are (28080,10560,5148). Since G=12=1·4·3, the primitive reciprocal is (2340,880,429), with diagonals (2500,2379,979). Applying R again recovers (44,117,240). The original space diagonal squared is 73,225, strictly between 270² and 271². The reciprocal space diagonal squared is 6,434,041, strictly between 2536² and 2537². Both are Euler bricks, neither is perfect.

## 6. Reproduction and standing

Run `node verify.mjs` and compare the output to `receipt.json`. The deterministic BigInt verifier performs 23 named exact checks, including 6745 primitive positive integer triples in [1,20]³ for the gcd identity and involution, permutations, scale changes, and a modified-diagonal negative control. The universal algebraic statements are proved above; the regression does not establish an unrestricted classification or nonexistence theorem.

No protected NEW K execution, research priority, general perfect-cuboid resolution or independent referee disposition is asserted.

Proof Before Power.
