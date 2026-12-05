#!/usr/bin/env python3
"""Reproduce Figure 4: band miss and band area ratio versus alpha."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bands-csv", default="results/band_coverage.csv")
    ap.add_argument("--out", default="figures_source/fig4.pdf")
    args = ap.parse_args()

    data = {}
    with open(args.bands_csv) as f:
        for r in csv.DictReader(f):
            data.setdefault(r["band"], []).append(
                (float(r["alpha"]), float(r["test_miss"]), float(r["band_area_ratio"]))
            )

    fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3.4), dpi=200)
    for band, rows in data.items():
        rows.sort()
        alphas = [x[0] for x in rows]
        miss = [x[1] for x in rows]
        area = [x[2] for x in rows]
        a.plot(alphas, miss, "-o", label=band)
        b.plot(alphas, area, "-o", label=band)
    a.plot([0, 0.25], [0, 0.25], "k--", lw=0.8, label="identity")
    a.set_xlabel(r"target risk $\alpha$")
    a.set_ylabel("test-set miss")
    b.set_xlabel(r"target risk $\alpha$")
    b.set_ylabel("band area / lesion area")
    a.legend(fontsize=7)
    fig.tight_layout()
    Path(args.out).parent.mkdir(exist_ok=True)
    fig.savefig(args.out)
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
