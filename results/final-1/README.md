# Official results, final-1 (Dec 22, 2026)

porv commit: see porv-commit.txt (branch conformance-verifier, PR #1). Settings: manifest-final.json (seed 2026122206; calibration used seed 1).
Commit messages rewritten on 2026-12-29: 72e36d7 is now 1212bcf9d59e4ba91bd8ccfa3656cf0b9181659c (identical tree).
Machine: 4-core Intel Xeon @ 2.10 GHz, linux/amd64, Go 1.27.5 (synthetic/environment.json).

- synthetic/: E1 (suite.csv), E2 (decisions.csv), E3 (timing.csv), report.md, confusion.csv, paired.csv, scaling.csv
- e4/: e4.csv, report.md, e4_mcnemar.csv, runs/ (300 fresh executions with traces, ledgers, SQLite stores)

Regenerate the tables: python3 -I experiments/analysis/analyze.py <dir>

Headlines
- E1: 1,400 small graphs, 0 disagreements between the search (with and without local check) and both oracles.
- E2: existential 0 errors on 1,200 graphs. Errors among decisions: multitrace FNR 26% (118 of 450 incompatible), topological FPR 48% on mixed graphs, raw timestamp FPR 49% on mixed graphs, interval decides 38% of inputs.
- E3: no cutoffs; max 5,692 configurations (limit 1,000,000); n=20, w=4 median 17.6 µs, p95 820 µs.
- E4: 300 executions, 0 failures; ledger agreed with the design on all 300. Existential: FPR 0/90, FNR 30/180 (all S7, by design). Multitrace misses S4 and S11 early shipping (FNR 50%). Shared host clock, no shift: timestamps catch everything, incl. S7. With any shift (±100 ms to ±5 min): timestamps flag all 90 decided correct runs as faulty; existential unchanged.
- McNemar (Holm over 10): existential beats multitrace on faulty runs (60 vs 0); timestamp (30 vs 0), interval (30 vs 0) and topological (18 vs 0) beat it on faulty runs at shift 0, all from S7; prerequisite ties (30 vs 30); no differences on correct runs.
