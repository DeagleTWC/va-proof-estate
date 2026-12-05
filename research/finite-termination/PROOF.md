# Finite Termination of Constrained Mathematical Systems

**Mathematics Record 015 · Edition 1.0 · 5 December 2026 · V.A. Proof Estate**

Cross-corollary 05 connects the admission conditions in [Consequence Signature Calculus](../../consequence-signature-calculus.html) and the exact candidate gate in [Perfect Cuboid, Bank 17](../perfect-cuboid/PROOF.md) to classical ranking-function termination mathematics. The theorem concerns a declared transition relation, not a claim that those source models already possess a universal decreasing rank.

## 1. Definitions and obligations

Let S be a set of states, I⊆S an initial set, D⊆S a declared admissible domain and → a transition relation. A transition is an admitted movement, not merely a proposal. Let H⊆D be a set of accepted terminal states. Assume I⊆D; every admitted successor of a reachable state stays in D; accepted terminals have no outgoing transitions; every reachable state outside H has at least one admitted successor. An execution is a path from I. A maximal execution either has infinitely many steps or is finite and cannot be extended. A finite stop outside H is an unaccepted deadlock, not a successful resolution. Correctness of the terminal disposition is a separate mathematical obligation: a state in H must actually satisfy the specified output predicate, including any required refusal or resolution proof.

## 2. Theorem 1 — natural-number descent

Suppose R:D→{0,1,2,...} and for every admitted transition from a reachable state, x→y implies R(y)<R(x). Then every path from x₀∈I has at most R(x₀) transitions. Under the obligations in Section 1, every maximal path ends in H.

Proof. Each transition reduces the integer by at least one. Inductively R(x_j)≤R(x₀)−j. Since R is nonnegative, j≤R(x₀). An infinite path is impossible. A finite maximal path ends at a state without a successor, which must be in H by the assumed nonterminal progress condition. The domain remains admissible by the closure hypothesis. If each terminal has a proved correct disposition, every maximal execution therefore yields a correct resolution in the declared domain. This is a conditional theorem: the hypotheses, including terminal correctness, must be established for the application.

More generally, a strictly decreasing map into a well-founded ordered set precludes infinite admitted paths. Without a natural-number bound it need not give a uniform finite step bound. A finite terminal may have positive rank; zero rank is sufficient to exclude successors, not necessary for terminal status.

## 3. Theorem 2 — exact finite graph characterization and least rank

Let V be the nonempty finite reachable vertex set and E all admitted transitions restricted to V. A natural-number rank strictly decreasing on every edge exists if and only if the directed graph (V,E) has no directed cycle, including self-loops.

Necessity: a directed cycle would give a strict chain of inequalities returning to the initial integer, impossible. Sufficiency: in a finite acyclic graph a path cannot repeat a vertex, so it has at most |V|−1 edges. Define L(v) as the maximum number of edges on a path starting at v (including the empty path). For an edge v→w, appending any path from w to that edge shows L(v)≥1+L(w). Thus L is a natural-number rank. Equivalently, L(v)=0 at sinks and L(v)=1+max_{v→w} L(w) elsewhere.

Moreover L is pointwise the least such rank. For any decreasing nonnegative integer rank R and any path of length j from v, R(v)≥j by Theorem 1's inequality. Taking the longest path gives R(v)≥L(v). The rank L achieves that bound, and a longest path attains L(v) steps. Thus for a complete declared finite reachable graph the exact worst-case transition count is L(v). This characterization concerns all admitted paths, not merely a favorable choice of scheduler.

## 4. Corollary — exact finite resolution gate

For a finite reachable graph and accepted terminal set H consisting of sinks, every maximal execution from I is finite and ends in H if and only if (i) the reachable graph is acyclic and (ii) every reachable sink belongs to H. A reachable directed cycle permits an infinite path by repetition; a reachable sink outside H gives a finite maximal path without an accepted disposition. Conversely acyclicity gives termination and the sink condition gives terminal coverage. Correctness of the disposition follows only if the labels in H have separately established semantic correctness.

The certificate for a finite graph can therefore carry closure of its declared reachable domain, a nonnegative integer rank for every vertex, strict descent for every edge, and the accepted terminal condition for every sink. Longest-path ranks provide the minimal numerical bound. Omitting an admitted edge invalidates the inference; a graph abstraction must cover the actual executions to which the conclusion is applied.

## 5. Negative controls and limits

- Preserved invariant without strict descent: a single state with a self-loop preserves any constant invariant but never has to stop.
- Strict decrease in nonnegative real numbers is insufficient: r→r/2 for r>0 permits an infinite execution while decreasing at every step.
- Termination without resolution: a sink labeled outside H is an unaccepted deadlock.
- Termination without a uniform natural-number rank: a root can choose any finite chain of length n for each n≥1. Every maximal path is finite but lengths from the root are unbounded, so no finite integer rank at the root bounds them. A well-founded ordinal rank is possible.

In particular an exact candidate verifier (as in Bank 17) need not be an exhaustive decision procedure. To prove universal nonexistence by descent, the domain coverage, strict progress and correct terminal dispositions must all be established. No such universal cuboid rank is supplied here. No general halting-problem solution is asserted.

## 6. Worked model and replay

Use states 0,1,2,3 with edges 0→1, 0→2, 1→2, 1→3, 2→3, and accepted sink 3. The least ranks are (3,2,1,0). The path 0→1→2→3 attains the three-step bound, and every maximal execution reaches 3.

The standard-library JavaScript verifier performs 10 named checks, examines all 512 directed graphs on three labeled vertices including self-loops, and compares cycle detection with an independent transitive-closure test. It finds 25 acyclic graphs, 487 cyclic graphs, and checks 4096 assignments of accepted-state labels using the sink condition. For the acyclic cases it independently enumerates paths and compares maximum path lengths with computed ranks. Labels of nonsinks are ignored by this model; the accepted terminal set is the labeled subset of sinks. These are finite model checks, not an unrestricted theorem proof by enumeration.

Run `node verify.mjs > fresh.json` and compare `fresh.json` with `receipt.json`.

## 7. Standing

Classical context: [A new look at the automatic synthesis of linear ranking functions](https://doi.org/10.1016/J.IC.2012.03.003). The original public V.A. records are unchanged. This is a classical conditional resolution theorem, an exact finite-graph characterization, and an explicit certificate discipline. No claim of priority, authenticated protected NEW K execution, independent referee disposition or unrestricted conjecture resolution is made.

Proof Before Power.
