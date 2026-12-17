"""Reproducible numerical error audit for the redesigned sRGB/OKLab core."""

import json
from pathlib import Path

import numpy as np

from awesomefigures import colors, diagnostics, palettes


def run() -> dict:
    rng = np.random.default_rng(2027)
    data = rng.random((1000, 3))
    linear_error = []
    oklab_error = []
    for c in data:
        linear = colors.srgb_to_linear(c)
        linear_error.append(float(np.max(np.abs(colors.linear_to_srgb(linear) - c))))
        oklab_error.append(
            float(np.max(np.abs(colors.oklab_to_linear_srgb(*colors.srgb_to_oklab(c)) - linear)))
        )
    gamut_errors = []
    chroma_reductions = 0
    for lightness in np.linspace(0, 1, 21):
        for hue in range(0, 360, 15):
            result = colors.map_oklch(float(lightness), 0.3, hue)
            actual = colors.srgb_to_oklch(result.rgb)
            gamut_errors.append(abs(float(actual[0]) - lightness))
            chroma_reductions += result.reduced
            assert colors.in_srgb_gamut(colors.srgb_to_linear(result.rgb))
    palette = palettes.maximin(5)
    report = diagnostics.diagnose_palette(palette.rgb, cvd=True)
    return {
        "seed": 2027,
        "random_rgb_samples": len(data),
        "maximum_srgb_roundtrip_error": max(linear_error),
        "maximum_oklab_linear_rgb_roundtrip_error": max(oklab_error),
        "gamut_samples": len(gamut_errors),
        "maximum_mapped_lightness_error": max(gamut_errors),
        "chroma_reductions": int(chroma_reductions),
        "palette": palette.hex,
        "background_contrasts": report.background_contrasts,
        "minimum_oklab_distance": report.minimum_oklab_distance,
        "cvd_minimum_distances": report.cvd_minimum_distances,
        "warnings": report.warnings,
    }


if __name__ == "__main__":
    path = Path(__file__).parent / "results" / "numerical.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(run(), indent=2) + "\n", encoding="utf-8")
    print(path.read_text())
