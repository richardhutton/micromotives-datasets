"""The voice model's prompt formats: one definition for training and for run time.

docs/VOICE_FORMAT.md describes these in words. The export that writes the training examples
and whatever calls the voice model at run time (micromotives-service) must both build prompts
with these functions, so the model is never given a prompt in a form it did not learn. A
second implementation elsewhere would drift silently; that is the reason this file ships with
the dataset.

Two prompt shapes (voice-v6, rich, 7 Dec 2026):

- **speak** (BNC, and chat at run time): persona, register, context, the frontier version,
  ``Task: speak``. No earlier conversation: in the app the voice model gets only the frontier
  model's last answer. Every BNC row with a frontier version gives one example; rows without
  one give none.
- **quote** (BES, and run-time quotes): persona, register, the question, the person's answer
  where there is one, ``Task: explain``; ``Task: write`` when there is no closed answer.
"""

from __future__ import annotations

import json
import random
import re
from pathlib import Path
from typing import Any

CROSSWALK_PATH = (
    Path(__file__).resolve().parents[2] / "data" / "catalog" / "voice_persona_crosswalk.json"
)

# Fixed order of the persona line. Blanks are skipped, never printed as "null".
PERSONA_FIELDS = (
    "age_band",
    "gender",
    "region",
    "education",
    "work",
    "ethnicity",
    "marital_status",
)

# Run-time settings (rich, 2 Dec 2026). Voice changes with who you are talking to, so the chat
# setting is chosen by the app for each conversation; this is the default for a user chatting
# with a profile.
CHAT_REGISTER = "spoken"
QUOTE_REGISTER = "written"
CHAT_CONTEXT = "talking with a stranger"

_SPEAKER_CODE = re.compile(r"^(S\d{4}|UNK[A-Z]*)$")
CUT = "[...]"

# The line in speak prompts that holds the frontier model's version of what the person said
# (voice-v5; called "Plain:" up to v4, renamed by rich on 7 Dec 2026 as confusing).
FRONTIER_LABEL = "Frontier version:"


def load_crosswalk(path: Path = CROSSWALK_PATH) -> dict[str, Any]:
    return dict(json.loads(path.read_text(encoding="utf-8")))


# --------------------------------------------------------------------------
# persona
# --------------------------------------------------------------------------


def persona_line(persona: dict[str, Any]) -> str:
    """The persona as one line, fields in a fixed order, blanks skipped. Only Haiku's message
    uses it (frontier_user_message): every frontier version was written from this line."""
    return ", ".join(str(persona[f]) for f in PERSONA_FIELDS if persona.get(f))


# The persona in training and run-time prompts, laid out like the experiment persona
# (persona/render.py): one "Label: value" line per field, in render.py's order and with its
# labels, blanks skipped (voice-v4; micromotives-training request, rich, 7 Dec 2026). Labels are
# the ones the Innovation Panel experiment rows use (sex, employment), so one profile reads the
# same way to both models apart from the age band. This file ships without the package, so the
# table is written out here; tests/test_voice_format.py checks it against render.py.
PERSONA_LABELS = (
    ("age_band", "Age"),
    ("gender", "Sex"),
    ("ethnicity", "Ethnicity"),
    ("region", "Region"),
    ("education", "Education"),
    ("work", "Employment"),
    ("marital_status", "Marital status"),
)


def persona_block(persona: dict[str, Any]) -> list[str]:
    """ "Persona:" then one "Label: value" line per filled field. Values keep the crosswalk's
    words with the first letter capitalised, as the panel's own labels are ("Male")."""
    lines = ["Persona:"]
    for field, label in PERSONA_LABELS:
        value = persona.get(field)
        if value:
            text = str(value)
            lines.append(f"{label}: {text[:1].upper()}{text[1:]}")
    return lines


def age_band(age: int, bands: list[str]) -> str | None:
    """An exact age as one of the unified bands; None under 18."""
    if age < 18:
        return None
    for band in bands[:-1]:
        lo, hi = (int(x) for x in band.split("-"))
        if lo <= age <= hi:
            return band
    return bands[-1]


def _by_label(table: dict[str, str], label: str | None) -> str | None:
    if not label:
        return None
    wanted = label.strip().lower()
    return next((v for k, v in table.items() if k.strip().lower() == wanted), None)


def persona_from_profile(facts: dict[str, Any], xw: dict[str, Any] | None = None) -> dict[str, Any]:
    """An Innovation Panel profile's facts in the voice model's persona scheme.

    `facts` is a profile's "facts" block (data/profiles/panel/ip_*.json): each value is the
    panel's label, e.g. {"Work": {"value": "Paid employment(ft/pt)", ...}}. A label the
    crosswalk does not know becomes a blank, never a guess.
    """
    xw = xw or load_crosswalk()

    def val(name: str) -> str | None:
        f = facts.get(name)
        return f.get("value") if isinstance(f, dict) else f

    age = val("Age")
    region = val("Region")
    return {
        "age_band": age_band(int(age), xw["age_band"]["bands"]) if age else None,
        "gender": _by_label(xw["gender"]["ip_sex_labels"], val("Sex")),
        "region": region if region in xw["region"]["regions"] else None,
        "education": _by_label(xw["education"]["ip_hiqual_dv_labels"], val("Qualification")),
        "work": _by_label(xw["work"]["ip_jbstat_labels"], val("Work")),
        "ethnicity": _by_label(xw["ethnicity"]["ip_racel_dv_labels"], val("Ethnicity")),
        "marital_status": _by_label(
            xw["marital_status"]["ip_mastat_dv_labels"], val("Marital status")
        ),
    }


# Field dropout rates (rich, 2 Dec 2026). BNC never records ethnicity or marital status while
# BES and the profiles always do, so on BES rows those two are dropped often enough that having
# them stops meaning "written BES answer". Every other field is dropped lightly everywhere, as
# practice for real personas with a gap. Checked after training: the same profile with and
# without the two fields should give the same style; if not, raise the BES rate.
DROPOUT_BES_ONLY_FIELDS = 0.30
DROPOUT_OTHER = 0.10
BES_ONLY_FIELDS = ("ethnicity", "marital_status")


def dropout_rates(source: str) -> dict[str, float]:
    return {
        f: DROPOUT_BES_ONLY_FIELDS if source == "bes" and f in BES_ONLY_FIELDS else DROPOUT_OTHER
        for f in PERSONA_FIELDS
    }


def drop_fields(
    persona: dict[str, Any], rates: dict[str, float], rng: random.Random
) -> dict[str, Any]:
    """Field dropout for training: blank each filled field with its own probability. A draw
    that would blank every filled field keeps the persona whole: a run-time persona is never
    empty, so the model should never meet an empty one."""
    out = {k: (None if v and rng.random() < rates.get(k, 0.0) else v) for k, v in persona.items()}
    return out if any(out.values()) or not any(persona.values()) else dict(persona)


# --------------------------------------------------------------------------
# conversation
# --------------------------------------------------------------------------


def relabel_speakers(prior: str) -> list[str]:
    """BNC `prior` lines with corpus codes replaced by "Speaker 1", "Speaker 2"... in order of
    first appearance. At run time the user is simply "Speaker 1", so no corpus code ever
    reaches a prompt. The cut marker `[...]` is kept as its own line.
    """
    names: dict[str, str] = {}
    out = []
    for line in prior.split("\n") if prior else []:
        if line == CUT:
            out.append(CUT)
            continue
        code, sep, text = line.partition(": ")
        if sep and _SPEAKER_CODE.match(code):
            names.setdefault(code, f"Speaker {len(names) + 1}")
            out.append(f"{names[code]}: {text}")
        else:
            out.append(line)
    return out


def _head(persona: dict[str, Any], register: str) -> list[str]:
    return [*persona_block(persona), f"Register: {register}"]


def one_line(text: str) -> str:
    """A question as one line, for the Context line (some BES questions have two parts)."""
    return " ".join(text.split())


def speak_prompt(
    persona: dict[str, Any], context: str, frontier_version: str, register: str = CHAT_REGISTER
) -> str:
    """Persona, register, context and the frontier version; the target is what the person
    actually said. The same shape at run time, with the frontier model's answer as the
    frontier version (runtime_speak_prompt)."""
    lines = [*_head(persona, register), f"Context: {context}"]
    lines += [f"{FRONTIER_LABEL} {frontier_version}", "Task: speak"]
    return "\n".join(lines)


def quote_prompt(
    persona: dict[str, Any], question: str, answer: str | None, register: str = QUOTE_REGISTER
) -> str:
    """BES rows and run-time quotes. With an answer, the task is to explain it; without one
    (most important issue), the task is to answer in their own words."""
    lines = [*_head(persona, register), f"Question: {question}"]
    if answer:
        lines += [f"Answer: {answer}", "Task: explain"]
    else:
        lines.append("Task: write")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# training examples from dataset rows
# --------------------------------------------------------------------------


def training_examples(
    row: dict[str, Any], rng: random.Random, rates: dict[str, float] | None = None
) -> list[dict[str, str]]:
    """The examples one dataset row produces: for BNC, one speak example when the row has a
    frontier version (`bland` in the row files) and none otherwise; for BES, one quote, plus
    one written speak example when the row has a frontier version (voice-v6: the question is
    the context, the register `written`). The target is always the person's own words. Field
    dropout is the first draw from `rng`, as in every version since v1, so a row keeps the
    same persona fields across versions; a BES row's two examples share them."""
    rates = dropout_rates(row["source"]) if rates is None else rates
    persona = drop_fields(row["persona"], rates, rng)
    if row["source"] == "bnc":
        if not row.get("bland"):
            return []
        prompt = speak_prompt(persona, row["context"], row["bland"], row["register"])
        out = [{"task": "speak", "prompt": prompt}]
    else:
        out = [
            {
                "task": "quote",
                "prompt": quote_prompt(persona, row["context"], row.get("answer"), row["register"]),
            }
        ]
        if row.get("bland"):
            context = one_line(row["context"])
            prompt = speak_prompt(persona, context, row["bland"], row["register"])
            out.append({"task": "speak", "prompt": prompt})
    for ex in out:
        ex["target"] = row["text"]
    return out


def runtime_quote_prompt(persona: dict[str, Any], condition: str, outcome: str, answer: str) -> str:
    """A run-time quote: the experiment's condition and outcome stand where BES has its
    question, and the experiment model's answer where BES has the person's closed answer."""
    question = f"{condition.strip()}\n{outcome.strip()}" if condition.strip() else outcome.strip()
    return quote_prompt(persona, question, answer, QUOTE_REGISTER)


# "Only return one of 1 or 2, nothing else." and the like: the experiment model's answer
# instruction, which ends every experiment outcome. Never part of the question a person saw.
_ANSWER_INSTRUCTION = re.compile(r"\s*(Options:.*)?\s*Only return\b.*$", re.S)


def experiment_question(outcome: str) -> str:
    """An experiment outcome as the question a person was asked: the answer instruction for
    the experiment model removed, on one line."""
    return one_line(_ANSWER_INSTRUCTION.sub("", outcome))


def runtime_written_speak_prompt(
    persona: dict[str, Any], question: str, frontier_reason: str
) -> str:
    """A quote for an experiment answer (voice-v6, rich, 7 Dec 2026). The experiment model has
    answered; the frontier model, given the scenario, the question, the options, that answer
    and the persona, wrote the reason in plain English (FRONTIER_QUOTE_STYLE). The voice model
    turns that reason into the person's own written words: the same speak task as chat, with
    the written register and the question as the context, as the BES speak examples are
    trained. `question` is the outcome as the person saw it (experiment_question)."""
    return speak_prompt(persona, one_line(question), frontier_reason, QUOTE_REGISTER)


# Chat at run time leaves out the two fields the speech data never has (rich, 3 Dec 2026).
# BNC records neither ethnicity nor marital status, so in training they only ever appear on
# written BES rows; a speak prompt carrying them would pull the reply towards survey style.
# Quotes keep them: that is the job the BES rows train.
CHAT_OMITS = BES_ONLY_FIELDS


def _for_chat(persona: dict[str, Any]) -> dict[str, Any]:
    return {k: (None if k in CHAT_OMITS else v) for k, v in persona.items()}


def runtime_speak_prompt(
    persona: dict[str, Any],
    frontier_answer: str,
    setting: str = CHAT_CONTEXT,
    topic: str | None = None,
) -> str:
    """Chat at run time. The frontier model has answered the chat as the profile, in the style
    of FRONTIER_CHAT_STYLE; its last answer goes here as the frontier version, and the voice
    model says it the way this person would. Nothing else from the chat goes in: the app keeps
    the frontier model's own answers as the chat history and shows the user the voiced ones
    (rich, 7 Dec 2026). The app picks `setting` (default: talking with a stranger); the topic,
    when known, follows it as in training ("setting; topic")."""
    context = f"{setting}; {topic}" if topic else setting
    return speak_prompt(_for_chat(persona), context, frontier_answer, CHAT_REGISTER)


# The style rules for the app's frontier model (rich, 7 Dec 2026). Its chat answers become the
# voice model's frontier version, so they must read like the frontier versions in training:
# the same rules as FRONTIER_SYSTEM_PROMPT, put as an instruction for writing an answer rather
# than for rewriting speech. The app ends its chat prompt with this text.
FRONTIER_CHAT_STYLE = "\n".join(
    [
        "Write your answer in plain, neutral standard English.",
        "",
        "- Write complete sentences, but no longer than needed.",
        "- No fillers, slang, dialect spellings or swearing, and no sound markers such as"
        " [laughs].",
        "- No exclamations, reactions or backchannel (oh, ah, wow, right, yeah).",
        "- Don't add politeness, hedges or explanation.",
        "- No lists, headings or formatting: only what this person would say.",
    ]
)

# The same for a quote (voice-v6, rich, 7 Dec 2026): the frontier model is given the scenario,
# the question, the options, the experiment model's answer and the persona, and writes the
# reason for that answer. Its reason becomes the frontier version of a written speak prompt
# (runtime_written_speak_prompt), so it must read like the BES frontier versions in training.
FRONTIER_QUOTE_STYLE = "\n".join(
    [
        "Write, in this person's place, the reason for the answer they gave, as a short answer"
        " to the question in plain, neutral standard English.",
        "",
        "- Give the reason for the answer that was given; don't change it or weigh it up.",
        "- Write complete sentences, but no longer than needed: one to three is usual.",
        "- No slang, dialect spellings, shorthand or swearing, and no capitals for emphasis.",
        "- Don't add politeness, hedges or explanation, and don't repeat the question.",
        "- No lists, headings or formatting: only what this person would write.",
    ]
)


# --------------------------------------------------------------------------
# the frontier version: the prompt Haiku is given to write it from real speech
# --------------------------------------------------------------------------

# Haiku writes every frontier version; Sonnet redoes the ones that fail the checks. Swearing
# is neutralised so the voice model learns to put it back for people who swear (rich: "it's
# part of English life"). Placeholders are kept (rich). The app's frontier model does not use
# this prompt (it answers a chat rather than rewriting speech); it ends its chat prompt with
# FRONTIER_CHAT_STYLE, the same rules put as an instruction for writing an answer.
FRONTIER_MODEL = "claude-haiku-5-5"
FRONTIER_FALLBACK_MODEL = "claude-sonnet-5-5"  # only for pairs that fail the meaning check

# One bullet per line; the exact text sent is "\n".join(...), so wrapping here changes nothing.
FRONTIER_SYSTEM_PROMPT = "\n".join(
    [
        "Rewrite what this person said as plain, neutral standard English.",
        "",
        "- Keep every point they make, in the order they make it. Add nothing, drop nothing,"
        " and don't summarise.",
        "- Keep their perspective: first person stays first person, and questions stay questions.",
        "- Remove what belongs to how they spoke, not what they meant: fillers (erm, like,"
        " you know), false starts, repeated words, dialect spellings, slang and swearing"
        " (replace with a neutral word of the same meaning), and sound markers such as"
        " [laughs].",
        "- Exclamations, reactions and backchannel (oh, ah, wow, yay, oh no, oh dear, right,"
        " yeah, Jesus or God as an exclamation) are how they spoke. Drop them, unless one is"
        " an answer the listener needs (a yes or no that answers a question): write that"
        " plainly, once.",
        "- Keep placeholders for removed personal details exactly as written: [name], [place],"
        " [number], [address], [email], [date], [detail].",
        "- Use the persona to understand what they meant. Write in plain, neutral English,"
        " not in their style, and add nothing from the persona that they did not say.",
        "- Use the earlier conversation only to understand what they meant. Never bring in"
        " anything that only someone else said.",
        "- Write complete sentences, but no longer than needed. Don't add politeness, hedges"
        " or explanation.",
        "- If part of what they said is too fragmentary to follow, keep its content as plainly"
        " as possible rather than guess.",
    ]
)

FRONTIER_TOPIC_PROMPT = (
    "Also give the topic of this stretch: at most six words naming what it is about, "
    "taken from what was said."
)


FRONTIER_TOOL = {
    "name": "plain_version",
    "description": "Return the plain-English version of what the person said.",
    "input_schema": {
        "type": "object",
        "properties": {
            "bland": {"type": "string", "description": "The plain-English version."},
            "topic": {
                "type": "string",
                "description": "At most six words naming what the stretch is about.",
            },
        },
        "required": ["bland", "topic"],
    },
}


def frontier_user_message(persona: dict[str, Any], conversation: list[str], said: str) -> str:
    """The user message Haiku gets to write a frontier version: the speaker's persona (full,
    before any dropout; rich, 4 Dec 2026), the earlier conversation (already "Speaker N: …"
    lines, for understanding only; the voice model never sees it) and what this person said.

    The persona is the same labelled block the voice model gets (persona_block; voice-v6,
    rich, 7 Dec 2026). Frontier versions up to v5 were written from the one-line form
    (persona_line), which this replaced; those are kept as they are."""
    block = persona_block(persona)
    assert len(block) > 1, "frontier_user_message needs a persona"
    parts = [*block, ""]
    if conversation:
        parts += ["Earlier conversation (for understanding only):", *conversation, ""]
    parts += ["What this person said:", said]
    return "\n".join(parts)


# --------------------------------------------------------------------------
# the frontier version of a written BES answer (voice-v6, rich, 7 Dec 2026)
# --------------------------------------------------------------------------

# The speech prompt's rules, put for writing: what belongs to how the person wrote
# (misspellings, capitals, punctuation, shorthand) goes, as fillers and false starts go from
# speech; the question and their closed answer stand where the earlier conversation stands, for
# understanding only. No topic: the question is the context.
FRONTIER_WRITTEN_SYSTEM_PROMPT = "\n".join(
    [
        "Rewrite what this person wrote as plain, neutral standard English.",
        "",
        "- Keep every point they make, in the order they make it. Add nothing, drop nothing,"
        " and don't summarise.",
        "- Keep their perspective: first person stays first person, and questions stay questions.",
        "- Remove what belongs to how they wrote, not what they meant: misspellings, capitals"
        " used for emphasis or throughout, missing or excess punctuation, shorthand and"
        " abbreviations (tbh, govt, imo), dialect spellings, slang and swearing (replace with a"
        " neutral word of the same meaning).",
        "- Keep placeholders for removed personal details exactly as written: [name], [place],"
        " [number], [address], [email], [date], [detail].",
        "- Use the persona to understand what they meant. Write in plain, neutral English,"
        " not in their style, and add nothing from the persona that they did not write.",
        "- Use the question, and their answer to it where there is one, only to understand"
        " what they meant. Never bring in anything from them that the person did not write.",
        "- Write complete sentences, but no longer than needed. Don't add politeness, hedges"
        " or explanation.",
        "- If part of what they wrote is too fragmentary to follow, keep its content as"
        " plainly as possible rather than guess.",
    ]
)

# Same tool name and field as the speech tool (`bland` is the name the batches were sent
# with); no topic.
FRONTIER_WRITTEN_TOOL = {
    "name": "plain_version",
    "description": "Return the plain-English version of what the person wrote.",
    "input_schema": {
        "type": "object",
        "properties": {
            "bland": {"type": "string", "description": "The plain-English version."},
        },
        "required": ["bland"],
    },
}


def frontier_written_message(
    persona: dict[str, Any], question: str, answer: str | None, wrote: str
) -> str:
    """The user message Haiku gets for a BES answer: the persona block (full, before dropout),
    the question and their closed answer (for understanding only) and what they wrote."""
    block = persona_block(persona)
    assert len(block) > 1, "frontier_written_message needs a persona"
    parts = [*block, "", "Question they were answering (for understanding only):", question]
    if answer:
        parts.append(f"Their answer to it: {answer}")
    parts += ["", "What this person wrote:", wrote]
    return "\n".join(parts)
