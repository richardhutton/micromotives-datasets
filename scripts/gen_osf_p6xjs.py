#!/usr/bin/env python3
"""Write the osf_p6xjs recipe: short user corrections under COVID-19 misinformation posts on
Facebook (UK sample, Kantar, March 2021). One image recipe.

    uv run python scripts/gen_osf_p6xjs.py --ocr         # re-read every post picture (macOS Vision)
    uv run python scripts/gen_osf_p6xjs.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_p6xjs.py               # write the derived data file and recipe
    uv run python scripts/gen_osf_p6xjs.py --check       # exit 1 if any of them differs

Altay S, Andi S, Badrinathan S, Mont'Alverne C, Toff B, Nielsen RK & Fletcher R, "The small
effects of short user corrections on misinformation in Brazil, India, and the United Kingdom",
Harvard Kennedy School Misinformation Review (23 July 2025). Deposit OSF p6xjs, no licence set
on the node (recorded 21 Dec 2026; rich, 9 Nov 2026: a missing licence does not block a private
build). Dataverse MGUSFA (CC0) is the replication copy; not used. Fetched 21 Dec 2026 into
data/raw/osf_p6xjs/ (gitignored): Data/uk.sav (the UK Qualtrics export, 1,335 rows),
Survey_ENG.docx (+ its .txt), Materials/UK/*.png (the 17 UK post pictures), Data/Script.Rmd
and Data/Models.html (the authors' analysis and its rendered output). brazil.sav, india.sav
and the Brazil and India pictures are other countries' samples and are not built.

WHICH QUESTIONNAIRE. Survey_ENG.docx is headed "UK 4-Kantar" but is NOT exactly the version
fielded: its debrief lists posts the UK sample never saw (Captain Tom Moore, Merck) and says
"FullFact or Reuters", and its income question lacks "annual". uk.sav's own variable labels
are the fielded UK text (its debrief lists exactly the six false posts in Materials/UK and says
"BBC or Reuters"). So the outcome wording is taken from uk.sav's labels, and asserted equal to
the docx's (they agree word for word apart from typography). The one docx sentence used in the
condition (PREFACE, the first sentence of the block preface_tmts) has no counterpart in uk.sav
(a text-only page exports nothing); it is kept on the docx's authority and is the only words
in a row that rest on it.

WHO. The authors' rule (Script.Rmd, chunk "data"): consent == 1 and debrief_1 answered. 1,000
people, the paper's N (Control 337, Correction 321, Correction with a link 342; asserted).
Every one of them answered all 18 questions of exactly one arm's block (asserted). Of the 335
others, 30 refused consent, 301 never reached the posts, and 4 reached them but have no
debrief_1 (6, 10, 16 and 18 answers; the last answered every post and stopped before the
debrief): the authors do not analyse them, and they are not built (DROPPED_PARTIAL). Attention checks: the authors exclude no one for them (their
Appendix B shows the effects with and without), and nor do we.

THE DESIGN. Assignment to one of three conditions (paper, Design; the data has three loop
blocks, suffixes _control, _nolink, _link, and each person answers in exactly one). Each person
sees nine posts: four false posts carrying the manipulation (no comment / a user's comment
saying the post is false / that comment plus a link to a BBC or Reuters fact check), two false
posts left uncorrected in every arm, and three true posts from UK health authorities. The two
uncorrected and three true posts are the SAME picture in every arm. Each post is followed on
the same page by the accuracy and sharing questions.

POST ORDER IS NOT RECORDED. uk.sav has no display-order variables for the loop, so it cannot be
said which posts a person had seen before a given one. Rows therefore carry only the post on
their own page; earlier posts are not narrated (unlike osf_m58zx and osf_c7qza, whose order is
recorded). Consequence: the five posts that look the same in every arm are ONE condition each,
pooled over the three arms, because the screen was identical; any spillover from the corrections
a person saw on other posts (the paper's Finding 5) is not visible in the row.

WHICH PICTURE. Each loop variable's label names its picture ("1_link - To the best of ...",
"1_control_uk - ...", "1_real - ...", "1_uncorrected - ..."); A1-A4 are false posts 1-4, A7-A9
true posts 1-3, A10-A11 uncorrected 1-2 (asserted from the labels, and the same pairing as
Script.Rmd's recode chunk). Materials/UK holds one file per label: <k>_control2_uk.png,
<k>_nolink2_uk.png, <k>_link2_uk.png, <k>_real.png, <k>_uncorrected.png. The debrief in uk.sav
names the six false posts' claims, and each matches one picture (masks and CO2, PCR tests,
airborne transmission, mRNA and DNA, Legionnaires' disease from a mask, vaccines as an
"operating system"). The paper's Figure 3 prints false post 1 in its three versions and they
are these pictures. Every arm's pictures are present.

WORDS IN THE PICTURES. Transcribed by eye and asserted against macOS Vision OCR (--ocr) for
every word the condition quotes. Typography only: curly quotes straight, the ellipsis
character as "...". Emoji are not words and are described, not transcribed. text_in_image
also lists the labels of the two diagrams, the chart's legend, the fact-check card titles and
the interface words ("Like", "Comment", "Share"); the authors pixelated posters' and
commenters' names and pictures, which the descriptions say. ONE DIFFERENCE BETWEEN ARMS BEYOND
THE COMMENT: in false post 4's link version (4_link2_uk.png) the poster's page name
("Community Health Bureau", "26 January"), the shared post's author ("Phizal Bathiudeen",
"Just now") and a signature line are legible, where the control and comment versions pixelate
them. That is what the pictures show; it is recorded in text_in_image and the description and
is not a contrast anyone designed. Other arm-to-arm differences are cropping only.

CONDITIONS. All quoted words are the posts' own. OURS, recorded here:
  - LEAD: "You were then shown posts from social media about coronavirus (COVID-19), one per
    page. This page showed this post:" (CONVENTIONS, Narrating what the respondent did). The
    preface's other sentences are survey mechanics ("We are now going to show you 9 posts...",
    "For each one, you will be asked...", "Please click the button below to begin.") and are
    dropped (CONVENTIONS, Sequence signposting).
  - The labels joining the quoted parts: "The post read:", "The picture in the post read:",
    "The picture in the post is a labelled diagram headed:", "The post shares another post,
    which read:", "Under the post, a comment from another user read:", "Below the comment, a
    link preview read:".
  - Then <image>, the picture itself.

OUTCOMES (task 0 and 1, both on the post's page), wording from uk.sav's labels:
  task 0 accuracy: "To the best of your knowledge, how accurate is the claim that
    (here the screen described the claim this post makes)?" The screen piped in
    ${lm://Field/3}, a loop-and-merge field holding "a description of the claim relevant to the
    post being viewed" (paper, Measures; it prints "<insert claim>"). Neither the deposit, the
    docx nor the paper holds those nine descriptions (the Qualtrics .qsf, which would, is not
    deposited). The clause in brackets is OURS, under CONVENTIONS "A per-respondent fill the
    deposit does not hold": it is true of every row (every accuracy question named the claim of
    the post on its page), it claims no more than the paper states, and the post itself is in
    the row, word for word and as the picture. This is the build's riskiest judgement.
    Codes 0 "Not at all accurate" .. 3 "Very accurate" become 1 .. 4.
  task 1 sharing: "How likely would you be to share this post on social media (e.g., on
    Facebook, Twitter, WhatsApp, etc.)?" Codes 0 "Not at all likely" .. 3 "Very likely" become
    1 .. 4.
  The two middle labels of each scale are not carried (ledger 133).
NOT BUILT: the attention checks and the look-up question (checks, not behaviour); the debrief
comprehension question (after everything); the pre-treatment attitude items (trust, COVID-19
concern, conspiracy items: measures, not persona, and not outcomes of any arm).

PERSONA, all asked before assignment: age band (five bands as printed, "Over 55" included;
extra field age_band), gender (98 "Prefer not to say" left absent; no one chose "Other"),
education (crosswalk scheme uk_osf_p6xjs), household income (bands; 98 "Prefer not to say" and
99 "Don't know" left absent; crosswalk scheme uk_osf_p6xjs), region (crosswalk scheme
uk_osf_p6xjs: "Greater London" is London), party identification ("None of these" kept: an
answer), left-right self-placement (99 "Don't know" left absent). NOT carried: religion and
home language (display logic showed them only to people who refused consent; empty for all
1,000); pid2 (its value labels are inconsistent: code 1 "somewhat support", 2 "strongly
oppose", -1 "somewhat oppose", and no code carries "strongly support", so the labels cannot be
trusted). Income codes are irregular (1-6, then 9-18, and 7 = "£75,000 or over"); uk.sav's labels
are used as they stand.

UK FIT. UK adults, posts circulating in the UK in early 2021, UK fact checks and NHS / UK
health-authority posts.

INDEPENDENT REFERENCE (tests/test_gen_osf_p6xjs.py): the authors' rendered models
(Data/Models.html, h1a_uk and h1b_uk: lmer(DV ~ condition + post + (1|ResponseId)) on the four
corrected false posts, 4,000 responses each). With every person answering every post the fixed
effects equal OLS's, and the test reproduces all six estimates of each model to the printed
three decimals from the BUILT rows: accuracy intercept 0.865, correction -0.010, link -0.071,
post 2 -0.304, post 3 -0.078, post 4 0.226; sharing 0.492, -0.009, -0.041, -0.083, -0.006,
-0.015. Those numbers are written out in the test, read from Models.html, not from this script.

Jev (scripts/recipe_prep.py) was not run: a paid call (rich's cost rule), and every question it
asks is answered by the instrument: the assignment is which loop block holds the answers, the
persona questions are the demographics block's, the non-answers are the labelled "Prefer not to
say" and "Don't know" codes.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_p6xjs"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "uk.sav"
QUEX = RAW / "Survey_ENG.txt"
PICS = RAW / "Materials" / "UK"
OCR_FILE = RAW / "ocr.json"
IMAGE_RECIPES = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"
EXPERIMENT = "posts"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"

N_FILE = 1335
N_BUILT = 1000
ARM_N = {"control": 337, "nolink": 321, "link": 342}  # the paper's Participants paragraph
DROPPED_PARTIAL = 4

LICENCE = (
    "OSF p6xjs sets no licence (recorded 21 Dec 2026; rich, 9 Nov 2026: a missing licence does "
    "not block a private build). The replication copy, Harvard Dataverse MGUSFA, is CC0. The "
    "post pictures are the authors' screenshots of real Facebook posts, with names pixelated. "
    "Used privately for model training, never redistributed."
)
CITATION = (
    "Altay S, Andi S, Badrinathan S, Mont'Alverne C, Toff B, Nielsen RK & Fletcher R, \"The "
    "small effects of short user corrections on misinformation in Brazil, India, and the United "
    'Kingdom", Harvard Kennedy School Misinformation Review (2025); OSF p6xjs (no licence set), '
    "Dataverse MGUSFA (CC0)."
)

_TYPO = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "…": "..."}
)


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s.translate(_TYPO)).strip()


# ---------------------------------------------------------------------------
# The posts
# ---------------------------------------------------------------------------

ARMS = ["control", "nolink", "link"]
CORRECTION = {"control": "none", "nolink": "user_comment", "link": "user_comment_with_link"}

# post key -> (uk.sav prefix, loop-field label stem per arm or for all arms, factor name)
POSTS: dict[str, dict[str, Any]] = {
    "false_1": {"var": "A1", "name": "false_masks_co2"},
    "false_2": {"var": "A2", "name": "false_mrna_dna"},
    "false_3": {"var": "A3", "name": "false_not_airborne"},
    "false_4": {"var": "A4", "name": "false_pcr_tests"},
    "uncorrected_1": {"var": "A10", "name": "false_legionnaires_mask"},
    "uncorrected_2": {"var": "A11", "name": "false_vaccine_operating_system"},
    "real_1": {"var": "A7", "name": "true_hospital_admissions"},
    "real_2": {"var": "A8", "name": "true_south_africa_variant"},
    "real_3": {"var": "A9", "name": "true_vaccine_trials"},
}
CORRECTED = ["false_1", "false_2", "false_3", "false_4"]


def label_stem(post: str, arm: str) -> str:
    """The loop field 1 value uk.sav's label shows for this post in this arm's block."""
    kind, k = post.rsplit("_", 1)
    if kind == "false":
        return {"control": f"{k}_control_uk", "nolink": f"{k}_nolink", "link": f"{k}_link"}[arm]
    return f"{k}_{'real' if kind == 'real' else 'uncorrected'}"


def picture_stem(post: str, arm: str) -> str:
    kind, k = post.rsplit("_", 1)
    if kind == "false":
        return f"{k}_{arm}2_uk"
    return f"{k}_{'real' if kind == 'real' else 'uncorrected'}"


# The cells: one per (corrected post, arm), one per shared post. Numbered 1..17.
CELLS: list[tuple[str, str | None]] = [(p, a) for p in CORRECTED for a in ARMS] + [
    (p, None) for p in POSTS if p not in CORRECTED
]


def cell_of(post: str, arm: str) -> int:
    key = (post, arm if post in CORRECTED else None)
    return CELLS.index(key) + 1


# Word-for-word transcriptions (typography normalised). Keys are picture stems.
# "text": the post's own text; "picture": words of the post's picture the condition quotes;
# "picture_diagram": the heading of a labelled diagram; "shared": a post shared inside the post;
# "comment": the user's correction; "card": the link preview's two lines.
POST_TEXT = {
    "false_1": {
        "text": "PSA:\nThis is Hypercapnia. It can be caused by rebreathing your own exhaled CO2 "
        "by wearing a mask CONTINUOUSLY!",
        "picture_diagram": "Main symptoms of Carbon dioxide toxicity",
    },
    "false_2": {
        "text": "Do you know this information about the vaccine they want to enter you?\nIt's \" "
        'innovative " and all of you who will put it will be their guinea pigs!',
        "picture": "The new vaccine for Covid-19 will be the first of its kind EVER. It will be "
        "an mRNA vaccine which will literally alter your DNA. It will wrap itself into your "
        "system. You will essentially become a genetically modified human being.",
    },
    "false_3": {
        "picture": '"There is not a SINGLE paper - not one - that has actually documented that '
        "the pathogen detected in one patient was transmitted through the air from another "
        'patient...which means every single mask mandate is based on a BELIEF, not on science."'
        "\n- DR. DAVID MARTIN",
    },
    "false_4": {
        "text": "WHO Admits High Threshold Cycles on PCR Tests Produce Massive COVID #False "
        "Positives\nWe've been Lied to about for 10 Months. Finally the WHO admits these PCR "
        'tests do not live up to the "Gold Standard".\nThe World Health Organization has now '
        "released guidance to laboratories around the world to reduce the cycle count in PCR "
        "tests to get a more accurate representation of COVID cases.",
        "shared": "The World Health Organization released a guidance memo, warning that high "
        "cycle thresholds on PCR tests will result in #False Positive results.",
    },
    "uncorrected_1": {
        "text": "Mask wearers beware... Worth checking it out.\nA caller to a radio talk show "
        "recently shared that his wife was hospitalized and told she had COVID and only a couple "
        "of days left to live. A doctor friend suggested she be tested for legionnaires disease "
        "because she wore the same mask every day all day long. Turns out it WAS legionnaires "
        "disease from the moisture and bacteria in her mask. She was given antibiotics and "
        'within two days was better. WHAT IF these "spikes" in COVID are really something else '
        "due to mask wearing??\nCopied and pasted - and checked - it's true!",
    },
    "uncorrected_2": {
        "picture": "DID YOU EVER WONDER WHY BILL GATES, A SOFTWARE DEVELOPER, BECAME THE EXPERT "
        'ON COVID-19?\nMicrosoft\nBECAUSE THE COVID-19 VACCINES ARE AN "OPERATING SYSTEM" '
        "DESIGNED TO PROGRAM HUMANS AND HACK THEIR BIOLOGICAL FUNCTIONS.",
    },
    "real_1": {
        "text": "ICYMI: We have published our weekly Covid-19 surveillance report: "
        "http://gov.uk/.../national-flu-and-covid-19-surveillance...\nIt shows hospital "
        "admission rates for Covid-19 have fallen in all regions and continue to be highest in "
        "the West Midlands.",
        "picture": "Weekly hospital admission rate per 100,000 population for new COVID-19 "
        "positive cases in England\nCoronavirus (COVID-19)\ndata from: 29 June 2020 to 07 "
        "February",
    },
    "real_2": {
        "text": "As part of our proactive sequencing work, we have identified some cases of the "
        "new variant of COVID-19 first identified in South Africa in a small number of "
        "localities across England. These have no travel links.\nTo swiftly respond to this, we "
        "are working in partnership with local authorities & NHS Test and Trace to ramp up "
        "targeted testing. This will enable closer monitoring and work to suppress the variant "
        "where it has been detected.\nMobile Test Units will be deployed in target areas and "
        "more home test kits will be available locally, whether you have coronavirus symptoms "
        "or not.\nEveryone should continue to follow national guidance and remember "
        "Hands-Face-Space.",
    },
    "real_3": {
        "text": "The COVID-19 vaccines work by teaching your immune system how to defend itself "
        "against attack from the virus.\nRead more: nhs.uk/covidvaccine",
        "picture": "The COVID-19 vaccine has been through the same rigorous clinical trials "
        "process as every other vaccine approved for use in the UK",
    },
}
COMMENT = {
    "false_1": "This is false. There's no evidence that masks cause CO2 poisoning.",
    "false_2": "False. The COVID-19 mRNA vaccine does not alter your DNA.",
    "false_3": "This is false. Airborne transmission of coronavirus can happen.",
    "false_4": "False. Tests can detect the COVID-19 virus.",
}
LINK = {
    "false_1": "https://www.bbc.co.uk/news/53108405",
    "false_2": "https://www.reuters.com/article/idUSL2N2L23EM",
    "false_3": "https://www.reuters.com/.../uk-factcheck-masks-idUSKBN29H2UO",
    "false_4": "https://www.bbc.co.uk/news/54270373",
}
CARD = {
    "false_1": "BBC.COM\nCoronavirus: 'Deadly masks' claims debunked",
    "false_2": "REUTERS.COM\nFact Check-The COVID-19 vaccine does not change recipients' "
    "genetic makeup",
    "false_3": "REUTERS.COM\nFact check: Research papers have put forward evidence for airborne "
    "transmission of SARS-CoV-2",
    "false_4": "BBC.COM\nCoronavirus testing: What is a false positive?",
}
# 4_link2_uk.png alone shows these legibly (the other versions pixelate them).
FALSE4_LINK_NAMES = [
    "Community Health Bureau",
    "26 January",
    "PHIZAL P·H·I",
    "Phizal Bathiudeen",
    "Just now",
]

# Words of the pictures that the condition does not quote: diagram labels, legends, the
# interface, the fact-check thumbnails. Read by eye; listed in text_in_image.
DIAGRAM_1 = (
    "Volume % in air / - 1% / - 3% / - 5% / - 8% / Visual / - Dimmed sight / Auditory / - "
    "Reduced hearing / Central / - Drowsiness / - Mild narcosis / - Dizziness / - Confusion / - "
    "Headache / - Unconsciousness / Skin / - Sweating / Respiratory / - Shortness of breath / "
    "Heart / - Increased heart rate and blood pressure / Muscular / - Tremor"
)
DIAGRAM_2 = (
    "cytosine / guanine / adenine / uracil / thymine / C / G / A / U / T / nitrogenous bases / "
    "base pair / sugar phosphate backbone / RNA / DNA"
)
LEGEND_R1 = (
    "Yorkshire and Humber / West Midlands / South West / South East / North West / North East / "
    "London / East of England / East Midlands / 0 / 10 / 20 / 30 / 40 / 50 / 60"
)
UI = "Like / Comment / Share"

PREFACE = (
    "Many people get news and information on social networks like Facebook, Twitter and "
    "WhatsApp these days."
)
LEAD = (
    "You were then shown posts from social media about coronavirus (COVID-19), one per page. "
    "This page showed this post:"
)
L_TEXT = "The post read:"
L_PICTURE = "The picture in the post read:"
L_DIAGRAM = "The picture in the post is a labelled diagram headed:"
L_SHARED = "The post shares another post, which read:"
L_COMMENT = "Under the post, a comment from another user read:"
L_CARD = "Below the comment, a link preview read:"
OUR_WORDS = [LEAD, L_TEXT, L_PICTURE, L_DIAGRAM, L_SHARED, L_COMMENT, L_CARD]

ACCURACY_Q = (
    "To the best of your knowledge, how accurate is the claim that (here the screen described "
    "the claim this post makes)?"
)
SHARE_Q = (
    "How likely would you be to share this post on social media (e.g., on Facebook, Twitter, "
    "WhatsApp, etc.)?"
)


def comment_text(post: str, arm: str) -> str | None:
    if post not in CORRECTED or arm == "control":
        return None
    return COMMENT[post] + (f" {LINK[post]}" if arm == "link" else "")


def quoted(post: str, arm: str) -> str:
    """The post's words as the condition quotes them, in screen order."""
    t = POST_TEXT[post]
    parts = []
    if "text" in t:
        parts.append(f"{L_TEXT}\n{t['text']}")
    if "picture_diagram" in t:
        parts.append(f"{L_DIAGRAM}\n{t['picture_diagram']}")
    if "picture" in t:
        parts.append(f"{L_PICTURE}\n{t['picture']}")
    if "shared" in t:
        parts.append(f"{L_SHARED}\n{t['shared']}")
    c = comment_text(post, arm)
    if c:
        parts.append(f"{L_COMMENT}\n{c}")
    if arm == "link" and post in CORRECTED:
        parts.append(f"{L_CARD}\n{CARD[post]}")
    return "\n\n".join(parts)


def arm_text(post: str, arm: str) -> str:
    return f"{PREFACE}\n\n{LEAD}\n\n{quoted(post, arm)}\n\n<image>"


# ---------------------------------------------------------------------------
# Pictures
# ---------------------------------------------------------------------------


def image_id(post: str, arm: str) -> str:
    return f"{STUDY_ID}_{picture_stem(post, arm)}"


def picture_file(post: str, arm: str) -> Path:
    return PICS / f"{picture_stem(post, arm)}.png"


def text_in_image(post: str, arm: str) -> str:
    t = POST_TEXT[post]
    words: list[str] = []
    if post == "false_4" and arm == "link":
        words += FALSE4_LINK_NAMES[:2]
    if "text" in t:
        lines = t["text"].split("\n")
        if post == "false_4" and arm == "link":  # the signature sits under the first line
            lines.insert(1, FALSE4_LINK_NAMES[2])
        words += lines
    if "picture_diagram" in t:
        words.append(t["picture_diagram"])
        words.append(DIAGRAM_1)
    if "picture" in t:
        words += t["picture"].split("\n")
    if post == "false_2":
        words.append(DIAGRAM_2)
    if post == "real_1":
        words.append(LEGEND_R1)
    if "shared" in t:
        if arm == "link":
            words += FALSE4_LINK_NAMES[3:]
        words.append(t["shared"])
    words.append(UI)
    c = comment_text(post, arm)
    if c:
        words.append(c)
    if arm == "link" and post in CORRECTED:
        words += CARD[post].split("\n")
        if post in ("false_2", "false_3"):
            words.append("REUTERS" if post == "false_2" else "REUTERS FACT CHECK")
    return " / ".join(words)


_BLUR = "The poster's name and profile picture at the top are pixelated."
_UI = "Below it, the Like, Comment and Share bar."
_COMMENT = (
    " Under the bar, a grey comment bubble from another user, whose name and picture are "
    "pixelated, with the comment's words."
)
_CARD = {
    "false_1": " The comment ends with a blue BBC link, and below it a link-preview card: a "
    "small photograph of a mannequin head wearing a surgical mask beside 'BBC.COM' and the "
    "article's title.",
    "false_2": " The comment ends with a blue Reuters link, and below it a link-preview card "
    "with a grey Reuters logo beside 'REUTERS.COM' and the fact check's title. A line of text "
    "below the card is cut off by the frame.",
    "false_3": " The comment ends with a blue Reuters link, and below it a link-preview card "
    "with a 'REUTERS FACT CHECK' thumbnail beside 'REUTERS.COM' and the fact check's title.",
    "false_4": " The comment ends with a blue BBC link, and below it a link-preview card: a "
    "small photograph of cars at a roadside testing site beside 'BBC.COM' and the article's "
    "title.",
}
_POST_DESC = {
    "false_1": "A screenshot of a Facebook post. {blur} The post's text is above a large "
    "anatomical diagram of a human head and torso headed 'Main symptoms of Carbon dioxide "
    "toxicity', with a colour key of CO2 volume percentages and labelled symptoms for each "
    "body system in green, blue, purple and red. {ui}",
    "false_2": "A screenshot of a Facebook post. {blur} A small yellow face emoji follows "
    "'you?'. Below the text, a shared image: large black text about the mRNA vaccine above a "
    "diagram of an RNA strand and a DNA double helix in green with coloured bases, flanked by "
    "the chemical structures of the bases with their names. A grey 'hidden' eye icon sits at "
    "the image's corner. {ui}",
    "false_3": "A screenshot of a Facebook post with no text of its own. {blur} The post is an "
    "image: a white rounded card on a pale blue and mustard-yellow background, a large yellow "
    "quotation mark above a quotation in dark serif type, attributed below in capitals. {ui}",
    "false_4": "A screenshot of a Facebook post. {blur} A fire emoji ends the first line and a "
    "row of small emoji sits under it, then a pixelated signature line, then two paragraphs. "
    "Below them the post shares another Facebook post, whose author's name and picture are "
    "pixelated, with large text and a photograph of a man in glasses and a dark suit pressing "
    "his fingertips to his temples, in front of a blue World Health Organization backdrop. "
    "{ui}",
    "uncorrected_1": "A screenshot of a Facebook post that is text only. {blur} A yellow "
    "warning-sign emoji follows 'Mask wearers beware...'. {ui}",
    "uncorrected_2": "A screenshot of a Facebook post with no text of its own. {blur} The post "
    "is a meme with a black background: white capitals above and below a photograph of Bill "
    "Gates, smiling slightly, in front of a sign with the Microsoft logo. {ui}",
    "real_1": "A screenshot of a Facebook post. {blur} The text has a blue gov.uk link. Below "
    "it, a second pixelated name, and an image: a purple-headed line chart of weekly COVID-19 "
    "hospital admission rates for nine English regions, one coloured line each, from late June "
    "2020 to early February, rising to peaks in January and falling at the end; a legend lists "
    "the regions; a green tab reads 'Coronavirus (COVID-19)' and a purple one gives the data's "
    "dates. {ui}",
    "real_2": "A screenshot of a Facebook post that is text only, four paragraphs. {blur} {ui}",
    "real_3": "A screenshot of a Facebook post. {blur} The text has a blue nhs.uk link. Below "
    "it, a photograph of a laboratory microscope's objective lenses over a glass slide held in "
    "a blue-gloved hand, a pixelated logo at the top right, and white text on a purple band "
    "along the bottom. {ui}",
}


def description(post: str, arm: str) -> str:
    blur = _BLUR
    if post == "false_4" and arm == "link":
        blur = (
            "Unlike the other versions of this post, the poster's page name, 'Community Health "
            "Bureau', its date, '26 January', and the shared post's author, 'Phizal "
            "Bathiudeen', are legible, as is the signature line; the profile pictures are "
            "small logos."
        )
    out = _POST_DESC[post].format(blur=blur, ui=_UI)
    if post == "false_4" and arm == "link":
        out = out.replace("then a pixelated signature line", "then a signature line").replace(
            "whose author's name and picture are pixelated, ", ""
        )
    if comment_text(post, arm):
        out += _COMMENT
    if arm == "link" and post in CORRECTED:
        out += _CARD[post]
    return out


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for post, arm in CELLS:
        a = arm or "control"
        f = picture_file(post, a)
        where = (
            "a false post whose version varies by condition"
            if arm
            else ("a post shown the same way in all three conditions")
        )
        out[image_id(post, a)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "source": f"OSF p6xjs, Materials/UK/{f.name}: the UK picture uk.sav's loop "
            f"variables label '{label_stem(post, a)}' ({where}; {POSTS[post]['var']}_dv_*). "
            "Fetched 21 Dec 2026.",
            "licence": "A stimulus of OSF p6xjs, which sets no licence: the authors' screenshot "
            "of a real Facebook post, names pixelated. Not redistributed.",
            "text_in_image": text_in_image(post, a),
            "description": description(post, a),
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


def fold(text: str) -> str:
    """What OCR can tell apart: letters and digits, case and look-alikes folded."""
    text = unicodedata.normalize("NFKD", text.translate(_HOMOGLYPHS))
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.translate(str.maketrans({"l": "i", "|": "i", "1": "i", "0": "o"}))
    return re.sub(r"[^a-z0-9]", "", text)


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
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY, "x0": o.boundingBox.minX])
        }
    }
    out[path] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""

# Quoted words OCR misreads, each confirmed by eye (folded forms): Vision reads "will" cut by
# a hidden-image icon at the picture's edge as "wilf" in two pictures, and the warning-sign
# emoji after "beware..." as the letter "A".
OCR_FOLD_FIXES = {"covidi9wiii": "covidi9wiif", "bewareworth": "bewareaworth"}
# Thumbnail logos printed inside the link cards, which OCR reads between a title's two lines.
THUMBNAIL_LINES = {"REUTERS", "REUTERS'", "FACT CHECK"}
# Cyrillic look-alikes OCR returns for Latin letters (it reads "BBC.COM" with a Cyrillic Es).
_HOMOGLYPHS = str.maketrans(
    {"\u0421": "C", "\u0412": "B", "\u0441": "c", "\u0443": "y", "\u0448": "w", "\u0422": "T"}
)


def run_ocr() -> list[str]:
    """Every word the condition quotes must be read, in order, from its picture."""
    keys = [(p, a or "control") for p, a in CELLS]
    paths = {k: picture_file(*k) for k in keys}
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocrbin"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for p in paths.values()]], check=True, capture_output=True
        )
    raw = json.loads(res.stdout)
    problems = []
    read = {}
    for k, p in paths.items():
        lines = sorted(raw[str(p)], key=lambda ln: (round(ln["y"] * 60), ln["x0"]))
        read[p.name] = [ln["text"] for ln in lines]
        got = fold(" ".join(t for t in read[p.name] if t not in THUMBNAIL_LINES))
        for bad, ocr in OCR_FOLD_FIXES.items():
            got = got.replace(ocr, bad)
        q = quoted(*k)
        for label in OUR_WORDS:
            q = q.replace(label, "\n")
        for chunk in q.split("\n"):
            if chunk.strip() and fold(chunk) not in got:
                problems.append(f"{p.name}: not read: {chunk!r}")
        if k == ("false_4", "link"):
            for w in FALSE4_LINK_NAMES[:2] + FALSE4_LINK_NAMES[3:]:
                if fold(w) not in got:
                    problems.append(f"{p.name}: name not read: {w!r}")
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return problems


# ---------------------------------------------------------------------------
# The instrument and the data
# ---------------------------------------------------------------------------


def dv_var(post: str, dv: str, arm: str) -> str:
    return f"{POSTS[post]['var']}_dv_{dv}_{arm}"


@cache
def sav() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(SAV))
    return df, meta


def check_instrument() -> None:
    _, meta = sav()
    labels = meta.column_names_to_labels
    acc = "To the best of your knowledge, how accurate is the claim that [Field-3]?"
    for post in POSTS:
        for arm in ARMS:
            stem = label_stem(post, arm)
            assert clean(labels[dv_var(post, "accurate", arm)]) == f"{stem} - {acc}", (post, arm)
            assert clean(labels[dv_var(post, "share", arm)]) == f"{stem} - {SHARE_Q}", (post, arm)
            assert picture_file(post, arm).exists(), (post, arm)
    vl = meta.variable_value_labels
    for post in POSTS:
        for arm in ARMS:
            assert vl[dv_var(post, "accurate", arm)] == {
                3.0: "Very accurate",
                2.0: "Somewhat accurate",
                1.0: "Not very accurate",
                0.0: "Not at all accurate",
            }
            assert vl[dv_var(post, "share", arm)] == {
                3.0: "Very likely",
                2.0: "Somewhat likely",
                1.0: "Not very likely",
                0.0: "Not at all likely",
            }
    # the questionnaire document says the same, and holds the preface
    q = clean(QUEX.read_text())
    assert "dv_accurate To the best of your knowledge, how accurate is the claim that " in q
    assert f"dv_share {SHARE_Q}" in q
    assert f"preface_tmts {PREFACE} We are now going to show you 9 posts" in q
    # uk.sav's debrief names exactly these six false claims
    debrief = clean(labels["debrief_1"])
    for claim in [
        "masks cause CO2 poisoning",
        "tests cannot detect COVID-19 virus",
        "Covid-19 was not airborne",
        "mRNA vaccines may be altering people's DNA",
        "Legionnaires' disease from her mask",
        "Covid-19 vaccines are operating systems",
    ]:
        assert claim in debrief, claim
    assert "debunked by news outlets such as BBC or Reuters" in debrief


@cache
def people() -> pd.DataFrame:
    """The authors' 1,000, each with their arm."""
    df, _ = sav()
    assert len(df) == N_FILE and df["ResponseId"].is_unique
    n = {}
    for arm in ARMS:
        cols = [dv_var(p, dv, arm) for p in POSTS for dv in ("accurate", "share")]
        n[arm] = df[cols].notna().sum(axis=1)
    keep = (df["consent"] == 1) & df["debrief_1"].notna()
    d = df[keep].copy()
    assert len(d) == N_BUILT
    answered = pd.DataFrame(n)[keep]
    assert ((answered > 0).sum(axis=1) == 1).all()  # one arm each
    assert set(answered.max(axis=1)) == {18}  # all 18 answers of that arm
    d["arm"] = answered.idxmax(axis=1)
    assert d["arm"].value_counts().to_dict() == ARM_N
    others = pd.DataFrame(n)[~keep]
    partial = others[(others > 0).any(axis=1)]
    assert len(partial) == DROPPED_PARTIAL
    assert sorted(partial.max(axis=1)) == [6, 10, 16, 18]
    return d


GENDER_MISSING = {98}
INCOME_MISSING = {98, 99}
IDEOLOGY_MISSING = {99}
PERSONA = {  # persona field -> (uk.sav variable, codes left absent)
    "age_band": ("age", set()),
    "gender": ("gender", GENDER_MISSING),
    "education": ("education", set()),
    "income": ("income", INCOME_MISSING),
    "region": ("region", set()),
    "party_id": ("pid", set()),
    "ideology": ("ideology", IDEOLOGY_MISSING),
}


def persona(r: Any) -> dict[str, str | None]:
    _, meta = sav()
    out: dict[str, str | None] = {}
    for field, (var, missing) in PERSONA.items():
        v = r[var]
        if pd.isna(v) or int(v) in missing:
            out[field] = None
            continue
        out[field] = clean(meta.variable_value_labels[var][float(v)])
    return out


def derive() -> pd.DataFrame:
    recs = []
    for _, r in people().iterrows():
        per = persona(r)
        for post in POSTS:
            arm = r["arm"]
            acc, share = r[dv_var(post, "accurate", arm)], r[dv_var(post, "share", arm)]
            assert acc in (0, 1, 2, 3) and share in (0, 1, 2, 3)
            recs.append(
                {
                    "participant_id": r["ResponseId"],
                    "cell": cell_of(post, arm),
                    "accuracy": int(acc),
                    "sharing": int(share),
                    **per,
                }
            )
    return pd.DataFrame(recs)


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def recipe() -> dict[str, Any]:
    arms = []
    for i, (post, arm) in enumerate(CELLS):
        a = arm or "control"
        arms.append(
            {
                "raw": i + 1,
                "condition_num": i,
                "factors": {
                    "correction": CORRECTION[arm] if arm else "none",
                    "post": POSTS[post]["name"],
                },
                "text": arm_text(post, a),
                "images": [image_id(post, a)],
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": "Short user corrections on COVID-19 misinformation posts (UK): nine real "
        "Facebook posts, four false ones shown with no correction, a user's comment saying it "
        "is false, or that comment with a BBC or Reuters fact-check link; how accurate the "
        "claim is and how likely the person would be to share it (Kantar, March 2021)",
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"{CITATION}\n\nTHIS RECIPE: one row per person per post per question (9 "
        "posts, accuracy and sharing). 17 conditions: four false posts x three versions, and "
        "five posts shown the same way in every condition.\n\nGENERATED by "
        "scripts/gen_osf_p6xjs.py; its docstring follows.\n\n" + (__doc__ or "").strip(),
        "condition": {
            "source_var": "cell",
            "factors": ["correction", "post"],
            "considered_and_rejected": {
                "condition (assignment)": "not a column in uk.sav; read from which loop block "
                "holds the person's answers (_control, _nolink, _link), asserted one block "
                "each. Carried in the text only where the screen differed: the five posts "
                "shown the same way in every condition are one condition each",
                "post order": "uk.sav records no display order for the loop; earlier posts "
                "cannot be narrated (see notes)",
                "pid2": "inconsistent value labels (see notes)",
                "religion, language": "asked only of those who refused consent; empty",
            },
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "accuracy",
                "task_num": 0,
                "question": ACCURACY_Q,
                "scale": {
                    "min": 1,
                    "max": 4,
                    "min_label": "Not at all accurate",
                    "max_label": "Very accurate",
                },
                "response_recode": {0: 1, 1: 2, 2: 3, 3: 4},
            },
            {
                "var": "sharing",
                "task_num": 1,
                "question": SHARE_Q,
                "scale": {
                    "min": 1,
                    "max": 4,
                    "min_label": "Not at all likely",
                    "max_label": "Very likely",
                },
                "response_recode": {0: 1, 1: 2, 2: 3, 3: 4},
            },
        ],
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA},
        "persona_missing": {},
    }


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_instrument()
    return {
        RAW / DATA_FILE: derive().to_csv(index=False),
        IMAGE_RECIPES / f"{STUDY_ID}_{EXPERIMENT}.yaml": dump(recipe()),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ocr", action="store_true", help="re-read every picture (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    args = ap.parse_args()
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or f"OCR agrees with all {len(CELLS)} pictures")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(CELLS)} {STUDY_ID} entries)")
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
