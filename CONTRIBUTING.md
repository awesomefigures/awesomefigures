# Contributing

Read [AGENTS.md](AGENTS.md) and [AI_HANDOFF.md](AI_HANDOFF.md).
Work on dedicated branches; keep experiments numbered and their inputs,
outputs and limitations committed. Never publish, merge or delete another
contributor's branch without approval.

```sh
python -m pip install -e ".[dev,docs]"
MPLBACKEND=Agg python -m pytest
sphinx-build -W -b html docs/source docs/_build/html
python -m build
```

Follow NumPy-style scientific docstrings, explicit color-space definitions,
type annotations and tests against independent reference cases. Run Ruff on
the redesigned modules; legacy lint cleanup is separate from scientific
changes. Do not weaken numerical tolerances to hide defects. Check vector
and raster outputs independently. TeX tests require a working TeX Live or
MiKTeX installation with PGF and preview; never execute untrusted TeX files.
