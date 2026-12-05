"""Per-contrast-tercile calibration (Section 3.4 and 5.3)."""

from __future__ import annotations

import numpy as np

from .crc import calibrate_band


def per_tercile_calibrate(
    p_cal, a_cal, contour_cal, contrast_cal,
    alpha: float = 0.10,
):
    """Fit one lambda per contrast tercile. Returns (edges, lambdas)."""
    contrast_cal = np.asarray(contrast_cal)
    e1, e2 = np.quantile(contrast_cal, [1 / 3, 2 / 3])
    edges = (-np.inf, e1, e2, np.inf)
    lambdas = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        idx = np.where((contrast_cal >= lo) & (contrast_cal < hi))[0]
        if len(idx) == 0:
            lambdas.append(1.0 / (2.0 * 0.01))   # fallback = LAMBDA_MAX
            continue
        lambdas.append(calibrate_band(
            [p_cal[i] for i in idx],
            [a_cal[i] for i in idx],
            [contour_cal[i] for i in idx],
            alpha=alpha,
        ))
    return edges, lambdas
