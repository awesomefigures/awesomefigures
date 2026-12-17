"""Deterministic palettes, constraints, and quantitative accessibility screens."""

import numpy as np
import pytest

from awesomefigures import colors, diagnostics, palettes


def test_categorical_constraints_and_quantization():
    result = palettes.categorical([20, 140, 260], lightness=0.48, chroma=0.2, min_contrast=3)
    assert len(result.hex) == 3
    assert min(colors.contrast_ratio(rgb, "white") for rgb in result.rgb) >= 3
    assert all(len(h) == 7 for h in result.hex)
    with pytest.raises(ValueError, match="contrast"):
        palettes.categorical([0], lightness=0.95, min_contrast=7)


def test_maximin_selection_is_deterministic_and_feasible():
    p = palettes.maximin(5, min_distance=0.04)
    assert p == palettes.maximin(5, min_distance=0.04)
    report = diagnostics.diagnose_palette(p.rgb, cvd=True)
    assert min(report.background_contrasts) >= 3
    assert report.minimum_oklab_distance >= 0.04
    assert set(report.cvd_minimum_distances) == {"protanopia", "deuteranopia", "tritanopia"}
    with pytest.raises(ValueError, match="Insufficient"):
        palettes.maximin(20, hues=[5], lightness_levels=[0.5])
    with pytest.raises(ValueError, match="separation"):
        palettes.maximin(4, min_distance=9)


def test_ordered_lightness_and_center():
    p = palettes.sequential(21)
    labs = np.array([colors.srgb_to_oklab(rgb) for rgb in p.rgb])
    assert np.all(np.diff(labs[:, 0]) > 0)
    d = palettes.diverging(11)
    lch = np.array([colors.srgb_to_oklch(rgb) for rgb in d.rgb])
    np.testing.assert_allclose(lch[:, 0], lch[::-1, 0], atol=2e-7)
    assert lch[5, 1] < 1e-7
    with pytest.raises(ValueError, match="odd"):
        palettes.diverging(10)


def test_cvd_zero_severity_and_singleton():
    rgb = [[0.1, 0.3, 0.5], [0.8, 0.6, 0.4]]
    np.testing.assert_allclose(
        diagnostics.simulate_cvd(rgb, "protanopia", severity=0), rgb, atol=1e-14
    )
    assert diagnostics.diagnose_palette(["#123456"]).minimum_oklab_distance is None
    report = diagnostics.diagnose_palette(["white", "white"])
    assert report.minimum_oklab_distance == 0 and report.minimum_luminance_gap == 0
    assert len(report.warnings) == 2
