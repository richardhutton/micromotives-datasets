"""The UM6KP5 recipe (Dellmuth & Tallberg 2021, BJPS: elite cues and confidence in IOs, UK).

The generator reads every round's vignettes from Appendix A of the Supplementary Online
Appendix and each UK person's four rounds from the deposit's .dta. These tests stop a hand
edit drifting from it and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- Dataverse's .tab ingest equals the original .dta on every numeric column (UK rows);
- from the BUILT rows, each (person, round) arm is the deposit's io5 and answered ex
  variable, read here without the generator; each arm's condition is Appendix A's sentence
  for that round and group, found here by a separate reading of soa.txt; swapping two arms
  breaks it;
- from the BUILT rows, each answer equals the .dta's, with exactly the Don't-knows dropped;
- no condition names a round or a position;
- from the BUILT rows with the deposit's weights, Appendix G's UK Tables G5-G8 (every N and
  coefficient), with the table's own misprints asserted as found;
- the persona equals the deposit's labels.

Every published figure is transcribed below as printed and also found in the appendix text.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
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
GEN = REPO / "scripts" / "gen_UM6KP5.py"
BUILT = REPO / "data" / "processed" / "UM6KP5_io_cues.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_UM6KP5", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_UM6KP5"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="UM6KP5 not fetched")

ROUNDS = [1, 2, 4, 5]  # io5 in the fixed order UN, EU, IMF, WTO = task 0..3
NAMES = {
    1: "United Nations (UN)",
    2: "European Union (EU)",
    4: "International Monetary Fund (IMF)",
    5: "World Trade Organization (WTO)",
}
ABBR = {1: "UN", 2: "EU", 4: "IMF", 5: "WTO"}
CONTROL_NUM = 48
LETTERS = "abcdefghijklm"  # exa .. exl = groups 1 .. 12, exm = control

# Treatment groups by elite, object and valence (Table 1).
CSO_P, CSO_N, IO_P, IO_N, GOV_P, GOV_N = [1, 3], [2, 4], [5, 7], [6, 8], [9, 11], [10, 12]
PROC_P, PROC_N, PERF_P, PERF_N = [1, 5, 9], [2, 6, 10], [3, 7, 11], [4, 8, 12]
POS, NEG = [1, 3, 5, 7, 9, 11], [2, 4, 6, 8, 10, 12]
CONTROL = [13]

# Appendix G, UK, as printed: (treatment groups, comparison groups) -> (coefficient, N).
TABLE_G5 = {
    "CSO+ v control": (CSO_P, CONTROL, 0.439, 3643),
    "CSO- v control": (CSO_N, CONTROL, -0.151, 3591),
    "IO+ v control": (IO_P, CONTROL, 0.289, 3650),
    "IO- v control": (IO_N, CONTROL, -0.371, 3638),
    "Gov+ v control": (GOV_P, CONTROL, 0.361, 3649),
    "Gov- v control": (GOV_N, CONTROL, -0.268, 3610),
    "CSO+ v IO+": (CSO_P, IO_P, 0.150, 2891),
    "CSO- v IO-": (CSO_N, IO_N, 0.220, 2827),
    "Gov+ v IO+": (GOV_P, IO_P, 0.072, 2897),
    "Gov- v IO-": (GOV_N, IO_N, 0.103, 2846),
    "CSO+ v Gov+": (CSO_P, GOV_P, 0.078, 2890),
    "CSO- v Gov-": (CSO_N, GOV_N, 0.118, 2799),
}
TABLE_G6 = {
    "Proc+ v control": (PROC_P, CONTROL, 0.324, 4334),
    "Proc- v control": (PROC_N, CONTROL, -0.307, 4290),
    "Perf+ v control": (PERF_P, CONTROL, 0.400, 4407),
    "Perf- v control": (PERF_N, CONTROL, -0.224, 4348),
    "Proc+ v Perf+": (PROC_P, PERF_P, -0.076, 4339),
    "Proc- v Perf-": (PROC_N, PERF_N, -0.083, 4236),
}
TABLE_G7 = {
    "Positive v control": (POS, CONTROL, 0.326, 6540),
    "Negative v control": (NEG, CONTROL, -0.265, 6437),
    "Negative v positive": (NEG, POS, -0.627, 8575),
}
# G8: row -> groups, and per column (UN, IMF, WTO, EU) the printed (coefficient, N).
G8_COLUMNS = [1, 4, 5, 2]
TABLE_G8 = {
    "CSO +": (CSO_P, [(0.578, 994), (0.462, 839), (0.419, 789), (0.273, 1021)]),
    "CSO -": (CSO_N, [(-0.012, 968), (-0.268, 837), (-0.280, 754), (-0.102, 1032)]),
    "IO +": (IO_P, [(0.552, 988), (0.127, 845), (-0.298, 785), (0.164, 1032)]),
    "IO -": (IO_N, [(-0.406, 977), (-0.517, 846), (-0.316, 788), (-0.256, 1027)]),
    "Government +": (GOV_P, [(0.716, 983), (0.108, 850), (0.277, 934), (0.317, 1030)]),
    "Government -": (GOV_N, [(-0.368, 985), (-0.374, 848), (-0.339, 898), (-0.052, 1036)]),
    "Input +": (PROC_P, [(0.525, 1175), (0.245, 992), (0.406, 955), (0.257, 1233)]),
    "Input -": (PROC_N, [(-0.209, 1154), (-0.492, 1004), (-0.257, 914), (-0.220, 1234)]),
    "Output +": (PERF_P, [(0.698, 1191), (0.215, 1035), (0.312, 786), (0.247, 1226)]),
    "Output -": (PERF_N, [(-0.301, 1177), (-0.293, 1020), (-0.293, 741), (-0.055, 1237)]),
    "Positive": (POS, [(0.614, 1767), (0.230, 1510), (0.344, 1418), (0.252, 1835)]),
    "Negative": (NEG, [(-0.255, 1723), (-0.388, 1517), (-0.297, 1341), (-0.136, 1847)]),
}
# The misprints, each with what the built rows give instead (see the generator's docstring).
G7_MISPRINT = {"Positive v control": 0.362}  # transposed digits; N exact
G8_SIGN = {("CSO -", 1), ("IO +", 5)}  # printed with the wrong sign; t printed unsigned
G8_N = {("Positive", 4): 1520, ("Negative", 1): 1732}  # transposed digits
# In G8's WTO column the last six rows are printed one block out of place: the printed
# row's cell belongs to this true row.
G8_WTO_SHIFT = {
    "Government +": PROC_P,
    "Government -": PROC_N,
    "Input +": PERF_P,
    "Input -": PERF_N,
    "Output +": GOV_P,
    "Output -": GOV_N,
}


def _squash(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("UM6KP5_io_cues not built")
    df = pd.read_parquet(BUILT)
    df["id"] = df["participant_id"].str.split(":").str[-1].astype(int)
    df["io5"] = df["task_num"].map(dict(enumerate(ROUNDS)))
    return df


def deposit() -> pd.DataFrame:
    """UK person-rounds, with the group and answer read here from exa .. exm."""
    df, _ = pyreadstat.read_dta(str(gen.DTA), encoding="cp1252")
    uk = df[df["country"] == 2].copy()
    uk["id"] = uk["id"].astype(int)
    uk["io5"] = uk["io5"].astype(int)
    uk["group"] = 0
    uk["raw"] = -1.0
    for g, c in enumerate(LETTERS, start=1):
        has = uk[f"ex{c}"].notna()
        assert (uk.loc[has, "group"] == 0).all()
        uk.loc[has, "group"] = g
        uk.loc[has, "raw"] = uk.loc[has, f"ex{c}"].astype("float64")
    assert (uk["group"] > 0).all()
    return uk.set_index(["id", "io5"])


def expected_num(io5: int, group: int) -> int:
    return CONTROL_NUM if group == 13 else ROUNDS.index(io5) * 12 + group - 1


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
    dta, _ = pyreadstat.read_dta(str(gen.DTA), encoding="cp1252")
    tab = pd.read_csv(gen.TAB, sep="\t", low_memory=False)
    assert list(tab.columns) == list(dta.columns)
    dta, tab = dta[dta["country"] == 2], tab[tab["country"] == 2]
    # pyreadstat returns a labelled column with gaps as object; every cell is a number.
    assert len(dta.columns) == 102
    pd.testing.assert_frame_equal(
        tab.astype("float64").reset_index(drop=True),
        dta.astype("float64").reset_index(drop=True),
        check_exact=False,
    )


@needs_raw
def test_every_published_figure_is_in_the_appendix() -> None:
    soa = _squash(gen.SOA_TXT.read_text())
    for table in (TABLE_G5, TABLE_G6, TABLE_G7):
        for _, _, coef, n in table.values():
            assert f"{coef:.3f}" in soa, coef
            assert f"N={n}" in soa, n
    for _, cells in TABLE_G8.values():
        for coef, n in cells:
            assert f"{coef:.3f}" in soa and f"N={n}" in soa, (coef, n)
    paper = _squash(gen.PAPER_TXT.read_text())
    assert "A total of 3270 interviews were conducted in the UK" in paper
    assert "remained in this group throughout the four rounds" in paper
    assert (
        "The order of the experimental rounds for all respondents was: UN, EU/NAFTA, IMF, and WTO"
        in paper
    )


# ---------------------------------------------------------------------------
# Arms, read without the generator
# ---------------------------------------------------------------------------


def appendix_a_rounds() -> dict[int, str]:
    """io5 -> that round's stretch of Appendix A, squashed (round headers found here)."""
    text = _squash(gen.SOA_TXT.read_text())
    body = text.split("BEGIN EXPERIMENT", 1)[1].split("QUESTIONS TO ALL RESPONDENTS", 1)[0]
    # Page numbers printed between a group's heading and its text.
    body = re.sub(r" \d+ (?=As you may know|How much confidence)", " ", body)
    parts = re.split(r"R O U N D 1|ROUND 2|ROUND3|ROUND4", body)
    assert len(parts) == 5
    return dict(zip(ROUNDS, parts[1:], strict=True))


@needs_raw
def test_built_arms_equal_the_deposit_assignment() -> None:
    rows = built().set_index(["id", "io5"])
    dep = deposit()
    want = [expected_num(io5, int(g)) for (_, io5), g in dep.loc[rows.index, "group"].items()]
    assert rows["condition_num"].tolist() == want
    # Control people are control in every round they have a row for, and only they.
    ctrl = dep["group"].eq(13).groupby(level="id").all()
    got = rows["condition_num"].eq(CONTROL_NUM).groupby(level="id").all()
    assert got.equals(ctrl.loc[got.index])


@needs_raw
def test_each_arm_is_appendix_a_word_for_word() -> None:
    rows = built()
    rounds = appendix_a_rounds()
    treated = (
        "Now some questions about what you think about specific statements on international "
        "politics."
    )
    control = "Now some questions about what you think about international politics."
    assert treated in rounds[1] and control in rounds[1]
    for num, grp in rows.groupby("condition_num"):
        texts = set(grp["condition"])
        assert len(texts) == 1, num
        text = texts.pop()
        if num == CONTROL_NUM:
            assert text == control
            for io5 in ROUNDS:
                q = f"How much confidence do you personally have in the {NAMES[io5]}?"
                assert f"Control group - 600 respondents {q}" in rounds[io5]
            continue
        io5, g = ROUNDS[num // 12], num % 12 + 1
        head, vignette = text.split("\n\n")
        assert head == treated
        q = f"How much confidence do you personally have in the {ABBR[io5]}?"
        assert f"Treatment group {g} - 200 respondents " in rounds[io5]
        chunk = rounds[io5].split(f"Treatment group {g} - 200 respondents ", 1)[1]
        chunk = re.sub(r"^For US change .*?Agreement\)\" ", "", chunk)
        assert chunk.startswith(f"{vignette} {q}"), (num, chunk[:200])
        assert NAMES[io5] in vignette


@needs_raw
def test_swapping_two_arms_breaks_the_arm_check() -> None:
    rows = built().set_index(["id", "io5"])
    dep = deposit()
    want = [expected_num(io5, int(g)) for (_, io5), g in dep.loc[rows.index, "group"].items()]
    swapped = rows["condition_num"].replace({0: 1, 1: 0})
    assert swapped.tolist() != want


@needs_raw
def test_no_condition_names_a_round_or_position() -> None:
    rows = built()
    for text in rows["condition"].unique():
        assert not re.search(r"round|first|second|third|fourth|previous|next|\b\d\b", text, re.I)


@needs_raw
def test_outcomes_name_the_round_organisation() -> None:
    rows = built()
    for (task, num), grp in rows.groupby(["task_num", "condition_num"]):
        io5 = ROUNDS[int(task)]
        name = NAMES[io5] if num == CONTROL_NUM else ABBR[io5]
        q = f"How much confidence do you personally have in the {name}?"
        assert grp["outcome"].str.startswith(q + " ").all(), (task, num)


# ---------------------------------------------------------------------------
# Answers, against the deposit
# ---------------------------------------------------------------------------


@needs_raw
def test_built_answers_equal_the_dta() -> None:
    rows = built().set_index(["id", "io5"]).sort_index()
    dep = deposit()
    want = dep.loc[dep["raw"].le(10), "raw"].sort_index()
    assert rows.index.equals(want.index)
    assert rows["response_num"].astype(float).equals(want.astype(float))
    assert len(dep) == 13080 and int(dep["raw"].eq(11).sum()) == 13080 - len(rows) == 2304


# ---------------------------------------------------------------------------
# Appendix G, from the built rows
# ---------------------------------------------------------------------------


def weighted() -> pd.DataFrame:
    rows = built()
    dep = deposit()
    rows["w"] = dep.loc[list(zip(rows["id"], rows["io5"], strict=True)), "weight"].to_numpy()
    rows["group"] = [13 if n == CONTROL_NUM else n % 12 + 1 for n in rows["condition_num"]]
    return rows


def effect(rows: pd.DataFrame, treat: list[int], comp: list[int]) -> tuple[float, int]:
    a = rows[rows["group"].isin(treat)]
    b = rows[rows["group"].isin(comp)]
    diff = np.average(a["response_num"], weights=a["w"]) - np.average(
        b["response_num"], weights=b["w"]
    )
    return float(diff), len(a) + len(b)


@needs_raw
def test_built_rows_reproduce_tables_g5_g6_g7() -> None:
    rows = weighted()
    for table in (TABLE_G5, TABLE_G6, TABLE_G7):
        for name, (treat, comp, coef, n) in table.items():
            got, got_n = effect(rows, treat, comp)
            assert got_n == n, name
            want = G7_MISPRINT.get(name, coef)
            assert abs(got - want) < 5e-4, (name, got, coef)
    # The misprint really is one: the printed value is not what the rows give.
    got, _ = effect(rows, POS, CONTROL)
    assert abs(got - 0.326) > 0.03


@needs_raw
def test_built_rows_reproduce_table_g8() -> None:
    rows = weighted()
    exact = 0
    for name, (groups, cells) in TABLE_G8.items():
        for io5, (coef, n) in zip(G8_COLUMNS, cells, strict=True):
            sub = rows[rows["io5"] == io5]
            true_groups = G8_WTO_SHIFT[name] if io5 == 5 and name in G8_WTO_SHIFT else groups
            got, got_n = effect(sub, true_groups, CONTROL)
            want_coef = -coef if (name, io5) in G8_SIGN else coef
            want_n = G8_N.get((name, io5), n)
            assert got_n == want_n, (name, io5, got_n, n)
            assert abs(got - want_coef) < 5e-4, (name, io5, got, coef)
            exact += (
                (name, io5) not in G8_SIGN and (name, io5) not in G8_N and true_groups == groups
            )
    assert exact == 48 - 2 - 2 - 6


# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------


@needs_raw
def test_persona_equals_the_deposit() -> None:
    rows = built().drop_duplicates("id").set_index("id")
    persona = rows["persona"].map(json.loads)
    dep = deposit().xs(1, level="io5").loc[rows.index]
    _, meta = pyreadstat.read_dta(str(gen.DTA), encoding="cp1252", metadataonly=True)
    vl, v2l = meta.value_labels, meta.variable_to_label
    assert persona.map(lambda p: p["age"]).equals(dep["age"].astype(int))
    assert persona.map(lambda p: p["gender"]).equals(dep["gender"].map({1: "Female", 0: "Male"}))
    region = dep["region_UK"].map(lambda v: vl[v2l["region_UK"]][int(v)])
    assert persona.map(lambda p: p["region"]).equals(region)
    party = dep["qpartyid"].map(lambda v: None if v == 11 else _squash(vl[v2l["qpartyid"]][int(v)]))
    assert persona.map(lambda p: p["party_id"]).equals(party)
    degree = persona.map(lambda p: p["education"] == "Bachelors to postgraduate")
    assert degree.equals(dep["education_UK"].isin([16, 17]))
    no_edu = persona.map(lambda p: p["education"] is None)
    assert no_edu.equals(dep["education_UK"].isin([19, 20]))
    no_income = persona.map(lambda p: p["income"] is None)
    assert no_income.equals(dep["household_income_UK"].isin([16, 17]))
    # Table B1: 51.77% female, mean age 48, in the UK sample.
    people = deposit().xs(1, level="io5")
    assert round(people["gender"].eq(1).mean() * 100, 2) == 51.77
    assert round(people["age"].mean()) == 48
