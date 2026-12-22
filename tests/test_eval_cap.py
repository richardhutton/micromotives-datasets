"""export.eval_cap_sample: eval_cap50 keeps every group training's eval scores, capped.

micromotives-training's request of 22 Dec 2026 (docs/EVAL_CAPPED_REQUEST.md there). The
groups come from training's own metrics.groups, so these tests need the sibling repo;
they are skipped without it. Both directions are tested: what the cap must keep and what
it must drop.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pandas as pd
import pytest

spec = importlib.util.spec_from_file_location(
    "export", Path(__file__).resolve().parents[1] / "scripts" / "export.py"
)
assert spec and spec.loader
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)

if not (export.TRAINING_SRC / "micromotives_training" / "metrics.py").exists():
    pytest.skip("micromotives-training is not beside this repo", allow_module_level=True)

METRICS, OUTCOMES = export.training_modules()


def _outcome(study: str, recipe: str, task: int, arms: dict[int, int], **kw) -> list[dict]:
    """Rows of one outcome: {condition_num: rows}, one factor 'f' whose level is the arm."""
    rows = []
    for arm, n in arms.items():
        for i in range(n):
            rows.append(
                {
                    "study": study,
                    "recipe": recipe,
                    "task_num": task,
                    "condition_num": arm,
                    "factors": json.dumps({"f": f"level{arm}"}),
                    "participant_id": f"{study}:{arm}:{i}",
                    "source": kw.get("source", "osf"),
                    "scale_min": 1,
                    "scale_max": kw.get("scale_max", 5),
                    "scale_nominal": False,
                    "outcome_type": kw.get("outcome_type", "ordinal_scale"),
                    "condition_images": kw.get("images", []),
                }
            )
    return rows


def _frame(*parts: list[dict]) -> pd.DataFrame:
    return pd.DataFrame([r for p in parts for r in p])


def _cap(frame: pd.DataFrame, cap: int = 50) -> pd.DataFrame:
    return export.eval_cap_sample(frame, METRICS, OUTCOMES, cap=cap)[0]


def test_large_groups_are_capped_and_small_ones_kept_whole() -> None:
    frame = _frame(_outcome("big", "big", 0, {0: 200, 1: 35}))
    got = _cap(frame).groupby("condition_num").size().to_dict()
    assert got[0] >= 50 and got[0] < 200  # capped
    assert got[1] == 35  # under the cap: every row


def test_a_group_under_the_minimum_contributes_nothing() -> None:
    frame = _frame(_outcome("s", "s", 0, {0: 60, 1: 10}))
    got = _cap(frame)
    # by level (an arm under 30), level1 has 10 rows: not scored, so not kept for itself
    assert set(got["condition_num"]) == {0}


def test_unscored_rows_are_left_out() -> None:
    left_out = next(iter(METRICS.LEFT_OUT_OF_EVAL))
    frame = _frame(
        _outcome("keep", "keep", 0, {0: 40, 1: 40}),
        _outcome(left_out, left_out, 0, {0: 40, 1: 40}),
        _outcome("money", "money", 0, {0: 40, 1: 40}, outcome_type="decimal_amount"),
        _outcome("pics", "pics", 0, {0: 40, 1: 40}, images=["img1"]),
    )
    assert set(_cap(frame)["study"]) == {"keep"}


def test_same_seed_same_rows() -> None:
    frame = _frame(_outcome("s", "s", 0, {0: 300, 1: 300}))
    assert _cap(frame).index.tolist() == _cap(frame).index.tolist()


def test_every_study_and_source_survives() -> None:
    frame = _frame(
        _outcome("a", "a", 0, {0: 500, 1: 500}, source="osf"),
        _outcome("b", "b", 0, {0: 31, 1: 31}, source="tess"),
    )
    got = _cap(frame)
    assert set(got["study"]) == {"a", "b"} and set(got["source"]) == {"osf", "tess"}
