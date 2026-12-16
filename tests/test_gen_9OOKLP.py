"""The 9OOKLP recipes (Larner, Johns, Henderson, McMillan & Carman, BJPolS 2025: Partygate and
the SNP finance scandal, and trust in politicians at Westminster and Holyrood).

The generator takes the two treatment texts from Table 1 of the paper and each person's arm,
answers and persona from the deposit's Stata files. These tests stop a hand edit drifting from
it and check the facts the rows rest on:

- the recipes and the coded files are what the generator writes;
- from the BUILT rows, each person's arm is their split in the deposit, read here without the
  generator, and each arm carries its own text (control the no-stimulus sentinel);
- from the BUILT rows, the six outcomes of each study reproduce the authors' published table
  (supplementary materials, Tables 1 and 2, = Table_2.tex / Table_3.tex of their R code):
  control mean, treatment mean, mean difference, Welch p-value and N, to the printed three
  decimals.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest
from scipy import stats

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_9OOKLP.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_9OOKLP", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_9OOKLP"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
STUDIES = ["study1", "study2"]
needs_raw = pytest.mark.skipif(not (gen.RAW / "Study_1.orig").exists(), reason="9OOKLP not fetched")


def _built(key: str) -> Path:
    return PROCESSED / f"9OOKLP_{key}.parquet"


needs_built = pytest.mark.skipif(
    not all(_built(k).exists() for k in STUDIES), reason="9OOKLP not built"
)

# Supplementary materials, Tables 1 and 2, as printed: task -> (difference, control mean,
# treatment mean, p-value, N). Tasks in the recipe's order: MPs, MSPs, Scottish Ministers, UK
# Ministers, UK (Westminster) civil servants, Scottish (Holyrood) civil servants.
PUBLISHED = {
    "study1": {
        0: (-0.164, 2.221, 2.057, 0.074, 1186),
        1: (0.197, 2.971, 3.168, 0.042, 1174),
        2: (0.237, 2.842, 3.079, 0.021, 1169),
        3: (-0.262, 1.899, 1.637, 0.005, 1185),
        4: (-0.288, 2.561, 2.273, 0.005, 1134),
        5: (-0.065, 3.111, 3.046, 0.528, 1111),
    },
    "study2": {
        0: (0.018, 1.963, 1.980, 0.862, 992),
        1: (-0.116, 2.435, 2.319, 0.296, 992),
        2: (-0.138, 2.314, 2.176, 0.220, 989),
        3: (0.049, 1.781, 1.830, 0.634, 996),
        4: (-0.174, 2.550, 2.376, 0.125, 949),
        5: (-0.281, 2.790, 2.509, 0.020, 946),
    },
}


@pytest.fixture(scope="module")
def built() -> dict[str, pd.DataFrame]:
    return {k: pd.read_parquet(_built(k)) for k in STUDIES}


@pytest.mark.parametrize("key", STUDIES)
def test_recipe_is_generated(key: str) -> None:
    st = gen.STUDIES[key]
    assert st.recipe.read_text() == gen.render(st)


@needs_raw
@pytest.mark.parametrize("key", STUDIES)
def test_coded_file_is_generated(key: str) -> None:
    st = gen.STUDIES[key]
    on_disk = pd.read_csv(gen.RAW / st.data_file)
    fresh = gen.prep(st)
    fresh.to_csv(tmp := gen.RAW / f".fresh_{key}.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@pytest.mark.parametrize("key", STUDIES)
def test_coded_answers_are_the_scale_and_nothing_else(key: str) -> None:
    """0-6 or blank: Don't know (stored 8) never reaches the coded file as a 7, which the
    recipe's recode would then drop without saying so."""
    coded = pd.read_csv(gen.RAW / gen.STUDIES[key].data_file)
    for item in gen.ITEMS:
        vals = set(coded[gen.outcome_var(item)].dropna().astype(int))
        assert vals == set(range(7)), (key, item, vals)


@needs_raw
@needs_built
@pytest.mark.parametrize(
    ("key", "file", "id_var", "split"),
    [
        ("study1", "Study_1.orig", "id", "trustExperimentSplit"),
        ("study2", "Study_2.orig", "ID", "trustexperimentsplit"),
    ],
)
def test_each_person_has_their_deposited_arm(
    built: dict[str, pd.DataFrame], key: str, file: str, id_var: str, split: str
) -> None:
    df, _ = pyreadstat.read_dta(gen.RAW / file, usecols=[id_var, split])
    want = df.set_index(df[id_var].astype(int).astype(str))[split].astype(int) - 1
    rows = built[key]
    pid = rows["participant_id"].str.split(":").str[-1]
    got = rows.assign(pid=pid).groupby("pid")["condition_num"].agg(set)
    assert (got.map(len) == 1).all()
    assert got.map(min).sort_index().equals(want.loc[got.index].sort_index().rename(None))


@needs_built
@pytest.mark.parametrize("key", STUDIES)
def test_each_arm_carries_its_own_text(built: dict[str, pd.DataFrame], key: str) -> None:
    text = built[key].groupby("condition_num")["condition"].agg(set)
    assert all(len(t) == 1 for t in text)
    t = {k: next(iter(v)) for k, v in text.items()}
    assert t[0] == "No stimulus was shown; the question was asked of everyone."
    assert t[1].startswith("In recent weeks, there has been intense media coverage of the ")
    own, other = ("Partygate", "SNP") if key == "study1" else ("SNP", "Partygate")
    assert own in t[1] and other not in t[1]


@needs_built
@pytest.mark.parametrize("key", STUDIES)
def test_outcomes_reproduce_the_published_table(built: dict[str, pd.DataFrame], key: str) -> None:
    rows = built[key]
    for task, (diff, control, treated, p, n) in PUBLISHED[key].items():
        r = rows[rows["task_num"].eq(task)]
        c = r.loc[r["condition_num"].eq(0), "response_num"].astype(float)
        t = r.loc[r["condition_num"].eq(1), "response_num"].astype(float)
        assert len(r) == n, (key, task)
        assert round(c.mean(), 3) == control, (key, task)
        assert round(t.mean(), 3) == treated, (key, task)
        assert round(t.mean() - c.mean(), 3) == diff, (key, task)
        welch = stats.ttest_ind(t, c, equal_var=False).pvalue
        assert round(float(welch), 3) == p, (key, task, welch)
