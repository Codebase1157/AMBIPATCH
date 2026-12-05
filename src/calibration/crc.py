r"""Conformal risk control for the ambiguity-scaled boundary band.

Half-width m_i = lambda * (a_hat_i + eps), with eps = 0.01 inside the product.
Band Y_out \ Y_in holds pixels whose distance of p_i from 1/2 is at most m_i.
L_j is the missed fraction of the consensus contour; L_j(lambda_max) = 0, so
the CRC fallback lambda_max = 1 / (2 eps) = 50 always satisfies the constraint
whenever n >= 1/alpha - 1.
"""

from __future__ import annotations

import numpy as np


EPS = 0.01
LAMBDA_MAX = 1.0 / (2.0 * EPS)   # 50.0


def _band_mask(p: np.ndarray, a_hat: np.ndarray, lam: float) -> np.ndarray:
    """Boolean mask of band pixels at threshold lam."""
    m = lam * (a_hat + EPS)
    return np.abs(p - 0.5) <= m


def contour_miss(p: np.ndarray, a_hat: np.ndarray, contour: np.ndarray, lam: float) -> float:
    """Fraction of the consensus contour that lies outside the band at lam."""
    total = contour.sum()
    if total == 0:
        return 0.0
    in_band = _band_mask(p, a_hat, lam)
    missed = (contour & ~in_band).sum()
    return float(missed) / float(total)


def calibrate_band(
    p_cal: list[np.ndarray],
    a_cal: list[np.ndarray],
    contour_cal: list[np.ndarray],
    alpha: float = 0.10,
    grid: int = 400,
) -> float:
    """Return the smallest lambda such that the empirical risk + finite-sample
    term is at most alpha. Right-continuous in lambda thanks to the closed band.
    """
    lams = np.linspace(0.0, LAMBDA_MAX, grid + 1)
    # Per-image risks across the grid.
    risks = np.stack([
        np.array([contour_miss(p, a, c, lam) for lam in lams])
        for p, a, c in zip(p_cal, a_cal, contour_cal)
    ])                                                       # (n, grid+1)
    n = risks.shape[0]
    pooled = risks.mean(axis=0)
    target = alpha - (1.0 - alpha) / (n + 1)
    valid = np.where(pooled <= target)[0]
    if len(valid) == 0:
        return float(LAMBDA_MAX)
    # Smallest lambda that satisfies CRC.
    return float(lams[valid[0]])


def apply_band(p: np.ndarray, a_hat: np.ndarray, lam: float):
    """Return (Y_in, Y_out) nested masks for an image at the chosen lam."""
    m = lam * (a_hat + EPS)
    y_out = p >= (0.5 - m)
    y_in = p >= (0.5 + m)
    return y_in.astype(np.uint8), y_out.astype(np.uint8)
