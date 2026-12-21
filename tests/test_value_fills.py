"""Value fills: a per-respondent value written into condition or outcome text.

Ruled 27 Nov 2026 (rich), for v6nhw's state name, w7mnc's firms and their figures.
Each check is tested both ways: what it must catch, and what it must leave alone.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.pipeline.build import build_rows
from micromotives_datasets.pipeline.qc import check
from micromotives_datasets.recipe import Arm, Condition, Outcome, Recipe, Scale, ValueFill
from micromotives_datasets.sources import spss


def _data(tmp_path: Path, states: list[str], amounts: list[float]) -> Path:
    n = len(states)
    df = pd.DataFrame(
        {
            "COND": [1.0] * n,
            "Y": [1.0] * n,
            "ST": states,
            "AMT": amounts,
            "AGE": [40.0 + i for i in range(n)],
        }
    )
    path = tmp_path / "fills.sav"
    pyreadstat.write_sav(df, str(path))
    return path


def _recipe(**fills: ValueFill) -> Recipe:
    return Recipe(
        study_id="t",
        source="tess",
        data_file="fills.sav",
        licence="none stated",
        condition=Condition(
            source_var="COND",
            arms=[Arm(raw=1, condition_num=0, text="The {{state}} government would spend more.")],
        ),
        outcomes=[
            Outcome(
                var="Y",
                task_num=0,
                question='Should {{state}} do it? 1 means "Yes"; 2 means "No".',
                scale=Scale(min=1, max=2, nominal=True),
            )
        ],
        response_recode={1: 1, 2: 2},
        persona_map={"age": "AGE"},
        value_fills=fills,
    )


STATES = {"OH": "Ohio", "NY": "New York state"}


def test_a_mapped_string_fills_condition_and_outcome(tmp_path) -> None:
    path = _data(tmp_path, ["OH", "NY"], [1.0, 2.0])
    rec = _recipe(state=ValueFill(var="st", kind="text", mapping=STATES))
    rows = list(build_rows(spss.read(path), rec))
    assert [r.condition for r in rows] == [
        "The Ohio government would spend more.",
        "The New York state government would spend more.",
    ]
    assert rows[1].outcome.startswith("Should New York state do it?")
    assert check(rows, rec).passed


def test_an_unmapped_or_blank_value_drops_the_row_and_is_counted(tmp_path) -> None:
    """Never a hole: 'ZZ' is not in the mapping and '' is no value at all."""
    path = _data(tmp_path, ["OH", "ZZ", ""], [1.0, 2.0, 3.0])
    with pytest.raises(ValueError, match="no value for 2 row"):
        list(
            build_rows(
                spss.read(path), _recipe(state=ValueFill(var="ST", kind="text", mapping=STATES))
            )
        )
    rec = _recipe(state=ValueFill(var="ST", kind="text", mapping=STATES, dropped=2))
    rows = list(build_rows(spss.read(path), rec))
    assert [r.condition for r in rows] == ["The Ohio government would spend more."]


def test_a_declared_drop_that_does_not_happen_fails(tmp_path) -> None:
    """The count is exact both ways: a stale declaration must not sit unexercised."""
    path = _data(tmp_path, ["OH"], [1.0])
    rec = _recipe(state=ValueFill(var="ST", kind="text", mapping=STATES, dropped=1))
    with pytest.raises(ValueError, match="no value for 0 row"):
        list(build_rows(spss.read(path), rec))


def test_a_fallback_clause_stands_in_for_a_missing_value(tmp_path) -> None:
    path = _data(tmp_path, ["OH", ""], [1.0, 2.0])
    fill = ValueFill(var="ST", kind="text", mapping=STATES, fallback="(the state where you live)")
    rows = list(build_rows(spss.read(path), _recipe(state=fill)))
    assert rows[1].condition == "The (the state where you live) government would spend more."


def test_an_unmapped_string_is_never_passed_through() -> None:
    fill = ValueFill(var="ST", kind="text", mapping=STATES)
    assert fill.render("OH") == "Ohio"
    assert fill.render("oh") is None
    assert ValueFill(var="ST", kind="text").render(" Target ") == "Target"


def test_a_number_renders_exactly_as_stored_in_its_format() -> None:
    assert ValueFill(var="A", kind="number", format=",.2f").render(1234.5) == "1,234.50"
    assert ValueFill(var="A", kind="number", format=",d").render(1500.0) == "1,500"
    assert ValueFill(var="A", kind="number", format="d").render("46") == "46"
    assert ValueFill(var="A", kind="number", format=".2f").render(float("nan")) is None


def test_a_format_that_would_round_the_value_fails() -> None:
    with pytest.raises(ValueError, match="not the stored value"):
        ValueFill(var="A", kind="number", format=".2f").render(12.345)
    with pytest.raises(ValueError, match="would round"):
        ValueFill(var="A", kind="number", format="d").render(12.5)


def test_a_numeric_cell_under_text_is_refused() -> None:
    """str(46.0) is '46.0', which no screen showed."""
    with pytest.raises(ValueError, match="not a string"):
        ValueFill(var="A", kind="text").render(46.0)


def test_split_takes_one_element_of_a_list_cell() -> None:
    fill = ValueFill(var="T", kind="number", format="d", split=";", index=3)
    assert fill.render("46;80;69;98;65") == "98"
    assert fill.render("46;80") is None  # no fourth element: no value, not an error
    assert fill.render("46;80;69;;65") is None


@pytest.mark.parametrize(
    "kwargs, message",
    [
        ({"kind": "number"}, "explicit `format`"),
        ({"kind": "number", "format": "08.2f"}, "is not one of"),
        ({"kind": "number", "format": ".2f", "mapping": {"1": "one"}}, "`mapping` is for text"),
        ({"kind": "text", "format": "d"}, "for kind number only"),
        ({"kind": "text", "split": ";"}, "go together"),
        ({"kind": "text", "fallback": "x", "dropped": 3}, "must be 0"),
        ({"kind": "text", "fallback": "  "}, "silent blank"),
        ({"kind": "text", "mapping": {"OH": "[Ohio]"}}, "bracket or brace"),
    ],
)
def test_a_malformed_fill_is_refused(kwargs, message) -> None:
    with pytest.raises(ValueError, match=message):
        ValueFill(var="A", **kwargs)


def test_every_marker_names_a_fill_and_every_fill_is_placed() -> None:
    with pytest.raises(ValueError, match="no value_fills entry declares"):
        _recipe()
    with pytest.raises(ValueError, match="placed nowhere"):
        _recipe(state=ValueFill(var="ST", kind="text"), amount=ValueFill(var="AMT", kind="text"))
    good = _recipe(state=ValueFill(var="ST", kind="text"))
    assert set(good.value_fills) == {"state"}


def test_a_malformed_marker_is_refused() -> None:
    rec = _recipe(state=ValueFill(var="ST", kind="text"))
    data = rec.model_dump()
    data["outcomes"][0]["question"] = "Should {{ state }} do it?"
    with pytest.raises(ValueError, match="malformed fill marker"):
        Recipe.model_validate(data)


def test_qc_fails_a_fill_marker_that_reached_a_row(tmp_path) -> None:
    """Rule 21: the melt fills or drops, so a surviving marker means a path skipped it."""
    path = _data(tmp_path, ["OH"], [1.0])
    rec = _recipe(state=ValueFill(var="ST", kind="text", mapping=STATES))
    rows = list(build_rows(spss.read(path), rec))
    assert check(rows, rec).passed
    rows[0].condition = "The {{state}} government would spend more."
    rep = check(rows, rec)
    assert any("unresolved fill" in f and "{{state}}" in f for f in rep.failures), rep.failures
    rows[0].condition = "The Ohio}} government would spend more."
    assert not check(rows, rec).passed
