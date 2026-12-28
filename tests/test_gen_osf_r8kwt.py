"""The osf_r8kwt recipes (Romano et al. 2017, parochial trust across 17 societies; UK, US, NZ).

The generator reads the screens from the deposited English template and codes three countries
from the long .sav. These tests stop a hand edit drifting from it, and check the facts the rows
rest on from the raw deposit, without going through the generator's coding:

- the six recipes and three coded files are what the generator writes;
- every built row's partner and answer are re-derived from the .sav, read here with pyreadstat:
  the row's partner screen is parsed back to a .sav `conditions` label (own country / other 16
  / unknown / United States / China; knows / does not know) and the row's answer must equal
  that person's answer to that partner in the .sav, for every person and decision kept;
- the .sav's own analysis coding agrees with the text: the authors' Contrast1 (Ingroup) and
  knowledge (Common) columns on the same (person, partner) as each built row;
- the deposit's own per-decision trustworthiness score (`sumT`, and `Trustworthiness` =
  sumT / 45 x 100, the share of the 45 MU that could be returned) is recomputed from the built
  return rows;
- the paper's reported within-person effects of partner and knowledge on trust (b = 0.19 and
  0.18, all 17 countries) are approximated from the .sav with the coding the recipes use;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_r8kwt.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_r8kwt", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_r8kwt"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.SAV.exists(), reason="osf_r8kwt not fetched")
KEYS = {"uk": 20, "us": 22, "nz": 12}
PEOPLE = {"uk": 72, "us": 95, "nz": 180}
ROLES = ("send", "return")
SEND_VARS = ["Trust", "Expectations"]
CORE_LABELS = (
    "ingr_common",
    "ingr_unilateral",
    "outg_common",
    "outg_unilateral",
    "strangers_unilateral",
)
RETURN_VARS = [f"trustworthiness_{k}" for k in range(1, 6)]


@pytest.fixture(scope="module")
def sav() -> pd.DataFrame:
    cols = ["ID", "Country", "PAYMENT_MANIPULATION_W3", "conditions", *SEND_VARS, *RETURN_VARS]
    cols += ["Contrast1", "knowledge", "sumT", "Trustworthiness"]
    df, meta = pyreadstat.read_sav(str(gen.SAV), usecols=cols)
    df = df[df["Trust"].notna() & df["ID"].notna()].copy()
    df["label"] = df["conditions"].map(meta.variable_value_labels["conditions"])
    df["pid"] = df["ID"].astype(int).astype(str)
    return df


def built(key: str, role: str) -> pd.DataFrame:
    path = PROCESSED / f"osf_r8kwt_{key}_{role}.parquet"
    if not path.exists():
        pytest.skip("osf_r8kwt not built")
    rows = pd.read_parquet(path)
    return rows.assign(pid=rows["participant_id"].str.split(":", n=1).str[1])


def label_of(condition: str) -> str:
    """The .sav `conditions` label a row's partner screen stands for, read from its text."""
    m = re.search(
        r"(?:RETURN|TRUST) PERSON: (.+)\n(?:RETURN|TRUST) PERSON "
        r"(knows where are you from|does not know where are you from)(\n|$)",
        condition,
    )
    assert m, condition[-200:]
    partner, knows = m.group(1), m.group(2)
    if partner == "from (here the screen named your own country)":
        group = "ingr"
    elif partner.startswith("from one of the other 16 countries (excluding (here the screen"):
        group = "outg"
    elif partner == "unknown":
        group = "strangers"
    elif partner == "from United States":
        group = "USA"
    elif partner == "from China":
        group = "China"
    else:
        raise AssertionError(partner)
    k = {"knows where are you from": "common", "does not know where are you from": "unilateral"}
    return f"{group}_{k[knows]}"


def compare(rows: pd.DataFrame, sav: pd.DataFrame, key: str, role: str) -> None:
    """Every built row equals the .sav answer of that person to that partner, and vice versa."""
    vars_ = SEND_VARS if role == "send" else RETURN_VARS
    exp = sav[sav["Country"] == KEYS[key]]
    if key == "uk":
        exp = exp[exp["PAYMENT_MANIPULATION_W3"] == 0]
    if key == "us":
        exp = exp[exp["label"] != "USA_common"]
    exp = exp.melt(id_vars=["pid", "label"], value_vars=vars_, var_name="var", value_name="ans")
    got = rows.assign(
        label=rows["condition"].map(label_of),
        var=rows["task_num"].map(dict(enumerate(vars_))),
    )
    m = got.merge(exp, on=["pid", "label", "var"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


@needs_raw
def test_recipes_and_coded_files_are_what_the_generator_writes() -> None:
    names = sorted(p.stem for p in (REPO / "recipes").glob("osf_r8kwt*.yaml"))
    assert names == sorted(f"osf_r8kwt_{k}_{r}" for k in KEYS for r in ROLES)
    for key in KEYS:
        for role in ROLES:
            path = gen.recipe_path(key, role)
            assert path.read_text() == gen.render(key, role), path.name
            load(path)
        coded = gen.RAW / f"osf_r8kwt_{key}.csv"
        assert coded.read_text() == gen.code_country(key).to_csv(index=False), coded.name


@needs_raw
@pytest.mark.parametrize("key", list(KEYS))
@pytest.mark.parametrize("role", ROLES)
def test_built_rows_equal_the_sav(sav: pd.DataFrame, key: str, role: str) -> None:
    rows = built(key, role)
    assert rows["pid"].nunique() == PEOPLE[key]
    arms = 6 if key == "us" else 7
    assert len(rows) == PEOPLE[key] * arms * (2 if role == "send" else 5)
    compare(rows, sav, key, role)


@needs_raw
def test_the_answer_check_catches_a_swapped_partner_and_a_changed_answer(sav: pd.DataFrame) -> None:
    rows = built("uk", "send")
    swapped = rows["condition"].str.replace(
        "RETURN PERSON knows where", "RETURN PERSON XX where", regex=False
    )
    swapped = swapped.str.replace("does not know where", "knows where", regex=False)
    swapped = swapped.str.replace("XX where", "does not know where", regex=False)
    with pytest.raises(AssertionError, match=r"answer differs|rows differ"):
        compare(rows.assign(condition=swapped), sav, "uk", "send")
    changed = rows.copy()
    changed.loc[changed.index[0], "response_num"] += 1
    with pytest.raises(AssertionError, match="answer differs"):
        compare(changed, sav, "uk", "send")


def coding_check(rows: pd.DataFrame, sav: pd.DataFrame) -> None:
    """The authors' Contrast1 (2 Ingroup) and knowledge (2 Common) agree with the row's text."""
    got = rows.assign(label=rows["condition"].map(label_of))
    m = got.merge(sav, on=["pid", "label"], how="left", indicator=True)
    assert len(m) == len(got) and (m["_merge"] == "both").all()
    core = m[~m["label"].str.match("USA|China")]
    ingroup = core["condition"].str.contains(
        "from (here the screen named your own country)\n", regex=False
    )
    assert (ingroup == (core["Contrast1"] == 2)).all(), "ingroup coding differs"
    common = ~core["condition"].str.contains("does not know where", regex=False)
    assert (common == (core["knowledge"] == 2)).all(), "knowledge coding differs"


@needs_raw
@pytest.mark.parametrize("key", list(KEYS))
def test_the_authors_contrast_coding_agrees_with_the_partner_text(
    sav: pd.DataFrame, key: str
) -> None:
    coding_check(built(key, "send"), sav)
    coding_check(built(key, "return"), sav)


@needs_raw
def test_the_coding_check_catches_a_mislabelled_partner(sav: pd.DataFrame) -> None:
    rows = built("nz", "send")
    bad = rows["condition"].str.replace(
        "from (here the screen named your own country)\n", "unknown\n", regex=False
    )
    with pytest.raises(AssertionError):
        coding_check(rows.assign(condition=bad), sav)


def trustworthiness_check(rows: pd.DataFrame, sav: pd.DataFrame) -> None:
    """sumT and Trustworthiness (sumT / 45 x 100) per person and partner, from the built rows."""
    got = rows.assign(label=rows["condition"].map(label_of))
    s = got.groupby(["pid", "label"])["response_num"].sum().rename("sum_built").reset_index()
    m = s.merge(sav, on=["pid", "label"], how="left")
    assert (m["sum_built"] == m["sumT"]).all(), "sumT differs"
    assert np.allclose(m["sum_built"] / 45 * 100, m["Trustworthiness"]), "Trustworthiness differs"


@needs_raw
@pytest.mark.parametrize("key", list(KEYS))
def test_the_deposits_trustworthiness_score_reproduces(sav: pd.DataFrame, key: str) -> None:
    trustworthiness_check(built(key, "return"), sav)


@needs_raw
def test_the_trustworthiness_check_catches_one_answer_off(sav: pd.DataFrame) -> None:
    rows = built("us", "return").copy()
    rows.loc[rows.index[3], "response_num"] += 1
    with pytest.raises(AssertionError, match="sumT differs"):
        trustworthiness_check(rows, sav)


def within_person_effects(df: pd.DataFrame, var: str) -> tuple[float, float]:
    """Ingroup and common-knowledge effects on `var`, person fixed effects, conditions 1-5."""
    t = df[df["label"].isin([*CORE_LABELS])]
    x = pd.DataFrame(
        {
            "ing": t["label"].str.startswith("ingr").astype(float),
            "com": t["label"].str.endswith("common").astype(float),
        }
    )
    x = x - x.groupby(t["pid"].values).transform("mean")
    y = t[var] - t.groupby("pid")[var].transform("mean")
    b = np.linalg.lstsq(x.values, y.values, rcond=None)[0]
    return float(b[0]), float(b[1])


@needs_raw
def test_the_papers_trust_effects_are_approximated_by_the_coding(sav: pd.DataFrame) -> None:
    # Paper, Results: ingroup vs outgroup and strangers b = 0.19; common vs unilateral b = 0.18
    # (multilevel model, all 17 countries). A person-fixed-effects estimate gives 0.192 and 0.167.
    ing, com = within_person_effects(sav, "Trust")
    assert abs(ing - 0.19) < 0.01 and abs(com - 0.18) < 0.02
    # The same estimate with the two groups' labels swapped does not reproduce the paper.
    flipped = sav.assign(
        label=sav["label"]
        .str.replace("ingr", "TMP")
        .str.replace("outg", "ingr")
        .str.replace("TMP", "outg")
    )
    ing_f, _ = within_person_effects(flipped, "Trust")
    assert abs(ing_f - 0.19) > 0.05


@needs_raw
def test_no_row_names_a_country_spelling_or_a_position() -> None:
    for key in KEYS:
        for role in ROLES:
            rows = built(key, role)
            text = rows["condition"] + " " + rows["outcome"]
            assert not text.str.contains("Italy|United Kingdom|New Zea?land|\\$\\$|##").any()
            assert not text.str.contains(r"\[").any()
