# Objective

Completely redesign, restructure, and polish the AwesomeFigures Python library:

[https://github.com/heri-espino/awesomefigures](https://github.com/heri-espino/awesomefigures)

Transform the existing codebase into a mature, modular, scientifically rigorous, well-documented Python package for publication-quality scientific visualization, perceptually informed color generation, and reproducible figure design.

Treat this as a comprehensive architectural redesign rather than an incremental refactoring exercise.

Backward compatibility with previous public APIs is not required. You may redesign interfaces, rename functions, reorganize modules, and eliminate obsolete implementations.

Prioritize mathematical correctness, perceptual accuracy, readability, maintainability, extensibility, graphical consistency, and scientific reproducibility.

The final objective is a polished first stable release, potentially designated v1.0.0 after successful validation and author approval.

Historical releases, commits, experimental records, and generated figures must remain preserved.

# 1. Repository reconnaissance

Before making changes, thoroughly inspect the entire repository, including:

- README.md and AGENTS.md.
- AI handoff documentation.
- Existing source code and public APIs.
- Color-generation algorithms.
- Color-space transformations.
- Palette-generation methods.
- Matplotlib integration.
- Typography and styling systems.
- Figure-export utilities.
- Tests, examples, notebooks, and documentation.
- Package configuration and GitHub Actions workflows.
- Historical implementations and architectural decisions.

Produce an architectural audit identifying:

- Duplicated implementations.
- Inconsistent public interfaces.
- Mathematical or colorimetric weaknesses.
- Numerical inaccuracies.
- Missing functionality or tests.
- Obsolete features.
- Unnecessary coupling.
- Hidden Matplotlib state mutations.
- Documentation deficiencies.

Preserve and understand the scientific motivation of the existing functionality before redesigning it.

# 2. Scientific identity and scope

AwesomeFigures should be a general-purpose scientific visualization library, built around three fundamental pillars:

1. Computational color science.
2. Scientific graphical design.
3. Reproducible publication-quality figure generation.

The library should provide scientifically defensible tools for constructing colors, palettes, styles, and graphical compositions.

It should not become an unnecessary replacement for Matplotlib.

Instead, it should complement Matplotlib through well-defined, composable, and independently testable functionality.

Matplotlib should remain responsible for rendering graphical objects, while AwesomeFigures should provide higher-level colorimetric, aesthetic, accessibility, layout, and publication-related abstractions.

# 3. Architectural redesign

Adopt the standard Python src layout and design a modular architecture.

The following structure is an initial proposal, not an inflexible requirement:

```
awesomefigures/
├── src/
│   └── awesomefigures/
│       ├── __init__.py
│       ├── colors/
│       │   ├── spaces.py
│       │   ├── conversions.py
│       │   ├── luminance.py
│       │   ├── contrast.py
│       │   ├── gamut.py
│       │   └── compositing.py
│       ├── palettes/
│       │   ├── categorical.py
│       │   ├── sequential.py
│       │   ├── diverging.py
│       │   ├── optimization.py
│       │   └── registry.py
│       ├── accessibility/
│       │   ├── color_vision.py
│       │   ├── distinguishability.py
│       │   └── diagnostics.py
│       ├── typography/
│       ├── styles/
│       ├── layout/
│       ├── matplotlib/
│       ├── export/
│       ├── validation/
│       ├── exceptions.py
│       └── typing.py
├── tests/
├── examples/
├── benchmarks/
├── experiments/
├── docs/
├── scripts/
├── pyproject.toml
├── environment.yml
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CITATION.cff
├── LICENSE
├── AGENTS.md
└── AI_HANDOFF.md
```

Adapt this architecture according to the actual functionality of the library.

Prefer high cohesion, low coupling, explicit data flow, and functional composition.

Avoid artificial abstractions, unnecessary inheritance hierarchies, duplicated functionality, and excessively fragmented modules.

Color-science algorithms must be independently usable without importing or initializing Matplotlib wherever feasible.

# 4. Mathematical and colorimetric foundations

Mathematical and colorimetric correctness must take precedence over subjective aesthetic judgments.

Audit every existing color transformation and palette-generation algorithm.

Distinguish carefully between:

- Encoded sRGB values.
- Linear RGB.
- Hexadecimal color representations.
- CIE XYZ.
- CIELAB.
- CIELCh.
- CAM02-UCS.
- OKLab.
- OKLCH.
- Relative luminance.
- Perceptual lightness.
- Chroma.
- Hue.

Implement or retain only the color-space transformations that are scientifically justified and appropriately validated.

For every transformation, specify:

- Mathematical formulation.
- Reference illuminant and white point, where applicable.
- Input and output domains.
- Numerical precision.
- Gamut limitations.
- Handling of out-of-range values.
- Relevant scientific references.

Do not confuse gamma-encoded RGB values with linear-light RGB values.

Do not treat Euclidean distance in arbitrary RGB representations as a reliable measure of perceptual color difference.

Where appropriate, validate implementations against established reference values and independent color-science libraries.

Avoid reimplementing reliable, maintained dependencies without a demonstrated scientific or architectural reason.

# 5. Palette generation

Design a coherent palette-generation framework supporting:

- Categorical palettes.
- Sequential palettes.
- Diverging palettes.
- Qualitative scientific comparisons.
- Custom user-defined color constraints.
- Perceptually informed hue, lightness, and chroma specification.

Preserve scientifically meaningful existing capabilities, including the library's customized hue, luminance, chroma, contrast, transparency, and background-preservation functionality.

Where palette generation involves optimization, explicitly define its objective function, constraints, feasible domain, numerical method, and failure conditions.

For example, a categorical palette may seek to maximize minimum perceptual separation:

[\
\max\_{c_1,\ldots,c_k}\
\min\_{i\ne j}\Delta E(c_i,c_j)\
]

subject to appropriate gamut, contrast, lightness, and accessibility constraints.

Select perceptual distance measures according to their scientific suitability.

Do not claim global optimality unless the algorithm provides a corresponding mathematical guarantee.

Document circumstances in which requested constraints are mutually incompatible.

# 6. Gamut mapping and compositing

Develop explicit and mathematically justified strategies for:

- Detecting out-of-gamut colors.
- Gamut mapping.
- Chroma reduction.
- Lightness preservation.
- Hue preservation.
- Transparency.
- Alpha compositing.
- Background-dependent perceived appearance.

Distinguish between physical linear-light compositing and the compositing behavior of particular graphics backends.

Do not silently clip colors when clipping substantially changes their perceptual characteristics.

If clipping is an available strategy, explicitly identify it as such.

Document whether a color-preservation operation targets the numerical color coordinates or the apparent color after rendering over a specified background.

Test compositing and gamut-mapping behavior against known reference cases.

# 7. Accessibility and graphical integrity

Accessibility should be an integral scientific feature rather than an optional marketing claim.

Where supported by validated methods, provide:

- Color-vision-deficiency simulation.
- Perceptual distinguishability metrics.
- Relative-luminance computations.
- Contrast-ratio analysis.
- Grayscale distinguishability assessment.
- Palette diagnostics.
- Warnings for problematic color combinations.

Distinguish contrast against a background from perceptual distinguishability between multiple graphical elements.

Do not claim that a palette is universally colorblind-safe or accessible solely because it satisfies one numerical criterion.

Encourage redundant graphical encodings, such as markers, line styles, patterns, and direct labels, when appropriate.

Preserve scientific data integrity in all graphical transformations.

Visualization utilities must never silently alter, aggregate, smooth, truncate, or normalize scientific data in ways that change their interpretation.

# 8. Matplotlib integration

Redesign Matplotlib integration around predictable, composable interfaces.

Support appropriate functionality for:

- Color cycles.
- Palette registration.
- Colormap registration.
- Axis styling.
- Detached spines.
- Tick placement.
- Grid customization.
- Legends.
- Figure and subplot layouts.
- Typography.
- Line and marker styling.
- Export configuration.

Avoid unexpected modifications of global rcParams.

Prefer explicit style objects, context managers, or functions that operate on specified Figure and Axes objects.

Where persistent global styling is intentionally supported, make that behavior explicit.

Ensure that styling operations do not unexpectedly change data limits, axis scales, tick locations, plot geometry, or scientific annotations.

Design interfaces that work naturally with existing Matplotlib figures.

# 9. Public API design

Create a concise, expressive, consistent public API.

Support two principal audiences:

1. Researchers who want convenient publication-ready graphics.
2. Advanced users who require direct access to color-science algorithms and detailed graphical settings.

A possible high-level API might be:

```python
import matplotlib.pyplot as plt
import awesomefigures as af

palette = af.palettes.categorical(
    hues=[70, 160, 250, 340],
    lightness=0.48,
    chroma=0.23,
    background="white",
)

with af.style("publication", palette=palette):
    fig, ax = plt.subplots()
    ax.plot(x, y)

af.export(fig, "figure.pdf")
```

This is illustrative, not a prescribed API. Design the final interface based on the scientific functionality and architectural requirements.

Clearly distinguish public APIs from internal implementations.

Avoid ambiguous parameter names. For example, a parameter called lightness must identify the relevant color-space definition rather than imply that all lightness measures are interchangeable.

For previously supported functionality, document the corresponding replacement in the redesigned API.

# 10. Typography and scientific figure design

Develop a coherent typography system supporting:

- Configurable font families.
- Mathematical notation.
- Unicode symbols.
- Publication-specific styling.
- Font-size hierarchies.
- Consistent figure dimensions.
- Accessible fallback fonts.

Avoid requiring proprietary fonts for the library's basic operation.

Where exact figure reproduction depends on a particular font, document the requirement and provide appropriate diagnostics.

Do not silently substitute a font when exact reproducibility is requested.

Support figure dimensions in appropriate scientific units, such as inches, millimeters, and points.

Design styling options suitable for journal articles, conference presentations, posters, and scientific reports.

Avoid assuming that a single aesthetic theme is optimal for every scientific discipline.

# 11. Scientific figure export

Develop a robust export system for commonly used scientific formats:

- PDF.
- SVG.
- PNG.
- TIFF, where supported.
- Other formats only when scientifically or practically justified.

Support:

- Vector graphics preservation.
- Configurable raster resolution.
- Transparent and opaque backgrounds.
- Appropriate font embedding.
- Selective rasterization of dense graphical elements.
- Consistent physical dimensions.
- Output metadata.
- Reproducible export settings.

Do not claim that increasing DPI improves the resolution of vector elements.

Preserve vector geometry wherever possible while allowing selective rasterization when necessary to control file size.

Validate exported files using independent checks of dimensions, readability, clipping, font behavior, transparency, and graphical completeness.

# 12. Software engineering standards

Adopt modern scientific Python development practices:

- PEP 8.
- PEP 257.
- NumPy-style scientific docstrings.
- Comprehensive Python type annotations.
- Ruff linting and formatting.
- Pytest.
- Appropriate static type checking.
- Explicit validation and informative exceptions.
- Minimal, justified dependencies.
- Platform-independent filesystem operations.

Avoid:

- Monolithic source files.
- Circular dependencies.
- Wildcard imports.
- Broad exception handling.
- Undocumented numerical constants.
- Silent color corrections.
- Unexplained mathematical approximations.
- Artist or renderer state mutations that are difficult to reverse.
- Machine-specific file paths.
- Excessive object-oriented complexity.

Separate pure mathematical functionality from graphical state management and filesystem operations wherever feasible.

# 13. Testing and scientific validation

Develop a comprehensive test suite containing:

- Unit tests.
- Integration tests.
- Regression tests.
- Property-based tests where appropriate.
- Numerical color-science tests.
- Matplotlib integration tests.
- Visual regression tests.
- Export validation tests.
- End-to-end scientific figure tests.

Validate properties including:

- Color-space round-trip transformations.
- Known colorimetric reference values.
- Relative-luminance calculations.
- Contrast-ratio calculations.
- Gamut detection and mapping.
- Alpha compositing.
- Hue and chroma constraints.
- Perceptual color separation.
- Palette determinism.
- Color-vision-deficiency simulation where implemented.
- Preservation of scientific data and axis geometry.
- Correct restoration of Matplotlib configuration after a style context exits.
- Successful PDF, SVG, and raster exports.

Use numerical tolerances justified by the underlying algorithms.

For visual regression tests, distinguish genuine graphical defects from harmless platform-dependent differences in fonts, antialiasing, and rendering.

Preserve existing publication-figure regression cases, including those used in the TrendEstimation manuscript.

Do not relax tests simply to make the restructuring pass.

# 14. Documentation

Rebuild the documentation as a professional scientific software reference.

Include:

- Installation instructions.
- Quick-start examples.
- Scientific motivation.
- Color-science foundations.
- Color-space definitions.
- Palette-generation methods.
- Accessibility considerations.
- Matplotlib integration.
- Typography.
- Figure composition.
- Export formats.
- Comprehensive API reference.
- Practical examples.
- Developer documentation.
- Numerical limitations and assumptions.
- Reproducibility guidance.

Create an extensive example gallery demonstrating the actual capabilities of the library.

Examples should include scientifically meaningful use cases:

- Statistical distributions.
- Time-series comparisons.
- Numerical benchmarks.
- Scatter plots.
- Heatmaps.
- Scientific multi-panel figures.
- Categorical comparisons.
- Sequential and diverging colormaps.

Demonstrate before-and-after styling examples where useful, without altering the scientific data.

Ensure that examples are executable and automatically tested.

Use academically appropriate, precise terminology throughout the documentation.

# 15. Packaging and dependency management

Create a clean, standards-compliant pyproject.toml.

Separate:

- Core color-science dependencies.
- Visualization dependencies.
- Optional export dependencies.
- Documentation dependencies.
- Testing and development dependencies.
- Benchmarking dependencies.

Provide a portable environment.yml.

Test installation in clean environments, as well as source and wheel distributions.

The library must import correctly without manually modifying PYTHONPATH.

Avoid unnecessary dependencies on TrendEstimation or any particular scientific research project.

Keep mathematical color functionality independently usable wherever technically feasible.

# 16. Research reproducibility and provenance

AwesomeFigures will subsequently be incorporated into an independent reproducibility repository accompanying a manuscript submitted to Computational Statistics & Data Analysis.

Therefore:

- Palette generation must be reproducible.
- Graphical parameters must be explicitly configurable.
- Figure-generation logic must be separable from experimental computations.
- Export settings must be reproducible.
- Software versions and rendering environments must be identifiable.
- Historical figures and styling configurations must remain preserved.

Provide a mechanism for documenting the configuration used to generate a scientific figure, including relevant palette parameters, styles, fonts, dimensions, backend, and export settings.

Follow FAIR4RS principles and established scientific software reproducibility practices.

Keep AwesomeFigures independent of the manuscript-specific reproducibility workflow.

# 17. GitHub and development workflow

Work exclusively on a dedicated restructuring branch.

Use logically separated commits documenting major architectural changes.

Maintain and update:

- AGENTS.md.
- AI_HANDOFF.md.
- CHANGELOG.md.
- Architectural documentation.
- Mathematical validation documentation.
- Testing documentation.
- Migration documentation.

Preserve the existing license and relevant third-party attribution notices.

Do not destroy historical branches, rewrite historical research records, force-push, merge the final pull request, or publicly release a stable version without explicit authorization.

Open a pull request containing the complete redesign, scientific justification, testing evidence, API changes, and documented limitations.

# 18. Final acceptance criteria

The restructuring is complete only when:

1. The architecture is coherent, modular, and scientifically justified.
2. Color-space transformations are numerically validated.
3. Palette-generation algorithms are clearly defined and tested.
4. Colorimetric terminology is consistent.
5. Matplotlib integration is predictable and composable.
6. Scientific data integrity is preserved.
7. Accessibility claims are supported and appropriately qualified.
8. Figure exports have been validated.
9. Automated tests pass in a clean environment.
10. Documentation and examples build and execute successfully.
11. Wheel and source distributions install correctly.
12. Historical scientific figures can be reproduced or documented differences are explicitly explained.
13. The library can be vendored into an independent reproducibility package.
14. All significant limitations are documented.

Do not claim completion while important scientific or software validation remains unfinished.

# 19. Final deliverables

Deliver:

- The fully restructured AwesomeFigures repository.
- An architectural report.
- A colorimetric and numerical validation report.
- A documented public API.
- A comprehensive automated test suite.
- Visual regression examples.
- Professional scientific documentation.
- A publication-ready example gallery.
- A migration report.
- A portable computational environment.
- A source distribution and wheel.
- A first stable release candidate.
- A pull request containing all completed work.

The overarching goal is to establish AwesomeFigures as a scientifically grounded, mathematically defensible, accessible, modular, and reproducible foundation for publication-quality scientific visualization.