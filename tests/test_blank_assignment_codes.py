"""`null` in raw_values: an arm keyed on an assignment variable being blank.

Ruled 27 Nov 2026 (rich), for t8xq7, whose frame-order variables are recorded for
arms 5-8 and empty for arms 1-4.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import pyreadstat
import pytest
import yaml

from micromotives_datasets.pipeline.build import build_rows
from micromotives_datasets.recipe import Arm, Condition, Outcome, Recipe, Scale


def _recipe(arms: list[Arm]) -> Recipe:
    return Recipe(
        study_id="t",
        source="tess",
        data_file="b.sav",
        licence="none stated",
        condition=Condition(source_vars=["ARM", "ORDER"], arms=arms),
        outcomes=[
            Outcome(var="Y", task_num=0, question="q", scale=Scale(min=1, max=2, nominal=True))
        ],
        response_recode={1: 1, 2: 2},
        persona_map={"age": "AGE"},
    )


ARMS = [
    Arm(raw_values={"ARM": 1, "ORDER": None}, condition_num=0, text="Fixed order: A then B."),
    Arm(raw_values={"ARM": 5, "ORDER": 1}, condition_num=1, text="Shown: A then B."),
    Arm(raw_values={"ARM": 5, "ORDER": 2}, condition_num=2, text="Shown: B then A."),
]


def _data(tmp_path: Path) -> Path:
    df = pd.DataFrame(
        {
            "ARM": [1.0, 5.0, 5.0, 5.0, 1.0],
            "ORDER": [None, 1.0, 2.0, None, 2.0],
            "Y": [1.0, 2.0, 1.0, 1.0, 2.0],
            "AGE": [30.0, 31.0, 32.0, 33.0, 34.0],
        }
    )
    path = tmp_path / "b.sav"
    pyreadstat.write_sav(df, str(path))
    return path


def test_a_null_code_matches_a_blank_cell_and_only_that(tmp_path) -> None:
    from micromotives_datasets.sources import spss

    rows = list(build_rows(spss.read(_data(tmp_path)), _recipe(ARMS)))
    # Row 0 (arm 1, blank) -> 0; rows 1-2 -> 1, 2; row 3 (arm 5 with a blank order)
    # and row 4 (arm 1 with an order recorded) match no declared arm.
    assert [(r.participant_id, r.condition_num) for r in rows] == [
        ("t:0", 0),
        ("t:1", 1),
        ("t:2", 2),
    ]


def test_without_a_null_arm_a_blank_cell_still_gets_no_arm(tmp_path) -> None:
    """The behaviour every recipe before 27 Nov 2026 relies on."""
    from micromotives_datasets.sources import spss

    rows = list(build_rows(spss.read(_data(tmp_path)), _recipe(ARMS[1:])))
    assert [r.condition_num for r in rows] == [1, 2]


def test_two_arms_claiming_the_same_blank_are_refused() -> None:
    twin = Arm(raw_values={"ARM": [1, 2], "ORDER": None}, condition_num=3, text="Other.")
    with pytest.raises(ValueError, match="duplicate raw arm code"):
        _recipe([*ARMS, twin])
    # A list may hold null beside codes, and each is still its own key.
    either = Arm(raw_values={"ARM": 2, "ORDER": [None, 9]}, condition_num=3, text="Either.")
    assert (2, None) in _recipe([*ARMS, either]).condition.by_raw()


def test_yaml_null_reads_as_blank() -> None:
    arm = Arm.model_validate(
        yaml.safe_load("raw_values: {ARM: 1, ORDER: null}\ncondition_num: 0\ntext: x")
    )
    assert arm.keys(["ARM", "ORDER"]) == [(1, None)]
