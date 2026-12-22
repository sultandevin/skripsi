# Conformance experiment report

Run: `e4`

## E4 controlled application

300 fresh executions, 0 execution failures. The ledger oracle agreed with the scenario design on 300 of 300 executions.

Existential verdict equals the enumeration label on 1290 of 1290 observations, all variants included.

### Verdicts per scenario (base variant, interval k = 1)

| Scenario | App fault | existential | multitrace | topological | timestamp | interval | prerequisite |
| --- | --- | --- | --- | --- | --- | --- | --- |
| s1-sequential | false | acc 30 | acc 30 | acc 30 | acc 30 | acc 30 | acc 30 |
| s11-retry | false | acc 30 | acc 30 | acc 30 | acc 30 | acc 19, abs 11 | acc 30 |
| s11-retry-early-shipping | true | rej 30 | acc 30 | rej 30 | rej 30 | rej 30 | rej 30 |
| s11-retry-out-of-order | true | rej 30 | rej 30 | rej 30 | rej 30 | rej 25, abs 5 | acc 30 |
| s2-concurrent | false | acc 30 | acc 30 | acc 30 | acc 30 | acc 20, abs 10 | acc 30 |
| s4-early-shipping | true | rej 30 | acc 30 | rej 30 | rej 30 | rej 30 | rej 30 |
| s5-missing-payment | true | rej 30 | rej 30 | rej 30 | rej 30 | rej 17, abs 13 | rej 30 |
| s6-duplicate-shipping | true | rej 30 | rej 30 | rej 30 | rej 30 | rej 19, abs 11 | rej 30 |
| s7-unordered-prerequisite | true | acc 30 | acc 30 | acc 12, rej 18 | rej 30 | rej 30 | rej 30 |
| s8-telemetry-loss | false | abs 30 | abs 30 | abs 30 | abs 30 | abs 30 | abs 30 |

### Application-fault detection (alarm = incompatible)

| Strategy | TP | FP | FN | TN | Abstain | Coverage | FPR [95% CI] | FNR [95% CI] |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| existential | 150 | 0 | 30 | 90 | 30 | 0.900 | 0.000 [0.000, 0.040] | 0.167 [0.115, 0.229] |
| multitrace | 90 | 0 | 90 | 90 | 30 | 0.900 | 0.000 [0.000, 0.040] | 0.500 [0.425, 0.575] |
| topological | 168 | 0 | 12 | 90 | 30 | 0.900 | 0.000 [0.000, 0.040] | 0.067 [0.035, 0.114] |
| timestamp | 180 | 0 | 0 | 90 | 30 | 0.900 | 0.000 [0.000, 0.040] | 0.000 [0.000, 0.020] |
| interval | 151 | 0 | 0 | 69 | 80 | 0.733 | 0.000 [0.000, 0.052] | 0.000 [0.000, 0.024] |
| prerequisite | 150 | 0 | 30 | 90 | 30 | 0.900 | 0.000 [0.000, 0.040] | 0.167 [0.115, 0.229] |

### Planned McNemar tests on application labels (exact, two-sided, Holm over 10)

| Comparator | App class | Eligible | Excluded | Only existential correct | Only comparator correct | p | p (Holm) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| multitrace | correct | 90 | 30 | 0 | 0 | 1.0000 | 1.0000 |
| multitrace | faulty | 180 | 0 | 60 | 0 | 0.0000 | 0.0000 |
| topological | correct | 90 | 30 | 0 | 0 | 1.0000 | 1.0000 |
| topological | faulty | 180 | 0 | 0 | 18 | 0.0000 | 0.0001 |
| timestamp | correct | 90 | 30 | 0 | 0 | 1.0000 | 1.0000 |
| timestamp | faulty | 180 | 0 | 0 | 30 | 0.0000 | 0.0000 |
| interval | correct | 69 | 51 | 0 | 0 | 1.0000 | 1.0000 |
| interval | faulty | 151 | 29 | 0 | 30 | 0.0000 | 0.0000 |
| prerequisite | correct | 90 | 30 | 0 | 0 | 1.0000 | 1.0000 |
| prerequisite | faulty | 180 | 0 | 30 | 30 | 1.0000 | 1.0000 |

### Interval comparator risk and coverage on application labels

| Shift (ms) | k | Inputs | Decided | Coverage | Risk |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 300 | 270 | 0.900 | 0.000 |
| 0 | 0.5 | 300 | 241 | 0.803 | 0.000 |
| 0 | 1 | 300 | 220 | 0.733 | 0.000 |
| 0 | 2 | 300 | 189 | 0.630 | 0.000 |
| 100 | 0 | 300 | 270 | 0.900 | 0.333 |
| 100 | 0.5 | 300 | 29 | 0.097 | 0.000 |
| 100 | 1 | 300 | 0 | 0.000 | undefined |
| 100 | 2 | 300 | 0 | 0.000 | undefined |
| 1000 | 0 | 300 | 270 | 0.900 | 0.333 |
| 1000 | 0.5 | 300 | 30 | 0.100 | 0.000 |
| 1000 | 1 | 300 | 0 | 0.000 | undefined |
| 1000 | 2 | 300 | 0 | 0.000 | undefined |
| 300000 | 0 | 300 | 270 | 0.900 | 0.333 |
| 300000 | 0.5 | 300 | 30 | 0.100 | 0.000 |
| 300000 | 1 | 300 | 0 | 0.000 | undefined |
| 300000 | 2 | 300 | 0 | 0.000 | undefined |

