# Conformance experiment report

Run: `synthetic`

## E1 small-graph correctness

1400 graphs (n <= 8), 0 disagreements between the search (with and without local check), the enumeration oracle and the ideal-counting oracle. No abstentions are allowed in this suite.

## E2 decisions against the existential label

Positive class: model-incompatible. Primary profile: no clock offset, interval k = 1. Units are base graphs; derived clock variants are listed separately and are not independent.

| Strategy | Class | Inputs | TP | FP | FN | TN | Abstain | Coverage | FPR [95% CI] | FNR [95% CI] |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| existential | all | 450 | 0 | 0 | 0 | 450 | 0 | 1.000 | 0.000 [0.000, 0.008] | undefined [undefined, undefined] |
| existential | all classes | 1200 | 450 | 0 | 0 | 750 | 0 | 1.000 | 0.000 [0.000, 0.005] | 0.000 [0.000, 0.008] |
| existential | mixed | 300 | 0 | 0 | 0 | 300 | 0 | 1.000 | 0.000 [0.000, 0.012] | undefined [undefined, undefined] |
| existential | none | 450 | 450 | 0 | 0 | 0 | 0 | 1.000 | undefined [undefined, undefined] | 0.000 [0.000, 0.008] |
| existential_nolocal | all | 450 | 0 | 0 | 0 | 450 | 0 | 1.000 | 0.000 [0.000, 0.008] | undefined [undefined, undefined] |
| existential_nolocal | all classes | 1200 | 450 | 0 | 0 | 750 | 0 | 1.000 | 0.000 [0.000, 0.005] | 0.000 [0.000, 0.008] |
| existential_nolocal | mixed | 300 | 0 | 0 | 0 | 300 | 0 | 1.000 | 0.000 [0.000, 0.012] | undefined [undefined, undefined] |
| existential_nolocal | none | 450 | 450 | 0 | 0 | 0 | 0 | 1.000 | undefined [undefined, undefined] | 0.000 [0.000, 0.008] |
| interval | all | 450 | 0 | 0 | 0 | 177 | 273 | 0.393 | 0.000 [0.000, 0.021] | undefined [undefined, undefined] |
| interval | all classes | 1200 | 173 | 55 | 0 | 224 | 748 | 0.377 | 0.197 [0.152, 0.249] | 0.000 [0.000, 0.021] |
| interval | mixed | 300 | 0 | 55 | 0 | 47 | 198 | 0.340 | 0.539 [0.438, 0.638] | undefined [undefined, undefined] |
| interval | none | 450 | 173 | 0 | 0 | 0 | 277 | 0.384 | undefined [undefined, undefined] | 0.000 [0.000, 0.021] |
| interval k=0 offset=0 | all classes | 1200 | 444 | 152 | 6 | 598 | 0 | 1.000 | 0.203 [0.174, 0.233] | 0.013 [0.005, 0.029] |
| interval k=0 offset=100000 | all classes | 1200 | 433 | 169 | 17 | 581 | 0 | 1.000 | 0.225 [0.196, 0.257] | 0.038 [0.022, 0.060] |
| interval k=0 offset=1000000 | all classes | 1200 | 433 | 177 | 17 | 573 | 0 | 1.000 | 0.236 [0.206, 0.268] | 0.038 [0.022, 0.060] |
| interval k=0 offset=300000000 | all classes | 1200 | 443 | 167 | 7 | 583 | 0 | 1.000 | 0.223 [0.193, 0.254] | 0.016 [0.006, 0.032] |
| interval k=0.5 offset=0 | all classes | 1200 | 275 | 88 | 1 | 373 | 463 | 0.614 | 0.191 [0.156, 0.230] | 0.004 [0.000, 0.020] |
| interval k=0.5 offset=100000 | all classes | 1200 | 96 | 6 | 2 | 100 | 996 | 0.170 | 0.057 [0.021, 0.119] | 0.020 [0.002, 0.072] |
| interval k=0.5 offset=1000000 | all classes | 1200 | 104 | 7 | 0 | 99 | 990 | 0.175 | 0.066 [0.027, 0.131] | 0.000 [0.000, 0.035] |
| interval k=0.5 offset=300000000 | all classes | 1200 | 107 | 5 | 0 | 107 | 981 | 0.182 | 0.045 [0.015, 0.101] | 0.000 [0.000, 0.034] |
| interval k=1 offset=0 | all classes | 1200 | 173 | 55 | 0 | 224 | 748 | 0.377 | 0.197 [0.152, 0.249] | 0.000 [0.000, 0.021] |
| interval k=1 offset=100000 | all classes | 1200 | 59 | 1 | 0 | 63 | 1077 | 0.102 | 0.016 [0.000, 0.084] | 0.000 [0.000, 0.061] |
| interval k=1 offset=1000000 | all classes | 1200 | 66 | 1 | 0 | 64 | 1069 | 0.109 | 0.015 [0.000, 0.083] | 0.000 [0.000, 0.054] |
| interval k=1 offset=300000000 | all classes | 1200 | 58 | 1 | 0 | 66 | 1075 | 0.104 | 0.015 [0.000, 0.080] | 0.000 [0.000, 0.062] |
| interval k=2 offset=0 | all classes | 1200 | 92 | 21 | 0 | 107 | 980 | 0.183 | 0.164 [0.105, 0.240] | 0.000 [0.000, 0.039] |
| interval k=2 offset=100000 | all classes | 1200 | 34 | 0 | 0 | 32 | 1134 | 0.055 | 0.000 [0.000, 0.109] | 0.000 [0.000, 0.103] |
| interval k=2 offset=1000000 | all classes | 1200 | 32 | 0 | 0 | 27 | 1141 | 0.049 | 0.000 [0.000, 0.128] | 0.000 [0.000, 0.109] |
| interval k=2 offset=300000000 | all classes | 1200 | 36 | 0 | 0 | 35 | 1129 | 0.059 | 0.000 [0.000, 0.100] | 0.000 [0.000, 0.097] |
| multitrace | all | 450 | 0 | 0 | 0 | 450 | 0 | 1.000 | 0.000 [0.000, 0.008] | undefined [undefined, undefined] |
| multitrace | all classes | 1200 | 332 | 0 | 118 | 750 | 0 | 1.000 | 0.000 [0.000, 0.005] | 0.262 [0.222, 0.305] |
| multitrace | mixed | 300 | 0 | 0 | 0 | 300 | 0 | 1.000 | 0.000 [0.000, 0.012] | undefined [undefined, undefined] |
| multitrace | none | 450 | 332 | 0 | 118 | 0 | 0 | 1.000 | undefined [undefined, undefined] | 0.262 [0.222, 0.305] |
| timestamp | all | 450 | 0 | 5 | 0 | 445 | 0 | 1.000 | 0.011 [0.004, 0.026] | undefined [undefined, undefined] |
| timestamp | all classes | 1200 | 444 | 152 | 6 | 598 | 0 | 1.000 | 0.203 [0.174, 0.233] | 0.013 [0.005, 0.029] |
| timestamp | mixed | 300 | 0 | 147 | 0 | 153 | 0 | 1.000 | 0.490 [0.432, 0.548] | undefined [undefined, undefined] |
| timestamp | none | 450 | 444 | 0 | 6 | 0 | 0 | 1.000 | undefined [undefined, undefined] | 0.013 [0.005, 0.029] |
| timestamp offset=0 | all classes | 1200 | 444 | 152 | 6 | 598 | 0 | 1.000 | 0.203 [0.174, 0.233] | 0.013 [0.005, 0.029] |
| timestamp offset=100000 | all classes | 1200 | 433 | 169 | 17 | 581 | 0 | 1.000 | 0.225 [0.196, 0.257] | 0.038 [0.022, 0.060] |
| timestamp offset=1000000 | all classes | 1200 | 433 | 177 | 17 | 573 | 0 | 1.000 | 0.236 [0.206, 0.268] | 0.038 [0.022, 0.060] |
| timestamp offset=300000000 | all classes | 1200 | 443 | 167 | 7 | 583 | 0 | 1.000 | 0.223 [0.193, 0.254] | 0.016 [0.006, 0.032] |
| topological | all | 450 | 0 | 0 | 0 | 450 | 0 | 1.000 | 0.000 [0.000, 0.008] | undefined [undefined, undefined] |
| topological | all classes | 1200 | 450 | 145 | 0 | 605 | 0 | 1.000 | 0.193 [0.166, 0.223] | 0.000 [0.000, 0.008] |
| topological | mixed | 300 | 0 | 145 | 0 | 155 | 0 | 1.000 | 0.483 [0.426, 0.541] | undefined [undefined, undefined] |
| topological | none | 450 | 450 | 0 | 0 | 0 | 0 | 1.000 | undefined [undefined, undefined] | 0.000 [0.000, 0.008] |

## E2 paired comparison with the existential verifier

Exact two-sided McNemar on jointly decided pairs (Holm over these comparisons; exploratory on synthetic labels, the confirmatory tests are on application labels). Error difference is comparator minus existential over all inputs with a paired stratified cluster bootstrap (10,000 replicates, seed 20261222).

| Comparator | Eligible | Excluded | Only existential correct | Only comparator correct | p (Holm) | Error difference [95% CI] |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| multitrace | 1200 | 0 | 118 | 0 | 0.0000 | 0.098 [0.086, 0.111] |
| topological | 1200 | 0 | 145 | 0 | 0.0000 | 0.121 [0.107, 0.135] |
| timestamp | 1200 | 0 | 158 | 0 | 0.0000 | 0.132 [0.117, 0.147] |
| interval | 452 | 748 | 55 | 0 | 0.0000 | 0.046 [0.036, 0.057] |

## E3 scaling (core verification time, per-unit medians)

| Strategy | w | n | Units | Median µs | p95 µs | Median configs | Max configs | Cutoffs | Coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| existential | 1 | 4 | 60 | 3.2 | 4.7 | 8 | 10 | 0 | 1.000 |
| existential | 1 | 8 | 60 | 6.8 | 10.7 | 14 | 18 | 0 | 1.000 |
| existential | 1 | 12 | 60 | 10.4 | 18.0 | 20 | 26 | 0 | 1.000 |
| existential | 1 | 16 | 60 | 13.6 | 23.9 | 26 | 34 | 0 | 1.000 |
| existential | 1 | 20 | 60 | 17.8 | 36.8 | 32 | 42 | 0 | 1.000 |
| existential | 2 | 4 | 90 | 4.8 | 6.4 | 11 | 21 | 0 | 1.000 |
| existential | 2 | 8 | 90 | 10.0 | 19.8 | 19 | 85 | 0 | 1.000 |
| existential | 2 | 12 | 90 | 14.9 | 43.0 | 27 | 185 | 0 | 1.000 |
| existential | 2 | 16 | 90 | 14.8 | 63.2 | 35 | 323 | 0 | 1.000 |
| existential | 2 | 20 | 90 | 25.1 | 116.0 | 43 | 530 | 0 | 1.000 |
| existential | 4 | 4 | 90 | 4.4 | 12.5 | 13 | 52 | 0 | 1.000 |
| existential | 4 | 8 | 90 | 9.2 | 52.5 | 21 | 309 | 0 | 1.000 |
| existential | 4 | 12 | 90 | 16.2 | 228.0 | 29 | 1020 | 0 | 1.000 |
| existential | 4 | 16 | 90 | 20.8 | 536.0 | 38 | 2788 | 0 | 1.000 |
| existential | 4 | 20 | 90 | 24.4 | 1210.2 | 45 | 5692 | 0 | 1.000 |
| existential_nolocal | 1 | 4 | 60 | 1.4 | 1.7 | 5 | 5 | 0 | 1.000 |
| existential_nolocal | 1 | 8 | 60 | 2.8 | 3.7 | 9 | 9 | 0 | 1.000 |
| existential_nolocal | 1 | 12 | 60 | 3.1 | 5.3 | 13 | 13 | 0 | 1.000 |
| existential_nolocal | 1 | 16 | 60 | 4.2 | 7.1 | 17 | 17 | 0 | 1.000 |
| existential_nolocal | 1 | 20 | 60 | 5.3 | 9.3 | 21 | 21 | 0 | 1.000 |
| existential_nolocal | 2 | 4 | 90 | 1.6 | 2.7 | 6 | 15 | 0 | 1.000 |
| existential_nolocal | 2 | 8 | 90 | 3.7 | 12.4 | 9 | 79 | 0 | 1.000 |
| existential_nolocal | 2 | 12 | 90 | 6.1 | 35.4 | 16 | 202 | 0 | 1.000 |
| existential_nolocal | 2 | 16 | 90 | 5.5 | 51.7 | 17 | 369 | 0 | 1.000 |
| existential_nolocal | 2 | 20 | 90 | 10.1 | 98.6 | 24 | 508 | 0 | 1.000 |
| existential_nolocal | 4 | 4 | 90 | 1.1 | 7.4 | 5 | 44 | 0 | 1.000 |
| existential_nolocal | 4 | 8 | 90 | 3.3 | 50.3 | 11 | 297 | 0 | 1.000 |
| existential_nolocal | 4 | 12 | 90 | 5.5 | 214.3 | 14 | 1004 | 0 | 1.000 |
| existential_nolocal | 4 | 16 | 90 | 7.4 | 602.2 | 19 | 2768 | 0 | 1.000 |
| existential_nolocal | 4 | 20 | 90 | 9.3 | 1035.4 | 21 | 5668 | 0 | 1.000 |
| multitrace | 1 | 4 | 60 | 2.0 | 3.1 | 5 | 5 | 0 | 1.000 |
| multitrace | 1 | 8 | 60 | 4.0 | 5.6 | 9 | 9 | 0 | 1.000 |
| multitrace | 1 | 12 | 60 | 5.1 | 7.7 | 13 | 13 | 0 | 1.000 |
| multitrace | 1 | 16 | 60 | 6.1 | 10.6 | 17 | 17 | 0 | 1.000 |
| multitrace | 1 | 20 | 60 | 8.2 | 13.5 | 21 | 21 | 0 | 1.000 |
| multitrace | 2 | 4 | 90 | 2.2 | 4.2 | 7 | 17 | 0 | 1.000 |
| multitrace | 2 | 8 | 90 | 6.0 | 18.1 | 14 | 91 | 0 | 1.000 |
| multitrace | 2 | 12 | 90 | 8.3 | 46.7 | 16 | 217 | 0 | 1.000 |
| multitrace | 2 | 16 | 90 | 9.2 | 77.8 | 17 | 380 | 0 | 1.000 |
| multitrace | 2 | 20 | 90 | 13.1 | 150.9 | 30 | 651 | 0 | 1.000 |
| multitrace | 4 | 4 | 90 | 1.5 | 7.6 | 5 | 44 | 0 | 1.000 |
| multitrace | 4 | 8 | 90 | 4.4 | 58.6 | 13 | 391 | 0 | 1.000 |
| multitrace | 4 | 12 | 90 | 7.4 | 334.4 | 13 | 1359 | 0 | 1.000 |
| multitrace | 4 | 16 | 90 | 9.6 | 1035.5 | 18 | 4173 | 0 | 1.000 |
| multitrace | 4 | 20 | 90 | 13.5 | 3605.1 | 21 | 8813 | 0 | 1.000 |
