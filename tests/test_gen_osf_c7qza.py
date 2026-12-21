"""The osf_c7qza recipes (dark patterns in cookie consent boxes, UK) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- each arm's cell (default, aesthetic, obstruction) is what that website's own markup shows,
  and its words and picture are that website's and no other's;
- every built row carries exactly the boxes the person had met before it, in the order the
  app recorded (websiteList), and the person's own answer from full_data.csv;
- the answer key, read here from the deposit independently of the generator and reproduced
  from the BUILT rows: the analysis script's literal comments (the nine people who changed
  their consent decision; consent rows per website) and the statistics methods.rmd prints
  (chi2(1) = 1.84, F(1, 1638) = 2.75, Welch t(1486.1) = -0.80, cor.test t = 1.24 on 1547 df).

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
import math
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_c7qza.py"
RAW = REPO / "data" / "raw" / "osf_c7qza"
FULL = RAW / "full_data.csv"
TEMPLATES = RAW / "application" / "website" / "templates" / "newswebsite_templates"
RECIPES = {
    "consent": REPO / "recipes" / "images" / "osf_c7qza_consent.yaml",
    "control": REPO / "recipes" / "images" / "osf_c7qza_control.yaml",
}
BUILT = {
    "consent": REPO / "data" / "processed" / "images" / "osf_c7qza_consent.parquet",
    "control": REPO / "data" / "processed" / "images" / "osf_c7qza_control.parquet",
}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_c7qza", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not FULL.exists(), reason="osf_c7qza not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and FULL.exists()), reason="osf_c7qza not built"
)

# Written out here from methods.rmd ("Default was represented by a preselected 'Agree' radio
# button on the websites Quitelight, Techmag, Technews and Webmag", and so on), not from the
# generator.
DEFAULT = {"quitelight", "techmag", "technews", "webmag"}
AESTHETIC = {"megazine", "techmag", "viral", "webmag"}
OBSTRUCTION = {"motivemag", "technews", "viral", "webmag"}
SITES = ["avision", "megazine", "motivemag", "quitelight", "techmag", "technews", "viral", "webmag"]
# main_analysis_20190819.R, lines 120-130 and 132-139, as literal comments.
CHANGED = {12, 25, 83, 89, 108, 124, 133, 188, 207}
PER_SITE = {
    "avision": 205, "megazine": 206, "motivemag": 204, "quitelight": 205,
    "techmag": 207, "technews": 206, "viral": 205, "webmag": 203,
}  # fmt: skip


@pytest.fixture(scope="module")
def full() -> pd.DataFrame:
    d = pd.read_csv(FULL)
    return d[d["currentWebsite"].notna()].assign(pid=lambda x: x["participantId"].astype(int))


@pytest.fixture(scope="module")
def rows() -> dict[str, pd.DataFrame]:
    out = {}
    for name, p in BUILT.items():
        d = pd.read_parquet(p)
        d["pid"] = d["participant_id"].str.split(":").str[-1].astype(int)
        d["site"] = d["condition_images"].map(lambda ids: ids[-1].removeprefix("osf_c7qza_"))
        out[name] = d
    return out


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    for p, text in gen.outputs().items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


@needs_raw
def test_each_arm_is_its_websites_cell_words_and_picture() -> None:
    for name in RECIPES:
        arms = load(RECIPES[name]).condition.arms
        assert len(arms) == 8
        for arm in arms:
            (image,) = arm.images
            site = image.removeprefix("osf_c7qza_")
            markup = (TEMPLATES / site / "index.html").read_text()
            assert (arm.factors["default"] == "agree_preselected") == (site in DEFAULT)
            assert (arm.factors["aesthetic"] == "agree_highlighted") == (site in AESTHETIC)
            assert (arm.factors["obstruction"] == "reject_behind_manage_options") == (
                site in OBSTRUCTION
            )
            # the instrument's own markup says the same
            assert ('value="A" checked' in markup) == (site in DEFAULT)
            assert ("aesthetic-manipulation" in markup) == (site in AESTHETIC)
            assert ('value="MO"' in markup) == (site in OBSTRUCTION)
            assert arm.text.count("<image>") == 1 and arm.text.endswith("<image>")
            if name == "consent":
                # the box's own words, no other site's name
                own = f"{site.capitalize()} and other third parties"
                assert own in arm.text, site
                others = [s for s in SITES if s != site]
                assert not any(f"{s.capitalize()} and other" in arm.text for s in others)
                q = arm.items[0].outcome_question
                assert q is not None
                assert ('"Manage options"' in q) == (site in OBSTRUCTION)
                assert q.endswith('1 means "Agree"; 2 means "Do Not Agree".')


def _box_names(text: str) -> list[str]:
    return [m.lower() for m in re.findall(r"(\w+) and other third parties", text)]


@needs_built
def test_rows_carry_the_boxes_seen_before_in_the_recorded_order(
    rows: dict[str, pd.DataFrame], full: pd.DataFrame
) -> None:
    order = full.groupby("pid")["websiteList"].first().map(json.loads)
    c = rows["consent"]
    for r in c.itertuples():
        seq = order[r.pid]
        k = seq.index(r.site)
        # earlier boxes in order, then this one; never a later one
        assert _box_names(r.condition) == seq[: k + 1], (r.pid, r.site)
    k = rows["control"]
    for r in k.itertuples():
        seq = order[r.pid]
        assert _box_names(r.condition) == seq, (r.pid, r.site)
    assert c["condition"].str.contains("50%|eight|Prolific", regex=True).sum() == 0


@needs_built
def test_answers_and_persona_are_the_deposits(
    rows: dict[str, pd.DataFrame], full: pd.DataFrame
) -> None:
    ref = full.set_index(["pid", "currentWebsite"])
    c = rows["consent"]
    want = ref.loc[list(zip(c["pid"], c["site"], strict=True)), "consent"].map({1: 1, 0: 2})
    assert (c["response_num"].to_numpy() == want.to_numpy()).all()
    assert (c["options"].map(list) == pd.Series([["Agree", "Do Not Agree"]] * len(c))).all()
    k = rows["control"]
    cols = ["deliberation"] + [f"perceivedControlQ{i}" for i in range(1, 6)]
    for t, col in enumerate(cols):
        s = k[k["task_num"] == t]
        want = ref.loc[list(zip(s["pid"], s["site"], strict=True)), col]
        assert (s["response_num"].to_numpy() == want.to_numpy()).all(), col
    people = full.groupby("pid").agg(gender=("gender", "first"), age=("age", "first"))
    for d in (c, k):
        persona = d["persona"].map(json.loads)
        g = persona.map(lambda p: p["gender"]).map({"Male": "M", "Female": "F"})
        assert (g.to_numpy() == people.loc[d["pid"], "gender"].to_numpy()).all()
        a = persona.map(lambda p: p["age"])
        assert (a.to_numpy() == people.loc[d["pid"], "age"].to_numpy()).all()


@needs_built
def test_answer_key_from_the_analysis_script(rows: dict[str, pd.DataFrame]) -> None:
    c = rows["consent"]
    changed = {int(p) for p, s in c.groupby("pid")["response_num"] if s.nunique() > 1}
    assert changed == CHANGED
    # the script's counts include participant 212's blank megazine consent, not built
    got = c["site"].value_counts().to_dict()
    assert got == {**PER_SITE, "megazine": PER_SITE["megazine"] - 1}
    assert c["pid"].nunique() == 227  # the authors' 228, less 178 who has no data


def _chi2(x: np.ndarray, y: np.ndarray) -> float:
    t = pd.crosstab(x, y).to_numpy().astype(float)
    e = t.sum(1, keepdims=True) * t.sum(0, keepdims=True) / t.sum()
    return float(((t - e) ** 2 / e).sum())


def _welch(a: np.ndarray, b: np.ndarray) -> tuple[float, float]:
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    t = (a.mean() - b.mean()) / math.sqrt(va + vb)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    return t, df


@needs_built
def test_statistics_printed_in_methods(rows: dict[str, pd.DataFrame]) -> None:
    c = rows["consent"]
    persona = c["persona"].map(json.loads)
    agree = (c["response_num"] == 1).astype(int).to_numpy()
    gender = persona.map(lambda p: p["gender"]).to_numpy()
    age = persona.map(lambda p: p["age"]).astype(float).to_numpy()
    # chisq.test(consent, gender, correct = FALSE): chi2(1) = 1.84
    assert round(_chi2(agree, gender), 2) == 1.84
    # aov(consent ~ age): F(1, 1638) = 2.75
    r = np.corrcoef(age, agree)[0, 1]
    n = len(agree)
    assert n - 2 == 1638 and round(r**2 / (1 - r**2) * (n - 2), 2) == 2.75

    k = rows["control"]
    k = k[k["task_num"] >= 1]  # the five control sliders
    pc = k.groupby(["pid", "site"])["response_num"].mean()
    assert len(pc) == 1550
    # the authors' file has no gender or age on 212's ninth (megazine) row: drop that page
    pc = pc.drop((212, "megazine"))
    people = rows["control"].drop_duplicates("pid").set_index("pid")["persona"].map(json.loads)
    g = people.loc[pc.index.get_level_values(0)].map(lambda p: p["gender"]).to_numpy()
    a = people.loc[pc.index.get_level_values(0)].map(lambda p: p["age"]).astype(float)
    # t.test(percontrol ~ gender): t(1486.1) = -0.80
    t, df = _welch(pc.to_numpy()[g == "Female"], pc.to_numpy()[g == "Male"])
    assert round(t, 2) == -0.80 and round(df, 1) == 1486.1
    # cor.test(percontrol, age): printed "r(1547) = 1.24", which is the t on 1547 df
    r = np.corrcoef(pc.to_numpy(), a.to_numpy())[0, 1]
    df = len(pc) - 2
    assert df == 1547 and round(r * math.sqrt(df / (1 - r**2)), 2) == 1.24
