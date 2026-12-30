"""The export sends training one whole number per row (BUG_V21_RESPONSES_NOT_WHOLE_NUMBERS.md).

v21 carried 351 answers such as 2.5 from `decimal_amount` outcomes, and training's
`prepare` stopped on them. The export now leaves every such outcome out whole (never only
its fractional rows, which would drop just the people who answered with pence) and
refuses to write a response that is not a whole number."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import export


def frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "recipe": ["games", "games", "games", "games", "rating", "rating"],
            "task_num": [0, 0, 0, 1, 0, 0],
            "outcome_type": ["decimal_amount"] * 3
            + ["wide_numeric", "ordinal_scale", "ordinal_scale"],
            "response": ["2.5", "4", "10", "7", "3", "-2"],
            "response_num": [2.5, 4.0, 10.0, 7.0, 3.0, -2.0],
        }
    )


def test_a_decimal_amount_outcome_leaves_whole_including_its_whole_answers() -> None:
    kept, report = export.without_decimal_amounts(frame())
    assert (kept["outcome_type"] != "decimal_amount").all()
    assert len(kept) == 3  # the "4" and "10" answers go too, not only the 2.5
    assert report == {
        "rows": 3,
        "by_recipe": {"games": {"outcomes": [0], "rows": 3, "fractional_answers": 1}},
    }


def test_every_other_outcome_is_kept() -> None:
    kept, _ = export.without_decimal_amounts(frame())
    assert sorted(kept["response"]) == ["-2", "3", "7"]


def test_a_fractional_response_stops_the_export() -> None:
    with pytest.raises(SystemExit, match="1 responses are not whole numbers"):
        export.whole_numbers_only(frame().iloc[:1], "train")


def test_a_fractional_number_behind_whole_text_stops_it_too() -> None:
    bad = frame().iloc[3:4].assign(response_num=7.5)
    with pytest.raises(SystemExit):
        export.whole_numbers_only(bad, "eval")


def test_whole_and_negative_whole_responses_pass() -> None:
    export.whole_numbers_only(frame().iloc[3:], "train")


def test_the_guard_runs_before_anything_is_written() -> None:
    text = (Path(export.__file__)).read_text()
    main = text.split("def main(", 1)[1]
    assert main.index('whole_numbers_only(held, "eval")') < main.index("out.mkdir(")
