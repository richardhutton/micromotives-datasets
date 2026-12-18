#!/usr/bin/env python3
"""Write recipes/images/osf_n3r5g_{ear,flu}.yaml: a fact box or the same numbers as text, for
antibiotics for children's ear infections or the flu jab for older adults (YouGov UK, 2019).

    uv run python scripts/gen_osf_n3r5g.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_n3r5g.py               # write the coded CSVs and both recipes
    uv run python scripts/gen_osf_n3r5g.py --check       # exit 1 if any output differs

Brick C, McDowell M & Freeman ALJ, "Risk communication in tables versus text: a registered
report randomized trial on 'fact boxes'", Royal Society Open Science 7 (2020) 190876; Stage 1
accepted in principle (the deposit's preprint). OSF project n3r5g, CC BY 4.0 (the node's
licence, read from the OSF API on 18 Dec 2026). Winton Centre for Risk and Evidence
Communication, University of Cambridge; fielded by YouGov to its UK panel.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_n3r5g/, gitignored; fetched from OSF n3r5g on 18 Dec 2026)
  questionnaire baseline.docx   the FIELDED YouGov script of Time 1 (variable names, routing
        `Cambridgesplit = random(1,4)`, page breaks and every word). The authority.
  questionnaire follow-up.docx  Time 2, a month later (read for scope only; not built).
  data.zip -> deposit/          factbox.sav (Time 1, 2,305 people), factbox2.sav (Time 2),
        the authors' baseline.Rmd and its knitted output ("baseline markdown output.html",
        the reference for tests/test_gen_osf_n3r5g.py), codebook.docx, free-text comments.
  fielded/                      the six pictures the survey hosted, fetched from the URLs the
        .sav records for every respondent (image_ear, image_earfactbox, ...). Four of them are
        byte-identical to the questionnaire's embedded pictures (asserted).

THE DESIGN (asserted in check_instrument and derive)
  2 topics x 2 formats, between subjects, one draw `Cambridgesplit` 1-4: 1 ear fact box, 2 ear
  text, 3 flu fact box, 4 flu text (module conditions `ear1 if Cambridgesplit==1`, ...). Built
  as ONE RECIPE PER TOPIC, because the topics ask different questions (different numbers,
  different decision), each with two arms: fact box (condition_num 0) and text (1).

WHAT WAS SHOWN, AND WHY THIS IS AN IMAGE EXPERIMENT
  Every arm opens with a photograph (ear: a crying child holding her ear; flu: an older woman
  with a tissue), so every arm is an image condition and both recipes live in recipes/images/.
  The fact box itself is a PICTURE of a table (docx rId5 / rId7 = fielded earfactbox.png /
  flufactbox.png), shown on the summary page and again on each of the three question pages;
  the text arm shows the same numbers as two paragraphs (Benefits, Harms) of HTML text.
  The survey also hosted two larger pictures (image_earfactboxtext, image_fluefactboxtext:
  the Stage 1 proposal's Figure 1, with a title, the "Assume..." paragraphs and a Sources
  line). No page of the fielded script shows them, and the fact-box page already prints the
  "Assume..." paragraphs as text, so showing them as well would have printed those twice;
  they are not built, and not catalogued. The proposal's text control also carried a title
  and Sources line; the fielded script's text arm has neither, and the script wins
  (CLAUDE.md, source authority).

THE CONDITION (both topics; every word the instrument's except where marked OURS)
  shared_context: the intro page's paragraph up to "Thank you for your help." Its last
  sentence, "First, please indicate your feelings towards the following health procedures.",
  leads into the attitude battery (flu vaccine, teeth cleaning, genetic testing, antibiotics;
  randomised order), which is not in the rows, so the sentence is dropped.
  Arm text: the photograph (<image>), the topic's scenario page (paragraphs split at the
  script's <br><br>), then the summary page: "Assume you found ...", "The numbers below are
  ...", "Based on this information, please answer some questions. ...", then
    fact box: OURS "The table:", the picture's words in quotation marks (text_in_image, cells
      in reading order joined by " / ") and the picture (<image>);
    text: the Benefits and Harms paragraphs.
  Dropped: "On the following pages, you will be shown this again and will answer questions
  about the content." (survey mechanics and a sequence signpost; CONVENTIONS). The script's
  "inner ear" and "middle ear" both stand as written. The summary is re-shown above every
  comprehension page (asserted identical), so the same condition is true for every outcome.

OUTCOMES (21 per topic; task_num in page order; identical wording in both arms, asserted)
  The decisional-conflict grid (3 rows) and the engagement grid (3 rows) are fielded with
  roworder=randomize: each person saw those rows in a random order that was not recorded. Each
  row is its own outcome and no row cites its position, so nothing in the rows depends on it.
  * Twelve comprehension questions (items 1-12, the authors' numbering), each on a page that
    re-shows the summary. THE RISKIEST JUDGEMENT: these are built as outcomes although each
    has a correct answer that can be read or worked out from the condition. They are not
    recall or attention checks (CONVENTIONS): the summary is on the same page, the test is the
    study's primary outcome (H1), and people get them wrong at rates that differ by format
    (authors: 84% correct with the ear fact box, 63% with the flu text), so a model that just
    reads off the answer scores badly; they measure how people read health statistics, the
    osf_rpynh and qprms precedent. Open number boxes ({open-int min=0 max=100} ear,
    max=1000 flu) are built 0-100 / 0-1000. Multiple choice: options 1-4 as labelled, "I
    don't know" (5) dropped as a non-answer; unordered (nominal, options enumerated in the
    question) except ear item 4 ("Almost none" .. "About three quarters"), which is ordered.
    The flu fact-box arm's item 8 was a free text box ({open}, c_flu_f8, a string in the
    .sav; the text arm's c_flu_t8x is open-int): an answer that is a whole number is built,
    anything else ("62 more", "71 compared to 9", "37/132", "not stated", "Don't know", "")
    is not, since one number cannot be read from it without interpreting it.
  * The decision ("The child should take antibiotics" .. "Unsure"), nominal 1-4: "Unsure" is
    one of the answers, the authors' own category (decision_unsure), so it is kept.
  * Decisional conflict, informed subscale (three statements, 1 "Strongly disagree" .. 7
    "Strongly agree"), stem + statement.
  * Engagement (three items, 1 "Not at all" .. 5 "Very much"), stem + item; reliability and
    trustworthiness (1 "Not at all" .. 5 "Very reliable" / "Very trustworthy"; the labels'
    "1 - " / "5 - " prefixes are the codes themselves and are not repeated).
  NOT BUILT: the attitude battery (before the summary, about the treatment being judged, so
  neither condition nor persona), the open comments, the Berlin numeracy puzzles and the
  status ladder and general health (after every outcome; health is the outcome's own domain),
  page timings, and the whole of Time 2 (decision again, then recall with no summary, then the
  comprehension test again with it): its rows would need a month-old stimulus narrated into
  the condition and its recall items are recall checks. Time 2 could be a later recipe.

WHO. All 2,305 consented Time 1 respondents (UCconsent 1 for all, asserted) except ID 913,
  who answered both the ear text module and the flu fact-box module (the authors' Rmd: "ID 913
  saw flu fact box and ear text. Technical error?"; they blank the ear answers and keep the flu
  ones). Which module came first is not recorded, so neither set of answers has a known
  condition; the person is dropped. Everyone else answered only their own arm's questions
  (asserted). participant_id is the .sav's ID.

PERSONA (YouGov profile, labels from the .sav's value labels, never typed): age (years, 18-89),
  gender, education (profile_education_level, scheme uk_yougov_18; 19 "Don't know" and 20
  "Prefer not to say" left absent), ethnicity (scheme uk_ons_detailed_2021; 19 "Prefer not to
  say" absent), region (the twelve GORs incl. Northern Ireland, scheme
  uk_ukhls_innovation_panel), social_grade (A-E, nrs_six), and as extra fields vote_2017
  (pastvote_2017; asked of 2017 voters; 9 "N/A" and 99 "Don't know" absent, 98 "Other" kept)
  and eu_referendum_vote (pastvote_EURef; 4 "Can't remember" absent, as the DEL recipes).
  YouGov weighting cells (bpcagegeneduc_w8 etc.) and the weight are not persona. No persona
  field is in the health domain, and no condition names a persona category.

NOT ASKED OF JEV. The assignment is the script's own routing variable, the persona columns are
  YouGov's standard profile with their own labels, and the only non-answer labels are the
  ones named above; no paid call.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from functools import cache
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_n3r5g"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "deposit" / "factbox.sav"
QUEX = RAW / "questionnaire baseline.docx"
FIELDED = RAW / "fielded"
CATALOG = REPO / "data" / "catalog" / "images.json"
TOPICS = ("ear", "flu")


def data_file(topic: str) -> Path:
    return RAW / f"{STUDY_ID}_{topic}.csv"


def recipe_path(topic: str) -> Path:
    return REPO / "recipes" / "images" / f"{STUDY_ID}_{topic}.yaml"


# sha256 of every input, as fetched on 18 Dec 2026.
PINNED = {
    QUEX: "3fd63ccc6efc852e55df787f5dfb78e28df979dafd06c2c7a4b474bd3717875e",
    RAW / "data.zip": "ab18004b443aac935151d32bd1caea7a8acfd2516ae71941bfb3503f9767a0a5",
    SAV: "be33a8eef91678f6781061fe540ba452e8df2cec3e749748f766fd362596e99d",
    FIELDED / "ear.png": "66e4de2c07e905813418ba0a97b5568eb6a28995a6746c436e5a60c094b68226",
    FIELDED / "earfactbox.png": "31da842cd61129941971e6b35d8a18bfde0ef69907c00451c5f4484abe0b8cc3",
    FIELDED / "flu.jpg": "7de177b72727c0d9bb345b91aafff1dc54841418b3b452ab34ebfe42e4aea5aa",
    FIELDED / "flufactbox.png": "c4e8e405d7a4b637b1575dac8b11f078b11df7658566ae64a97e975c43b7dd05",
}
# Where each fielded picture was served (the .sav's image_* columns, one value for all rows).
CDN = "https://d25tjp0uwv51o3.cloudfront.net/public/"
FIELDED_URL = {
    "ear.png": "25481b36ac7b7ac22d7d3b3aea8336f1/5d3577d41e9b179129ecbc1b.png",
    "earfactbox.png": "a283affcf95ce68956d240a9b3bb4e3f/5d3577df27cc3db1fe885e02.png",
    "flu.jpg": "46a714c2a8690fd81bf15d62e2b4340c/5d3577df9c5849de9a3a9bab.jpg",
    "flufactbox.png": "8149540066866714f487366185ff3f8b/5d3577df79e7fed6b66f7387.png",
}
SAV_IMAGE_VAR = {
    "ear.png": "image_ear",
    "earfactbox.png": "image_earfactbox",
    "flu.jpg": "image_flu",
    "flufactbox.png": "image_flufactbox",
}

N_PEOPLE = 2305
DROPPED_IDS = (913,)
SPLIT_N = {1: 599, 2: 576, 3: 578, 4: 552}

# topic -> {format: (Cambridgesplit, module, condition_num)}
ARMS: dict[str, dict[str, tuple[int, str, int]]] = {
    "ear": {"fact_box": (1, "ear1", 0), "text": (2, "ear2", 1)},
    "flu": {"fact_box": (3, "flu1", 0), "text": (4, "flu2", 1)},
}
# The picture each topic opens with, and the fact box, as embedded in the questionnaire.
PHOTO = {"ear": ("rId4", "ear.png"), "flu": ("rId6", "flu.jpg")}
FACTBOX = {"ear": ("rId5", "earfactbox.png"), "flu": ("rId7", "flufactbox.png")}
SUMMARY_PAGE = {
    ("ear", "fact_box"): "earfactbox",
    ("ear", "text"): "earfactboxtext2",
    ("flu", "fact_box"): "flufactbox",
    ("flu", "text"): "flufactbox2",
}
QUESTION_PAGES = {
    ("ear", "fact_box"): ("ear1x", "ear2x", "ear3x"),
    ("ear", "text"): ("ear4x", "ear5x", "ear6x"),
    ("flu", "fact_box"): ("flu1x", "flu2x", "flu3x"),
    ("flu", "text"): ("flu4x", "flu5x", "flu6x"),
}
FOLLOWING = (
    "On the following pages, you will be shown this again and will answer questions about "
    "the content."
)
INTRO_DROPPED = "First, please indicate your feelings towards the following health procedures."
LEAD = "The table:"  # OURS

TEXT_IN_IMAGE = {
    "ear": " / ".join(
        [
            "100 children who took placebo (sugar pill)",
            "100 children who took antibiotics",
            "Benefits",
            "How many children had pain 4-7 days after diagnosis?",
            "11",
            "9",
            "How many children continued to have impaired hearing 4-6 weeks after diagnosis?",
            "40",
            "40",
            "How many children experienced a ruptured (perforated) eardrum as a result of the "
            "infection?",
            "4",
            "1",
            "Harms",
            "How many children experienced adverse effects (e.g., vomiting, diarrhoea or rash) "
            "during treatment?",
            "19",
            "26",
        ]
    ),
    "flu": " / ".join(
        [
            "1,000 older adults with placebo (saline)",
            "1,000 older adults with influenza vaccine",
            "Benefits",
            "How many older adults developed confirmed influenza (flu)?",
            "85",
            "31",
            "How many older adults developed an influenza-like illness?",
            "68",
            "52",
            "How many older adults died from any cause?",
            "11",
            "9",
            "Harms",
            "How many older adults experienced pain or tenderness in their arm?",
            "37",
            "132",
            "How many older adults experienced redness, swelling, or hardening at the "
            "injection site?",
            "9",
            "71",
            "Older adults with placebo received an injection with a saline solution instead "
            "of the influenza vaccine.",
        ]
    ),
}
# (placebo, treatment) per outcome, in the fact box's order; checked against the text arm.
NUMBERS = {
    "ear": [(11, 9), (40, 40), (4, 1), (19, 26)],
    "flu": [(85, 31), (68, 52), (11, 9), (37, 132), (9, 71)],
}

DESCRIPTION = {
    "ear_photo": (
        "A photograph of a young girl with a light brown bob and a fringe, in a white top, "
        "against a plain white background. She grimaces as if in pain and presses a finger "
        "to her ear. No words."
    ),
    "flu_photo": (
        "A close photograph of an elderly woman with curly white hair and amber-framed glasses "
        "holding a white tissue to her nose; an older man is out of focus behind her. No words."
    ),
    "ear_factbox": (
        "A two-column table on a white background with thin grey rules. The column headings, "
        "in bold, have 'placebo' and 'antibiotics' underlined. Below them, row groups headed "
        "'Benefits' and 'Harms' in bold, each row a question on the left and the two counts "
        "out of 100 in the columns."
    ),
    "flu_factbox": (
        "A two-column table on a white background with thin grey rules. The column headings, "
        "in bold, have 'placebo' and 'influenza' underlined. Below them, row groups headed "
        "'Benefits' and 'Harms' in bold, each row a question on the left and the two counts "
        "out of 1,000 in the columns; a one-line note sits under the table."
    ),
}

LICENCE = (
    "CC BY 4.0 (OSF project n3r5g's licence, read from the OSF API on 18 Dec 2026), "
    "https://osf.io/n3r5g/."
)

DK = 5  # "I don't know" on every multiple-choice comprehension item
ORDERED_ITEMS = {
    ("ear", 4): ["Almost none", "About a quarter", "About half", "About three quarters"]
}
FREE_TEXT_ITEMS = {("flu", 8)}  # c_flu_f8: {open}, a string in the .sav

# (persona field, source variable, codes left absent)
PERSONA: list[tuple[str, str, set[int]]] = [
    ("gender", "gender", {8, 9}),
    ("education", "profile_education_level", {19, 20, 98, 99}),
    ("ethnicity", "ethnicity", {19, 98, 99}),
    ("region", "region", {13, 98, 99}),
    ("social_grade", "social_grade", {7, 8, 98, 99}),
    ("vote_2017", "pastvote_2017", {8, 9, 99, 998, 999}),
    ("eu_referendum_vote", "pastvote_EURef", {4, 8, 9}),
]
SCHEMES = {
    "education": ("education", "uk_yougov_18"),
    "ethnicity": ("ethnicity", "uk_ons_detailed_2021"),
    "region": ("region", "uk_ukhls_innovation_panel"),
    "social_grade": ("social_grade", "nrs_six"),
}

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}


def typography(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check_pins() -> None:
    for p, want in PINNED.items():
        assert p.exists(), f"missing {p}"
        assert sha256(p) == want, f"{p.name} changed"


# ---------------------------------------------------------------------------
# The questionnaire
# ---------------------------------------------------------------------------

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


@cache
def docx_lines() -> tuple[str, ...]:
    """The script's paragraphs in order; a picture becomes '[IMAGE rIdN]'."""
    z = zipfile.ZipFile(QUEX)
    body = ET.fromstring(z.read("word/document.xml")).find(_W + "body")
    assert body is not None
    out = []
    for el in body:
        if el.tag != _W + "p":
            continue
        text = "".join(n.text or "" for n in el.iter(_W + "t"))
        for rid in re.findall(r'embed="(rId\d+)"', ET.tostring(el).decode()):
            text += f" [IMAGE {rid}]"
        if text.strip():
            out.append(text.strip())
    return tuple(out)


def docx_media() -> dict[str, bytes]:
    """rId -> the embedded picture's bytes."""
    z = zipfile.ZipFile(QUEX)
    rels = z.read("word/_rels/document.xml.rels").decode()
    pairs = re.findall(r'Id="(rId\d+)"[^>]*Target="(media/[^"]+)"', rels)
    return {rid: z.read(f"word/{target}") for rid, target in pairs}


def block(start: str, end: str) -> list[str]:
    """Lines strictly between the first line starting `start` and the next starting `end`."""
    lines = list(docx_lines())
    i = next(k for k, line in enumerate(lines) if line.startswith(start))
    j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith(end))
    return lines[i + 1 : j]


def module(name: str) -> list[str]:
    lines = list(docx_lines())
    i = next(k for k, line in enumerate(lines) if line.startswith(f"{{module {name} "))
    j = next(
        k
        for k in range(i + 1, len(lines))
        if re.fullmatch(rf"\{{end ?module ?{name}\}}", lines[k].replace(" ", " "))
    )
    return lines[i + 1 : j]


def paragraphs(lines: list[str]) -> list[str]:
    """Words shown, as paragraphs: split at <br>, layout lines and pictures removed."""
    out = []
    for line in lines:
        line = re.sub(r"\[IMAGE rId\d+\]", "", line)
        for part in re.split(r"<\s*/?\s*br\s*/?\s*>", line):
            part = typography(part.replace("**", ""))
            if part:
                out.append(part)
    return out


def page(mod: list[str], name: str) -> list[str]:
    i = next(k for k, line in enumerate(mod) if line.strip() == f"{{page {name}}}")
    j = next(k for k in range(i + 1, len(mod)) if mod[k].strip() == f"{{end page {name}}}")
    return mod[i + 1 : j]


def study_intro() -> str:
    paras = paragraphs(block("{page intro}", "{end page intro}"))
    assert paras[-1] == INTRO_DROPPED, paras[-1]
    (intro,) = paras[:-1]
    assert intro.endswith("Thank you for your help.")
    return intro


def scenario(topic: str, fmt: str) -> list[str]:
    """The topic page before the summary: its picture, then its paragraphs."""
    mod = module(ARMS[topic][fmt][1])
    first = next(k for k, line in enumerate(mod) if line.startswith("{page "))
    lines = mod[:first]
    assert lines[0] == f"[IMAGE {PHOTO[topic][0]}]", lines[0]
    return paragraphs(lines)


def summary(topic: str, fmt: str) -> tuple[list[str], list[str]]:
    """(the summary page's paragraphs before the evidence, the evidence) for one arm.
    For a fact box the evidence is the picture, so the second list is empty."""
    lines = page(module(ARMS[topic][fmt][1]), SUMMARY_PAGE[(topic, fmt)])
    paras = paragraphs(lines)
    assert paras[-1] == FOLLOWING, paras[-1]
    paras = paras[:-1]
    pics = [m for line in lines for m in re.findall(r"rId\d+", line)]
    if fmt == "fact_box":
        assert pics == [FACTBOX[topic][0]], pics
        return paras, []
    assert pics == []
    ev = [p for p in paras if p.startswith(("Benefits:", "Harms:"))]
    assert [p.split(":")[0] for p in ev] == ["Benefits", "Harms"]
    assert paras[-2:] == ev
    return paras[:-2], ev


Question = dict[str, Any]


def questions(lines: list[str]) -> list[Question]:
    """Parse '[var] {opts} text' / '-[row] label' / '<n> label' lines."""
    out: list[Question] = []
    for raw in lines:
        line = raw.strip()
        m = re.match(r"^\[(\w+)(?: if [^\]]*)?\]\s*(\{[^}]*\})?\s*(.*)$", line)
        if m:
            out.append(
                {
                    "var": m.group(1),
                    "opts": m.group(2) or "",
                    "text": typography(m.group(3)),
                    "rows": [],
                    "labels": {},
                }
            )
            continue
        m = re.match(r"^-\[(\w+)\]\s*(.*)$", line)
        if m:
            out[-1]["rows"].append((m.group(1), typography(m.group(2))))
            continue
        m = re.match(r"^<(\d+)>\s*(.*)$", line)
        if m:
            out[-1]["labels"][int(m.group(1))] = typography(m.group(2))
    return out


def item_no(var: str) -> int:
    m = re.fullmatch(r"c_(?:ear|flu)_[ft](\d+)x?", var)
    assert m, var
    return int(m.group(1))


def arm_questions(topic: str, fmt: str) -> list[Question]:
    """The arm's questions in page order: the 12 comprehension items, then the decision and
    conflict grid. Each question page re-shows the summary, asserted identical."""
    mod = module(ARMS[topic][fmt][1])
    _, ev = summary(topic, fmt)
    qs: list[Question] = []
    for name in QUESTION_PAGES[(topic, fmt)]:
        lines = page(mod, name)
        pics = [m for line in lines for m in re.findall(r"rId\d+", line)]
        shown = [p for p in paragraphs(lines) if not re.match(r"^\[", p) and p[:1] != "<"]
        if fmt == "fact_box":
            assert pics == [FACTBOX[topic][0]], (name, pics)
        else:
            assert pics == [] and shown[: len(ev)] == ev, name
        qs += questions(lines)
    assert [item_no(q["var"]) for q in qs] == [1, 9, 10, 2, 3, 4, 12, 5, 6, 11, 7, 8]
    end = f"{{end page {QUESTION_PAGES[(topic, fmt)][-1]}}}"
    page_end = next(k for k, line in enumerate(mod) if line.strip() == end)
    tail = questions(mod[page_end + 1 :])
    assert [q["var"].startswith("decision") for q in tail] == [True, False]
    return qs + tail


def after_modules() -> list[Question]:
    """Engagement and trust, asked of everyone after the arm's module."""
    lines = list(docx_lines())
    i = next(k for k, line in enumerate(lines) if line.startswith("[engagement]"))
    j = next(k for k, line in enumerate(lines) if line.startswith("[comments]"))
    return questions(lines[i:j])


def check_instrument() -> None:
    """Every wording the recipes use, read from the script and checked across arms."""
    media = docx_media()
    for topic in TOPICS:
        for rid, name in (PHOTO[topic], FACTBOX[topic]):
            assert hashlib.sha256(media[rid]).hexdigest() == PINNED[FIELDED / name], name
        assert scenario(topic, "fact_box") == scenario(topic, "text"), topic
        fb, ev_fb = summary(topic, "fact_box")
        tx, ev = summary(topic, "text")
        assert fb == tx and ev_fb == [], topic
        # The fact box and the text give the same numbers, in the same order.
        words = " ".join(ev)
        for pair in NUMBERS[topic]:
            for n in pair:  # the ear text writes 1 as "One"
                assert re.search(rf"\b({n:,}{'|One' if n == 1 else ''})\b", words), (topic, n)
        cells = TEXT_IN_IMAGE[topic].split(" / ")
        nums = [int(c.replace(",", "")) for c in cells if re.fullmatch(r"[\d,]+", c)]
        assert nums == [n for pair in NUMBERS[topic] for n in pair], topic
        a, b = arm_questions(topic, "fact_box"), arm_questions(topic, "text")
        assert len(a) == len(b) == 14
        for qa, qb in zip(a, b, strict=True):
            assert qa["text"] == qb["text"], (qa["var"], qb["var"])
            assert qa["labels"] == qb["labels"], (qa["var"], qb["var"])
            assert [r[1] for r in qa["rows"]] == [r[1] for r in qb["rows"]]
        for q in a[:12]:
            if q["labels"]:
                assert q["labels"][DK] == "I don't know", q["var"]
    eng = after_modules()
    assert [q["var"] for q in eng] == ["engagement", "trust1", "trust2"]


# ---------------------------------------------------------------------------
# The outcomes
# ---------------------------------------------------------------------------


def _strip_code(label: str) -> str:
    return re.sub(r"^\d+ - ", "", label)


def _enumerate(question: str, labels: dict[int, str]) -> str:
    opts = "; ".join(f'{k} means "{v}"' for k, v in sorted(labels.items()))
    return f"{question} {opts}."


def outcome_specs(topic: str) -> list[dict[str, Any]]:
    """[{col, fb_var, tx_var, question, scale, recode or 'open'}] in task order."""
    fb, tx = arm_questions(topic, "fact_box"), arm_questions(topic, "text")
    specs: list[dict[str, Any]] = []
    for qa, qb in zip(fb[:12], tx[:12], strict=True):
        k = item_no(qa["var"])
        assert item_no(qb["var"]) == k
        spec: dict[str, Any] = {"col": f"item{k}", "fb_var": qa["var"], "tx_var": qb["var"]}
        bound = re.search(r"open-int min=0 max=(\d+)", qb["opts"])
        if bound:
            hi = int(bound.group(1))
            assert hi == (100 if topic == "ear" else 1000)
            if (topic, k) in FREE_TEXT_ITEMS:
                assert qa["opts"] == "{open}", qa
            else:
                assert qa["opts"] == qb["opts"], (qa, qb)
            spec |= {"question": qa["text"], "scale": {"min": 0, "max": hi}, "open": True}
        else:
            labels = {c: v for c, v in qa["labels"].items() if c != DK}
            assert sorted(labels) == [1, 2, 3, 4], qa
            if (topic, k) in ORDERED_ITEMS:
                assert [labels[c] for c in (1, 2, 3, 4)] == ORDERED_ITEMS[(topic, k)]
                scale = {"min": 1, "max": 4, "min_label": labels[1], "max_label": labels[4]}
                question = qa["text"]
            else:
                scale = {"min": 1, "max": 4, "nominal": True}
                question = _enumerate(qa["text"], labels)
            spec |= {"question": question, "scale": scale, "codes": [1, 2, 3, 4]}
        specs.append(spec)
    dec_a, dec_b = fb[12], tx[12]
    specs.append(
        {
            "col": "decision",
            "fb_var": dec_a["var"],
            "tx_var": dec_b["var"],
            "question": _enumerate(dec_a["text"], dec_a["labels"]),
            "scale": {"min": 1, "max": 4, "nominal": True},
            "codes": [1, 2, 3, 4],
        }
    )
    grid_a, grid_b = fb[13], tx[13]
    lab = grid_a["labels"]
    assert sorted(lab) == list(range(1, 8))
    for i, ((va, row), (vb, _)) in enumerate(zip(grid_a["rows"], grid_b["rows"], strict=True)):
        specs.append(
            {
                "col": f"inform{i + 1}",
                "fb_var": va,
                "tx_var": vb,
                "question": f"{grid_a['text']} {row}",
                "scale": {
                    "min": 1,
                    "max": 7,
                    "min_label": lab[1],
                    "mid_label": lab[4],
                    "max_label": lab[7],
                },
                "codes": list(range(1, 8)),
            }
        )
    eng, t1, t2 = after_modules()
    el = eng["labels"]
    assert sorted(el) == [1, 2, 3, 4, 5]
    # The .sav names the engagement grid engagementx1-3 where the script says engagement1-3.
    for i, (var, row) in enumerate(eng["rows"]):
        assert var == f"engagement{i + 1}"
        specs.append(
            {
                "col": f"engage{i + 1}",
                "fb_var": f"engagementx{i + 1}",
                "tx_var": f"engagementx{i + 1}",
                "question": f"{eng['text']} {row}",
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": el[1],
                    "mid_label": el[3],
                    "max_label": el[5],
                },
                "codes": [1, 2, 3, 4, 5],
            }
        )
    for q in (t1, t2):
        lab = q["labels"]
        assert sorted(lab) == [1, 2, 3, 4, 5] and [lab[c] for c in (2, 3, 4)] == ["2", "3", "4"]
        specs.append(
            {
                "col": q["var"],
                "fb_var": q["var"],
                "tx_var": q["var"],
                "question": q["text"],
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": _strip_code(lab[1]),
                    "max_label": _strip_code(lab[5]),
                },
                "codes": [1, 2, 3, 4, 5],
            }
        )
    assert len(specs) == 21
    return specs


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def sav() -> tuple[pd.DataFrame, Any]:
    import pyreadstat

    df, meta = pyreadstat.read_sav(str(SAV), apply_value_formats=False)
    return df, meta


def _int_or_none(v: Any) -> int | None:
    """A whole number written as text ('62'), else None. Used only for c_flu_f8."""
    if isinstance(v, str):
        s = v.strip()
        return int(s) if re.fullmatch(r"\d+", s) else None
    return None


def _answered(v: Any) -> bool:
    """A cell holding an answer: not NaN, and not the string export's '' or '__NA__'."""
    return not (pd.isna(v) or (isinstance(v, str) and v in ("", "__NA__")))


def check_sample(df: pd.DataFrame) -> None:
    assert len(df) == N_PEOPLE and df["ID"].is_unique
    assert (df["UCconsent"] == 1).all()
    assert df["Cambridgesplit"].value_counts().to_dict() == SPLIT_N
    for name, var in SAV_IMAGE_VAR.items():
        assert set(df[var]) == {CDN + FIELDED_URL[name]}, var
    # Everyone answered only their own arm's comprehension questions, bar ID 913.
    own = {1: "c_ear_f", 2: "c_ear_t", 3: "c_flu_f", 4: "c_flu_t"}
    comp = [c for c in df.columns if re.match(r"c_(ear|flu)_[ft]\d", c)]
    stray = set()
    for _, r in df.iterrows():
        mine = own[int(r["Cambridgesplit"])]
        for c in comp:
            if _answered(r[c]) and not c.startswith(mine):
                stray.add(int(r["ID"]))
    assert stray == set(DROPPED_IDS), stray


def derive(topic: str) -> pd.DataFrame:
    df, meta = sav()
    check_sample(df)
    labels = meta.variable_value_labels
    splits = {code: fmt for fmt, (code, _, _) in ARMS[topic].items()}
    s = df[df["Cambridgesplit"].isin(list(splits)) & ~df["ID"].isin(DROPPED_IDS)]
    out = pd.DataFrame(
        {
            "participant_id": s["ID"].astype(int).to_numpy(),
            "Cambridgesplit": s["Cambridgesplit"].astype(int).to_numpy(),
        }
    )
    is_fb = (out["Cambridgesplit"] == ARMS[topic]["fact_box"][0]).to_numpy()
    for spec in outcome_specs(topic):
        a = s[spec["fb_var"]].to_numpy()
        b = s[spec["tx_var"]].to_numpy()
        if spec["fb_var"] != spec["tx_var"]:
            # The other arm's variable is never answered (asserted by check_sample).
            assert not any(map(_answered, b[is_fb])) and not any(map(_answered, a[~is_fb]))
        free_text = spec["col"] in {f"item{k}" for t, k in FREE_TEXT_ITEMS if t == topic}
        vals: list[int | None] = []
        for fb_row, va, vb in zip(is_fb, a, b, strict=True):
            v = va if fb_row else vb
            if free_text and fb_row:
                vals.append(_int_or_none(v))
                continue
            if pd.isna(v):
                vals.append(None)
                continue
            assert float(v) == int(v), (spec["col"], v)
            v = int(v)
            if spec.get("open"):
                assert 0 <= v <= spec["scale"]["max"], (spec["col"], v)
            else:
                assert v in spec["codes"] or (spec["col"].startswith("item") and v == DK), (
                    spec["col"],
                    v,
                )
            vals.append(v)
        out[spec["col"]] = pd.array(vals, dtype="Int64")
    # Persona: age as given, the rest as the .sav's own labels.
    assert s["age"].between(18, 89).all() and (s["age"] == s["age"].round()).all()
    out["age"] = s["age"].astype(int).to_numpy()
    for field, var, blank in PERSONA:
        lab = labels[var]
        col = []
        for v in s[var]:
            if pd.isna(v) or int(v) in blank:
                col.append(None)
                continue
            assert v in lab, (var, v)
            col.append(typography(lab[v]))
        out[field] = col
    return out


def free_text_dropped() -> dict[str, int]:
    """c_flu_f8 answers that are not one whole number, and how many of each."""
    df, _ = sav()
    s = df[(df["Cambridgesplit"] == 3) & ~df["ID"].isin(DROPPED_IDS)]["c_flu_f8"]
    bad = s[s.map(lambda v: _int_or_none(v) is None)]
    return {str(k): int(n) for k, n in bad.value_counts().items()}


def check_persona_labels(data: pd.DataFrame) -> None:
    for field, (cw_name, scheme) in SCHEMES.items():
        cw = json.loads(
            (REPO / "data" / "catalog" / f"persona_crosswalk_{cw_name}.json").read_text()
        )
        used = set(data[field].dropna())
        assert used <= set(cw["schemes"][scheme]), (field, used - set(cw["schemes"][scheme]))
    assert set(data["gender"]) == {"Male", "Female"}


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def image_id(topic: str, what: str) -> str:
    return f"{STUDY_ID}_{topic}_{what}"


def arm_text(topic: str, fmt: str) -> str:
    first, ev = summary(topic, fmt)
    parts = ["<image>", *scenario(topic, fmt), *first]
    if fmt == "fact_box":
        parts.append(f'{LEAD} "{TEXT_IN_IMAGE[topic]}" <image>')
    else:
        parts += ev
    return "\n\n".join(parts)


def arms(topic: str) -> list[dict[str, Any]]:
    out = []
    for fmt, (code, _, num) in ARMS[topic].items():
        images = [image_id(topic, "photo")]
        if fmt == "fact_box":
            images.append(image_id(topic, "factbox"))
        out.append(
            {
                "raw": code,
                "condition_num": num,
                "factors": {"format": fmt},
                "text": arm_text(topic, fmt),
                "images": images,
            }
        )
    return out


def outcomes(topic: str, data: pd.DataFrame) -> list[dict[str, Any]]:
    out = []
    for task, spec in enumerate(outcome_specs(topic)):
        if spec.get("open"):
            given = sorted(int(v) for v in data[spec["col"]].dropna().unique())
            recode = {v: v for v in given}
        else:
            recode = {c: c for c in spec["codes"]}
        out.append(
            {
                "var": spec["col"],
                "task_num": task,
                "question": spec["question"],
                "scale": spec["scale"],
                "response_recode": recode,
            }
        )
    return out


TITLE = {
    "ear": (
        "Antibiotics for children's ear infections: the trial results as a fact box (a table, "
        "shown as a picture) or as text, then twelve comprehension questions, the treatment "
        "decision, feeling informed, engagement and trust (YouGov UK, 2019)"
    ),
    "flu": (
        "The flu jab for older adults: the trial results as a fact box (a table, shown as a "
        "picture) or as text, then twelve comprehension questions, the vaccination decision, "
        "feeling informed, engagement and trust (YouGov UK, 2019)"
    ),
}


def dk_counts(topic: str, data: pd.DataFrame) -> int:
    return int(
        sum(
            (data[s["col"]] == DK).sum()
            for s in outcome_specs(topic)
            if s["col"].startswith("item") and not s.get("open")
        )
    )


def notes(topic: str, data: pd.DataFrame) -> str:
    n_fb = int((data["Cambridgesplit"] == ARMS[topic]["fact_box"][0]).sum())
    n_tx = len(data) - n_fb
    paras = [
        'Brick C, McDowell M & Freeman ALJ, "Risk communication in tables versus text: a '
        "registered report randomized trial on 'fact boxes'\", Royal Society Open Science 7 "
        "(2020) 190876. OSF n3r5g (fielded YouGov script, data, the authors' R). CC BY 4.0.",
        "GENERATED by scripts/gen_osf_n3r5g.py; every judgement is in its docstring.",
        f"DESIGN. 2 topics x 2 formats between subjects (Cambridgesplit 1-4). This recipe is "
        f"the {topic} topic: fact box (Cambridgesplit {ARMS[topic]['fact_box'][0]}, {n_fb} "
        f"people) or text ({ARMS[topic]['text'][0]}, {n_tx}). YouGov UK panel, 29 Aug - 5 "
        "Sep 2019. ID 913 (who answered both the ear text and the flu fact-box modules, "
        "order unknown) is dropped.",
        "CONDITION. The intro paragraph (shared_context), then the topic's photograph and "
        "scenario page and the summary page word-for-word. Fact box: OUR words 'The table:', "
        "the table's words in quotation marks and the picture. Text: the Benefits and Harms "
        "paragraphs. Dropped: the attitude-battery lead-in and 'On the following pages, you "
        "will be shown this again ...'. The summary was re-shown above every comprehension "
        "page.",
        "OUTCOMES. The twelve comprehension questions (the study's primary outcome; built "
        "because people get them wrong at rates that differ by format, as osf_rpynh; not "
        "recall checks, the summary is on the same page), the decision, the informed "
        "subscale of the Decisional Conflict Scale, engagement, reliability and "
        f"trustworthiness. 'I don't know' (5) on the multiple-choice items is dropped "
        f"({dk_counts(topic, data)} answers).",
    ]
    if topic == "flu":
        dropped = free_text_dropped()
        listing = ", ".join(f"{k!r} x{v}" for k, v in dropped.items())
        paras.append(
            "Item 8 in the fact-box arm was a free text box (c_flu_f8): whole numbers are "
            f"built, these {sum(dropped.values())} answers are not: {listing}."
        )
    paras += [
        "NOT BUILT: the attitude battery, comments, numeracy, ladder, general health, "
        "timings, and Time 2 (factbox2.sav: decision, recall and comprehension a month later).",
        "PERSONA. YouGov profile: age, gender, education (uk_yougov_18), ethnicity "
        "(uk_ons_detailed_2021), region (twelve GORs), social grade, 2017 general election "
        "vote and EU referendum vote, labels from the .sav; non-answers absent.",
        "REFERENCE: the authors' knitted baseline output (comprehension by format and topic, "
        "decision, informed, engagement and trust means), reproduced from the built rows "
        "(tests/test_gen_osf_n3r5g.py).",
    ]
    return "\n\n".join(paras)


PERSONA_MAP = {
    "age": "age",
    **{field: field for field, _, _ in PERSONA},
}


def recipe(topic: str, data: pd.DataFrame) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": topic,
        "title": TITLE[topic],
        "data_file": data_file(topic).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": notes(topic, data),
        "condition": {
            "source_var": "Cambridgesplit",
            "shared_context": study_intro(),
            "factors": ["format"],
            "arms": arms(topic),
        },
        "outcomes": outcomes(topic, data),
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def dump(obj: dict[str, Any]) -> str:
    return yaml.dump(obj, Dumper=yaml.SafeDumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, str]]:
    out = {}
    for topic in TOPICS:
        for what, (rid, name) in (("photo", PHOTO[topic]), ("factbox", FACTBOX[topic])):
            f = FIELDED / name
            fmt_note = (
                "shown at the top of the scenario page in all four arms of this topic"
                if what == "photo"
                else "shown on the summary page and above each of the three question pages "
                "of the fact-box arm"
            )
            out[image_id(topic, what)] = {
                "file": str(f.relative_to(REPO / "data")),
                "sha256": sha256(f),
                "source": (
                    f"The fielded YouGov survey's picture {SAV_IMAGE_VAR[name]} (the URL every "
                    f"respondent's row in deposit/factbox.sav records, {CDN}{FIELDED_URL[name]}; "
                    f"fetched 18 Dec 2026), {fmt_note}. Byte-identical to the picture embedded "
                    f"as {rid} in 'questionnaire baseline.docx', OSF https://osf.io/n3r5g/."
                ),
                "licence": LICENCE,
                "text_in_image": TEXT_IN_IMAGE[topic] if what == "factbox" else "",
                "description": DESCRIPTION[f"{topic}_{what}"],
            }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_pins()
    check_instrument()
    files: dict[Path, str] = {}
    for topic in TOPICS:
        data = derive(topic)
        check_persona_labels(data)
        files[data_file(topic)] = data.to_csv(index=False)
        files[recipe_path(topic)] = dump(recipe(topic, data))
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument(
        "--catalogue", action="store_true", help="write this study's images.json entries"
    )
    args = ap.parse_args()
    if args.catalogue:
        check_pins()
        check_instrument()
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} (4 {STUDY_ID} entries)")
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
