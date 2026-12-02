"""Paired accuracy comparisons between model x method rows of a metrics run.

Exact McNemar test (two-sided binomial on discordant pairs) on per-pair correctness, using the
'stated' signal for LLMs and 'prob' for baselines. Holm correction within each comparison family.

The reference row for the "reference vs others" family is chosen on DEV (the most accurate row in a
dev summary.csv), never from the outcomes being tested, so the Holm correction stays valid.

Usage: python tools/paired_tests.py reports/final_test/scored_pairs.csv --dev-summary <dev summary.csv> \
           --out reports/final_test/paired_tests.csv
"""
import argparse
from scipy.stats import binomtest
import pandas as pd


def holm(p):
    order = sorted(range(len(p)), key=lambda i: p[i])
    adj, run = [0.0] * len(p), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(p) - rank) * p[i]))
        adj[i] = run
    return adj


def compare(wide, a, b):
    x, y = wide[a], wide[b]
    b01, b10 = int(((x == 1) & (y == 0)).sum()), int(((x == 0) & (y == 1)).sum())
    p = binomtest(b01, b01 + b10, 0.5).pvalue if b01 + b10 else 1.0
    return {"a": a, "b": b, "n": len(wide), "acc_a": x.mean(), "acc_b": y.mean(), "diff": x.mean() - y.mean(),
            "a_only_correct": b01, "b_only_correct": b10, "p": p}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scored")
    ap.add_argument("--out", required=True)
    ap.add_argument("--dev-summary", required=True, help="summary.csv from tools/metrics.py run on dev")
    a = ap.parse_args()
    d = pd.read_csv(a.scored)
    d = d[d.signal.isin(["stated", "prob"])]
    d["row"] = d.model + " / " + d.method
    wide = d.pivot_table(index="pair_id", columns="row", values="correct").dropna()
    rows = wide.columns.tolist()
    ds = pd.read_csv(a.dev_summary)
    ds = ds[ds.signal.isin(["stated", "prob"])].copy()
    ds["row"] = ds.model + " / " + ds.method
    ds = ds[ds.row.isin(rows)].sort_values("accuracy", ascending=False)
    best = ds.row.iloc[0]
    print(f"reference row (chosen on dev, accuracy {ds.accuracy.iloc[0]:.3f}): {best}")
    fam1 = [dict(compare(wide, best, r), family="dev-chosen reference vs others") for r in rows if r != best]
    fam2 = []
    for m in sorted({r.split(" / ")[0] for r in rows}):
        rs, zs = f"{m} / reasoning", f"{m} / zero_shot"
        if rs in rows and zs in rows:
            fam2.append(dict(compare(wide, rs, zs), family="reasoning vs zero_shot"))
        fs = f"{m} / few_shot"
        if fs in rows and zs in rows:
            fam2.append(dict(compare(wide, fs, zs), family="few_shot vs zero_shot"))
    out = []
    for fam in (fam1, fam2):
        if fam:
            for r, p in zip(fam, holm([r["p"] for r in fam])):
                r["p_holm"] = p
            out += fam
    res = pd.DataFrame(out)
    res.to_csv(a.out, index=False)
    print(res[["family", "a", "b", "diff", "a_only_correct", "b_only_correct", "p", "p_holm"]].round(4).to_string(index=False))


if __name__ == "__main__":
    main()
