# Persona simulation (post-hoc, exploratory)

Added after the professor's feedback on the final presentation: instead of asking one model which
headline won, simulate a small "audience". Claude Haiku 5.5 role-plays 20 different readers
(`personas.json`). Each persona sees every pair in both orders and says which headline it would
click (Upworthy) or which title it would upvote (Reddit). The share of the 40 votes for A is the
simulated preference: the majority is the prediction, and the vote share is the confidence signal.

- Design fixed and committed before the first run (design sha256 `858a0c06e990…`), then not changed
  after the dev run: 20 personas × 2 orders, `claude-haiku-5-5`, thinking off, `max_tokens` 5.
- Run with the Message Batches API: 97,160 calls, about $1.50 (batch price; $3.01 at standard price).
- Rows use the project schema (`method = persona_sim`, `sample_idx` = persona), so `tools/metrics.py`
  scores them unchanged; the vote share is its `consistency` signal. Ties (20/20) break to persona 0's
  AB vote.
- This was added after the main test results had been seen, so report it as exploratory.

## Results

| split | pairs | persona_sim accuracy (95% CI) | Haiku zero-shot, one call | McNemar vs one call |
|---|---|---|---|---|
| dev | 386 | 51.3% (46.3–56.2) | 59.6% | p = 0.011 (simulation worse) |
| test | 1,543 | 53.2% (50.7–55.7) | 55.2% | p = 0.21 (no difference) |
| Reddit | 500 | 49.8% | 50.4% | p = 0.86 (no difference) |

- Significant-CTR test pairs (n = 440): 56.4%, versus 63.6% for one Haiku call and 76.1% for Fable.
- Confidence: AUROC of the vote share is 0.53 on test, about the same as stated confidence, and the
  vote share is badly calibrated as a probability (ECE 0.14).
- Skip policy: no vote-share threshold reaches 80% accuracy on dev, so it skips no tests.
- Position bias: personas picked the first-listed headline 61% of the time on Upworthy (cancelled by
  asking both orders). Votes are rarely unanimous (0.5% of test pairs) and 40% of pairs split 60/40
  or closer, so the personas do disagree, but their disagreement does not track the real winner.
- Individual personas score 46–54% on single votes; none is reliably better than chance.

Takeaway: simulating an audience with persona prompts did not beat asking the same model once, and
it did not give a more useful confidence signal. Limits: one model and one persona set (20 US
personas written by us); a larger or real-data-grounded persona set, or a stronger model, might
behave differently.

## Files
- `run_sim.py` — builds prompts, submits/collects batches (`submit`, `collect`), or runs synchronously (`run`)
- `analyze_sim.py` — parse rate, position bias, vote spread, per-persona accuracy, McNemar tests
- `results/{dev,test,reddit}/sim/` — raw rows; `reports/sim_{dev,test,reddit}/` — metrics and diagnostics
