"""Decimal responses: an amount typed in dollars and cents is kept as given.

Ruled 27 Nov 2026 (rich), for m7vhz's offer prices. Without `decimals` a fractional
answer is still dropped, never rounded (test_build.py keeps that test).
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.pipeline.build import build_rows
from micromotives_datasets.pipeline.qc import check
from micromotives_datasets.recipe import Arm, Condition, Outcome, Recipe, Scale
from micromotives_datasets.sources import spss


def _recipe(decimals: int = 2) -> Recipe:
    return Recipe(
        study_id="t",
        source="tess",
        data_file="d.sav",
        licence="none stated",
        condition=Condition(
            source_var="COND",
            arms=[Arm(raw=1, condition_num=0, text="You can sell a token worth $1.00 to you.")],
        ),
        outcomes=[
            Outcome(
                var="Q1",
                task_num=0,
                question="Name your offer price.",
                scale=Scale(min=0, max=100, decimals=decimals),
            )
        ],
        response_recode={},
        missing_codes=[99998],
        persona_map={"age": "AGE"},
    )


def _data(tmp_path: Path, offers: list[float]) -> Path:
    n = len(offers)
    df = pd.DataFrame({"COND": [1.0] * n, "Q1": offers, "AGE": [30.0 + i for i in range(n)]})
    path = tmp_path / "d.sav"
    pyreadstat.write_sav(df, str(path))
    return path


def test_the_instruction_says_decimals_are_allowed() -> None:
    assert Scale(min=0, max=100, decimals=2).instruction() == (
        "Only return a number from 0 to 100, with up to two decimals, nothing else."
    )
    assert Scale(min=0, max=100).instruction() == (
        "Only return an integer from 0 to 100, nothing else."
    )


def test_an_amount_is_kept_exactly_as_given(tmp_path) -> None:
    path = _data(tmp_path, [12.5, 0.99, 3.0, 100.0])
    rows = list(build_rows(spss.read(path), _recipe()))
    assert [r.response for r in rows] == ["12.5", "0.99", "3", "100"]
    assert [r.response_num for r in rows] == [12.5, 0.99, 3.0, 100.0]
    assert {r.scale_decimals for r in rows} == {2}
    rep = check(rows, _recipe())
    assert rep.passed, rep.failures


def test_too_many_places_out_of_range_and_missing_codes_are_dropped(tmp_path) -> None:
    """12.345 is not rounded to 12.35, 150 is off the scale, 99998 is a skip code."""
    path = _data(tmp_path, [12.345, 150.0, 99998.0, -0.01, 7.25])
    rows = list(build_rows(spss.read(path), _recipe()))
    assert [r.response for r in rows] == ["7.25"]


def test_one_decimal_drops_a_two_place_answer(tmp_path) -> None:
    path = _data(tmp_path, [7.25, 7.5])
    rows = list(build_rows(spss.read(path), _recipe(decimals=1)))
    assert [r.response for r in rows] == ["7.5"]


def test_a_decimal_outcome_takes_no_recode() -> None:
    data = _recipe().model_dump()
    data["outcomes"][0]["response_recode"] = {1: 1}
    with pytest.raises(ValueError, match="takes no response_recode"):
        Recipe.model_validate(data)


def test_a_nominal_scale_takes_no_decimals() -> None:
    with pytest.raises(ValueError, match="cannot take decimals"):
        Scale(min=1, max=3, nominal=True, decimals=2)


def test_qc_rule_26_fails_places_the_scale_does_not_allow(tmp_path) -> None:
    path = _data(tmp_path, [12.5])
    rec = _recipe()
    rows = list(build_rows(spss.read(path), rec))
    assert check(rows, rec).passed
    # A whole-number scale holding 12.5: what the melt must never produce.
    whole = _recipe(decimals=0)
    whole.response_recode = {12: 12}
    rows[0].scale_decimals = 0
    rep = check(rows, whole)
    assert any("rule 26" in f for f in rep.failures), rep.failures
    # Three places on a two-place scale.
    rows = list(build_rows(spss.read(path), rec))
    rows[0].response_num = 12.125
    assert any("rule 26" in f for f in check(rows, rec).failures)


def test_qc_rule_22_fails_a_row_whose_decimals_column_disagrees(tmp_path) -> None:
    path = _data(tmp_path, [12.0])
    rec = _recipe()
    rows = list(build_rows(spss.read(path), rec))
    rows[0].scale_decimals = 0
    rep = check(rows, rec)
    assert any("scale columns disagree" in f for f in rep.failures), rep.failures
