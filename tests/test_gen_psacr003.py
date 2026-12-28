"""The psacr003 recipes (Legate et al. 2022, PSA COVID-Rapid 003: a controlling, an
autonomy-supportive or no message about social distancing; English-language PSA samples in
the UK, US, Australia, Canada, New Zealand and Ireland).

The generator matches the authors' analysis file to the formr item data and codes the raw
formr answers. These tests stop a hand edit drifting from it, and check the facts the rows
rest on from the raw files, without going through the generator's coding:

- the recipes and coded files are what the generator writes;
- every built row's arm and answer are re-derived from the gvw56 item data, read here
  directly: the arm is the person's C3_group, the answer that person's formr code for the
  task's item, for every person and task, nobody extra and nobody missing;
- the code order: the label the deposit recorded with each answer (answer_choice) is the
  label the row's instruction gives that code, at both ends and the midpoint;
- the reversal: the authors' PSA_combined.csv, row by row (pid is its row), stores 8 - the
  built code for every 7-point item except the two r_manip items, and the built code itself
  for those and the weeks; its condition is the built arm;
- the authors' PSA sample sizes per country (supplement Table S1) are reproduced;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_psacr003.py"
KEYS = ["uk", "us", "au", "ca", "nz", "ie"]
PEOPLE = {"uk": 709, "us": 2861, "au": 503, "ca": 234, "nz": 140, "ie": 51}
TABLE_S1 = {
    "uk": "United Kingdom",
    "us": "United States",
    "au": "Australia",
    "ca": "Canada",
    "nz": "New Zealand",
    "ie": "Ireland",
}
ARM_OF_GROUP = {3: 0, 1: 1, 2: 2}  # formr C3_group -> condition_num
COMBINED_CONDITION = {"no_message": 0, "autonomy_message": 1, "controlling_message": 2}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_psacr003", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_psacr003"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
ITEM_OF_TASK = [item for item, _, _ in gen.OUTCOMES]


def built_path(key: str) -> Path:
    return REPO / "data" / "processed" / f"psacr003_psa_{key}.parquet"


needs_raw = pytest.mark.skipif(not gen.ITEMS.exists(), reason="psacr003 deposit not fetched")
needs_built = pytest.mark.skipif(
    not (gen.ITEMS.exists() and all(built_path(k).exists() for k in KEYS)),
    reason="psacr003 not built",
)


@cache
def raw_events() -> pd.DataFrame:
    """The gvw56 study-3 item data read directly: one row per answered event."""
    d = pd.read_csv(
        gen.ITEMS, usecols=["item_name", "answer", "answer_choice", "unique_id"], dtype=str
    )
    d = d[d["item_name"].str.startswith("C3_") & d["answer"].notna()]
    d["item"] = d["item_name"].str[3:].str.replace(r"_(no)?article$", "", regex=True)
    # Page buttons record their caption as the answer; every item answer is a number.
    d["code"] = pd.to_numeric(d["answer"], errors="coerce")
    d = d[d["code"].notna() & ~d["item"].str.startswith("page_")]
    d["code"] = d["code"].astype(int)
    return d


def built(key: str) -> pd.DataFrame:
    rows = pd.read_parquet(built_path(key))
    ids = pd.read_csv(gen.coded_path(key), usecols=["pid", "unique_id"], dtype=str)
    rows = rows.assign(pid=rows["participant_id"].str.removeprefix("psacr003:"))
    rows = rows.merge(ids, on="pid", how="left")
    assert rows["unique_id"].notna().all()
    return rows.assign(item=rows["task_num"].map(dict(enumerate(ITEM_OF_TASK))))


def raw_answers(rows: pd.DataFrame) -> pd.DataFrame:
    """Every answer of the built people to the built items, straight from gvw56."""
    ev = raw_events()
    ev = ev[ev["unique_id"].isin(set(rows["unique_id"])) & ev["item"].isin(ITEM_OF_TASK)]
    return ev[["unique_id", "item", "code", "answer_choice"]]


def compare(rows: pd.DataFrame, raw: pd.DataFrame) -> None:
    m = rows.merge(raw, on=["unique_id", "item"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["code"]).all(), "answer differs"


def check_arms(rows: pd.DataFrame) -> None:
    ev = raw_events()
    group = ev[ev["item"] == "group"].drop_duplicates("unique_id").set_index("unique_id")["code"]
    arm = rows["unique_id"].map(group).map(ARM_OF_GROUP)
    assert (arm == rows["condition_num"]).all(), "arm differs"


def _labels(outcome: str) -> dict[int, str]:
    """The code -> label pairs a row's instruction states."""
    return {int(c): lab for c, lab in re.findall(r'(\d+) means "([^"]+)"', outcome)}


def check_code_order(rows: pd.DataFrame, raw: pd.DataFrame) -> None:
    """The deposit's recorded label for each answer is what the instruction calls that code."""
    m = rows.merge(raw, on=["unique_id", "item"])
    # formr records no label for a select's answer (the week items), and always one for mc.
    weeks = m["item"].str.startswith(("socdistm", "avoidm_"))
    assert m.loc[~weeks, "answer_choice"].notna().all(), "an mc answer without its label"
    m = m[~weeks]
    for outcome, g in m.groupby("outcome"):
        for code, label in _labels(str(outcome)).items():
            seen = set(g.loc[g["response_num"] == code, "answer_choice"])
            assert seen <= {label}, f"code {code} is {seen}, instruction says {label!r}"


def check_reversal(rows: pd.DataFrame) -> None:
    """PSA_combined.csv, row pid, stores what THE REVERSAL says for every built answer."""
    c = pd.read_csv(gen.COMBINED).rename(columns={"Unnamed: 0": "row"})
    c["pid"] = c["row"].astype(str)
    c = c.rename(columns={"condition": "combined_arm"})
    col_of = {item: col for col, item in gen.COMBINED_ITEMS.items()}
    long = c.melt(id_vars=["pid", "combined_arm"], value_vars=list(col_of.values()), var_name="col")
    long["item"] = long["col"].map({v: k for k, v in col_of.items()})
    m = rows.merge(long, on=["pid", "item"], how="left")
    assert m["value"].notna().all(), "answer missing in PSA_combined"
    as_coded = m["col"].isin({"r_manip_2", "r_manip_3"}) | m["item"].str.startswith(
        ("socdistm", "avoidm_")
    )
    want = m["response_num"].where(as_coded, 8 - m["response_num"])
    assert (m["value"] == want).all(), "reversal differs"
    assert (m["combined_arm"].map(COMBINED_CONDITION) == m["condition_num"]).all(), "arm differs"


@needs_raw
@pytest.mark.parametrize("key", KEYS)
def test_recipes_and_coded_files_are_what_the_generator_writes(key: str) -> None:
    assert gen.recipe_path(key).read_text() == gen.render_recipe(key)
    load(gen.recipe_path(key))
    assert gen.coded_path(key).read_text() == gen.code(key).to_csv(index=False)
    assert gen.EXTRACT.read_text() == gen.extract()


@needs_built
@pytest.mark.parametrize("key", KEYS)
def test_built_rows_equal_the_deposit(key: str) -> None:
    rows = built(key)
    assert rows["pid"].nunique() == PEOPLE[key]
    raw = raw_answers(rows)
    compare(rows, raw)
    check_arms(rows)
    check_code_order(rows, raw)
    check_reversal(rows)


@needs_raw
def test_authors_sample_sizes_reproduced() -> None:
    supp = subprocess.run(
        ["pdftotext", "-layout", str(gen.RAW / "supp_2022.pdf"), "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    m = gen.matched()
    for key, name in TABLE_S1.items():
        line = next(ln for ln in supp.splitlines() if re.match(rf"{name}\s+\d\d/", ln))
        psa = int(line.split()[len(name.split()) + 1])
        assert len(m[m["COUNID"] == gen.COUNTRIES[key][0]]) == psa, key
    assert len(gen.combined()[gen.combined()["final"]]) == 18710


@needs_built
def test_checks_fail_on_a_broken_build() -> None:
    rows = built("ie")
    raw = raw_answers(rows)
    seven = rows["task_num"] < 16
    i = rows.index[seven][0]
    bad = rows.copy()
    bad.loc[i, "response_num"] = (
        8 - bad.loc[i, "response_num"] if bad.loc[i, "response_num"] != 4 else 1
    )
    with pytest.raises(AssertionError, match="answer differs"):
        compare(bad, raw)
    with pytest.raises(AssertionError, match="reversal differs"):
        check_reversal(bad)
    # A person dropped, or a task read off by one.
    with pytest.raises(AssertionError, match="rows differ"):
        compare(rows[rows["pid"] != rows["pid"].iloc[0]], raw)
    with pytest.raises(AssertionError):
        compare(rows.assign(item=rows["task_num"].map(dict(enumerate(ITEM_OF_TASK[1:])))), raw)
    # Arms swapped between the two messages.
    swapped = rows.assign(condition_num=rows["condition_num"].map({0: 0, 1: 2, 2: 1}))
    with pytest.raises(AssertionError, match="arm differs"):
        check_arms(swapped)
    with pytest.raises(AssertionError, match="arm differs"):
        check_reversal(swapped)
    # The whole 7-point coding reversed, answers and instruction together (the trap): the
    # answers still equal 8 - stored nowhere, and the instruction's labels name the wrong end.
    flipped = rows[seven].assign(response_num=8 - rows.loc[seven, "response_num"])
    with pytest.raises(AssertionError, match="reversal differs"):
        check_reversal(flipped)
    with pytest.raises(AssertionError, match="is "):
        check_code_order(flipped, raw)
    # The instruction's labels reversed while the codes stay right.
    relabelled = rows[seven].assign(
        outcome=rows.loc[seven, "outcome"]
        .str.replace('"Strongly agree"', '"X"')
        .str.replace('"Strongly disagree"', '"Strongly agree"')
        .str.replace('"X"', '"Strongly disagree"')
    )
    with pytest.raises(AssertionError, match="is "):
        check_code_order(relabelled, raw)
