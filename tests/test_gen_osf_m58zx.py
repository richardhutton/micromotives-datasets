"""The osf_m58zx recipes (climate-disinformation inoculation, UK sample) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- each inoculation arm says what its strategy says, and no other strategy's words;
- every image row carries exactly the tweets the person had seen before it, in the order the
  survey recorded, and its own tweet's picture;
- the answer key: the authors' preprocessed file (Data/Preprocessed/Showdown.csv, Country UK),
  read here independently of the generator, is reproduced from the BUILT rows: per person the
  Threat mean, the CCB mean (CCB_real_2 and _3 reversed), MIST_score, each tweet's affect answer
  and its Trial position, and the demographics; per condition the means of those scores and
  each inoculation's difference from the disinformation control.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_m58zx.py"
RAW = REPO / "data" / "raw" / "osf_m58zx"
UK_RAW = RAW / "Data" / "RAW" / "Showdown_UK_RAW.csv"
PRE = RAW / "Data" / "Preprocessed" / "Showdown.csv"
RECIPES = {
    "threat": REPO / "recipes" / "osf_m58zx_threat.yaml",
    "posttest": REPO / "recipes" / "osf_m58zx_posttest.yaml",
    "tweets": REPO / "recipes" / "images" / "osf_m58zx_tweets.yaml",
}
BUILT = {
    "threat": REPO / "data" / "processed" / "osf_m58zx_threat.parquet",
    "posttest": REPO / "data" / "processed" / "osf_m58zx_posttest.parquet",
    "tweets": REPO / "data" / "processed" / "images" / "osf_m58zx_tweets.parquet",
}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_m58zx", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not PRE.exists(), reason="osf_m58zx not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and PRE.exists()), reason="osf_m58zx not built"
)

# Written out here, read off the .qsf by eye: a phrase only that strategy's pages carry.
PHRASE = {
    "scientific_consensus": "ranges from 97% to 99%",
    "trust_in_scientists": "the most authoritative scientific body in the world",
    "transparent_communication": "there is some uncertainty about if and how",
    "moralization": "we have a moral responsibility to protect our homeland",
    "accuracy_nudge": "think about this accuracy question",
    "positive_emotions": "eating delicious and healthy meals",
}
CONDITION_OF = {
    "scientific_consensus": 1,
    "trust_in_scientists": 2,
    "transparent_communication": 3,
    "moralization": 4,
    "accuracy_nudge": 5,
    "positive_emotions": 6,
}
LEAD = "You were then shown these tweets, one per page"


@pytest.fixture(scope="module")
def ref() -> pd.DataFrame:
    """The authors' preprocessed UK rows, indexed by the survey's ResponseId."""
    pre = pd.read_csv(PRE, low_memory=False)
    uk = pre[pre["Country"] == "UK"].set_index("ui").copy()
    ids = pd.read_csv(UK_RAW, low_memory=False, usecols=["ui", "ResponseId"]).dropna()
    rid = ids.drop_duplicates("ui").set_index("ui")["ResponseId"]
    uk["rid"] = rid.reindex(uk.index).values
    assert uk["rid"].notna().all() and len(uk) == 568
    return uk.set_index("rid")


@pytest.fixture(scope="module")
def rows() -> dict[str, pd.DataFrame]:
    out = {}
    for name, p in BUILT.items():
        d = pd.read_parquet(p)
        d["rid"] = d["participant_id"].str.split(":").str[-1]
        out[name] = d
    return out


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    for p, text in gen.outputs().items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


def test_each_inoculation_arm_says_its_strategy() -> None:
    for name in ("threat", "posttest", "tweets"):
        for arm in load(RECIPES[name]).condition.arms:
            level = next(iter(arm.factors.values()))
            own = PHRASE.get(level)
            if own is not None:
                assert own in arm.text, (name, level)
            others = [p for k, p in PHRASE.items() if k != level]
            assert not any(p in arm.text for p in others), (name, level)
            assert "advance" not in arm.text and "arrow" not in arm.text
            assert arm.text.count("<image>") == len(arm.images)
    # the control arms: nothing (threat, and -1 in posttest), or the control instructions page
    threat = {a.factors["inoculation"]: a for a in load(RECIPES["threat"]).condition.arms}
    assert threat["none"].raws == [-1, 0]
    assert threat["none"].text == "No stimulus was shown; the question was asked of everyone."
    post = {a.raw: a for a in load(RECIPES["posttest"]).condition.arms}
    assert post[-1].text == "No stimulus was shown; the question was asked of everyone."
    assert post[0].text.startswith("You will now receive some information")
    assert "{{tweets_shown}}" in post[0].text and "{{tweets_shown}}" not in post[-1].text


@needs_built
def test_people_sit_in_the_authors_conditions(
    rows: dict[str, pd.DataFrame], ref: pd.DataFrame
) -> None:
    post = rows["posttest"].drop_duplicates("rid").set_index("rid")
    assert set(post.index) == set(ref.index)
    arm = post["factors"].map(lambda f: f["arm"])
    want = ref["Condition"].reindex(arm.index)
    named = {"pure_control": -1, "disinformation_control": 0, **CONDITION_OF}
    assert (arm.map(named) == want).all()
    # the authors' demographics (their Gender recode 999 -> 3)
    persona = post["persona"].map(json.loads)
    gender = persona.map(lambda p: p["gender"]).map(
        {"Male": 0, "Female": 1, "Non-binary / third gender": 2, None: 3}
    )
    assert (gender == ref["Gender"].reindex(gender.index)).all()
    age = persona.map(lambda p: p["age"])
    assert (age == ref["Age"].reindex(age.index)).all()
    ideo = persona.map(lambda p: int(p["ideology"].split(" out of ")[0]))
    assert (ideo == ref["Pol_ideo"].reindex(ideo.index)).all()
    blank_edu = persona.map(lambda p: p["education"] is None)
    assert (blank_edu == (ref["Education"].reindex(blank_edu.index) == 999)).all()


def _scores(post: pd.DataFrame, threat: pd.DataFrame) -> pd.DataFrame:
    w = post.pivot(index="rid", columns="task_num", values="response_num")
    ccb = w[list(range(9))].copy()
    ccb[1], ccb[2] = 6 - ccb[1], 6 - ccb[2]  # CCB_real_2 and _3 reversed, as the authors
    truth = w[list(range(10, 30))]
    correct = sum((truth[10 + i] == 1) for i in range(10)) + sum(
        (truth[20 + i] == 2) for i in range(10)
    )
    t = threat.pivot(index="rid", columns="task_num", values="response_num")
    return pd.DataFrame({"CCB": ccb.mean(axis=1), "MIST_score": correct, "Threat": t.mean(axis=1)})


@needs_built
def test_answer_key_scores_per_person_and_condition(
    rows: dict[str, pd.DataFrame], ref: pd.DataFrame
) -> None:
    ours = _scores(rows["posttest"], rows["threat"])
    theirs = ref.loc[ours.index, ["CCB", "MIST_score", "Threat"]]
    for c in ours:
        assert (ours[c] - theirs[c]).abs().max() < 1e-9, c
    ours["Condition"] = ref.loc[ours.index, "Condition"]
    a = ours.groupby("Condition").mean()
    b = ref.groupby("Condition")[["CCB", "MIST_score", "Threat"]].mean()
    assert ((a - b[a.columns]).abs() < 1e-9).all().all()
    # each inoculation's difference from the disinformation control, and the tweets' own
    for c in ("CCB", "MIST_score"):
        for k in range(-1, 7):
            assert abs((a.loc[k, c] - a.loc[0, c]) - (b.loc[k, c] - b.loc[0, c])) < 1e-9


def _tweet_column(level: str) -> tuple[str, str]:
    kind, k = level.split("_")
    return (
        (f"Sci_{k}_Affect_1", f"Trial_{k}")
        if kind == "science"
        else (f"Act_{k}_Affect_1", f"Trial_{10 + int(k)}")
    )


@needs_built
def test_every_tweet_row_answers_and_carries_its_history(
    rows: dict[str, pd.DataFrame], ref: pd.DataFrame
) -> None:
    d = rows["tweets"]
    assert len(d) == 500 * 20
    assert set(d["rid"]) == set(ref.index[ref["Condition"] >= 0])
    d["tweet"] = d["factors"].map(lambda f: f["tweet"])
    d["earlier"] = d["condition"].map(
        lambda s: 0 if LEAD not in s else s.split(LEAD, 1)[1].split("\n\n")[0].count('\n"')
    )
    for level, g in d.groupby("tweet"):
        aff, trial = _tweet_column(str(level))
        assert (g["response_num"].values == ref.loc[g["rid"], aff].values).all(), level
        assert (g["earlier"].values + 1 == ref.loc[g["rid"], trial].values).all(), level
        assert all(ids == [f"osf_m58zx_{level}"] for ids in g["condition_images"])
    # the earlier tweets are the ones placed before it, in the recorded order
    body = {f"{t[4]}_{t[5]}": gen.quoted(c) for c, t in gen.TWEETS.items()}
    one = d[d["rid"] == d["rid"].iloc[0]].sort_values("earlier")
    seen: list[str] = []
    for _, r in one.iterrows():
        listed = r["condition"].split(LEAD, 1)[1].split("\n\n")[0] if seen else ""
        assert listed.count('\n"') == len(seen)
        for q in seen:
            assert q in listed
        assert r["condition"].endswith(body[r["tweet"]] + "\n<image>")
        seen.append(body[r["tweet"]])


@needs_built
def test_answer_key_affect_per_condition(rows: dict[str, pd.DataFrame], ref: pd.DataFrame) -> None:
    d = rows["tweets"].copy()
    d["earlier"] = d["condition"].map(
        lambda s: 0 if LEAD not in s else s.split(LEAD, 1)[1].split("\n\n")[0].count('\n"')
    )
    d["Condition"] = ref.loc[d["rid"], "Condition"].values
    final = d[d["earlier"] == 19].groupby("Condition")["response_num"].mean()
    overall = d.groupby("Condition")["response_num"].mean()
    short = ref[ref["Condition"] >= 0]
    cols = [f"Sci_{k}_Affect_1" for k in range(1, 11)] + [f"Act_{k}_Affect_1" for k in range(1, 11)]
    trials = [f"Trial_{k}" for k in range(1, 21)]
    last = (
        short.apply(lambda r: r[cols].values[list(r[trials].values).index(20)], axis=1)
        .groupby(short["Condition"])
        .mean()
    )
    mean_all = short[cols].mean(axis=1).groupby(short["Condition"]).mean()
    assert ((final - last).abs() < 1e-9).all()
    assert ((overall - mean_all).abs() < 1e-9).all()
    for k in range(1, 7):
        assert abs((final[k] - final[0]) - (last[k] - last[0])) < 1e-9
