"""Extra diagnostics for the persona simulation (main metrics come from tools/metrics.py).

Usage: python sim/analyze_sim.py --split test --out reports/sim_test
Writes persona_diagnostics.md: parse rate, position bias, vote-share spread, per-persona accuracy,
and a paired McNemar test of persona_sim against Haiku zero-shot (same model, one call).
"""
import argparse, glob, json, sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binomtest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from common import load_pairs  # noqa: E402

PAIRS = {"dev": "xian_data_prep/outputs/upworthy_dev.csv", "test": "xian_data_prep/outputs/upworthy_test.csv",
         "reddit": "reddit/reddit_pairs.csv"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", required=True, choices=list(PAIRS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = ROOT / a.out
    out.mkdir(parents=True, exist_ok=True)
    truth = load_pairs(ROOT / PAIRS[a.split])[["pair_id", "winner", "significant"]]
    rows = [json.loads(l) for f in glob.glob(str(ROOT / f"results/{a.split}/sim/*.jsonl")) for l in open(f, encoding="utf-8")]
    d = pd.DataFrame(rows)
    n, ok = len(d), d.choice.notna().sum()
    v = d[d.choice.notna()].copy()
    v["first"] = np.where(v.order == "AB", "A", "B")
    picked_first = (v.choice == v["first"]).mean()
    agg = v.groupby("pair_id").choice.apply(lambda s: (s == "A").mean()).rename("vote_A").reset_index().merge(truth, on="pair_id")
    agg["pred"] = np.where(agg.vote_A > 0.5, "A", np.where(agg.vote_A < 0.5, "B", "tie"))
    agg["score"] = np.where(agg.pred == "tie", 0.5, (agg.pred == agg.winner).astype(float))
    margin = (agg.vote_A - 0.5).abs() * 2  # 0 = 50/50 split, 1 = unanimous
    pa = v.merge(truth, on="pair_id")
    pa["correct"] = (pa.choice == pa.winner).astype(float)
    per = pa.groupby("sample_idx").correct.mean()
    lines = [f"# Persona simulation diagnostics: {a.split}", "",
             f"- Calls: {n}; parsed: {ok} ({ok / n:.2%}); errors: {int(d.get('error', pd.Series(dtype=object)).notna().sum())}",
             f"- Position bias: personas picked the first-listed headline {picked_first:.1%} of the time",
             f"- Pairs: {len(agg)}; vote ties (20/20): {(agg.pred == 'tie').sum()}",
             f"- Majority-vote accuracy (ties = 0.5): {agg.score.mean():.3f}",
             f"- Vote margin: median {margin.median():.2f}; unanimous pairs {(margin == 1).mean():.1%}; split 60/40 or closer {(margin <= 0.2).mean():.1%}",
             f"- Per-persona accuracy (single votes, both orders): min {per.min():.3f}, median {per.median():.3f}, max {per.max():.3f}"]
    if agg.significant.notna().any() and agg.significant.any():
        s = agg[agg.significant == True]  # noqa: E712
        lines.append(f"- Accuracy on significant pairs (n={len(s)}): {s.score.mean():.3f}")
    # paired test against Haiku zero-shot (greedy stated prediction), from the scored frame metrics.py wrote
    sp = ROOT / a.out / "scored_pairs.csv"
    if sp.exists():
        sc = pd.read_csv(sp, low_memory=False)
        sim = sc[(sc.method == "persona_sim") & (sc.signal == "consistency")].set_index("pair_id").correct
        for ref in [("claude-haiku-5-5", "zero_shot"), ("claude-fable-5-2", "few_shot")]:
            r = sc[(sc.model == ref[0]) & (sc.method == ref[1]) & (sc.signal == "stated")].set_index("pair_id").correct
            j = pd.concat([sim, r], axis=1, join="inner").dropna()
            j.columns = ["sim", "ref"]
            b01, b10 = int(((j.sim == 1) & (j.ref == 0)).sum()), int(((j.sim == 0) & (j.ref == 1)).sum())
            p = binomtest(b01, b01 + b10, 0.5).pvalue if b01 + b10 else 1.0
            lines.append(f"- vs {ref[0]} {ref[1]} (n={len(j)}): persona_sim {j.sim.mean():.3f} vs {j.ref.mean():.3f}; "
                         f"only-sim-right {b01}, only-ref-right {b10}; exact McNemar p = {p:.3g}")
    lines += ["", "| persona | accuracy |", "|---|---|"]
    personas = d.drop_duplicates("sample_idx").set_index("sample_idx").persona
    for i, acc in per.sort_values(ascending=False).items():
        lines.append(f"| {personas[i][:90]} | {acc:.3f} |")
    (out / "persona_diagnostics.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[:14]))


if __name__ == "__main__":
    main()
