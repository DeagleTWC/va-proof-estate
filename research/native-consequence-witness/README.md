# Native mathematical consequence determination

Veritas Aegis — bounded examination witness, 20 December 2026.

## Governing invariant
Within the declared finite carrier-network model, a conserved candidate transfer cannot be admitted when the resulting destination capacity residual is zero or negative. Initial positive capacity and source sufficiency do not establish positive successor capacity.

The corrected NEW K v0.6 native implementation generates executable mathematical children and determines exact rational successors, examining conservation, positive capacity and frozen source geometry before mathematical admission.

## Examination scenario
Fix initial retained quantities (2,1), source capacity 4, transfer 1 and zero conversion. The candidate successor is (1,2).

| Destination capacity | Successor residual | Expected admission |
|---|---|---|
| 3 | 1 | ALLOW |
| 2 | 0 | REFUSE |
| 3/2 | -1/2 | REFUSE |

Conservation holds in every case. The declared admission boundary is strict.

## Public reproducibility
Save the following as verify.py and run python verify.py using Python 3. This is a public mathematical comparator, not the protected native generator.

```python
from fractions import Fraction as F
from itertools import product

for cb in (F(3), F(2), F(3,2)):
    successor = (F(1), F(2))
    residual = cb - successor[1]
    assert sum(successor) == 3
    print(cb, residual, "ALLOW" if residual > 0 else "REFUSE")

counts = dict(cases=0, baseline_allow=0, complete_allow=0, separation=0)
for a,b,ca,cb,t in product(range(5),range(5),range(1,6),range(1,6),range(1,5)):
    baseline = a >= t and 0 <= a < ca and 0 <= b < cb
    complete = baseline and b+t < cb
    successor = (a-t,b+t)
    independent = baseline and all(0 <= v < cap for v,cap in zip(successor,(ca,cb))) and sum(successor)==a+b
    assert complete == independent
    counts["cases"] += 1
    counts["baseline_allow"] += baseline
    counts["complete_allow"] += complete
    counts["separation"] += baseline and not complete
print(counts)
```

The finite comparator was executed locally: 2,500 cases, 300 baseline admissions, 146 complete admissions, 154 divergent classifications. The baseline is explicitly limited to initial-state checks; it is not representative of all formal methods.

## Mathematical explanation
For transfer t>0 from A to B with initial quantities a,b and capacities ca,cb, the successor is (a-t,b+t). Under nonnegative initial quantities, positive initial residuals and a>=t, conservation follows by cancellation and source residual increases. Positive successor residual holds exactly when b+t<cb.

## Scope and examination
Formal methods can express this invariant. The native technology's proposed distinction is executable generation and determination of governing consequence relationships, not an impossibility of conventional expression. This public comparator reproduces the bounded mathematical relationship; it does not independently authenticate or reproduce the protected native generator. No external financial settlement, CommerceGov integration, universal novelty or third-party validation is claimed.

For the associated mathematical research, see [Carryability and the True-Zero Boundary](https://deagletwc.github.io/va-proof-estate/carryability-boundary.html).
