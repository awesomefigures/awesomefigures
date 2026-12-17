"""Data integrity, scoped styles, independent export format inspection."""

import json
import xml.etree.ElementTree as ET

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pytest
from matplotlib.axes import Axes
from PIL import Image
from pypdf import PdfReader

from awesomefigures import export, layout, styles, typography


def test_scoped_style_does_not_patch_axes_even_on_error():
    draw, scatter = Axes.draw, Axes.scatter
    before = mpl.rcParams.copy()
    with pytest.raises(RuntimeError), styles.FigureStyle().context():
        assert Axes.draw is draw and Axes.scatter is scatter
        assert mpl.rcParams["axes.spines.top"] is False
        raise RuntimeError("test")
    for key in ("axes.spines.top", "axes.prop_cycle", "font.family"):
        assert mpl.rcParams[key] == before[key]


def test_axes_style_keeps_limits_data_and_locators():
    fig, ax = plt.subplots()
    (line,) = ax.plot([1, 2, 3], [2, 7, 4])
    ax.set_xscale("log")
    ax.set_xlim(0.9, 4)
    ax.set_ylim(0, 8)
    before = ax.get_xlim(), ax.get_ylim(), ax.xaxis.get_major_locator()
    styles.apply_axes(ax, spine_offset_pt=3)
    assert (ax.get_xlim(), ax.get_ylim(), ax.xaxis.get_major_locator()) == before
    np.testing.assert_array_equal(line.get_xdata(), [1, 2, 3])
    np.testing.assert_array_equal(line.get_ydata(), [2, 7, 4])
    plt.close(fig)


def test_strict_font_and_units():
    assert typography.Typography(strict=True).resolve().is_file()
    with pytest.raises(ValueError):
        typography.Typography(family="NoSuchAwesomeFiguresFont", strict=True).resolve()
    assert layout.FigureSize(72, 144, "pt").inches() == (1, 2)
    assert layout.FigureSize(25.4, 50.8).inches() == (1, 2)


def test_export_formats_and_provenance(tmp_path):
    with styles.FigureStyle().context():
        fig, ax = plt.subplots(figsize=(3, 2))
        (line,) = ax.plot([0, 1, 2], [0, 2, 1])
        ax.set(xlabel="Index", ylabel="Measurement")
        fig.tight_layout()
        for ext in ("pdf", "svg", "png", "tiff"):
            path = export.save(
                fig,
                tmp_path / f"figure.{ext}",
                settings=export.ExportSettings(dpi=100, transparent=True),
                provenance={"example": "fixed observations"},
            )
            manifest = json.loads(path.with_suffix(path.suffix + ".json").read_text())
            assert manifest["size_inches"] == [3, 2]
            assert manifest["configuration"]["example"] == "fixed observations"
            assert len(manifest["sha256"]) == 64
            if ext == "pdf":
                page = PdfReader(path).pages[0]
                assert (float(page.mediabox.width), float(page.mediabox.height)) == (216, 144)
                assert page.get_contents().get_data()
                fonts = page["/Resources"]["/Font"]
                assert fonts
                font = next(iter(fonts.values())).get_object()
                descriptor = font["/DescendantFonts"][0].get_object()["/FontDescriptor"]
                assert "/FontFile2" in descriptor
            elif ext == "svg":
                root = ET.parse(path).getroot()
                assert root.attrib["width"] == "216pt" and root.attrib["height"] == "144pt"
                assert any(el.tag.endswith("path") for el in root.iter())
            else:
                with Image.open(path) as image:
                    assert image.size == (300, 200)
                    assert image.mode == "RGBA" and image.getpixel((0, 0))[3] == 0
        np.testing.assert_array_equal(line.get_ydata(), [0, 2, 1])
        plt.close(fig)


def test_legacy_context_restores_owned_method_hooks():
    import awesomefigures as af

    af.set_style("default")
    draw, scatter = Axes.draw, Axes.scatter
    with af.style_context("elegante", use_tex=False):
        assert Axes.draw is not draw
        assert Axes.scatter is not scatter
        with af.style_context("default"):
            assert Axes.draw is draw
        assert Axes.draw is not draw
    assert Axes.draw is draw
    assert Axes.scatter is scatter
    with pytest.raises(ValueError):
        af.set_style("heri", font="DejaVu Sans", use_tex=True)
    assert Axes.draw is draw
