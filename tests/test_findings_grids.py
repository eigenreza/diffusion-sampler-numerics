"""The stored findings of the study of time grids against the result files.

The paper on time grids takes every number from `results/findings/grids.json`
and from the tables `results/findings/tables/grids_*.md`. These tests fail
when those files no longer agree with the result files they are built from.
They are skipped in a tree where the experiments have not run yet.
"""

import json
import re
from pathlib import Path

import pytest

from sampler_numerics.experiments import findings_grids
from sampler_numerics.reporting import write_json

ROOT = Path(__file__).resolve().parent.parent
FINDINGS = ROOT / "results" / "findings"
STORED = FINDINGS / "grids.json"
STORED_QUICK = FINDINGS / "quick" / "grids.json"
needs_results = pytest.mark.skipif(
    not STORED.exists() or not (ROOT / "results" / "grids" / "grids_vp.json").exists(),
    reason="no result files; run `python tasks.py all` first",
)
needs_quick_results = pytest.mark.skipif(
    not STORED_QUICK.exists() or not (ROOT / "results" / "grids" / "quick" / "grids_vp.json").exists(),
    reason="no result files of the small configuration; run `python tasks.py all --quick` first",
)

# A table must fit the width of a page.
MAX_COLUMNS = 8
MAX_ROWS = 16


def assert_stored(folder: Path, payload: dict, tables: dict, tmp_path: Path) -> None:
    write_json(tmp_path / "grids.json", payload, digits=6)
    assert (tmp_path / "grids.json").read_text(encoding="utf-8") == (folder / "grids.json").read_text(encoding="utf-8")
    for name, text in tables.items():
        assert (folder / "tables" / f"grids_{name}.md").read_text(encoding="utf-8") == text, name
    assert {path.name for path in (folder / "tables").glob("grids_*.md")} == {f"grids_{name}.md" for name in tables}


@needs_results
def test_stored_findings_are_what_the_result_files_give(tmp_path):
    payload, tables = findings_grids.collect(ROOT)
    assert_stored(FINDINGS, payload, tables, tmp_path)


@needs_quick_results
def test_stored_findings_of_the_small_configuration_are_what_its_result_files_give(tmp_path):
    payload, tables = findings_grids.collect(ROOT, quick=True)
    assert_stored(FINDINGS / "quick", payload, tables, tmp_path)


@needs_results
def test_names_are_letters_and_every_number_has_text_source_and_description():
    payload, _ = findings_grids.collect(ROOT)
    assert payload["numbers"]
    for name, entry in payload["numbers"].items():
        assert re.fullmatch(r"[A-Za-z]+", name), name
        assert set(entry) == {"text", "source", "what"}, name
        assert entry["text"] not in ("", "n/a"), name


@needs_results
def test_tables_fit_a_page_and_use_plain_characters():
    _, tables = findings_grids.collect(ROOT)
    for name, text in tables.items():
        assert text.isascii(), name
        rows = [line for line in text.splitlines() if line.startswith("|")]
        widths = {len(row.strip().strip("|").split("|")) for row in rows}
        assert len(widths) == 1, name
        assert widths.pop() <= MAX_COLUMNS, name
        assert 1 <= len(rows) - 2 <= MAX_ROWS, name


def test_nothing_is_collected_without_result_files(tmp_path):
    assert findings_grids.collect(tmp_path) == ({"numbers": {}}, {})
    assert findings_grids.collect(tmp_path, quick=True) == ({"numbers": {}}, {})


@needs_results
def test_readme_block_is_what_the_stored_findings_give():
    readme = ROOT / "README.md"
    if not readme.exists():
        pytest.skip("no README")
    text = readme.read_text(encoding="utf-8")
    numbers = json.loads(STORED.read_text(encoding="utf-8"))["numbers"]
    block = findings_grids.readme_block(numbers)
    assert block is not None
    assert findings_grids.with_readme_block(text, block) == text


def test_block_replacement_keeps_the_text_outside_the_markers():
    text = f"before\n{findings_grids.README_BEGIN}\nold\n{findings_grids.README_END}\nafter\n"
    replaced = findings_grids.with_readme_block(text, "block\n")
    assert replaced == f"before\n{findings_grids.README_BEGIN}\nblock\n{findings_grids.README_END}\nafter\n"
    assert findings_grids.with_readme_block(replaced, "block\n") == replaced


def test_no_block_is_written_when_a_number_is_missing():
    names = findings_grids.README_NUMBERS
    assert findings_grids.readme_block({name: {"text": "1"} for name in names[1:]}) is None
    assert findings_grids.readme_block({}) is None


def test_every_figure_of_the_block_is_a_named_number_or_a_setting():
    """With each named number replaced by its name, only settings and values of eta remain as figures."""
    names = findings_grids.README_NUMBERS
    block = findings_grids.readme_block({name: {"text": f"<{name}>"} for name in names})
    for name in names:
        assert f"<{name}>" in block, name
    remaining = set(re.findall(r"\d+(?:\.\d+)?(?:e-\d+)?", re.sub(r"<\w+>", "", block)))
    values_of_eta = {"0", "0.5", "1"}
    budgets = {"8", "16", "32", "64"}
    rules = {f"{findings_grids.grid_tables.GAIN_THRESHOLD:g}", findings_grids.power(findings_grids.START_TOLERANCE)}
    assert remaining <= values_of_eta | budgets | rules
