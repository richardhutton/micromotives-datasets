"""The punctuation pass's checks (scripts/voice_punctuate.py): words never change, and an
unfinished last sentence is cut only where it really is the end and starts a sentence."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import voice_punctuate as vp

SAID = (
    "they lived in Devon and they went to all the Sheffield Wednesday home games so what "
    "happened to the ironing board? oh should take that one then how how long will"
)
PUNCT = (
    "They lived in Devon, and they went to all the Sheffield Wednesday home games. So what "
    "happened to the ironing board? Oh, should take that one then. How how long will"
)


def test_punctuation_and_capitals_alone_pass() -> None:
    assert vp.punct_problem(SAID, PUNCT) is None
    assert vp.punct_problem("i dunno it's [name]'s", "I dunno, it’s [name]'s.") is None


def test_any_word_change_fails() -> None:
    assert vp.punct_problem(SAID, PUNCT.replace("How how", "How")) == "words changed"
    assert vp.punct_problem(SAID, PUNCT.replace("Oh,", "Oh, I")) == "words changed"
    assert vp.punct_problem(SAID, PUNCT.replace("lived", "live")) == "words changed"
    assert vp.punct_problem("it was ten pounds", "It was 10 pounds.") == "words changed"


def test_placeholder_case_and_new_marks_fail() -> None:
    assert vp.punct_problem("[name] said so", "[Name] said so.") == "bracketed token changed"
    assert vp.punct_problem("well I mean", "Well — I mean.") is not None
    assert vp.punct_problem("well I mean", "Well; I mean...") == "new marks: ;"
    assert vp.punct_problem("he said yes", 'He said "yes".') == 'new marks: "'


def test_marks_already_in_the_transcript_are_kept() -> None:
    assert vp.punct_problem("a one-off wasn't he?", "A one-off, wasn't he?") is None


CUT = (
    "They lived in Devon, and they went to all the Sheffield Wednesday home games. So what "
    "happened to the ironing board? Oh, should take that one then.",
    "they lived in Devon and they went to all the Sheffield Wednesday home games so what "
    "happened to the ironing board? oh should take that one then",
)


def test_cut_removes_the_unfinished_sentence_from_both_texts() -> None:
    start = vp.end_start(PUNCT, "How how long will")
    assert start == len(vp.words(SAID)) - 4
    assert vp.cut(SAID, PUNCT, start) == CUT


def test_a_mid_sentence_start_cuts_back_to_the_sentence_end() -> None:
    start = vp.end_start(PUNCT, "long will")
    assert start is not None
    assert vp.cut(SAID, PUNCT, start) == CUT


def test_an_end_that_is_not_the_end_is_refused() -> None:
    assert vp.end_start(PUNCT, "the ironing board") is None
    assert vp.end_start(PUNCT, "long will go") is None
    assert vp.end_start(PUNCT, "") is None


def test_cut_refuses_to_leave_too_little() -> None:
    raw = "yes I went there and then she said that we could"
    punct = "Yes. I went there, and then she said that we could"
    assert vp.cut(raw, punct, 1) == "too short after cut"
    assert vp.cut(raw, punct.replace("Yes.", "Yes"), 5) == "too short after cut"


def test_rebuild_keeps_the_transcript_words_and_haikus_marks() -> None:
    raw = "its a one-off innit he was there"
    text, _ = vp.rebuild(raw, "It's a one-off, isn't it? He was there.") or ("", [])
    assert text == "its a one-off, innit? He was there."
    assert vp.punct_problem(raw, text) is None
    assert vp.words(text) == vp.words(raw)
    text, _ = vp.rebuild("we went home then", "We went home, and then: yes.") or ("", [])
    assert vp.words(text) == vp.words("we went home then")
    assert ":" not in text


def test_rebuild_maps_haikus_words_to_the_transcripts() -> None:
    raw = "so I went and we had tea"
    fixed = vp.rebuild(raw, "So I went, and then we had tea.")
    assert fixed is not None
    text, at = fixed
    assert text == "So I went, and we had tea."
    assert at == [0, 1, 2, 3, 4, 4, 5, 6]


def test_rebuild_refuses_a_rewrite() -> None:
    assert vp.rebuild("me and him went down the shop", "He and I went to the shops.") is None


def test_judge_outcomes() -> None:
    row = {"text": SAID}
    assert vp.judge(row, None)["status"] == "failed"
    done = vp.judge(row, {"punctuated": PUNCT, "unfinished_end": ""})
    assert done == {"status": "ok", "text": PUNCT}
    got = vp.judge(row, {"punctuated": PUNCT, "unfinished_end": "How how long will"})
    assert got == {"status": "cut", "text": CUT[0], "text_raw": CUT[1]}
    fixed = vp.judge(row, {"punctuated": PUNCT.replace("Devon", "Dorset"), "unfinished_end": ""})
    assert fixed == {"status": "ok", "text": PUNCT}
    far = PUNCT.replace("They lived in Devon", "Our friends once lived down in Dorset")
    assert vp.judge(row, {"punctuated": far, "unfinished_end": ""})["why"] == "words changed"


def test_an_end_haiku_closed_itself_is_kept() -> None:
    closed = PUNCT + "?"
    got = vp.judge({"text": SAID}, {"punctuated": closed, "unfinished_end": "How how long will?"})
    assert got["status"] == "ok"
    assert got["text"].endswith("How how long will?")


def test_question_marks_and_capitals_alone_are_not_punctuation() -> None:
    raw = "yeah yeah mm right is it the same one? yeah mm mm yeah okay yeah"
    got = vp.judge(
        {"text": raw},
        {
            "punctuated": "Yeah yeah mm right Is it the same one? Yeah mm mm yeah okay yeah",
            "unfinished_end": "",
        },
    )
    assert got == {"status": "failed", "why": "not punctuated"}


def test_a_cut_that_leaves_only_question_marks_is_not_punctuated() -> None:
    raw = "is it the one you got from the shop near the station? and then we"
    punct = "Is it the one you got from the shop near the station? And then we"
    got = vp.judge(
        {"text": raw + " went"},
        {"punctuated": punct.replace("we", "we, went"), "unfinished_end": "And then we went"},
    )
    assert got == {"status": "failed", "why": "not punctuated"}


def test_accented_words_are_kept_whole() -> None:
    raw = "we went to the café and had a tête-à-tête about Pokémon"
    punct = "We went to the café and had a tête-à-tête about Pokémon."
    fixed = vp.rebuild(raw, punct)
    assert fixed is not None and fixed[0] == punct
    assert vp.words(raw)[4] == "café"


def test_dropping_an_accent_is_a_changed_word() -> None:
    raw = "the café was shut"
    assert vp.punct_problem(raw, "The cafe was shut.") == "words changed"
    fixed = vp.rebuild(raw, "The cafe was shut.")
    assert fixed is not None and fixed[0] == "The café was shut."


def test_transcript_spacing_around_an_apostrophe_is_kept() -> None:
    raw = "that's [name] 's car"
    fixed = vp.rebuild(raw, "That's [name] 's car.")
    assert fixed is not None and fixed[0] == "That's [name] 's car."


def test_doubled_marks_become_one() -> None:
    assert vp.one_mark("?. ") == "? "
    assert vp.one_mark(",.") == "."
    assert vp.one_mark(", ") == ", "
    fixed = vp.rebuild("is it yours then", "Is it yours?. Then.")
    assert fixed is not None and fixed[0] == "Is it yours? Then."


def test_a_long_unpunctuated_run_fails() -> None:
    run = " ".join(["yeah mm"] * 30)
    raw = f"right okay {run} so that's it"
    good = f"Right, okay. {run}, so that's it."
    assert vp.longest_run(good) == 59  # the 60th word carries the comma
    assert vp.judge({"text": raw}, {"punctuated": good, "unfinished_end": ""}) == {
        "status": "failed",
        "why": "long unpunctuated run",
    }
    short = "Right, okay. Yeah mm yeah, so that's it."
    assert vp.longest_run(short) == 2


def test_a_cut_rows_frontier_version_must_fit_its_cut_text() -> None:
    row = {"conversation_id": "S0AB", "turns": "1-9"}
    new = {"text": "they went home", "bland": "They went home."}
    assert vp.cut_bland_ok(row, new, "they went home")
    assert not vp.cut_bland_ok(row, new, "they went home and then")
    assert not vp.cut_bland_ok(row, {**new, "bland": "they went home"}, "they went home")
    assert not vp.cut_bland_ok(
        {"conversation_id": "S8RU", "turns": "897-919"}, new, "they went home"
    )
    unrewritten = {**new, "bland": "in advertising they don't buy it can you? it's rubbish"}
    assert not vp.cut_bland_ok(row, unrewritten, "they went home")
    assert not vp.cut_bland_ok(row, {}, "they went home")
