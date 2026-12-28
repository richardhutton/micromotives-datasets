#!/usr/bin/env python3
"""Write recipes/liverpool_arcoes_294.yaml: which of two power cuts North West England
electricity bill-payers would pay a one-off sum to avoid.

    uv run python scripts/gen_liverpool_arcoes_294.py --prep    # check the files, code the data
    uv run python scripts/gen_liverpool_arcoes_294.py           # write the recipe
    uv run python scripts/gen_liverpool_arcoes_294.py --check   # exit 1 if the recipe differs

University of Liverpool DataCat record 294, "ARCoES Valuing continuous electricity supply
subproject", doi 10.17638/datacat.liverpool.ac.uk/294 (Morrissey K, Dean M; data owner Plater
AJ; EPSRC EP/I035390/1). CC BY 4.0 on every file of the record. Paper: Morrissey K, Plater A,
Dean M (2018), "The cost of electric power outages in the residential sector: A willingness to
pay approach", Applied Energy 212: 141-150, doi 10.1016/j.apenergy.2017.12.007 (closed access;
the Liverpool repository copy, livrepository 3013327, did not answer on 28 Dec 2026, so only
its abstract was read).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/liverpool_arcoes_294/, gitignored; every file of the record, downloaded 28 Dec
2026, with the record page as datacat_294_record.html)
  WTP electricity Main Block {1,2} SurveyMonkey.pdf   THE INSTRUMENT. SurveyMonkey printouts
        (wkhtmltopdf, created 2 Nov 2015, after fielding), identical text but for "Block 1/2"
        in the page header (asserted). Each choice card is a table IMAGE on its own page
        (pages 9-16), with the question beneath it as text.
  WTP electricity Survey CE Block {1,2} output data.xls   the SurveyMonkey export, one sheet,
        two header rows (question; sub-label), then one row per respondent: 148 in block 1,
        153 in block 2. No respondent id: CollectorID is one value per block (the survey
        link). The answers are the option labels as text.
  ARCoES Valuing continuous electricity Metadata README.pdf   the design (Ngene, 2 blocks of 8
        cards, a respondent saw one block), the panel (PureProfile, electricity bill-payers in
        north west England, autumn 2015) and the column guide.
  CE attributes and Ngene syntax.pdf   the attributes and levels and the Ngene syntax. The
        generated design matrix is NOT deposited.
  The two focus group transcripts and the "Master Table" of earlier WTP studies: background,
        not used.

READING THE CARDS. pdfimages extracts each card page's image (pages 8-16, one large image per
page beside the radio-button glyphs; page 8 is the worked example). The 16 cards were read by
eye from the extracted images and transcribed into CARDS below; that reading was then checked
cell by cell against macOS Vision OCR of the same images upscaled 3x (28 Dec 2026), which
agreed on every word and amount, its only differences being OCR noise ("3 hours" or "Shours"
for 8 hours, "E" or "€" for "£", dropped commas in "Payment, once off", which the zoomed
images show). tests/test_gen_liverpool_arcoes_294.py repeats that OCR independently where the
machine has swiftc. Each card's image is pinned here by the sha256 of its decoded pixels
(pdfimages' PGM), so a different deposit cannot pass for this one.

WHAT THE CARDS SHOW. Two columns, "Option 1" and "Option 2", and five rows: "Season",
"Duration", "Day of the Week", "Time of Day" and the payment, whose label is "Pay, once off"
on block 1's cards 1-3 and "Payment, once off" on every other card. Levels as printed: Summer
/ Winter; 20 mins, 1 hour, 4 hours, 8 hours; Weekday / Weekend; Peak / Off-Peak; £1, £5, £10,
£25. Block 1 card 6 prints its amounts as "10" and "5", with no pound sign; kept as printed.
The survey's labels outrank the Ngene file's ("Not Winter", "Weekend / Bank Holiday", 0.33
hours). In every card the two options differ on season, day and time of day, and pair 20 mins
with 8 hours or 1 hour with 4 hours (asserted).

BLOCK 1 SHOWS CARD 1 TWICE. The images on pages 9 and 10 of the block 1 printout (questions 12
and 13) are distinct PDF objects with byte-identical pixels: the same card, Summer / 20 mins /
Weekend / Off-Peak / £1 against Winter / 8 hours / Weekday / Peak / £25. The printout was made
after fielding, so it shows the survey as it ran. The answers agree: 90% of block 1 give the
same answer to 12 and 13, against 60% expected if they were independent cards with those
margins (the highest agreement of any pair in the block). So block 1 respondents met seven
distinct cards, one of them twice, and the Ngene design's 16th card was never shown. A row
cannot say which showing it was (QC rule 24), and this repeat was not designed, so it is fixed
here rather than declared: question 13 is NOT built (139 answers left out), question 12 is.
Counted with its repeat, the 16 printed cards are level-balanced (each duration and amount 8
times in 32 options, each binary level 16 times; asserted), which an Ngene design is and which
also holds if card 2 was meant to be a different £1/£25 card. The Ngene syntax's conditions (no
20 mins at £25, no 8 hours at £1) do not hold in block 2 (cards 3 and 5 make both pairings;
asserted): the conditions reference level values the A attribute does not have, so they
constrained nothing, and they are not used as a check.

ORDER. The cards are printed in a fixed order, as questions 12-19 with fixed numbers, and
nothing says SurveyMonkey shuffled them, so task_num is the card's place in its block (0-7).

WHAT EACH ROW SAYS (the condition)
  shared_context, word-for-word from page 8 ("Electricity supply scenarios"): "Imagine that
    there is a power cut affecting your whole neighbourhood.", the paragraph introducing the
    choices and its five bullets (what each attribute means: "the time of day as either 'peak',
    e.g. early evening when most people are typically at home, or 'off-peak'", the season as
    "'winter' or 'not winter'"), and the paragraph saying what paying means and asking for the
    one "you most want to avoid". OURS: "- " bullets and line breaks. The bullets say "not
    winter" and the cards say "Summer": both are what respondents read, and both are kept.
    "For the next eight questions" is kept, as ukds_7886 kept "a series of 8 choices": it says
    how many choices there were, not which one the row is (QC rule 15 tests the latter).
  Each arm: the card's table, one option at a time: "Option 1", then "<row label>: <cell>" for
    its five rows in the printed order; the same for "Option 2". OURS: the colons and line
    breaks. The table was an image; its words are stated as text, as ukds_7886 stated its
    printed tables, because the row's text is the only channel and every cell is words.
  LEFT OUT: "This is Part 2 of the survey." (mechanics); "There is an example of a power cut
    scenario below." and the example card (page 8): a worked example of the format whose own
    labels ("option1", "To avoid, amount to pay", "Not winter", "Weekend / Bank Holiday", "20
    minutes") differ from every fielded card, so carrying it would put a second, unanswered
    table with other words beside the one the row is about (CONVENTIONS, "Attribute
    definitions read before a choice task": keep definitions, leave out examples);
    "Choice Experiment Scenario <k>" and "Power cut scenario <k>" (a row cannot say where it
    sat in a sequence). NOT SHOWN either: the welcome page (the survey's purpose, flooding of
    coastal power stations) and Part 1 (questions 1-11: own generation, heating, cooking fuel,
    past power cuts, what would be hard to manage in an 8-hour summer or winter cut, how well
    the household would manage 24 hours), which are questions and framing before Part 2, not
    the choice task's text.

OUTCOME. The question beneath every card, word-for-word: "If these were the only two options
available to you, which power cut would you prefer to avoid? Please select either option 1 or
option 2", then, on a new line, OURS: '1 means "option 1"; 2 means "option 2".' (the two radio
labels, word-for-word). Unordered, 1-2: the data's "option 1" -> 1, "option 2" -> 2.

FACTORS (structured metadata, one per attribute per option): o1_season .. o1_payment and
o2_season .. o2_payment, each the printed cell ("10" stays "10").

WHO. Block 1: 148 rows in the file, of whom 140 answered question 12 (8 answered nothing from
Part 2 on, one more stopped after question 13). Block 2: 153, of whom 144 answered all eight.
Ids are "arcoes294_b<block>_<row>", the row's place in its block's file (1-based): the export
has no respondent id, and the two files are separate surveys (CollectorIDs 75738135 and
75741288), so nobody is in both. Dates 28-29 Oct 2015 (StartDate).

PERSONA (Part 3, after the choices; the export's text labels, non-breaking spaces normalised
to spaces, words unchanged):
  - employment <- question 22 "Please select the option that best describes your working
    status" (a single choice). Crosswalk scheme uk_liverpool_arcoes_294: "Employed full time (at
    least 30 hours per week)" -> Employed full time; "Employed part time (less than 30 hours
    per week)" -> Employed part time; Retired; "Long term sick or disabled" -> Disabled; "Home
    Duties / looking after family" and "Carer" -> Other; "Unemployed" -> Unemployed looking (as
    every existing scheme maps a plain "Unemployed"; the flattened crosswalk allows no other).
  - head_of_household_occupation <- question 23, free text, stripped of surrounding spaces,
    otherwise as typed.
  - age_band <- question 24, the bands as exported ("16 - 29", "30 - 34", ..., "85 and over").
  - gender <- question 25: Male, Female, Other (one, block 2). The readme lists "Prefer not to
    say"; nobody's answer reads so.
  - income <- question 26 "Annual household income": "Less than £10,000" .. "£80,000 and
    over"; "Prefer not to answer" blank. Crosswalk scheme uk_liverpool_arcoes_294, arithmetic,
    each band to the narrowest existing UK band that holds it (the k7tw5 rule), matching the
    schemes that already carry the same labels: "Less than £10,000" -> under £10,000 per year;
    "£10,000 - £19,999" -> under £20,000 per year; "£20,000 - £29,999" and "£30,000 - £39,999"
    -> their own canonical bands; "£40,000 - £59,999" -> £40,000 to £59,999 per year; "£60,000
    - £79,999" -> £60,000 to £99,999 per year; "£80,000 and over" -> £71,152 or more (as
    uk_5vji8x maps "More than £80,000"). No canonical value added.
  - household_size <- question 27, 1-6 as exported. The dropdown's options are not printed,
    so whether 6 is a top code cannot be shown; it is the label the respondent chose.
  - children_under_5 <- question 28: 0, 1, 2, "3 or more".
  - people_home_daytime <- question 29 "How many people, including children and babies, are
    usually at home in the daytime during a normal working week (Monday to Friday)?": "1
    person" .. "4 or more people". It is marked required, yet 62 of the 283 who finished have
    it blank and nobody's answer reads "None", its first option. A blank may be "None"
    lost in the export; that is not recorded, so a blank stays blank.
  - medical_need_electricity <- question 30 (medical equipment or heating for a disability or
    long-term illness): Yes / No.
  - urban_rural <- question 31: City, Suburbs, Large town, Small town, Village, "Hamlet / small
    village or isolated dwelling in open countryside".
  - housing_type <- question 33: the four printed types, "Flat share / house share" (one, as
    exported), and "Other (please specify)" rendered "Other" (one; the write-in is blank).
  Not used: question 32 (ever lived in a hamlet), questions 20-21 (about the choice task), and
  Part 1 (above). No region field: the whole panel was drawn from north west England (the
  readme), which is the background, not something a respondent answered.

JEV. Not run. recipe_prep.py reads a deposit's variable and value labels; this export has
neither (its columns are question texts and its answers are the labels themselves), and the
assignment is the file itself, one per block. Every persona column above is named by question
number in the readme's column guide (H .. BO), and each was matched to its question by its
header text.

ANSWER KEY (tests/test_gen_liverpool_arcoes_294.py). The paper's full text was unreachable
(closed access; the Liverpool repository copy did not answer), so only its abstract could be
compared, and it cannot be reproduced: its estimates come from a mixed logit with household
covariates. The abstract: "£5.29 to avoid having power outages in peak periods, £7.37 to have
outages during the week rather than the weekend or bank holiday, and £31.37 to avoid power
outages in winter". A conditional logit on the built rows (choose the cut to avoid; winter,
peak, weekday, hours, amount) agrees on the ordering that matters most: winter is by far the
largest and most certain effect (WTP about £58, z about 10), peak is positive (about £9, not
significant), and the amount is negative (z about -2.7). It does NOT reproduce the weekday
direction: weekday cuts come out slightly more avoided (about £6, not significant), where the
abstract has weekend cuts more avoided. That is recorded, not tuned away. The tests check the
winter and peak signs and the winter ordering, re-derive the cards by OCR and the card mapping
and answers from the export, all without the generator.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import tempfile
from collections import Counter
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "liverpool_arcoes_294"
RAW = REPO / "data" / "raw" / STUDY_ID
PDF = {b: RAW / f"WTP electricity Main Block {b} SurveyMonkey.pdf" for b in (1, 2)}
XLS = {b: RAW / f"WTP electricity Survey CE Block {b} output data.xls" for b in (1, 2)}
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

BLOCKS = (1, 2)
CARDS_PER_BLOCK = tuple(range(1, 9))
N_FILE = {1: 148, 2: 153}
NOT_BUILT = {(1, 2)}  # block 1's question 13 repeats card 1 (docstring)

# --- the cards (read from the images; docstring) --------------------------------------------
ATTRS = ("season", "duration", "day", "time", "payment")
ROW_LABEL = {
    "season": "Season",
    "duration": "Duration",
    "day": "Day of the Week",
    "time": "Time of Day",
}
PAY_SHORT, PAY_LONG = "Pay, once off", "Payment, once off"
LEVELS: dict[str, tuple[str, ...]] = {
    "season": ("Summer", "Winter"),
    "duration": ("20 mins", "1 hour", "4 hours", "8 hours"),
    "day": ("Weekday", "Weekend"),
    "time": ("Peak", "Off-Peak"),
    "payment": ("£1", "£5", "£10", "£25", "10", "5"),
}
Option = tuple[str, str, str, str, str]
# (block, card) -> (payment row label, option 1, option 2); cells in ATTRS order.
CARDS: dict[tuple[int, int], tuple[str, Option, Option]] = {
    (1, 1): (
        PAY_SHORT,
        ("Summer", "20 mins", "Weekend", "Off-Peak", "£1"),
        ("Winter", "8 hours", "Weekday", "Peak", "£25"),
    ),
    (1, 2): (
        PAY_SHORT,
        ("Summer", "20 mins", "Weekend", "Off-Peak", "£1"),
        ("Winter", "8 hours", "Weekday", "Peak", "£25"),
    ),
    (1, 3): (
        PAY_SHORT,
        ("Winter", "8 hours", "Weekend", "Off-Peak", "£25"),
        ("Summer", "20 mins", "Weekday", "Peak", "£1"),
    ),
    (1, 4): (
        PAY_LONG,
        ("Summer", "8 hours", "Weekday", "Off-Peak", "£25"),
        ("Winter", "20 mins", "Weekend", "Peak", "£1"),
    ),
    (1, 5): (
        PAY_LONG,
        ("Winter", "1 hour", "Weekday", "Off-Peak", "£10"),
        ("Summer", "4 hours", "Weekend", "Peak", "£5"),
    ),
    (1, 6): (
        PAY_LONG,
        ("Winter", "4 hours", "Weekday", "Peak", "10"),
        ("Summer", "1 hour", "Weekend", "Off-Peak", "5"),
    ),
    (1, 7): (
        PAY_LONG,
        ("Winter", "4 hours", "Weekday", "Peak", "£5"),
        ("Summer", "1 hour", "Weekend", "Off-Peak", "£10"),
    ),
    (1, 8): (
        PAY_LONG,
        ("Summer", "1 hour", "Weekend", "Peak", "£5"),
        ("Winter", "4 hours", "Weekday", "Off-Peak", "£10"),
    ),
    (2, 1): (
        PAY_LONG,
        ("Winter", "1 hour", "Weekday", "Off-Peak", "£5"),
        ("Summer", "4 hours", "Weekend", "Peak", "£10"),
    ),
    (2, 2): (
        PAY_LONG,
        ("Summer", "20 mins", "Weekday", "Off-Peak", "£5"),
        ("Winter", "8 hours", "Weekend", "Peak", "£10"),
    ),
    (2, 3): (
        PAY_LONG,
        ("Summer", "20 mins", "Weekday", "Peak", "£25"),
        ("Winter", "8 hours", "Weekend", "Off-Peak", "£1"),
    ),
    (2, 4): (
        PAY_LONG,
        ("Winter", "4 hours", "Weekend", "Peak", "£1"),
        ("Summer", "1 hour", "Weekday", "Off-Peak", "£25"),
    ),
    (2, 5): (
        PAY_LONG,
        ("Summer", "8 hours", "Weekday", "Peak", "£1"),
        ("Winter", "20 mins", "Weekend", "Off-Peak", "£25"),
    ),
    (2, 6): (
        PAY_LONG,
        ("Summer", "4 hours", "Weekend", "Peak", "£25"),
        ("Winter", "1 hour", "Weekday", "Off-Peak", "£1"),
    ),
    (2, 7): (
        PAY_LONG,
        ("Winter", "20 mins", "Weekend", "Off-Peak", "£10"),
        ("Summer", "8 hours", "Weekday", "Peak", "£5"),
    ),
    (2, 8): (
        PAY_LONG,
        ("Winter", "1 hour", "Weekend", "Peak", "£10"),
        ("Summer", "4 hours", "Weekday", "Off-Peak", "£5"),
    ),
}
# sha256 of each card image's decoded pixels (pdfimages, PGM), by (block, card).
# (1, 1) and (1, 2) are the same pixels: block 1 shows card 1 twice (docstring).
CARD_SHA256 = {
    (1, 1): "6c79a0b9b2327edccf7bf8f7a1aa579db0da0846b6be74050f549903ef0795f8",
    (1, 2): "6c79a0b9b2327edccf7bf8f7a1aa579db0da0846b6be74050f549903ef0795f8",
    (1, 3): "aebcd2d97852371073f7b895d7659d6df310c26890aa8d7f76846846fcb47f5e",
    (1, 4): "785f8723cf334b44d93311595cb15cbbe4ce18975dbbd5d3ab62e0f903cb7020",
    (1, 5): "0b685efb6ad4e17513a1aa8f07384933213caaf57510bb2c030f7ece65960389",
    (1, 6): "f9b1609fa0bcc9388c11cb4c88224e9ee3662c2dfe32677c6e7cc62455a2c9e6",
    (1, 7): "2c0016baf47be4e47ecee257fb31f11507bdcfcc978f2c81b6b0b110a981f357",
    (1, 8): "c223eebbdd0b34e6929c197d9ff8075432e737229cb77cb56635572d5ef390af",
    (2, 1): "449c4cc78a35483b9ac12f123cea9057167fbe4bec2f3eeda16b2533da96d8ed",
    (2, 2): "b102a794ae1e75abc972330a0fa2acf69406cd39d85b8ee3fa6c73f0e2cdf076",
    (2, 3): "a130947f3844ea1de59050f8f64db2e3eb8e063a060ebde4def1e049bd317137",
    (2, 4): "db7d16935e0584460ff6db6ff9e6448638a0053ccb429d9af6285a071bdfac1d",
    (2, 5): "8115ca1be8ba3dc3063744b446678ce33bbd4ad65c6004324f837b0f98608ae7",
    (2, 6): "0c48427764fe3697529d08bf4fddfd079d82c8756518254297bb3843ecfa8aa1",
    (2, 7): "c7c4c1652304d3254da4cbd9bab0a04640e4f3a8b23e2516f6ebcea72844e31d",
    (2, 8): "654d7a14460270ca77e9d21afc82ab6ed89fb37af53f9b48327c69754f7843aa",
}
PRICE = {"£1": 1, "£5": 5, "£10": 10, "£25": 25, "10": 10, "5": 5}
HOURS = {"20 mins": 1 / 3, "1 hour": 1.0, "4 hours": 4.0, "8 hours": 8.0}

# --- running text (page 8 and the card pages) -----------------------------------------------
NEIGHBOURHOOD = "Imagine that there is a power cut affecting your whole neighbourhood."
INTRO = (
    "For the next eight questions you will be presented with a choice between two alternative "
    "power cut situations and an associated one-off price to pay to avoid the power cut. Each "
    "alternative includes:"
)
BULLETS = (
    "the duration of the cut, e.g. 1 hr",
    "the time of day as either 'peak', e.g. early evening when most people are typically at "
    "home, or 'off-peak'",
    "the time of week as either 'weekday' or 'weekend / Bank Holiday'",
    "the season as either 'winter' or 'not winter'",
    "the one-off amount you would pay to avoid the power cut",
)
PAYING = (
    "Imagine that by paying the one-off price shown, you could avoid the power cut and have an "
    "uninterrupted supply. These are hypothetical situations and, taking into account your "
    "household's electricity needs, please select the one you most want to avoid, based on the "
    "differences between them and the price you pay."
)
QUESTION = (
    "If these were the only two options available to you, which power cut would you prefer to "
    "avoid? Please select either option 1 or option 2"
)
ANSWERS = ("option 1", "option 2")
OUTCOME = f'{QUESTION}\n1 means "{ANSWERS[0]}"; 2 means "{ANSWERS[1]}".'

# --- the export ------------------------------------------------------------------------------
CHOICE_COLS = tuple(range(44, 52))  # questions 12-19, columns AS-AZ
COL = {
    "work": 54,
    "occupation": 55,
    "age": 56,
    "gender": 57,
    "income": 58,
    "household": 59,
    "children": 60,
    "home_daytime": 61,
    "medical": 62,
    "area": 63,
    "dwelling": 65,
}
HEADER = {
    "work": "Please select the option that best describes your working status",
    "occupation": "Please state head of household's occupation or, if retired, previous occupation",
    "age": "Please select your age group",
    "gender": "Gender",
    "income": "Annual household income",
    "household": "Number of people in your household",
    "children": "Number of children <strong>aged under 5</strong> in household",
    "home_daytime": "How many people, including children and babies, are usually at home in "
    "the daytime during a normal working week (Monday to Friday)?",
    "medical": "Does anyone in the household need electricity for medical equipment / heating "
    "due to a disability / long term illness?",
    "area": "Which of the following best describe where you live? Select one only",
    "dwelling": "Type of dwelling you currently live in",
}
WORK = (
    "Employed full time (at least 30 hours per week)",
    "Employed part time (less than 30 hours per week)",
    "Retired",
    "Home Duties / looking after family",
    "Unemployed",
    "Long term sick or disabled",
    "Carer",
)
AGES = (
    "16 - 29",
    "30 - 34",
    "35 - 39",
    "40 - 44",
    "45 - 49",
    "50 - 54",
    "55 - 59",
    "60 - 64",
    "65 - 69",
    "70 - 74",
    "75 - 79",
    "85 and over",
)
GENDERS = ("Male", "Female", "Other")
INCOMES = (
    "Less than £10,000",
    "£10,000 - £19,999",
    "£20,000 - £29,999",
    "£30,000 - £39,999",
    "£40,000 - £59,999",
    "£60,000 - £79,999",
    "£80,000 and over",
)
INCOME_NOT = "Prefer not to answer"
CHILDREN = ("0", "1", "2", "3 or more")
HOME = ("1 person", "2 people", "3 people", "4 or more people")
AREAS = (
    "City",
    "Suburbs",
    "Large town",
    "Small town",
    "Village",
    "Hamlet / small village or isolated dwelling in open countryside",
)
DWELLINGS = (
    "Flat / apartment (on ground floor only)",
    "Flat / apartment ( includes space on first floor or above)",
    "Bungalow (detached or semi-detached)",
    "House (detached, semi-detached or terrace)",
    "Flat share / house share",
)
DWELLING_OTHER = "Other (please specify)"
PERSONA_FIELDS = (
    "employment",
    "head_of_household_occupation",
    "age_band",
    "gender",
    "income",
    "household_size",
    "children_under_5",
    "people_home_daytime",
    "medical_need_electricity",
    "urban_rural",
    "housing_type",
)


# --- reading the instrument ------------------------------------------------------------------
def squash(s: str) -> str:
    return re.sub(r"\s+", "", s.replace(" ", " "))


@cache
def text(block: int) -> str:
    out = subprocess.run(
        ["pdftotext", str(PDF[block]), "-"], capture_output=True, text=True, check=True
    ).stdout
    return str(out)


@cache
def card_hashes(block: int) -> dict[int, str]:
    """card -> sha256 of the decoded pixels of the large image on the card's page (9-16)."""
    out: dict[int, str] = {}
    with tempfile.TemporaryDirectory() as tmp:
        for k in CARDS_PER_BLOCK:
            page = 8 + k
            prefix = Path(tmp) / f"p{page}"
            subprocess.run(
                ["pdfimages", "-f", str(page), "-l", str(page), str(PDF[block]), str(prefix)],
                check=True,
            )
            images = sorted(Path(tmp).glob(f"p{page}-*"), key=lambda p: -p.stat().st_size)
            # The card is the one large image; the rest are radio-button glyphs and masks.
            assert images and images[0].stat().st_size > 200_000, (block, k)
            assert all(p.stat().st_size < 30_000 for p in images[1:]), (block, k)
            out[k] = hashlib.sha256(images[0].read_bytes()).hexdigest()
    return out


def check_cards() -> None:
    """The transcription's shape, and what the design must satisfy."""
    assert sorted(CARDS) == [(b, k) for b in BLOCKS for k in CARDS_PER_BLOCK]
    for key, (label, o1, o2) in CARDS.items():
        assert label == (PAY_SHORT if key[0] == 1 and key[1] <= 3 else PAY_LONG), key
        for a, c1, c2 in zip(ATTRS, o1, o2, strict=True):
            assert c1 in LEVELS[a] and c2 in LEVELS[a], (key, a)
            if a in ("season", "day", "time"):
                assert c1 != c2, (key, a)
        assert {o1[1], o2[1]} in ({"20 mins", "8 hours"}, {"1 hour", "4 hours"}), key
    # Level balance over the 16 printed cards (32 options), card 1's repeat included.
    options = [o for _, o1, o2 in CARDS.values() for o in (o1, o2)]
    assert Counter(o[1] for o in options) == dict.fromkeys(LEVELS["duration"], 8)
    assert Counter(PRICE[o[4]] for o in options) == {1: 8, 5: 8, 10: 8, 25: 8}
    for i, a in ((0, "season"), (2, "day"), (3, "time")):
        assert Counter(o[i] for o in options) == dict.fromkeys(LEVELS[a], 16), a
    # The Ngene conditions (no 20 mins at £25, no 8 hours at £1) are broken by block 2's
    # cards 3 and 5 only.
    broken = sorted(
        key
        for key, (_, o1, o2) in CARDS.items()
        if any((o[1], PRICE[o[4]]) in (("20 mins", 25), ("8 hours", 1)) for o in (o1, o2))
    )
    assert broken == [(2, 3), (2, 5)], broken
    # Block 1's cards 1 and 2: the same transcription, and the same pixels.
    assert CARDS[(1, 1)] == CARDS[(1, 2)]
    for b in BLOCKS:
        for k, h in card_hashes(b).items():
            assert h == CARD_SHA256[(b, k)], (b, k)
    # Same pixels exactly where the transcription is the same card.
    for x, y in [(x, y) for x in CARDS for y in CARDS if x < y]:
        same = CARD_SHA256[x] == CARD_SHA256[y]
        assert same == ((x, y) == ((1, 1), (1, 2))), (x, y)


def check_instrument() -> None:
    t1, t2 = text(1), text(2)
    assert t1.replace("Block 1", "Block X") == t2.replace("Block 2", "Block X")
    page = squash(t1)
    assert squash(" ".join([NEIGHBOURHOOD, INTRO, *BULLETS, PAYING])) in page
    assert page.count(squash(QUESTION)) == 8
    assert page.count(squash("option 1 option 2")) >= 8
    for k in CARDS_PER_BLOCK:
        assert squash(f"Power cut scenario {k}") in page, k
        assert squash(f"* {11 + k}. {QUESTION}") in page, k
    for words in (*HEADER.values(), "There is an example of a power cut scenario below."):
        assert squash(re.sub(r"<[^>]+>", "", words)) in page, words
    assert "random" not in t1.lower()
    check_cards()


# --- reading the export ----------------------------------------------------------------------
def clean(v: Any) -> str | None:
    if pd.isna(v):
        return None
    s = " ".join(str(v).replace(" ", " ").split())
    return s or None


@cache
def export(block: int) -> pd.DataFrame:
    return pd.read_excel(XLS[block], header=None)


def check_export(block: int, df: pd.DataFrame) -> None:
    assert df.shape == (N_FILE[block] + 2, 67), df.shape
    for c in CHOICE_COLS:
        assert clean(df.iat[0, c]) == QUESTION, c
        assert clean(df.iat[1, c]) == "Response", c
    for name, c in COL.items():
        assert clean(df.iat[0, c]) == " ".join(HEADER[name].split()), name
    assert df.iloc[2:, 0].nunique() == 1  # CollectorID: the survey link, not a person
    body = df.iloc[2:]
    for c in CHOICE_COLS:
        assert {clean(v) for v in body[c]} <= {*ANSWERS, None}, c
    # Nobody answers a later card after skipping an earlier one.
    answered = body[list(CHOICE_COLS)].notna().to_numpy()
    for row in answered:
        assert list(row) == sorted(row, reverse=True)
    allowed = {
        "work": set(WORK),
        "age": set(AGES),
        "gender": set(GENDERS),
        "income": {*INCOMES, INCOME_NOT},
        "household": {"1", "2", "3", "4", "5", "6"},
        "children": set(CHILDREN),
        "home_daytime": set(HOME),
        "medical": {"Yes", "No"},
        "area": set(AREAS),
        "dwelling": {*DWELLINGS, DWELLING_OTHER},
    }
    for name, ok in allowed.items():
        seen = {clean(v) for v in body[COL[name]]} - {None}
        assert seen <= ok, (name, seen - ok)
    assert body[66].notna().sum() <= 1  # the dwelling write-in, blank


def answer_code(v: Any) -> int | None:
    s = clean(v)
    return None if s is None else ANSWERS.index(s) + 1


def arm_num(block: int, k: int) -> int:
    return 8 * (block - 1) + (k - 1)


def prep() -> pd.DataFrame:
    check_instrument()
    frames = []
    for b in BLOCKS:
        df = export(b)
        check_export(b, df)
        body = df.iloc[2:].reset_index(drop=True)
        out = pd.DataFrame({"id": [f"arcoes294_b{b}_{i + 1:03d}" for i in range(len(body))]})
        out["block"] = b
        for k, c in zip(CARDS_PER_BLOCK, CHOICE_COLS, strict=True):
            if (b, k) in NOT_BUILT:
                out[f"cs_{k}"] = None
                out[f"answer_{k}"] = None
                continue
            out[f"cs_{k}"] = arm_num(b, k) + 1
            out[f"answer_{k}"] = [answer_code(v) for v in body[c]]
        out["employment"] = [clean(v) for v in body[COL["work"]]]
        out["head_of_household_occupation"] = [clean(v) for v in body[COL["occupation"]]]
        out["age_band"] = [clean(v) for v in body[COL["age"]]]
        out["gender"] = [clean(v) for v in body[COL["gender"]]]
        out["income"] = [None if clean(v) == INCOME_NOT else clean(v) for v in body[COL["income"]]]
        out["household_size"] = [clean(v) for v in body[COL["household"]]]
        out["children_under_5"] = [clean(v) for v in body[COL["children"]]]
        out["people_home_daytime"] = [clean(v) for v in body[COL["home_daytime"]]]
        out["medical_need_electricity"] = [clean(v) for v in body[COL["medical"]]]
        out["urban_rural"] = [clean(v) for v in body[COL["area"]]]
        out["housing_type"] = [
            "Other" if clean(v) == DWELLING_OTHER else clean(v) for v in body[COL["dwelling"]]
        ]
        frames.append(out)
    coded = pd.concat(frames, ignore_index=True)
    assert coded["id"].is_unique
    for k in CARDS_PER_BLOCK:
        coded[f"cs_{k}"] = coded[f"cs_{k}"].astype("Int64")
        coded[f"answer_{k}"] = coded[f"answer_{k}"].astype("Int64")
    return coded


# --- rendering -------------------------------------------------------------------------------
def shared_context() -> str:
    bullets = "\n".join(f"- {b}" for b in BULLETS)
    return "\n\n".join([NEIGHBOURHOOD, f"{INTRO}\n{bullets}", PAYING])


def option(name: str, pay_label: str, cells: Option) -> str:
    labels = [ROW_LABEL[a] for a in ATTRS[:4]] + [pay_label]
    return "\n".join([name, *(f"{lab}: {c}" for lab, c in zip(labels, cells, strict=True))])


def arms() -> list[dict[str, Any]]:
    out = []
    for (b, k), (label, o1, o2) in sorted(CARDS.items()):
        if (b, k) in NOT_BUILT:
            continue
        factors = {f"o1_{a}": c for a, c in zip(ATTRS, o1, strict=True)}
        factors |= {f"o2_{a}": c for a, c in zip(ATTRS, o2, strict=True)}
        out.append(
            {
                "raw": arm_num(b, k) + 1,
                "condition_num": arm_num(b, k),
                "factors": factors,
                "text": option("Option 1", label, o1) + "\n\n" + option("Option 2", label, o2),
            }
        )
    return out


TITLE = (
    "Paying to avoid a power cut: which of two power cuts North West England electricity "
    "bill-payers would pay a one-off £1, £5, £10 or £25 to avoid, as season, length (20 "
    "minutes to 8 hours), weekday or weekend, peak or off-peak and the amount vary across 15 "
    "choice cards in two blocks (PureProfile panel, October 2015)"
)
LICENCE = (
    "CC BY 4.0 (University of Liverpool DataCat record 294, "
    "doi:10.17638/datacat.liverpool.ac.uk/294; every file of the record states Creative "
    "Commons Attribution 4.0)"
)
PAPER = (
    'Morrissey K, Plater A, Dean M (2018), "The cost of electric power outages in the '
    'residential sector: A willingness to pay approach", Applied Energy 212: 141-150. Data: '
    "University of Liverpool DataCat 294 (ARCoES, Morrissey & Dean)."
)
NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_liverpool_arcoes_294.py; every judgement is in its docstring.
Instrument: data/raw/liverpool_arcoes_294/WTP electricity Main Block {{1,2}} SurveyMonkey.pdf.

284 North West England electricity bill-payers (PureProfile panel, 28-29 October 2015) each
answered one block of eight choice cards: two power cuts, and the one they would pay to avoid.
One arm per card, condition_num = 8 x (block - 1) + card - 1; outcome k is the k-th card of the
person's block (fixed order). Block 1's printout shows card 1 again as card 2 (byte-identical
image, 90% identical answers); that second showing is not built, so arm 1 has no rows.

WORDING. The survey, word-for-word. shared_context: the Part 2 page's scenario, its five
attribute bullets and the paragraph on paying to avoid. Each arm: the card's table (an image in
the survey, its words stated as text), Option 1's five "<row label>: <cell>" lines, then
Option 2's. OURS: colons, "- " bullets, line breaks. Left out: "This is Part 2 of the survey.",
the worked example card, and the "Power cut scenario <k>" headings.

OUTCOME. The question beneath each card word-for-word, then OURS: '1 means "option 1"; 2 means
"option 2".' Unordered, 1-2.

PERSONA (Part 3, after the choices): working status, head of household's occupation (free
text), age band, gender, household income ("Prefer not to answer" blank), household size,
children under 5, people at home in the daytime, medical need for electricity, area type,
dwelling type.

Checked against: the paper's abstract only (full text unreachable; its estimates are a mixed
logit with covariates). A conditional logit on the built rows agrees that a winter cut is the
one most paid to avoid, then a peak cut; it does not reproduce the abstract's weekday direction
(weekday cuts come out slightly more avoided, not significantly)."""

CONSIDERED = {
    "block": "the block, held per card as cs_1..cs_8 (the card's arm number + 1)",
    "q1-q11": "Part 1, before the choices: own generation, heating, cooking fuel, past power "
    "cuts, what would be hard in an 8-hour cut, how well the household would manage; "
    "questions, not manipulations",
    "q13 (block 1)": "card 1 shown again; the second showing is not built (docstring)",
    "q20-q21": "about the choice task itself, after it",
    "q32": "ever lived in a hamlet or isolated dwelling: not used",
}


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE, dtype=str)
    assert len(coded) == sum(N_FILE.values())
    for k in CARDS_PER_BLOCK:
        want = {str(arm_num(b, k) + 1) for b in BLOCKS if (b, k) not in NOT_BUILT}
        assert set(coded[f"cs_{k}"].dropna()) == want, k
    return {
        "study_id": STUDY_ID,
        "source": "liverpool",
        "title": TITLE,
        "data_file": DATA_FILE,
        "min_respondent_age": 16,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES,
        "condition": {
            "source_var": "cs_1",
            "shared_context": shared_context(),
            "factors": [f"o{i}_{a}" for i in (1, 2) for a in ATTRS],
            "considered_and_rejected": CONSIDERED,
            "arms": arms(),
        },
        "outcomes": [
            {
                "var": f"answer_{k}",
                "task_num": k - 1,
                "question": OUTCOME,
                "scale": {"min": 1, "max": 2, "nominal": True},
                "condition_var": f"cs_{k}",
            }
            for k in CARDS_PER_BLOCK
        ],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }


def dump() -> str:
    return yaml.dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text_ = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text_
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text_)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
