"""Tests for the quadtree tokenizer: realised budget and leaf set properties."""

import pytest

from src.models.quadtree import QuadtreeTokenizer, realised_budget, Leaf


def test_realised_budget_is_256_plus_3k():
    for nominal, expected in [(256, 256), (384, 382), (512, 511),
                              (768, 766), (1024, 1024), (2048, 2047),
                              (4096, 4096)]:
        assert realised_budget(nominal) == expected


def test_leaves_tile_without_overlap():
    tok = QuadtreeTokenizer(budget=1024)
    # Score prefers the top-left leaf to force splits there.
    def score(leaf):
        return 1.0 if leaf.row < 64 and leaf.col < 64 else 0.1
    leaves = tok(score)
    # Every leaf has side in {32, 16, 8, 4}.
    assert all(L.side in (32, 16, 8, 4) for L in leaves)
    # Leaves fully tile the 512x512 image (sum of side^2 == 512^2).
    assert sum(L.side ** 2 for L in leaves) == 512 * 512


def test_budget_respected():
    tok = QuadtreeTokenizer(budget=1024)
    leaves = tok(lambda L: 1.0 if L.side > 4 else 0.0)
    assert len(leaves) <= 1024
