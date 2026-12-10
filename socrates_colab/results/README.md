# Completed Socrates persona experiment

The selected persona achieved **51.78% test accuracy (799/1,543)**, compared with **51.65% for the unconditioned control (797/1,543)**. The difference was **0.13 percentage points**, or two predictions. An exact two-sided McNemar comparison found no evidence of a difference (p = **0.9673**). Under this reader-choice protocol, persona conditioning did not demonstrate improved Upworthy winner prediction, and predictions were highly sensitive to headline order.

This snapshot completed on 2026-12-08. All **12,236 calls** succeeded: 6,064 dev calls and 6,172 test calls, with no missing, duplicate, failed or invalid responses. The recorded model was `socratesft/socrates-qwen2.5-14b-sft`, revision `6666d399b373dd37a2691a921550732f2fdddb20`, loaded in 4-bit NF4 on a Tesla T4. Original environment records are retained, including the two test sessions around the storage/rate-limit update.

## Design and selection

- Development: 379 scoring pairs, seven synthetic demographic personas plus an unconditioned control, and both AB and BA presentation orders.
- Selection: highest complete dev accuracy among individual personas, excluding the control and ensemble; equal accuracy would be broken by persona ID.
- Test: all 1,543 locked test pairs, with the selected persona and control evaluated separately in both orders.
- Inputs: persona attributes and the two headline texts only. Winner labels, CTRs, significance flags, image content and excerpts were excluded from model prompts.
- Question: which headline the simulated individual would personally click, rather than which headline won for the historical audience.

The dev winner was **p01: a 19-year-old woman studying in Boston**, with some college education. The frozen selection and full ranking are in [selection.json](2026-12-08/dev/selection.json). The test manifest references that selection by checksum. The existing project had already examined test outcomes, so this is an exploratory follow-up, not a new untouched confirmatory evaluation.

## Development results

Every row was scored on the same 379 pairs. The seven-persona ensemble excludes the control.

| Configuration | Correct | Accuracy |
|---|---:|---:|
| **p01 (selected)** | **197** | **51.98%** |
| p03 | 192 | 50.66% |
| p05 | 191 | 50.40% |
| p06 | 184 | 48.55% |
| p02 | 183 | 48.28% |
| Control | 183 | 48.28% |
| p07 | 180 | 47.49% |
| Seven-persona ensemble | 169 | 44.59% |
| p04 | 168 | 44.33% |

The selected persona's apparent dev advantage was 3.69 percentage points. Since the same dev scores determined the winner, that advantage is subject to selection optimism. It did not carry through to a meaningful test improvement.

## Test results

| Metric | Selected persona p01 | Control |
|---|---:|---:|
| Correct predictions / 1,543 | 799 | 797 |
| **Accuracy** | **51.78%** | **51.65%** |
| Pair-level Wilson 95% interval | 49.29–54.27% | 49.16–54.14% |
| Correct / 440 statistically significant archive pairs | 232 | 229 |
| Accuracy on those 440 pairs | 52.73% | 52.05% |
| Same headline chosen after reversing order | 765/1,543 (49.58%) | 711/1,543 (46.08%) |
| Disagreement between the two orders | 778/1,543 (50.42%) | 832/1,543 (53.92%) |
| Accuracy with each tied pair given half credit | 48.74% | 51.00% |

The paired comparison, using the reported final A/B predictions, is:

| | Control correct | Control wrong |
|---|---:|---:|
| Persona correct | 501 | 298 |
| Persona wrong | 296 | 448 |

The exact two-sided McNemar test uses the 298 versus 296 discordant pairs: `2 * BinomialCDF(296; n=594, p=0.5) = 0.9672761754727329`. This comparison does not establish equivalence; it shows that the observed two-prediction difference provides no evidence of an improvement. Both individual accuracy intervals include 50%.

## Order sensitivity and tie-breaking

An individual persona supplies two votes per pair, one per presentation order. When the chosen headline changes after reversing order, the pair is tied. The original runner resolves these ties with a deterministic hash of the pair ID and group name. Consequently, the headline accuracy includes a substantial contribution from hash-resolved choices: **778 ties for p01 and 832 for control** on test. Giving each tied pair half credit yields 48.74% for p01 and 51.00% for control. Both metrics should be reported; selecting only the more favorable one would be misleading.

The test `persona_ensemble` row contains the same single persona's votes, but its different group name changes the tie-break seed. Its accuracy is therefore **48.54% (749/1,543)** rather than p01's 51.78%, despite identical underlying model responses. It is not a separate model or independent experiment. Use the **named p01 row and control row** for the primary comparison. The archived outputs and aggregation code have been preserved as originally produced; this caveat is documented rather than silently changing completed results.

## Interpretation and limits

The results support a narrow conclusion: this 4-bit Socrates model, demographic prompting and reader-choice setup did not demonstrate reliable winner prediction or a useful improvement over the unconditioned control. They do not establish that all LLM-based social simulation approaches fail, or that real A/B tests can be skipped.

The personas were manually constructed, not sampled to represent historical Upworthy readers. Repeated responses from one model are not independent human participants. Personal click preference and aggregate audience winner prediction are different targets. Quantization, prompt design, order sensitivity, dev-based selection and prior project exposure to the test set limit generalization. The significant-pair subset is a secondary diagnostic, not a replacement primary endpoint.

## Archived artifacts and reproducibility

| Artifact | Development | Test |
|---|---|---|
| Original summary | [JSON](2026-12-08/dev/summary.json), [CSV](2026-12-08/dev/summary.csv) | [JSON](2026-12-08/test/summary.json), [CSV](2026-12-08/test/summary.csv) |
| Pair-level predictions | [CSV](2026-12-08/dev/pair_predictions.csv) | [CSV](2026-12-08/test/pair_predictions.csv) |
| Raw sealed predictions | [JSONL](2026-12-08/dev/checkpoints/combined.jsonl) | [JSONL](2026-12-08/test/checkpoints/combined.jsonl) |
| Scientific manifest | [JSON](2026-12-08/dev/manifest.json) | [JSON](2026-12-08/test/manifest.json) |
| Frozen selection | [JSON](2026-12-08/dev/selection.json) | [JSON](2026-12-08/test/selection.json) |
| Source checkpoint provenance | [JSON](2026-12-08/dev/provenance.json) | [JSON](2026-12-08/test/provenance.json) |
| Runtime metadata | [Environments](2026-12-08/dev/environments) | [Environments](2026-12-08/test/environments) |

The original 304 dev checkpoints and 309 test checkpoints are concatenated into one file per stage in lexicographic filename order. **Every original JSONL byte and per-record SHA-256 checksum is preserved.** Provenance files record each source filename, byte length, record count and SHA-256, allowing the original chunks to be reconstructed and verified. Summary exports, manifests, selections and environment records are byte-identical to the downloaded files. Drive navigation URLs and the storage preflight file are omitted because they are not prediction evidence.

Run this from the repository root, with no GPU, credentials or network required:

```shell
python -B socrates_colab/results/verify_results.py
```

The verifier checks data and protocol identity, original checkpoint bytes, record checksums, unique task coverage, success status and the frozen dev selection. It rebuilds both stages' summaries and CSVs in a temporary directory and compares them with the original exports, then recalculates the paired comparison in [comparison.json](2026-12-08/comparison.json). It does not modify the committed results.

Run IDs:

- Dev: `e1b7c7879fa24df87ad10bc2a0eecc80954bf89b303c5ccef8fb940ed9e2edbd`
- Test: `2dd4ea7e91c44a3bc9f4080e4dbfc1f531e233f5a12cfd0af52a19d6bb01e2e2`
