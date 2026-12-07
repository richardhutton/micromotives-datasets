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


def test_every_row_is_written_by_haiku() -> None:
    assert {vbb.assigned(f"b{i}") for i in range(5_000)} == {"haiku"}


def test_every_frontier_user_message_carries_the_rows_persona() -> None:
    """The batch and the pilot both build requests here; the persona must reach the writer."""
    import voice_bland as vb

    persona = {
        "age_band": "50-59",
        "gender": "male",
        "region": "South East",
        "education": "A level or equivalent",
        "work": "working",
        "ethnicity": None,
        "marital_status": None,
    }
    row = {"persona": persona, "prior": [], "text": "erm yeah"}
    for model in ("claude-haiku-5-5", "claude-sonnet-5-5", "claude-opus-5-5"):
        user = vb.request_params(row, model)["messages"][0]["content"]
        assert user.startswith(
            "Persona:\nAge: 50-59\nSex: Male\nRegion: South East\n"
            "Education: A level or equivalent\nEmployment: Working\n\n"
        ), model


def test_bes_request_uses_the_written_prompt_and_no_topic() -> None:
    import voice_bland as vb
    from micromotives_datasets import voice_format as vf

    persona = {"age_band": "50-59", "gender": "male", "ethnicity": "White"}
    row = {"source": "bes", "persona": persona, "context": "Q?", "answer": "Labour", "text": "x y"}
    p = vb.request_params(row, "claude-haiku-5-5")
    assert p["system"] == vf.FRONTIER_WRITTEN_SYSTEM_PROMPT
    assert p["tools"] == [vf.FRONTIER_WRITTEN_TOOL]
    expected = vf.frontier_written_message(persona, "Q?", "Labour", "x y")
    assert p["messages"][0]["content"] == expected
    bnc = vb.request_params({"persona": persona, "prior": [], "text": "x"}, "claude-haiku-5-5")
    assert bnc["tools"] == [vf.FRONTIER_TOOL] and vf.FRONTIER_TOPIC_PROMPT in bnc["system"]


def test_bnc_row_ids_unchanged_and_bes_ids_include_the_question() -> None:
    bnc = {"speaker_id": "S0001", "conversation_id": "S1", "turns": "1-2", "text": "hi"}
    old = "b" + __import__("hashlib").sha256(b"S0001|S1|1-2|hi").hexdigest()[:20]
    assert vbb.row_id(bnc) == old
    bes = {**bnc, "source": "bes", "wave": 1, "context": "Q1"}
    assert vbb.row_id(bes) != vbb.row_id({**bes, "context": "Q2"})


def test_bes_length_limit_is_looser_only_for_written_rows() -> None:
    text = "against brexit"
    bland = "They are against Brexit."
    conv = "Question they were answering: Why? Their answer: X"
    assert vbb.rejected(bland, text, conv) is not None
    assert vbb.rejected(bland, text, "", written=True) is None


def test_held_out_questions_are_whole_families() -> None:
    import voice_bes_rows as vbr

    assert vbr.held_out("Have you contacted your MP, or not, since the last General Election?")
    assert vbr.held_out("Has anything happened in the last few days that has changed your view")
    assert vbr.held_out("Did anything happen during the election campaign that changed your view")
    assert not vbr.held_out("What was the main reason you voted for this party?")


def test_written_coverage_forgives_misspellings_but_not_changed_words() -> None:
    text = "illegal imegrants and the goverment"
    fixed = "Illegal immigrants and the government."
    assert vbb.coverage(fixed, text, written=True) == 1.0
    assert vbb.coverage(fixed, text) < 1.0  # speech keeps the strict check
    changed = "Illegal immigrants and the people who smuggle them."
    assert vbb.coverage(changed, "illegal imegrants and the bosses who ferry them", True) < 0.7


def test_topics_in_another_script_are_dropped() -> None:
    assert vbb.english_topic("People's活动 and staying in one house") is None
    assert vbb.english_topic("Author's updated版本 of a textbook") is None
    assert vbb.english_topic("Jars, sealing lids, and the dog") == "Jars, sealing lids, and the dog"
    assert vbb.english_topic("Café prices in Zürich") == "Café prices in Zürich"
    assert vbb.english_topic(None) is None
