# Laptop-1 Official Thesis Experiment Run Report (E1–E5)

## RUN TIMESTAMPS (from result files)
- E1 to E4 run: started 2026-12-23T12:57:44Z (from synthetic/environment.json), finished 2026-12-23T13:00:18Z (2026-12-23 20:00:18 +0700, from synthetic/report.md and e4/report.md)
- E5 first order: 2026-12-23T14:27:04Z (run 20261223T142704Z-a98e2a30)
- E5 last order: 2026-12-23T16:34:20Z (run 20261223T163420Z-274da8c1); evaluated 2026-12-23T16:37:04Z (2026-12-23 23:37:04 +0700, from e5/e5.csv)

## 1. STEP STATUS
- Step 1 (Setup): done
- Step 2 (E1 to E4): done
- Step 3 (E5 Setup): done
- Step 4 (One test order): done (after Podman compatibility fixes approved by user)
- Step 5 (Other 29 orders): done

## 2. MACHINE
- CPU: AMD Ryzen AI 7 350 w/ Radeon 860M, 8 physical cores / 16 logical CPUs; RAM: 15 GiB (WSL2), 4.0 GiB swap
- Windows / WSL: Windows 10.0.26300.10253; WSL 3.0.5.0 (kernel 6.18.58.1-microsoft-standard-WSL2, Ubuntu 26.04.1 LTS)
- Power mode: Balanced (GUID 381b4222-f694-41f0-9685-ff5bb260df2e)
- Versions: Go go1.27.5 linux/amd64; Python 3.14.4; GCC 15.2.0; Podman 5.7.0 (~/.local/bin/docker -> /usr/bin/podman, podman-compose 1.5.0)

## 3. COMMITS & HASHES
- porv (conformance-verifier): d6c6d9f066f153ccd9068e06c9f9d5f12b84a447
  - Commit messages rewritten on 2026-12-29; same code (identical tree) is now 8f50a8b9ee2bd8f3b3fbf4f3cdd5f390173d084b
- skripsi (bab4-hasil): ec2d049d9e040757ecaa9ddfff652c771ed43f96 (plus 5 local Podman-compat edits, subsequently committed as 5f2ee5b79edb17cc13e5e4e2eb5e578c66a1fd47)
- suite.csv: 29c44fa38df8d575fb2daaadad2194372b93433b258c4d0fd38b6acfd4dcef90 (MATCH)
- decisions.csv: b78307be978bc8360399920e14237087dfaef161622be5874229ed03b8e62307 (MATCH)

## 4. GO TEST & E1-E4 HEADLINE NUMBERS
- go test ./...: PASS (9/9 test packages ok; 6 packages have no test files)
- E1: 1400 graphs (n<=8), 0 disagreements, 160 skipped (infeasible cell or seed)
- E2 (1200 base graphs, offset=0, k=1): existential TP=450 FP=0 FN=0 TN=750 cov=1.000 (FPR=0.000, FNR=0.000); multitrace FN=118 (FNR=0.262); topological FP=145 (FPR=0.193); timestamp FP=152 FN=6 (FPR=0.203, FNR=0.013); interval k=1 TP=173 FP=55 TN=224 abs=748 cov=0.377 (FPR=0.197)
- E3 timings (existential median/p95 us, 0 cutoffs, cov=1.000):
  - w=1: n4=3.2/4.7, n8=6.8/10.7, n12=10.4/18.0, n16=13.6/23.9, n20=17.8/36.8
  - w=2: n4=4.8/6.4, n8=10.0/19.8, n12=14.9/43.0, n16=14.8/63.2, n20=25.1/116.0
  - w=4: n4=4.4/12.5, n8=9.2/52.5, n12=16.2/228.0, n16=20.8/536.0, n20=24.4/1210.2
  - (n=20 w=4 comparators: existential_nolocal 9.3/1035.4 us; multitrace 13.5/3605.1 us)
- E4: 300/300 fresh executions, 0 failures; ledger oracle agreed 300/300; existential==enumeration 1290/1290. Base (k=1): existential TP=150 FP=0 FN=30 TN=90 abs=30 (cov=0.900, FPR=0.000, FNR=0.167); multitrace TP=90 FN=90; topological TP=168 FN=12; timestamp TP=180 FN=0; interval TP=172 TN=86 abs=42 (cov=0.860); prerequisite TP=150 FN=30.

## 5. E5
- Orders completed: 30 / 30 (2 earlier failed Step 4 attempt dirs preserved in .research/otel-pilot/runs/, excluded from e5-runs.txt)
- Evaluator last line: 30 runs, 1350 decisions, 0 existential verdicts differ from the expected label -> ~/ugm/thesis-results/laptop-1/e5/e5.csv
- Verdicts per variant & strategy (30 runs each; compat=compatible, incomp=incompatible, inconc=inconclusive):
  - base, shift-acc-+100ms, shift-acc--100ms: all 5 strategies compat=30
  - loss-client, loss-processed: all 5 strategies inconc=30
  - shift-acc-+1s, shift-acc-+5min: existential/multitrace/topological/timestamp compat=30; interval inconc=30
  - shift-acc--1s: existential/multitrace/topological compat=30; interval inconc=30; timestamp compat=29, incomp=1
  - shift-acc--5min: existential/multitrace/topological compat=30; interval inconc=30; timestamp incomp=30

## 6. FAILURES (all occurred during initial Setup/Step 4 attempts before fixes; 0 failures in final 30/30 E5 runs)
- Step 3 `python3 experiments/otel-pilot/configure.py`: podman-compose: error: unrecognized arguments: --format json (exit 2). Temporarily used docker-compose v5.8.1 for configure.py, then uninstalled it per user request.
- Step 3 `CGO_ENABLED=0 go -C .research/opentelemetry-demo/src/checkout build ...`: dial tcp 34.144.171.27:443: i/o timeout on storage.googleapis.com for klauspost/compress and pierrec/lz4; resolved with GOPROXY=direct.
- Step 4 try 1 `bash experiments/e5/run_orders.sh 1`: conmon failed: exit status 1 (journalctl: k8s-file doesn't support --log-tag from upstream compose json-file logging tag).
- Step 4 try 2 `bash experiments/e5/run_orders.sh 1`: checkout failed: dial tcp 10.89.1.15:5050: connect: connection refused (checkout binary built with Go 1.27.5 swap-thrashed under upstream 20 MiB cgroup memory limit).
- Step 4 try 3 `bash experiments/e5/run_orders.sh 1`: close_run.py exited 3 (inconclusive: checkout/accounting did not freeze cleanly; Podman sets State.Paused=true, State.Running=false on paused containers).

## 7. DEVIATIONS FROM STEPS
- Pulled ~/.goenv before installing Go 1.27.5; used GOPROXY=direct for Step 3 checkout build (still verified via go.sum).
- With user approval, made 5 minimal Podman-compatibility edits in skripsi: configure_instrumented.py (pop logging, set explicit container_name porv-otel-pilot-<svc>-1, pop checkout 20 MiB deploy cap), reset.py (prefer compose.instrumented.json), inspect_run.py (use docker logs <container>), run_orders.sh (check readiness via docker inspect State.Running instead of compose ps --status), check_completeness.py (check state['paused'] without requiring state['running'] on paused containers). No models, manifests, seeds, or verification logic were changed.
