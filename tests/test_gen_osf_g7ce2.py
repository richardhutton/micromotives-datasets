"""The osf_g7ce2 recipes (multinational Allais paradox replication, OSF g7ce2; Problem 1 for
the 16 countries that answered the English questionnaire, split UK / US / other).

The generator reads the questionnaire's XML and codes the deposited CSV. These tests stop a
hand edit drifting from it, and check the facts the rows rest on from the raw files, without
going through the generator's coding:

- the recipes, coded files and instrument extract are what the generator writes;
- every built row's answer is re-derived from the deposited CSV, read here directly: row
  number = participant id, Problem_1 0 (option A) -> 1, 1 (option B) -> 2, with nobody extra
  and nobody missing, and nobody from China;
- the condition's four lines and the outcome's buttons are in the questionnaire's English
  section, in order, and Problem 2's buttons there still read A/B (the reason it is not built);
- the SI's Extended Table 1 (per country, number choosing Prospect A in Problem 1, and the
  country total) is reproduced from the BUILT rows;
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
GEN = REPO / "scripts" / "gen_osf_g7ce2.py"
KEYS = ["uk", "us", "other"]
PEOPLE = {"uk": 1012, "us": 1017, "other": 7130}

# SI.pdf (OSF "Supplementary Information.pdf"), Extended Table 1, transcribed by hand: per
# country, (Problem 1 Prospect A total, country total). Data labels as in the deposit.
SI_TABLE = {
    "Italy": (419, 943),
    "Canada": (504, 1051),
    "Germany": (348, 816),
    "America": (491, 1017),
    "Netherlands": (183, 378),
    "UK": (597, 1012),
    "Sweden": (146, 288),
    "French": (198, 415),
    "Spain": (485, 952),
    "Australia": (442, 921),
    "South Africa": (332, 563),
    "Singapore": (18, 38),
    "Malaysia": (42, 98),
    "India": (172, 347),
    "Philippines": (80, 165),
    "Nigeria": (86, 155),
}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_g7ce2", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_g7ce2"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()


def built_path(key: str) -> Path:
    return REPO / "data" / "processed" / f"osf_g7ce2_{key}.parquet"


needs_raw = pytest.mark.skipif(not gen.DATA.exists(), reason="osf_g7ce2 deposit not fetched")
needs_built = pytest.mark.skipif(
    not (gen.DATA.exists() and all(built_path(k).exists() for k in KEYS)),
    reason="osf_g7ce2 not built",
)


def raw_answers() -> pd.DataFrame:
    """The deposited CSV read directly: one row per person, with the expected response."""
    d = pd.read_csv(gen.DATA)
    d["pid"] = [str(i) for i in d.index]
    d["ans"] = d["Problem_1"].map({0: 1.0, 1: 2.0})
    return d[["pid", "country", "ans"]]


def built(key: str) -> pd.DataFrame:
    rows = pd.read_parquet(built_path(key))
    return rows.assign(pid=rows["participant_id"].str.removeprefix("osf_g7ce2:"))


def compare(rows: pd.DataFrame, raw: pd.DataFrame, countries: list[str]) -> None:
    """Every built row is that person's deposited answer; everyone in those countries is built."""
    assert not raw.loc[raw["pid"].isin(rows["pid"]), "country"].eq("China").any(), "China built"
    raw = raw[raw["country"].isin(countries)]
    m = rows.merge(raw, on="pid", how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def text_in_questionnaire(rows: pd.DataFrame) -> None:
    """The condition's lines are consecutive paragraphs of the English section, and the
    outcome's two options are the two buttons right after the instruction."""
    paras = [_norm(p) for p in gen.english()]
    for (cond, outcome), _ in rows.groupby(["condition", "outcome"]):
        lines = cond.split("\n")
        i = paras.index(lines[0]) if lines[0] in paras else -1
        assert i >= 0, f"line not in the questionnaire: {lines[0]}"
        assert paras[i : i + len(lines)] == lines, "condition lines not consecutive"
        instruction = paras[i + len(lines)]
        a, b = (p.removeprefix("〇 ") for p in paras[i + len(lines) + 1 : i + len(lines) + 3])
        # The stem above the lines names the prospects; the buttons must be those prospects.
        named = re.search(r"\(Prospects (\w) and (\w)\)", paras[i - 1])
        assert named, "no stem above the condition"
        assert [f"Prospect {x}" for x in named.groups()] == [a, b], "stem and buttons disagree"
        assert outcome.startswith(f'{instruction} 1 means "{a}"; 2 means "{b}".'), (
            "outcome differs from the buttons"
        )


def check_si(rows: pd.DataFrame, countries: list[str]) -> None:
    raw = raw_answers().set_index("pid")
    country = rows["pid"].map(raw["country"])
    for c in countries:
        mine = rows[country == c]
        a, n = SI_TABLE[c]
        assert len(mine) == n, f"n differs {c}"
        assert (mine["response_num"] == 1).sum() == a, f"Prospect A count differs {c}"


@needs_raw
@pytest.mark.parametrize("key", KEYS)
def test_recipes_and_coded_files_are_what_the_generator_writes(key: str) -> None:
    assert gen.recipe_path(key).read_text() == gen.render(key)
    load(gen.recipe_path(key))
    assert gen.coded_path(key).read_text() == gen.code(key).to_csv(index=False)
    assert gen.extract_path().read_text() == gen.extract()


@needs_raw
def test_problem_2_buttons_still_read_a_and_b() -> None:
    """The reason Problem 2 is not built. If a corrected questionnaire is deposited, this fails
    and the decision should be revisited."""
    paras = [_norm(p) for p in gen.english()]
    i = paras.index("Problem 2 has two alternative prospects (Prospects C and D):")
    assert paras[i + 6 : i + 8] == ["〇 Prospect A", "〇 Prospect B"]


@needs_built
@pytest.mark.parametrize("key", KEYS)
def test_built_rows_equal_the_deposit(key: str) -> None:
    rows = built(key)
    assert len(rows) == rows["pid"].nunique() == PEOPLE[key]
    compare(rows, raw_answers(), gen.RECIPES[key][0])
    text_in_questionnaire(rows)
    assert rows["condition"].nunique() == 1 and rows["outcome"].nunique() == 1


@needs_built
@pytest.mark.parametrize("key", KEYS)
def test_si_extended_table_1_reproduced(key: str) -> None:
    check_si(built(key), gen.RECIPES[key][0])


@needs_built
def test_every_english_country_built_once() -> None:
    built_countries = [c for k in KEYS for c in gen.RECIPES[k][0]]
    assert sorted(built_countries) == sorted(SI_TABLE)


@needs_built
def test_checks_fail_on_a_broken_build() -> None:
    rows, raw = built("uk"), raw_answers()
    bad = rows.copy()
    bad.loc[bad.index[0], "response_num"] = 3 - bad.loc[bad.index[0], "response_num"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare(bad, raw, ["UK"])
    with pytest.raises(AssertionError, match="Prospect A count differs"):
        check_si(bad, ["UK"])
    with pytest.raises(AssertionError, match="rows differ"):
        compare(rows.iloc[1:], raw, ["UK"])
    # Ids off by one (a header row counted, say).
    with pytest.raises(AssertionError):
        compare(rows.assign(pid=(rows["pid"].astype(int) + 1).astype(str)), raw, ["UK"])
    # Someone from China.
    china = raw[raw["country"] == "China"].iloc[:1][["pid"]].assign(response_num=1.0)
    with pytest.raises(AssertionError, match="China built"):
        compare(pd.concat([rows, china]), raw, ["UK"])
    # Coding reversed (0 read as option B).
    flipped = rows.assign(response_num=3 - rows["response_num"])
    with pytest.raises(AssertionError, match="Prospect A count differs"):
        check_si(flipped, ["UK"])
    # A word changed in the condition.
    worded = rows.assign(condition=rows["condition"].str.replace("0.89", "0.90", regex=False))
    with pytest.raises(AssertionError, match="condition lines not consecutive"):
        text_in_questionnaire(worded)
    # Problem 2's lines in place of Problem 1's.
    p2 = "\n".join(gen._line(s) for s in gen.PROBLEM_2[1:5])
    with pytest.raises(AssertionError, match="stem and buttons disagree"):
        text_in_questionnaire(rows.assign(condition=p2))
    # The buttons swapped in the outcome.
    swapped = rows.assign(
        outcome=rows["outcome"].str.replace(
            '1 means "Prospect A"; 2 means "Prospect B"',
            '1 means "Prospect B"; 2 means "Prospect A"',
        )
    )
    with pytest.raises(AssertionError, match="outcome differs from the buttons"):
        text_in_questionnaire(swapped)
