"""The osf_drvsa recipe (Afonso, Negash & Wolff, JEMS 2024: Ukrainian refugees' welfare and
work rights, and how many visas the UK should grant).

The generator takes the four arms' texts from the questionnaire print (checked against the
article) and each person's arm, answer and persona from the authors' Stata file. These tests
stop a hand edit drifting from it and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, each person's arm is their `group` in the deposit, read here without
  the generator, and each arm carries its own text;
- from the BUILT rows, the article's Table 1 / Table A1 model 1 (OLS of the outcome on the
  group dummies, Stata `robust` = HC1): coefficients, robust standard errors, adjusted R2 and
  N, to the printed precision; Table 2's low and middle education subgroups; Table 1's three
  immigration-attitude subgroups (that moderator, left out of the persona, read from the
  deposit by participant); the appendix's outcome mean and SD.

We drop one respondent the authors keep (Prolific: RETURNED / CONSENT REVOKED), so every
whole-sample check adds that person's answer back from the deposit and says so.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_drvsa.py"
BUILT = REPO / "data" / "processed" / "osf_drvsa.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_drvsa", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_drvsa"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="osf_drvsa not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="osf_drvsa not built")

# The article, Table 1 (= Table A1, M1) and Table 2: treatment -> (coefficient, robust SE),
# then N and adjusted R2, as printed.
WHOLE = ({1: (-0.538, 0.220), 2: (0.0930, 0.214), 3: (-0.391, 0.230)}, 1203, 0.007)
EDUCATION = {  # Table 2: education low (GCSE and below) and middle (A-level)
    "low": ({1: (-1.011, 0.493), 2: (-0.368, 0.498), 3: (-1.689, 0.501)}, 219, 0.043),
    "middle": ({1: (-0.680, 0.456), 2: (-0.325, 0.463), 3: (-0.238, 0.516)}, 308, -0.001),
}
IMMIGRATION = {  # Table 1: immigration bad (0-3), neither (4-6), good (7-10)
    (0, 3): ({1: (-1.762, 0.736), 2: (-1.057, 0.811), 3: (-2.457, 0.710)}, 120, 0.077),
    (4, 6): ({1: (-0.642, 0.349), 2: (-0.186, 0.321), 3: (-0.485, 0.326)}, 449, 0.003),
    (7, 10): ({1: (-0.571, 0.263), 2: (0.196, 0.254), 3: (0.170, 0.271)}, 634, 0.015),
}
LOW = {"No qualifications", "Below GCSE", "GCSE or equivalent"}
MIDDLE = {"A-Level or equivalent"}


def ols_hc1(group: pd.Series, y: pd.Series) -> tuple[dict[int, tuple[float, float]], float]:
    """OLS of y on dummies for groups 1-3 (control 0), HC1 standard errors, adjusted R2."""
    g = group.to_numpy(dtype=int)
    yv = y.to_numpy(dtype=float)
    x = np.column_stack([np.ones(len(g))] + [(g == k).astype(float) for k in (1, 2, 3)])
    n, k = x.shape
    xtx_inv = np.linalg.inv(x.T @ x)
    beta = xtx_inv @ x.T @ yv
    e = yv - x @ beta
    meat = x.T @ (x * (e**2)[:, None])
    se = np.sqrt(np.diag(xtx_inv @ meat @ xtx_inv) * n / (n - k))
    r2 = 1 - (e @ e) / ((yv - yv.mean()) @ (yv - yv.mean()))
    adj = 1 - (1 - r2) * (n - 1) / (n - k)
    return {t: (float(beta[t]), float(se[t])) for t in (1, 2, 3)}, float(adj)


def check(
    group: pd.Series,
    y: pd.Series,
    want: tuple[dict[int, tuple[float, float]], int, float],
    what: str,
) -> None:
    coefs, n, adj = want
    assert len(y) == n, what
    got, got_adj = ols_hc1(group, y)
    for t, (b, se) in coefs.items():
        places = 4 if abs(b) < 0.1 else 3  # "0.0930", "0.0151": four places printed
        assert round(got[t][0], places) == b, (what, t, got[t])
        assert round(got[t][1], 3) == se, (what, t, got[t])
    assert round(got_adj, 3) == adj, (what, got_adj)


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    df = pd.read_parquet(BUILT)
    df["pid"] = df["participant_id"].str.split(":").str[-1]
    df["education_level"] = df["persona"].map(
        lambda p: json.loads(p)["extra"].get("education_level")
    )
    return df


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    cols = ["ResponseId", "group", "immig_dv", "immig_goodbad", "edu_cat3"]
    df, _ = pyreadstat.read_dta(gen.DTA, usecols=[*cols, "currentcountryofresidence"])
    return df.set_index("ResponseId")


def with_excluded(rows: pd.DataFrame, deposit: pd.DataFrame) -> pd.DataFrame:
    """The built rows plus the one respondent we drop, from the deposit: the authors' sample."""
    gone = deposit[deposit["currentcountryofresidence"].eq(gen.REVOKED)]
    assert len(gone) == 1 and gone.index[0] not in set(rows["pid"])
    back = pd.DataFrame(
        {
            "pid": gone.index,
            "condition_num": gone["group"].astype(int).to_numpy(),
            "response_num": gone["immig_dv"].astype(float).to_numpy(),
        }
    )
    return pd.concat([rows[["pid", "condition_num", "response_num"]], back], ignore_index=True)


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    tmp = gen.RAW / ".fresh_osf_drvsa.csv"
    gen.prep().to_csv(tmp, index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@needs_built
def test_each_person_has_their_deposited_arm(rows: pd.DataFrame, deposit: pd.DataFrame) -> None:
    assert len(rows) == 1202 and rows["pid"].is_unique
    want = deposit.loc[rows["pid"], "group"].astype(int).to_numpy()
    assert (rows["condition_num"].to_numpy() == want).all()
    answer = deposit.loc[rows["pid"], "immig_dv"].astype(float).to_numpy()
    assert (rows["response_num"].to_numpy() == answer).all()


@needs_built
def test_each_arm_carries_its_own_text(rows: pd.DataFrame) -> None:
    text = rows.groupby("condition_num")["condition"].agg(set)
    assert all(len(t) == 1 for t in text)
    t = {k: next(iter(v)) for k, v in text.items()}
    for k in range(4):
        assert t[k].startswith("Now you will be shown information about a current political")
        assert ("Universal Credit" in t[k]) == (k in (1, 3)), k
        assert ("right to work" in t[k]) == (k in (2, 3)), k
    assert t[0].endswith("60,000 Ukrainian visa holders have now arrived in the UK.")
    assert "can also claim Universal Credit" in t[3]


@needs_raw
@needs_built
def test_whole_sample_reproduces_table_1(rows: pd.DataFrame, deposit: pd.DataFrame) -> None:
    full = with_excluded(rows, deposit)
    check(full["condition_num"], full["response_num"], WHOLE, "whole")
    # Appendix, descriptive statistics: the outcome's mean and SD over 1,203.
    assert round(full["response_num"].mean(), 3) == 6.422
    assert round(full["response_num"].std(), 3) == 2.736


@needs_raw
@needs_built
@pytest.mark.parametrize("band", ["low", "middle"])
def test_education_subgroups_reproduce_table_2(
    rows: pd.DataFrame, deposit: pd.DataFrame, band: str
) -> None:
    """Education from the BUILT persona. The excluded respondent is in the authors' low group
    (edu_cat3 = 1, asserted), so the low group adds them back from the deposit."""
    gone = deposit[deposit["currentcountryofresidence"].eq(gen.REVOKED)]
    assert gone["edu_cat3"].tolist() == [1]
    labels = LOW if band == "low" else MIDDLE
    sub = rows[rows["education_level"].isin(labels)]
    if band == "low":
        full = with_excluded(rows, deposit)
        sub = full[full["pid"].isin([*sub["pid"], *gone.index])]
    check(sub["condition_num"], sub["response_num"], EDUCATION[band], band)


@needs_raw
@needs_built
@pytest.mark.parametrize("band", list(IMMIGRATION))
def test_immigration_subgroups_reproduce_table_1(
    rows: pd.DataFrame, deposit: pd.DataFrame, band: tuple[int, int]
) -> None:
    full = with_excluded(rows, deposit)
    attitude = deposit.loc[full["pid"], "immig_goodbad"].to_numpy()
    sub = full[(attitude >= band[0]) & (attitude <= band[1])]
    check(sub["condition_num"], sub["response_num"], IMMIGRATION[band], str(band))
