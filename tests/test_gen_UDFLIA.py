"""The UDFLIA recipe (John, Kim & Soto-Tamayo 2024, JEPS: citizens judge experiments on MPs).

The generator reads the scenarios from Appendix C of the supplement and each person's
scenario and answers from the deposit's .dta. These tests stop a hand edit drifting from it
and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- Dataverse's .tab ingest equals the original .dta on every numeric column;
- from the BUILT rows, each person's arm is their `Scenario` code and each arm's condition
  is Appendix C's scenario of that code, both read here without the generator (Appendix C
  from the textutil conversion, not the .docx XML the generator parses); swapping two arms
  breaks it;
- from the BUILT rows, each answer equals the .dta's, with exactly the documented drops;
- from the BUILT rows, the paper's Table 2 (six columns), Appendix L's Tables L1 and L2,
  the text's acceptability and worthwhile means;
- the persona equals the deposit's labels, and Appendix G's sample counts from the deposit.

Every published figure is transcribed below as printed and also found in the paper or
supplement text. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest
from scipy import stats

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_UDFLIA.py"
BUILT = REPO / "data" / "processed" / "UDFLIA_scenarios.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_UDFLIA", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_UDFLIA"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="UDFLIA not fetched")
SUPPLEMENT_TXT = gen.RAW / "supplement_XPS.2023.3.txt"  # textutil -convert txt of the .docx

NAMES = ["A1", "A2", "A3", "B1", "B2", "C", "D"]  # Scenario codes 1-7, per the value labels
APPENDIX_C = ["1A", "1B", "1C", "2A", "2B", "C", "D"]  # Appendix C's headings, same order

# Table 2, as printed: scenario -> (glad, rather not, not care, don't know, total).
TABLE_2 = {
    "A1": (710, 122, 261, 54, 1147),
    "A2": (721, 114, 264, 49, 1148),
    "A3": (685, 121, 269, 72, 1147),
    "B1": (659, 96, 318, 74, 1147),
    "B2": (690, 114, 282, 65, 1151),
    "C": (706, 129, 256, 64, 1155),
    "D": (532, 185, 340, 88, 1145),  # not built: D's wording of this question is unknown
}
# Table L1, as printed: scenario -> (rest minus scenario, t).
TABLE_L1 = {
    "A1": (-0.204, -3.89),
    "A2": (-0.190, -3.60),
    "A3": (-0.0611, -1.15),
    "B1": (-0.126, -2.39),
    "B2": (-0.156, -2.94),
    "C": (-0.237, -4.54),
    "D": (0.965, 18.87),
}
# Table L2, as printed: (row, column) -> (column minus row, t). Every t is printed negative,
# whatever the sign of the difference, so only its size is compared.
TABLE_L2 = {
    ("A1", "A2"): (-0.0115, -0.18),
    ("A1", "A3"): (-0.122, -1.85),
    ("A1", "B1"): (-0.0661, -1.03),
    ("A1", "B2"): (-0.0405, -0.62),
    ("A1", "C"): (0.0282, -0.45),
    ("A1", "D"): (-1.000, -13.42),
    ("A2", "A3"): (-0.111, -1.70),
    ("A2", "B1"): (-0.0546, -0.87),
    ("A2", "B2"): (-0.0289, -0.45),
    ("A2", "C"): (0.0398, -0.64),
    ("A2", "D"): (-0.988, -13.39),
    ("A3", "B1"): (0.0561, -0.86),
    ("A3", "B2"): (0.0817, -1.23),
    ("A3", "C"): (0.150, -2.32),
    ("A3", "D"): (-0.878, -11.56),
    ("B1", "B2"): (0.0256, -0.4),
    ("B1", "C"): (0.0943, -1.51),
    ("B1", "D"): (-0.934, -12.60),
    ("B2", "C"): (0.0687, -1.08),
    ("B2", "D"): (-0.959, -12.80),
    ("C", "D"): (-1.028, -14.01),
}
# Results text: D's acceptability mean, the other six combined, and the gap.
D_ACCEPT, REST_ACCEPT, GAP = 4.66, 5.62, 0.97
# Results text: the worthwhile question, overall and for D.
WORTH_ALL, WORTH_D = 3.4, 3.82
# Appendix G, counts as printed.
GENDER = {1: 3950, 2: 4063}
SOCGRADE = {1: 2313, 2: 1698, 3: 1121, 4: 2908}
REGION = {
    1: 160, 2: 649, 3: 910, 4: 349, 5: 703, 6: 406,
    7: 715, 8: 589, 9: 709, 10: 1148, 11: 677, 12: 1025,
}  # fmt: skip
DEGREE, WHITE = 2302, 6985


def _squash(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("UDFLIA_scenarios not built")
    df = pd.read_parquet(BUILT)
    df["id"] = df["participant_id"].str.split(":").str[-1].astype(int)
    df["name"] = df["condition_num"].map(dict(enumerate(NAMES)))
    return df


def deposit() -> pd.DataFrame:
    df, _ = pyreadstat.read_dta(str(gen.DTA))
    df["id"] = df["id"].astype(int)
    return df.set_index("id")


def task(rows: pd.DataFrame, n: int) -> pd.DataFrame:
    t = rows[rows["task_num"] == n]
    assert t["id"].is_unique
    return t


# ---------------------------------------------------------------------------
# Generator output and files
# ---------------------------------------------------------------------------


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_the_tab_ingest_equals_the_dta() -> None:
    dta, _ = pyreadstat.read_dta(str(gen.DTA))
    tab = pd.read_csv(gen.TAB, sep="\t", low_memory=False)
    assert list(tab.columns) == list(dta.columns)
    numeric = [c for c in dta.columns if pd.api.types.is_numeric_dtype(dta[c])]
    assert len(numeric) == 35
    pd.testing.assert_frame_equal(
        tab[numeric].astype("float64"), dta[numeric].astype("float64"), check_exact=False
    )


@needs_raw
def test_every_published_figure_is_in_the_paper() -> None:
    paper = _squash(gen.PAPER_TXT.read_text())
    sup = _squash(SUPPLEMENT_TXT.read_text())
    for col in TABLE_2.values():
        for n in col:
            assert f" {n} " in paper, n
    assert "mean of 4.66" in paper and "combined mean of 5.62" in paper and "0.97 points" in paper
    assert "mean response is 3.4" in paper and "a mean of 3.82" in paper
    for _, t in TABLE_L1.values():
        assert f"({t:.2f})" in sup or f"({t})" in sup, t
    for _, t in TABLE_L2.values():
        assert f"({t:.2f})" in sup or f"({t})" in sup, t
    for n in [*GENDER.values(), *SOCGRADE.values(), *REGION.values(), DEGREE, WHITE]:
        assert f" {n} " in sup, n


# ---------------------------------------------------------------------------
# Arms, read without the generator
# ---------------------------------------------------------------------------


def appendix_c_text() -> dict[str, str]:
    """Appendix C heading -> the scenario's lines, from the textutil conversion."""
    raw = SUPPLEMENT_TXT.read_text()
    body = raw.split("Appendix C: Full Wording of the Scenarios", 1)[1].split("Appendix D:", 1)[0]
    out: dict[str, list[str]] = {}
    current = ""
    for line in body.splitlines():
        line = _squash(line)
        if not line:
            continue
        m = re.fullmatch(r"Scenario (1A|1B|1C|2A|2B|C|D)", line)
        if m:
            current = m.group(1)
            out[current] = []
        else:
            out[current].append(line)
    assert list(out) == APPENDIX_C
    return {k: "\n".join(v) for k, v in out.items()}


@needs_raw
def test_built_arms_equal_the_scenario_codes() -> None:
    rows = built()
    dep = deposit()
    for n in range(4):
        t = task(rows, n).set_index("id")
        assert (t["condition_num"] + 1).equals(dep.loc[t.index, "Scenario"].astype(int))
    # Every respondent with any built row is there under their own code.
    people = rows.drop_duplicates("id").set_index("id")
    assert (people["condition_num"] + 1).equals(dep.loc[people.index, "Scenario"].astype(int))


@needs_raw
def test_each_arm_is_appendix_c_word_for_word() -> None:
    rows = built()
    text = appendix_c_text()
    for code, heading in enumerate(APPENDIX_C):
        conditions = set(rows.loc[rows["condition_num"] == code, "condition"])
        assert conditions == {text[heading]}, heading


@needs_raw
def test_swapping_two_arms_breaks_the_arm_check() -> None:
    rows = built()
    text = appendix_c_text()
    swapped = rows["condition_num"].replace({0: 1, 1: 0})
    a1 = set(rows.loc[swapped == 0, "condition"])
    assert a1 != {text["1A"]}


# ---------------------------------------------------------------------------
# Answers, against the deposit
# ---------------------------------------------------------------------------


@needs_raw
def test_built_answers_equal_the_dta() -> None:
    rows = built()
    dep = deposit()
    d = dep["Scenario"].eq(7)
    want = {
        0: dep["PJ3_1"].where(dep["PJ3_1"].le(7)),
        1: dep["PJ4"].where(dep["PJ4"].le(3) & ~d),
        2: dep["PJ5_1"].where(dep["PJ5_1"].le(7) & ~d),
        3: dep["PJ9_1"].where(dep["PJ9_1"].le(7)),
    }
    for n, answers in want.items():
        got = task(rows, n).set_index("id")["response_num"].sort_index()
        assert got.equals(answers.dropna().sort_index().astype(float)), n
    # The documented drops: 17 D answers to PJ5_1, and no PJ4 row for D.
    assert dep.loc[d, "PJ5_1"].notna().sum() == 17
    assert not task(rows, 1)["condition_num"].eq(6).any()
    assert not task(rows, 2)["condition_num"].eq(6).any()


@needs_raw
def test_d_questions_say_investigation_and_no_others_do() -> None:
    rows = built()
    for n in (0, 3):
        t = task(rows, n)
        d = t["condition_num"].eq(6)
        assert t.loc[d, "outcome"].str.contains("this investigation").all()
        assert not t.loc[d, "outcome"].str.contains("study").any()
        assert t.loc[~d, "outcome"].str.contains("this study").all()
        assert not t.loc[~d, "outcome"].str.contains("investigation").any()


# ---------------------------------------------------------------------------
# The paper, from the built rows
# ---------------------------------------------------------------------------


@needs_raw
def test_built_rows_reproduce_table_2() -> None:
    rows = built()
    t = task(rows, 1)
    for name, (glad, rather, care, dk, total) in TABLE_2.items():
        if name == "D":
            continue
        got = t.loc[t["name"] == name, "response_num"].value_counts()
        assert (got[1.0], got[2.0], got[3.0]) == (glad, rather, care), name
        assert total - got.sum() == dk, name


@needs_raw
def test_built_rows_reproduce_table_l1() -> None:
    t = task(built(), 0)
    for name, (diff, t_printed) in TABLE_L1.items():
        inside = t.loc[t["name"] == name, "response_num"]
        rest = t.loc[t["name"] != name, "response_num"]
        assert abs((rest.mean() - inside.mean()) - diff) < 5e-4, name
        res = stats.ttest_ind(rest, inside)
        assert round(float(res.statistic), 2) == t_printed, name


@needs_raw
def test_built_rows_reproduce_table_l2() -> None:
    t = task(built(), 0)
    for (row, col), (diff, t_printed) in TABLE_L2.items():
        a = t.loc[t["name"] == row, "response_num"]
        b = t.loc[t["name"] == col, "response_num"]
        assert abs((b.mean() - a.mean()) - diff) < 5e-4, (row, col)
        res = stats.ttest_ind(b, a)
        assert round(abs(float(res.statistic)), 2) == abs(t_printed), (row, col)


@needs_raw
def test_built_rows_reproduce_the_text_means() -> None:
    rows = built()
    accept = task(rows, 0)
    d = accept["name"] == "D"
    assert round(accept.loc[d, "response_num"].mean(), 2) == D_ACCEPT
    assert round(accept.loc[~d, "response_num"].mean(), 2) == REST_ACCEPT
    gap = accept.loc[~d, "response_num"].mean() - accept.loc[d, "response_num"].mean()
    assert round(gap, 2) == GAP
    worth = task(rows, 3)
    assert round(worth["response_num"].mean(), 1) == WORTH_ALL
    # 3.8251: the paper's 3.82 is truncated, not rounded (rounding gives 3.83).
    d_worth = worth.loc[worth["name"] == "D", "response_num"].mean()
    assert int(d_worth * 100) / 100 == WORTH_D and round(d_worth, 2) == 3.83


# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------


@needs_raw
def test_persona_equals_the_deposit() -> None:
    import json

    rows = built().drop_duplicates("id").set_index("id")
    persona = rows["persona"].map(json.loads)
    dep = deposit().loc[rows.index]
    _, meta = pyreadstat.read_dta(str(gen.DTA), metadataonly=True)
    vl = meta.value_labels
    assert persona.map(lambda p: p["age"]).equals(dep["Age"].astype(int))
    gender = dep["Gender"].map(lambda v: None if v == 4 else vl["Gender"][int(v)])
    assert persona.map(lambda p: p["gender"]).equals(gender)
    region = {
        1: "Northern Ireland", 2: "Scotland", 3: "North West", 4: "North East",
        5: "Yorkshire and the Humber", 6: "Wales", 7: "West Midlands", 8: "East Midlands",
        9: "South West", 10: "South East", 11: "East of England", 12: "London",
    }  # fmt: skip
    assert persona.map(lambda p: p["region"]).equals(dep["Region"].astype(int).map(region))
    grade = {
        1: "AB (A and B not distinguished)",
        2: "C1",
        3: "C2",
        4: "DE (D and E not distinguished)",
    }
    assert persona.map(lambda p: p["social_grade"]).equals(dep["SocGrade"].astype(int).map(grade))
    vote = dep["Vote2019"].map(
        lambda v: (
            None if pd.isna(v) or v == 9 else ("Did not vote" if v == 8 else vl["Vote2019"][int(v)])
        )
    )
    assert persona.map(lambda p: p["extra"].get("vote_2019")).equals(vote)
    degree = persona.map(lambda p: p["education"] == "Bachelors to postgraduate")
    assert degree.equals(dep["PJx2"].isin([16, 17]))
    white = persona.map(lambda p: p["ethnicity"] == "White")
    assert white.equals(dep["PJx1"].isin([1, 2]))


@needs_raw
def test_deposit_reproduces_appendix_g() -> None:
    dep = deposit()
    assert dep["Gender"].value_counts()[[1, 2]].to_dict() == GENDER
    assert dep["SocGrade"].value_counts().sort_index().to_dict() == SOCGRADE
    assert dep["Region"].value_counts().sort_index().to_dict() == REGION
    assert dep["PJx2"].isin([16, 17]).sum() == DEGREE
    assert dep["PJx1"].isin([1, 2]).sum() == WHITE
