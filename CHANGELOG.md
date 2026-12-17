# Changelog

## 1.0.0rc1 (unreleased; review candidate)

- Extracted parsing, D65 sRGB/OKLab conversions, luminance, gamut and
  compositing into independent color modules, with compatibility imports.
- Added categorical hue construction, deterministic finite-grid maximin,
  sequential and odd-centered diverging palettes with gamut provenance.
- Added explicit linear-light compositing and palette-level diagnostic metrics.
- Restored historical Matplotlib method hooks on legacy style context exit/reset.
- Added hook-free FigureStyle, explicit axes styling, strict typography,
  physical units and fixed-size export/provenance.
- Retained existing 70 root exports lazily, publication/PGF integration,
  notebook gallery and browser Studio. No historical release rewritten.
- Split optional Matplotlib, CVD, publication, development and docs dependencies.

No stable tag, PyPI release or merge is authorized by this candidate.
