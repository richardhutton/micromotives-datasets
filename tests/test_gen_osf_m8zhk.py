"""The osf_m8zhk recipe (UK, Covid-19 advice from science or the government) and its checks.

- the recipe and the coded data file are what the generator writes;
- the four arms differ only where the design says, word-for-word from the UK printout;
- every built row's arm and answer equal the deposit's own columns, read from the .sav
  independently of the coded file;
- the manuscript's UK figures (Table 1, the d of source on trust, Table 2's two moderation
  models) are reproduced from the BUILT rows, and swapping the arms' source breaks them.
  Coefficients cannot see the advice's words (ledger: EFXNLX); they check the source
  assignment, the trust and reality ties and the persona.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_m8zhk.py"
RECIPE = REPO / "recipes" / "osf_m8zhk_covid_advice.yaml"
BUILT = REPO / "data" / "processed" / "osf_m8zhk_covid_advice.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_m8zhk", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(
    not (gen.SAV.exists() and gen.DOCX.exists()), reason="osf_m8zhk not fetched"
)
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.SAV.exists()), reason="osf_m8zhk not built"
)

# The .sav's own arm names, written out here rather than read from the generator.
ARM_OF = {
    (0, "science", "certain"): "Science_certain",
    (1, "science", "uncertain"): "Science_uncertain",
    (2, "government", "certain"): "Government_certain",
    (3, "government", "uncertain"): "Government_uncertain",
}
# The deposit's column for each outcome, by the item's own words in the BUILT outcome.
COLUMN_OF_ITEM = {
    "I will wear a face covering in enclosed spaces (e.g., supermarket, public transport).": (
        "face"
    ),
    "I will regularly wash my hands thoroughly.": "hands",
    "I will socially distance from strangers on the street.": "space",
    "I will be at places where other people will also be (e.g., restaurant, pub, church, cafe).": (
        "places"
    ),
    "Covid-19 prevention measures in your opinion?": "trust",
    "presented earlier reflects reality?": "reality",
}
# Manuscript, UK (N = 925 after the attention check).
TABLE_1 = {"age": (46.51, 17.26), "edu": (15.69, 3.42), "pol": (4.64, 2.01)}
TABLE_1["religiosity"] = (2.43, 1.81)
WOMEN_PCT = 50.8
D_SOURCE_ON_TRUST = 0.66
POL_T, POL_DF = 2.85, 920
# (source, -1 SD or +1 SD) -> (mean, SE): Table 2, UK column.
POL_MEANS = {
    ("science", -1): (5.90, 0.09),
    ("science", 1): (5.66, 0.08),
    ("government", -1): (4.80, 0.08),
    ("government", 1): (5.05, 0.09),
}
REL_T = 0.78


@needs_raw
def test_recipe_and_data_file_are_what_the_generator_writes() -> None:
    assert RECIPE.read_text() == gen.render()
    assert gen.same_csv(gen.derive())


@needs_raw
def test_arms_differ_only_where_the_design_says() -> None:
    gen.check_structure()
    rec = load(RECIPE)
    texts = {a.condition_num: a.text for a in rec.condition.arms}
    assert len(set(texts.values())) == 4
    for arm in rec.condition.arms:
        t = arm.text
        science = arm.factors["source"] == "science"
        certain = arm.factors["certainty"] == "certain"
        assert ("Journal of Medicine" in t) == science
        assert ("UK government led by Boris Johnson" in t) == (not science)
        assert t.startswith("Now, we would like") == (not science)
        assert ("actions will prevent" in t) == certain
        assert ("actions may prevent" in t) == (not certain)
        assert ("potentially" in t) == (not certain)
        assert ("Washing your hands" in t) == (
            arm.factors != {"source": "science", "certainty": "certain"}
        )
        assert "next page" not in t and "After reading" not in t and "\xa0" not in t
        assert t.count("\n\n") == 8 and "6. Self-isolating after travelling abroad." in t
        trust = arm.items.get(4)
        assert (trust is not None) == (not science)
        if trust is not None:
            assert trust.outcome_question and "government's reports" in trust.outcome_question


def test_outcomes_are_the_six_built_questions() -> None:
    rec = load(RECIPE)
    assert [o.var for o in rec.outcomes] == ["face", "hands", "space", "places", "trust", "reality"]
    assert [o.scale.max for o in rec.outcomes] == [5, 5, 5, 5, 7, 7]
    assert all("in the coming days?" in o.question for o in rec.outcomes[:4])
    assert "scientific findings" in rec.outcomes[4].question
    rejected = rec.condition.considered_and_rejected
    assert {"xtravel", "xhome", "confidence", "certainty_check", "source_check"} <= set(rejected)


def _deposit() -> pd.DataFrame:
    df, _ = pyreadstat.read_sav(str(gen.SAV))
    return df[df["country"] == 1].set_index("ps")


@needs_built
def test_every_built_row_matches_the_deposit() -> None:
    rows = pd.read_parquet(BUILT)
    assert len(rows) == 937 * 6 and rows["participant_id"].nunique() == 937
    d = _deposit()
    pid = rows["participant_id"].str.split(":").str[1].astype(float)
    arm = [
        ARM_OF[(n, f["source"], f["certainty"])]
        for n, f in zip(rows["condition_num"], rows["factors"].map(_factors), strict=True)
    ]
    assert (d.loc[pid, "Condition"].to_numpy() == np.asarray(arm)).all()
    cols = _column_of_task(rows)
    want = [d.at[p, cols[t]] for p, t in zip(pid, rows["task_num"], strict=True)]
    assert (np.asarray(want, dtype=float) == rows["response_num"].to_numpy()).all()
    # face .. places are the as-fielded x-variables, "5 - Very likely" stored as 7.
    for t, col in cols.items():
        if col in ("face", "hands", "space", "places"):
            sub = rows[rows["task_num"] == t]
            x = d.loc[sub["participant_id"].str.split(":").str[1].astype(float), "x" + col]
            assert (x.replace(7, 5).to_numpy() == sub["response_num"].to_numpy()).all()


def _factors(f: Any) -> dict[str, str]:
    return json.loads(f) if isinstance(f, str) else dict(f)


def _column_of_task(rows: pd.DataFrame) -> dict[int, str]:
    out = {}
    for task, text in rows[["task_num", "outcome"]].drop_duplicates().itertuples(index=False):
        stem = text.split(" Only return")[0]
        hits = {c for item, c in COLUMN_OF_ITEM.items() if stem.endswith(item)}
        assert len(hits) == 1, (task, stem)
        out[int(task)] = hits.pop()
    assert sorted(out.values()) == sorted(COLUMN_OF_ITEM.values())
    return out


def _scale_value(text: str) -> float:
    return float(text.split(" on a scale")[0])


def _people(swap_source: bool = False) -> pd.DataFrame:
    """One row per person from the BUILT rows; only the attention check from the deposit."""
    rows = pd.read_parquet(BUILT)
    cols = _column_of_task(rows)
    wide = rows.pivot(index="participant_id", columns="task_num", values="response_num")
    wide.columns = [cols[t] for t in wide.columns]
    first = rows.drop_duplicates("participant_id").set_index("participant_id")
    f = first["factors"].map(_factors)
    gov = f.map(lambda x: x["source"] == "government")
    wide["gov"] = (gov != swap_source).astype(float).loc[wide.index]
    wide["certain"] = f.map(lambda x: x["certainty"] == "certain").astype(float).loc[wide.index]
    persona = first["persona"].map(lambda p: json.loads(p) if isinstance(p, str) else p)
    persona = persona.loc[wide.index]
    extra = persona.map(lambda p: p["extra"])
    wide["age"] = persona.map(lambda p: p["age"]).astype(float)
    wide["gender"] = persona.map(lambda p: p["gender"])
    wide["edu"] = extra.map(lambda e: float(e["years_of_formal_education"]))
    wide["religiosity"] = extra.map(
        lambda e: _scale_value(e["religiosity"]) if "religiosity" in e else np.nan
    )
    wide["pol"] = extra.map(
        lambda e: (
            (
                _scale_value(e["left_right_self_placement_on_social_issues"])
                + _scale_value(e["left_right_self_placement_on_economic_issues"])
            )
            / 2
        )
    )
    d = _deposit()
    pid = wide.index.str.split(":").str[1].astype(float)
    wide["attention_check"] = d.loc[pid, "attention_check"].to_numpy()
    wide["trust_c"] = wide[["trust", "reality"]].mean(axis=1)
    return wide[wide["attention_check"] == 3]


def _ols(y: np.ndarray, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    x = np.column_stack([np.ones(len(y)), x])
    b, *_ = np.linalg.lstsq(x, y, rcond=None)
    r = y - x @ b
    df = len(y) - x.shape[1]
    cov = r @ r / df * np.linalg.inv(x.T @ x)
    return b, np.sqrt(np.diag(cov)), cov, df


def _moderation(p: pd.DataFrame, mod: str) -> tuple[np.ndarray, np.ndarray, np.ndarray, int]:
    p = p.dropna(subset=[mod])
    m = (p[mod] - p[mod].mean()).to_numpy()
    g = p["gov"].to_numpy()
    return _ols(p["trust_c"].to_numpy(), np.column_stack([g, m, g * m, p["certain"]]))


@needs_built
def test_reproduces_table_1_uk() -> None:
    p = _people()
    assert len(p) == 925
    for col, (mean, sd) in TABLE_1.items():
        assert round(p[col].mean(), 2) == mean, col
        assert round(p[col].std(), 2) == sd, col
    binary = p["gender"].isin(["Woman", "Man"])
    assert round(100 * (p.loc[binary, "gender"] == "Woman").mean(), 1) == WOMEN_PCT


@needs_built
def test_reproduces_source_effect_and_table_2_uk() -> None:
    p = _people()
    sci, gov = p.loc[p["gov"] == 0, "trust_c"], p.loc[p["gov"] == 1, "trust_c"]
    pooled = np.sqrt(
        ((len(sci) - 1) * sci.var() + (len(gov) - 1) * gov.var()) / (len(sci) + len(gov) - 2)
    )
    assert round((sci.mean() - gov.mean()) / pooled, 2) == D_SOURCE_ON_TRUST
    b, se, cov, df = _moderation(p, "pol")
    assert df == POL_DF and round(b[3] / se[3], 2) == POL_T
    sd = (p["pol"] - p["pol"].mean()).std()
    for (source, side), (mean, s) in POL_MEANS.items():
        g = 1.0 if source == "government" else 0.0
        x = np.array([1, g, side * sd, g * side * sd, p["certain"].mean()])
        assert round(float(x @ b), 2) == mean, (source, side)
        assert round(float(np.sqrt(x @ cov @ x)), 2) == s, (source, side)
    b, se, _, _ = _moderation(p, "religiosity")
    assert round(abs(b[3] / se[3]), 2) == REL_T


@needs_built
def test_swapping_the_source_breaks_the_reference() -> None:
    p = _people(swap_source=True)
    b, se, _, _ = _moderation(p, "pol")
    assert round(b[3] / se[3], 2) != POL_T
    sci, gov = p.loc[p["gov"] == 0, "trust_c"], p.loc[p["gov"] == 1, "trust_c"]
    assert sci.mean() < gov.mean()
