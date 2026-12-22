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
