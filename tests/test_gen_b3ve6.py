"""`recipes/b3ve6.yaml` must stay exactly what `scripts/gen_b3ve6.py` derives.

The recipe is machine-generated (one arm per pregnancy profile as displayed; the six
rows in questionnaire order), so the judgement lives in the generator and this
test stops the two drifting apart. It needs the gitignored deposit and skips without it.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_b3ve6.py"
DATA = REPO / "data" / "raw" / "b3ve6" / "TESS 116 Simonovits" / "9089.116_TESS Simonovits.dta"


def _generator():  # type: ignore[no-untyped-def]
    spec = importlib.util.spec_from_file_location("gen_b3ve6", GEN)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules["gen_b3ve6"] = module
    spec.loader.exec_module(module)
    return module


@pytest.mark.skipif(not DATA.exists(), reason="b3ve6 deposit not fetched (data/raw is gitignored)")
def test_the_recipe_is_exactly_what_the_generator_derives() -> None:
    gen = _generator()
    assert gen.RECIPE.read_text() == gen.render(), (
        "recipes/b3ve6.yaml and scripts/gen_b3ve6.py have diverged: "
        "run `uv run python scripts/gen_b3ve6.py --write` and read the diff"
    )


@pytest.mark.skipif(not DATA.exists(), reason="b3ve6 deposit not fetched (data/raw is gitignored)")
def test_one_displayed_profile_is_one_arm() -> None:
    """Children codes 1-4 all show "0": they must share one arm, not split into several."""
    gen = _generator()
    arms = gen.build_arms()
    texts = [a["text"] for a in arms]
    assert len(texts) == len(set(texts))
    zero = [a for a in arms if a["factors"]["children"] == "0"]
    assert zero and all(a["raw_values"]["DOV_ATTRIBUTE_CHILDREN1"] == [1, 2, 3, 4] for a in zero)
