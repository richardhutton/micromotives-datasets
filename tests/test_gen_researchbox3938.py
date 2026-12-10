"""The researchbox3938 recipe (Zhang et al., the charity capacity curse, SS1B) and its answer key.

The generator reads the context and questions from the survey PDF's text layer and codes the
deposit's .xlsx. These tests stop a hand edit drifting from it, and check the facts the rows
rest on:

- the recipe and coded file are what the generator writes;
- the three on-screen copies of the context are word-identical, and the check that says so
  fails when one copy differs;
- recomputed from the BUILT rows, the paper's Table 2 (SS1B) choice share and perceived-need
  means and SDs come out to the two decimals printed; swapping charity A and B breaks it;
- the paper's "perceived capacity" figures are NOT the competence columns, asserted, so the
  mismatch the docstring reports stays visible.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox3938.py"
BUILT = REPO / "data" / "processed" / "researchbox3938_ss1b.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox3938", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox3938"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.PDF.exists(), reason="researchbox3938 deposit not fetched")


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("researchbox3938_ss1b not built")
    return pd.read_parquet(BUILT)


def test_only_ss1b_has_a_recipe() -> None:
    assert [p.stem for p in (REPO / "recipes").glob("researchbox3938_*.yaml")] == [
        "researchbox3938_ss1b"
    ]


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.recipe_path().read_text() == gen.render()
    load(gen.recipe_path())


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.data_file()).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_the_three_contexts_are_identical_and_the_check_catches_a_difference(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    a, b, c = gen.contexts()
    assert a == b == c
    assert "pre-existing" in a and "preexisting" not in a
    monkeypatch.setattr(gen, "contexts", lambda: [a, b, c.replace("1.2", "1.3")])
    with pytest.raises(AssertionError, match="contexts differ"):
        gen.context()


def _share_and_stats(df: pd.DataFrame, a: str, b: str) -> dict[str, float]:
    def col(task: str) -> pd.Series:
        return df[df["outcome"].str.startswith(task)]["response_num"]

    choice = df[df["task_num"] == 0]["response_num"]
    out = {"share_a": round(100 * float((choice == 1).mean()), 1)}
    for tag, q in (("a", a), ("b", b)):
        s = col(q)
        out[f"mean_{tag}"], out[f"sd_{tag}"] = round(float(s.mean()), 2), round(float(s.std()), 2)
    return out


# Table 2, Supplementary Study 1B: LCC (lower-capacity charity, A: WCR 0.8) vs HCC (B: 1.2).
TABLE2_NEED = {"share_a": 58.7, "mean_a": 5.61, "sd_a": 1.08, "mean_b": 3.64, "sd_b": 1.40}
TABLE2_CAPACITY = {"mean_a": 3.12, "sd_a": 1.52, "mean_b": 5.86, "sd_b": 1.03}
NEED_A, NEED_B = gen.QUESTIONS["need_a"], gen.QUESTIONS["need_b"]
COMP_A, COMP_B = gen.QUESTIONS["competence_a"], gen.QUESTIONS["competence_b"]


def test_table2_choice_share_and_need_reproduce_from_built_rows() -> None:
    df = built()
    assert len(df) == 750 and df["participant_id"].nunique() == 150
    assert _share_and_stats(df, NEED_A, NEED_B) == TABLE2_NEED


def test_swapping_the_charities_breaks_the_reproduction() -> None:
    assert _share_and_stats(built(), NEED_B, NEED_A) != TABLE2_NEED


def test_competence_is_not_the_papers_perceived_capacity() -> None:
    got = _share_and_stats(built(), COMP_A, COMP_B)
    assert (got["mean_a"], got["mean_b"]) == (4.44, 5.64)
    assert {k: got[k] for k in TABLE2_CAPACITY} != TABLE2_CAPACITY
