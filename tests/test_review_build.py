"""review_build.blocking: which reviewer findings stop a build (rich, 22 Dec 2026).

High and medium findings block; low findings and "not checkable" never do. Tested both ways.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("review_build", SCRIPTS / "review_build.py")
assert spec and spec.loader
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


def _r(*findings: tuple[str, str]) -> dict:
    return {
        "result": {
            "findings": [
                {"kind": k, "severity": s, "rendered_quote": "", "instrument_says": ""}
                for k, s in findings
            ]
        }
    }


def test_high_and_medium_findings_block() -> None:
    assert len(review.blocking(_r(("contradiction", "high"), ("omission", "medium")))) == 2


def test_low_findings_and_not_checkable_do_not_block() -> None:
    assert review.blocking(_r(("added_words", "low"), ("not_checkable", "high"))) == []


def test_an_empty_review_passes() -> None:
    assert review.blocking(_r()) == [] and review.blocking({}) == []


def test_arm_item_overrides_reach_the_coding_reviewer() -> None:
    """An arm that reads a mirrored column must be visible to the coding reviewer (28 Dec 2026).

    The reviewer was shown only top-level outcomes, so osf_euw9d's Maintenance arms, which read
    a mirrored column and recode k -> 10-k per item, were reported as miscoded on every run.
    """
    spec = {
        "condition": {
            "arms": [
                {"condition_num": 0, "factors": {"frame": "give"}, "text": "x"},
                {
                    "condition_num": 1,
                    "factors": {"frame": "take"},
                    "items": {
                        0: {"outcome_var": "left_in", "response_recode": {0: 10}},
                        1: {"outcome_question": "only wording, no coding change"},
                    },
                },
            ]
        }
    }
    got = review.arm_item_overrides(spec)
    assert got == [
        {
            "condition_num": 1,
            "factors": {"frame": "take"},
            "items": [{"outcome_var": "left_in", "response_recode": {0: 10}, "task_num": 0}],
        }
    ]
    # Wording-only items and arms without items are not coding overrides.
    assert review.arm_item_overrides({"condition": {"arms": [spec["condition"]["arms"][0]]}}) == []
    assert review.arm_item_overrides({}) == []
