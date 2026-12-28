"""The osf_esxc4 recipes (Ruggeri et al. 2020, prospect theory in 19 countries; the four
English-language samples, UK, Australia, Ireland and the US).

The generator parses the deposited instrument PDF and codes the authors' cleaned data. These
tests stop a hand edit drifting from it, and check the facts the rows rest on from the raw
files, without going through the generator's coding:

- the recipes and coded files are what the generator writes;
- every built row's answer is re-derived from the deposited CSV, read here directly: the row's
  item is its task_num + 1, its answer must be that person's column (1 Option A -> 1, 0 Option
  B -> 2), for every person and item, with nobody extra and nobody missing, and items 14 and 15
  absent outside the US;
- every row's two options are found, in order, in its own country's section of the PDF, and
  are the two its outcome enumerates;
- the authors' per-country, per-item share choosing Option A (proportions_by_country.csv) and
  its sample sizes are recomputed from the BUILT rows;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_esxc4.py"
KEYS = ["uk", "au", "ie", "us"]
DEPOSIT_COUNTRY = {"uk": "UK", "au": "Australia", "ie": "Ireland", "us": "USA"}
PEOPLE = {"uk": 290, "au": 282, "ie": 256, "us": 243}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_esxc4", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_esxc4"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()


def built_path(key: str) -> Path:
    return REPO / "data" / "processed" / f"osf_esxc4_{key}.parquet"


needs_raw = pytest.mark.skipif(not gen.DATA.exists(), reason="osf_esxc4 deposit not fetched")
needs_built = pytest.mark.skipif(
    not (gen.DATA.exists() and all(built_path(k).exists() for k in KEYS)),
    reason="osf_esxc4 not built",
)


def raw_answers(key: str) -> pd.DataFrame:
    """The deposited CSV read directly: one row per person and answered item."""
    d = pd.read_csv(gen.DATA)
    d = d[(d["Country"] == DEPOSIT_COUNTRY[key]) & (d["Language"] == "English")]
    d = d.rename(columns={"Unnamed: 0": "pid"})
    long = d.melt(id_vars=["pid"], value_vars=[str(k) for k in range(1, 18)], var_name="item")
    long = long.dropna(subset=["value"])
    long["item"] = long["item"].astype(int)
    long["pid"] = long["pid"].astype(str)
    long["ans"] = long["value"].map({1.0: 1.0, 0.0: 2.0})
    return long


def built(key: str) -> pd.DataFrame:
    rows = pd.read_parquet(built_path(key))
    return rows.assign(
        pid=rows["participant_id"].str.removeprefix("osf_esxc4:"), item=rows["task_num"] + 1
    )


def compare(rows: pd.DataFrame, raw: pd.DataFrame, key: str) -> None:
    """Every built row is that person's deposited answer; the only raw answers not built are
    items 14 and 15 outside the US."""
    if key != "us":
        assert not rows["item"].isin([14, 15]).any(), "starred item built"
        raw = raw[~raw["item"].isin([14, 15])]
    m = rows.merge(raw, on=["pid", "item"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def _norm(s: str) -> str:
    s = s.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip()


def options_in_pdf(rows: pd.DataFrame, key: str) -> None:
    """Each row's two options appear, the second right after the first, in its own country's
    section of the PDF, and they are what the outcome enumerates."""
    section = _norm(" ".join(gen.section(key)))
    for (cond, outcome), _ in rows.groupby(["condition", "outcome"]):
        lines = cond.split("\n")
        a, b = lines[-2], lines[-1]
        assert f'1 means "{a}"; 2 means "{b}"' in outcome, "outcome differs from condition"
        assert f"o {a} " in section, f"option not in the {key} section: {a}"
        assert f"o {a} o {b} " in section, f"second option not right after the first: {b}"


def proportions(rows: pd.DataFrame) -> pd.DataFrame:
    g = rows.groupby("item")["response_num"]
    return pd.DataFrame({"share_a": g.apply(lambda v: (v == 1).mean()), "n": g.size()})


def authors(key: str) -> pd.DataFrame:
    p = pd.read_csv(gen.PROPORTIONS)
    p = p[p["Country"] == DEPOSIT_COUNTRY[key]].set_index("Item")
    return p


def check_proportions(rows: pd.DataFrame, key: str) -> None:
    ours, theirs = proportions(rows), authors(key)
    for item, r in ours.iterrows():
        assert abs(r["share_a"] - theirs.loc[item, "Proportion"]) < 1e-9, f"share differs {item}"
        assert r["n"] == theirs.loc[item, "Sample Size"], f"n differs {item}"


@needs_raw
@pytest.mark.parametrize("key", KEYS)
def test_recipes_and_coded_files_are_what_the_generator_writes(key: str) -> None:
    assert gen.recipe_path(key).read_text() == gen.render(key)
    load(gen.recipe_path(key))
    assert gen.coded_path(key).read_text() == gen.code(key).to_csv(index=False)
    assert gen.extract_path(key).read_text() == gen.extract(key)


@needs_built
@pytest.mark.parametrize("key", KEYS)
def test_built_rows_equal_the_deposit(key: str) -> None:
    rows = built(key)
    assert rows["pid"].nunique() == PEOPLE[key]
    assert len(rows) == PEOPLE[key] * (17 if key == "us" else 15)
    compare(rows, raw_answers(key), key)
    options_in_pdf(rows, key)
    # The factor names the row's own item.
    assert (rows["factors"].map(lambda f: int(f["item"].split()[0])) == rows["item"]).all()


@needs_built
@pytest.mark.parametrize("key", KEYS)
def test_authors_proportions_reproduced(key: str) -> None:
    check_proportions(built(key), key)


@needs_built
def test_checks_fail_on_a_broken_build() -> None:
    rows, raw = built("uk"), raw_answers("uk")
    bad = rows.copy()
    bad.loc[bad.index[0], "response_num"] = 3 - bad.loc[bad.index[0], "response_num"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare(bad, raw, "uk")
    with pytest.raises(AssertionError, match="share differs"):
        check_proportions(bad, "uk")
    with pytest.raises(AssertionError, match="rows differ"):
        compare(rows[rows["pid"] != rows["pid"].iloc[0]], raw, "uk")
    # A starred item built outside the US.
    extra = rows[rows["item"] == 13].assign(item=14)
    with pytest.raises(AssertionError, match="starred item built"):
        compare(pd.concat([rows, extra]), raw, "uk")
    # Items shifted by one (task_num read off by one).
    with pytest.raises(AssertionError):
        compare(rows.assign(item=rows["item"] + 1), raw, "uk")
    # Another country's amounts in a UK row.
    us = built("us")
    with pytest.raises(AssertionError, match="option not in the uk section"):
        options_in_pdf(us[us["item"] == 1], "uk")
    # Options swapped between condition and outcome.
    swapped = rows[rows["item"] == 3].copy()
    swapped["condition"] = swapped["condition"].map(
        lambda c: "\n".join([*c.split("\n")[:-2], c.split("\n")[-1], c.split("\n")[-2]])
    )
    with pytest.raises(AssertionError, match="outcome differs from condition"):
        options_in_pdf(swapped, "uk")
    # Option order swapped in both: the PDF order no longer holds.
    a, b = swapped["condition"].iloc[0].split("\n")[-2:]
    swapped["outcome"] = f'Which option do you prefer? 1 means "{a}"; 2 means "{b}".'
    with pytest.raises(AssertionError, match="second option not right after the first"):
        options_in_pdf(swapped, "uk")
