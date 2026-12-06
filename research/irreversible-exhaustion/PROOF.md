# Irreversible Exhaustion in Coupled Dynamical Systems

**Mathematics Record 016 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Cross-corollary 06 extends the component debt and no-return mathematics in [Admissibility–Debt Geometry](../../admissibility-debt-geometry.html) and the monitored reserve model in [GRID-K1](../../grid-k1-infrastructure-continuity.html) to a finite collection of coupled components. This is a conditional mathematical result, not a claim about physical cascade prevention or authenticated protected NEW K execution.

## 1. Declared domain

Let I be a nonempty finite index set of N components. For each i∈I fix a finite real threshold B_i and initial debt d_i(0). Along any admitted trajectory let k_i:[0,∞)→[0,∞) be locally integrable, and define

    d_i(t)=d_i(0)+∫_0^t k_i(s)ds,
    X(t)={i∈I : d_i(t)≥B_i},
    τ_i=inf{t≥0 : d_i(t)≥B_i},  inf ∅=+∞.

Rates may be coupled through other component states, shared resources, feedback or switching, provided the realized rates remain nonnegative and locally integrable. No existence, uniqueness, stability or physical validity of a particular coupled evolution is inferred merely from these hypotheses. Thresholds are fixed; no reset or negative debt increment is admitted within the same trajectory.

## 2. Theorem 1 — irreversible exhaustion set

For 0≤s≤t, d_i(t)−d_i(s)=∫_s^t k_i(u)du≥0. Therefore i∈X(s) implies i∈X(t), and X(s)⊆X(t). Each component is absolutely continuous on every finite interval, hence continuous. If τ_i<∞, its threshold set is nonempty, closed in [0,∞), and contains its infimum. Monotonicity then makes this set exactly [τ_i,∞). If τ_i=∞ it is empty.

Thus X(t)={i:τ_i≤t} at every finite t. At any finite first hit with τ_i>0, continuity and the definition of the infimum imply d_i(τ_i)=B_i. At τ_i=0 the initial debt can already exceed the threshold. An exhausted debt coordinate cannot re-enter the strictly admissible reserve region d_i<B_i along the same trajectory. Reallocation can change future rates, but nonnegative increments cannot restore that coordinate. This is debt-coordinate irreversibility, not an assertion that every other state variable or physical process is irreversible.

## 3. Theorem 2 — exact global first-hit law and finite exhaustion events

Let τ*=inf{t≥0 : X(t)≠∅}. Since the threshold sets are [τ_i,∞) or empty, their union has first point min_i τ_i if any τ_i is finite; if all are infinite, the union is empty. Hence

    τ*=min_i τ_i.

The simultaneous-hit case needs no tie-breaking: all components with τ_i=t join X(t) together. Every strict increase of X adds at least one previously unexhausted component. Since |I|=N, there can be at most N−|X(0)| strict changes after time zero. Counting the initial membership as an event if nonempty gives at most N nonempty batches in total. A batch may contain multiple components, and some components may never exhaust. Equivalently the nonnegative integer R(t)=N−|X(t)| decreases strictly at every exhaustion-set increase. This connects the event count to [Record 015](../finite-termination/PROOF.md), but does not bound the number of other dynamical transitions, or prove that all components eventually exhaust.

## 4. Conditional reserve criterion and limitations

The aggregate all-components reserve condition d_i(t)<B_i for every i holds exactly at finite t<τ*. If τ*=∞ it holds at every finite time. If τ*=0 it holds at no nonnegative time. This is a declared all-components threshold criterion, not a theorem that a real network ceases functioning when any component exhausts. A network with redundancy may have a different service predicate.

The result does not establish a finite upper bound on τ*. For example, d(0)=0, B=1, k(t)=exp(−t) gives d(t)=1−exp(−t)<1 at every finite t, despite positive stress and convergence to the threshold. Fixed thresholds and nonnegative rates are substantive hypotheses: with B=1, a debt decreasing from 2 to 0 could leave the exhaustion set; with debt fixed at 2, raising B from 1 to 3 could do the same. Such changes are outside this theorem. A restart, changed threshold or debt reset must be described as a different model or a separately justified transition; the original no-return statement does not cover it.

## 5. Exact three-component example

Use a synthetic schedule with a rate switch at t=2:

| Component | Initial debt | Threshold | Rate before t=2 | Rate after t=2 | First hit |
|---|---:|---:|---:|---:|---|
| A | 0 | 4 | 2 | 0 | 2 |
| B | 1 | 6 | 1 | 3 | 3 |
| C | 0 | 6 | 1 | 0 | ∞ |

At t=2, A reaches debt 4. Its subsequent rate is zero, so its debt remains 4 rather than being erased. B has debt 3 at t=2 and reaches 6 at t=3. C has debt 2 at t=2 and never reaches 6. Therefore X(t)=∅ for 0≤t<2, X(t)={A} for 2≤t<3, and X(t)={A,B} for t≥3. The system first-hit time is 2; there are exactly two strict increases, and the unexhausted-count rank moves 3→2→1. This is an illustrative rate reallocation, not a conservation claim or measured physical network.

## 6. Evidence and reproduction

The standalone BigInt rational verifier calculates first-hit times exactly for the two-segment rate family with switch time 2. It checks 13 named conditions, including initial exhaustion, simultaneous hits, fractional hits, the no-return example, and negative controls for negative stress and an altered hit witness. Across 384 piecewise-constant schedules, it verifies finite hit certificates using exact debt evaluation (initial membership or threshold equality and a strictly earlier subthreshold sample), infinite cases using zero future rate and a subthreshold switch debt, and monotonicity at 33 rational sample times per schedule. The analytical proofs above, not this bounded regression, establish the full stated theorem.

Run `node verify.mjs > fresh.json` and compare with `receipt.json`. No dependencies or floating-point arithmetic are required.

## 7. Standing

The earlier mathematical records are preserved. This conditional extension of elementary monotone-set and first-hitting mathematics is offered for open scientific examination. No priority claim, independent referee disposition, general physical cascade-prevention result or protected NEW K authentication is asserted.

Proof Before Power.
