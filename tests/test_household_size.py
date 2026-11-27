"""Household size reads as a count, or as the panel's top code, never as junk.

rich, 27 Nov 2026: NORC AmeriSpeak's HHSIZE stores "Six or more persons" as 6.
Rendered as a number it told the model the respondent lived with exactly six
people; declared missing it threw a real answer away. A recipe now rewrites the
code to "6 or more", and the melt must keep that label, while still dropping any
other label that is not a count (the reason the field was numeric to begin with).
"""

from __future__ import annotations

import pandas as pd
import pytest

from micromotives_datasets.persona.render import render
from micromotives_datasets.pipeline.build import _persona, household_size_text
from micromotives_datasets.recipe import Arm, Condition, Outcome, Recipe, Scale
from micromotives_datasets.sources.spss import Dataset


def _recipe(rewrite: dict[int, str] | None = None, missing: list[int] | None = None) -> Recipe:
    return Recipe(
        study_id="hh01",
        source="tess",
        data_file="f.sav",
        licence="synthetic test fixture",
        condition=Condition(
            source_var="SPLIT",
            arms=[Arm(raw=1, condition_num=0, text="A policy.", outcome_var="Q1")],
        ),
        outcomes=[Outcome(task_num=0, question="Support?", scale=Scale(min=1, max=5))],
        response_recode={k: k for k in range(1, 6)},
        persona_map={"household_size": "HHSIZE"},
        persona_label_rewrite={"HHSIZE": rewrite} if rewrite else {},
        persona_missing={"HHSIZE": missing} if missing else {},
    )


def _size(code: float, labels: dict[float, str], recipe: Recipe) -> str | None:
    ds = Dataset(
        df=pd.DataFrame({"HHSIZE": [code]}), value_labels={"HHSIZE": labels}, column_labels={}
    )
    return _persona(ds, ds.df.iloc[0], recipe).household_size


@pytest.mark.parametrize(
    ("label", "expected"),
    [
        ("3", "3"),
        ("3.0", "3"),
        (" 4 ", "4"),
        ("6 or more", "6 or more"),
        ("10 or more", "10 or more"),
    ],
)
def test_counts_and_top_codes_survive(label: str, expected: str) -> None:
    assert household_size_text(label) == expected


@pytest.mark.parametrize(
    "label",
    [
        "Six or more persons",
        "Two persons",
        "6+",
        "6 or more people",
        "or more",
        "0 or more",
        "2.5",
        "nan",
        "inf",
        "",
        "Refused",
    ],
)
def test_anything_else_is_still_dropped(label: str) -> None:
    assert household_size_text(label) is None


def test_a_top_coded_label_reaches_the_persona_text() -> None:
    """The whole path: code 6, rewritten by the recipe, rendered in the row."""
    rec = _recipe(rewrite={6: "6 or more"})
    person = _persona(
        Dataset(df=pd.DataFrame({"HHSIZE": [6.0]}), value_labels={}, column_labels={}),
        pd.Series({"HHSIZE": 6.0}),
        rec,
    )
    assert person.household_size == "6 or more"
    assert render(person) == "Household size: 6 or more"


def test_plain_counts_are_unchanged() -> None:
    rec = _recipe()
    assert _size(3.0, {}, rec) == "3"
    assert _size(1.0, {1.0: "1"}, rec) == "1"


def test_a_word_label_without_a_rewrite_is_still_dropped() -> None:
    """AmeriSpeak's labelled deposits say "Six or more persons"; untouched, it goes."""
    rec = _recipe()
    assert _size(6.0, {6.0: "Six or more persons"}, rec) is None
    assert _size(2.0, {2.0: "Two persons"}, rec) is None


def test_a_declared_missing_code_stays_blank() -> None:
    rec = _recipe(rewrite={6: "6 or more"}, missing=[6])
    assert _size(6.0, {}, rec) is None
