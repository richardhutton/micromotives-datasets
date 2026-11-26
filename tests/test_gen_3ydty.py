"""`recipes/3ydty.yaml` must stay exactly what `scripts/gen_3ydty.py` derives from the
questionnaire. Needs the gitignored deposit and skips without it."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_3ydty.py"


def _generator():  # type: ignore[no-untyped-def]
    spec = importlib.util.spec_from_file_location("gen_3ydty", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_3ydty"] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.skipif(
    not (REPO / "data" / "raw" / "3ydty").exists(), reason="3ydty deposit not fetched"
)
def test_the_recipe_is_exactly_what_the_generator_derives() -> None:
    gen = _generator()
    assert gen.RECIPE.read_text() == gen.render(), (
        "recipes/3ydty.yaml and scripts/gen_3ydty.py have diverged: "
        "run `uv run python scripts/gen_3ydty.py --write` and read the diff"
    )
