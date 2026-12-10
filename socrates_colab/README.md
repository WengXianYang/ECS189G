# Socrates 14B persona simulation in Colab

Run `socratesft/socrates-qwen2.5-14b-sft` in 4-bit NF4 on the project's Upworthy headline pairs. The notebook completes development with seven synthetic personas and an unconditioned control, selects an individual persona using development accuracy, then evaluates that persona and the control on the full test split. Both stages resume from small, closed checkpoints uploaded directly to Google Drive.

This is inference with an already fine-tuned model, not SFT training. It is an exploratory follow-up to the shared Qwen experiments and uses a different question: which headline a simulated individual would personally click. It does not modify the original experiment lock or merge its outputs into the original results.

## Setup

1. Download or clone this repository. Upload the entire `socrates_colab` folder to **Google Drive > My Drive**, preserving its filenames and `data` subfolder. The three bundled CSV snapshots make the folder self-contained.
2. Open `Socrates_14B_Upworthy_Personas.ipynb` in [Google Colab](https://colab.research.google.com/) and select a GPU runtime. The intended minimum is a 16 GB T4 with batch size 1; actual memory use depends on the runtime.
3. Run sections 1-3. Edit `BASE_DIR` if the project is not at `/content/drive/MyDrive/socrates_colab`. Authorize the Drive mount and the separate Google authentication request using the same account.
4. Section 3 recovers saved files through the Drive API and verifies a small upload/download before loading the GPU model. Confirm the recovered counts and output paths.
5. Run sections 4-6, or use **Run all** and complete the early authentication prompts. Section 6 automatically finishes development, freezes the persona selection, starts test with the same loaded model, and exports both result sets. Section 7 displays the summaries and Drive links.

The model revision is pinned to `6666d399b373dd37a2691a921550732f2fdddb20`. The public checkpoint normally needs no Hugging Face token. First load downloads roughly 30 GB of original weights before quantization; allow at least 35 GB of runtime disk space. Fresh runtimes may download weights again. Colab's existing PyTorch is retained; primary inference dependency versions are pinned in `requirements-colab.txt`. The notebook installs `google-api-python-client>=2,<3` separately.

## Default experiment

```python
PERSONA_LIMIT = 7
MAX_NEW_CALLS = None
MAX_ATTEMPTS = 3
CHECKPOINT_EVERY = 20
MIN_EXPECTED_DEV_SUCCESSES = 0
```

| Stage | Pairs | Profiles | Calls with both orders |
|---|---:|---:|---:|
| Development | 379 | 7 personas + control | 6,064 |
| Test | 1,543 | selected persona + control | 6,172 |
| Total | | | 12,236 |

The selected development profiles are `p01` through `p07` in `personas.json`. They span ages 19-68, all four US regions, and varied education and urban/rural settings. They are manually specified synthetic profiles, not real participants or a representative Upworthy audience. Seven is a computational choice, not a statistically justified participant count. The file also includes additional profiles for separately specified experiments.

`MAX_NEW_CALLS` limits attempts across both stages in one invocation. Keep it `None` for automatic dev-to-test continuation. For a short storage smoke test, set it to 20, run through section 7, reconnect and confirm those calls are recovered; then restore `None`. Call limits and checkpoint intervals do not change scientific run identity.

Use the notebook's measured seconds per call to estimate remaining inference time, adding model-loading and checkpoint overhead. Checkpointing does not extend Colab's runtime limit or reconnect it automatically.

## Selection and evaluation

Development must be complete before selection. The highest overall accuracy among individual personas wins; equal accuracy is broken by lexicographically smallest persona ID. Neither the control nor the ensemble is eligible. The ranking, full selected profile, rule and dev run ID are uploaded as immutable `selection.json` **before test data is loaded**. Resume verifies the same selection. The test run identity includes its checksum.

The question asks which headline the simulated reader would personally click. Only demographics and the two headline texts enter prompts; archive winners, CTRs, click/impression counts, significance flags, images and excerpts are excluded. The control receives the same question without demographics. Each pair is shown in AB and BA order; output positions 1/2 are mapped back to the original A/B labels. Greedy decoding, seed 42, and generation limits are fixed in the notebook.

Each persona contributes one vote per order, with equal persona weights. The control is scored separately. A group/pair is scored only after all expected votes are valid. Ties use a deterministic hash independent of outcomes; tie-adjusted accuracy separately gives ties half credit. The group name enters the hash: on test, the single-persona `persona_ensemble` row uses the same votes as the named persona but can resolve ties differently. Use the named persona row and `control` for the primary comparison. Vote agreement is not calibrated correctness probability; order consistency reports stability under reversing the headlines.

Report test accuracy, pair-level Wilson intervals, tie-adjusted accuracy, and order consistency together. Repeated model simulations are not independent human participants. Choosing a persona on dev makes its dev score optimistic. The original project has already examined test outcomes, so describe this as an exploratory follow-up rather than a new untouched confirmatory test. The notebook does not fit a test-skipping policy.

## Closed checkpoints and resume

The mounted Drive filesystem is used to read project code and input data. Prediction persistence uses the Drive API:

1. Buffer at most `CHECKPOINT_EVERY` completed attempts.
2. Write the batch to a local temporary file, flush, sync, close, rename and read it back.
3. Upload that closed file. Continue only after Drive returns the expected byte count and MD5 checksum. Each record also contains its own SHA-256 checksum.
4. On reconnect, download remote records into the temporary `/content/socrates_work` cache, validate them and skip successful keys.

Progress prints **Drive-confirmed** only after acknowledgement. A hard runtime loss can require repeating the current unconfirmed batch of up to 20 calls. A normal Stop/KeyboardInterrupt attempts to save a short final batch. Upload errors stop inference and leave the closed file in the current runtime for retry. Lost upload responses are resolved by checking the existing immutable filename and checksum. The design does not protect against deleted Drive files or revoked access.

Reconnect and rerun sections 1-6 with the same scientific settings and files. Completed dev is skipped, the selection is verified, and test resumes. To inspect results without loading the model, run sections 1-3 and 7. `MIN_EXPECTED_DEV_SUCCESSES` can enforce a previously known dev count; do not lower it simply to bypass unexpectedly missing results.

Scientific settings determine separate result directories. The runner retains the original engine baseline hash only while its scientific behavior matches the compatibility baseline; current storage and workflow hashes are recorded in environment files. Storage-only fixes remain compatible with existing predictions. Legacy journals are readable, but old 20-persona runs are not imported into the seven-persona experiment.

**Keep one active writer per run.** Duplicate Drive folder names, mismatched manifests, conflicting successes and corrupt final checkpoints stop recovery. Unfinished `.tmp` files are ignored; only legacy journals tolerate an interrupted final line. This notebook supports project folders under My Drive, not Shared Drives.

## Outputs

```text
runs/<dev-or-test>/<configuration-fingerprint>/
  manifest.json             Scientific configuration and selected profiles
  checkpoints/<batch>.jsonl Closed, immutable prediction batches
  journals/<session>.jsonl  Compatible legacy records, if present
  environments/<id>.json    GPU, software and current code hashes
  storage-check.json        API upload/download preflight
  selection.json            Frozen dev ranking and selected profile
  workflow.json             Stage progress and links (dev folder only)
  pair_predictions.csv      Pair-level predictions and diagnostics
  summary.csv               Per-group accuracy and diagnostic metrics
  summary.json              Statistics and completion counts
```

Checkpoints and manifests are authoritative; summaries may lag while inference is running. Section 6 exports them at stage completion and on ordinary interruptions when Drive is available. Section 7 refreshes and displays them. Download results through the printed Drive links. Live `runs/` outputs, archives, backups and notebook caches are ignored by Git. The audited completed dev/test snapshot and findings are committed separately under [results/](results/README.md).

## Errors and rate limits

- Invalid answers are saved and retried automatically, up to `MAX_ATTEMPTS` across sessions. Unresolved dev calls prevent selection/test advancement. Unexpected model/runtime errors stop the loop.
- Drive rate-limit responses use up to eight retries with exponential backoff starting near 5 seconds and capped at 60 seconds, respecting a longer numeric Retry-After header. Requests are spaced by at least 0.5 seconds, and folder listings are cached. Permission errors are not treated as quotas. Persistent limits can still exhaust retries.
- The HTTP transport has a 120-second timeout. Google's authentication helper may still warn about unsupported per-request timeouts during refresh; a warning alone is not proof of failed checkpointing.
- If an upload fails, keep the runtime alive, resolve access/connectivity, then rerun section 6. To apply a storage-only update without losing the cache, stop the active cell, replace `drive_checkpoints.py`, run `importlib.reload(dc)`, then rerun sections 3, 5 and 6. The model is reused if still loaded.
- GPU inference requires CUDA. If loading runs out of memory, clear other models or use a larger GPU. Input prompts are never silently truncated.

## Data and offline checks

`data_manifest.json` records original repository paths, counts and SHA-256 checksums. The bundled data are exact copies of `data/prompt_dev.csv` (379 scoring pairs), `xian_data_prep/outputs/upworthy_dev.csv` (386 original dev pairs), and `xian_data_prep/outputs/upworthy_test.csv` (1,543 test pairs). `dev_full` overlaps `dev` and includes the seven demonstration/near-duplicate exclusions; do not combine them as independent samples. The locked test checksum is `cf4bad68874fb42c7f01dfb87651fa95b0dc57fc17ec058286141a846a8417d3`.

From the repository root:

```shell
python -m unittest discover -s socrates_colab/tests -v
```

The standard-library tests use a fake predictor and fake Drive transport. They cover checksums, label exclusion, answer-order mapping, partial results, closed batches, hard process exit, lost upload responses, rate-limit backoff, retry exhaustion, dev selection, and resuming test without repeating dev. They do not execute live GPU inference or Google authentication. The notebook's API preflight and optional 20-call reconnect smoke test provide live storage validation.

## Completed run and findings

The [completed 2026-12-08 dev and test results](results/README.md) include all 12,236 raw predictions, original summaries, selection, manifests, environment records, and checksum provenance. The selected persona achieved 51.78% test accuracy (799/1,543), versus 51.65% for control (797/1,543); the paired difference was not significant (exact McNemar p = 0.967). Strong answer-order sensitivity and group-specific tie-breaking are documented alongside these scores.

Verify the archive and regenerate the comparison without a GPU or network:

```shell
python -B socrates_colab/results/verify_results.py
```

## Sources

- [Socrates model card](https://huggingface.co/socratesft/socrates-qwen2.5-14b-sft)
- [Socrates research](https://github.com/akaashkolluri/socrates)
- [Transformers 4-bit loading](https://huggingface.co/docs/transformers/quantization/bitsandbytes)
- [Google Drive uploads](https://developers.google.com/workspace/drive/api/guides/manage-uploads)
- [Drive error handling](https://developers.google.com/workspace/drive/api/guides/handle-errors)
