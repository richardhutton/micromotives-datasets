"""The osf_g65qu recipes (Arechar et al. 2023, misinformation across 16 countries; UK sample).

The generator reads the words from the deposited UK .qsf and each person's ratings from the
authors' CR.csv. These tests stop a hand edit drifting from it and check the facts the rows
rest on:

- the recipes and the coded files are what the generator writes;
- the headlines and their truth are read here, without the generator, from the .qsf's loop and
  its debrief (which lists the TRUE headlines); a row's condition ends with exactly the
  headline the deposit's rating column names, and no row's text carries its truth;
- from the BUILT rows, every response is the deposit's rating for that person and headline,
  and every arm is the deposit's Condition;
- the answer key, from the BUILT rows: SI Table S2 (UK: 2,108 rated, 2,078 rated all 20), the
  UK means of SI Table S4 and the share with a degree in Table S5; and the authors'
  pre-registered model (230412 CR.do, Figure 5) fitted to the built rows against the same model
  fitted to the deposit by the .do file's own steps, transcribed below, and pinned.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import html
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_g65qu.py"
RAW = REPO / "data" / "raw" / "osf_g65qu"
DEPOSIT = RAW / "CR.csv"
QSF = RAW / "CPUK.qsf"
BUILT = {e: REPO / "data" / "processed" / f"osf_g65qu_{e}.parquet" for e in ("share", "accuracy")}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_g65qu", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_g65qu"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not DEPOSIT.exists(), reason="osf_g65qu not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="osf_g65qu not built"
)
ARM_OF_NAME = {"share_only": 1, "accuracy_prompt": 2, "tips": 4}


def _straight(s: str) -> str:
    return s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')


@functools.cache
def _qsf_headlines() -> list[str]:
    """The loop's field 1, headline k at index k-1, read without the generator."""
    survey = json.loads(QSF.read_text())
    for e in survey["SurveyElements"]:
        if e["Element"] != "BL":
            continue
        for b in e["Payload"].values() if isinstance(e["Payload"], dict) else e["Payload"]:
            if b.get("Description") == "Headline":
                loop = b["Options"]["LoopingOptions"]["Static"]
                return [_straight(loop[str(k)]["1"]) for k in range(1, 46)]
    raise AssertionError("no Headline block")


@functools.cache
def _qsf_true_headlines() -> list[str]:
    """The debrief's list of TRUE headlines."""
    survey = json.loads(QSF.read_text())
    p = next(
        e["Payload"]
        for e in survey["SurveyElements"]
        if e["Element"] == "SQ" and e["Payload"]["DataExportTag"] == "debrief"
    )
    return [_straight(html.unescape(c["Display"])).strip() for c in p["Choices"].values()]


@functools.cache
def _uk() -> pd.DataFrame:
    df = pd.read_csv(DEPOSIT, low_memory=False)
    return df[df["Country"] == "uk"]


@functools.cache
def _built() -> pd.DataFrame:
    return pd.concat([pd.read_parquet(p) for p in BUILT.values()], ignore_index=True)


def _people() -> pd.DataFrame:
    """One persona per built participant."""
    b = _built().drop_duplicates("participant_id")
    return pd.DataFrame([json.loads(p) for p in b["persona"]])


def _num(text: Any) -> float:
    return float("nan") if text is None or pd.isna(text) else float(str(text).split(" ")[0])


# --- the recipes are what the generator writes ----------------------------------------------


@needs_raw
def test_coded_files_are_generated() -> None:
    fresh = gen.prep()
    for exp in gen.EXPERIMENTS:
        on_disk = pd.read_csv(RAW / gen.data_file(exp))
        tmp = RAW / f".fresh_{exp}.csv"
        fresh[exp].to_csv(tmp, index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), exp
        finally:
            tmp.unlink()


@needs_raw
def test_recipes_are_generated() -> None:
    for exp in gen.EXPERIMENTS:
        assert gen.recipe_path(exp).read_text() == gen.dump(exp), exp


# --- the words and the truth ------------------------------------------------------------------


@needs_raw
def test_true_headlines_are_h31_to_h45_and_only_a_factor() -> None:
    heads = _qsf_headlines()
    assert _qsf_true_headlines() == heads[30:]
    levels = gen.dimensions("accuracy")["headline"]["levels"]
    for k in range(1, 46):
        assert levels[k]["text"] == heads[k - 1]
        assert levels[k]["level"] == f"h{k:02d}_{'true' if k > 30 else 'false'}"
    for exp in gen.EXPERIMENTS:
        text = gen.template_text(exp) + "".join(
            lv["text"] for d in gen.dimensions(exp).values() for lv in d["levels"].values()
        )
        assert not re.search(r"\b(true|false)\b", text, re.I), exp
        assert "20 in total" not in text and "(20" not in text


def test_the_arms_differ_only_before_the_instructions() -> None:
    share = gen.instructions("share")
    texts = {a: gen.arm_text(a) for a in (1, 2, 4)}
    assert all(t.endswith(share) for t in texts.values())
    assert texts[1] == share
    assert "Be sceptical of headlines." in texts[4] and "pretest" not in texts[4]
    assert texts[2].count("- ") == 4 and "which one was not recorded" in texts[2]


# --- the rows: each states the deposit's headline, arm and answer ---------------------------


@needs_raw
@needs_built
def test_every_row_is_the_deposits_rating_of_its_headline() -> None:
    heads = _qsf_headlines()
    uk = _uk().set_index("id")
    built = _built()
    pid = built["participant_id"].astype(str).str.extract(r"(\d+)$")[0].astype(int)
    k = built["task_num"].astype(int) + 1
    want = np.array([uk.at[p, f"rating_{j}"] for p, j in zip(pid, k, strict=True)])
    assert (built["response"].astype(float).to_numpy() == want).all()
    for cond, j in zip(built["condition"], k, strict=True):
        assert cond.endswith("\n\n" + heads[j - 1])
    factors = [f if isinstance(f, dict) else json.loads(f) for f in built["factors"]]
    for f, j in zip(factors, k, strict=True):
        assert f["headline"] == f"h{j:02d}_{'true' if j > 30 else 'false'}"
    arm = [ARM_OF_NAME.get(f.get("arm", ""), 3) for f in factors]
    dep_arm = uk.loc[pid, "Condition"].to_numpy()
    assert (np.array(arm) == dep_arm).all()
    # The TEXT of the arm is the deposit's Condition's screen, read off the row itself.
    opening = {
        1: "For this study, you will be presented with a set of news headlines about COVID-19."
        "\n\nWe are interested in the extent to which you would consider sharing",
        2: "First, we would like to pretest an actual news headline",
        3: "For this study, you will be presented with a set of news headlines about COVID-19."
        "\n\nWe are interested in whether you think the information is accurate.",
        4: "Think carefully about the news with these tips\n- Be sceptical of headlines.",
    }
    for cond, c in zip(built["condition"], dep_arm, strict=True):
        assert cond.startswith(opening[int(c)]), c
        assert ("Be sceptical" in cond) == (c == 4) and ("pretest" in cond) == (c == 2)
    # Every rating the deposit holds for the UK is built, once.
    n_dep = int(_uk()[[f"rating_{j}" for j in range(1, 46)]].notna().sum().sum())
    assert len(built) == n_dep == 41_759
    assert not built.duplicated(["participant_id", "task_num"]).any()


# --- the answer key ---------------------------------------------------------------------------


@needs_built
def test_si_table_s2_uk_counts() -> None:
    per_person = _built().groupby("participant_id").size()
    assert len(per_person) == 2_108  # "Give ratings"
    assert (per_person == 20).sum() == 2_078  # "Finish ratings"


@needs_built
def test_si_tables_s4_and_s5_uk() -> None:
    p = _people()
    extra = pd.DataFrame(list(p["extra"]))
    s4 = {
        "place_on_the_social_ladder": 5.50,
    }
    # No attitude or disposition asked after the headlines reaches the persona.
    for gone in ("willingness_to_take_risks", "trust_in_people_met_in_daily_life"):
        assert gone not in extra.columns, gone
    assert not [c for c in extra.columns if "democracy" in c or "incomes" in c]
    for field, want in s4.items():
        assert round(extra[field].map(_num).mean(), 2) == pytest.approx(want), field
    assert (
        round(
            (extra["ethnic_majority_or_minority"] == "Ethnic minority").sum()
            / extra["ethnic_majority_or_minority"].notna().sum(),
            2,
        )
        == 0.20
    )
    # urbanrural and urchild: the codebook's 1-6 ordering of the .qsf's bands.
    bands = [
        "Under 2,500",
        "2,501-20,000",
        "20,001-50,000",
        "50,001-100,000",
        "100,001-500,000",
        "500,001 or more",
    ]
    for field, want in (
        ("town_or_community_size", 3.42),
        ("town_or_community_size_growing_up", 3.25),
    ):
        codes = extra[field].dropna().map(lambda s: bands.index(s) + 1)
        assert round(codes.mean(), 2) == want, field
    # Table S5: 41% of those aged 25-64 hold at least a bachelor's degree.
    mid = (p["age"] > 24) & (p["age"] < 65) & extra["education_level"].notna()
    degree = extra.loc[mid, "education_level"].isin(["Undergraduate degree", "Postgraduate degree"])
    assert round(degree.mean() * 100) == 41


def _model(df: pd.DataFrame) -> np.ndarray:
    """230412 CR.do, Figure 5: rating rescaled (r-1)/5 on real, the three arm dummies and
    real x each (OLS point estimates; their cluster2 changes only the errors)."""
    y = (df["rating"].to_numpy() - 1) / 5
    real = (df["item_num"] > 30).astype(float).to_numpy()
    d = {c: (df["condition"] == c).astype(float).to_numpy() for c in (2, 3, 4)}
    x = np.column_stack(
        [np.ones(len(df)), real, d[2], d[4], d[3], real * d[2], real * d[4], real * d[3]]
    )
    return np.linalg.lstsq(x, y, rcond=None)[0]


# Pinned once from the deposit by the transcription below: _cons, real, prompt, tips, justacc,
# real x prompt, real x tips, real x justacc (UK, 41,759 ratings).
PINNED = [
    0.24141319,
    0.12976717,
    0.00348477,
    0.00791316,
    -0.04638599,
    0.03827605,
    0.01031318,
    0.26532236,
]


@needs_raw
@needs_built
def test_authors_model_from_the_built_rows() -> None:
    # The .do file: keep tookpart; reshape long rating_, i(id) j(item_num); drop if missing.
    uk = _uk()
    r = [f"rating_{k}" for k in range(1, 46)]
    tp = uk[uk[r].notna().any(axis=1)]
    long = tp.melt(id_vars=["id", "Condition"], value_vars=r, value_name="rating").dropna()
    long["item_num"] = long["variable"].str[len("rating_") :].astype(int)
    dep = _model(long.rename(columns={"Condition": "condition"}))
    assert dep == pytest.approx(PINNED, abs=5e-9)
    built = _built()
    factors = [f if isinstance(f, dict) else json.loads(f) for f in built["factors"]]
    ours = pd.DataFrame(
        {
            "rating": built["response"].astype(float),
            "item_num": built["task_num"].astype(int) + 1,
            "condition": [ARM_OF_NAME.get(f.get("arm", ""), 3) for f in factors],
        }
    )
    assert _model(ours) == pytest.approx(dep, abs=1e-12)
    # The paper's reading for the UK: sharing discernment b1, raised by the prompt (b6) and
    # the tips (b7); accuracy judgements far more discerning (b1 + b5).
    b = _model(ours)
    assert b[1] > 0 and b[5] > 0 and b[6] > 0 and b[1] + b[7] > 2 * b[1]
