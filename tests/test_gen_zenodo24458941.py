"""The zenodo24458941 recipe (LSE Executive MSc dissertation, "Present Bias, Planning Fallacy
and Self-Directed Learning", 2026: a voluntary AI course described neutrally, as evenings
given up now, or as easy to fit around work; 306 working adults on Prolific).

The generator codes the deposit's human file from its text labels. These tests stop a hand
edit drifting from it, and check the facts the rows rest on from the raw files, without going
through the generator's coding:

- the recipe and coded file are what the generator writes;
- only people are built: the human file, all "Human", 306 of them, and no row of any
  LLM-generated file;
- every built row's arm and answer are re-derived from SDL_human_clean.csv read here
  directly: the arm is the row's Condition, the answer the authors' own *_num code (2 -
  Register_num for Register), for every person and task, nobody extra and nobody missing;
- the authors' effects.csv, Human rows, is reproduced from the BUILT rows: n and mean per
  arm for the five outcomes it reports, and the estimate (difference of means);
- each check is shown to fail on a broken input.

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
GEN = REPO / "scripts" / "gen_zenodo24458941.py"
BUILT = REPO / "data" / "processed" / "zenodo24458941.parquet"
ARM_OF_CONDITION = {"Control": 0, "PresentBias": 1, "PlanningFallacy": 2}
NUM_OF_TASK = [
    "DV_Course_1_num",
    "DV_Course_2_num",
    "DV_Course_4_num",
    "DV1d_num",
    "Register_num",
    "PlannedStart_num",
    "ExpectedCompletion_num",
    "MC1_num",
]
# effects.csv outcome label -> how to compute it from the built rows of one arm.
EFFECT_OUTCOMES = {
    "Enrolment intention (1-7)": "composite",
    "Registration (proportion)": 4,
    "General learning intention (1-7)": 3,
    "Planned start (1-6, higher = later)": 5,
    "Expected completion (1-6, higher = longer)": 6,
}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_zenodo24458941", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_zenodo24458941"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

needs_raw = pytest.mark.skipif(not gen.HUMAN.exists(), reason="zenodo24458941 not fetched")
needs_built = pytest.mark.skipif(
    not (gen.HUMAN.exists() and BUILT.exists()), reason="zenodo24458941 not built"
)


def built() -> pd.DataFrame:
    rows = pd.read_parquet(BUILT)
    return rows.assign(pid=rows["participant_id"].str.removeprefix("zenodo24458941:"))


def raw_long() -> pd.DataFrame:
    """The deposit's answers, one row per person and task, read directly."""
    d = pd.read_csv(gen.HUMAN)
    d["pid"] = [str(i) for i in range(1, len(d) + 1)]
    d["arm"] = d["Condition"].map(ARM_OF_CONDITION)
    long = d.melt(id_vars=["pid", "arm"], value_vars=NUM_OF_TASK, var_name="col")
    long["task_num"] = long["col"].map({c: i for i, c in enumerate(NUM_OF_TASK)})
    reg = long["col"] == "Register_num"
    long.loc[reg, "value"] = 2 - long.loc[reg, "value"]
    return long[["pid", "task_num", "arm", "value"]]


def compare(rows: pd.DataFrame, raw: pd.DataFrame) -> None:
    m = rows.merge(raw, on=["pid", "task_num"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["value"]).all(), "answer differs"
    assert (m["condition_num"] == m["arm"]).all(), "arm differs"


def arm_value(rows: pd.DataFrame, how: str | int) -> pd.Series:
    """One value per person, for the effects.csv outcome `how`."""
    if how == "composite":
        g = rows[rows["task_num"].isin([0, 1, 2])].groupby("pid")["response_num"]
        assert (g.size() == 3).all()
        return g.mean()
    one = rows[rows["task_num"] == how].set_index("pid")["response_num"]
    return (one == 1).astype(float) if how == 4 else one.astype(float)


def check_effects(rows: pd.DataFrame) -> None:
    eff = pd.read_csv(gen.EFFECTS)
    eff = eff[eff["sample"] == "Human"]
    assert len(eff) == 10
    arm_of = rows.drop_duplicates("pid").set_index("pid")["condition_num"]
    for _, e in eff.iterrows():
        treat = ARM_OF_CONDITION[e["comparison"].split(" vs ")[0]]
        v = arm_value(rows, EFFECT_OUTCOMES[e["outcome"]])
        a, b = v[arm_of.reindex(v.index) == treat], v[arm_of.reindex(v.index) == 0]
        label = f"{e['comparison']} / {e['outcome']}"
        assert (len(a), len(b)) == (e["n_treatment"], e["n_control"]), "n differs: " + label
        assert round(a.mean(), 4) == e["mean_treatment"], "mean differs: " + label
        assert round(b.mean(), 4) == e["mean_control"], "mean differs: " + label
        assert abs((a.mean() - b.mean()) - e["estimate"]) < 1e-4, "estimate differs: " + label


@needs_raw
def test_recipe_and_coded_file_are_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render_recipe()
    load(gen.RECIPE)
    assert gen.CODED.read_text() == gen.code().to_csv(index=False)


@needs_raw
def test_only_people_are_built() -> None:
    d = pd.read_csv(gen.HUMAN)
    assert gen.HUMAN.name == "SDL_human_clean.csv"
    assert len(d) == 306 and (d["RespondentSource"] == "Human").all()
    assert len(gen.code()) == 306
    # The LLM files sit beside it; the recipe names none of them.
    llm = [p.name for p in gen.HUMAN.parent.glob("*.csv") if p != gen.HUMAN]
    assert llm and all(name not in gen.RECIPE.read_text() for name in llm)
    assert load(gen.RECIPE).data_file == gen.CODED.name


@needs_raw
def test_a_synthetic_respondent_stops_the_build(monkeypatch: pytest.MonkeyPatch) -> None:
    d = pd.read_csv(gen.HUMAN)
    d.loc[0, "RespondentSource"] = "LLM"
    gen.human.cache_clear()
    monkeypatch.setattr(gen.pd, "read_csv", lambda *_a, **_k: d)
    try:
        with pytest.raises(AssertionError, match="non-human"):
            gen.human()
    finally:
        gen.human.cache_clear()


@needs_built
def test_built_rows_equal_the_deposit() -> None:
    rows = built()
    assert rows["pid"].nunique() == 306 and len(rows) == 306 * 8
    compare(rows, raw_long())


@needs_built
def test_authors_effects_reproduced() -> None:
    check_effects(built())


@needs_built
def test_checks_fail_on_a_broken_build() -> None:
    rows = built()
    raw = raw_long()
    bad = rows.copy()
    i = bad.index[bad["task_num"] == 5][0]
    bad.loc[i, "response_num"] = 7 - bad.loc[i, "response_num"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare(bad, raw)
    with pytest.raises(AssertionError, match="rows differ"):
        compare(rows[rows["pid"] != "1"], raw)
    swapped = rows.assign(condition_num=rows["condition_num"].map({0: 0, 1: 2, 2: 1}))
    with pytest.raises(AssertionError, match="arm differs"):
        compare(swapped, raw)
    with pytest.raises(AssertionError, match="differs"):
        check_effects(swapped)
    # Register coded the authors' way round (1 = register, 0 = no) is caught by the key.
    flipped = rows.copy()
    reg = flipped["task_num"] == 4
    flipped.loc[reg, "response_num"] = 3 - flipped.loc[reg, "response_num"]
    with pytest.raises(AssertionError, match="Registration"):
        check_effects(flipped)
    # "I wouldn't start" dropped as a non-answer moves the planned-start means.
    dropped = rows[~((rows["task_num"] == 5) & (rows["response_num"] == 6))]
    with pytest.raises(AssertionError, match="Planned start"):
        check_effects(dropped)
