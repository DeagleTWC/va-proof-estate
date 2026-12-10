# SCB-K1 — Safe Compression Bound: Exact Family Capacity Closure

**Mathematics Record 025 · Edition 1.0 · 10 December 2026 · Terry Allen Snyder · V.A. Proof Estate**

## Result

**4,320 bits → 16 bits. 270:1 compression. 99.6296296% reduction. Zero information loss.**

The 16-bit width is necessary and sufficient for exact fixed-width representation of all 52,704 distinct states in the declared reconstruction family, under the shared decoder and dimensions. This is a family-wide minimum, not an arbitrary-data guarantee or a pointwise minimum over every possible decoder.

## 1. Kernel and standing

Question: What is the maximum compression possible without losing exact reconstructability?

Four invariants: information conservation, unique reconstruction, capacity preservation, reversible correspondence. One formation boundary: exact reconstructability must remain mathematically established.

Bank 15 closes the fixed-width capacity question for the family constructed in Bank 14. The source archive is retained in owner custody. The following is the public-safe finite mathematical carrier, not disclosure or authentication of protected native generation.

## 2. Exact construction

Let m=12, n=120, q=8. For every even divisor p of n, let k=p/2. For positive divisors d,e of k satisfying |d-e|=1 and a in {0,...,7}, construct the length-p word by concatenating ((a+j mod d) mod 8) for j=0,...,k-1 and ((a+d+j mod e) mod 8) for j=0,...,k-1. Repeat n/p times. Deduplicate and sort lexicographically to obtain the template family T, of cardinality 288.

For every divisor p of m, residue j in {0,...,p-1} and a in {1,...,7}, define v_i=a when i mod p=j and zero otherwise. Normalize h_i=(v_i-v_0) mod 8. Include the all-zero vector, deduplicate and sort lexicographically to obtain P, of cardinality 183. Each h_0=0.

Define X(t,h)_{ij}=(t_j+h_i) mod 8. Its first row recovers t; its first-column differences relative to row zero recover h. Thus X is injective on T×P, and by definition surjective onto the declared family F. Therefore |F|=288×183=52,704.

The rank r=183 index(t)+index(h) is a bijection from F onto {0,...,52703}. Quotient and remainder recover the two indices. The decoder reconstructs every symbol exactly. No correction data is omitted for members of F; candidates outside F cannot enter this fixed-family representation.

## 3. Optimality theorem

For any finite family of K distinct states, a fixed-width lossless encoding of b bits requires an injection into 2^b words, hence 2^b≥K. Conversely, a shared enumeration gives an injection with b=ceil(log2 K) and an exact inverse on its image.

Here 2^15=32,768 < 52,704 ≤ 65,536=2^16. The rank construction attains 16, proving the exact minimum. The 12,832 unused ranks refuse. The original representation uses 12×120×3=4,320 bits; 4,320/16=270 and (1−16/4320)×100=99.6296296...%.

The benchmark template is ((0,1) repeated 15 times, followed by (2,3,4) repeated 10 times), repeated twice. Let b be that template shifted by one modulo eight. The ordered 12 rows are (a,b,a,a,b,a,a,b,a,a,b,a). Its rank is 2136 and its fixed code is 0000100001011000.

## 4. Optional framed result

With externally known exact bit length, a nonempty word s of length l represents r=2^l+int(s,2)−2; the inverse removes the leading 1 from binary(r+2). There are 2^(L+1)−2 nonempty words of length at most L. Hence 15 is the optimum worst-case length for this family in the separately identified frame-delimited profile (even including the empty word does not make 14 sufficient). The benchmark rank uses 00001011010, or 11 bits. This is not a prefix-free code, not an error-detection guarantee, and not a claim that 11 bits cover all states. Fixed and framed profiles are alternatives.

## 5. Evidence and limits

Original Bank 15 archive: SHA-256 e268bf28e97726f55870840d687e74c7ff9fe5bf5e33f5d9fd8e2ab40bc793f7. Original receipt and identical replay: b5fe025c74efc36f25f5c26593c242bf3c7e8ab1f03be3ea7c3767d3bd8e13bd. All 19 manifest entries were checked against their SHA-256 values. The original recorded 318,350 checks, including 52,704 rank roundtrips per profile, 131,071 legacy namespace rejections and retention on 238 fixed groups. Seven large prior candidate selections were taken from the hash-verified Bank 14 receipt and decoded again; 231 other groups were recomputed. The original initial slow examination timed out, followed by two completed matching optimized receipts.

The separate public verifier reconstructs the exact same family and benchmark, checks every 52,704 fixed-width rank in both directions and rejects all 12,832 unused ranks. It does not rerun the complete legacy bank suite. Run python3 verify.py > fresh.json and compare against receipt.json.

The shared decoder, agreed alphabet, dimensions, profile and boundary are assumptions. If their costs must be transmitted, they must be counted separately. For arbitrary n-bit sources, there are 2^n possible inputs but only 2^n−1 shorter binary words including the empty word: universal strict compression is impossible. The residual-bearing families are not claimed minimal. The finite fixed-width theorem is closed; independent review, protected native runtime execution and attachment to a separate live runtime lattice are not asserted. No novelty or priority claim is made for the counting theorem.

## 6. Lattice crosswalk

Record 018: exact inverse and preservation of resource occurrence identity. Record 021: positive capacity alone is not proof of admissibility; exact reconstructability is required. Record 023: a changed admissible family requires fresh resolution. These are scoped mathematical connections, not identifications of the distinct formal systems. The public crosswalk is recorded here and in LATTICE_ATTACHMENT.json.
