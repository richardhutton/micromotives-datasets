#!/usr/bin/env python3
"""Write the osf_huz4q recipes: COVID-19 myth-busting in three correction formats (UK).

    uv run python scripts/gen_osf_huz4q.py --prep        # render the 33 posters (macOS QuickLook)
    uv run python scripts/gen_osf_huz4q.py --ocr         # re-read every poster (macOS Vision)
    uv run python scripts/gen_osf_huz4q.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_huz4q.py               # write the derived data files and recipes
    uv run python scripts/gen_osf_huz4q.py --check       # exit 1 if any of them differs

Challenger A, Sumner P & Bott L, "COVID-19 myth-busting: an experimental study", BMC Public
Health 22: 131 (2022), doi:10.1186/s12889-021-12464-3 (CC BY 4.0). Preregistered as OSF e9r8p
(13 Jan 2021), the registration of project OSF huz4q, which sets no licence (recorded; rich,
9 Nov 2026: a missing licence does not block a private build).

FILES (data/raw/osf_huz4q/, gitignored; fetched 18 Dec 2026)
  myth_data.csv         the main sample, long: one row per person x timepoint x myth (OSF huz4q)
  partial_data.csv      the replication sample, long, myths and the four fact statements
  main_data_baseline_covariate.csv, partial_data_baseline_covariate.csv  the authors' analysis
        files (baseline as a covariate); not read
  COVID-19_Posters_FINAL.pptx  the 33 correction graphics, one slide each (11 myths x 3 formats)
  paper/SI_Methods.docx the paper's Supplementary Information: Methods (Research Square
        rs-790299 v1, its supplementary file): Table SI.M.1, the study materials (each myth's
        fact-myth, fact-only and question-answer text, the explanation and the AGREEMENT
        QUESTION), Table SI.M.2 (the fact and catch statements), Table SI.M.3 (demographics)
  paper/SI_Analysis.docx, paper/preprint_rs-790299_v1.pdf (+ preprint.txt, its text), the
        preprint (CC BY 4.0) whose Methods and Results match the published article's abstract
  paper/preregistration_e9r8p.json  the OSF registration's answers (api.osf.io)
  images/slide_NN.png   the posters rendered by --prep; images/ocr.json, what --ocr read

THE DESIGN (preprint, Methods; preregistration). UK adults, a Qualtrics panel quota-matched on
age and gender. Session 1: demographics and COVID-19 experiences, then 17 agreement statements
in a random order (11 myths, 4 facts, 2 catch questions), six-point scale (BASELINE); then each
person is randomly assigned one correction format (fact-myth, fact-only, question-answer) and
views that format's 11 correction graphics; then the 17 statements again in a new random order
(TIMEPOINT 1). Session 2, 6-20 days later (M 8.9): the 17 statements again (TIMEPOINT 2). The
replication sample ("partial data", collected three weeks before the main sample) ran session
1 only (timepoint 2 was not collected "due to an error").

WHO IS BUILT
  Main: myth_data.csv holds 2,024 session-1 records (subject 1-2,024), 1,291 of them with
  timepoint 2: the authors' analysed 1,291, after their exclusions (under 18, failed catch
  questions). Everyone with session 1 is built (real answers; the 3krjz precedent), less:
  - panel id 1491575400, which appears as TWO subjects (844 and 1312) with identical
    demographics and format: one person took session 1 twice, and which pass came first is not
    recorded, so the second pass's baseline follows an exposure and neither can be trusted.
    Both dropped (2 people, 66 rows).
  - subject 1571's timepoint 2: 19 rows for 11 myths, eight of them answered twice with
    different values (two session-2 records merged). Which is the person's answer cannot be
    told, so all 19 are dropped; their baseline and timepoint 1 are kept.
  The deposit's format counts among timepoint-2 completers are 441 / 434 / 416 (question-
  answer / fact-only / fact-myth) where the preprint says 440 / 435 / 416: one person differs
  between the first two and the deposit cannot say who; total 1,291 agrees. Built: 441 / 431
  / 416 (the three people above were all fact-only).
  Replication: all 2,084 people (691 / 689 / 704; the preprint's 691 / 687 / 704 sum to 2,082,
  its abstract says 2,084). partial_data.csv carries no format names; its codes are the main
  file's (1 fact-myth, 2 fact-only, 3 question-answer, asserted there by correction.name) and
  the counts match the preprint's for codes 1 and 3.

RECIPES
  osf_huz4q_main_before        (text)  the 11 myth statements at baseline, before any graphic:
                                       the no-stimulus sentinel, all three formats one arm
  osf_huz4q_main_corrected     (image) the 11 statements after the format's 11 graphics:
                                       timepoint 1 (immediately) and timepoint 2 (6-20 days
                                       later), 3 formats x 2 timings = 6 arms
  osf_huz4q_replication_before (text)  as main_before, replication sample
  osf_huz4q_replication_corrected (image) timepoint 1 only, 3 arms
  A baseline rating is an outcome under the no-stimulus condition, never persona (CONVENTIONS);
  a person's own earlier answer is never put in a row (rich, 19 Nov 2026).

WHICH GRAPHIC. The deck's 33 slides, in presentation order, are myths 1-11 in Table SI.M.1's
order, each as fact-myth, fact-only, question-answer (asserted: every slide's words equal the
table's, after typography). The slide is the graphic: the preprint (Fig. 1) and preregistration
describe exactly these parts (two text boxes, an NHS logo, a "BEAT COVID-19" logo, an image,
the source). What was uploaded to Qualtrics is not deposited; --prep renders each slide alone
with macOS QuickLook (the deck is copied with its slide list cut to that slide), so a catalogued
picture is OUR rendering of the authors' slide. Its words are the slide's own text runs.
  Main box: fact-myth, the fact, a blank line, the myth sentence; fact-only, the fact;
  question-answer, the question. Lower box: the explanation, which on the question-answer
  graphic begins "Yes." or "No." (the table prints that answer under the question; the slide
  puts it at the start of the explanation box, and the slide is what was shown).

WORDS IN THE PICTURES (text_in_image, " / " between parts): the main box (its blocks), the
explanation box, any words legible in the photograph, the source line, "NHS", and the badge
"CURWCH COFID-19 BEAT COVID-19". Typography normalised (curly quotes straight, runs of spaces
single); a source URL the slide wraps over lines is joined without a space, as one URL;
"Sourcehttps://" on the UV-lamp slide is the slide's own. Photograph words read by eye and
listed in PHOTO_WORDS (OCR cannot read the slanted tube label or the display's digits).
--ocr asserts every word of both boxes, and "NHS", is read off the rendering.

CONDITIONS (image recipes). All words are the graphics' except, OURS (CONVENTIONS, Narrating
what the respondent did; recorded here word-for-word):
  - LEAD_NOW: "You were shown these eleven graphics (the order on screen was not recorded):"
  - LEAD_LATER: "Between 6 and 20 days before this question, you were shown these eleven
    graphics (the order on screen was not recorded):"
  then each graphic in Table SI.M.1's order: its main box, its explanation box, its source
  line, and <image>, graphics separated by a blank line. The preprint does not say whether the
  eleven were shown in a fixed or random order, or one per page; the clause is true either way
  and nothing more is claimed. The NHS logo and the badge are the same on every graphic and
  are left to the catalogue. The baseline block of ratings is an earlier OUTCOME block and is
  not narrated (osf_m58zx). "6-20 days" is the preprint's range for everyone; the deposit has
  no per-person date.

OUTCOMES. Each myth's AGREEMENT QUESTION, Table SI.M.1 word-for-word after typography (a
trailing line break dropped): the personal statements the preregistration describes ("myth
questions will be expressed as personal statements"). Scale 1-6, codes as deposited (1 the most
disagreement: the four fact statements are answered 6 by 61% at baseline, the myths 1 by 47%).
LABELS: the preprint says only "a six-point Likert scale"; the preregistration (OSF e9r8p) names
"strongly disagree" as the scale's answer ("answering every question as 'strongly disagree'").
No source names the top. RULED 18 Dec 2026 (coordinator): only the sourced label is printed,
min_label "Strongly disagree" and no max_label, so the instruction reads 'where 1 means
"Strongly disagree" and 6 is the other end' (Scale.instruction's one-labelled-end form, added
for this study; before it a lone label was silently dropped). The instrument's stem (any
instruction above the statements) is not published, so the question is the statement alone.
ITEM ORDER. The deposit's item 1-11 is taken as Table SI.M.1's row order. Not documented; the
data support it (printed by --prep, asserted by the test), in both samples at baseline: item 6
(the vaccine is mandatory) correlates most with item 11 (normal life after the vaccine), the
other vaccine statement; item 3 (lockdowns do not work) correlates most with item 9 (masks do
not reduce spread); and item 5 (COVID-19 no deadlier than flu) has both 3 and 9 among its three
strongest correlates. Suggestive, not proof: the order is the riskiest judgement after the
scale labels.
NOT BUILT: the four fact statements in the replication file (items 1-4 of claim "fact"): their
item order against Table SI.M.2 has nothing in the data to confirm it (all four sit near the
top of the scale), so a mislabelled outcome could not be detected (8,336 answers, 0 rows).
The main file holds no fact rows. Catch questions are not deposited. Vaccine intentions are not
deposited.

PERSONA (session 1, before the first agreement statement; Table SI.M.3)
  age            typed; three entries are not a number ("29`", "2u", "7 7 no") and are left
                 empty, not repaired.
  gender         the file's labels (Man, Woman, Trans woman, Trans man, Gender fluid, Gender
                 neutral/non-binary); "Write-in" (free text) and "Prefer not to say" left empty.
  ethnicity      the file's labels; a comma-joined string is more than one group chosen and maps
                 to Mixed (crosswalk scheme uk_osf_huz4q); "Write-in" alone or in a combination,
                 and -99, left empty.
  education      the file's labels, whitespace normalised (the export has tabs between words);
                 "None of the above - please specify", "Prefer not to specify" and -99 left empty
                 (crosswalk scheme uk_osf_huz4q).
  healthcare_worker  "Are you a healthcare worker?" Yes / No (-99 empty)
  covid_higher_risk_group  "According to the NHS advice, are you in a higher risk group for the
                 coronavirus? (This group includes older people, people with health conditions
                 and pregnant women)" Yes / No (-99 empty)
  concern_about_vaccine_side_effects  "How concerned are you about serious side effects from
                 vaccines?" (Table SI.M.3; the preregistration's "In general, ..." wording is
                 Nyhan & Reifler's) five labels, Extremely .. Not at all concerned; asked at
                 baseline (the thesis's "baseline vaccine concerns"; one value per person)
  NOT persona: positive.test (the column's name says a positive test, Table SI.M.3 asks "Have
  you had symptoms of the coronavirus?": which question it holds cannot be settled).

UK FIT. UK adults; NHS and Welsh Government material, UK rules (lockdowns, NHS swab tests,
"There are no mandatory vaccines in the UK").

JEV. scripts/recipe_prep.py was NOT run (paid calls, none approved). Assignment: correction
(the format, named in the main file). Persona: above. Non-answers: -99, "Prefer not to ..",
"Write-in". No questionnaire directives.

ANSWER KEY (tests/test_gen_osf_huz4q.py, from the BUILT rows, main sample restricted to
timepoint-2 completers as the preprint): RQ1, each format's mean agreement falls from baseline
to timepoint 1 and to timepoint 2 by more than 0.30 and rises from timepoint 1 to 2 by more
than 0.18 (the preprint's Model 1 bounds; on complete data its fixed effect is the mean
difference); replication drops above 0.43. RQ2, by an OLS stand-in for Model 2 at each timepoint
(agreement ~ format x baseline; the preprint's random myth slopes not fitted): main timepoint 1
question-answer vs fact-only by baseline 0.040 (ours within 0.005), question-answer vs fact-myth
about zero, fact-only vs fact-myth negative; timepoint 2 question-answer vs fact-myth 0.040
(ours within 0.006), question-answer vs fact-only about zero, fact-only vs fact-myth positive;
replication question-answer vs fact-only positive, question-answer vs fact-myth about zero,
fact-only vs fact-myth negative.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_huz4q"
RAW = REPO / "data" / "raw" / STUDY_ID
MAIN = RAW / "myth_data.csv"
REPL = RAW / "partial_data.csv"
DECK = RAW / "COVID-19_Posters_FINAL.pptx"
SI_METHODS = RAW / "paper" / "SI_Methods.docx"
IMG_DIR = RAW / "images"
OCR_FILE = IMG_DIR / "ocr.json"
TEXT_RECIPES = REPO / "recipes"
IMAGE_RECIPES = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

LICENCE = (
    "OSF huz4q sets no licence (recorded 18 Dec 2026; rich, 9 Nov 2026: a missing licence does "
    "not block a private build). The article and its supplementary files are CC BY 4.0. The "
    "posters are the authors' slides (COVID-19_Posters_FINAL.pptx), rendered by us. Used "
    "privately for model training, never redistributed."
)
CITATION = (
    'Challenger A, Sumner P & Bott L, "COVID-19 myth-busting: an experimental study", BMC '
    "Public Health 22: 131 (2022), doi:10.1186/s12889-021-12464-3; OSF huz4q (no licence set)."
)
SENTINEL = "No stimulus was shown; the question was asked of everyone."
LEAD_NOW = "You were shown these eleven graphics (the order on screen was not recorded):"
LEAD_LATER = (
    "Between 6 and 20 days before this question, you were shown these eleven graphics (the "
    "order on screen was not recorded):"
)

# Table SI.M.1's rows, in order; our short keys.
MYTHS = (
    "flu_counted_as_covid",
    "mild_symptoms_no_test",
    "lockdowns_dont_work",
    "thermal_scanners",
    "covid_no_deadlier_than_flu",
    "vaccine_mandatory",
    "avoid_test_stop_lockdowns",
    "uv_lamps_hands",
    "masks_dont_reduce_spread",
    "masks_raise_co2",
    "vaccine_normal_life",
)
FORMATS = ("fact_myth", "fact_only", "question_answer")  # slide order within a myth
CODE = {"fact_myth": 1, "fact_only": 2, "question_answer": 3}  # the deposit's `correction`
NAME_IN_FILE = {1: "fact-myth", 2: "fact-only", 3: "question-answer"}
TIMING = {2: "immediately", 3: "6_to_20_days_later"}  # the deposit's `time`

# Words legible in each poster's photograph, read by eye from the slide's picture
# (ppt/media/image5-15); small print and unlit display segments are not transcribed.
PHOTO_WORDS = {
    "flu_counted_as_covid": "",
    "mild_symptoms_no_test": "COVID-19 TEST POSITIVE NEGATIVE",
    "lockdowns_dont_work": "LOCKDOWN",
    "thermal_scanners": "BASETech 23.1 °C MAX 23.3 MODE",
    "covid_no_deadlier_than_flu": "",
    "vaccine_mandatory": "COVID-19",
    "avoid_test_stop_lockdowns": "",
    "uv_lamps_hands": "",
    "masks_dont_reduce_spread": "",
    "masks_raise_co2": "",
    "vaccine_normal_life": "",
}
PHOTO = {
    "flu_counted_as_covid": "a young woman in a grey striped scarf coughing into her fist, one "
    "hand on her chest",
    "mild_symptoms_no_test": "a capped sample tube lying on a grey surface beside a green "
    "glove, its label printed 'COVID-19 TEST' with 'POSITIVE' ticked and 'NEGATIVE' unticked, "
    "a barcode and a biohazard symbol",
    "lockdowns_dont_work": "wooden word-game letter tiles spelling 'LOCKDOWN' on a tile rack, "
    "each tile with its small point number, a game board blurred behind",
    "thermal_scanners": "a hand pointing a handheld infrared thermometer at a white wall, its "
    "display reading 23.1 °C and 'MAX 23.3', a 'MODE' button and the maker's name on the side",
    "covid_no_deadlier_than_flu": "a green illustration of a spiky virus particle in front of "
    "a DNA double helix",
    "vaccine_mandatory": "a gloved hand holding up a syringe whose barrel is labelled "
    "'COVID-19', in blue-tinted light",
    "avoid_test_stop_lockdowns": "a man in a dark puffer jacket, his mask pulled below his nose, "
    "having a nose swab taken through an open window by a gloved hand in a white sleeve",
    "uv_lamps_hands": "soapy hands, a wristwatch on one wrist, washed beside a running tap",
    "masks_dont_reduce_spread": "two women wearing pale blue surgical masks",
    "masks_raise_co2": "a close-up of a woman's face in a pale blue surgical mask",
    "vaccine_normal_life": "a hand in a green glove holding a syringe against a white background",
}
MAIN_BOX = {
    "fact_myth": "the fact, a blank line, then the sentence naming the myth",
    "fact_only": "the fact",
    "question_answer": "the question",
}
DESCRIPTION = (
    "A portrait poster on a white background. On the left, two large text boxes with wobbly, "
    "hand-drawn-style outlines, one black and one green slightly offset: the upper box holds "
    "{main} in black type, the lower box the explanation{answer}. To the right, between "
    "them, a photograph in the same double outline: {photo}. At the bottom, a thin green line "
    "above the source line in small green type, the blue NHS logo, and a small outlined badge "
    "reading 'CURWCH COFID-19' in black and 'BEAT COVID-19' in green, with two small virus "
    "drawings on its corner. Our rendering of the authors' PowerPoint slide."
)

# Persona
GENDER_EMPTY = {"Write-in", "Prefer not to say"}
EDU_EMPTY = {"None of the above - please specify", "Prefer not to specify", "-99"}
CONCERN = (
    "Extremely concerned",
    "Very concerned",
    "Somewhat concerned",
    "Not too concerned",
    "Not at all concerned",
)
PERSONA_MAP = {
    "age": "age",
    "gender": "gender",
    "ethnicity": "ethnicity",
    "education": "education",
    "healthcare_worker": "healthcare_worker",
    "covid_higher_risk_group": "covid_higher_risk_group",
    "concern_about_vaccine_side_effects": "concern_about_vaccine_side_effects",
}
DROP_PID = "1491575400"  # subjects 844 and 1312: one person, session 1 twice
DROP_T2_SUBJECT = "1571"  # 19 timepoint-2 rows, 8 myths answered twice
MAIN_N = 2024 - 2
REPL_N = 2084
T2_N = 1291 - 3
DUP_T2_ROWS = 19


# ---------------------------------------------------------------------------
# Typography
# ---------------------------------------------------------------------------


def typo(s: str) -> str:
    """Curly quotes straight, whitespace runs single (CONVENTIONS, Characters)."""
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = s.replace(" ", " ")
    return re.sub(r"[ \t]+", " ", s).strip()


def blocks(paras: list[str]) -> list[str]:
    """Paragraphs to blocks: consecutive lines joined by a space, a blank line ends a block."""
    out: list[str] = []
    cur: list[str] = []
    for p in [*paras, ""]:
        if typo(p):
            cur.append(typo(p))
        elif cur:
            out.append(" ".join(cur))
            cur = []
    return out


# ---------------------------------------------------------------------------
# The instrument: Table SI.M.1 and the deck
# ---------------------------------------------------------------------------

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
PNS = {
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}
PKG = "{http://schemas.openxmlformats.org/package/2006/relationships}"


@cache
def si_table() -> list[dict[str, list[str]]]:
    """Table SI.M.1: per myth, each column's paragraphs (word-for-word, before typography)."""
    with zipfile.ZipFile(SI_METHODS) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    tbl = next(root.iter(f"{W}tbl"))
    rows = []
    for tr in tbl.iter(f"{W}tr"):
        cells = []
        for tc in tr.findall(f"{W}tc"):
            cells.append(["".join(t.text or "" for t in p.iter(f"{W}t")) for p in tc.iter(f"{W}p")])
        rows.append(cells)
    head = ["".join(c) for c in rows[0]]
    assert head == ["", "Fact-myth", "Fact-only", "Question-answer", "Explanation",
                    "Agreement Question"], head  # fmt: skip
    out = []
    for k, r in enumerate(rows[1:], 1):
        assert "".join(r[0]).strip() == str(k)
        out.append(
            {
                "fact_myth": r[1],
                "fact_only": r[2],
                "question_answer": r[3],
                "explanation": r[4],
                "question": r[5],
            }
        )
    assert len(out) == len(MYTHS)
    return out


def agreement_question(k: int) -> str:
    q = blocks(si_table()[k]["question"])
    assert len(q) == 1, q
    return q[0]


@cache
def slides() -> list[dict[str, Any]]:
    """The deck's slides in presentation order: each text box's paragraphs and the photo file."""
    with zipfile.ZipFile(DECK) as z:
        pres = ET.fromstring(z.read("ppt/presentation.xml"))
        rels = ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
        target = {r.get("Id"): r.get("Target") for r in rels.iter(f"{PKG}Relationship")}
        out = []
        for sid in pres.iter(f"{{{PNS['p']}}}sldId"):
            path = "ppt/" + str(target[sid.get(f"{{{PNS['r']}}}id")])
            root = ET.fromstring(z.read(path))
            srels = ET.fromstring(z.read(path.replace("slides/", "slides/_rels/") + ".rels"))
            media = {r.get("Id"): r.get("Target") for r in srels.iter(f"{PKG}Relationship")}
            boxes = {}
            for sp in root.iter(f"{{{PNS['p']}}}sp"):
                name = sp.find("p:nvSpPr/p:cNvPr", PNS).get("name")  # type: ignore[union-attr]
                paras = [
                    "".join(t.text or "" for t in p.iter(f"{{{PNS['a']}}}t"))
                    for p in sp.iter(f"{{{PNS['a']}}}p")
                ]
                if any(paras):
                    boxes[name] = paras
            pics = [media[b.get(f"{{{PNS['r']}}}embed")] for b in root.iter(f"{{{PNS['a']}}}blip")]
            out.append({"xml": path, "boxes": boxes, "pictures": pics})
    assert len(out) == 3 * len(MYTHS)
    return out


def slide_of(myth: int, fmt: str) -> int:
    """0-based slide index of myth (0-based) in a format."""
    return 3 * myth + FORMATS.index(fmt)


@cache
def graphic(myth: int, fmt: str) -> dict[str, Any]:
    """One poster's words: main box blocks, explanation blocks, source line; photo file."""
    s = slides()[slide_of(myth, fmt)]
    boxes = dict(s["boxes"])
    assert blocks(boxes.pop("TextBox 25")) == ["CURWCH COFID-19"]
    assert blocks(boxes.pop("TextBox 26")) == ["BEAT COVID-19"]
    source = "".join(typo(p) for p in boxes.pop("TextBox 18"))
    assert source.startswith("Source"), source
    main = blocks(boxes.pop("TextBox 15"))
    (expl_paras,) = boxes.values()
    expl = blocks(expl_paras)
    photos = [p for p in s["pictures"] if p.endswith(f"image{5 + myth}.png")]
    assert len(set(photos)) == 1, s["pictures"]
    return {"main": main, "explanation": expl, "source": source, "photo": photos[0]}


def check_instrument() -> None:
    """Every slide's words are Table SI.M.1's, slide order is myth x format."""
    for k in range(len(MYTHS)):
        t = si_table()[k]
        expl = blocks(t["explanation"])
        for fmt in FORMATS:
            g = graphic(k, fmt)
            if fmt == "question_answer":
                # the answer is the cell's last line (myth 11 has no blank line before it)
                q, ans = " ".join(blocks(t[fmt])).rsplit(" ", 1)
                assert ans in ("Yes.", "No."), ans
                assert g["main"] == [q], (k, g["main"], q)
                assert g["explanation"] == [f"{ans} {expl[0]}", *expl[1:]], (k, g["explanation"])
            else:
                assert g["main"] == blocks(t[fmt]), (k, fmt, g["main"])
                assert g["explanation"] == expl, (k, fmt)
            # the source and the photograph are the myth's, identical across formats
            assert g["source"] == graphic(k, "fact_myth")["source"]
            assert g["photo"] == graphic(k, "fact_myth")["photo"]
        assert len(graphic(k, "fact_myth")["main"]) == 2
        assert len(graphic(k, "fact_only")["main"]) == 1


# ---------------------------------------------------------------------------
# Pictures
# ---------------------------------------------------------------------------


def image_id(myth: int, fmt: str) -> str:
    return f"{STUDY_ID}_{MYTHS[myth]}_{fmt}"


def picture_file(myth: int, fmt: str) -> Path:
    return IMG_DIR / f"slide_{slide_of(myth, fmt) + 1:02d}.png"


def text_in_image(myth: int, fmt: str) -> str:
    g = graphic(myth, fmt)
    parts = [*g["main"], *g["explanation"]]
    if PHOTO_WORDS[MYTHS[myth]]:
        parts.append(PHOTO_WORDS[MYTHS[myth]])
    parts += [g["source"], "NHS", "CURWCH COFID-19 BEAT COVID-19"]
    return " / ".join(parts)


def quoted(myth: int, fmt: str) -> str:
    """The poster as the condition quotes it: its two boxes and source line, then the picture."""
    g = graphic(myth, fmt)
    return "\n".join([*g["main"], *g["explanation"], g["source"], "<image>"])


def prep() -> None:
    """Render each slide alone with QuickLook (macOS): the deck, its slide list cut to one."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(DECK) as z:
        pres = z.read("ppt/presentation.xml").decode()
        ids = re.findall(r"<p:sldId [^>]*/>", pres)
        assert len(ids) == 33
        for i, keep in enumerate(ids, 1):
            one = re.sub(r"<p:sldIdLst>.*</p:sldIdLst>", f"<p:sldIdLst>{keep}</p:sldIdLst>",
                         pres, flags=re.S)  # fmt: skip
            with tempfile.TemporaryDirectory() as td:
                p = Path(td) / f"slide_{i:02d}.pptx"
                with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED) as w:
                    for item in z.infolist():
                        data = (
                            one.encode()
                            if item.filename == "ppt/presentation.xml"
                            else z.read(item.filename)
                        )
                        w.writestr(item.filename, data)
                subprocess.run(["qlmanage", "-t", "-s", "1600", "-o", td, str(p)],
                               check=True, capture_output=True)  # fmt: skip
                shutil.copy(Path(td) / f"slide_{i:02d}.pptx.png", IMG_DIR / f"slide_{i:02d}.png")
    print(f"rendered 33 slides into {IMG_DIR.relative_to(REPO)}")
    print_item_structure()


_SWIFT = r"""
import Foundation
import Vision
import AppKit
var out: [String: [[String: Any]]] = [:]
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    var lines: [[String: Any]] = []
    for o in req.results ?? [] {
        if let c = o.topCandidates(1).first {
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY])
        }
    }
    out[path] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]", "", text)


def run_ocr() -> list[str]:
    """Every word of both boxes, and "NHS", must be read off the rendering.

    PHOTO_WORDS are read by eye: OCR misses the slanted tube label and the LCD digits."""
    cells = [(k, f) for k in range(len(MYTHS)) for f in FORMATS]
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(picture_file(k, f)) for k, f in cells]],
            check=True, capture_output=True,
        )  # fmt: skip
    raw = json.loads(res.stdout)
    read = {}
    problems = []
    for k, f in cells:
        lines = [ln["text"] for ln in sorted(raw[str(picture_file(k, f))], key=lambda x: x["y"])]
        read[image_id(k, f)] = lines
        seen = {fold(w) for ln in lines for w in re.split(r"\s+", ln)}
        g = graphic(k, f)
        words = " ".join([*g["main"], *g["explanation"], "NHS"]).split()
        missing = [w for w in words if fold(w) and fold(w) not in seen]
        if missing:
            problems.append(f"{image_id(k, f)}: not read {missing}")
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return problems


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for k in range(len(MYTHS)):
        for fmt in FORMATS:
            f = picture_file(k, fmt)
            answer = ""
            if fmt == "question_answer":
                answer = f", beginning '{graphic(k, fmt)['explanation'][0].split('.')[0]}.'"
            out[image_id(k, fmt)] = {
                "file": str(f.relative_to(REPO / "data")),
                "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                "source": "OSF huz4q, COVID-19_Posters_FINAL.pptx, slide "
                f"{slide_of(k, fmt) + 1} of 33 (myth {k + 1} of Table SI.M.1, "
                f"{fmt.replace('_', '-')} format; photograph ppt/media/{graphic(k, fmt)['photo'].split('/')[-1]}), "
                "rendered alone with macOS QuickLook by scripts/gen_osf_huz4q.py --prep "
                "(18 Dec 2026). The graphics as uploaded to the survey are not deposited.",
                "licence": "A slide of OSF huz4q, which sets no licence; the authors' poster, "
                "its photograph a stock picture. Not redistributed.",
                "text_in_image": text_in_image(k, fmt),
                "description": DESCRIPTION.format(
                    main=MAIN_BOX[fmt], answer=answer, photo=PHOTO[MYTHS[k]]
                ),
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
# The data
# ---------------------------------------------------------------------------


def _read(path: Path) -> pd.DataFrame:
    d = pd.read_csv(path, dtype=str, keep_default_na=False)
    d["subject"] = d["subject"].str.strip()
    return d


@cache
def main_long() -> pd.DataFrame:
    """myth_data.csv, less the two records of one person and subject 1571's timepoint 2."""
    d = _read(MAIN)
    assert (d["claim"] == "myth").all()
    assert d["subject"].nunique() == 2024 and d["pid"].nunique() == 2023
    names = d.groupby("correction")["correction.name"].unique().map(list).to_dict()
    assert names == {str(c): [n] for c, n in NAME_IN_FILE.items()}, names
    twice = d.groupby("pid")["subject"].nunique()
    assert list(twice[twice > 1].index) == [DROP_PID]
    assert sorted(d.loc[d["pid"] == DROP_PID, "subject"].unique()) == ["1312", "844"]
    d = d[d["pid"] != DROP_PID]
    bad = (d["subject"] == DROP_T2_SUBJECT) & (d["time"] == "3")
    assert bad.sum() == DUP_T2_ROWS
    n = d[~bad].groupby(["subject", "time"]).size()
    assert (n == 11).all(), n[n != 11]
    d = d[~bad]
    assert d.loc[d["time"] == "1", "subject"].nunique() == MAIN_N
    assert d.loc[d["time"] == "2", "subject"].nunique() == MAIN_N
    assert d.loc[d["time"] == "3", "subject"].nunique() == T2_N
    return d


@cache
def repl_long() -> pd.DataFrame:
    """partial_data.csv: myths only (the fact statements are not built)."""
    d = _read(REPL)
    assert d["subject"].nunique() == REPL_N and d["pid"].nunique() == REPL_N
    n = d.groupby(["subject", "time", "claim"]).size().unstack()
    assert (n["myth"] == 11).all() and (n["fact"] == 4).all()
    assert set(d["time"]) == {"1", "2"}
    per = d.drop_duplicates("subject")["correction"].value_counts().to_dict()
    assert per == {"1": 704, "2": 689, "3": 691}, per
    return d[d["claim"] == "myth"]


def check_constant(d: pd.DataFrame) -> None:
    cols = ["correction", "age", "gender", "ethnicity", "education", "healthcare.worker",
            "risk.group", "vaccine.concern"]  # fmt: skip
    assert (d.groupby("subject")[cols].nunique() == 1).all().all()


def _age(v: str) -> int | None:
    return int(v) if re.fullmatch(r"\d+", v) else None


def _ethnicity(v: str) -> str | None:
    if v in ("-99", "") or "Write-in" in v.split(","):
        return None
    return v


def _yes_no(v: str) -> str | None:
    assert v in ("Yes", "No", "-99"), v
    return None if v == "-99" else v


def persona(d: pd.DataFrame) -> pd.DataFrame:
    """One row per subject: the persona columns, empty where the source has no answer."""
    check_constant(d)
    p = d.drop_duplicates("subject").set_index("subject")
    edu = p["education"].map(typo)
    assert set(p["vaccine.concern"]) <= set(CONCERN)
    return pd.DataFrame(
        {
            "age": p["age"].map(_age).astype("Int64"),
            "gender": p["gender"].map(lambda v: None if v in GENDER_EMPTY else v),
            "ethnicity": p["ethnicity"].map(_ethnicity),
            "education": edu.map(lambda v: None if v in EDU_EMPTY else v),
            "healthcare_worker": p["healthcare.worker"].map(_yes_no),
            "covid_higher_risk_group": p["risk.group"].map(_yes_no),
            "concern_about_vaccine_side_effects": p["vaccine.concern"],
        }
    )


def wide(d: pd.DataFrame, time: str) -> pd.DataFrame:
    """One row per subject at a timepoint: correction and m1..m11 (empty where unanswered)."""
    t = d[d["time"] == time]
    assert not t.duplicated(["subject", "item"]).any()
    w = t.pivot(index="subject", columns="item", values="agreement").replace("NA", "")
    w = w[[str(i) for i in range(1, 12)]]
    w.columns = [f"m{i}" for i in range(1, 12)]
    assert w.stack().isin(["", "1", "2", "3", "4", "5", "6"]).all()
    corr = t.drop_duplicates("subject").set_index("subject")["correction"].astype(int)
    out = pd.concat([corr, w], axis=1)
    out.insert(1, "time", int(time))
    return out


def derive(d: pd.DataFrame, sample: str, times: tuple[str, ...]) -> pd.DataFrame:
    per = persona(d)
    parts = []
    for t in times:
        w = wide(d, t)
        w = w.join(per)
        w.insert(0, "participant_id", [f"{sample}_{s}" for s in w.index])
        parts.append(w)
    out = pd.concat(parts)
    out["_n"] = out.index.astype(int)
    return out.sort_values(["_n", "time"]).drop(columns="_n").reset_index(drop=True)


def print_item_structure() -> None:
    """The evidence that the deposit's item numbers follow Table SI.M.1 (see ITEM ORDER)."""
    for name, d in (("main", main_long()), ("replication", repl_long())):
        b = wide(d, "1")[[f"m{i}" for i in range(1, 12)]].replace("", None).astype(float)
        c = b.corr()
        print(name, "baseline means", b.mean().round(2).to_dict())
        for i in (3, 5, 6, 9, 11):
            top = c[f"m{i}"].drop(f"m{i}").sort_values(ascending=False).head(2)
            print(f"  m{i} strongest correlates: {top.round(2).to_dict()}")


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"m{k + 1}",
            "task_num": k,
            "question": agreement_question(k),
            "scale": {
                "min": 1,
                "max": 6,
                "min_label": "Strongly disagree",
            },
            "response_recode": {i: i for i in range(1, 7)},
        }
        for k in range(len(MYTHS))
    ]


def arm_text(fmt: str, timing: str) -> str:
    lead = LEAD_NOW if timing == "immediately" else LEAD_LATER
    return lead + "\n\n" + "\n\n".join(quoted(k, fmt) for k in range(len(MYTHS)))


def _head(experiment: str, title: str, lead: str) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": experiment,
        "title": title,
        "data_file": f"{STUDY_ID}_{experiment}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"{CITATION}\n\n{lead}\n\nGENERATED by scripts/gen_osf_huz4q.py; its docstring "
        "follows.\n\n" + (__doc__ or "").strip(),
    }


CONSIDERED = {
    "positive.test": "persona candidate dropped: its name says a positive test, Table SI.M.3 "
    "asks about symptoms; which question it holds cannot be settled",
    "wave": "session 1 or 2; carried by time",
    "claim": "myth or fact; the fact statements are not built (their item order is unconfirmed)",
}


def _tail() -> dict[str, Any]:
    return {
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def recipe_before(sample: str) -> dict[str, Any]:
    who = (
        "UK adults, Qualtrics panel, the main sample"
        if sample == "main"
        else "UK adults, Qualtrics panel, the replication sample"
    )
    r = _head(
        f"{sample}_before",
        "COVID-19 myth-busting: agreement with eleven COVID-19 myths before any correction "
        f"({who}, 2021)",
        "THIS RECIPE: the eleven myth statements at baseline, asked of everyone before the "
        "correction format was assigned: the no-stimulus sentinel, one arm for all three "
        "formats.",
    )
    r["condition"] = {
        "source_var": "correction",
        "factors": [],
        "considered_and_rejected": CONSIDERED,
        "arms": [{"raws": [1, 2, 3], "condition_num": 0, "factors": {}, "text": SENTINEL}],
    }
    r["outcomes"] = outcomes()
    return r | _tail()


def recipe_corrected(sample: str) -> dict[str, Any]:
    times = (2, 3) if sample == "main" else (2,)
    arms = []
    for t in times:
        for fmt in FORMATS:
            arms.append(
                {
                    "raw_values": {"correction": CODE[fmt], "time": t},
                    "condition_num": (t - 2) * 3 + CODE[fmt] - 1,
                    "factors": (
                        {"format": fmt, "timing": TIMING[t]}
                        if sample == "main"
                        else {"format": fmt}
                    ),
                    "text": arm_text(fmt, TIMING[t]),
                    "images": [image_id(k, fmt) for k in range(len(MYTHS))],
                }
            )
    if sample == "main":
        title = (
            "COVID-19 myth-busting: agreement with eleven COVID-19 myths after eleven correction "
            "graphics in one of three formats (fact-myth, fact-only, question-answer), straight "
            "after and 6-20 days later (UK adults, Qualtrics panel, 2021)"
        )
        lead = (
            "THIS RECIPE: the eleven myth statements after the person's format's eleven "
            "graphics, at timepoint 1 (straight after) and timepoint 2 (6-20 days later): "
            "3 formats x 2 timings."
        )
    else:
        title = (
            "COVID-19 myth-busting, replication sample: agreement with eleven COVID-19 myths "
            "straight after eleven correction graphics in one of three formats (UK adults, "
            "Qualtrics panel, 2021)"
        )
        lead = (
            "THIS RECIPE: the replication sample's eleven myth statements straight after the "
            "person's format's eleven graphics (timepoint 2 was not collected): 3 arms."
        )
    r = _head(f"{sample}_corrected", title, lead)
    r["condition"] = {
        "source_vars": ["correction", "time"],
        "factors": ["format", "timing"] if sample == "main" else ["format"],
        "considered_and_rejected": CONSIDERED,
        "arms": arms,
    }
    r["outcomes"] = outcomes()
    return r | _tail()


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def outputs() -> dict[Path, str]:
    check_instrument()
    m, rp = main_long(), repl_long()
    return {
        RAW / f"{STUDY_ID}_main_before.csv": derive(m, "main", ("1",)).to_csv(index=False),
        RAW / f"{STUDY_ID}_main_corrected.csv": derive(m, "main", ("2", "3")).to_csv(index=False),
        RAW / f"{STUDY_ID}_replication_before.csv": derive(rp, "replication", ("1",)).to_csv(
            index=False
        ),
        RAW / f"{STUDY_ID}_replication_corrected.csv": derive(rp, "replication", ("2",)).to_csv(
            index=False
        ),
        TEXT_RECIPES / f"{STUDY_ID}_main_before.yaml": dump(recipe_before("main")),
        TEXT_RECIPES / f"{STUDY_ID}_replication_before.yaml": dump(recipe_before("replication")),
        IMAGE_RECIPES / f"{STUDY_ID}_main_corrected.yaml": dump(recipe_corrected("main")),
        IMAGE_RECIPES / f"{STUDY_ID}_replication_corrected.yaml": dump(
            recipe_corrected("replication")
        ),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="render the posters (macOS)")
    ap.add_argument("--ocr", action="store_true", help="re-read every poster (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    args = ap.parse_args()
    if args.prep:
        prep()
        return 0
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or "OCR reads every box word on all 33 posters")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({3 * len(MYTHS)} {STUDY_ID} entries)")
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
