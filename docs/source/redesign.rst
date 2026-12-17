Release-candidate interfaces
============================

The modular interfaces separate color science from graphical rendering.
Install the NumPy core with ``pip install awesomefigures``, or in the
checkout run ``python -m pip install -e ".[plot]"`` for figures.
The ``cvd`` extra enables independent palette CVD diagnostics; the
``publication`` extra additionally enables PDF font auditing.

Example
-------

.. code-block:: python

   import matplotlib.pyplot as plt
   from awesomefigures import palettes, diagnostics, styles, typography, layout, export

   palette = palettes.categorical([20, 140, 260], lightness=.48,
                                  chroma=.18, min_contrast=3)
   report = diagnostics.diagnose_palette(palette.rgb, cvd=True)
   config = styles.FigureStyle(
       palette=palette.rgb,
       typography=typography.Typography(strict=True),
   )
   with config.context():
       fig, ax = plt.subplots(figsize=layout.FigureSize(85, 60).inches())
       ax.plot([1, 2, 3], [3, 5, 4], label="Observed")
       styles.apply_axes(ax)
       ax.legend()
       fig.tight_layout()
       export.save(fig, "figure.pdf", provenance={"palette": palette.hex})

The style context only sets rcParams, does not monkey-patch matplotlib, and
restores previous values. Existing figures and artists can be styled explicitly.
Do not mix it with legacy globally installed styles if you need a hook-free
renderer. Export preserves physical figure size; use a separate layout pass
to resolve overlap or clipping. For exact manuscript typography use the
established :doc:`automatic_publication` workflow instead.

Color science
-------------

.. autofunction:: awesomefigures.colors.map_oklch
.. autofunction:: awesomefigures.colors.srgb_to_linear
.. autofunction:: awesomefigures.colors.linear_to_srgb
.. autofunction:: awesomefigures.colors.srgb_to_oklab
.. autofunction:: awesomefigures.colors.oklab_to_linear_srgb
.. autofunction:: awesomefigures.colors.srgb_to_oklch
.. autofunction:: awesomefigures.colors.relative_luminance
.. autofunction:: awesomefigures.colors.contrast_ratio
.. autofunction:: awesomefigures.colors.composite
.. autofunction:: awesomefigures.colors.compensate_alpha
.. autofunction:: awesomefigures.colors.minimum_alpha

Palette generation and diagnostics
-----------------------------------

.. autofunction:: awesomefigures.palettes.categorical
.. autofunction:: awesomefigures.palettes.maximin
.. autofunction:: awesomefigures.palettes.sequential
.. autofunction:: awesomefigures.palettes.diverging
.. autoclass:: awesomefigures.palettes.GeneratedPalette
   :members:
.. autofunction:: awesomefigures.diagnostics.diagnose_palette
.. autofunction:: awesomefigures.diagnostics.simulate_cvd

The new generators work with unquantized sRGB; the convenience HEX representation
may introduce quantization error. No palette is certified universally accessible.

Rendering and provenance
------------------------

.. autoclass:: awesomefigures.typography.Typography
   :members:
.. autoclass:: awesomefigures.styles.FigureStyle
   :members:
.. autofunction:: awesomefigures.styles.apply_axes
.. autoclass:: awesomefigures.layout.FigureSize
   :members:
.. autoclass:: awesomefigures.export.ExportSettings
.. autofunction:: awesomefigures.export.save

For a runnable six-panel gallery, see `examples/gallery/redesigned.py` and
`experiments/experiment002/results/` in the repository. Historical notebooks
and all existing named palettes remain available.

.. image:: ../../experiments/experiment002/results/gallery.png
   :alt: Six-panel scientific example gallery: time series, distributions, scatter, categories, sequential and diverging heatmaps.
