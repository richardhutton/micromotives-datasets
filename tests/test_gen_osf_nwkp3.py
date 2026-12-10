"""The osf_nwkp3 recipe (UK anti-vaccine protest story) and its checks.

- the recipe and the coded data file are what the generator writes;
- the five stories differ only where the design says, word-for-word from the appendix;
- every built row's arm and answer equal the deposit's own columns, read from the .dta
  independently of the coded file;
- the appendix's Tables A1.22 and A1.13 (UK) are reproduced from the BUILT rows to every
  printed decimal, and swapping the health and political arms breaks them. Coefficients
  cannot see the stories' words (ledger: EFXNLX); they check assignment, ties and answers.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_nwkp3.py"
RECIPE = REPO / "recipes" / "osf_nwkp3_protest_story.yaml"
BUILT = REPO / "data" / "processed" / "osf_nwkp3_protest_story.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_nwkp3", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(
    not (gen.DTA.exists() and gen.APPENDIX.exists() and shutil.which("pdftotext")),
    reason="osf_nwkp3 not fetched (or no pdftotext)",
)
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.DTA.exists()), reason="osf_nwkp3 not built"
)

# Appendix, UK models: (intercept, wave-1 composite, debunk health, debunk political,
# discredit health, discredit political), coefficients then standard errors.
TABLE_A1_22 = {  # complete UK sample, N = 1,276
    "severe": (
        (0.651, 0.744, -0.177, -0.074, -0.027, 0.001),
        (0.075, 0.021, 0.074, 0.074, 0.074, 0.074),
    ),
    "harm": (
        (0.876, 0.646, -0.239, -0.017, -0.006, -0.044),
        (0.084, 0.023, 0.082, 0.082, 0.082, 0.081),
    ),
}
TABLE_A1_13 = {  # elapsed_w2 > 3 and check2_issue == 1, N = 1,203
    "severe": (
        (0.602, 0.752, -0.186, -0.080, -0.025, 0.023),
        (0.074, 0.022, 0.073, 0.074, 0.073, 0.073),
    ),
    "harm": (
        (0.856, 0.646, -0.237, -0.031, -0.009, -0.053),
        (0.085, 0.024, 0.082, 0.083, 0.082, 0.082),
    ),
}
# The deposit's column for each question, by the item's own words in the BUILT outcome:
# written out here, not read from the generator, so a mis-tie there cannot hide.
COLUMN_OF_ITEM = {
    "get your child vaccinated against COVID-19?": "vax_child_w2",
    "each of the following? An adult female": "harm_female_w2",
    "each of the following? A child under the age of 12": "harm_child_w2",
    "each of the following? A pregnant woman": "harm_pregnant_w2",
    "health conditions? Infertility in women": "adverse_infertility_w2",
    "health conditions? Miscarriages in pregnant women": "adverse_miscarriage_w2",
    "health conditions? Heart damage in children": "adverse_child_heart_w2",
    "vaccine... They act in ways that benefit society": "protest_benefitsociety_w2",
    "vaccine... They raise important questions that deserve more attention": (
        "protest_raisequestions_w2"
    ),
    "vaccine... They influence the way people think about COVID-19 vaccines": (
        "protest_rinfluencepeople_w2"
    ),
    "vaccine... They are a threat to public health": "protest_threat_w2",
    "vaccine... They are a credible source of information about COVID-19 vaccines": (
        "protest_credible_w2"
    ),
    "advised by healthcare professionals?": "booster_annual_w2",
}
SEVERE = ["adverse_infertility", "adverse_miscarriage", "adverse_child_heart"]
HARM = ["harm_female", "harm_child", "harm_pregnant"]
TREATED = [("debunking", "health"), ("debunking", "political")]
TREATED += [("discrediting", "health"), ("discrediting", "political")]


@needs_raw
def test_recipe_and_data_file_are_what_the_generator_writes() -> None:
    wide = gen.derive()
    gen.check_persona_labels(wide)
    assert RECIPE.read_text() == gen.render()
    assert gen.same_csv(wide)


@needs_raw
def test_stories_differ_only_where_the_design_says() -> None:
    gen.check_structure()
    rec = load(RECIPE)
    texts = {a.condition_num: a.text for a in rec.condition.arms}
    assert len(texts) == 5 and len(set(texts.values())) == 5
    for t in texts.values():
        assert t.startswith("Protesters March in London\n\nBy Gemma Wallace\n\nLondon- Crowds")
        assert "Photo" not in t and "Condition" not in t and "Washington" not in t
        for ch in "’“”—…":
            assert ch not in t
    closing = "Similar protests have occurred in cities around the world"
    assert [n for n, t in texts.items() if closing not in t] == [4]
    assert [n for n, t in texts.items() if "They aren't safe\"" in t] == [1]
    assert "Theresa Robinson" not in texts[0] and "Damien Gordon" not in texts[0]
    for n, (response, source) in enumerate(TREATED, start=1):
        arm = next(a for a in rec.condition.arms if a.condition_num == n)
        assert arm.factors == {"response": response, "source": source}
        t = texts[n]
        assert ("GP Theresa" in t) == (source == "health")
        assert ("MP Theresa" in t) == (source == "political")
        assert ("St. Mary's Hospital" in t) == (source == "health")
        assert ("Cabinet Office" in t) == (source == "political")
        assert ("denounced the protesters" in t) == (response == "discrediting")
        assert ("zero evidence" in t) == (response == "debunking")


def test_outcomes_are_post_story_closed_questions_without_markup() -> None:
    rec = load(RECIPE)
    assert [o.var for o in rec.outcomes] == [c for c, _, _ in gen.OUTCOMES]
    for o in rec.outcomes:
        assert o.var and o.var.endswith("_w2") and "check" not in o.var
        assert "*" not in o.question and "_" not in o.question
    assert {o.scale.max for o in rec.outcomes} == {5, 6}


@needs_built
def test_every_built_row_matches_the_deposit() -> None:
    rows = pd.read_parquet(
        BUILT, columns=["participant_id", "condition_num", "task_num", "response_num"]
    )
    assert len(rows) == 1_276 * 13 and rows["participant_id"].nunique() == 1_276
    d = pd.read_stata(gen.DTA, convert_categoricals=False)
    d = d[d["US"] == 0].set_index("ID_unique")
    pid = rows["participant_id"].str.split(":").str[1].astype(float)
    group = {num: g for g, (_, num, _, _) in gen.ARMS.items()}
    assert (d.loc[pid, "experiment_group"].to_numpy() == rows["condition_num"].map(group)).all()
    cols = _column_of_task()
    want = [d.at[p, cols[t]] for p, t in zip(pid, rows["task_num"], strict=True)]
    assert (np.asarray(want, dtype=float) == rows["response_num"].to_numpy()).all()


def _column_of_task() -> dict[int, str]:
    rows = pd.read_parquet(BUILT, columns=["task_num", "outcome"]).drop_duplicates()
    out = {}
    for task, text in zip(rows["task_num"], rows["outcome"], strict=True):
        stem = text.split(" Only return")[0]
        hits = [c for item, c in COLUMN_OF_ITEM.items() if stem.endswith(item)]
        assert len(hits) == 1, (task, stem)
        out[int(task)] = hits[0]
    assert sorted(out.values()) == sorted(COLUMN_OF_ITEM.values())
    return out


def _ols(y: np.ndarray, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    x = np.column_stack([np.ones(len(x)), x])
    b, *_ = np.linalg.lstsq(x, y, rcond=None)
    r = y - x @ b
    se = np.sqrt(np.diag(r @ r / (len(y) - x.shape[1]) * np.linalg.inv(x.T @ x)))
    return b, se


def _people(swap_source: bool = False) -> pd.DataFrame:
    """One row per person from the BUILT rows; wave-1 values and filters from the deposit."""
    rows = pd.read_parquet(BUILT, columns=["participant_id", "factors", "task_num", "response_num"])
    tasks = _column_of_task()
    wide = rows.pivot(index="participant_id", columns="task_num", values="response_num")
    wide.columns = [tasks[t] for t in wide.columns]
    arm = rows.drop_duplicates("participant_id").set_index("participant_id")["factors"]
    flip = {"health": "political", "political": "health", "none": "none"}
    for response, source in TREATED:
        key = f"{response}_{source}"
        wide[key] = [
            float(
                f["response"] == response
                and (flip[f["source"]] if swap_source else f["source"]) == source
            )
            for f in arm.loc[wide.index]
        ]
    d = pd.read_stata(gen.DTA, convert_categoricals=False)
    d = d[d["US"] == 0].set_index("ID_unique")
    pid = wide.index.str.split(":").str[1].astype(float)
    for c in [*SEVERE, *HARM, "elapsed_w2", "check2_issue"]:
        wide[c] = d.loc[pid, c].to_numpy(dtype=float)
    return wide


def _models(people: pd.DataFrame) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    t = people[[f"{r}_{s}" for r, s in TREATED]].to_numpy()
    out = {}
    for name, items in (("severe", SEVERE), ("harm", HARM)):
        w1 = people[items].mean(axis=1).to_numpy()
        w2 = people[[i + "_w2" for i in items]].mean(axis=1).to_numpy()
        out[name] = _ols(w2, np.column_stack([w1, t]))
    return out


@needs_built
def test_reproduces_appendix_tables_a1_22_and_a1_13() -> None:
    people = _people()
    assert len(people) == 1_276
    for table, sub in (
        (TABLE_A1_22, people),
        (TABLE_A1_13, people[(people["elapsed_w2"] > 3) & (people["check2_issue"] == 1)]),
    ):
        got = _models(sub)
        for name, (coef, se) in table.items():
            b, s = got[name]
            assert np.allclose(np.round(b, 3), coef, atol=1e-9), (name, len(sub), b)
            assert np.allclose(np.round(s, 3), se, atol=1e-9), (name, len(sub), s)
    assert len(people[(people["elapsed_w2"] > 3) & (people["check2_issue"] == 1)]) == 1_203


@needs_built
def test_swapping_health_and_political_breaks_the_reference() -> None:
    b, _ = _models(_people(swap_source=True))["harm"]
    assert round(b[2], 3) != TABLE_A1_22["harm"][0][2]
