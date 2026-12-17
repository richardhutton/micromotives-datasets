"""The osf_ytf89 image recipes (climate intervention tournament, UK samples) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- each arm says what its intervention says, in its own instrument's wording;
- the arms not built are exactly those with a picture neither the web nor the Wayback Machine
  still holds;
- every built answer equals the authors' cleaned file, read here independently of the
  generator, and every person sits in the arm the file's own `condName` names;
- the per-person fills (the pluralistic-ignorance estimate, the ticked impacts, the sharing
  hashtag's condition number) print the person's own values;
- the answer key: the paper reports effects pooled over 63 countries, so the reference is the
  authors' own outcome definitions (datapaper_figures_code.R: CCBelief_i and Policy_i as row
  means with na.rm, WEPTcc as the sum of the eight confirms, Share as recoded) applied to their
  cleaned file and reproduced per UK team and condition from the BUILT rows.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_ytf89.py"
VERSIONS = ("uk1", "uk2", "uk3")
RECIPES = {v: REPO / "recipes" / "images" / f"osf_ytf89_{v}.yaml" for v in VERSIONS}
BUILT = {v: REPO / "data" / "processed" / "images" / f"osf_ytf89_{v}.parquet" for v in VERSIONS}
RAW = REPO / "data" / "raw" / "osf_ytf89"
CLEAN = RAW / "ClimateManylabs_Data" / "cleaned" / "data_countries.csv"
FETCH_LOG = REPO / "data" / "raw" / "osf_ytf89" / "images" / "fetch_log.json"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_ytf89", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not CLEAN.exists(), reason="osf_ytf89 not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and CLEAN.exists()), reason="osf_ytf89 not built"
)

# Written out here, not read from the generator.
TEAMS = {"uk1": {"uk_1", "uk_3"}, "uk2": {"uk_2"}, "uk3": {"uk_4"}}
INTERVENTION_OF_CONDNAME = {
    "Control": "control",
    "Identity-Social-Norms-Intervention": "work_together_norm",
    "SciConsens": "scientific_consensus",
    "SystemJust": "system_justification",
    "PsychDistance": "psychological_distance",
    "PluralIgnorance": "pluralistic_ignorance",
    "DynamicNorm": "dynamic_social_norms",
    "FutureSelfCont": "future_self_continuity",
    "BindingMoral": "binding_moral_foundations",
}
NOT_BUILT = {"uk1": {3, 5, 9}, "uk2": {3, 5, 7, 9}, "uk3": {3, 5, 7, 9}}
PEOPLE = {"uk1": 397, "uk2": 641, "uk3": 335}
# A phrase each arm must carry, read off the .qsf by eye.
PHRASE = {
    "control": "Stop thief!",
    "work_together_norm": "Imagine you are seeing this flyer in your neighborhood.",
    "scientific_consensus": "99% of expert climate scientists agree",
    "system_justification": "It is patriotic to conserve the country’s natural resources.",
    "psychological_distance": "Cyclone Arwen",
    "pluralistic_ignorance": "In truth, the People's Climate Vote found that 81% of",
    "dynamic_social_norms": "more and more people are concerned about climate change",
    "future_self_continuity": "Now please write yourself a “letter from the future”.",
    "binding_moral_foundations": "The time to act is now.",
}
SHARE_CODE = {1: 1, 2: 2, 0: 3}  # authors' recode -> the screen's order


@pytest.fixture(scope="module")
def clean() -> pd.DataFrame:
    df = pd.read_csv(CLEAN, low_memory=False, encoding="latin-1")
    uk = df[df["teams"].astype(str).str.startswith("uk_")].copy()
    for c in uk.columns:
        if c.startswith(("Belief.in.CC_", "CC_policy_", "WEPT")) and "nums" not in c:
            uk[c] = pd.to_numeric(uk[c], errors="coerce")
    for c in ("cond", "Share", "plurIg_Estimate_1", "Age", "Gender"):
        uk[c] = pd.to_numeric(uk[c])
    return uk.set_index("ResponseId")


@pytest.fixture(scope="module")
def rows() -> dict[str, pd.DataFrame]:
    out = {}
    for v, p in BUILT.items():
        d = pd.read_parquet(p)
        d["rid"] = d["participant_id"].str.split(":").str[-1]
        d["intervention"] = d["factors"].map(lambda f: f["intervention"])
        out[v] = d
    return out


def _wide(d: pd.DataFrame) -> pd.DataFrame:
    return d.pivot(index="rid", columns="task_num", values="response_num")


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    files = gen.outputs()
    for p, text in files.items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


def test_each_arm_says_its_intervention() -> None:
    for v in VERSIONS:
        r = load(RECIPES[v])
        for arm in r.condition.arms:
            name = arm.factors["intervention"]
            assert PHRASE[name] in arm.text, (v, name)
            others = [k for k in PHRASE if k != name and k != "pluralistic_ignorance"]
            assert not any(PHRASE[k] in arm.text for k in others), (v, name)
            assert arm.text.count("<image>") == len(arm.images)
            assert "advance the page" not in arm.text
    uk1, uk3 = load(RECIPES["uk1"]), load(RECIPES["uk3"])
    moral = {a.factors["intervention"]: a.text for a in uk3.condition.arms}
    assert "We are UK residents." in moral["binding_moral_foundations"]
    assert "Midwest" not in "".join(a.text for a in uk1.condition.arms)


@pytest.mark.skipif(not FETCH_LOG.exists(), reason="pictures not fetched")
def test_unbuilt_arms_are_those_with_a_lost_picture() -> None:
    log = json.loads(FETCH_LOG.read_text())
    for v in VERSIONS:
        for cond in range(1, 13):
            dead = [u for u in gen.arm_image_urls(v, cond) if not log[u]["used"]]
            assert bool(dead) == (cond in NOT_BUILT[v]), (v, cond, dead)
        built = {a.raw for a in load(RECIPES[v]).condition.arms}
        assert built == set(range(1, 13)) - NOT_BUILT[v]


@needs_built
def test_people_and_arms_follow_the_cleaned_file(
    rows: dict[str, pd.DataFrame], clean: pd.DataFrame
) -> None:
    for v, d in rows.items():
        people = d.drop_duplicates("rid").set_index("rid")
        assert len(people) == PEOPLE[v]
        src = clean.loc[people.index]
        assert set(src["teams"]) == TEAMS[v]
        assert (src["condName"].map(INTERVENTION_OF_CONDNAME) == people["intervention"]).all()
        everyone = clean[clean["teams"].isin(TEAMS[v]) & ~clean["cond"].isin(NOT_BUILT[v])]
        assert set(everyone.index) == set(people.index)


@needs_built
def test_every_answer_is_the_cleaned_file(
    rows: dict[str, pd.DataFrame], clean: pd.DataFrame
) -> None:
    items = [f"Belief.in.CC_{k}" for k in (1, 2, 4, 5)]
    items += [f"CC_policy_{k}" for k in (1, 2, 3, 5, 6, 7, 8, 9, 10)]
    for d in rows.values():
        w = _wide(d)
        src = clean.loc[w.index]
        for t, col in enumerate(items):
            a, b = w[t], src[col]
            assert ((a == b) | (a.isna() & b.isna())).all(), col
        a, b = w[13], src["Share"].map(SHARE_CODE)
        assert ((a == b) | (a.isna() & b.isna())).all(), "Share"
        confirms = src[[f"WEPT{i}confirm" for i in range(1, 9)]]
        assert (w[14] == confirms.sum(axis=1, skipna=True)).all()


@needs_built
def test_fills_print_the_persons_own_values(
    rows: dict[str, pd.DataFrame], clean: pd.DataFrame
) -> None:
    for d in rows.values():
        first = d[d["task_num"] == 0].set_index("rid")
        src = clean.loc[first.index]
        pi = first["intervention"] == "pluralistic_ignorance"
        for rid, text in first.loc[pi, "condition"].items():
            est = int(src.loc[rid, "plurIg_Estimate_1"])
            assert f"You estimated {est}% of " in text, rid
        share = d[d["task_num"] == 13].set_index("rid")
        cond = clean.loc[share.index, "cond"].astype(int)
        for rid, q in share["outcome"].items():
            assert f"#ManyLabsClimate{cond[rid]} source:" in q, rid
    d = rows["uk1"]
    dist = d[(d["task_num"] == 0) & (d["intervention"] == "psychological_distance")]
    qsf = json.loads((RAW / "ClimateManylabs_QSF" / "uk_1.qsf").read_text())
    geo = next(
        e["Payload"]
        for e in qsf["SurveyElements"]
        if e["Element"] == "SQ" and e["Payload"].get("DataExportTag") == "Q8: Geo"
    )
    label = {int(k): v["Display"].strip() for k, v in geo["Choices"].items()}
    assert len(dist) == 39  # uk_1 15 + uk_3 24, written out; and against the file:
    assert len(dist) == int((clean["teams"].isin(TEAMS["uk1"]) & (clean["cond"] == 7)).sum())
    for rid, text in dist.set_index("rid")["condition"].items():
        ticked = sorted(int(x) for x in str(clean.loc[rid, "Q8..Geo"]).split(","))
        line = text.split("where you live:\n", 1)[1].split("\n", 1)[0]
        assert line == ", ".join(label[c] for c in ticked), rid


@needs_built
def test_answer_key_authors_definitions_by_team_and_condition(
    rows: dict[str, pd.DataFrame], clean: pd.DataFrame
) -> None:
    """CCBelief_i, Policy_i, WEPTcc and the share of 'willing' answers, per UK team and
    condition, from the built rows against the authors' definitions on their cleaned file."""
    belief = [f"Belief.in.CC_{k}" for k in (1, 2, 4, 5)]
    policy = [f"CC_policy_{k}" for k in (1, 2, 3, 5, 6, 7, 8, 9, 10)]
    ref = clean.assign(
        CCBelief_i=clean[belief].mean(axis=1, skipna=True),
        Policy_i=clean[policy].mean(axis=1, skipna=True),
        WEPTcc=clean[[f"WEPT{i}confirm" for i in range(1, 9)]].sum(axis=1, skipna=True),
        willing=(clean["Share"] == 1).astype(float).where(clean["Share"].notna()),
    )
    checked = 0
    for d in rows.values():
        w = _wide(d)
        built = pd.DataFrame(
            {
                "CCBelief_i": w[[0, 1, 2, 3]].mean(axis=1, skipna=True),
                "Policy_i": w[list(range(4, 13))].mean(axis=1, skipna=True),
                "WEPTcc": w[14],
                "willing": (w[13] == 1).astype(float).where(w[13].notna()),
            }
        )
        built["teams"] = clean.loc[built.index, "teams"]
        built["cond"] = clean.loc[built.index, "cond"]
        mine = built.groupby(["teams", "cond"]).mean()
        mine_cols = list(mine.columns)
        theirs = ref[ref.index.isin(built.index)].groupby(["teams", "cond"])[mine_cols].mean()
        assert mine.index.equals(theirs.index)
        assert ((mine - theirs).abs() < 1e-9).all().all()
        checked += len(mine)
    assert checked == 9 * 2 + 8 + 8  # uk_1 and uk_3 x 9 arms, uk_2 x 8, uk_4 x 8
    # A spot value written out by hand: uk_2 control mean WEPTcc, from the cleaned file.
    uk2 = ref[(ref["teams"] == "uk_2") & (ref["cond"] == 1)]
    w = _wide(rows["uk2"])
    ctrl = w.loc[uk2.index]
    assert ctrl[14].mean() == pytest.approx(uk2["WEPTcc"].mean(), abs=1e-12)


def test_catalogued_files_are_intact() -> None:
    catalog = images_mod.load()
    for v in VERSIONS:
        for arm in load(RECIPES[v]).condition.arms:
            for iid in arm.images:
                assert iid in catalog, iid
                if (REPO / "data" / catalog[iid].file).exists():
                    assert images_mod.problems(iid, catalog) == []
