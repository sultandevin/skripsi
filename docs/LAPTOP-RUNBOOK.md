# Laptop runbook: official E1 to E5 runs

This guide is a step-by-step recipe for rerunning the thesis experiments (E1 to E5) on a Windows/WSL laptop. Open it when you want to reproduce the raw result files yourself or compare your laptop timings against the earlier cloud run.

Goal: rerun the frozen experiments (locked code, rules, and random seeds) on your laptop so the main results come
from a machine you control. The cloud run (`results/final-1`, Dec 22) becomes
the second machine. Same seed (starting number for generating graphs), so the synthetic decisions should match it
exactly and only timings should differ.

## 0. Once: install (WSL Ubuntu)

| Need | Check | If missing |
| --- | --- | --- |
| Go 1.25 or newer | `go version` | install from go.dev/dl into WSL |
| gcc (C compiler needed because SQLite in the demo app uses CGO, Go's bridge to C) | `gcc --version` | `sudo apt install build-essential` |
| Python 3 | `python3 --version` | `sudo apt install python3` |
| Docker Desktop with WSL integration on (E5 only) | `docker version` | Docker Desktop, Settings, Resources, WSL integration |
| TeX Live (already set up per README) | `latexmk -v` | see README |

Clone both repos inside the WSL home folder, not under `/mnt/c`.

```sh
cd ~ && git clone https://github.com/sultandevin/porv && git clone https://github.com/sultandevin/skripsi
cd ~/porv && git checkout conformance-verifier
cd ~/skripsi && git checkout bab4-hasil
```

## 1. E1 to E4 (about 5 minutes in total)

**In plain words:** These commands compile the checker and the four-service demo shop, run the synthetic graph tests (E1 to E3), run 300 fresh orders on the local demo shop (E4), and generate the summary reports. At the end, you check that the synthetic decision files match the earlier cloud run byte for byte.

```sh
cd ~/porv
go test ./...
go build -o bin/porv ./cmd/porv
go build -o bin/conformance-eval ./cmd/conformance-eval
CGO_ENABLED=1 go build -o bin/shop-demo ./cmd/shop-demo
OUT=~/thesis-results/laptop-1
mkdir -p $OUT && git rev-parse HEAD > $OUT/porv-commit.txt && cp experiments/manifest-final.json $OUT/

# E1-E3: about 10 s of compute
./bin/conformance-eval --manifest experiments/manifest-final.json --out $OUT/synthetic

# E4: 300 fresh app runs, about 1 minute on a local disk
./bin/shop-demo batch --runs 30 --output $OUT/e4 --latency-ms 5,20 --offsets-ms 0,100,1000,300000 --resolution-ms 1

# Reports: about 1 minute (the bootstrap is the slow part)
python3 -I experiments/analysis/analyze.py $OUT/synthetic
python3 -I experiments/analysis/analyze.py $OUT/e4
```

Cross-check with the cloud run: `suite.csv` and `decisions.csv` should be
byte-identical to the Dec 22 files, because generation is seeded. Timing
files will differ.

```sh
cmp $OUT/synthetic/decisions.csv <cloud copy>/synthetic/decisions.csv && echo same decisions
```

## 2. E5: OpenTelemetry Demo (roughly 1 to 1.5 hours for 30 orders, not yet timed)

**In plain words:** This step runs 30 single orders through the third-party OpenTelemetry Demo shop, resetting the containers between orders so each recording stays isolated. Afterward, the evaluation script edits copies of those recordings to simulate shifted clocks and missing events, then checks how each verifier reacts.

One-time setup, from `experiments/otel-pilot/README.md` (clone the pinned demo
into `.research/opentelemetry-demo`, `prepare_client.py`,
`apply_checkpoints.py`, the checkout `go build`, and the two `docker build`
commands for the `checkpoints-v3` images).

```sh
cd ~/skripsi
experiments/e5/run_orders.sh 30          # one fresh broker per order; stops at the first failure
python3 -I experiments/e5/evaluate_e5.py --porv ~/porv/bin/porv \
  --out ~/thesis-results/laptop-1/e5 $(cat .research/otel-pilot/e5-runs.txt)
```

Each order is reset, started, submitted, closed with `close_run.py` and torn
down. My estimate is 2 to 3 minutes per order, mostly container startup.
`evaluate_e5.py` derives, per order, the clock-shift variants (accounting
shifted ±100 ms, ±1 s, ±5 min) and two telemetry-loss variants (copies with a recorded event removed), and runs all
five strategies. `run_orders.sh` was written without Docker access, so watch
the first order and stop if anything looks off. If time is short, 10 orders
is enough: E5 is descriptive integration evidence, not a statistical test.

## 3. Rebuild Bab IV

```sh
cd ~/skripsi
make skripsi-tables RESULTS=~/thesis-results/laptop-1
make skripsi
```

Then edit by hand only the machine, the date and the E5 text in §4.2 and
§4.7, and add `\input{tables/tab-e5}` in a table in §4.7.

## Windows and WSL catches

- Keep repos and results in the WSL filesystem. On `/mnt/c`, E4 and Docker
  bind mounts (Windows folders mounted into WSL or shared with containers) get many times slower (E4 took 6.5 min on a slow mount versus
  about 1 min on local disk in the cloud run).
- Plug the laptop in, switch off battery saver and sleep, and close heavy
  apps before E3 timing and the E5 loop. Note the power mode in §4.2.
- After the laptop sleeps, the WSL clock can drift. Run `wsl --shutdown` from
  Windows before starting, so timestamps start correct.
- Clone inside WSL, not with Windows Git, so `run_orders.sh` keeps Unix line
  endings (Linux-style line breaks; otherwise: "bad interpreter").
- Give Docker Desktop at least 4 GB of memory; the pilot stack used about
  765 MiB, plus image builds.
