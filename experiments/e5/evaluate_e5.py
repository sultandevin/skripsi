#!/usr/bin/env python3
"""Evaluate closed OpenTelemetry Demo runs (E5) with porv conform.

Usage:
  python3 -I experiments/e5/evaluate_e5.py --porv <path to porv binary> \
      --out <results dir> <run-dir> [<run-dir> ...]

Each run directory must hold business-events.json written by
check_business_events.py and, after close_run.py, completeness-checks.json.
For every run this writes a normalized trace and derived variants, then runs
every strategy:

  base                    the closed projection as recorded
  shift-acc-{+,-}{100ms,1s,5min}
                          accounting timestamps shifted; events and edges kept
  loss-processed, loss-client
                          one checkpoint removed and completeness revoked

Edges: explicit porv.predecessors plus consecutive checkpoint events within one
span (the exporter preserves span-event order). Timestamps are nanoseconds.
Output: <out>/e5.csv and <out>/traces/<run>/<variant>.json.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

MODEL = Path(__file__).with_name("model.yaml")
SHIFTS = {"100ms": 100_000_000, "1s": 1_000_000_000, "5min": 300_000_000_000}
RESOLUTION_NS = 1_000_000


def normalize(projection):
    events = []
    for e in projection["events"]:
        preds = e.get("predecessors") or []
        if isinstance(preds, str):
            preds = [preds]
        events.append({
            "id": e["id"], "type": e["type"], "service": e.get("service") or "unknown",
            "traceId": e["traceId"], "spanId": e["spanId"],
            "correlation": {k: v for k, v in e["correlation"].items() if v is not None},
            "timestamp": str(e["timestamp"]), "predecessors": list(preds),
        })
    by_span = {}
    for e in events:
        by_span.setdefault((e["traceId"], e["spanId"]), []).append(e)
    for group in by_span.values():
        group.sort(key=lambda e: int(e["id"].rsplit(":", 1)[1]))
        for prev, cur in zip(group, group[1:]):
            if prev["id"] not in cur["predecessors"]:
                cur["predecessors"].append(prev["id"])
    return {"complete": bool(projection.get("complete")), "events": events}


def variants(trace):
    out = {"base": (trace, 0)}
    for name, ns in SHIFTS.items():
        for sign in ("+", "-"):
            t = json.loads(json.dumps(trace))
            for e in t["events"]:
                if e["service"] == "accounting":
                    e["timestamp"] = str(int(e["timestamp"]) + (ns if sign == "+" else -ns))
            out[f"shift-acc-{sign}{name}"] = (t, ns)
    for name, kind in (("loss-processed", "order.accounting.processed"), ("loss-client", "order.publish.client_succeeded")):
        t = json.loads(json.dumps(trace))
        t["events"] = [e for e in t["events"] if e["type"] != kind]
        t["complete"] = False
        out[name] = (t, 0)
    return out


def conform(porv, trace_path, strategy, bound=None):
    cmd = [porv, "conform", "--model", str(MODEL), "--trace", str(trace_path), "--strategy", strategy, "--format", "json"]
    if strategy == "existential":
        cmd[cmd.index("--strategy"):cmd.index("--strategy") + 2] = []
    if bound is not None:
        cmd += ["--bound-ns", str(bound), "--k", "1"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 2:
        return "input-error", r.stderr.strip()
    body = json.loads(r.stdout)
    wf = body["workflows"][0] if body["workflows"] else {}
    return body["status"], wf.get("reason", "no correlated workflow")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--porv", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args()
    out = Path(a.out)
    (out / "traces").mkdir(parents=True, exist_ok=True)
    rows = []
    for run in map(Path, a.runs):
        projection = json.loads((run / "business-events.json").read_text())
        checks = run / "completeness-checks.json"
        closed = checks.exists() and json.loads(checks.read_text()).get("status") != "inconclusive"
        trace = normalize(projection)
        tdir = out / "traces" / run.name
        tdir.mkdir(parents=True, exist_ok=True)
        for name, (t, shift) in variants(trace).items():
            path = tdir / f"{name}.json"
            path.write_text(json.dumps(t, indent=1) + "\n")
            expected = "compatible" if t["complete"] else "inconclusive"
            for strategy in ("existential", "multitrace", "topological", "timestamp", "interval"):
                bound = shift + RESOLUTION_NS if strategy == "interval" else None
                verdict, reason = conform(a.porv, path, strategy, bound)
                rows.append([run.name, closed, trace["complete"], name, shift, strategy, expected, verdict, reason])
    with open(out / "e5.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run", "closure_found", "complete", "variant", "shift_ns", "strategy", "expected", "verdict", "reason"])
        w.writerows(rows)
    bad = [r for r in rows if r[5] == "existential" and r[7] != r[6]]
    print(f"{len(a.runs)} runs, {len(rows)} decisions, {len(bad)} existential verdicts differ from the expected label -> {out / 'e5.csv'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
