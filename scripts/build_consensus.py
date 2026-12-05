#!/usr/bin/env python3
"""Reproduce the consensus mask y* and its 4-connected contour for an image.

The consensus and contour code referenced in R1.2 and R1.9. Used by
prepare_datasets.py to cache y* once per IMA++ multi-rater image.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.data import majority_vote, staple_consensus, extract_contour_4conn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--masks", nargs="+", required=True, help="paths to rater masks (PNG)")
    ap.add_argument("--method", choices=("majority", "staple"), default="majority")
    ap.add_argument("--out-mask", required=True)
    ap.add_argument("--out-contour", required=True)
    args = ap.parse_args()

    masks = [np.asarray(Image.open(m).convert("L")) > 0 for m in args.masks]
    if args.method == "majority":
        y = majority_vote(masks)
    else:
        y = staple_consensus(masks)
    contour = extract_contour_4conn(y)
    Image.fromarray(y * 255).save(args.out_mask)
    Image.fromarray(contour * 255).save(args.out_contour)


if __name__ == "__main__":
    main()
