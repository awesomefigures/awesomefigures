# Migrating from contrastcolors to awesomefigures

The PyPI distribution and Python import package are now **awesomefigures**.
The recommended alias is `af`:

```python
import awesomefigures as af
af.set_style('elegante')
```

To migrate a previously installed editable development environment:

```bash
python -m pip uninstall -y contrastcolors
python -m pip install -e .
```

The previous import name `contrastcolors` is no longer installed by this repository. Previously generated notebook outputs and published demonstration PDFs may still contain the old branding until rebuilt. The GitHub repository remains `heri-espino/Colors` and GitHub Pages URLs are unchanged for now. No PyPI upload or repository rename is performed in this change.

## Redesigned scientific APIs (1.0.0rc1 candidate)

| Existing functionality | Preferred modular interface |
| --- | --- |
| Color conversions, contrast, alpha | `awesomefigures.colors` |
| Contrast ladder / grid | `awesomefigures.palettes.contrast_grid` or existing `contrast_palette` |
| New fixed-lightness categories | `awesomefigures.palettes.categorical` |
| New constrained maximin categories | `awesomefigures.palettes.maximin` |
| Ordered colormaps | `palettes.sequential(...).as_cmap()`, `palettes.diverging(...).as_cmap()` |
| Existing named colors | `named_palette`, unchanged |
| New figure defaults | `styles.FigureStyle(...).context()` |
| Existing figure axes | `styles.apply_axes(ax)` |
| Exact dimensions and fixed-size output | `layout.FigureSize`, `export.save` |
| Existing exact manuscript integration | `paper`, `latex_style`, unchanged |
| Palette-level screening | `diagnostics.diagnose_palette` |

Old root exports remain callable. Numeric module paths forward to canonical
implementation modules. The default installation is NumPy-only; use
`pip install -e ".[plot]"` for the former plotting installation or
`.[publication]` for the TeX/PDF auditing path.

New export does not crop with tight bounding boxes or silently rasterize
artists. Explicitly rasterize dense collections where needed; exact
manuscript typography still requires the trusted TeX workflow. The legacy
styles and old saved figures are preserved, not silently reinterpreted.
