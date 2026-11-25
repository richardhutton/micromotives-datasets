"""`recipes/c38xe.yaml` must stay exactly what `scripts/gen_c38xe.py` derives.

The recipe is machine-generated (one arm per candidate pair actually shown, in each
respondent's recorded row order), so the judgement lives in the generator and this
test stops the two drifting apart. It needs the gitignored deposit and skips without it.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_c38xe.py"
DATA = REPO / "data" / "raw" / "c38xe" / "Tess3_145_Hopkins_Client.sav"


def _generator():  # type: ignore[no-untyped-def]
    spec = importlib.util.spec_from_file_location("gen_c38xe", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_c38xe"] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.skipif(not DATA.exists(), reason="c38xe deposit not fetched (data/raw is gitignored)")
def test_the_recipe_is_exactly_what_the_generator_derives() -> None:
    gen = _generator()
    assert gen.RECIPE.read_text() == gen.render(), (
        "recipes/c38xe.yaml and scripts/gen_c38xe.py have diverged: "
        "run `uv run python scripts/gen_c38xe.py --write` and read the diff"
    )


def test_rows_follow_each_respondents_recorded_order() -> None:
    """Ledger 114: the table rows sit where TableRow_Order_A1-A7 recorded them."""
    gen = _generator()
    order = [3, 1, 2, 7, 6, 5, 4]  # attribute k's row position
    vl = {f"A{k}_Can1_Table1": {1: f"a{k}", 2: f"b{k}"} for k in range(1, 8)}
    text = gen.screen_text(1, 1, [1] * 7 + [2] * 7, order, vl)
    table = text.split("\n\n", 1)[1].split("\n")
    assert table[0] == "| Candidate 1 | Candidate 2"
    assert table[1:] == [
        "Issue Position | a2 | b2",
        "Issue Position | a3 | b3",
        "Party Affiliation | a1 | b1",
        "Gender | a7 | b7",
        "Race / Ethnicity | a6 | b6",
        "Annual Income | a5 | b5",
        "Religion | a4 | b4",
    ]
