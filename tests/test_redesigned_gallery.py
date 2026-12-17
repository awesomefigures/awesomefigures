"""Run the fixed-data gallery end to end, not just its individual helpers."""

import subprocess
import sys
from pathlib import Path


def test_gallery(tmp_path):
    root = Path(__file__).resolve().parents[1]
    subprocess.run(
        [sys.executable, str(root / "examples/gallery/redesigned.py"), "--output", str(tmp_path)],
        check=True,
    )
    for suffix in ("svg", "pdf", "png"):
        assert (tmp_path / f"gallery.{suffix}").stat().st_size > 1000
        assert (tmp_path / f"gallery.{suffix}.json").exists()
