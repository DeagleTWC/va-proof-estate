# Collatz: complete dimensional formation and pointwise closure

**Supplement to the dimensional-interaction research record · Edition 1.0 · 12 December 2026 · V.A. Proof Estate**

Companion to [the consolidated Collatz record](PROOF.md) and [Record 015](../finite-termination/PROOF.md). The existing HH3–R4 lineage is retained. This public-safe statement formalizes two questions separately. No protected implementation, replacement kernel, new bank, claim of priority or authenticated GEN 1056 execution is included.

## 1. Question I — exact formation in the complete declared dimensional relationship

**Standing: PROVED in the stated algebraic domain.**

For any finite factor set F, work in the rational square-free algebra with h_i²=0. Write the difference between two declared product expressions as P−Q=Σ_j w_j ∏_i(a_ji+b_ji h_i). Its exact coefficient residual is

    E = Σ_(j,k) w_j w_k ∏_i(a_ji a_ki+b_ji b_ki)
      = Σ_(S⊆F) ([h_S](P−Q))².

Expansion over all subsets proves the identity, and rational nonnegativity gives E=0 if and only if every coefficient agrees, including mixed-factor terms. This is valid for arbitrary finite F, not merely eight factors. It does not assert a value for an unrestricted infinite sum or identify the algebraic factors with physical spatial axes.

For positive integers use T(x)=x/2 for even x and (3x+1)/2 for odd x. For every finite source-parity word w of length d, the full integer formation cell has form

    x=r+m q,     T^d(x)=c+Aq,
    m=2^d,       A=3^(number of odd labels),
    0≤r<m,       q integral, x>0.

At depth zero take (r,m,c,A)=(0,1,0,1). Extend by a source parity b∈{0,1}. Since A is odd, the unique parameter parity is t=(b−c) mod 2. Substitution q=t+2u gives

    r'=r+mt,  m'=2m,
    c'=((1+2b)(c+At)+b)/2,  A'=(1+2b)A.

Induction proves necessity and sufficiency: both children partition the parent, and the depth-d cells partition the positive integers. This is the R4 adaptive lattice theorem. No fixed finite depth is required in the proof; no legitimate Collatz transition is removed.

## 2. Terminal-witness theorem

**Standing: PROVED.** Every finite formation cell contains infinitely many members that reach 1.

Proof. For a cell as above, if A>1, its endpoint is nonzero modulo 3: immediately after the last odd step the endpoint is 2 modulo 3, and subsequent halvings preserve nonzero residue. Hence gcd(c,3)=1. The powers of 2 exhaust the units modulo 3^s for every s≥1: v_3(4^(3^j)−1)=j+1 by induction using the binomial expansion of (1+3^k u)^3, so the order of 4 is 3^(s−1) and that of 2 is 2·3^(s−1). Thus there are arbitrarily large e with 2^e≡c (mod A); when A=1 all exponents qualify. Set

    q_e=(2^e−c)/A,    x_e=r+m q_e.

For sufficiently large e these are positive integer formations with T^d(x_e)=2^e, and e further halvings reach 1. Distinct exponents give distinct witnesses. QED.

## 3. Question II — does full refinement imply resolution of the original formation?

**Standing: exact closure criterion PROVED; its universal satisfaction for the positive-sign Collatz map remains OPEN.**

Let B be the set of positive integers reaching 1. Fix n>0; let C_d(n) be its depth-d formation cell. Section 1 gives C_d(n)={x>0:x≡n (mod 2^d)}. These cells are nested and their intersection in the positive integers is exactly {n}, since an integer divisible by every power of two must be zero.

By Section 2 the least terminal witness

    L_d(n)=min(B ∩ C_d(n))

exists at every finite depth. Since the cells are nested, L_d is nondecreasing. The following are equivalent:

1. n reaches 1.
2. L_d(n)=n for all sufficiently large d.
3. L_d(n) is bounded over d.
4. Terminal witnesses x_d∈B∩C_d(n) can be selected with a bounded subsequence at unbounded depths.

Proof. If n∈B, then for 2^d>n no smaller positive member of the cell exists, so L_d=n. This implies 3 and 4. If 4 holds, a finite set contains the bounded subsequence; one member x recurs at unbounded depths, hence x−n is divisible by arbitrarily large powers of two, implying x=n∈B. Condition 3 supplies such a subsequence by choosing x_d=L_d. QED.

The exact complementary alternative is escape of the witnesses: if n∉B and 2^d>n, then every terminal witness in C_d(n) has x_d=n+2^d q_d with q_d≥1, so L_d≥n+2^d. Equivalently the endpoint difference T^d(x_d)−T^d(n)=Aq_d is at least A, where A retains the ternary factor of the same word. This proves the coupled formation/endpoint obstruction without reducing the complete declared relation to a single parity statistic.

Universal closure would follow if bounded witnesses were established for every n, or equivalently if every n coalesced with a smaller positive integer as in E01 of the companion record. Neither boundedness nor E01 follows merely from nonempty cells at every depth.

## 4. Exact negative control — density is not identity

Consider the different, positive-integer-preserving map T_−(x)=x/2 for even x and (3x−1)/2 for odd x. The same cell proof applies with b replaced by −b in the additive term. After the last odd step the endpoint is 1 modulo 3, so the same unit-group argument constructs infinitely many witnesses reaching 1 in every finite parity cell. Nevertheless 5→7→10→5 is a nonterminal cycle under T_−. Consequently exact adaptive formation and terminal witnesses in every finite cell, even at arbitrary depth, do not by themselves imply pointwise closure. This is a control for the inference only, not a counterexample to T or to the native governing laws.

## 5. Evidence, custody and disposition

The supplied consolidated HH3–R4 record reports original HH3 tests 13/13, R4 1,020 valid formations, 510 invalid lifts refused, 19 targeted gates and 1,549 identical receipt replays. Those are historical reported execution results, not new runs for this supplement. The proofs above are symbolic and do not depend on these counts.

The source-grounded foundation retains fixed basin, grounded geometry, harmonics, conservation and Lawful Continuance. The exact results here concern the disclosed algebraic correspondence. They do not prove that its full native field correspondence has been authenticated. The finite formation defect was corrected by R4; no additional kernel defect or remake is claimed. Question I and the terminal-witness theorem are closed within their declared scope. Question II is formalized with a necessary-and-sufficient closure condition; unrestricted Collatz remains unproved. No independent referee disposition is asserted.

Proof Before Power.
