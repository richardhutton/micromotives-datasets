"""The VXJPN5 recipes (Bechtel, Scheve & van Lieshout: three climate-policy experiments, UK 2019).

The generator takes every word from YouGov's fielded UK questionnaire and each person's
arms and answers from the deposit's .dta. These tests stop a hand edit drifting from it and
check the facts the rows rest on, from the BUILT rows:

- the recipes and the coded files are what the generator writes;
- each person's condition text carries exactly the words their assignment codes call for,
  read here from the deposit without the generator;
- every person's arm and answers equal the authors' own coded variables in their analysis
  file (pooled_touse.dta, doi:10.7910/DVN/GCNO77), an independent build of the survey;
- CACE1 reproduces the six UK bars of the authors' Supplementary Fig. 2a (Nature
  Communications 2022): the weighted share approving a carbon tax by multilateralism and
  effectiveness, to the two decimals printed in SuppFig2.pdf.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_VXJPN5.py"
BUILT = {e: REPO / "data" / "processed" / f"VXJPN5_{e}.parquet" for e in ("q2", "ccbe", "cace")}
POOLED = REPO / "data" / "raw" / "VXJPN5" / "ncomms" / "pooled_touse.dta"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_VXJPN5", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_VXJPN5"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="VXJPN5 not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="VXJPN5 not built"
)
needs_pooled = pytest.mark.skipif(not POOLED.exists(), reason="GCNO77 pooled file not fetched")

# SuppFig2.pdf, panel (a), United Kingdom, as printed: (effectiveness, multilateral) -> share.
SUPP_FIG_2A_UK = {
    ("none", 0): 0.60,
    ("none", 1): 0.70,
    ("high", 0): 0.63,
    ("high", 1): 0.73,
    ("low", 0): 0.63,
    ("low", 1): 0.60,
}
N = 2000


def _pid(built: pd.DataFrame) -> pd.Series:
    return built["participant_id"].str.split(":").str[-1].astype(int)


@pytest.fixture(scope="module")
def built() -> dict[str, pd.DataFrame]:
    return {e: pd.read_parquet(p).assign(caseid=lambda d: _pid(d)) for e, p in BUILT.items()}


@pytest.fixture(scope="module")
def raw() -> pd.DataFrame:
    df = pd.read_stata(gen.DTA, convert_categoricals=False)
    df["caseid"] = df["caseid"].astype(int)
    return df.set_index("caseid")


@pytest.fixture(scope="module")
def pooled() -> pd.DataFrame:
    cols = [
        "caseid", "country", "weight", "treatysupport", "infotreaty", "D_coststreaty",
        "Dcost_high", "Dbenefits_vhigh", "Dbenefits_high", "Dbenefits_medium",
        "Dbenefits_low", "Dcosts_year_2030", "Dcosts_year_2040", "Dcosts_year_2050", "CCBE",
        "Dmult", "cace_info", "cace_disapproval", "polappfirst", "bttrlfchldrn",
        "dstrbtcstsmfairly", "svanmlsplnts", "imprvpplshealth", "moregvtregltn",
        "causehghrenrgyprcs", "cstsjobshrmecon",
    ]  # fmt: skip
    p = pd.read_stata(POOLED, columns=cols, convert_categoricals=False)
    p = p[p["country"] == 2].copy()
    p["caseid"] = p["caseid"].astype(int)
    assert len(p) == N
    return p.set_index("caseid")


def test_recipes_are_generated() -> None:
    for exp in gen.EXPERIMENTS:
        assert gen.recipe_path(exp).read_text() == gen.render(exp), exp


@needs_raw
def test_coded_files_are_generated() -> None:
    for exp, fresh in gen.prep().items():
        on_disk = pd.read_csv(gen.RAW / gen.data_file(exp))
        fresh.to_csv(tmp := gen.RAW / f".fresh_{exp}.csv", index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), exp
        finally:
            tmp.unlink()


def _one_text(rows: pd.DataFrame) -> pd.Series:
    """Each person's single condition text."""
    t = rows.groupby("caseid")["condition"].agg(set)
    assert (t.map(len) == 1).all()
    return t.map(lambda s: next(iter(s)))


@needs_raw
@needs_built
def test_condition_text_follows_the_assignment(
    built: dict[str, pd.DataFrame], raw: pd.DataFrame
) -> None:
    # Q2: the cost, and which preface sentence (or none).
    t = _one_text(built["q2"])
    r = raw.loc[t.index]
    assert len(t) == N
    assert (t.str.contains("pay on average £60 more") == (r["CCD_treatment"] == 3)).all()
    assert (t.str.contains("pay on average £15 more") == (r["CCD_treatment"] == 1)).all()
    assert (t.str.contains("substantially higher for richer") == (r["CCD_treatment2"] == 1)).all()
    assert (t.str.contains("relative to income for poorer") == (r["CCD_treatment2"] == 2)).all()
    assert (t.str.count("However") == (r["CCD_treatment2"] != 3)).all()
    # CCBE: cost, degree, year.
    t = _one_text(built["ccbe"])
    r = raw.loc[t.index]
    assert len(t) == N
    assert (t.str.contains("by £60 per month") == (r["CCBE_cost"] == 2)).all()
    degree = r["CCBE_degree"].map({1: "most", 2: "some", 3: "few", 4: "very few"})
    year = r["CCBE_year"].map({1: "2030", 2: "2040", 3: "2050"})
    want = "this would avoid " + degree + " of the economically"
    assert all(w in s for w, s in zip(want, t, strict=True))
    assert all(s.endswith(f"climate change by {y}.") for y, s in zip(year, t, strict=True))
    # CACE: who, and the effectiveness sentence.
    rows = built["cace"]
    t = _one_text(rows)
    r = raw.loc[t.index]
    assert len(t) == N
    assert (t.str.contains("and other major countries decide") == (r["CACE_who"] == 2)).all()
    assert (t.str.contains("avoid a few of") == (r["CACE_treatment"] == 1)).all()
    assert (t.str.contains("avoid most of") == (r["CACE_treatment"] == 2)).all()
    # The consequences stem: never "In addition" (dropped, sequence signposting); "other major
    # economies" for who 2.
    stems = rows[rows["task_num"] > 0].groupby("caseid")["outcome"].agg(set)
    assert (stems.map(len) == 7).all()
    first = stems.map(lambda s: sorted(s)[0])
    r = raw.loc[first.index]
    assert not first.str.contains("In addition").any()
    assert first.str.startswith("If these policies").all()
    stem_line = first.str.split("\n").str[0]
    assert (stem_line.str.contains("other major economies") == (r["CACE_who"] == 2)).all()
    for rows in built.values():
        assert not rows["condition"].str.contains(r"\$").any()


@needs_built
@needs_pooled
def test_rows_equal_the_authors_coded_variables(
    built: dict[str, pd.DataFrame], pooled: pd.DataFrame
) -> None:
    # Q2: arm and answer (the authors' treatysupport is 11 minus the fielded code).
    q2 = built["q2"].set_index("caseid")
    p = pooled.loc[q2.index]
    assert len(q2) == N
    assert (q2["response_num"] == 11 - p["treatysupport"]).all()
    cost = q2["factors"].map(lambda f: f["household_cost"])
    assert ((cost == "60_pounds") == (p["D_coststreaty"] == 1)).all()
    dist = q2["factors"].map(lambda f: f["cost_distribution"])
    want = p["infotreaty"].map({1: "ability_to_pay", 2: "not_ability_to_pay", 3: "none"})
    assert (dist == want).all()
    # CCBE.
    cc = built["ccbe"].set_index("caseid")
    p = pooled.loc[cc.index]
    assert len(cc) == N
    assert (cc["response_num"] == p["CCBE"]).all()
    f = cc["factors"]
    assert ((f.map(lambda x: x["household_cost"]) == "60_pounds") == (p["Dcost_high"] == 1)).all()
    share = f.map(lambda x: x["share_of_damage_avoided"])
    for level, dummy in [
        ("most", "Dbenefits_vhigh"),
        ("some", "Dbenefits_high"),
        ("few", "Dbenefits_medium"),
        ("very_few", "Dbenefits_low"),
    ]:
        assert ((share == level) == (p[dummy] == 1)).all(), level
    for year in ("2030", "2040", "2050"):
        got = f.map(lambda x: x["by_year"]) == year
        assert (got == (p[f"Dcosts_year_{year}"] == 1)).all(), year
    # CACE: arm, approval, and the seven consequences.
    rows = built["cace"]
    approval = rows[rows["task_num"] == 0].set_index("caseid")
    p = pooled.loc[approval.index]
    assert len(approval) == N
    assert (approval["response_num"] == p["cace_disapproval"]).all()
    who = approval["factors"].map(lambda x: x["who_implements"])
    assert ((who == "multilateral") == (p["Dmult"] == 1)).all()
    info = approval["factors"].map(lambda x: x["expert_effectiveness"])
    assert (info == p["cace_info"].map({1: "low", 2: "high", 3: "none"})).all()
    dummies = [
        "bttrlfchldrn", "dstrbtcstsmfairly", "svanmlsplnts", "imprvpplshealth",
        "moregvtregltn", "causehghrenrgyprcs", "cstsjobshrmecon",
    ]  # fmt: skip
    for task, dummy in enumerate(dummies, 1):
        item = rows[rows["task_num"] == task].set_index("caseid")
        assert len(item) == N, task
        yes = item["response_num"] == 1
        assert (yes == (pooled.loc[item.index, dummy] == 1)).all(), dummy
        assert not item["outcome"].str.contains("In addition").any(), dummy


@needs_built
@needs_pooled
def test_cace1_reproduces_supplementary_figure_2a(
    built: dict[str, pd.DataFrame], pooled: pd.DataFrame
) -> None:
    rows = built["cace"]
    a = rows[rows["task_num"] == 0].set_index("caseid")
    a = a.assign(
        weight=pooled.loc[a.index, "weight"],
        approve=(a["response_num"] <= 5).astype(float),  # ctaxapprove > 5
        info=a["factors"].map(lambda x: x["expert_effectiveness"]),
        mult=a["factors"].map(lambda x: int(x["who_implements"] == "multilateral")),
    )
    for (info, mult), want in SUPP_FIG_2A_UK.items():
        cell = a[(a["info"] == info) & (a["mult"] == mult)]
        share = np.average(cell["approve"], weights=cell["weight"])
        assert round(share, 2) == want, (info, mult, share)


@needs_built
def test_every_arm_has_its_own_text(built: dict[str, pd.DataFrame]) -> None:
    for exp, n_arms in (("q2", 6), ("ccbe", 24), ("cace", 6)):
        text = built[exp].groupby("condition_num")["condition"].agg(set)
        assert len(text) == n_arms, exp
        assert all(len(t) == 1 for t in text), exp
        assert len({next(iter(t)) for t in text}) == n_arms, exp
