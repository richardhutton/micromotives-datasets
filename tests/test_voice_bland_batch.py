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
    assert vbb.clean_plain("First part.\n\nSecond part.") == "First part. Second part."


def test_sound_markers_stripped_placeholders_kept() -> None:
    assert vbb.clean_plain("I told [name] [laughs] it was fine. [sighs]") == (
        "I told [name] it was fine."
    )
    assert vbb.clean_plain("We went to [place] on [date].") == "We went to [place] on [date]."


def test_invented_tokens_survive_cleaning_so_they_are_rejected() -> None:
    plain = vbb.clean_plain("He called me an [expletive] [laughs] again.")
    assert plain == "He called me an [expletive] again."
    assert vbb.rejected(plain, "he called me a right so-and-so [laughs] again") is not None


SAID = (
    "so we went down the pub cos it was me mate's birthday and we had a few pints and "
    "then the landlord says we've got to leave cos it's closing time innit"
)
GOOD = (
    "We went to the pub because it was my friend's birthday, and we had a few pints. "
    "Then the landlord said we had to leave because it was closing time."
)


def test_local_check_passes_a_faithful_rewrite() -> None:
    assert vbb.rejected(GOOD, SAID) is None


def test_local_check_catches_an_added_sentence() -> None:
    added = GOOD.replace(
        "a few pints.", "a few pints. My brother works in a hospital in Leeds now."
    )
    assert vbb.rejected(added, SAID) is not None
    assert len(vbb.novel_words(added, SAID)) >= vbb.NOVEL_MAX


def test_new_words_from_the_conversation_are_allowed() -> None:
    added = GOOD.replace("a few pints.", "a few pints at the Crown in Leeds.")
    new = vbb.novel_words(added, SAID, "Speaker 1: the Crown in Leeds was it")
    assert "crown" not in new and "leeds" not in new
    assert vbb.rejected(added, SAID, "Speaker 1: the Crown in Leeds was it") is None


def test_local_check_catches_dropped_content() -> None:
    assert vbb.rejected("We went to the pub because of a birthday.", SAID) is not None


def test_mix_shares_about_60_30_10() -> None:
    from collections import Counter

    c = Counter(vbb.assigned(f"b{i}") for i in range(20_000))
    assert 0.58 < c["haiku"] / 20_000 < 0.62
    assert 0.13 < c["opus"] / 20_000 < 0.17
    assert 0.13 < c["sonnet_mix2"] / 20_000 < 0.17
    assert 0.08 < c["sonnet_mix"] / 20_000 < 0.12
    assert "gemini" not in c
    assert vbb.assigned("b1") == vbb.assigned("b1")
