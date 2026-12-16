# Collatz: dimensional generation, joint formation and history pullback

**HH3–R4 continuation · Edition 1.1 · 12 December 2026 · V.A. Proof Estate**

> **16 December 2026 disposition:** This working checkpoint is preserved for lineage. Its E01 OPEN disposition is superseded by [E01 True-Zero Closure Formalization](E01_TRUE_ZERO_CLOSURE_FORMALIZATION.md), which correlates these exact joint-formation and pullback results with the completed NEW K / URK / Pre-Friction / Lawful Continuance framework.


Companion to [dimensional interaction](PROOF.md) and [the two formal questions](HH3_R4_FORMATION_AND_CLOSURE.md). All earlier mathematics remains preserved. This supplement consolidates the latest Dimensional GEN R1 examinations. The unrestricted E01 conclusion remains open; no claim of novelty over previously established families is made.

## 1. Complete dimensional difference

For the multi-affine representative of the declared depth-d relationship, write P_n=n∏(1+2h_i)+B(h), where the displacement B is independent of the seed. In the existing square-free coefficient algebra, P_x−P_n=(x−n)∏(1+2h_i). The squared coefficient residual is therefore

    E_d(x,n)=(x−n)^2 Σ_(S⊆{1,...,d}) 4^|S|=(x−n)^2 5^d.

Within the same R4 formation cell x−n=2^d q, so E_d=20^d q^2. Zero residual identifies the original formation; distinct integer formations have residual at least 20^d. This is an exact declared coefficient identity, not a physical metric. E01 permits different initial seeds and different depths, so seed equality is not a requirement for coalescence.

## 2. Exact generation

For a declared shortcut parity word b_i∈{0,1}, define T(n)=n/2 for even n and (3n+1)/2 for odd n. Compile the affine relationship D y=A n+B by starting at (A,B,D)=(1,0,1) and applying

    (A,B,D) → ((1+2b)A,(1+2b)B+bD,2D).

As D=2^d and A=3^s (s odd letters), A is a unit modulo D. The unique start residue is r=−B A^(-1) mod D, represented in [0,D); the endpoint intercept is c=(Ar+B)/D. The exact formation cell is n=r+Dq>0, y=c+Aq. The R4 induction proves sufficiency as well as necessity. Empty history is the identity.

Dimensional GEN R1 is a source-derived executable implementation of this declared correspondence. It independently compiles the same cells as R4, source-locks the generated executable and checks exact integer formation and replay. It has no fixed mathematical depth ceiling, subject to finite computing resources. It is not the authenticated historical GEN 1056 or a universal Collatz decider.

## 3. Complete fixed-word-pair join

Let independent words generate D y=A n+B and E z=C m+F, with endpoint classes y≡c (mod A), z≡f (mod C). Since A,C are powers of three, a common endpoint exists in the residue classes exactly when c≡f (mod gcd(A,C)). Set L=max(A,C) and choose y_0 in [0,L) representing the larger-modulus class. Every joint formation is exactly

    y=z=y_0+L t,
    n=(D y_0−B)/A+(DL/A)t,
    m=(E y_0−F)/C+(EL/C)t.

Here t is integral; retain y>0 and 0<m<n. The residue condition ensures integer seeds, the exact inverse range ensures actual positive histories (see section 4), and the strict inequality gives a smaller coalescent start. The linear inequalities cut out an exact integer interval, possibly empty or unbounded. Conversely every smaller-start join through these declared words has this form.

For words 111100 and 11101 the independently generated cells are n=15+64q, y=20+81q and m=7+32p, z=20+81p. Equality forces p=q. Hence for every integer q≥0,

    T^6(15+64q)=T^5(7+32q)=20+81q.
    n−m=8+32q>0; y−n=5+17q>0.

This is an infinite exact family of E01 witnesses, even though the joined endpoint is above the original start. It is related to the earlier Bank 08 adjacent-start identity, not asserted as a new historical exclusion.

## 4. Arbitrary finite history pullback

For any finite word, a positive endpoint x has a positive integer inverse history exactly when D x≡B (mod A). Reverse the final letter: an even step gives 2x and the shortened congruence directly; an odd step gives (2x−1)/3, a positive odd integer because the final congruence implies 2x≡1 (mod 3). Substituting the inverse and dividing the affine relation by 3 in the odd case gives the shortened congruence. Induction recovers all positive states, including the empty word.

Let x(t)=a+bt and z(t)=c+et be an exact coalescent family on its declared parameter domain. Select independent preceding words P,Q with D_P x=A_P n+B_P, D_Q z=A_Q m+B_Q and generated endpoint intercepts c_P,c_Q. Every pullback is given by

    b t≡c_P−a (mod A_P),
    e t≡c_Q−c (mod A_Q),
    n=(D_P x(t)−B_P)/A_P,
    m=(D_Q z(t)−B_Q)/A_Q.

Divide each congruence by the gcd of coefficient and modulus, provided the right side is divisible by it; otherwise the intersection is empty. The reduced moduli are powers of three, so the residue classes intersect exactly when they agree modulo the smaller modulus. Retain positive endpoints, the original domain and 0<m<n. This describes all valid pullbacks through the two words. Concatenation with the original coalescent histories proves exact coalescence. The converse follows from the required endpoint congruences and affine relations. No bound on the finite prefix depths is assumed.

Apply P=1101, Q=1 to the family in section 3. The prefix transfers are 16x=27n+23 and 2z=3m+1. The simultaneous condition is q≡14 (mod 27). Set q=14+27t with integer t≥0. This gives

    n=539+1024t, m=303+576t,
    x=911+1728t, z=455+864t,
    T^10(n)=T^6(m)=1154+2187t.

Here n−m=236+448t>0. For each nonempty prefix of 1101111100 the ternary multiplier is larger than the binary denominator, so all ten noninitial states exceed the original start. The proof is symbolic for the entire family, not an inference from sampled trajectories.

## 5. Exact consequence for E01

If n were the least positive integer not reaching 1, then for every prefix with d letters and s odd letters, its endpoint y=T^d(n) would have to be the least member of its coalescence component in the residue class y mod 3^s. Otherwise a smaller positive z in the same component and residue class would have an exact positive inverse history through the same prefix, with start

    m=n−2^d(y−z)/3^s<n.

That contradicts leastness because m and n coalesce. This necessary restriction propagates through every prefix. It does not prove that such a smaller z always exists, or that all positive starts are covered by the known join families.

**E01: OPEN.** Universal coverage by smaller-start joins would imply Collatz by strong induction. No new kernel defect was identified, and no additional bank or remake is warranted by these results alone.

## 6. Evidence and custody

Fresh local extraction and replay on 12 December 2026 matched the saved receipt bytes in each of the three original archives. HH3 regression reran with 13/13 passing. The joint-join and pullback original runs contain respectively six and twelve generated formation/R4 correspondence checks, changed-condition controls and exact replay. These are finite implementation checks, not the basis of the symbolic theorems above.

| Owner-held archive | SHA-256 | Saved receipt SHA-256 |
|---|---|---|
| VA_DIMENSIONAL_GEN_R1.zip | 218e0f287cc7f7956a1bd1d778806094759c8087d66780cd1b7f20d36a2710c9 | c46acfce74aa4ce1bdc8786b72a734e82ef60815b24bc494d002ede973c5db36 |
| COL_GEN_R1_E01_JOINT_JOIN.zip | 95bc035725761b72dfae345519a10a41fd80d3d34e911e09cb67979c6ded02e2 | 0333c0ae7306fd124af8f8c4bf4f1dea5c89292df65f2277c51f094eb816670f |
| COL_GEN_R1_E01_PULLBACK.zip | 58c43928b3b16f66a65008e58824172663942a565057dcfed73e2cdb7695f343 | 85b983374f575b9adc96b2951f93ed030cb97d06e9750e5b87577249fbed5e19 |

For authorized archive holders, extract the generator and both examination archives. Run `python verify.py > fresh.json` in the generator folder and compare with `example/receipt.json`. In each examination folder run `python verify.py /path/to/VA_DIMENSIONAL_GEN_R1 > fresh.json` and compare with `receipt.json`. The checksums identify the originals; they do not authenticate undisclosed native operators or imply independent reproduction. No protected source or nested archive is included in this public supplement. No independent referee disposition or unrestricted proof is asserted.

Proof Before Power.
