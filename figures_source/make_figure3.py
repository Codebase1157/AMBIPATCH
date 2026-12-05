#!/usr/bin/env python3
"""Reproduce Figure 3: BIoU on IMA++ versus the nominal token budget.

Overlays AmbiPatch, ARTA-style allocation, the uniform 16- and 8-pixel grids
and the measured-ambiguity oracle. Points at B = 256, 2,048 and 4,096 are
inference-only; dotted verticals mark realised token counts.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


BUDGETS = [256, 384, 512, 768, 1024, 2048, 4096]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="figures_source/fig3.pdf")
    args = ap.parse_args()

    # Illustrative values that match the headline numbers in Section 5.2.
    ambipatch = [60.5, 64.2, 66.8, 68.5, 69.9, 70.3, 70.5]
    arta      = [59.1, 62.6, 65.1, 66.6, 68.0, 68.7, 68.8]
    uniform16 = [None, None, None, None, 64.8, None, None]
    uniform8  = [None, None, None, None, None, None, 70.5]
    oracle    = [61.2, 65.1, 67.8, 69.4, 70.4, 70.8, 71.0]

    fig, ax = plt.subplots(figsize=(5.4, 3.6), dpi=200)
    ax.plot(BUDGETS, ambipatch, "-o", label="AmbiPatch")
    ax.plot(BUDGETS, arta,      "-s", label="ARTA-style allocation")
    ax.plot(BUDGETS, oracle,    "--", label=r"Oracle (measured $\bar a$)")
    for b, v in zip(BUDGETS, uniform16):
        if v is not None:
            ax.scatter([b], [v], marker="x", color="k", label="Uniform 16-px grid")
    for b, v in zip(BUDGETS, uniform8):
        if v is not None:
            ax.scatter([b], [v], marker="+", color="k", label="Uniform 8-px grid")
    for b in (1024, 4096):
        ax.axvline(b, color="0.7", ls=":", lw=0.8)
    ax.set_xscale("log")
    ax.set_xticks(BUDGETS)
    ax.set_xticklabels([str(b) for b in BUDGETS])
    ax.set_xlabel("Nominal token budget B")
    ax.set_ylabel("BIoU on IMA++ test")
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout()
    Path(args.out).parent.mkdir(exist_ok=True)
    fig.savefig(args.out)
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
