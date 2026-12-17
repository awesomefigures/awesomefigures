"""Validation of the redesigned NumPy-only color core."""

import subprocess
import sys

import numpy as np
import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from awesomefigures import colors


def test_color_import_is_renderer_independent():
    subprocess.run(
        [
            sys.executable,
            "-c",
            (
                "import sys; from awesomefigures import colors, palettes; "
                "colors.map_oklch(.5,.1,45); palettes.sequential(3); "
                "assert 'matplotlib' not in sys.modules and 'colorspacious' not in sys.modules"
            ),
        ],
        check=True,
    )


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((1, 0, 0), (0.62795536, 0.22486306, 0.12584630)),
        ((0, 1, 0), (0.86643961, -0.23388757, 0.17949848)),
        ((0, 0, 1), (0.45201372, -0.03245698, -0.31152815)),
        ((1, 1, 1), (1, 0, 0)),
        ((0, 0, 0), (0, 0, 0)),
    ],
)
def test_reference_oklab(rgb, expected):
    # Ottosson (2020) published transformations; coefficients rounded to 10 digits.
    np.testing.assert_allclose(colors.srgb_to_oklab(rgb), expected, atol=5e-8, rtol=0)


def test_round_trip_random_and_boundary():
    rng = np.random.default_rng(479)
    for rgb in np.vstack([rng.random((400, 3)), [[0, 0, 0], [1, 1, 1], [1, 0, 0]]]):
        linear = colors.srgb_to_linear(rgb)
        np.testing.assert_allclose(colors.linear_to_srgb(linear), rgb, atol=2e-15, rtol=0)
        reconstructed = colors.oklab_to_linear_srgb(*colors.srgb_to_oklab(rgb))
        np.testing.assert_allclose(reconstructed, linear, atol=3e-7, rtol=0)


def test_wcag_and_compositing_reference():
    assert colors.relative_luminance("#FF0000") == pytest.approx(0.2126)
    assert colors.contrast_ratio("black", "white") == 21
    assert colors.contrast_ratio("#777777", "#FFFFFF") == pytest.approx(4.47808945)
    np.testing.assert_allclose(colors.composite("black", "white", 0.5), [0.5] * 3)
    np.testing.assert_allclose(
        colors.composite("black", "white", 0.5, space="linear"), [0.73535698] * 3
    )
    for space in ("linear", "encoded"):
        target = colors.composite("#FF0000", "#FFFFFF", 0.6, space=space)
        result = colors.compensate_alpha(target, alpha=0.6, space=space)
        assert result.feasible
        assert result.max_channel_error < 1e-12
        assert colors.minimum_alpha(target, space=space) == pytest.approx(0.6)
        assert not colors.compensate_alpha(
            "#000000", alpha=0.5, space=space, strategy="clip"
        ).feasible


@pytest.mark.parametrize("lightness", [0.0, 0.1, 0.4, 0.7, 0.95, 1.0])
@pytest.mark.parametrize("hue", [0.0, 55.0, 140.0, 215.0, 310.0])
def test_gamut_mapping(lightness, hue):
    result = colors.map_oklch(lightness, 0.45, hue)
    assert colors.in_srgb_gamut(colors.srgb_to_linear(result.rgb))
    assert 0 <= result.actual_chroma <= 0.45
    actual = colors.srgb_to_oklch(result.rgb)
    assert actual[0] == pytest.approx(lightness, abs=2e-7)
    assert actual[1] == pytest.approx(result.actual_chroma, abs=2e-7)
    if result.actual_chroma > 1e-4:
        assert (actual[2] - hue + 180) % 360 - 180 == pytest.approx(0, abs=0.015)


def test_invalid_shapes_and_nonfinite_parameters():
    assert not colors.in_srgb_gamut([0.5])
    assert not colors.in_srgb_gamut([0.5, 0.5, np.nan])
    with pytest.raises(ValueError):
        colors.linear_to_srgb([1, 2, np.nan])
    with pytest.raises(ValueError):
        colors.luminance_ladder(4, np.nan)
    with pytest.raises(ValueError):
        colors.map_oklch(0.5, 0.1, np.inf)


@given(st.tuples(*(st.floats(min_value=0, max_value=1, allow_nan=False) for _ in range(3))))
@settings(max_examples=100, derandomize=True, deadline=None)
def test_srgb_transfer_property(rgb):
    """Inverse transfer function remains accurate across admissible channels."""
    np.testing.assert_allclose(
        colors.linear_to_srgb(colors.srgb_to_linear(rgb)), rgb, atol=2e-15, rtol=0
    )
