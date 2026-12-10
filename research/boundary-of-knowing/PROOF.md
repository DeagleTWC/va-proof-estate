# The Mathematical Boundary of Knowing

**Candidate public mathematical examination · 10 December 2026 · V.A. research estate**

Question: When does complete knowledge of proper-coordinate marginals determine the joint distribution, and exactly how much uncertainty remains when it does not?

This examination is a public mathematical companion to the cross-domain contradiction integrity and consequence uniqueness research (Records 023-S3 and 023-S5). The parity example and linear observation geometry are classical mathematics. No priority claim, protected NEW K execution, or physical universality claim is made. The result concerns specified observations of a finite probability model, not all possible ways of observing a system.

## 1. The one-dimensional ambiguity theorem

Let n≥1, X={0,1}^n, m=2^(n−1), and p a probability distribution on X. Write χ(x)=(-1)^(Σ x_i), and E and O for the even and odd parity classes. Suppose all proper-coordinate marginals of p are supplied exactly. These are equivalent to the n marginals obtained by omitting exactly one coordinate, since all smaller marginals follow by summation.

**Theorem.** All joint distributions consistent with these observations are exactly

    p_t(x)=p(x)+t χ(x),       −min_(x∈E) p(x) ≤ t ≤ min_(x∈O) p(x).

**Proof.** For any other consistent distribution q, set d=q−p. Each marginal obtained by dropping coordinate i says d(x)+d(x⊕e_i)=0, where e_i flips only that coordinate. Starting at the zero string and flipping the coordinates of x gives d(x)=d(0)χ(x). Conversely, adding tχ cancels in every one-coordinate marginal, and preserves normalization since the two parity classes have equal size. The displayed interval is precisely the condition that every entry is nonnegative. QED.

A nonzero interval is necessary and sufficient for nonuniqueness. Equivalently, the observations uniquely identify p exactly when its minimum entry in each parity class is zero. For strictly positive p the interval is always nondegenerate. In particular, an arbitrarily large number of exact marginal observations does not guarantee global reconstruction.

The reference p can be any compatible distribution. The set of compatible distributions and all ranges computed below are independent of that choice. The theorem assumes observations are jointly compatible; it does not establish that arbitrary supplied marginals admit an extension.

## 2. Exact uncertainty, not merely a counterexample

Write a=min_E p, b=min_O p, and s=p(E). The possible values of the global even-parity probability are exactly

    [s−ma, s+mb].

Its width W=m(a+b) lies in [0,1], because 1=Σp≥m(a+b). The maximum total variation distance (half of the L1 difference) between any two compatible distributions is exactly W: the distance between p_t and p_u is m|t−u|. Thus the same quantity gives both the full uncertainty range of a single global event and the diameter of the entire compatibility set.

If the only input is the supplied marginal information, any deterministic estimate of the even-parity probability has worst-case absolute error at least W/2. The midpoint of the interval achieves this bound: its error to either endpoint is W/2, and the endpoints are indistinguishable by the input. Any probability estimate for the full joint distribution also has worst-case total variation error at least W/2 by the triangle inequality; the midpoint distribution achieves it. No additional calculation of the same observations can eliminate this ambiguity. W is a width in probability units, not a rate of failure in deployed systems.

**Sharp example.** Let p be uniform on the even parity class, and q uniform on the odd parity class. Every proper-coordinate marginal of both is uniform. Their supports are disjoint, total variation distance is 1, and the even-parity probability is respectively 1 and 0. Every value in between is compatible via convex mixtures. This holds for all finite n, however large. An observer restricted to these marginals cannot decide parity with guaranteed success, even with exact arithmetic and unbounded computation. The parity property is not itself a proper-coordinate observation.

## 3. Exact criterion for an observable consequence

For any real-valued statistic h on X, put A(h)=Σ_x h(x)χ(x). Then

    E_(p_t)[h] = E_p[h] + t A(h).

The exact range is obtained at the two endpoints of the permitted t interval. Its width is |A(h)|(a+b). Thus the expectation is determined by the observations precisely when the compatibility interval is a singleton or A(h)=0. Every statistic depending on a proper coordinate subset has zero alternating contrast by pair cancellation. A global statistic with nonzero contrast exposes the missing degree of freedom.

One further exact scalar observation E[h] with A(h)≠0 uniquely determines the joint distribution whenever the original data are compatible. If the interval is already a singleton, no extra observation is needed. This is an information requirement, not a claim that acquiring such an observation is easy or that it can be inferred from the same marginals.

## 4. Extension to incomplete families of observations

For S⊆[n] define χ_S(x)=(-1)^(Σ_(i∈S) x_i). The parity characters form an orthogonal basis: summing χ_Sχ_T over the cube gives 2^n if S=T and zero otherwise by cancellation in a coordinate of S△T. Marginals on a family F of coordinate subsets determine precisely the moments μ_S=Σ_x p(x)χ_S(x) for S lying in the downward closure D of F, including ∅ for normalization. The converse follows from the parity expansion of each marginal. Therefore the affine space of normalized real tables satisfying those linear observations has dimension 2^n−|D|. If a strictly positive compatible distribution exists, the feasible probability tables have this same affine dimension, because sufficiently small perturbations along any null direction remain nonnegative. At the boundary, positivity can reduce the dimension.

For all marginals of order at most k, this dimension is Σ_(j=k+1)^n binom(n,j). Each nontrivial missing parity character provides an explicit null direction. At an interior compatible distribution, at least this many independent further scalar linear measurements are necessary for full reconstruction, by rank-nullity; measuring all the missing parity moments suffices. For nonlinear measurements no such rank bound is asserted here.

## 5. Exact finite examination

The verifier exhaustively enumerates all nonnegative integer tables of a fixed total on each of three binary carriers. Marginal observations are computed independently as cell-pair sums for omitted coordinates. For each group with identical observations, the observed minimum and maximum even-parity mass and the number of distinct integer tables are compared against the theorem's closed-form predictions. The extrema on the grid equal the real endpoints for these integer-scaled tables because the allowable shift bounds are integers in accounting units. The verifier also checks disjoint even/odd support and equality of all maximal proper-marginal cells for n=2 through 10.

| Bank | Tables | Distinct observation groups | Ambiguous groups |
|---|---:|---:|---:|
| 2 bits, 8 units | 165 | 81 | 49 |
| 3 bits, 12 units | 50,388 | 43,953 | 6,105 |
| 4 bits, 6 units | 54,264 | 54,264 | 0 |
| Total | 104,817 | 98,298 | 6,154 |

All 98,298 group range and count comparisons passed; 12,673 tables belonged to ambiguous groups. The fourth-bit bank has fewer units than the eight cells in a parity class, forcing both class minima to zero; it provides a boundary uniqueness control, not evidence that larger systems are always identifiable. The separate uniform-parity controls cover all n=2 through 10 and pass 9,216 marginal cell comparisons. These are exhaustive finite synthetic counts, not empirical prevalence estimates. The general theorems do not depend on enumeration.

    python verify.py > fresh.json
    diff receipt.json fresh.json
    sha256sum -c SHA256SUMS

## 6. Standing and relationship to the research estate

Positive result: the evidence can be exactly correct yet insufficient to identify a global consequence. The theorem provides an exact ambiguity interval, an optimal worst-case uncertainty bound, and a necessary-and-sufficient criterion for when a statistic is determined. This complements S3's shared-witness requirement and S5's distinction between unique and ambiguous consequences. A system must not promote an unresolved global conclusion as established solely because its incomplete observations agree.

The underlying parity construction and Boolean Fourier basis are established mathematics; the analysis is a scoped constructive examination, not a claim to have discovered them. For background see Ryan O'Donnell, *Analysis of Boolean Functions*, lecture notes (https://www.cs.cmu.edu/~odonnell/boolean-analysis/lecture2.pdf), and the discussion of parity independence in *Harmonic analysis of Boolean networks: determinative power and perturbations* (https://pmc.ncbi.nlm.nih.gov/articles/PMC3748841/). These are background references, not independent reviews of this package.

Proof Before Power.
