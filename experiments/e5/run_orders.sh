#!/usr/bin/env bash
# Run N isolated, closed OpenTelemetry Demo orders for E5, one fresh broker
# each, using the v3 pilot scripts. Prerequisites (once): the pinned checkout
# in .research/opentelemetry-demo, prepare_client.py, apply_checkpoints.py and
# the two docker build commands in experiments/otel-pilot/README.md.
# Not yet tested end to end: written without Docker access. Stop on the first
# failure and inspect that run directory before continuing.
set -euo pipefail
N="${1:-30}"
FLUSH="${FLUSH_SECONDS:-15}"
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
C=.research/otel-pilot/compose.instrumented.json
P=experiments/otel-pilot
LIST=.research/otel-pilot/e5-runs.txt
for i in $(seq 1 "$N"); do
  echo "== E5 order $i of $N"
  python3 "$P/reset.py"
  python3 "$P/configure_instrumented.py"
  docker compose -f "$C" up -d --no-build
  for _ in $(seq 1 90); do
    checkout_up="$(docker inspect -f '{{.State.Running}}' porv-otel-pilot-checkout-1 2>/dev/null || true)"
    accounting_up="$(docker inspect -f '{{.State.Running}}' porv-otel-pilot-accounting-1 2>/dev/null || true)"
    if [ "$checkout_up" = "true" ] && [ "$accounting_up" = "true" ]; then break; fi
    sleep 2
  done
  sleep "${WARMUP_SECONDS:-20}"
  run="$(python3 "$P/run_order.py" | tail -n 1 | python3 -c 'import json,sys; print(json.load(sys.stdin)["run_directory"])')"
  sleep "$FLUSH"
  python3 "$P/inspect_run.py" "$run" > /dev/null
  python3 "$P/check_business_events.py" "$run" > /dev/null
  python3 "$P/close_run.py" "$run"
  echo "$run" >> "$LIST"
  docker compose -f "$C" unpause checkout accounting || true
  docker compose -f "$C" down
done
echo "Run directories are listed in $LIST"
