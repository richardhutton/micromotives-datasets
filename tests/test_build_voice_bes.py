"""BES half of the voice dataset (scripts/build_voice_bes.py)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import build_voice_bes as b

QCAT = json.loads(b.QUESTIONS.read_text(encoding="utf-8"))


def test_non_answers_caught_and_real_answers_kept() -> None:
    for t in ("__NA__", "None", "nothing.", "Don’t know", "DON'T KNOW", "-99"):
        assert b.is_non_answer(t), t
    for t in ("None of them are honest", "Nothing ever changes here", "no deal brexit"):
        assert not b.is_non_answer(t), t


def test_wording_key_ignores_case_and_punctuation_only() -> None:
    assert b.norm("Cost of living!") == b.norm("cost of  living") == "cost of living"
    assert b.norm("cost of living") != b.norm("cost of housing")


def test_pound_repaired() -> None:
    assert b.repair_pound("Â£20,000 to Â£24,999 per year") == ("£20,000 to £24,999 per year")


def test_education_carried_forward_only_from_earlier_waves_and_only_25_plus() -> None:
    levels = {
        1: "GCSE or below",
        3: "A level or equivalent",
        5: None,
        7: "Degree or other higher education",
    }
    assert b.carry_education(levels, 5, 40) == ("A level or equivalent", 3)
    assert b.carry_education(levels, 5, 24) == (None, None)
    assert b.carry_education(levels, 3, 40) == ("A level or equivalent", None)
    assert b.carry_education({5: None, 7: "x"}, 5, 40) == (None, None)  # never from a later wave


def test_near_duplicates_catch_small_variants_but_not_other_wordings() -> None:
    texts = [
        "the state of the nhs at the moment",
        "the state of the nhs at the momment",
        "immigration is far too high now",
        "housing costs for young families",
    ]
    hit = b.near_duplicates(texts)
    assert {0, 1} <= hit
    assert 2 not in hit and 3 not in hit


def test_split_is_stable_and_about_five_percent() -> None:
    assert b.split_of("123") == b.split_of("123")
    share = sum(b.split_of(str(i)) == "eval" for i in range(20_000)) / 20_000
    assert 0.04 < share < 0.06


def test_every_built_question_has_wording_for_each_wave_and_no_held_back_one() -> None:
    for q, spec in QCAT["questions"].items():
        waves = ["all"] if spec["waves"] == "all" else [str(w) for w in spec["waves"]]
        for w in waves:
            assert spec["wording"][w].strip(), (q, w)
        assert spec["source"] in {"questionnaire", "label"}
    assert "conwinreasonopen" not in QCAT["questions"]
    assert 18 not in QCAT["questions"]["changeViewDetail"]["waves"]


T2 = {"age_band": {"young": 50, "old": 50}, "education": {"deg": 50, "gcse": 50}}


def test_cell_factors_reach_targets_when_supply_allows() -> None:
    cw = {
        ("young", "deg"): 1000,
        ("young", "gcse"): 1000,
        ("old", "deg"): 3000,
        ("old", "gcse"): 3000,
    }
    f = b.cell_factors(cw, 2000, T2)
    kept = {k: f[k] * w for k, w in cw.items()}
    young = kept[("young", "deg")] + kept[("young", "gcse")]
    assert abs(sum(kept.values()) - 2000) < 1
    assert abs(young / 2000 - 0.5) < 0.01


def test_cell_factors_never_exceed_what_a_cell_has() -> None:
    cw = {
        ("young", "deg"): 100,
        ("young", "gcse"): 100,
        ("old", "deg"): 3000,
        ("old", "gcse"): 3000,
    }
    f = b.cell_factors(cw, 2000, T2)
    assert all(0 < v <= 1.0 for v in f.values())
    assert f[("young", "deg")] == 1.0  # the thin group gives everything it has


def test_mojibake_repaired_and_clean_text_untouched() -> None:
    assert b.repair_text("costs Â£500 a month") == "costs £500 a month"
    assert b.repair_text("cafÃ© culture") == "café culture"
    assert b.repair_text("plain text, no change") == "plain text, no change"
    assert b.repair_text("£500 already fine") == "£500 already fine"


def test_reason_for_vote_other_is_excluded() -> None:
    assert "ReasonForvoteOth" not in QCAT["questions"]
    assert "ReasonForvoteOth" in QCAT["_excluded"]


def test_one_copy_per_wording_and_distinct_wordings_kept() -> None:
    rows = [
        {"speaker_id": "1", "question": "q", "wave": 1, "text": "Cost of living, nothing else."},
        {"speaker_id": "2", "question": "q", "wave": 1, "text": "cost of living nothing else"},
        {"speaker_id": "3", "question": "q", "wave": 1, "text": "The cost of living crisis."},
    ]
    kept = b.one_per_wording(rows)
    assert len(kept) == 2
    assert rows[2] in kept
    assert b.one_per_wording(list(reversed(rows))) == list(reversed(kept))  # order-free choice


def test_cp1252_bytes_and_utf8_mojibake_repaired_to_straight_quotes() -> None:
    assert b.repair_text("it\x92s too high") == "it's too high"
    assert b.repair_text("it\u00e2\x80\x99s too high") == "it's too high"
    assert b.repair_text("\x93Get Brexit done\x94 \x96 nothing else") == (
        '"Get Brexit done" \u2013 nothing else'
    )
    assert b.repair_text("it\u2019s fine") == "it's fine"


def test_unrescuable_encoding_flagged_but_accented_words_are_not() -> None:
    assert b.ENCODING_JUNK.search("it wasn€™t fair")
    assert b.ENCODING_JUNK.search("ÐµÑ‰")
    for ok in ("a total débâcle", "café prices", "£500 a month", "fiancée"):
        assert not b.ENCODING_JUNK.search(ok), ok
