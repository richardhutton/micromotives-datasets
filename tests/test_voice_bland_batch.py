"""Guards on plain lines after Jev (scripts/voice_bland_batch.py)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import voice_bland_batch as vbb

TEXT = "erm so I went to [place] with [name] and it was like really cold you know"


def test_faithful_plain_line_passes() -> None:
    assert vbb.rejected("I went to [place] with [name] and it was very cold.", TEXT) is None


def test_invented_placeholder_or_marker_rejected() -> None:
    bad = "I went to [place] with [name] on [date] and it was very cold."
    assert vbb.rejected(bad, TEXT) == "invented placeholder or marker"
    assert vbb.rejected("I went to [Place] with [name] and it was cold.", TEXT) is not None


def test_length_guards() -> None:
    assert vbb.rejected("Cold.", TEXT) == "length guard"
    padded = TEXT.replace("erm so ", "") + " and I also think the council should fix the roads"
    assert vbb.rejected(padded, TEXT) == "longer than original"


def test_plain_line_folded_onto_one_line() -> None:
    assert vbb.one_line("First part.\n\nSecond part.") == "First part. Second part."
