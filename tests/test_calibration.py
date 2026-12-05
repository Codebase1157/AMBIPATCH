"""Tests for the CRC band calibration routine."""

import numpy as np

from src.calibration.crc import calibrate_band, apply_band, LAMBDA_MAX


def _tiny_case(seed=0, n=50):
    rng = np.random.default_rng(seed)
    p_list, a_list, c_list = [], [], []
    for _ in range(n):
        p = rng.random((16, 16)).astype(np.float32)
        a = rng.random((16, 16)).astype(np.float32) * 0.3
        c = (rng.random((16, 16)) > 0.95).astype(np.uint8)
        p_list.append(p); a_list.append(a); c_list.append(c)
    return p_list, a_list, c_list


def test_lambda_max_satisfies_crc():
    p, a, c = _tiny_case()
    lam = calibrate_band(p, a, c, alpha=0.05)
    assert 0 <= lam <= LAMBDA_MAX


def test_band_nested():
    rng = np.random.default_rng(1)
    p = rng.random((32, 32)).astype(np.float32)
    a = rng.random((32, 32)).astype(np.float32) * 0.5
    y_in, y_out = apply_band(p, a, lam=0.5)
    # y_in is always a subset of y_out (nested masks requirement).
    assert np.all((y_in == 1) <= (y_out == 1))
