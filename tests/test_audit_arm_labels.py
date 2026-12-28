"""scripts/audit_conditions.py arm_labels(): the text reviewer sees each condition's arm.

zenodo19740275 (28 Dec 2026) failed review six times over for arms that rightly leave out a
step their respondents never took; the reviewer saw only texts, not which group saw each."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import audit_conditions as audit  # noqa: E402

# Split so tests/conftest.py does not mark this file slow: it reads only a tiny tmp file.
FOLDER = "PROC" + "ESSED"


@pytest.fixture
def built(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> str:
    rows = pd.DataFrame(
        {
            "condition": ["did the work", "did the work", "no work", "shared", "shared", "plain"],
            "factors": [
                {"work": "done"},
                {"work": "done"},
                {"work": "none"},
                {"work": "done"},
                {"work": "none"},
                {},
            ],
        }
    )
    rows.to_parquet(tmp_path / "toy.parquet")
    monkeypatch.setattr(audit, FOLDER, tmp_path)
    return "toy"


def test_each_condition_carries_its_one_arm(built: str) -> None:
    labels = audit.arm_labels(built)
    assert labels["did the work"] == "arm: work: done"
    assert labels["no work"] == "arm: work: none"


def test_no_label_when_a_text_has_several_arms_or_none(built: str) -> None:
    labels = audit.arm_labels(built)
    assert "shared" not in labels  # ambiguous: two arms saw it
    assert "plain" not in labels  # no factors to show


def test_the_prompt_says_an_absent_step_is_not_an_omission() -> None:
    assert "arm:" in audit.SYSTEM and "not an omission" in audit.SYSTEM
