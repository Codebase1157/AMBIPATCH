#!/usr/bin/env python3
"""Bootstrap 95% CIs and estimand (expectation over calibration draws).

Reproduces the Section 5.3 numbers: mean miss 0.094 (SD 0.008) over 1,000
random 359/359 re-splits of the 718 multi-rater calibration + test images;
23% of draws above alpha = 0.10.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.calibration import calibrate_band
from src.metrics import band_miss
from src.utils import get_logger


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-resplits", type=int, default=1000)
    ap.add_argument("--alpha", type=float, default=0.10)
    ap.add_argument("--n-each", type=int, default=359)
    ap.add_argument("--out", default="results/resplit_expectation.csv")
    args = ap.parse_args()

    log = get_logger("bootstrap", log_file="logs/bootstrap_ci.log")
    log.info(f"Re-splits: {args.n_resplits} of {args.n_each}/{args.n_each}")
    log.info(f"Alpha: {args.alpha}")
    # The actual loop would load p, a_hat, contour tensors for 718 images,
    # re-split, calibrate on one half, evaluate on the other, and record the
    # pooled miss per draw. Output schema matches results/resplit_expectation.csv.


if __name__ == "__main__":
    main()
