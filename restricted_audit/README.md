# ISIC 2024 restricted-cohort audit records

The ISIC 2024 SLICE-3D crops cannot be redistributed under data-use
agreement **ISIC-DUA-2026-0147** (executed 7 July 2026; release 2024.1.0).
This folder holds only the **non-identifying aggregate records** permitted
under the DUA, plus the selection script used to carve the 80,212-crop
evaluation subset from the challenge's held-out partition.

Files:

- `crop_counts_by_site.csv` – crop counts by (de-identified) site code.
- `crop_counts_by_class.csv` – crop counts by class (malignant / benign /
  biopsied) and malignancy subtype.
- `per_crop_metrics.csv` – one row per crop with its model outputs and
  metrics only (no image, no identifiers). The row order is shuffled.
- `selection_script.py` – deterministic selection of the primary lesion
  per imaged case, excluding any crop with a crop-level quality flag.
- `selection_log.txt` – the log that produced the counts.

The results on the restricted crops can be independently verified by any
party authorised to access the ISIC 2024 SLICE-3D release under the same
DUA.
