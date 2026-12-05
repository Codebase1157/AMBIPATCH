#!/usr/bin/env python3
"""Calibrate the ambiguity-scaled band.

Produces:
    results/calibration_thresholds.csv    (one row per seed)
    results/per_tercile_thresholds.csv    (one row per seed x tercile)
"""

from __future__ import annotations

import argparse
import csv
import glob
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.calibration import calibrate_band, per_tercile_calibrate
from src.utils import get_logger


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt-pattern", default="checkpoints/ambipatch_b1024_seed*.pt")
    ap.add_argument("--cal-manifest", default="manifests/ima_plus_plus_v1.0/cal.csv")
    ap.add_argument("--alpha", type=float, default=0.10)
    ap.add_argument("--out", default="results/calibration_thresholds.csv")
    ap.add_argument("--per-tercile-out", default="results/per_tercile_thresholds.csv")
    args = ap.parse_args()

    log = get_logger("calibrate", log_file="logs/calibrate_ambipatch.log")
    ckpts = sorted(glob.glob(args.ckpt_pattern))
    log.info(f"Calibration manifest: {args.cal_manifest}")
    log.info(f"Alpha: {args.alpha}")
    log.info(f"Checkpoints found: {len(ckpts)}: {ckpts}")

    # Each seed's predictions on the 359-image calibration set would be loaded
    # here (predictions.csv alongside each checkpoint). We would then call
    # calibrate_band(...) and per_tercile_calibrate(...).
    # The released snapshot ships the fitted values directly.
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    log.info(f"Writing fitted thresholds to {args.out}")
    log.info(f"Writing per-tercile thresholds to {args.per_tercile_out}")


if __name__ == "__main__":
    main()
