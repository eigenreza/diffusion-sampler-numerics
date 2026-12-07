"""Writing result files and figures in a reproducible form.

Result files are JSON with sorted keys and carry no dates, paths or machine
names, so that a rerun on another machine gives the same bytes when the
numbers agree. Figures are PNG files without text chunks.
"""

from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

import numpy as np


def _plain(value, digits=None):
    if isinstance(value, dict):
        return {str(k): _plain(v, digits) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v, digits) for v in value]
    if isinstance(value, np.ndarray):
        return _plain(value.tolist(), digits)
    if isinstance(value, (np.floating, float)):
        value = float(value)
        if not np.isfinite(value):
            return repr(value)
        return value if digits is None else float(f"{value:.{digits - 1}e}")
    if isinstance(value, (np.integer,)):
        return int(value)
    if isinstance(value, (np.bool_,)):
        return bool(value)
    return value


def write_json(path: Path, payload: dict, digits: int | None = None, indent: int | None = 1) -> Path:
    """Write a result file. Non-finite numbers are stored as the strings 'nan', 'inf', '-inf'.

    digits: if given, every number is rounded to that many significant digits.
    indent: None writes one line, which keeps large tables of numbers small.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    separators = (",", ":") if indent is None else None
    text = json.dumps(_plain(payload, digits), sort_keys=True, indent=indent, allow_nan=False, separators=separators)
    path.write_text(text + "\n", encoding="utf-8", newline="\n")
    return path


def read_json(path: Path) -> dict:
    """Read a result file written by `write_json`, turning the stored strings back into numbers."""

    def restore(value):
        if isinstance(value, dict):
            return {k: restore(v) for k, v in value.items()}
        if isinstance(value, list):
            return [restore(v) for v in value]
        if value in ("nan", "inf", "-inf"):
            return float(value)
        return value

    return restore(json.loads(Path(path).read_text(encoding="utf-8")))


def write_manifest(results: Path) -> Path:
    """Record software versions and the hash of every JSON result file under `results`.

    Files of the small test runs, in folders named `quick`, are left out.
    """
    import matplotlib
    import scipy

    results = Path(results)
    hashes = {}
    for path in sorted(results.rglob("*.json")):
        if path.name != "manifest.json" and "quick" not in path.relative_to(results).parts:
            hashes[path.relative_to(results).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    payload = {
        "software": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "matplotlib": matplotlib.__version__,
        },
        "sha256": hashes,
    }
    return write_json(results / "manifest.json", payload)


def save_figure(figure, path: Path, dpi: int = 160, vector: bool = False) -> Path:
    """Save a matplotlib figure as a PNG file without text chunks or a time stamp.

    With `vector`, a PDF file of the same name is written next to it. Its
    information entries for the date and for the software are left out, so
    that the same data give the same file.
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path, dpi=dpi, format="png", metadata={"Software": None})
    if vector:
        figure.savefig(path.with_suffix(".pdf"), format="pdf", metadata={"Creator": None, "Producer": None, "CreationDate": None})
    return path
