"""`recipes/4kjtn.yaml` must stay exactly what `scripts/gen_4kjtn.py` derives.

The recipe is machine-generated (one arm per recorded combination of frames, question order
and answer-list direction), so the judgement lives in the generator and this
test stops the two drifting apart. It needs the gitignored deposit and skips without it.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_4kjtn.py"
DATA = REPO / "data" / "raw" / "4kjtn"


def _generator():  # type: ignore[no-untyped-def]
    spec = importlib.util.spec_from_file_location("gen_4kjtn", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_4kjtn"] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.skipif(not DATA.exists(), reason="4kjtn deposit not fetched (data/raw is gitignored)")
def test_the_recipe_is_exactly_what_the_generator_derives() -> None:
    gen = _generator()
    assert gen.RECIPE.read_text() == gen.render(), (
        "recipes/4kjtn.yaml and scripts/gen_4kjtn.py have diverged: "
        "run `uv run python scripts/gen_4kjtn.py --write` and read the diff"
    )
