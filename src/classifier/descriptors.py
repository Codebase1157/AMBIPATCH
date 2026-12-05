"""Band descriptors used by the downstream logistic regression.

Section 3.5: the descriptor concatenates
    - the mean and SD of the per-contour-pixel m_i,
    - the coefficient of variation of m_i,
    - the fraction of polar directions with m_i above the image's median.
to the frozen PanDerm / ImageNet features.
"""

from __future__ import annotations

import numpy as np


def band_descriptors(a_hat: np.ndarray, contour: np.ndarray, lam: float,
                     eps: float = 0.01, n_sectors: int = 24) -> np.ndarray:
    m = lam * (a_hat + eps)
    pts = np.argwhere(contour == 1)
    if len(pts) == 0:
        return np.zeros(4, dtype=np.float32)
    m_pts = m[pts[:, 0], pts[:, 1]]
    mean = float(m_pts.mean())
    sd = float(m_pts.std())
    cov = sd / (mean + 1e-6)
    median = np.median(m_pts)
    # Polar profile fraction: sectors with any pixel above median.
    c = pts - pts.mean(axis=0)
    theta = np.arctan2(c[:, 0], c[:, 1])
    bins = np.floor((theta + np.pi) / (2 * np.pi) * n_sectors).astype(int)
    bins = np.clip(bins, 0, n_sectors - 1)
    frac = float(np.mean([
        (m_pts[bins == b] > median).any() if (bins == b).any() else False
        for b in range(n_sectors)
    ]))
    return np.array([mean, sd, cov, frac], dtype=np.float32)
