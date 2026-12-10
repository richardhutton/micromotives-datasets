"""The researchbox1749 recipe (number format, Study 2a) and its answer key.

The generator reads the eleven question screens from the Qualtrics printout (2a.pdf) and the
answers from Study 2a.sav. These tests stop a hand edit drifting from it, and check the facts
the rows rest on:

- the recipe and coded file are what the generator writes;
- the printout and the .sav agree on every number's two formats (0 = digit, 1 = word) and on
  the question wording, except the one known difference (item 5's "two formats"), and the
  printout embeds no picture;
- the authors' answer key: the .sav's own count_digits ("sum of trials in which digits (0's)
  selected"), reproduced person by person from the BUILT rows, and the per-number shares;
- every built row's condition shows its own number's two formats, in the printout's order.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox1749.py"
BUILT = REPO / "data" / "processed" / "researchbox1749_study2a.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox1749", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox1749"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.BOX.exists(), reason="researchbox1749 deposit not fetched")


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("researchbox1749_study2a not built")
    df = pd.read_parquet(BUILT)
    return pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox1749_*.yaml")) == [
        "researchbox1749_study2a"
    ]


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_printout_and_sav_agree() -> None:
    gen.check_no_pictures()
    gen.check_labels()
    shown = gen.screens()
    assert [s.number for s in shown] == gen.NUMBERS
    assert [s.shown for s in shown][:5] == [
        ("2", "Two"),
        ("4", "Four"),
        ("5", "Five"),
        ("8", "Eight"),
        ("Ten", "10"),
    ]
    assert shown[-2].shown == ("Thirty-one", "31")
    assert shown[-1].shown == ("47", "Forty-seven")


@needs_raw
def test_the_label_check_catches_a_swapped_format() -> None:
    real = gen.screens
    swapped = real()
    s = swapped[3]
    swapped[3] = gen.Screen(s.number, s.shown, s.word, s.digit)  # 0 would mean "Eight"
    gen.screens = lambda: swapped
    try:
        with pytest.raises(AssertionError):
            gen.check_labels()
    finally:
        gen.screens = real
    gen.check_labels()


@needs_raw
def test_the_label_check_catches_a_wording_drift() -> None:
    real = gen.QUESTION
    gen.QUESTION = real.replace("intuitively correct", "correct")
    try:
        with pytest.raises(AssertionError):
            gen.check_labels()
    finally:
        gen.QUESTION = real
    gen.check_labels()


# --------------------------------------------------------------------------------------
# The authors' answer key, from the built rows
# --------------------------------------------------------------------------------------


@needs_raw
def test_built_rows_reproduce_the_authors_count_digits() -> None:
    df = built()
    assert len(df) == 550 and df.groupby("participant_id").size().eq(11).all()
    assert (df["condition_num"] == df["task_num"]).all()
    raw, _ = pyreadstat.read_sav(str(gen.SAV))
    # Independent of the generator: count the digit answers (code 0) per person in the rows.
    got = (
        df.assign(digit=df["response_num"].eq(0))
        .groupby("participant_id")["digit"]
        .sum()
        .rename(lambda p: int(p.rsplit("_", 1)[1]) - 1)
        .sort_index()
    )
    assert got.tolist() == raw["count_digits"].astype(int).tolist()
    # The deposit's own tallies: 25 of 50 chose the digit every time; 441 of 550 digit answers.
    assert int((raw["count_digits"] == 11).sum()) == 25
    assert int(df["response_num"].eq(0).sum()) == 441


@needs_raw
def test_built_shares_per_number() -> None:
    df = built()
    share = df.groupby("number")["response_num"].apply(lambda r: int(r.eq(0).sum()))
    assert share.to_dict() == {
        "2": 34,
        "4": 39,
        "5": 36,
        "8": 42,
        "10": 39,
        "12": 38,
        "13": 40,
        "15": 44,
        "20": 39,
        "31": 44,
        "47": 46,
    }


def test_built_conditions_show_their_own_number() -> None:
    df = built()
    words = {
        "2": "Two",
        "4": "Four",
        "5": "Five",
        "8": "Eight",
        "10": "Ten",
        "12": "Twelve",
        "13": "Thirteen",
        "15": "Fifteen",
        "20": "Twenty",
        "31": "Thirty-one",
        "47": "Forty-seven",
    }
    left_word = {"10", "13", "20", "31"}
    for r in df.drop_duplicates("number").itertuples():
        pair = [words[r.number], r.number] if r.number in left_word else [r.number, words[r.number]]
        assert r.condition.endswith(f"below. {pair[0]}\n{pair[1]}"), r.condition[-60:]
        assert f'0 means "{r.number}" and 1 means "{words[r.number]}"' in r.outcome


def test_built_persona_is_age_and_gender() -> None:
    df = built()
    fields = df["persona_text"].str.split("\n").explode().str.split(":").str[0]
    assert set(fields) == {"Age", "Gender"}
    assert df["participant_id"].nunique() == 50
