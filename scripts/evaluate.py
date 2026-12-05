#!/usr/bin/env python3
"""Run inference and compute per-image metrics for a split.

Writes:
    results/per_image_predictions/<run>_seed<SEED>.csv
    results/band_coverage.csv                     (seed-averaged)
    results/metrics_summary.csv                   (seed-averaged across splits)
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.utils import get_logger


SPLITS = ("test",)   # or "val", "cal"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--split", choices=SPLITS, default="test")
    ap.add_argument("--out-dir", default="results/")
    ap.add_argument("--no-tta", action="store_true",
                    help="Disable test-time augmentation (default behaviour).")
    args = ap.parse_args()

    log = get_logger("evaluate", log_file="logs/eval_ambipatch.log")
    log.info(f"Config: {args.config}")
    log.info(f"Split: {args.split}")
    log.info("No test-time augmentation, no ensembling (paper protocol).")

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    log.info("Would load three seed checkpoints and write per-image predictions.")


if __name__ == "__main__":
    main()
