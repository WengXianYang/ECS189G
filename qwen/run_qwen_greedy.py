"""Greedy-only wrapper around run_qwen.py (option B: skip repeated samples).

run_qwen.py is covered by the frozen protocol lock, so it is not edited. This wrapper loads the
frozen config through run_qwen as usual, then sets every method's repeated-sample count to 0
before any call is made. Prompts, model digest, greedy temperature and the recorded
protocol_sha256 are unchanged, so the greedy rows are identical to what run_qwen.py would write.

Usage: same arguments as run_qwen.py, e.g.
  python qwen/run_qwen_greedy.py --pairs ... --shards ... --methods reasoning --out-dir ...
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_qwen  # noqa: E402

_load = run_qwen.load_config


def load_config_greedy(path):
    cfg = _load(path)
    for mcfg in cfg["methods"].values():
        mcfg["samples"] = 0
    return cfg


run_qwen.load_config = load_config_greedy

if __name__ == "__main__":
    sys.exit(run_qwen.main())
