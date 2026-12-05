"""Logistic regression over frozen features plus band descriptors.

5-fold CV on the cohort's training split chooses L2 strength. Scaling and the
chosen L2 are frozen before test scoring. The nested comparison adds band
descriptors on top of a base model with lesion area, contrast c(x) and mean
predicted ambiguity (Section 3.5).
"""

from __future__ import annotations

import numpy as np
from sklearn.linear_model import LogisticRegressionCV
from sklearn.preprocessing import StandardScaler


L2_GRID = np.logspace(-3, 3, 13)


def fit_logistic(X: np.ndarray, y: np.ndarray, groups: np.ndarray | None = None):
    scaler = StandardScaler().fit(X)
    Xs = scaler.transform(X)
    clf = LogisticRegressionCV(
        Cs=1 / L2_GRID, cv=5, scoring="roc_auc",
        max_iter=2000, solver="lbfgs", n_jobs=-1,
    ).fit(Xs, y)
    return clf, scaler


def nested_increment(base_features, band_features, y, test_idx, metric_fn):
    """Compute metric(base) and metric(base + band) on the test split."""
    from numpy import concatenate as cat
    clf_b, sc_b = fit_logistic(base_features[~test_idx], y[~test_idx])
    clf_a, sc_a = fit_logistic(
        cat([base_features, band_features], axis=1)[~test_idx], y[~test_idx]
    )
    p_b = clf_b.predict_proba(sc_b.transform(base_features[test_idx]))[:, 1]
    p_a = clf_a.predict_proba(
        sc_a.transform(cat([base_features, band_features], axis=1)[test_idx])
    )[:, 1]
    return metric_fn(y[test_idx], p_b), metric_fn(y[test_idx], p_a)
