"""The reshare_858804 recipe (Brown & Stowasser: justifying a city-centre driving charge by the
environment, by health, or by either with the other as a co-benefit; UK Data Service ReShare
858804).

The generator takes the five arms' texts from the Qualtrics print and each person's arm,
answers and persona from the deposited CSV. These tests stop a hand edit drifting from it and
check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, each person's arm is the block whose columns they answered in the
  deposit, read here without the generator, and each arm carries its own text;
- from the BUILT rows, the authors' Stata log (Justifying_driving_charge_analysis.log and the
  cleaning log): approval on any message and on the four groups; the motive by group
  cross-tab and the odds ratios of "raise funds"; approval on the motive; the moderation
  models by climate belief (an outcome here), gender, age group, area type and income (persona
  here), each to the log's printed precision; the distance index's and trust index's Cronbach's
  alpha and the distance index's regression on the environmental messages.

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
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_858804.py"
BUILT = REPO / "data" / "processed" / "reshare_858804.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_858804", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_858804"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DATA.exists(), reason="reshare_858804 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="reshare_858804 not built")

TASK = {
    "pd_local": 0,
    "pd_far": 1,
    "pd_dev": 2,
    "pd_like_me": 3,
    "pd_uncertain": 4,
    "pd_temporal": 5,
    "approval": 6,
    "motive": 7,
    "cause_cc": 8,
    "trust_laws": 9,
    "trust_resources": 10,
    "trust_info": 11,
}


def ols(y: np.ndarray, cols: dict[str, np.ndarray]) -> tuple[dict[str, tuple[float, float]], float]:
    """OLS with a constant and Stata's classic standard errors; all-zero columns dropped
    (Stata's "(empty)"). Returns name -> (coefficient, SE) and R2."""
    names = ["_cons", *[k for k, v in cols.items() if v.any()]]
    x = np.column_stack([np.ones(len(y)), *[cols[k] for k in names[1:]]]).astype(float)
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    e = y - x @ beta
    n, k = x.shape
    s2 = (e @ e) / (n - k)
    se = np.sqrt(np.diag(np.linalg.inv(x.T @ x)) * s2)
    r2 = 1 - (e @ e) / ((y - y.mean()) @ (y - y.mean()))
    return {nm: (float(b), float(s)) for nm, b, s in zip(names, beta, se, strict=True)}, float(r2)


def same(got: float, want: float) -> bool:
    """Equal to the figure as the log prints it, to its last printed decimal place."""
    text = repr(want)
    places = len(text.split(".")[1]) if "." in text else 0
    return round(got, places) == want


def check(
    got: tuple[dict[str, tuple[float, float]], float],
    want: dict[str, tuple[float, float]],
    r2: float,
) -> None:
    coefs, got_r2 = got
    for name, (b, se) in want.items():
        assert same(coefs[name][0], b), (name, coefs[name], b)
        assert same(coefs[name][1], se), (name, coefs[name], se)
    assert round(got_r2, 4) == r2, got_r2


def groups(g: np.ndarray) -> dict[str, np.ndarray]:
    return {k: (g == i).astype(float) for i, k in enumerate(["E", "H", "Eh", "He"], start=1)}


def alpha(items: pd.DataFrame) -> float:
    k = items.shape[1]
    return float(k / (k - 1) * (1 - items.var().sum() / items.sum(axis=1).var()))


@pytest.fixture(scope="module")
def wide() -> pd.DataFrame:
    """The built rows, one line per person: arm, each task's answer, and the persona."""
    df = pd.read_parquet(BUILT)
    df["pid"] = df["participant_id"].str.split(":").str[-1].astype(int)
    out = df.pivot(index="pid", columns="task_num", values="response_num")
    out.columns = [next(k for k, v in TASK.items() if v == c) for c in out.columns]
    arm = df.groupby("pid")["condition_num"].agg(set)
    assert arm.map(len).eq(1).all()
    out["group"] = arm.map(lambda s: next(iter(s)))
    persona = df.drop_duplicates("pid").set_index("pid")["persona"].map(json.loads)
    out["gender"] = persona.map(lambda p: p["gender"])
    out["age"] = persona.map(lambda p: p["age"])
    out["urban_rural"] = persona.map(lambda p: p["urban_rural"])
    out["income"] = persona.map(lambda p: p["extra"].get("gross_personal_income"))
    return out


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    tmp = gen.RAW / ".fresh_reshare_858804.csv"
    gen.prep().to_csv(tmp, index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@needs_built
def test_each_person_has_the_block_they_answered(wide: pd.DataFrame) -> None:
    """Read straight from the deposit: the one DV column each person answered names their arm,
    and their built approval is that column's answer on the 1-7 coding."""
    raw = pd.read_csv(gen.DATA)
    assert len(wide) == 698 and list(wide.index) == list(range(1, 699))
    dv = {0: "Control DV", 1: "E DV", 2: "H DV", 3: "EH DV", 4: "HE DV"}
    filled = raw[list(dv.values())].notna()
    assert filled.sum(axis=1).eq(1).all()
    arm = filled.to_numpy().argmax(axis=1)
    assert (wide["group"].to_numpy() == arm).all()
    # The authors' coding (cleaning do-file), written out here rather than read from gen.
    coding = {
        "Strongly disapprove": 1,
        "Disapprove": 2,
        "Somewhat disapprove": 3,
        "Neither approve or disapprove": 4,
        "Somewhat approve": 5,
        "Approve": 6,
        "Strongly approve": 7,
    }
    answer = raw[list(dv.values())].bfill(axis=1).iloc[:, 0].map(coding)
    assert (wide["approval"].to_numpy() == answer.to_numpy()).all()
    # The distance items exist only for the treated, and only on their own block.
    assert wide.loc[wide["group"].eq(0), "pd_local"].isna().all()
    assert wide.loc[wide["group"].ne(0), "pd_local"].notna().all()


@needs_built
def test_each_arm_carries_its_own_text() -> None:
    df = pd.read_parquet(BUILT)
    text = df.groupby(["condition_num", "task_num"])["condition"].agg(set)
    assert text.map(len).eq(1).all()
    t = text.map(lambda s: next(iter(s)))
    assert t[(0, 6)] == gen.VIGNETTE
    for g in range(1, 5):
        para = gen.ARMS[g][1]
        assert t[(g, 6)] == f"{para}\n\n{gen.VIGNETTE}"
        for task in range(6):
            assert t[(g, task)] == para  # asked before the vignette
        for task in range(6, 12):
            assert t[(g, task)] == t[(g, 6)]
    assert "health" not in t[(1, 6)] and "climate" not in t[(2, 6)]
    assert "people's health" in t[(3, 6)] and "contribute to climate change." in t[(4, 6)]
    issue = df[df["task_num"].eq(0)].groupby("condition_num")["outcome"].first()
    for g in range(1, 5):
        assert f"Thinking about the {gen.ARMS[g][3]} issue above" in issue[g]


@needs_built
def test_treatment_effects_reproduce_the_log(wide: pd.DataFrame) -> None:
    y = wide["approval"].to_numpy(dtype=float)
    g = wide["group"].to_numpy()
    assert {k: int((g == k).sum()) for k in range(5)} == gen.ARM_N
    # Regression 1: reg approval treatment_effect
    got = ols(y, {"any": (g > 0).astype(float)})
    check(got, {"any": (0.5606618, 0.1773513), "_cons": (3.5, 0.1565692)}, 0.0142)
    # Regression 3: reg approval b0.experimental_groups
    check(
        ols(y, groups(g)),
        {
            "E": (0.429078, 0.2261616),
            "H": (0.442029, 0.2274413),
            "Eh": (0.5074074, 0.2287702),
            "He": (0.8846154, 0.2311027),
            "_cons": (3.5, 0.156357),
        },
        0.0211,
    )


@needs_built
def test_motives_reproduce_the_log(wide: pd.DataFrame) -> None:
    tab = pd.crosstab(wide["motive"], wide["group"])
    assert tab.to_numpy().tolist() == [
        [83, 71, 15, 59, 29],
        [23, 6, 63, 7, 49],
        [47, 58, 52, 67, 51],
        [1, 6, 8, 2, 1],
    ]
    # logit raise_funds i.experimental_groups, or: saturated, so each odds ratio is the
    # group's odds over control's.
    funds = wide["motive"].eq(3)
    odds = funds.groupby(wide["group"]).mean().map(lambda p: p / (1 - p))
    assert same(odds[0], 0.4392523)
    for k, want in zip(range(1, 5), (1.590874, 1.376546, 2.243116, 1.469701), strict=True):
        assert same(odds[k] / odds[0], want), k
    # reg approval ib1.motivation if motivation != 4
    sub = wide[wide["motive"].ne(4)]
    m = sub["motive"].to_numpy()
    got = ols(sub["approval"].to_numpy(dtype=float), {"Toxins": m == 2, "Funds": m == 3})
    assert len(sub) == 680
    check(
        got,
        {
            "Toxins": (0.0471396, 0.1727558),
            "Funds": (-1.995883, 0.1452531),
            "_cons": (4.770428, 0.1044325),
        },
        0.2592,
    )


def interaction(
    wide: pd.DataFrame, moderator: pd.Series, levels: dict[str, Any] | None
) -> tuple[dict[str, tuple[float, float]], float]:
    """reg approval i.experimental_groups##<moderator>: factor levels (dummies against the
    first) when `levels` is given, else continuous."""
    keep = moderator.notna()
    w, mod = wide[keep], moderator[keep]
    g = w["group"].to_numpy()
    cols = groups(g)
    terms = (
        {name: (mod == value).to_numpy(dtype=float) for name, value in levels.items()}
        if levels
        else {"m": mod.to_numpy(dtype=float)}
    )
    for name, v in terms.items():
        cols[name] = v
        for gname, gv in groups(g).items():
            cols[f"{gname}#{name}"] = gv * v
    return ols(w["approval"].to_numpy(dtype=float), cols)


@needs_built
def test_moderation_reproduces_the_log(wide: pd.DataFrame) -> None:
    # Climate beliefs, an OUTCOME here: cause_cc = 1 for "happening and caused by humans".
    got = interaction(wide, wide["cause_cc"], {"Human": 1})
    check(
        got,
        {
            "E": (0.4238095, 0.3152343),
            "He": (0.9679157, 0.3179425),
            "Human": (1.519048, 0.293764),
            "H#Human": (-0.3233405, 0.4265971),
            "_cons": (2.671429, 0.2169591),
        },
        0.1494,
    )
    # Gender, from the built persona (Prefer not to say blank: N 696).
    gender = wide["gender"]
    assert gender.notna().sum() == 696
    got = interaction(wide, gender, {"Female": "Female", "NB": "Non-binary"})
    check(
        got,
        {
            "E": (-0.0125313, 0.3289849),
            "Female": (-0.371305, 0.3164248),
            "NB": (1.118421, 0.9904985),
            "E#Female": (0.92331, 0.45646),
            "He#Female": (1.244885, 0.4635338),
            "_cons": (3.631579, 0.2214822),
        },
        0.0442,
    )
    assert "He#NB" not in got[0]  # Stata: "(empty)"
    # Age group (the cleaning do-file's decades from 18-29), continuous, N 693.
    age = wide["age"].map(lambda a: None if pd.isna(a) else (1 if a < 30 else int(a) // 10 - 1))
    assert age.notna().sum() == 693
    got = interaction(wide, age.astype(float), None)
    check(
        got,
        {"E": (1.086243, 0.5038743), "m": (0.0065815, 0.09897), "He#m": (0.1456226, 0.1507758)},
        0.0368,
    )
    # Area type, 1 rural .. 4 city, continuous, N 697.
    area = wide["urban_rural"].map(
        {
            "A rural area": 1,
            "A small town (5,000-24,999 population)": 2,
            "A large town (25,000+ population)": 3,
            "A city": 4,
        }
    )
    assert area.notna().sum() == 697
    got = interaction(wide, area.astype(float), None)
    check(
        got,
        {"Eh": (1.555337, 0.6187902), "m": (0.2405808, 0.1460744), "_cons": (2.80794, 0.4483812)},
        0.0281,
    )
    # Income band 1-11 in the print's order, continuous, N 667.
    band = wide["income"].map({label: i for i, label in enumerate(gen.INCOME, start=1)})
    assert band.notna().sum() == 667 and wide["income"].notna().sum() == 667
    got = interaction(wide, band.astype(float), None)
    check(
        got,
        {"He": (1.259005, 0.4713156), "m": (0.0087539, 0.0745804), "Eh#m": (-0.1044199, 0.1112995)},
        0.0272,
    )


@needs_built
def test_indices_reproduce_the_log(wide: pd.DataFrame) -> None:
    treated = wide[wide["group"].ne(0)]
    assert len(treated) == 544
    # The cleaning do-file scores distance so higher is further: the local and like-me
    # statements reversed, the rest as coded here (1 Strongly disagree .. 5, 1 already .. 5).
    pd_items = pd.DataFrame(
        {
            "local": 6 - treated["pd_local"],
            "far": treated["pd_far"],
            "like_me": 6 - treated["pd_like_me"],
            "dev": treated["pd_dev"],
            "uncertain": treated["pd_uncertain"],
            "temporal": treated["pd_temporal"],
        }
    )
    assert round(alpha(pd_items), 4) == 0.7307
    index = pd_items.sum(axis=1).to_numpy(dtype=float)
    enviro = treated["group"].isin([1, 3]).to_numpy(dtype=float)
    coefs, _ = ols(index, {"enviro": enviro})
    # mediate's mediator equation (robust SEs there; the coefficients are OLS).
    assert same(coefs["enviro"][0], 0.1833766) and same(coefs["_cons"][0], 13.79851)
    trust = wide[["trust_laws", "trust_resources", "trust_info"]]
    assert round(alpha(trust), 4) == 0.8813
