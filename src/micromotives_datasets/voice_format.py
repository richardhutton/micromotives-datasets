"""The voice model's prompt formats: one definition for training and for run time.

docs/VOICE_FORMAT.md describes these in words. The export that writes the training examples
and whatever calls the voice model at run time (micromotives-service) must both build prompts
with these functions, so the model is never given a prompt in a form it did not learn. A
second implementation elsewhere would drift silently; that is the reason this file ships with
the dataset.

Three prompt shapes:

- **chat** (BNC generate, and chat at run time): persona, register, context, the conversation
  so far, ``Task: reply``.
- **restyle** (BNC only): the same, plus the plain line, ``Task: restyle``. Each BNC row
  gives one example, restyle or chat (``RESTYLE_SHARE``).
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

# The line in restyle prompts that holds the frontier model's version of what the person said
# (voice-v5; called "Plain:" up to v4, renamed by rich on 7 Dec 2026 as confusing).
FRONTIER_LABEL = "Frontier version:"


def load_crosswalk(path: Path = CROSSWALK_PATH) -> dict[str, Any]:
    return dict(json.loads(path.read_text(encoding="utf-8")))


# --------------------------------------------------------------------------
# persona
# --------------------------------------------------------------------------


def persona_line(persona: dict[str, Any]) -> str:
    """The persona as one line, fields in a fixed order, blanks skipped. Only the plain-English
    step uses it (frontier_user_message): the v3 bland lines were written from this line."""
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


def chat_prompt(
    persona: dict[str, Any], context: str, conversation: list[str], register: str = CHAT_REGISTER
) -> str:
    """Persona, register, context, the conversation so far (already "Speaker N: …" lines)."""
    lines = [*_head(persona, register), f"Context: {context}"]
    if conversation:
        lines += ["Conversation:", *conversation]
    lines.append("Task: reply")
    return "\n".join(lines)


def restyle_prompt(
    persona: dict[str, Any], context: str, conversation: list[str], plain: str, register: str
) -> str:
    lines = chat_prompt(persona, context, conversation, register).split("\n")[:-1]
    return "\n".join([*lines, f"{FRONTIER_LABEL} {plain}", "Task: restyle"])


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


# Each BNC row gives ONE example (rich, 2 Dec 2026): giving both chat and restyle would train
# on every stretch twice and tip the word balance to about 73% speech. Restyle is the main chat
# path at run time, so it takes most rows; chat without a plain line stays for small talk.
RESTYLE_SHARE = 0.7


def training_examples(
    row: dict[str, Any], rng: random.Random, rates: dict[str, float] | None = None
) -> list[dict[str, str]]:
    """The example one dataset row produces: for BNC, restyle (with probability
    RESTYLE_SHARE, when the row has a bland line) or else chat; for BES, quote. The target is
    always the person's own words."""
    rates = dropout_rates(row["source"]) if rates is None else rates
    persona = drop_fields(row["persona"], rates, rng)
    if row["source"] == "bnc":
        conv = relabel_speakers(row["prior"])
        restyle = rng.random() < RESTYLE_SHARE
        if row.get("bland") and restyle:
            out = [
                {
                    "task": "restyle",
                    "prompt": restyle_prompt(
                        persona, row["context"], conv, row["bland"], row["register"]
                    ),
                }
            ]
        else:
            out = [
                {
                    "task": "chat",
                    "prompt": chat_prompt(persona, row["context"], conv, row["register"]),
                }
            ]
    else:
        out = [
            {
                "task": "quote",
                "prompt": quote_prompt(persona, row["context"], row.get("answer"), row["register"]),
            }
        ]
    for ex in out:
        ex["target"] = row["text"]
    return out


def runtime_quote_prompt(persona: dict[str, Any], condition: str, outcome: str, answer: str) -> str:
    """A run-time quote: the experiment's condition and outcome stand where BES has its
    question, and the experiment model's answer where BES has the person's closed answer."""
    question = f"{condition.strip()}\n{outcome.strip()}" if condition.strip() else outcome.strip()
    return quote_prompt(persona, question, answer, QUOTE_REGISTER)


# Chat at run time leaves out the two fields the speech data never has (rich, 3 Dec 2026).
# BNC records neither ethnicity nor marital status, so in training they only ever appear on
# written BES rows; a chat prompt carrying them would pull the reply towards survey style.
# Quotes keep them: that is the job the BES rows train.
CHAT_OMITS = BES_ONLY_FIELDS


def _for_chat(persona: dict[str, Any]) -> dict[str, Any]:
    return {k: (None if k in CHAT_OMITS else v) for k, v in persona.items()}


def runtime_chat_prompt(
    persona: dict[str, Any],
    conversation: list[str],
    setting: str = CHAT_CONTEXT,
    topic: str | None = None,
) -> str:
    """Chat at run time. `conversation` is "Speaker N: …" lines with the user as Speaker 1.
    The app picks `setting` for the conversation (default: talking with a stranger); the topic,
    when known, follows it as in training ("setting; topic")."""
    context = f"{setting}; {topic}" if topic else setting
    return chat_prompt(_for_chat(persona), context, conversation, CHAT_REGISTER)


def runtime_restyle_prompt(
    persona: dict[str, Any],
    conversation: list[str],
    plain: str,
    setting: str = CHAT_CONTEXT,
    topic: str | None = None,
) -> str:
    """Chat at run time, step two. The content step (a model that knows the profile's real
    answers) has decided WHAT the person says, in plain English; this asks the voice model to
    say it the way they would. Same shape as the BNC restyle examples. `plain` must be written
    under the same instruction as the training bland lines (docs/VOICE_FORMAT.md)."""
    context = f"{setting}; {topic}" if topic else setting
    return restyle_prompt(_for_chat(persona), context, conversation, plain, CHAT_REGISTER)


# --------------------------------------------------------------------------
# the plain-English instruction: blanding in training AND the run-time content step
# --------------------------------------------------------------------------

# One instruction, one model, for both uses (rich, 2 Dec 2026), so the plain line the voice
# model gets at run time looks like the bland lines it trained on. Swearing is neutralised
# here so the voice model learns to put it back for people who swear (rich: "it's part of
# English life"). Placeholders are kept (rich).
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
    """The user message for the plain-English step: the speaker's persona (full, before any
    dropout), the earlier conversation (already "Speaker N: …" lines, for understanding only)
    and what this person said. The same shape serves the blanding pass and the run-time
    content step, which also knows the persona (rich, 4 Dec 2026)."""
    line = persona_line(persona)
    assert line, "frontier_user_message needs a persona"
    parts = [f"Persona: {line}", ""]
    if conversation:
        parts += ["Earlier conversation (for understanding only):", *conversation, ""]
    parts += ["What this person said:", said]
    return "\n".join(parts)
