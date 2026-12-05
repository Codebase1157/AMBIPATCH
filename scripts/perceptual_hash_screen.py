#!/usr/bin/env python3
"""Screen every test image against the training sources with perceptual hashing.

Threshold: distance <= 6 (Section 4.1 of the paper). Writes
manifests/perceptual_hash_flagged.csv with the flagged image IDs and the
closest training image per flag, for a human sanity check.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

try:
    import imagehash
    from PIL import Image
except ImportError:
    print("Install imagehash and Pillow: pip install imagehash Pillow", file=sys.stderr)
    raise


THRESHOLD = 6


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train-roots", nargs="+", required=True)
    ap.add_argument("--test-roots", nargs="+", required=True)
    ap.add_argument("--out", default="manifests/perceptual_hash_flagged.csv")
    args = ap.parse_args()

    train = {}
    for root in args.train_roots:
        for p in Path(root).rglob("*.jpg"):
            train[p.stem] = imagehash.phash(Image.open(p))
    print(f"Hashed {len(train)} training images.")

    rows = []
    for root in args.test_roots:
        for p in Path(root).rglob("*.jpg"):
            h = imagehash.phash(Image.open(p))
            best_id, best_d = None, 1000
            for t_id, t_h in train.items():
                d = h - t_h
                if d < best_d:
                    best_id, best_d = t_id, d
            if best_d <= THRESHOLD:
                rows.append({
                    "test_isic_id": p.stem, "match_isic_id": best_id,
                    "phash_distance": best_d, "requires_visual_check": True,
                })

    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["test_isic_id", "match_isic_id",
                                          "phash_distance", "requires_visual_check"])
        w.writeheader()
        w.writerows(rows)
    print(f"Flagged {len(rows)} test images -> {args.out}")


if __name__ == "__main__":
    main()
