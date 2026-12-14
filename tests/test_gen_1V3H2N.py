"""The 1V3H2N recipe (Alvarado, Querubin, Scheve & Stasavage, JOP: Covid-19 and taxing the rich).

The generator takes the three texts from the pre-analysis plan and each person's arm and
answers from the Qualtrics export. These tests stop a hand edit drifting from it and check
the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, each person's arm is their `Treatment` in the export, read here
  without the generator, and each arm's text carries its own paragraph and no other's;
- from the BUILT rows, every categorical outcome reproduces the authors' own codebook
  tabulation (transcribed below as printed in Codebook.txt), and the sliders its missing
  counts.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_1V3H2N.py"
BUILT = REPO / "data" / "processed" / "1V3H2N.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_1V3H2N", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_1V3H2N"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAWDATA.exists(), reason="1V3H2N not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="1V3H2N not built")

# Codebook.txt, the authors' cleaned file: variable -> {code: count}, as printed. fair_profit
# is the authors' recoded variable (0 not enough, 1 fair, 2 too much).
CODEBOOK = {
    "tax_profits": {1: 93, 2: 264, 3: 338, 4: 1320, 5: 1982},
    "ubi": {1: 305, 2: 484, 3: 619, 4: 1243, 5: 1346},
    "min_wage": {1: 57, 2: 160, 3: 476, 4: 1246, 5: 2058},
    "unemp": {1: 350, 2: 927, 3: 1091, 4: 1003, 5: 626},
    "soc_spend": {1: 90, 2: 269, 3: 680, 4: 1568, 5: 1389},
    "rich_comp_burden": {1: 103, 2: 550, 3: 904, 4: 1628, 5: 812},
    "rich_comp_profit": {1: 79, 2: 381, 3: 605, 4: 1748, 5: 1184},
    "poor_comp_vat": {1: 91, 2: 352, 3: 929, 4: 1717, 5: 908},
    "poor_comp_welf": {1: 167, 2: 514, 3: 1089, 4: 1506, 5: 721},
    "corp_comp_profit": {1: 55, 2: 224, 3: 516, 4: 1726, 5: 1475},
    "fair_profit": {0: 199, 1: 1241, 2: 2556},
    "manip": {1: 148, 2: 514, 3: 587, 4: 1764, 5: 984},
    "post_trust_gvt": {1: 889, 2: 955, 3: 152, 4: 8},
}
# Built task -> codebook variable (the do-file's renames), and the code translation.
TASKS = {
    2: "tax_profits",
    3: "ubi",
    4: "min_wage",
    5: "unemp",
    6: "soc_spend",
    7: "rich_comp_burden",
    8: "rich_comp_profit",
    9: "poor_comp_vat",
    10: "poor_comp_welf",
    11: "corp_comp_profit",
    12: "fair_profit",
    13: "manip",
    14: "post_trust_gvt",
}
FAIR_PROFIT_TO_BUILT = {0: 1, 1: 2, 2: 3}  # not enough, fair, too much
SLIDER_MISSING = {0: 3, 1: 58}  # inc_rate, corp_rate: the codebook's "Missing ."
N = 3997


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@needs_built
def test_each_person_has_their_exported_arm(built: pd.DataFrame) -> None:
    export = pd.read_csv(gen.RAWDATA, sep="\t", dtype=str).iloc[2:]
    export = export[export["Consent"].eq("1")]
    want = export.set_index("ResponseId")["Treatment"].map(
        {"Control": 0, "T1": 1, "T2": 2, "T3": 3}
    )
    pid = built["participant_id"].str.split(":").str[-1]
    got = built.assign(pid=pid).groupby("pid")["condition_num"].agg(set)
    assert (got.map(len) == 1).all()
    assert len(got) == N
    assert got.map(min).sort_index().equals(want.loc[got.index].sort_index().astype(int))


@needs_built
def test_each_arm_carries_its_own_text(built: pd.DataFrame) -> None:
    text = built.groupby("condition_num")["condition"].agg(set)
    assert all(len(t) == 1 for t in text)
    t = {k: next(iter(v)) for k, v in text.items()}
    assert t[0] == "No stimulus was shown; the question was asked of everyone."
    for arm in (1, 2, 3):
        assert "nearly four times higher" in t[arm] and "£54 billion" in t[arm]
        assert t[arm].endswith("what the text you just read was about.")
    assert "Strict lockdowns" in t[2] and "Strict lockdowns" not in t[1] + t[3]
    assert "Second World War" in t[3] and "Second World War" not in t[1] + t[2]


@needs_built
def test_outcomes_reproduce_the_codebook(built: pd.DataFrame) -> None:
    for task, var in TASKS.items():
        counts = built.loc[built["task_num"].eq(task), "response_num"].astype(int).value_counts()
        want = CODEBOOK[var]
        if var == "fair_profit":
            want = {FAIR_PROFIT_TO_BUILT[k]: v for k, v in want.items()}
        assert counts.sort_index().to_dict() == want, (task, var)


@needs_built
def test_sliders_keep_every_answer(built: pd.DataFrame) -> None:
    for task, missing in SLIDER_MISSING.items():
        rows = built[built["task_num"].eq(task)]
        assert len(rows) == N - missing, task
        assert rows["response_num"].between(0, 100).all()
        assert (rows["outcome_type"] == "wide_numeric").all()
