"""The voice model's prompt formats (src/micromotives_datasets/voice_format.py)."""

from __future__ import annotations

import json
import random
from pathlib import Path

import pytest

from micromotives_datasets import voice_format as vf

XW = vf.load_crosswalk()
PROFILES = sorted(
    (Path(__file__).resolve().parents[1] / "data" / "profiles" / "panel").glob("ip_*.json")
)

NONE: dict[str, float] = {}

FULL = {
    "age_band": "40-49",
    "gender": "female",
    "region": "East Midlands",
    "education": "Degree or other higher education",
    "work": "working",
    "ethnicity": "White",
    "marital_status": "divorced",
}


def test_persona_line_fixed_order_and_skips_blanks() -> None:
    shuffled = dict(reversed(list(FULL.items())))
    assert vf.persona_line(shuffled) == (
        "40-49, female, East Midlands, Degree or other higher education, working, White, divorced"
    )
    thin = {**FULL, "ethnicity": None, "marital_status": ""}
    line = vf.persona_line(thin)
    assert "None" not in line and "null" not in line and not line.endswith(", ")
    assert line == "40-49, female, East Midlands, Degree or other higher education, working"


@pytest.mark.parametrize(
    ("age", "band"),
    [
        (17, None),
        (18, "18-29"),
        (29, "18-29"),
        (30, "30-39"),
        (69, "60-69"),
        (70, "70+"),
        (95, "70+"),
    ],
)
def test_age_band_edges(age: int, band: str | None) -> None:
    assert vf.age_band(age, XW["age_band"]["bands"]) == band


def test_profile_facts_map_and_unknown_labels_stay_blank() -> None:
    facts = {
        "Age": {"value": "47"},
        "Sex": {"value": "Female"},
        "Ethnicity": {"value": "Indian (Asian or Asian British)"},
        "Region": {"value": "London"},
        "Work": {"value": "Paid employment(ft/pt)"},
        "Qualification": {"value": "Other higher degree"},
        "Marital status": {"value": "Living as couple"},
    }
    assert vf.persona_from_profile(facts, XW) == {
        "age_band": "40-49",
        "gender": "female",
        "region": "London",
        "education": "Degree or other higher education",
        "work": "working",
        "ethnicity": "Asian",
        "marital_status": "living with partner",
    }
    # A label the crosswalk does not know is a blank, never a guess.
    odd = {**facts, "Work": {"value": "Astronaut"}, "Region": {"value": "Atlantis"}}
    p = vf.persona_from_profile(odd, XW)
    assert p["work"] is None and p["region"] is None


def test_label_match_ignores_case() -> None:
    assert vf.persona_from_profile({"Work": {"value": "retired"}}, XW)["work"] == "retired"


@pytest.mark.slow
@pytest.mark.skipif(not PROFILES, reason="profiles not built")
def test_every_built_profile_maps_every_fact() -> None:
    for f in PROFILES:
        p = vf.persona_from_profile(json.loads(f.read_text())["facts"], XW)
        missing = [k for k, v in p.items() if v is None]
        assert not missing, f"{f.name}: {missing}"


def test_relabel_speakers_in_order_of_appearance() -> None:
    prior = (
        "[...]\nS0235: hello\nUNKMULTI: [laughs]\nS0198: oh\nS0235: right\nnot a turn: kept as is"
    )
    assert vf.relabel_speakers(prior) == [
        "[...]",
        "Speaker 1: hello",
        "Speaker 2: [laughs]",
        "Speaker 3: oh",
        "Speaker 1: right",
        "not a turn: kept as is",
    ]
    assert vf.relabel_speakers("") == []


def test_no_corpus_code_reaches_a_prompt() -> None:
    row = {
        "source": "bnc",
        "persona": FULL,
        "register": "spoken",
        "context": "at home with close family or friends",
        "prior": "S0235: did you go in though\nUNKFEMALE: was it cold",
        "text": "no it was freezing",
        "bland": "No, it was very cold.",
    }
    seen = {}
    for seed in range(40):
        (e,) = vf.training_examples(row, random.Random(seed), NONE)
        assert "S0235" not in e["prompt"] and "UNK" not in e["prompt"]
        assert e["target"] == "no it was freezing"
        seen[e["task"]] = e["prompt"]
    assert seen["chat"].endswith("Speaker 2: was it cold\nTask: reply")
    assert seen["restyle"].endswith("Frontier version: No, it was very cold.\nTask: restyle")


def test_each_bnc_row_gives_one_example_mostly_restyle() -> None:
    row = {
        "source": "bnc",
        "persona": FULL,
        "register": "spoken",
        "context": "c",
        "prior": "",
        "text": "t",
        "bland": "T.",
    }
    rng = random.Random(3)
    tasks = [e["task"] for _ in range(5000) for e in vf.training_examples(row, rng, NONE)]
    assert len(tasks) == 5000
    assert 0.67 < tasks.count("restyle") / len(tasks) < 0.73


def test_bnc_row_without_bland_gives_chat_only() -> None:
    row = {
        "source": "bnc",
        "persona": FULL,
        "register": "spoken",
        "context": "c",
        "prior": "",
        "text": "t",
    }
    exs = vf.training_examples(row, random.Random(0), NONE)
    assert [e["task"] for e in exs] == ["chat"]
    assert "Conversation:" not in exs[0]["prompt"]


def test_bes_quote_explains_with_answer_and_writes_without() -> None:
    base = {
        "source": "bes",
        "persona": FULL,
        "register": "written",
        "context": "Q?",
        "prior": "",
        "text": "t",
    }
    with_answer = vf.training_examples({**base, "answer": "Conservative"}, random.Random(0), NONE)[
        0
    ]
    assert with_answer["prompt"].endswith("Question: Q?\nAnswer: Conservative\nTask: explain")
    without = vf.training_examples(base, random.Random(0), NONE)[0]
    assert without["prompt"].endswith("Question: Q?\nTask: write")


def test_runtime_quote_has_the_trained_shape() -> None:
    bes = vf.quote_prompt(FULL, "Q?", "Yes")
    run = vf.runtime_quote_prompt(FULL, "You are shown a new product.", "Q?", "Yes")
    # Same lines in the same order; only the question text differs.
    assert [ln.split(":")[0] for ln in bes.split("\n")] == [
        ln.split(":")[0] for ln in run.split("\n") if not ln.startswith("Q?")
    ]


def test_dropout_blanks_only_filled_fields_and_rate_zero_is_identity() -> None:
    assert vf.drop_fields(FULL, NONE, random.Random(1)) == FULL
    # A draw that would blank everything keeps the persona whole (never an empty Persona line).
    assert vf.drop_fields(FULL, dict.fromkeys(FULL, 1.0), random.Random(1)) == FULL
    one = {"age_band": "40-49"}
    assert vf.drop_fields(one, {"age_band": 1.0}, random.Random(1)) == one
    some = vf.drop_fields(FULL, {"ethnicity": 1.0}, random.Random(1))
    assert some["ethnicity"] is None and some["age_band"] == "40-49"
    thin = {**FULL, "ethnicity": None}
    assert vf.drop_fields(thin, NONE, random.Random(1))["ethnicity"] is None


def test_dropout_rates_are_higher_for_bes_only_fields_on_bes_rows() -> None:
    bes, bnc = vf.dropout_rates("bes"), vf.dropout_rates("bnc")
    assert bes["ethnicity"] == bes["marital_status"] == 0.30
    assert bes["age_band"] == bnc["ethnicity"] == bnc["region"] == 0.10
    # Over many BES rows, ethnicity is dropped about three times as often as age band.
    rng = random.Random(7)
    kept = [vf.drop_fields(FULL, bes, rng) for _ in range(20000)]
    eth = sum(p["ethnicity"] is None for p in kept) / len(kept)
    age = sum(p["age_band"] is None for p in kept) / len(kept)
    assert 0.28 < eth < 0.32 and 0.08 < age < 0.12


def test_runtime_chat_uses_the_chosen_setting_and_default() -> None:
    conv = ["Speaker 1: hello, how are you?"]
    default = vf.runtime_chat_prompt(FULL, conv)
    assert "Context: talking with a stranger\n" in default and "Register: spoken" in default
    chosen = vf.runtime_chat_prompt(FULL, conv, setting="with colleagues", topic="the new rota")
    assert "Context: with colleagues; the new rota\n" in chosen
    assert chosen.endswith("Speaker 1: hello, how are you?\nTask: reply")


def test_runtime_restyle_has_the_trained_restyle_shape() -> None:
    conv = ["Speaker 1: what do you think about the NHS?"]
    run = vf.runtime_restyle_prompt(FULL, conv, "I think it is underfunded.", topic="the NHS")
    chat_persona = {**FULL, "ethnicity": None, "marital_status": None}
    trained = vf.restyle_prompt(
        chat_persona,
        "talking with a stranger; the NHS",
        conv,
        "I think it is underfunded.",
        "spoken",
    )
    assert run == trained
    assert run.endswith("Frontier version: I think it is underfunded.\nTask: restyle")


def test_runtime_chat_never_carries_the_fields_speech_data_lacks_but_quotes_do() -> None:
    conv = ["Speaker 1: hello"]
    for p in (vf.runtime_chat_prompt(FULL, conv), vf.runtime_restyle_prompt(FULL, conv, "Hi.")):
        block = p.split("\nRegister: ")[0]
        assert "White" not in block and "Divorced" not in block
        assert block.startswith("Persona:\nAge: 40-49\nSex: Female\nRegion: East Midlands")
    quote = vf.runtime_quote_prompt(FULL, "", "Q?", "Yes").split("\nRegister: ")[0]
    assert "Ethnicity: White" in quote and "Marital status: Divorced" in quote


def test_persona_block_labels_order_and_blanks() -> None:
    """voice-v4: the experiment persona's layout, one labelled line per filled field."""
    shuffled = dict(reversed(list(FULL.items())))
    assert vf.persona_block(shuffled) == [
        "Persona:",
        "Age: 40-49",
        "Sex: Female",
        "Ethnicity: White",
        "Region: East Midlands",
        "Education: Degree or other higher education",
        "Employment: Working",
        "Marital status: Divorced",
    ]
    thin = {**FULL, "ethnicity": None, "marital_status": "", "work": None}
    block = vf.persona_block(thin)
    assert not any("None" in x or x.endswith(": ") for x in block)
    assert [x.split(":")[0] for x in block] == ["Persona", "Age", "Sex", "Region", "Education"]
    assert vf.persona_block({}) == ["Persona:"]


def test_persona_labels_match_the_experiment_renderer() -> None:
    """The labels and their order are render.py's, so the app renders one profile the same
    way for both models. voice_format.py ships alone, so it cannot import render.py."""
    from micromotives_datasets.persona.render import _FIELDS

    order = [label for _, label in _FIELDS]
    labels = [label for _, label in vf.PERSONA_LABELS]
    assert set(labels) <= set(order)
    assert labels == sorted(labels, key=order.index)
    assert {f for f, _ in vf.PERSONA_LABELS} == set(vf.PERSONA_FIELDS)


def test_every_prompt_kind_opens_with_the_persona_block() -> None:
    conv = ["Speaker 1: hello"]
    prompts = [
        vf.chat_prompt(FULL, "at home", conv),
        vf.restyle_prompt(FULL, "at home", conv, "Hi.", "spoken"),
        vf.quote_prompt(FULL, "Q?", "Yes"),
        vf.quote_prompt(FULL, "Q?", None),
    ]
    for p in prompts:
        assert p.startswith("\n".join(vf.persona_block(FULL)) + "\nRegister: ")


def test_frontier_user_message_leads_with_the_full_persona() -> None:
    """rich, 4 Dec 2026: the plain-text writer sees the persona, as the run-time content
    step does. Full persona, before dropout; empty persona refused."""
    msg = vf.frontier_user_message(FULL, ["Speaker 1: hiya"], "erm yeah I went")
    lines = msg.split("\n")
    assert lines[0] == f"Persona: {vf.persona_line(FULL)}"
    assert lines[1] == ""
    assert "Earlier conversation (for understanding only):" in lines
    assert lines[-2:] == ["What this person said:", "erm yeah I went"]
    no_prior = vf.frontier_user_message(FULL, [], "yeah").split("\n")
    assert no_prior == [f"Persona: {vf.persona_line(FULL)}", "", "What this person said:", "yeah"]
    with pytest.raises(AssertionError):
        vf.frontier_user_message(dict.fromkeys(vf.PERSONA_FIELDS), [], "yeah")


def test_plain_instruction_says_not_to_write_in_their_style() -> None:
    assert "not in their style" in vf.FRONTIER_SYSTEM_PROMPT
    assert "add nothing from the persona" in vf.FRONTIER_SYSTEM_PROMPT
