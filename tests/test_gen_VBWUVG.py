"""The VBWUVG recipe (Findor et al. 2025, BJPolS: anti-Muslim bias, religious persecution in China).

UK sample only. The generator reads the four reports and the grid from the deposit's UK
sheet and each UK person's arm and answers from the authors' CSV. These tests stop a hand
edit drifting from it and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes; the .tab ingest equals the CSV;
- from the BUILT rows, each person's arm is their `sb_religion`, and each arm's condition is
  the UK sheet's report for that group, read here with its own parser; swapping two arms
  breaks it;
- from the BUILT rows, every answer equals the deposit's;
- from the BUILT rows, the supplement's Table A5 (UK), Table A6 (UK) and Table A8 (UK,
  attention-check failures excluded), and the balance table's UK arm Ns;
- from the deposit, pooled, Table A13's fixed-effects coefficients (which tie each column to
  its statement) and Table A3's FE model;
- the persona equals the deposit's labels through the crosswalk.

Every published figure is transcribed below as printed and also found in the supplement's
text. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import openpyxl
import pandas as pd
import pytest

from micromotives_datasets.persona.crosswalk import Crosswalk
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_VBWUVG.py"
BUILT = REPO / "data" / "processed" / "VBWUVG_persecution.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_VBWUVG", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_VBWUVG"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.CSV.exists(), reason="VBWUVG not fetched")

ARMS = ["Buddhists", "Taoists", "Christians", "Muslims"]  # condition_num 0-3
OUTCOMES = ["persecution_stop", "ch_govt_stop", "govt_pressure", "un_pressure", "petition"]

# Table A5, UK column, as printed: term -> (coefficient, standard error). Muslims reference.
TABLE_A5_UK = {
    "(Intercept)": (5.223, 0.067),
    "Buddhists": (0.108, 0.094),
    "Christians": (0.075, 0.095),
    "Taoists": (0.044, 0.097),
}
TABLE_A5_UK_N = 1500
# Table A6, UK rows, as printed: group -> (estimate, lower, upper).
TABLE_A6_UK = {
    "Christians": (5.30, 5.17, 5.43),
    "Muslims": (5.22, 5.09, 5.35),
    "Taoists": (5.27, 5.13, 5.41),
    "Buddhists": (5.33, 5.20, 5.46),
}
# Table A8, UK column (attention-check failures excluded), as printed.
TABLE_A8_UK = {
    "(Intercept)": (5.449, 0.078),
    "Buddhists": (0.171, 0.113),
    "Christians": (0.188, 0.115),
    "Taoists": (0.078, 0.117),
}
TABLE_A8_UK_N = 901
# Table A13, fixed-effects columns, as printed: column -> (Buddhists, Christians, Taoists, UK).
TABLE_A13_FE = {
    "persecution_stop": (0.232, 0.230, 0.167, 0.512),  # Concern
    "ch_govt_stop": (0.294, 0.317, 0.242, 0.458),  # Stop
    "govt_pressure": (0.188, 0.292, 0.136, 0.973),  # Country
    "un_pressure": (0.179, 0.228, 0.172, 0.671),  # UN
    "petition": (0.245, 0.258, 0.208, 0.712),  # Pet
}
# Table A3, FE column, as printed: intercept, the three groups, UK.
TABLE_A3_FE = {
    "(Intercept)": 4.446,
    "Buddhists": 0.228,
    "Christians": 0.265,
    "Taoists": 0.185,
    "UK": 0.665,
}


def _squash(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("VBWUVG_persecution not built")
    df = pd.read_parquet(BUILT)
    df["id"] = df["participant_id"].str.split(":").str[-1].astype(int)
    df["group"] = df["condition_num"].map(dict(enumerate(ARMS)))
    return df


def deposit() -> pd.DataFrame:
    return pd.read_csv(gen.CSV, encoding="utf-8-sig")


def uk() -> pd.DataFrame:
    d = deposit()
    return d[d["Country"] == "UK"].set_index("respondent_ID")


def index_by_person(rows: pd.DataFrame) -> pd.DataFrame:
    """The authors' index (mean of the five answers) per person, from built rows."""
    wide = rows.pivot(index="id", columns="task_num", values="response_num")
    assert list(wide.columns) == [0, 1, 2, 3, 4] and wide.notna().all().all()
    group = rows.drop_duplicates("id").set_index("id")["group"]
    return pd.DataFrame({"index": wide.mean(axis=1), "group": group.loc[wide.index]})


def ols(y: np.ndarray, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Coefficients and classical standard errors."""
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    resid = y - x @ beta
    sigma2 = resid @ resid / (len(y) - x.shape[1])
    se = np.sqrt(np.diag(sigma2 * np.linalg.inv(x.T @ x)))
    return beta, se


def design(groups: pd.Series, countries: pd.Series | None = None) -> np.ndarray:
    cols = [np.ones(len(groups))]
    cols += [(groups == g).to_numpy(float) for g in ("Buddhists", "Christians", "Taoists")]
    if countries is not None:
        for c in sorted(countries.unique())[1:]:  # CZ is R's reference level
            cols.append((countries == c).to_numpy(float))
    return np.column_stack(cols)


TERMS = ["(Intercept)", "Buddhists", "Christians", "Taoists"]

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
def test_the_tab_ingest_equals_the_csv() -> None:
    csv = deposit()
    tab = pd.read_csv(gen.TAB, sep="\t")
    assert list(tab.columns) == list(csv.columns)
    pd.testing.assert_frame_equal(
        tab.astype(str).replace("nan", ""), csv.astype(str).replace("nan", "")
    )


@needs_raw
def test_every_published_figure_is_in_the_supplement() -> None:
    sup = _squash(gen.SUPPLEMENT_TXT.read_text())
    a5 = re.search(r"Table A5: Country Results Continued(.*?)Table A6", sup)
    assert a5
    for coef, se in TABLE_A5_UK.values():
        assert f"{coef:.3f}" in a5.group(1) and f"({se:.3f})" in a5.group(1)
    a6 = re.search(r"Table A6: Numerical Estimates for Figure 2(.*?)Table A7", sup)
    assert a6
    for group, (est, lo, hi) in TABLE_A6_UK.items():
        assert f"UK {group} {est:.2f} {lo:.2f} {hi:.2f}" in a6.group(1), group
    a8 = re.search(r"Table A8:(.*?)Regression Tables", sup)
    assert a8
    for coef, se in TABLE_A8_UK.values():
        assert f"{coef:.3f}" in a8.group(1) and f"({se:.3f})" in a8.group(1)
    assert f" {TABLE_A8_UK_N} " in a8.group(1)
    assert "UK 0.512* 0.458* 0.973* 0.671* 0.712*" in sup
    for b, c, t, _ in TABLE_A13_FE.values():
        for v in (b, c, t):
            assert f"{v:.3f}*" in sup
    assert "UK 0.665* 0.811*" in sup
    balance = "UNITED KINGDOM Buddhists (N=392) Christians (N=383) Muslims (N=382) Taoists (N=343)"
    assert balance in sup


# ---------------------------------------------------------------------------
# Arms, read without the generator
# ---------------------------------------------------------------------------


def uk_sheet_reports() -> dict[str, str]:
    """Group -> the screen, from the UK sheet, by a parser of its own."""
    ws = openpyxl.load_workbook(gen.XLSX, read_only=True)["United Kingdom"]
    cells = [_squash(str(r[0])) for r in ws.iter_rows(values_only=True) if r[0] is not None]
    intro = cells[0].split(". ", 1)[1]
    out: dict[str, str] = {}
    for i, c in enumerate(cells):
        if c.endswith("Report on religious persecution in China"):
            body = cells[i + 1]
            group = re.match(r"In 2019, Beijing continued to tighten its grip on (\w+) ", body)
            assert group
            out[group.group(1)] = f"{intro}\n\nReport on religious persecution in China\n\n{body}"
    assert sorted(out) == sorted(ARMS)
    return out


@needs_raw
def test_built_arms_equal_sb_religion() -> None:
    rows = built()
    dep = uk()
    for n in range(5):
        t = rows[rows["task_num"] == n].set_index("id")
        assert t.index.is_unique and len(t) == 1500
        assert t["group"].equals(dep.loc[t.index, "sb_religion"].rename("group"))


@needs_raw
def test_each_arm_is_the_uk_sheet_word_for_word() -> None:
    rows = built()
    text = uk_sheet_reports()
    for group in ARMS:
        assert set(rows.loc[rows["group"] == group, "condition"]) == {text[group]}, group


@needs_raw
def test_swapping_two_arms_breaks_the_arm_check() -> None:
    rows = built()
    text = uk_sheet_reports()
    swapped = rows["condition_num"].replace({0: 3, 3: 0})
    assert set(rows.loc[swapped == 3, "condition"]) != {text["Muslims"]}


@needs_raw
def test_each_outcome_is_the_uk_grid() -> None:
    rows = built()
    ws = openpyxl.load_workbook(gen.XLSX, read_only=True)["United Kingdom"]
    grid = [
        _squash(str(r[1]))
        for r in ws.iter_rows(values_only=True)
        if r[0] in ("2.", "3.", "4.", "5.", "6.") and r[2] == 1.0
    ]
    assert len(grid) == 20 and grid[:5] * 4 == grid
    for n, statement in enumerate(grid[:5]):
        outcomes = set(rows.loc[rows["task_num"] == n, "outcome"])
        assert len(outcomes) == 1
        (q,) = outcomes
        assert q.startswith(
            "To what extent do you agree or disagree with the following statements?\n"
            f"{statement}\nReport only your answer for this statement."
        ), n


# ---------------------------------------------------------------------------
# Answers, against the deposit
# ---------------------------------------------------------------------------


@needs_raw
def test_built_answers_equal_the_deposit() -> None:
    rows = built()
    dep = uk()
    assert len(rows) == 1500 * 5
    for n, var in enumerate(OUTCOMES):
        got = rows[rows["task_num"] == n].set_index("id")["response_num"].sort_index()
        want = dep[var].sort_index().astype(float)
        assert got.equals(want.rename("response_num").rename_axis("id")), var


# ---------------------------------------------------------------------------
# The paper, from the built rows
# ---------------------------------------------------------------------------


@needs_raw
def test_built_rows_reproduce_table_a5_uk() -> None:
    p = index_by_person(built())
    assert len(p) == TABLE_A5_UK_N
    beta, se = ols(p["index"].to_numpy(), design(p["group"]))
    for k, term in enumerate(TERMS):
        coef, s = TABLE_A5_UK[term]
        assert round(float(beta[k]), 3) == coef, term
        assert round(float(se[k]), 3) == s, term


@needs_raw
def test_built_rows_reproduce_table_a6_uk() -> None:
    p = index_by_person(built())
    for group, (est, lo, hi) in TABLE_A6_UK.items():
        x = p.loc[p["group"] == group, "index"]
        # A6 is the group mean with its model-based interval (normal, 95%).
        resid = p["index"] - p.groupby("group")["index"].transform("mean")
        sigma = np.sqrt((resid**2).sum() / (len(p) - 4))
        half = 1.959964 * sigma / np.sqrt(len(x))
        assert round(x.mean(), 2) == est, group
        assert round(x.mean() - half, 2) == lo and round(x.mean() + half, 2) == hi, group


@needs_raw
def test_built_rows_reproduce_table_a8_uk() -> None:
    p = index_by_person(built())
    dep = uk()
    passed = dep.loc[p.index, "attention_check"].eq(dep.loc[p.index, "sb_religion"])
    q = p[passed.to_numpy()]
    assert len(q) == TABLE_A8_UK_N
    beta, se = ols(q["index"].to_numpy(), design(q["group"]))
    for k, term in enumerate(TERMS):
        coef, s = TABLE_A8_UK[term]
        assert round(float(beta[k]), 3) == coef, term
        assert round(float(se[k]), 3) == s, term


@needs_raw
def test_built_rows_reproduce_the_uk_balance_ns() -> None:
    people = built().drop_duplicates("id")
    assert people["group"].value_counts().to_dict() == gen.BALANCE_N


# ---------------------------------------------------------------------------
# Pooled tables, from the deposit: they tie each column to its statement
# ---------------------------------------------------------------------------


@needs_raw
def test_deposit_reproduces_table_a13_fe() -> None:
    d = deposit()
    x = design(d["sb_religion"], d["Country"])
    uk_col = 4 + sorted(d["Country"].unique())[1:].index("UK")
    for var, (b, c, t, uk_fe) in TABLE_A13_FE.items():
        beta, _ = ols(d[var].to_numpy(float), x)
        got = tuple(round(float(v), 3) for v in (beta[1], beta[2], beta[3], beta[uk_col]))
        assert got == (b, c, t, uk_fe), var


@needs_raw
def test_deposit_reproduces_table_a3_fe() -> None:
    d = deposit()
    index = d[OUTCOMES].mean(axis=1).to_numpy()
    x = design(d["sb_religion"], d["Country"])
    beta, _ = ols(index, x)
    uk_col = 4 + sorted(d["Country"].unique())[1:].index("UK")
    got = dict(zip(TERMS, (round(float(v), 3) for v in beta[:4]), strict=True))
    got["UK"] = round(float(beta[uk_col]), 3)
    assert got == TABLE_A3_FE


# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------


@needs_raw
def test_persona_equals_the_deposit() -> None:
    rows = built().drop_duplicates("id").set_index("id")
    persona = rows["persona"].map(json.loads)
    dep = uk().loc[rows.index]
    cw = Crosswalk.load()
    assert persona.map(lambda p: p["age"]).equals(dep["Age"].astype(int))
    gender = dep["Gender"].map(lambda g: None if g.startswith("Other") else g)
    assert persona.map(lambda p: p["gender"]).equals(gender)
    single = dep["religious_affiliation"].map(
        lambda r: None if pd.isna(r) or r not in gen.RELIGIONS else cw.apply("religion", r)
    )
    assert persona.map(lambda p: p["religion"]).equals(single)
    assert persona.map(lambda p: p["religion"]).isna().sum() == 133 + gen.MULTI_RELIGION_N
    attendance = persona.map(lambda p: p["extra"]["religious_attendance"])
    assert attendance.equals(dep["religious_attendance"])
    # Education is deliberately not built (see the generator), nor any thermometer.
    assert persona.map(lambda p: p["education"]).isna().all()
    for p in persona:
        assert set(p["extra"]) == {"religious_attendance"}


def test_religion_crosswalk_scheme_maps_every_uk_label() -> None:
    cw = Crosswalk.load()
    for label in gen.RELIGIONS:
        assert not cw.unmapped("religion", cw.apply("religion", label)), label
    assert cw.apply("religion", "Jew") == "Jewish"
    assert cw.apply("religion", "Roman catholic") == "Roman Catholic"
    assert cw.apply("religion", "Orthodox") == "Orthodox Christian"
    # A multi-tick is never given a religion by the crosswalk.
    assert cw.unmapped("religion", "Muslim,Buddhist")
