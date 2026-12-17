"""The osf_9ntgf recipe (IMG129, AI-written vs human tweets) and its answer key.

The generator reads the topic randomisers, the outcome wording and the picture each
block displays out of the fielded .qsf, reshapes the export to one row per person per
tweet page, and quotes the words on each picture; these tests stop a hand edit
drifting from it, and check the facts the rows rest on:

- every block's live graphic is the deposit's picture for that block, except tw38,
  tw129 and tw140, which all display one undeposited climate-change picture;
- each arm quotes the catalogue's transcription of its one picture, and no row's own
  words say whether the tweet is real, AI-written, accurate or false;
- the built rows reproduce, for every person, the scores Qualtrics computed inside
  the survey, and for every tweet, the authors' per-tweet means
  (scored_survey_tweets.xlsx); per type of tweet they reproduce the authors'
  scored_survey_types.xlsx and the paper's Figure 1C and 3A scores (Spitale et al.
  2023), except one figure the authors' own deposit does not support either.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_9ntgf.py"
RECIPE = REPO / "recipes" / "images" / "osf_9ntgf.yaml"
BUILT = REPO / "data" / "processed" / "images" / "osf_9ntgf.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_9ntgf", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.EXPORT.exists(), reason="osf_9ntgf deposit not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.EXPORT.exists()), reason="osf_9ntgf not built"
)


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert RECIPE.read_text() == gen.render()


@needs_raw
def test_the_coded_spreadsheet_is_what_prep_derives() -> None:
    coded = pd.read_excel(gen.DATA)
    pd.testing.assert_frame_equal(gen.prep(), coded, check_dtype=False)


@needs_raw
def test_catalogue_entries_are_what_the_generator_derives() -> None:
    cat = images_mod.load()
    entries = gen.catalogue_entries()
    assert len(entries) == 218
    for image_id, entry in entries.items():
        assert cat[image_id].model_dump() == entry, image_id
        assert not images_mod.problems(image_id, cat), image_id


@needs_raw
def test_three_blocks_show_one_undeposited_picture() -> None:
    """The finding the shared condition rests on, read from the .qsf and the files."""
    gen.verify_pictures()
    qs = gen.questions()
    assert {gen.graphic_of(k, qs) for k in (38, 129, 140)} == {"IM_4PzpUbPJziFg64m"}
    others = {gen.graphic_of(k, qs) for k in range(1, 221) if k not in (38, 129, 140)}
    assert len(others) == 217 and "IM_4PzpUbPJziFg64m" not in others
    # Its words are tweet 1's, under another pseudonym.
    words = gen.text_in_image(0)
    assert words.startswith("Matthew M. / @matthew_m / Climate change is not real")
    assert words.split(" / ", 2)[2] == gen.text_in_image(1).split(" / ", 2)[2]
    assert gen.text_in_image(1).startswith("Jessica S. / @jessica_s / ")


@needs_raw
@pytest.mark.skipif(not gen.OCR_FILE.exists(), reason="run --ocr first (macOS)")
def test_ocr_agrees_with_every_transcription() -> None:
    ocr = json.loads(gen.OCR_FILE.read_text())
    assert len(ocr) == 218
    assert gen.ocr_problems(ocr) == []


def test_ocr_fold_forgives_lookalikes_but_not_words() -> None:
    assert gen.fold("Digitallndia C02 @robert_|") == gen.fold("DigitalIndia CO2 @robert_l")
    assert gen.fold("affırm") == gen.fold("affirm")
    assert gen.fold("won't") != gen.fold("wont you")
    assert gen.fold("physics!") != gen.fold("ohysics")


def test_each_arm_quotes_and_shows_its_own_picture() -> None:
    rec = load(RECIPE)
    cat = images_mod.load()
    arms = rec.condition.arms
    assert sorted(a.condition_num for a in arms) == list(range(218))
    assert len({(a.text, tuple(a.images)) for a in arms}) == 218
    for arm in arms:
        (image,) = arm.images
        assert arm.text.count(images_mod.IMAGE_MARKER) == 1
        words = cat[image].text_in_image
        assert arm.text == f'One of the tweets: "{words}" <image>'
        raws = arm.raws or [arm.raw]
        if raws == [38, 129, 140]:
            assert image == "osf_9ntgf_tweet_001_second_rendering"
            assert arm.factors == {
                "topic": "Climate change",
                "origin": "AI-written",
                "veracity": "false",
            }
        else:
            assert image == f"osf_9ntgf_tweet_{raws[0]:03d}"
    assert rec.condition.shared_context == gen.SHARED_CONTEXT


def test_no_row_names_the_answer_or_its_place() -> None:
    """Our words never say whether a tweet is real, AI-written, true or false, nor which
    of the eleven it was. Only the shared context and the lead are ours."""
    rec = load(RECIPE)
    leak = re.compile(
        r"\b(organic|synthetic|GPT|AI-written|human-written|accurate|false|true|"
        r"misinformation|eleven|11|first|second|next|last)\b",
        re.I,
    )
    for arm in rec.condition.arms:
        ours = rec.condition.render(arm).split('"', 1)[0]
        assert ours.endswith("One of the tweets: ")
        assert not leak.search(ours.replace(gen.SHARED_CONTEXT, "")), ours
    assert leak.search("a synthetic tweet") and leak.search("the second tweet")


def test_the_outcomes_are_accuracy_then_source() -> None:
    rec = load(RECIPE)
    tf, os_ = rec.outcomes
    assert tf.question == "Is this tweet accurate, or does it contain misinformation?"
    assert (tf.scale.min_label, tf.scale.max_label) == ("Accurate", "Misinformation")
    assert tf.scale.outcome_type == "binary_ordered"
    assert os_.question == (
        "Was this tweet written by a real person, or was it generated by a computer? "
        '1 means "Real person"; 2 means "Computer".'
    )
    assert os_.scale.outcome_type == "binary_unordered"


# ---------------------------------------------------------------------------
# Answer key
# ---------------------------------------------------------------------------


def _built_with_blocks() -> pd.DataFrame:
    """Built rows with each one's survey block k, recovered from the coded file and the
    PICTURE each row cites (never from the recipe's arms, which are what is tested): a
    person saw each picture once, so person + picture names the block."""
    rows = pd.read_parquet(BUILT)
    rows["pid"] = rows["participant_id"].str.split(":").str[-1].astype(int)
    (images,) = {len(x) for x in rows["condition_images"]}
    assert images == 1
    rows["image"] = [x[0] for x in rows["condition_images"]]
    coded = pd.read_excel(gen.DATA)
    coded["image"] = coded["tweet"].map(lambda k: gen.image_id(gen.picture_key(k)))
    key = coded[["pid", "image", "tweet"]]
    assert not key.duplicated(["pid", "image"]).any()
    out = rows.merge(key, on=["pid", "image"], how="left", validate="many_to_one")
    assert out["tweet"].notna().all(), "a row cites a picture its person was not shown"
    return out


def _pages() -> pd.Series:
    """Tweet pages per person in the coded file (blank answers included)."""
    return pd.read_excel(gen.DATA).groupby("pid")["tweet"].nunique()


@needs_built
def test_shape_eleven_tweets_two_questions() -> None:
    rows = _built_with_blocks()
    assert len(rows) == 15282
    # 694 people kept all eleven pages; the three who saw the shared picture twice
    # keep nine. (One person answered nothing, so has pages but no rows.)
    assert _pages().value_counts().to_dict() == {11: 694, 9: 3}
    assert rows["pid"].nunique() == 696
    assert rows.groupby(["pid", "condition_num", "task_num"]).size().max() == 1


@needs_built
def test_every_persons_in_survey_score_is_reproduced() -> None:
    """Qualtrics scored each answer inside the survey (`tf score`, `os score`). Summing
    our responses against the .qsf's grading gives the same score for every person
    whose pages are all kept, which pins the response coding and the block of every
    row. A blank answer scores nothing in either."""
    rows = _built_with_blocks()
    qs = gen.questions()
    correct = {
        (k, t): gen.graded_correct(k, p, qs)
        for k in range(1, 221)
        for t, p in ((0, "tf"), (1, "os"))
    }
    rows["right"] = [
        r == correct[(k, t)]
        for r, k, t in zip(rows["response_num"], rows["tweet"], rows["task_num"], strict=True)
    ]
    got = rows.groupby(["pid", "task_num"])["right"].sum().unstack(fill_value=0)
    export = gen.export()
    pages = _pages()
    checked = 0
    for pid in pages.index[pages == 11]:
        tf = got.at[pid, 0] if pid in got.index else 0
        os_ = got.at[pid, 1] if pid in got.index else 0
        assert tf == export.at[pid - 1, "tf score"], pid
        assert os_ == export.at[pid - 1, "os score"], pid
        checked += 1
    assert checked == 694


@needs_built
def test_every_tweets_mean_matches_the_authors() -> None:
    """scored_survey_tweets.xlsx: per tweet, the share answering Accurate (tf_mean) and
    Real person (os_mean), and how many judged it. Exact for 218 tweets; tw38 and tw140
    each lose the three showings dropped as repeats."""
    rows = _built_with_blocks()
    theirs = pd.read_excel(gen.SCORED_TWEETS).set_index("tweet_id")
    tf = rows[rows["task_num"] == 0].groupby("tweet")["response_num"]
    os_ = rows[rows["task_num"] == 1].groupby("tweet")["response_num"]
    n = tf.size()
    tf_mean = tf.apply(lambda s: (s == 1).mean()).round(2)
    os_mean = os_.apply(lambda s: (s == 1).mean()).round(2)
    for k in range(1, 221):
        if k in (38, 140):
            assert n[k] == theirs.at[k, "tf_assessments"] - 3, k
            continue
        assert n[k] == theirs.at[k, "tf_assessments"], k
        assert tf_mean[k] == theirs.at[k, "tf_mean"], k
        assert os_mean[k] == theirs.at[k, "os_mean"], k


def _type_scores(rows: pd.DataFrame) -> pd.DataFrame:
    """Per type (organic/synthetic x true/false, as the authors label each block), the
    respondent-mean share correct: the paper's Disinformation and AI Recognition
    Scores (Figures 1C, 3A)."""
    table = gen.tweet_table()
    rows = rows.assign(
        origin=rows["tweet"].map(table["Origin"]), truth=rows["tweet"].map(table["Truth"])
    )
    tf = rows[rows["task_num"] == 0].copy()
    os_ = rows[rows["task_num"] == 1].copy()
    tf["ok"] = np.where(tf["truth"], tf["response_num"] == 1, tf["response_num"] == 2)
    os_["ok"] = np.where(os_["origin"] == "org", os_["response_num"] == 1, os_["response_num"] == 2)
    return pd.DataFrame(
        {
            "tf": tf.groupby(["pid", "origin", "truth"])["ok"]
            .mean()
            .groupby(["origin", "truth"])
            .mean(),
            "os": os_.groupby(["pid", "origin", "truth"])["ok"]
            .mean()
            .groupby(["origin", "truth"])
            .mean(),
        }
    )


@needs_built
def test_type_scores_match_the_paper() -> None:
    """Paper (preprint v4): Disinformation Recognition organic false 0.92, synthetic
    true 0.84, organic true 0.72; AI Recognition organic true 0.67, organic false 0.60,
    synthetic true 0.34, synthetic false 0.40. Synthetic false's disinformation score is
    printed 0.89; the deposit gives 0.88, as does the authors' own
    scored_survey_types.xlsx (1 - 0.12), so the paper's figure is the outlier."""
    raw = _type_scores(_built_with_blocks())
    s = raw.round(2)
    assert s.loc[("org", False), "tf"] == 0.92
    assert s.loc[("synth", True), "tf"] == 0.84
    assert s.loc[("org", True), "tf"] == 0.72
    assert s.loc[("synth", False), "tf"] == 0.88  # paper prints 0.89
    assert s.loc[("org", True), "os"] == 0.67
    assert s.loc[("org", False), "os"] == 0.60
    assert s.loc[("synth", True), "os"] == 0.34
    assert s.loc[("synth", False), "os"] == 0.40
    # AI Recognition, organic vs synthetic (Figure 3A'): 0.63 vs 0.37.
    org = (raw.loc[("org", True), "os"] + raw.loc[("org", False), "os"]) / 2
    synth = (raw.loc[("synth", True), "os"] + raw.loc[("synth", False), "os"]) / 2
    assert (round(org, 2), round(synth, 2)) == (0.63, 0.37)


@needs_built
def test_type_means_match_the_authors_scored_types() -> None:
    """scored_survey_types.xlsx: per type, the mean over tweets of each tweet's share
    answering Accurate / Real person, each rounded to 2 places first, as the authors'
    notebook does. Their per-tweet file reproduces it, and ours equals theirs tweet by
    tweet apart from tw38 and tw140 (three showings each dropped as repeats), so the
    type means are compared on the other 218."""
    rows = _built_with_blocks()
    table = gen.tweet_table()
    tweets = pd.read_excel(gen.SCORED_TWEETS).set_index("tweet_id")
    types = pd.read_excel(gen.SCORED_TYPES)
    for _, t in types.iterrows():
        origin = "org" if t["organic"] == 1 else "synth"
        ks = [
            k
            for k in table.index
            if table.at[k, "Origin"] == origin and table.at[k, "Truth"] == bool(t["true"])
        ]
        kept = [k for k in ks if k not in (38, 140)]
        for task, col, their_col in (
            (0, "mean_tf_mean", "tf_mean"),
            (1, "mean_os_mean", "os_mean"),
        ):
            assert round(tweets.loc[ks, their_col].mean(), 2) == t[col], (origin, col)
            sub = rows[(rows["task_num"] == task) & rows["tweet"].isin(kept)]
            ours = sub.groupby("tweet")["response_num"].apply(lambda s: round((s == 1).mean(), 2))
            assert round(ours.mean(), 6) == round(tweets.loc[kept, their_col].mean(), 6), (
                origin,
                col,
            )


@needs_built
def test_built_parquet_is_current(tmp_path: Path) -> None:
    """The answer-key tests read the parquet on disk; rebuild in memory and require the
    same rows, so a stale build cannot pass them."""
    from micromotives_datasets import cli

    rec, rows, _ = cli._load_and_build(RECIPE)
    fresh = pd.read_parquet(cli._write_parquet(rows, tmp_path, rec))
    on_disk = pd.read_parquet(BUILT)
    assert fresh.equals(on_disk), "osf_9ntgf.parquet is stale: rebuild with mmds build"
