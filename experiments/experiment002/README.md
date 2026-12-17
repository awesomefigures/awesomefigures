# experiment002 — modular color and figure validation

## Purpose

Validate the redesigned numerical color core and demonstrate the hook-free
figure pipeline without touching scientific results or manuscript files.

## Reproduce

From the root, with Python 3.10+:

```sh
python -m pip install -e ".[dev]"
MPLBACKEND=Agg python experiments/experiment002/validate.py
MPLBACKEND=Agg python examples/gallery/redesigned.py
python -m pytest tests/test_color_core.py tests/test_generated_palettes.py tests/test_explicit_figures.py tests/test_redesigned_gallery.py
```

The fixed RNG seed is 2027. The gallery uses synthetic distributions, time
series, scatter, categorical scores and sequential/diverging heatmaps.
Results include SVG, PDF, PNG and provenance sidecars. The PDF and SVG
preserve vectors; raster DPI is independent of their page geometry.

## Findings and next steps

See `results/numerical.json` and
[mathematical audit](../../docs/development/numerical-validation.md).
The RGB transfer and rounded-matrix round trips were within test tolerance;
the gamut endpoints require special cases because cube-root sensitivity
magnifies absolute RGB error near black. An ordinarily well-separated
palette can still contain close pairs in simulated CVD — do not certify
accessibility based on one distance criterion. Future work should optimize
multi-simulation separation and validate actual manuscript font/layout
regressions using author-provided frozen inputs.
