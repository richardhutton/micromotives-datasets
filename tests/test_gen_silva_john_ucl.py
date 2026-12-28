"""The silva_john_ucl recipe (a descriptive norm in UCL's late-fees reminder email).

The generator reads both emails from the paper's Appendix and codes the Figshare CSV. These
tests stop a hand edit drifting from it and check the facts the rows rest on from the raw
deposit, re-read here without the generator's coding:

- the recipe and coded file are what the generator writes;
- every built row's arm and answer equal the deposit's `treatment` and `paid_14days`, matched
  by year, round and id;
- each row's printed balance is that student's `initial_debt`, and the session is "2013/14"
  only for year 1;
- the two arms' emails differ by the one norm line, which only the treatment carries;
- the paper's numbers are reproduced from the BUILT rows: arm sizes, Table 1's year and round
  counts by arm, the four round sizes, the baseline rate and Model 1's logit coefficients;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_silva_john_ucl.py"
BUILT = REPO / "data" / "processed" / "silva_john_ucl.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_silva_john_ucl", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_silva_john_ucl"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.CSV.exists(), reason="silva_john_ucl not fetched")

# The paper (PLoS ONE 2017, e0177354): Table 1 and the Methods' round sizes, and Table 2's
# Model 1 (logit, treatment only), printed to three decimals.
PAPER_ARM_N = {0: 2135, 1: 2163}
PAPER_YEAR_BY_ARM = {(1, 0): 1135, (1, 1): 1136, (2, 0): 1000, (2, 1): 1027}
PAPER_ROUND_BY_ARM = {(1, 0): 732, (1, 1): 732, (2, 0): 1403, (2, 1): 1431}
PAPER_ROUND_SIZES = {(1, 1): 812, (1, 2): 1459, (2, 1): 652, (2, 2): 1375}
PAPER_TREATMENT_COEF = -0.027
PAPER_CONSTANT_ABS = 0.274  # printed without its sign; the logit of 0.432 is negative
PAPER_BASELINE = 0.43


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("silva_john_ucl not built")
    rows = pd.read_parquet(BUILT)
    pid = rows["participant_id"].str.split(":", n=1).str[1]
    parts = pid.str.extract(r"^y(\d)r(\d)_(\d+)$").astype(int)
    return rows.assign(year=parts[0], round=parts[1], id=parts[2])


def deposit() -> pd.DataFrame:
    """The Figshare CSV, read here with pandas and nothing else."""
    return pd.read_csv(gen.CSV)


def compare(rows: pd.DataFrame, dep: pd.DataFrame) -> None:
    m = rows.merge(dep, on=["year", "round", "id"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts()
    assert (m["condition_num"] == m["treatment"]).all(), "arm differs"
    assert (m["response_num"] == m["paid_14days"]).all(), "answer differs"


def test_only_one_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("silva_john*.yaml")) == ["silva_john_ucl"]


@needs_raw
def test_recipe_and_coded_file_are_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_built_rows_equal_the_deposit() -> None:
    rows, dep = built(), deposit()
    assert len(rows) == len(dep) == 4298
    assert rows["participant_id"].is_unique
    compare(rows, dep)


@needs_raw
def test_the_answer_check_catches_a_swapped_arm_and_a_changed_answer() -> None:
    rows, dep = built(), deposit()
    with pytest.raises(AssertionError, match="arm differs"):
        compare(rows, dep.assign(treatment=1 - dep["treatment"]))
    changed = dep.copy()
    changed.loc[changed.index[0], "paid_14days"] = 1 - changed.loc[changed.index[0], "paid_14days"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare(rows, changed)


def fill_check(rows: pd.DataFrame, dep: pd.DataFrame) -> None:
    """The printed balance is the student's initial_debt; the session shows only for year 1."""
    m = rows.merge(dep, on=["year", "round", "id"])
    shown = m["condition"].str.extract(r"The balance now due is £([0-9,]+\.\d\d)\.")[0]
    assert shown.notna().all(), "balance missing"
    value = shown.str.replace(",", "").astype(float)
    assert ((value - m["initial_debt"]).abs() < 0.005).all(), "balance differs"
    year1 = m["condition"].str.contains("enrolled for the 2013/14 session", regex=False)
    assert (year1 == (m["year"] == 1)).all(), "session differs"
    later = m["condition"].str.contains(gen.SESSION_FALLBACK, regex=False)
    assert (later == (m["year"] == 2)).all(), "session differs"


@needs_raw
def test_each_email_prints_the_students_own_balance() -> None:
    fill_check(built(), deposit())


@needs_raw
def test_the_fill_check_catches_a_shifted_balance_and_a_wrong_year() -> None:
    rows, dep = built(), deposit()
    with pytest.raises(AssertionError, match="balance differs"):
        fill_check(rows, dep.assign(initial_debt=dep["initial_debt"] + 1))
    wrong = rows.copy()
    first = wrong.index[wrong["year"] == 1][0]
    wrong.loc[first, "condition"] = wrong.loc[first, "condition"].replace(
        "the 2013/14 session", f"the {gen.SESSION_FALLBACK} session"
    )
    with pytest.raises(AssertionError, match="session differs"):
        fill_check(wrong, dep)


def arm_text_check(rows: pd.DataFrame) -> None:
    """The emails differ by the norm line alone, which only the treatment carries."""
    has_norm = rows["condition"].str.contains(gen.NORM_LINE, regex=False)
    assert (has_norm == (rows["condition_num"] == 1)).all(), "arm text differs"
    stripped = rows["condition"].str.replace(gen.NORM_LINE + "\n\n", "", regex=False)
    generic = stripped.str.replace(r"£[0-9,]+\.\d\d", "£X", regex=True).str.replace(
        gen.SESSION_FALLBACK, "2013/14", regex=False
    )
    assert generic.nunique() == 1, "arm text differs"


@needs_raw
def test_the_arms_differ_by_the_norm_line_only() -> None:
    arm_text_check(built())


@needs_raw
def test_the_arm_text_check_catches_swapped_arms() -> None:
    rows = built()
    with pytest.raises(AssertionError, match="arm text differs"):
        arm_text_check(rows.assign(condition_num=1 - rows["condition_num"]))


def logit(p: float) -> float:
    return math.log(p / (1 - p))


def reference_check(rows: pd.DataFrame) -> None:
    arm = rows.groupby("condition_num").size().to_dict()
    assert arm == PAPER_ARM_N, f"arm sizes differ: {arm}"
    by_year = rows.groupby(["year", "condition_num"]).size().to_dict()
    assert by_year == PAPER_YEAR_BY_ARM, f"year counts differ: {by_year}"
    by_round = rows.groupby(["round", "condition_num"]).size().to_dict()
    assert by_round == PAPER_ROUND_BY_ARM, f"round counts differ: {by_round}"
    assert rows.groupby(["year", "round"]).size().to_dict() == PAPER_ROUND_SIZES, "round sizes"
    rate = rows.groupby("condition_num")["response_num"].mean()
    assert round(float(rows["response_num"].mean()), 2) == PAPER_BASELINE, "baseline differs"
    constant = logit(float(rate[0]))
    coef = logit(float(rate[1])) - constant
    assert round(abs(constant), 3) == PAPER_CONSTANT_ABS and constant < 0, (
        f"constant differs: {constant}"
    )
    assert round(coef, 3) == PAPER_TREATMENT_COEF, f"treatment coefficient differs: {coef}"


@needs_raw
def test_the_papers_numbers_reproduce_from_the_built_rows() -> None:
    reference_check(built())


@needs_raw
def test_the_reference_check_catches_flipped_payments() -> None:
    rows = built()
    treated_unpaid = rows.index[(rows["condition_num"] == 1) & (rows["response_num"] == 0)][:10]
    broken = rows.copy()
    broken.loc[treated_unpaid, "response_num"] = 1.0
    with pytest.raises(AssertionError, match="treatment coefficient differs"):
        reference_check(broken)
