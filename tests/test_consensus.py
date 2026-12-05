"""Tests for the consensus rule (majority vote with two-rater lesion tie)."""

import numpy as np
import pytest

from src.data.consensus import majority_vote, vote_fraction


def test_single_rater_passthrough():
    m = np.zeros((512, 512), dtype=np.uint8)
    m[100:200, 100:200] = 1
    y = majority_vote([m])
    assert np.array_equal(y, m)


def test_two_rater_tie_counts_as_lesion():
    a = np.zeros((4, 4), dtype=np.uint8); a[0, 0] = 1
    b = np.zeros((4, 4), dtype=np.uint8); b[0, 1] = 1
    y = majority_vote([a, b], side=4)
    # Each pixel has vote 0.5; with >= 0.5 lesion tie rule, both go to lesion.
    assert y[0, 0] == 1 and y[0, 1] == 1
    assert y[1, 0] == 0


def test_vote_fraction_in_zero_one():
    rng = np.random.default_rng(0)
    masks = [rng.integers(0, 2, (32, 32), dtype=np.uint8) for _ in range(5)]
    v = vote_fraction(masks, side=32)
    assert v.min() >= 0.0 and v.max() <= 1.0
