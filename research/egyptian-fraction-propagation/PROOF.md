# Egyptian Fraction Propagation — divisor inheritance and a seventh direct formula

**Mathematics Record 013 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Cross-corollary 03 extends the six published formulas in [Record 006](../../math/egyptian-child/PROOF.md). The classical Erdős–Straus question asks for positive integers x,y,z satisfying 4/n=1/x+1/y+1/z for every integer n≥2. Repetition of denominators is allowed. The identities below are exact and cover their stated infinite domains. No literature priority or unrestricted resolution is asserted.

## 1. Theorem — divisor inheritance

Suppose d≥2 divides n, n=hd, and 4/d=1/x+1/y+1/z with positive integers x,y,z. Divide by h to obtain

    4/n = 1/(hx)+1/(hy)+1/(hz).

Thus any witnessed denominator supplies witnesses for every positive integer multiple. Since every n≥2 has a prime divisor, the unrestricted conjecture is equivalent to its restriction to primes. This reduction is classical; see [Sieve dimension and search depth for the Erdős–Straus conjecture](https://arxiv.org/abs/2608.24035) for wider modular context.

## 2. Theorem — a direct split of the residual numerator

Let n≥2, n≡1 (mod 4), and M=n(n+3). For any integer j with 1≤j≤11 and j | M and (12−j) | M,

    4/n = 1/[(n+3)/4] + 1/[M/j] + 1/[M/(12−j)].

Indeed subtracting 4/(n+3) from 4/n gives 12/M, and the last two terms sum to j/M+(12−j)/M=12/M. The divisibility hypotheses ensure positive integer denominators. This is a direct elementary identity, not an all-input factorization algorithm.

In particular take j=1. For n≡1 (mod 4) and 11 | n(n+3), the seventh formula is

    (x,y,z) = ((n+3)/4, n(n+3), n(n+3)/11).

Because 11 is prime, its divisibility condition is exactly n≡0 or 8 (mod 11). This formula is supplemental relative to the six-formula public bank, not claimed new to the literature.

## 3. Corollary — six additional infinite residue corridors

The inherited six direct formulas cover every residue modulo 120 except 1,49,73. Each of those exceptions is 1 modulo 4. As gcd(120,11)=1, the Chinese remainder theorem gives eleven residue lifts modulo 1320 for each of the three exceptions. Two lifts per exception have residue 0 or 8 modulo 11. They are exactly

    n mod 1320 ∈ {121, 481, 649, 913, 1009, 1273}.

Consequently 1287 of the 1320 residue classes retain the original direct formulas; six more receive the seventh formula, and exactly 27 remain outside this direct bank. The 1293/1320 coverage concerns residue classes, not all integers below an arbitrary cutoff or a resolution of the conjecture. The 27 remaining classes are

    1, 49, 73, 169, 193, 241, 289, 313, 361, 409, 433, 529, 553, 601, 673, 721, 769, 793, 841, 889, 961, 1033, 1081, 1129, 1153, 1201, 1249.

By divisor inheritance, an integer outside the direct bank is still resolved whenever one of its divisors ≥2 lies in a covered class. Any still-unresolved prime must be in one of these 27 classes. For composites, testing any covered divisor suffices. Failure of this particular bank to find a witness is not proof that no witness exists. Larger classical modular constructions are known; this count compares only with Record 006.

## 4. Worked exact witnesses

The first new representative n=121 yields denominators (31, 15004, 1364). All three are integers and satisfy 4xyz=n(xy+xz+yz).

The divisor-inheritance replay gives n=49 from d=7, with denominators (14, 196, 196). This input is outside the seven direct classes but inherits a valid witness.

## 5. Reproduction and standing

The standard-library JavaScript BigInt verifier checks a complete residue period and replays all n=2,…,10000. It retains 9750 inherited direct witnesses, adds 45 direct witnesses and 107 divisor-propagated witnesses, and leaves 97 inputs unresolved by this particular procedure. Every emitted witness is checked using the integer identity. The receipt contains 9 named checks and a negative control. Run `node verify.mjs` and compare stdout to `receipt.json`.

The algebra proves the infinite families and divisor propagation; bounded replay confirms the implementation, not the conjecture. No protected NEW K execution, independent referee disposition or priority claim is made. The original six-formula record is unchanged.

Proof Before Power.
