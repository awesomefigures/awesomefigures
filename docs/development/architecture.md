# Architecture and audit

Baseline: `d673decd59132094d0763c9e22d4fd6098ff6def` (main).
The personal fork also had two independently maintained branches, which this
work intentionally does not merge, delete, or overwrite.

## Findings

| Area | Baseline finding | Decision |
|---|---|---|
| Imports | Root eagerly imported Matplotlib, Colorspacious and publication code; style generated colors at import | Lazy explicit root exports and NumPy-only core |
| Color | sRGB parsing, luminance, OKLab and gamut lived together; no inverse OKLab API | Cohesive colors modules; retain published matrices, add inverse and endpoint guards |
| Gamut | Near-black cube-root sensitivity means absolute linear RGB tolerance can alter OKLab lightness | Exact black/white endpoints and scale-aware boundary tolerance in new mapper |
| Palette | Hue/luminance construction was tied to one contrast ladder; no generalized optimized categorical or ordered generators | Retain contrast grid; add deterministic finite-domain maximin and two ordered palette families |
| Alpha | Encoded RGB arithmetic matched common rendering but was not a linear-light physical model | Explicit encoded/linear semantics, feasibility and residual reporting |
| Accessibility | Raster and vector previews already existed; no separate palette-wide threshold report | Add opaque palette diagnostics, distinguish background contrast from pairwise distances |
| Styles | Legacy `set_style` installs process-wide Axes method wrappers and draw-time geometry mutation; context restores rcParams and flags but not method identities | New hook-free scoped FigureStyle and explicit apply_axes; restore legacy method identities after a context or default reset |
| Export | Legacy tight cropping changes physical dimensions; exact manuscript path has special TeX/PDF constraints | Fixed-size vector-first save with sidecar; preserve paper/latex_style implementation and its trust contract |
| Typography | Legacy fallback and Utopia-specific TeX stack | Explicit physical point sizes and strict font resolution for new interface |
| Reproducibility | Saved notebook outputs, browser studio, TeX examples, prior branch research were valuable | Keep every historical artifact and old CI; add a numbered deterministic audit and gallery |
| Packaging | Existing src layout, MIT and setuptools were already appropriate; all dependencies mandatory | Retain layout and license, separate NumPy core from plotting, CVD, PDF auditing and dev/docs extras |

## Dependency direction

`colors` (NumPy) → `palettes` (NumPy, lazy colormap adapter);
`diagnostics` consumes colors and optionally Colorspacious;
`typography`, `styles`, `layout` and `export` separate rendering concerns
from numeric data. The legacy modules remain importable and the former numeric
implementations now forward to the new canonical modules. Existing
`publication`, `auto_publication`, `elegant`, `named_palettes`, browser
Studio and rendering accessibility subsystems remain intact. Their specialized
interfaces and tests are valuable; they are not replaced by a parallel
TeX compiler or new plotting engine.

## Boundaries and open work

This is a release-candidate restructuring, not a tagged stable release.
The legacy style path still uses monkey patches while active; they are now
removed on context exit or explicit default reset. Avoid it for new general figures. Do not mix legacy global styles with the hook-free context and
assume that it will deactivate pre-existing hooks. Exact TeX publication
intentionally uses the established legacy path for compatibility.

A future release may further split the legacy publication/lifecycle modules
after pinning downstream manuscript golden outputs. Independent reproduction
of the private TrendEstimation manuscript requires its source, fonts and
frozen figure inputs, and was not attempted. The names of new renderer
abstractions are decisions made for this candidate; they are not guarantees of
final public API stability until author review.
