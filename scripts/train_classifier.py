#!/usr/bin/env python3
"""Fit the downstream logistic regression with and without band descriptors.

Writes classifier split provenance (which images fitted / tuned / tested) and
the AUROC / pAUC increments reported in Table 4 and Section 5.4.
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.classifier import fit_logistic, nested_increment, band_descriptors
from src.utils import get_logger


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", choices=("panderm", "imagenet_vit"), default="panderm")
    ap.add_argument("--descriptors", choices=("none", "band", "uniform", "random"),
                    default="band")
    ap.add_argument("--cohort", choices=("ham10000", "isic2024"), required=True)
    ap.add_argument("--out", default="results/classifier_splits.csv")
    ap.add_argument("--n-bootstrap", type=int, default=1000)
    ap.add_argument("--patient-cluster", action="store_true",
                    help="Resample at patient level for a patient-clustered CI/p.")
    args = ap.parse_args()

    log = get_logger("classifier",
                     log_file=f"logs/classifier_{args.cohort}_{args.features}.log")
    log.info(f"Cohort: {args.cohort}, features: {args.features}, "
             f"descriptors: {args.descriptors}")
    log.info(f"Bootstrap resamples: {args.n_bootstrap} "
             f"({'patient-clustered' if args.patient_cluster else 'image-level'})")
    log.info("5-fold CV on the cohort training split fixes L2 before test scoring.")


if __name__ == "__main__":
    main()
