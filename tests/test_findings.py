"""The stored findings against the result files, and the README against the stored findings.

The papers and the README take every number from `results/findings/`. These
tests fail when that folder no longer agrees with the result files it is
built from, or when the README no longer agrees with that folder. They are
skipped in a tree where the experiments have not run yet.
"""

import json
import re
from pathlib import Path

import pytest

from sampler_numerics.experiments import findings
from sampler_numerics.reporting import write_json

ROOT = Path(__file__).resolve().parent.parent
STORED = ROOT / "results" / "findings" / "order.json"
needs_results = pytest.mark.skipif(not STORED.exists(), reason="no result files; run `python tasks.py all` first")


@needs_results
def test_stored_findings_are_what_the_result_files_give(tmp_path):
    payload, tables = findings.collect(ROOT)
    write_json(tmp_path / "order.json", payload, digits=6)
    assert (tmp_path / "order.json").read_text(encoding="utf-8") == STORED.read_text(encoding="utf-8")
    folder = ROOT / "results" / "findings" / "tables"
    for name, text in tables.items():
        assert (folder / f"order_{name}.md").read_text(encoding="utf-8") == text, name
    assert {path.name for path in folder.glob("order_*.md")} == {f"order_{name}.md" for name in tables}


@needs_results
def test_readme_block_is_what_the_stored_findings_give():
    readme = ROOT / "README.md"
    if not readme.exists():
        pytest.skip("no README")
    text = readme.read_text(encoding="utf-8")
    numbers = json.loads(STORED.read_text(encoding="utf-8"))["numbers"]
    assert findings.with_readme_block(text, findings.readme_block(numbers)) == text


def test_block_replacement_keeps_the_text_outside_the_markers():
    text = f"before\n{findings.README_BEGIN}\nold\n{findings.README_END}\nafter\n"
    replaced = findings.with_readme_block(text, "block\n")
    assert replaced == f"before\n{findings.README_BEGIN}\nblock\n{findings.README_END}\nafter\n"
    assert findings.with_readme_block(replaced, "block\n") == replaced


def test_every_figure_of_the_block_is_a_named_number_or_a_setting():
    """With each named number replaced by its name, only settings and constants of the theorems remain as figures."""
    block = findings.readme_block({name: {"text": f"<{name}>"} for name in USED})
    for name in USED:
        assert f"<{name}>" in block, name
    remaining = set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"<\w+>", "", block)))
    settings = {"8", "16384", "1024", "7", "4", "95", "0.2", str(findings.SHARPNESS_FIRST_BUDGET), "3"}
    theorem_constants = {"8", "2"}
    assert remaining <= settings | theorem_constants


USED = [
    "SharpLowerMin", "SharpLowerMax", "SharpUpperMin", "SharpUpperMax", "LawsonKLGrowthVE",
    "KeepsL", "EntriesL", "KeepsK", "EntriesK",
    "UzeroWtwoVPMin", "UzeroWtwoVPMax", "UzeroWtwoVEMin", "UzeroWtwoVEMax", "UzeroVarSecondVPMin", "UzeroVarSecondVPMax",
    "GradedWtwoAgree", "GradedWtwoCases", "GradedVarianceAgree", "GradedVarianceCases",
    "ValidationPassed", "ValidationFailed", "ValidationNotAssessed",
    "MixFirstLGMin", "MixFirstLGMax", "MixSecondLGMin", "MixSecondLGMax", "MixRows", "MixKeeps", "MixReduced", "MixFew",
    "CrossInside", "CrossTotal",
]
