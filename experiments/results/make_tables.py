#!/usr/bin/env python3
"""Write the Bab IV LaTeX tables and plot data from the official results.

Usage: python3 -I experiments/results/make_tables.py <raw-results-dir> <out-dir>

<raw-results-dir> is the full final-1 folder (synthetic/ and e4/ with the
raw CSVs). Writes *.tex tables, e3-scaling.dat and e4-summary.csv into
<out-dir>. Decimal commas follow Indonesian convention.
"""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path


def num(x, d=3):
    if x is None or x == "" or x == "None":
        return "--"
    return f"{float(x):.{d}f}".replace(".", "{,}")


def pct(a, b):
    return "--" if b == 0 else num(100 * a / b, 1) + "\\%"


def write(path, lines):
    Path(path).write_text("\n".join(lines) + "\n")


def main(raw, out):
    raw, out = Path(raw), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    syn = raw / "synthetic"

    # E1
    suite = list(csv.DictReader(open(syn / "suite.csv")))
    by_n = defaultdict(list)
    for r in suite:
        by_n[int(r["n"])].append(r)
    lines = [r"\begin{tabular}{@{}rrrrr@{}}", r"\toprule", r"$n$ & Graf & Kompatibel & Tidak kompatibel & Ketidaksesuaian \\", r"\midrule"]
    for n in sorted(by_n):
        rs = by_n[n]
        comp = sum(r["oracle"] == "compatible" for r in rs)
        bad = sum(r["agree"] != "true" for r in rs)
        lines.append(f"{n} & {len(rs)} & {comp} & {len(rs) - comp} & {bad} \\\\")
    comp = sum(r["oracle"] == "compatible" for r in suite)
    bad = sum(r["agree"] != "true" for r in suite)
    lines += [r"\midrule", f"Total & {len(suite)} & {comp} & {len(suite) - comp} & {bad} \\\\", r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e1.tex", lines)

    # E2 confusion by class
    conf = {(r["strategy"], r["class"]): r for r in csv.DictReader(open(syn / "confusion.csv"))}
    names = [("existential", "Eksistensial"), ("existential_nolocal", "Eksistensial tanpa lokal"), ("multitrace", r"\ist{Multitrace}"), ("topological", "Satu urutan topologis"), ("timestamp", r"\ist{Timestamp} langsung"), ("interval", r"Interval ($k=1$)")]
    lines = [r"\begin{tabular}{@{}lrrrr@{}}", r"\toprule", r"Strategi & FPR \textit{all} & FPR \textit{mixed} & FNR \textit{none} & Cakupan \\", r"\midrule"]
    for key, label in names:
        a, m, n_, t = (conf.get((key, c)) for c in ("all", "mixed", "none", "all classes"))
        lines.append(f"{label} & {num(a['FPR'])} & {num(m['FPR'])} & {num(n_['FNR'])} & {num(t['coverage'])} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e2-confusion.tex", lines)

    # E2 interval sweep (derived clock variants are clustered, descriptive)
    lines = [r"\begin{tabular}{@{}rrrrr@{}}", r"\toprule", r"Pergeseran & $k$ & Cakupan & FPR & FNR \\", r"\midrule"]
    for (s, c), r in sorted(conf.items()):
        if s.startswith("interval k=") and c == "all classes":
            k = s.split("k=")[1].split(" ")[0]
            off = int(s.split("offset=")[1]) // 1000
            lines.append(f"{off} ms & {k.replace('.', '{,}')} & {num(r['coverage'])} & {num(r['FPR'])} & {num(r['FNR'])} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e2-interval.tex", lines)

    # E2 paired
    lines = [r"\begin{tabular}{@{}lrrrrl@{}}", r"\toprule", r"Pembanding & Pasangan & Dikeluarkan & $b$ & $c$ & Selisih galat [IK 95\%] \\", r"\midrule"]
    labels = dict(names)
    for r in csv.DictReader(open(syn / "paired.csv")):
        lines.append(f"{labels[r['comparator']]} & {r['eligible_pairs']} & {r['excluded_pairs']} & {r['existential_only_correct']} & {r['comparator_only_correct']} & {num(r['error_diff'])} [{num(r['ci_lo'])}; {num(r['ci_hi'])}] \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e2-paired.tex", lines)

    # E3
    sc = list(csv.DictReader(open(syn / "scaling.csv")))
    with open(out / "e3-scaling.dat", "w") as f:
        f.write("strategy w n median_us p95_us median_configs max_configs\n")
        for r in sc:
            f.write(f"{r['strategy']} {r['w']} {r['n']} {float(r['median_us']):.2f} {float(r['p95_us']):.2f} {float(r['median_configs']):.1f} {r['max_configs']}\n")
    series = defaultdict(list)
    for r in sc:
        series[(r["strategy"], r["w"])].append(r)
    for (st, w_), rs in series.items():
        with open(out / f"e3-{st}-w{w_}.dat", "w") as f:
            f.write("n median_us p95_us max_configs\n")
            for r in sorted(rs, key=lambda r: int(r["n"])):
                f.write(f"{r['n']} {float(r['median_us']):.2f} {float(r['p95_us']):.2f} {r['max_configs']}\n")
    lines = [r"\begin{tabular}{@{}rrrrrrr@{}}", r"\toprule", r"$w$ & $n$ & Unit & Median ($\mu$s) & P95 ($\mu$s) & Median konfigurasi & Maks.\ konfigurasi \\", r"\midrule"]
    for r in sc:
        if r["strategy"] == "existential":
            lines.append(f"{r['w']} & {r['n']} & {r['units']} & {num(r['median_us'], 1)} & {num(r['p95_us'], 1)} & {num(r['median_configs'], 0)} & {r['max_configs']} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e3.tex", lines)

    # E4
    rows = list(csv.DictReader(open(raw / "e4" / "e4.csv")))
    base = [r for r in rows if r["variant"] == "base" and r["strategy"] != "execution" and (r["strategy"] != "interval" or r["k"] == "1")]
    strategies = ["existential", "multitrace", "topological", "timestamp", "interval", "prerequisite"]
    order = ["s1-sequential", "s2-concurrent", "s4-early-shipping", "s5-missing-payment", "s6-duplicate-shipping", "s7-unordered-prerequisite", "s8-telemetry-loss", "s11-retry", "s11-retry-early-shipping", "s11-retry-out-of-order"]
    short = {"s1-sequential": "S1", "s2-concurrent": "S2", "s4-early-shipping": "S4", "s5-missing-payment": "S5", "s6-duplicate-shipping": "S6", "s7-unordered-prerequisite": "S7", "s8-telemetry-loss": "S8", "s11-retry": "S11", "s11-retry-early-shipping": "S11a", "s11-retry-out-of-order": "S11b"}
    agg = defaultdict(Counter)
    fault = {}
    for r in base:
        agg[(r["scenario"], r["strategy"])][r["verdict"]] += 1
        fault[r["scenario"]] = r["app_fault"]
    with open(out / "e4-summary.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["scenario", "app_fault", "strategy", "compatible", "incompatible", "inconclusive"])
        for sc_ in order:
            for st in strategies:
                c = agg[(sc_, st)]
                w.writerow([sc_, fault[sc_], st, c["compatible"], c["incompatible"], c["inconclusive"]])
    cell = lambda c: "/".join(str(c[v]) for v in ("compatible", "incompatible", "inconclusive"))
    lines = [r"\begin{tabular}{@{}llllllll@{}}", r"\toprule", r"Skenario & Salah & Eksist. & \ist{Multitrace} & Topologis & \ist{Timestamp} & Interval & Prasyarat \\", r"\midrule"]
    for sc_ in order:
        lines.append(f"{short[sc_]} & {'ya' if fault[sc_] == 'true' else 'tidak'} & " + " & ".join(cell(agg[(sc_, st)]) for st in strategies) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e4-scenario.tex", lines)

    per = defaultdict(dict)
    for r in base:
        per[(r["scenario"], r["unit"])][r["strategy"]] = r
    lines = [r"\begin{tabular}{@{}lrrrrrrr@{}}", r"\toprule", r"Strategi & TP & FP & FN & TN & \ist{Abstain} & FPR & FNR \\", r"\midrule"]
    lab = {"existential": "Eksistensial", "multitrace": r"\ist{Multitrace}", "topological": "Topologis", "timestamp": r"\ist{Timestamp}", "interval": r"Interval ($k=1$)", "prerequisite": "Prasyarat"}
    for st in strategies:
        rs = [d[st] for d in per.values() if st in d]
        tp = sum(r["app_fault"] == "true" and r["verdict"] == "incompatible" for r in rs)
        fp = sum(r["app_fault"] == "false" and r["verdict"] == "incompatible" for r in rs)
        fn = sum(r["app_fault"] == "true" and r["verdict"] == "compatible" for r in rs)
        tn = sum(r["app_fault"] == "false" and r["verdict"] == "compatible" for r in rs)
        ab = len(rs) - tp - fp - fn - tn
        lines.append(f"{lab[st]} & {tp} & {fp} & {fn} & {tn} & {ab} & {num(fp / (fp + tn) if fp + tn else None)} & {num(fn / (fn + tp) if fn + tp else None)} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e4-confusion.tex", lines)

    lines = [r"\begin{tabular}{@{}llrrrrr@{}}", r"\toprule", r"Pembanding & Kelas & Pasangan & $b$ & $c$ & $p$ & $p$ Holm \\", r"\midrule"]
    for r in csv.DictReader(open(raw / "e4" / "e4_mcnemar.csv")):
        p = float(r["p_exact"]); ph = float(r["p_holm"])
        fmtp = lambda v: r"$<0{,}001$" if v < 0.001 else num(v, 3)
        lines.append(f"{lab[r['comparator']]} & {'benar' if r['app_class'] == 'correct' else 'salah'} & {r['eligible']} & {r['existential_only_correct']} & {r['comparator_only_correct']} & {fmtp(p)} & {fmtp(ph)} \\\\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e4-mcnemar.tex", lines)

    # E4 clock shifts: timestamp vs existential, and interval risk-coverage
    lines = [r"\begin{tabular}{@{}rlrrrr@{}}", r"\toprule", r"Pergeseran & Strategi & Diputuskan & Cakupan & Salah & FP \\", r"\midrule"]
    shifts = sorted({int(r["offset_ns"]) for r in rows if r["variant"] in ("base", "s3-clock-shift")})
    for off in shifts:
        for st, k in (("existential", ""), ("timestamp", ""), ("interval", "1"), ("interval", "0.5")):
            rs = [r for r in rows if r["strategy"] == st and r["k"] == k and int(r["offset_ns"]) == off and r["variant"] in ("base", "s3-clock-shift")]
            dec = [r for r in rs if r["verdict"] != "inconclusive"]
            wrong = sum((r["verdict"] == "incompatible") != (r["app_fault"] == "true") for r in dec)
            fp = sum(r["verdict"] == "incompatible" and r["app_fault"] == "false" for r in dec)
            name = {"existential": "Eksistensial", "timestamp": r"\ist{Timestamp}"}.get(st, f"Interval ($k={k.replace('.', '{,}')}$)")
            lines.append(f"{off // 1_000_000} ms & {name} & {len(dec)} & {num(len(dec) / len(rs))} & {wrong} & {fp} \\\\")
        lines.append(r"\midrule" if off != shifts[-1] else "")
    lines += [r"\bottomrule", r"\end{tabular}"]
    write(out / "tab-e4-shift.tex", [l for l in lines if l != ""])

    # E5 (optional until the OpenTelemetry Demo runs exist)
    e5 = raw / "e5" / "e5.csv"
    if e5.exists():
        rows = list(csv.DictReader(open(e5)))
        groups = [("Dasar", lambda v: v == "base"), ("Geser jam", lambda v: v.startswith("shift")), ("Kehilangan telemetri", lambda v: v.startswith("loss"))]
        strat = ["existential", "multitrace", "topological", "timestamp", "interval"]
        lines = [r"\begin{tabular}{@{}lrlllll@{}}", r"\toprule", r"Varian & Observasi & Eksist. & \ist{Multitrace} & Topologis & \ist{Timestamp} & Interval \\", r"\midrule"]
        for label, pick in groups:
            rs = [r for r in rows if pick(r["variant"])]
            n_obs = len({(r["run"], r["variant"]) for r in rs})
            cells = []
            for st in strat:
                c = Counter(r["verdict"] for r in rs if r["strategy"] == st)
                cells.append("/".join(str(c[v]) for v in ("compatible", "incompatible", "inconclusive")))
            lines.append(f"{label} & {n_obs} & " + " & ".join(cells) + r" \\")
        lines += [r"\bottomrule", r"\end{tabular}"]
        write(out / "tab-e5.tex", lines)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
