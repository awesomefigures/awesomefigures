# Validation status

Local Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, Colorspacious 1.1.2,
Sphinx 9.1.1; Agg renderer.

| Check | Observed |
| --- | --- |
| Baseline main pytest | 142 passed, 3 failed (TeX installation) |
| Candidate full pytest | 192 passed, same 3 failed |
| New numerical and figure tests | All passed |
| Notebook examples | All 13 notebooks' Python code cells executed in separate Python processes |
| Browser Studio | Node smoke test passed |
| Sphinx `-W` | Passed with saved notebook outputs and executed plot directives |
| Forced Jupyter kernel execution | Blocked: executor prohibits kernel TCP/network-interface operation; Python-cell check run separately |
| Gallery | PNG visually inspected; PDF/SVG/PNG and JSON manifests written |
| Export checks | PDF MediaBox/embedded TrueType font, SVG dimensions/paths, PNG/TIFF pixel dimensions and transparency |
| Clean initial wheel install | Passed in independent NumPy-only virtual environment |
| Clean initial sdist install | Passed in independent plotting/publication virtual environment |

The three unchanged integration failures are:

- `test_optional_real_tex_pgf_pdf_fonts_and_dimensions`
- `test_contrast_grid_hex_labels_compile_in_native_pgf`
- `test_optional_real_latex_probe_when_installed`

The executable `pdflatex` exists, but its format file and configuration
are absent and the local TeX installation lacks its PGF/preview resources.
The baseline reproduces this failure. Do not mark the actual TeX acceptance
gate complete until the real GitHub Actions workflow passes. No test was
removed or relaxed.

For clean source reproduction, use the repository, which includes all
historical notebook outputs and assets. The Python sdist contains package
source, scientific tests, text documentation and example sources; its
scope excludes the large historical notebook outputs and publications.
The CI workflow builds and uploads both distributions without publishing them.

## Remaining acceptance gates

- Review CI on supported Python versions, actual TeX and Jupyter execution.
- Reproduce author-provided TrendEstimation manuscript figures against
  frozen inputs and fonts; those private manuscript artifacts were not
  supplied and must never be committed without permission.
- Validate visual tolerance across platforms and actual publication contexts;
  no blanket accessibility, typographic or data-integrity certification.
- Review static typing across the retained legacy APIs, benchmark scaling,
  and decide whether to merge independent release-readiness work.
- Author approval before merging or tagging v1.0.0.
