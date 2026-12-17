"""Deterministic multi-panel gallery for the redesigned interfaces."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from awesomefigures import diagnostics, export, layout, palettes, styles, typography


def render(output: Path) -> None:
    """Render fixed synthetic examples; no fitting or external data downloads."""
    rng = np.random.default_rng(2027)
    palette = palettes.maximin(4, min_contrast=3)
    sequential = palettes.sequential(64, hue=250)
    diverging = palettes.diverging(65)
    config = styles.FigureStyle(
        typography=typography.Typography(strict=True),
        palette=palette.rgb,
    )
    with config.context():
        fig, axes = plt.subplots(
            2, 3, figsize=layout.FigureSize(185, 125).inches(), layout="constrained"
        )
        x = np.linspace(0, 10, 80)
        for i in range(3):
            axes[0, 0].plot(x, np.sin(x / 2 + i / 2), markevery=13, label=f"Series {i + 1}")
        axes[0, 0].set(title="Time series", xlabel="Time", ylabel="Response")
        axes[0, 0].legend(fontsize=6)
        for i in range(3):
            axes[0, 1].hist(
                rng.normal(i / 2, 0.7, 150),
                bins=np.linspace(-3, 4, 16),
                histtype="step",
                label=f"Group {i + 1}",
            )
        axes[0, 1].set(title="Distributions", xlabel="Measurement", ylabel="Count")
        for i in range(3):
            axes[0, 2].scatter(
                rng.normal(i, 0.4, 45),
                rng.normal(i, 0.5, 45),
                c=[palette.rgb[i]],
                marker=["o", "s", "^"][i],
                s=12,
            )
        axes[0, 2].set(title="Scatter", xlabel="Feature 1", ylabel="Feature 2")
        axes[1, 0].bar(["A", "B", "C", "D"], [3, 5, 2, 4], color=palette.rgb)
        axes[1, 0].set(title="Categorical", ylabel="Score")
        a = np.arange(30).reshape(5, 6)
        image = axes[1, 1].imshow(a, cmap=sequential.as_cmap(), aspect="auto")
        fig.colorbar(image, ax=axes[1, 1], shrink=0.8)
        axes[1, 1].set(title="Sequential", xlabel="Column", ylabel="Row")
        image = axes[1, 2].imshow(
            np.sin(np.linspace(-2, 2, 36)).reshape(6, 6),
            cmap=diverging.as_cmap(),
            vmin=-1,
            vmax=1,
            aspect="auto",
        )
        fig.colorbar(image, ax=axes[1, 2], shrink=0.8)
        axes[1, 2].set(title="Diverging", xlabel="Column", ylabel="Row")
        for ax in axes.flat:
            styles.apply_axes(ax, grid=False)
        report = diagnostics.diagnose_palette(palette.rgb, cvd=True)
        provenance = {
            "seed": 2027,
            "palette": palette.hex,
            "sequential_hue": 250,
            "palette_method": "greedy finite-grid maximin",
            "minimum_oklab_distance": report.minimum_oklab_distance,
            "background_contrasts": report.background_contrasts,
            "typography": "DejaVu Sans",
            "dimensions_mm": [185, 125],
        }
        for suffix in ("pdf", "png", "svg"):
            export.save(fig, output / f"gallery.{suffix}", provenance=provenance)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("experiments/experiment002/results"))
    render(parser.parse_args().output)
