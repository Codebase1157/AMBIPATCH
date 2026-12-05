"""Tests for the 4-connected contour extractor."""

import numpy as np

from src.data.contour import extract_contour_4conn, contour_length


def test_empty_mask_empty_contour():
    m = np.zeros((16, 16), dtype=np.uint8)
    assert contour_length(m) == 0


def test_solid_square_contour_is_perimeter():
    m = np.zeros((16, 16), dtype=np.uint8)
    m[4:10, 4:10] = 1   # 6x6 square
    c = extract_contour_4conn(m)
    # Border ring of the square: 4*6 - 4 = 20 pixels.
    assert c.sum() == 20


def test_border_hugging_lesion_has_contour():
    """A lesion that touches the image border still has a contour because the
    outside of the frame is treated as background."""
    m = np.zeros((8, 8), dtype=np.uint8)
    m[0, :] = 1
    c = extract_contour_4conn(m)
    assert c[0, :].sum() == 8
