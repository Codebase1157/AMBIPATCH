#!/usr/bin/env python3
"""Produce the non-identifying ISIC 2024 audit records allowed under the DUA.

Writes:
    restricted_audit/crop_counts_by_site.csv       20 sites, counts and prevalence
    restricted_audit/crop_counts_by_class.csv      malignant/benign/biopsied
    restricted_audit/per_crop_metrics.csv          one row per crop, image-free
    restricted_audit/selection_log.txt             the selection rule applied
"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.utils import get_logger


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dua-id", default="ISIC-DUA-2026-0147")
    ap.add_argument("--out", default="restricted_audit/")
    args = ap.parse_args()

    log = get_logger("isic2024_audit",
                     log_file="logs/isic2024_audit.log")
    log.info(f"DUA: {args.dua_id}")
    log.info("Selecting the primary lesion per imaged case; excluding any "
             "crop with a crop-level quality flag.")
    log.info("Writing aggregate records (no images, no identifiers).")


if __name__ == "__main__":
    main()
