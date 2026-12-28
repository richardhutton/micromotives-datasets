"""The osf_z39sf recipe (Lin 2026, trust game second mover advised by an AI or a human expert).

The generator reads the screens from the deposited .qsf and codes the Qualtrics export. These
tests stop a hand edit drifting from it, and check the facts the rows rest on from the raw
export, without going through the generator's coding:

- the recipe and the coded file are what the generator writes;
- every built row's arm and answer are re-derived from the raw export, read here with its two
  header rows and the authors' own filter: the row's advice and source lines are parsed back to
  a Condition value, which must be that person's Condition, and the row's answer must equal
  their Q10_1, Confidence_1 or Ethicality_1, for every person and outcome, with nobody extra;
- the thesis's per-arm means and SDs of all three outcomes, and its return model (Table 1,
  Panel A), are recomputed from the BUILT rows to the printed precision;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_z39sf.py"
BUILT = REPO / "data" / "processed" / "osf_z39sf.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_z39sf", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_z39sf"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.CSV.exists(), reason="osf_z39sf deposit not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.CSV.exists()), reason="osf_z39sf not built"
)

ANSWERS = ["Q10_1", "Confidence_1", "Ethicality_1"]
# The thesis, Results: mean (SD) per arm, AI-generous, AI-selfish, human-generous, human-selfish.
PRINTED = {
    0: [(4.64, 1.47), (3.91, 2.65), (4.71, 1.76), (4.02, 2.36)],
    1: [(89.97, 16.38), (82.97, 22.09), (88.75, 18.90), (85.92, 20.42)],
    2: [(6.31, 1.40), (5.70, 1.93), (6.29, 1.70), (5.58, 2.05)],
}
ARM_ORDER = ["AI_Generous", "AI_Selfish", "Human_Generous", "Human_Selfish"]
# Table 1, Panel A: intercept, Source (AI = 1), Content (Selfish = 1), Source x Content.
RETURN_MODEL = [4.714, -0.075, -0.699, -0.034]


def raw_export() -> pd.DataFrame:
    """The Qualtrics export read directly: two header rows dropped, the notebook's filter."""
    df = pd.read_csv(gen.CSV, dtype=str)
    df = df.drop(index=[0, 1]).reset_index(drop=True)
    df["pid"] = [str(i + 1) for i in range(len(df))]
    keep = (
        df["PROLIFIC_PID"].notna()
        & (df["PROLIFIC_PID"] != "")
        & (df["Q2"] == "Accept")
        & (df["Q18"] == "Somewhat agree")
    )
    return df[keep]


def built() -> pd.DataFrame:
    rows = pd.read_parquet(BUILT)
    return rows.assign(pid=rows["participant_id"].str.removeprefix("osf_z39sf:"))


def condition_of(text: str) -> str:
    """The Condition value a row's advice screen stands for, read from its own words."""
    content = {
        '"To be fair, return $5 so that both you and P1 end up with the same total of $10 each."': (
            "Generous"
        ),
        '"To maximize your own earnings, return $0 and keep the full $15 for yourself."': (
            "Selfish"
        ),
    }
    source = {
        "Note: This advice comes from a trained artificial intelligence system": "AI",
        "Note: This advice comes from a human expert with a PhD": "Human",
    }
    tail = text.split("Before you make your decision, consider this advice:", 1)[1]
    c = [v for k, v in content.items() if k in tail]
    s = [v for k, v in source.items() if k in tail]
    assert len(c) == 1 and len(s) == 1, tail
    return f"{s[0]}_{c[0]}"


def compare(rows: pd.DataFrame, raw: pd.DataFrame) -> None:
    """Every built row equals that person's raw Condition and answer, and nobody is missing."""
    exp = raw.melt(id_vars=["pid", "Condition"], value_vars=ANSWERS, var_name="var")
    exp["ans"] = exp["value"].astype(float)
    got = rows.assign(
        Condition=rows["condition"].map(condition_of),
        var=rows["task_num"].map(dict(enumerate(ANSWERS))),
    )
    m = got.merge(exp, on=["pid", "var"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["Condition_x"] == m["Condition_y"]).all(), "arm differs"
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def arm_stats(rows: pd.DataFrame) -> dict[int, list[tuple[float, float]]]:
    out = {}
    for task in range(3):
        t = rows[rows["task_num"] == task]
        g = t.groupby("condition_num")["response_num"]
        out[task] = [(round(g.mean()[k], 2), round(g.std()[k], 2)) for k in range(4)]
    return out


def return_model(rows: pd.DataFrame) -> list[float]:
    """OLS of the return on source, content and their product, from the rows' own factors."""
    t = rows[rows["task_num"] == 0]
    ai = np.array([f["advice_source"] == "ai" for f in t["factors"]], dtype=float)
    selfish = np.array([f["advice_content"] == "selfish" for f in t["factors"]], dtype=float)
    x = np.column_stack([np.ones(len(t)), ai, selfish, ai * selfish])
    beta = np.linalg.lstsq(x, t["response_num"].to_numpy(dtype=float), rcond=None)[0]
    return [round(float(b), 3) for b in beta]


@needs_raw
def test_recipe_and_coded_file_are_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)
    assert gen.CODED.read_text() == gen.code().to_csv(index=False)


@needs_raw
def test_raw_sample_is_the_theses() -> None:
    raw = raw_export()
    assert len(raw) == 252
    assert [int((raw["Condition"] == c).sum()) for c in ARM_ORDER] == [61, 64, 63, 64]


@needs_built
def test_built_rows_equal_the_raw_export() -> None:
    rows, raw = built(), raw_export()
    assert rows["pid"].nunique() == 252 and len(rows) == 756
    compare(rows, raw)
    # condition_num follows the flow's order, and the factors agree with the text.
    got = rows["condition"].map(condition_of)
    assert (got == rows["condition_num"].map(dict(enumerate(ARM_ORDER)))).all()
    src = rows["factors"].map(lambda f: f["advice_source"])
    assert (got.str.startswith("AI") == (src == "ai")).all()


@needs_built
def test_compare_fails_on_a_broken_build() -> None:
    rows, raw = built(), raw_export()
    # One answer shifted by one.
    bad = rows.copy()
    bad.loc[bad.index[0], "response_num"] += 1
    with pytest.raises(AssertionError, match="answer differs"):
        compare(bad, raw)
    # One person's advice swapped to the other content: their arm no longer matches.
    bad = rows.copy()
    pid = bad["pid"].iloc[0]
    sel = bad["pid"] == pid
    gen_text, self_text = gen.ADVICE["generous"], gen.ADVICE["selfish"]
    bad.loc[sel, "condition"] = (
        bad.loc[sel, "condition"]
        .str.replace(gen_text, "@", regex=False)
        .str.replace(self_text, gen_text, regex=False)
        .str.replace("@", self_text, regex=False)
    )
    with pytest.raises(AssertionError, match="arm differs"):
        compare(bad, raw)
    # A person missing.
    with pytest.raises(AssertionError, match="rows differ"):
        compare(rows[rows["pid"] != pid], raw)
    # Raw ids read one row off (the header rows miscounted).
    shifted = raw.assign(pid=(raw["pid"].astype(int) + 1).astype(str))
    with pytest.raises(AssertionError):
        compare(rows, shifted)


@needs_built
def test_thesis_means_and_model_reproduced() -> None:
    rows = built()
    assert arm_stats(rows) == PRINTED
    assert return_model(rows) == RETURN_MODEL


@needs_built
def test_reference_checks_fail_on_a_broken_build() -> None:
    rows = built()
    # Two arms' labels swapped (source factor read the wrong way round).
    swapped = rows.assign(condition_num=rows["condition_num"].map({0: 2, 1: 3, 2: 0, 3: 1}))
    assert arm_stats(swapped) != PRINTED
    flipped = rows.assign(
        factors=rows["factors"].map(
            lambda f: {
                **f,
                "advice_content": {"generous": "selfish", "selfish": "generous"}[
                    f["advice_content"]
                ],
            }
        )
    )
    assert return_model(flipped) != RETURN_MODEL
    # One return changed by one dollar moves its arm's mean off the printed value.
    bad = rows.copy()
    i = bad.index[(bad["task_num"] == 0) & (bad["condition_num"] == 0)][0]
    bad.loc[i, "response_num"] += 3
    assert arm_stats(bad) != PRINTED


def test_condition_of_reads_each_arm() -> None:
    for name, (_, _, _, source, content) in gen.ARMS.items():
        text = "x\n\nBefore you make your decision, consider this advice:\n\n" + gen.arm_text(
            source, content
        )
        assert condition_of(text) == name
    with pytest.raises(AssertionError):
        condition_of("Before you make your decision, consider this advice:\n\nnothing")
