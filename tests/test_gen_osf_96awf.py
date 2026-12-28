"""The osf_96awf recipe (correcting a misperceived union norm among young UK workers).

The generator reads the message and the outcome screens from the deposited materials and codes
the Qualtrics export merged with Prolific's file. These tests stop a hand edit drifting from it
and check the facts the rows rest on from the raw deposit, without the generator's coding:

- the recipe and coded file are what the generator writes;
- every built row's arm and three answers equal the export's, re-read here with pandas and the
  authors' merge (APPROVED Prolific rows, then complete cases) and their 1-7 scale;
- the control arm adds nothing, as the pre-registration states, and the treatment arm is the
  materials' message;
- the authors' models A.1 and B.1 (replication_code.R), re-run in R on the deposit, are
  reproduced from the BUILT rows: n, means and coefficients per arm;
- no Prolific ID reaches the coded file or the build;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_96awf.py"
BUILT = REPO / "data" / "processed" / "osf_96awf.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_96awf", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_96awf"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DOCX.exists(), reason="osf_96awf not fetched")

# replication_code.R's Study 2 sample and models A.1 / B.1, transcribed to base R (the script
# needs tidyverse) and run 28 Dec 2026 on data/raw/osf_96awf: arm -> (n, mean intention_scale,
# mean perception_scale, mean clicked).
AUTHORS_R = {
    0: (222, 4.162162162, 4.378378378, 0.03603603604),
    1: (222, 4.594594595, 5.139639640, 0.05405405405),
}
LIKELY = {
    "Extremely unlikely": 1,
    "Moderately unlikely": 2,
    "Slightly unlikely": 3,
    "Neither likely nor unlikely": 4,
    "Slightly likely": 5,
    "Moderately likely": 6,
    "Extremely likely": 7,
}


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_96awf not built")
    rows = pd.read_parquet(BUILT)
    return rows.assign(pid=rows["participant_id"].str.split(":", n=1).str[1])


def expected() -> pd.DataFrame:
    """Long (pid, task, arm, answer) from the export, read independently of the generator."""
    exp = pd.read_csv(gen.EXPORT)
    exp["pid"] = [f"r{i:03d}" for i in range(1, len(exp) + 1)]
    pro = pd.read_csv(gen.PROLIFIC)
    pro = pro[pro["status"] == "APPROVED"]
    m = exp.merge(pro, left_on="Prolific ID", right_on="participant_id").dropna()
    wide = pd.DataFrame(
        {
            "pid": m["pid"],
            "arm": m["condition"].astype(int),
            0: m["intention"].map(LIKELY),
            1: m["perception"].map(LIKELY),
            2: m["clicked"].astype(int),
        }
    )
    long = wide.melt(id_vars=["pid", "arm"], var_name="task_num", value_name="ans")
    return long.astype({"task_num": int})


def compare(rows: pd.DataFrame, exp: pd.DataFrame) -> None:
    m = rows.merge(exp, on=["pid", "task_num"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts()
    assert (m["condition_num"] == m["arm"]).all(), "arm differs"
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def test_only_one_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("osf_96awf*.yaml")) == ["osf_96awf"]


@needs_raw
def test_recipe_and_coded_file_are_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_built_rows_equal_the_export() -> None:
    rows, exp = built(), expected()
    assert len(rows) == len(exp) == 1332
    assert rows["pid"].nunique() == 444
    compare(rows, exp)


@needs_raw
def test_the_answer_check_catches_a_swapped_arm_and_a_changed_answer() -> None:
    rows, exp = built(), expected()
    with pytest.raises(AssertionError, match="arm differs"):
        compare(rows, exp.assign(arm=1 - exp["arm"]))
    changed = exp.copy()
    changed.loc[changed.index[0], "ans"] = changed.loc[changed.index[0], "ans"] + 1
    with pytest.raises(AssertionError, match="answer differs"):
        compare(rows, changed)


def arm_text_check(rows: pd.DataFrame, shared: str) -> None:
    """Control shows the shared text only; treatment adds the materials' message."""
    control = rows.loc[rows["condition_num"] == 0, "condition"].str.strip()
    treat = rows.loc[rows["condition_num"] == 1, "condition"]
    assert (control == shared.strip()).all(), "control text differs"
    tail = treat.str.slice(len(shared.strip()))
    assert treat.str.startswith(shared.strip()).all(), "treatment text differs"
    assert tail.str.contains("In fact, 82 out of 100 participants agreed", regex=False).all(), (
        "treatment text differs"
    )


@needs_raw
def test_control_adds_nothing_and_treatment_is_the_message() -> None:
    recipe = load(gen.RECIPE)
    shared = recipe.condition.shared_context or ""
    arm_text_check(built(), shared)
    prereg = json.loads((gen.RAW / "preregistration_8qrn3.json").read_text())
    conditions = prereg["data"]["attributes"]["registration_responses"]["conditions"]
    assert "control condition will not receive any such information" in conditions


@needs_raw
def test_the_arm_text_check_catches_swapped_arms() -> None:
    rows = built()
    shared = load(gen.RECIPE).condition.shared_context or ""
    with pytest.raises(AssertionError, match="text differs"):
        arm_text_check(rows.assign(condition_num=1 - rows["condition_num"]), shared)


def arm_results(rows: pd.DataFrame) -> dict[int, tuple[int, float, float, float]]:
    out = {}
    for arm, g in rows.groupby("condition_num"):
        by = g.groupby("task_num")["response_num"]
        out[int(arm)] = (
            int(by.size()[0]),
            float(by.mean()[0]),
            float(by.mean()[1]),
            float(by.mean()[2]),
        )
    return out


def reference_check(got: dict[int, tuple[int, float, float, float]]) -> None:
    for arm, ref in AUTHORS_R.items():
        g = got[arm]
        assert g[0] == ref[0], f"arm {arm} n differs"
        assert all(abs(a - b) < 1e-8 for a, b in zip(g[1:], ref[1:], strict=True)), (
            f"arm {arm} mean differs: {g}"
        )


@needs_raw
def test_the_authors_models_reproduce_from_the_built_rows() -> None:
    got = arm_results(built())
    reference_check(got)
    assert abs((got[1][1] - got[0][1]) - 0.4324324324) < 1e-8  # model A.1's coefficient
    assert abs((got[1][3] - got[0][3]) - 0.01801801802) < 1e-8  # model B.1's coefficient


@needs_raw
def test_the_reference_check_catches_one_more_click() -> None:
    got = arm_results(built())
    n, i, p, c = got[1]
    got[1] = (n, i, p, c + 1 / 222)
    with pytest.raises(AssertionError, match="arm 1 mean differs"):
        reference_check(got)


@needs_raw
def test_the_message_numbers_are_study_1s_results() -> None:
    agree, guess = gen.study1_numbers()
    assert round(agree) == 82 and round(guess) == 67


@needs_raw
def test_no_prolific_id_is_kept() -> None:
    ids = set(pd.read_csv(gen.EXPORT)["Prolific ID"])
    coded = pd.read_csv(gen.RAW / gen.DATA_FILE)
    assert not ids & set(coded["pid"]) and not ids & set(built()["pid"])
    text = (gen.RAW / gen.DATA_FILE).read_text()
    assert not any(i in text for i in ids)
