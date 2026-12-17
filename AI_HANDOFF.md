# AwesomeFigures release-candidate handoff

Read the original publication handoff in `AI_HANDOFF/publication_automation.md`
and the [architecture audit](docs/development/architecture.md).
The scientific validation methods and evidence are in
[docs/development/numerical-validation.md](docs/development/numerical-validation.md).
See `experiments/experiment002` for the deterministic new results.

Main and two existing review branches were not modified. This branch is a
candidate and must not be merged or released without review. The exact TeX
publication integration is preserved and remains a separate acceptance gate.

Use new modules in `src/awesomefigures/colors`, `palettes`, `diagnostics`,
`styles`, `layout`, `typography`, and `export` for new code. Preserve
compatibility imports until author review, particularly for historical
publication and notebook use. The old automatic draw hooks are legacy
behavior, not part of the hook-free path.

Next: review CI, verify actual TrendEstimation figures against author-owned
frozen inputs, reconcile independently active release-readiness work, and
approve final stable version only after all required gates pass.

Validation evidence: [testing report](docs/development/testing.md).
A usable TeX engine and a full Jupyter kernel path remain acceptance gates.
The ordinary Python notebook code cells and strict Sphinx saved-output build
passed locally; historical notebook files were not overwritten.
