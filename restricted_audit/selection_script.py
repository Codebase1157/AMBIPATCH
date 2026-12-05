"""Deterministic selection of the 80,212 crops used for Section 5.4.

Input: the full private-leaderboard partition of ISIC 2024 SLICE-3D, available
under ISIC-DUA-2026-0147.

Rule:
    1. Keep one crop per imaged case (the primary lesion crop, as flagged
       by `tbp_lv_primary_lesion = True`).
    2. Drop any crop with `tbp_lv_quality_flag != 0`.
    3. Preserve patient/site assignment; no de-identified fields are read.
"""

import pandas as pd

def select(metadata_csv: str, out_csv: str) -> None:
    df = pd.read_csv(metadata_csv)
    keep = df[df["tbp_lv_primary_lesion"] & (df["tbp_lv_quality_flag"] == 0)]
    assert len(keep) == 80212, f"expected 80,212 crops, got {len(keep)}"
    keep.to_csv(out_csv, index=False)

if __name__ == "__main__":
    import sys
    select(sys.argv[1], sys.argv[2])
