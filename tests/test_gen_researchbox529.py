"""The researchbox529 recipe (objectivity illusion, Study 1 Reader wave) and its answer key.

The generator reads each recommendation from the Reader .docx, ties it to its two rating
columns through the .sav's own labels, and takes each person's first recommendation from the
display-order columns. These tests stop a hand edit drifting from it, and check the facts the
rows rest on:

- the recipe and coded file are what the generator writes;
- every recommendation's words are its reviewer's own answer (Reviewer .sav, Q14, matched on
  review_number), and the Reader .docx holds no picture but Qualtrics' icons;
- N: 215 rows, 207 assigned ten recommendations, 203 with an answer at position 1;
- the authors' answer key: the Reviewer file carries, for each of the 162 reviews, the mean
  persuasiveness and likeability its readers gave (reader_rated_persuasiveness and
  reader_rated_likability, "imported from reader file" by hand, two decimals). The
  generator's column-to-recommendation tie reproduces 159 of 162 pairs to the second decimal;
  the other three are asserted as the transcription slips they are. A tie shifted by one
  recommendation reproduces almost none;
- the BUILT rows equal the deposit, cell for cell, by an independent route (column order,
  not label text), and each row's condition ends with its reviewer's own words.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox529.py"
BUILT = REPO / "data" / "processed" / "researchbox529_reader.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox529", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox529"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.BOX.exists(), reason="researchbox529 deposit not fetched")


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("researchbox529_reader not built")
    df = pd.read_parquet(BUILT)
    return pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox529_*.yaml")) == [
        "researchbox529_reader"
    ]


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_recommendations_are_their_reviewers_own_words() -> None:
    gen.check_ties()
    gen.check_pictures()


@needs_raw
def test_the_tie_check_catches_a_swapped_recommendation() -> None:
    recs = gen.recommendations()
    swapped = dict(recs)
    swapped[1], swapped[2] = recs[2], recs[1]
    original = gen.recommendations
    gen.recommendations = lambda: swapped
    try:
        with pytest.raises(AssertionError):
            gen.check_ties()
    finally:
        gen.recommendations = original
    gen.check_ties()


@needs_raw
def test_n_and_arms() -> None:
    assert len(gen.reader()) == 215
    pos = gen.positions()
    assert int(pos.notna().any(axis=1).sum()) == 207
    coded = gen.prep()
    assert len(coded) == 203 and coded["pid"].is_unique
    assert coded["arm"].nunique() == 111
    arms = gen.arms()
    assert len(arms) == 110
    assert [a.numbers for a in arms if len(a.numbers) > 1] == [[82, 124]]


# --------------------------------------------------------------------------------------
# The authors' answer key: per-review reader means, imported by hand into the Reviewer file
# --------------------------------------------------------------------------------------

# (review, column, deposit mean to 3 places, what the authors typed)
SLIPS = {
    (47, "likeable"): (5.538, 5.53),  # truncated, not rounded
    (89, "persuasive"): (5.077, 5.98),
    (141, "likeable"): (3.385, 0.38),
}


def _authors() -> pd.DataFrame:
    rv, _ = pyreadstat.read_sav(str(gen.REVIEWER_SAV))
    rv = rv.dropna(subset=["review_number"])
    rv["k"] = rv["review_number"].astype(int)
    return rv.set_index("k")[["reader_rated_persuasiveness", "reader_rated_likability"]]


def _matches(cols: dict[int, tuple[str, str]]) -> tuple[int, dict[tuple[int, str], float]]:
    df, authors = gen.reader(), _authors()
    hits, misses = 0, {}
    for k, (p, q) in cols.items():
        for name, col, want in (
            ("persuasive", p, authors.at[k, "reader_rated_persuasiveness"]),
            ("likeable", q, authors.at[k, "reader_rated_likability"]),
        ):
            got = df[col].mean()
            if abs(got - want) <= 0.005 + 1e-9:
                hits += 1
            else:
                misses[(k, name)] = round(got, 3)
    return hits, misses


@needs_raw
def test_the_tie_reproduces_the_authors_per_review_means() -> None:
    hits, misses = _matches(gen.rating_columns())
    assert hits == 2 * 162 - 3
    assert misses == {key: got for key, (got, _) in SLIPS.items()}
    authors = _authors()
    for (k, name), (_, typed) in SLIPS.items():
        col = "reader_rated_persuasiveness" if name == "persuasive" else "reader_rated_likability"
        assert authors.at[k, col] == pytest.approx(typed)
    # R82 and R124 share their words; the export's column order tells them apart
    assert authors.loc[[82, 124], "reader_rated_persuasiveness"].tolist() == [3.31, 3.15]


@needs_raw
def test_a_shifted_tie_breaks_the_reproduction() -> None:
    cols = gen.rating_columns()
    shifted = {k: cols[k % 162 + 1] for k in cols}
    hits, _ = _matches(shifted)
    assert hits < 60  # chance agreement only (the means cluster between 4 and 5)


# --------------------------------------------------------------------------------------
# The built rows against the deposit, by an independent route
# --------------------------------------------------------------------------------------


@needs_raw
def test_built_rows_are_the_deposits_first_recommendation() -> None:
    df = built()
    assert len(df) == 406 and df.groupby("participant_id").size().eq(2).all()
    raw, _ = pyreadstat.read_sav(str(gen.READER_SAV))
    # Independent of the generator's label matching: the k-th pair of rating columns in
    # file order is R<k>, and the DO column naming R<k> holds its position.
    rcols = [c for c in raw.columns if re.fullmatch(r"R[16]_[12](\.\w+)?", c)]
    pair = {k: (rcols[2 * k - 2], rcols[2 * k - 1]) for k in range(1, 163)}
    rv, _ = pyreadstat.read_sav(str(gen.REVIEWER_SAV))
    words = {int(r.review_number): r.Q14 for r in rv.dropna(subset=["review_number"]).itertuples()}
    checked = 0
    for r in df.itertuples():
        i = int(r.participant_id.split("_")[-1]) - 1
        (k,) = [k for k in range(1, 163) if raw.at[i, f"productrecommendation_DO_R{k}"] == 1]
        assert f"R{k}" in r.recommendation.split("/")
        col = pair[k][r.task_num]
        assert r.response_num == raw.at[i, col]
        assert r.condition.endswith(gen.norm(words[k]))
        checked += 1
    assert checked == 406


def test_built_persona_is_age_and_gender() -> None:
    df = built()
    # Four people stopped after the block, before the demographics: no persona, kept.
    empty = df["persona_text"] == ""
    assert df.loc[empty, "participant_id"].nunique() == 4
    fields = df.loc[~empty, "persona_text"].str.split("\n").explode().str.split(":").str[0]
    assert set(fields) == {"Age", "Gender"}
