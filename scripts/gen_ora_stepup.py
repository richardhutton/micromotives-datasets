#!/usr/bin/env python3
"""Write recipes/ora_stepup_adult.yaml and recipes/ora_stepup_parent.yaml: STEP-UP, would you
rather your GP gave you (or your child) a standard antibiotic prescription or a back-up one?

    uv run python scripts/gen_ora_stepup.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_ora_stepup.py           # write both recipes
    uv run python scripts/gen_ora_stepup.py --check   # exit 1 if either recipe differs

"Improving the uptake and SusTainability of Effective interventions to promote Prudent antibiotic
Use in Primary care (STEPUP): discrete choice experiments", Morrell L (2023), Oxford University
Research Archive, doi 10.5287/ora-kqbdzmxg6 (Nuffield Department of Population Health, ESRC
ES/P008232/1). Paper: Morrell L, Buchanan J, Roope LSJ, Pouwels KB, Butler CC et al. (2021),
"Public preferences for delayed or immediate antibiotic prescriptions in UK primary care: a
choice experiment", PLOS Medicine 18(8): e1003737.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/ora_stepup/, gitignored; the ORA zip "STEPUP DCE deposit.zip", downloaded
18 Dec 2026 from the record's only file link, unzipped into extracted/)
  STEP-UP public DCE/STEP-UP Adult DCE survey v11.pdf    the adult instrument, every screen.
  STEP-UP public DCE/STEP-UP Parent DCE survey v13.pdf   the parent instrument.
        THE AUTHORITY ON EVERY WORD BELOW (pdftotext, raw mode, -> adult_survey.txt and
        parent_survey.txt here; written by this script).
  STEP-UP public DCE/STEPUP adult for deposit.xlsx, STEPUP parent for deposit.xlsx  the data,
        one row per person who opened the survey (2,068 and 1,092), sheet "values" coded,
        sheet "labels" labelled. Columns SYMPTOMSQ1 .. MECHANISMQ12 hold the design: each of
        the 12 choice questions' seven attribute levels (constant across people; asserted).
  STEP-UP public DCE/STEPUP_Codebook_adult|parent for deposit.xlsx  variable and value labels.
  STEP-UP public DCE/STEPUP public summary of deposit.docx  samples, dates, the paper.
  STEP-UP GP DCE/  a separate DCE among GPs; not built (professionals answering about their
        own prescribing, not members of the public).
  paper/morrell2021.pdf  the PLOS Medicine article (journals.plos.org printable PDF), the
        answer key.

LICENCE. ORA's "Terms and Conditions of Use for Oxford University Research Archive" (the record
states no item-specific licence): download for private study or research for non-commercial
purposes; no use for profit-making activities or commercial gain. Recorded on the recipes; the
project is non-commercial research (rich's ruling for osf_64x73's NonCommercial licence, 16 Dec
2026, applied here).

THE DESIGN (instruments; paper, Methods)
Each respondent imagines a respiratory tract infection (parents: their child, aged 2) and a GP
appointment, and answers 12 choice questions, each ONE profile of seven attributes, choosing
"A standard prescription" or "A back-up prescription". No "no prescription" option was offered
(paper). The 12 profiles are one fixed Ngene design (no blocks): every person saw the same 12,
and the deposit's design columns are identical in every row (asserted). The parent study used
the same design with shorter illness durations (1/3/5 days for 3/7/10) and child wording.
  - Adults (November 2018) were randomised (QSPLIT, recorded) to see the profiles as a TABLE
    (802 completes) or as a story-like TEXT (806 completes). The paper analyses the table arm
    only. The PDF prints both versions of each question separated by "OR:".
  - Parents (January 2019) all saw the table (QSPLIT = 1 for all; codebook note).
  - The question order is fixed; nothing in either instrument says it was randomised. The
    parent instrument prints QUESTION 2 before QUESTION 1, and the parent file stores q2 before
    q1, so parents saw them in that order; the profile each q<k> holds is matched by content
    (the parent codebook's own q1/q2 descriptions agree, and the answer key reproduces with
    this mapping). task_num is the design's question number less 1, not the screen position.
  - DISRUPTION is 2/5/10/14 days in both instruments and in the data; the codebook's design
    sheet and the paper's Table 1 say 7 for the second level. The fielded value is 5 (the
    instrument; the answer key reproduces to three decimals with 5).

WHAT EACH ROW SAYS (the condition)
  shared_context: the choice screen's first paragraph, word-for-word ("Please imagine ... see
    your GP."). Each arm then opens with the rest of that screen's opening, word-for-word ("If
    a doctor thinks ... two options:", the two options as "- " lines, "Your (The) situation is
    described below."): parent question 9 words its second option differently, so it cannot be
    hoisted. OURS: the line breaks and the "- " bullets.
  TABLE arms: the seven rows, "<row label>: <cell>", in the instrument's order; the label
    ending "how would it be issued?" takes no colon. Cells word-for-word from the instrument.
    OURS: the colon and the line breaks.
  TEXT arms (adults): the question's story-like text after "OR:", word-for-word from the PDF,
    one paragraph per sentence group as printed. The twelve differ in small ways the template
    would lose ("would" in question 1, "will" elsewhere), so each is read, not generated; each
    is checked against the design's levels.
    "Your situation is described below." precedes the story in the text arms too: the PDF lays
    each question out as the opening, then the table, then "OR:" and the story, so the opening
    (and its last line) is common to both formats.
  FEATURE DEFINITIONS (coordinator's ruling on the checker's finding, 18 Dec 2026; CONVENTIONS,
    "Attribute definitions read before a choice task"): the seven feature pages respondents
    read once before the questions say what the attributes MEAN (disruption is "if you don't
    have antibiotics"; what harm and an adverse effect are), so the choice screen's numbers
    cannot be read without them. They open shared_context, before the choice screen's first
    paragraph: OURS, one narrating line, "Before the choice questions, you read what each
    feature of the situations means:", then for each feature its heading and its definition
    paragraphs, word-for-word from that sample's PDF (the parent pages are worded for the
    child). KEPT OUT: each page's "In each situation, ... one of the following ... options:"
    and its list of levels (mechanics; the levels the row shows are on its own screen), the
    diagrams, and Feature 7's first paragraph, which opens "As described before," (a
    signpost to an earlier page; it restates the back-up prescription the choice screen's
    second option defines). The parent Feature 5 definition ends without a full stop, as
    printed. Every kept line is asserted contiguous in the PDF (check_features).
  NOT SHOWN in the condition: the other pages before the questions (background on antibiotics,
  the summary table, the ranking exercise); the choice screen itself defines both options.
  PDF SPACING. Parent question 12's PDF text reads "Please imagine you r child"; that is a
  spacing artefact of the PDF (pdftotext splits the word), rendered "your child" like the
  other eleven. The checks compare with all whitespace removed, so it matches as printed.
NOT BUILT: the practice question (constructed to favour immediate prescription, analysed by
nobody, and its page calls itself an example of the questions to come), the two ranking
exercises, and everything after the choices.

OUTCOME. "In this situation, which would you prefer?" (word-for-word) then, OURS, '1 means "A
standard prescription"; 2 means "A back-up prescription".' Nominal 1-2, the codebook's codes.

WHO. surveystatus 1 ("complete") only: 802 + 806 adults and 801 parents, the paper's samples
(802 adults, 801 parents; "all respondents completed all questions"). Left out: incomplete (2),
screened out (3), quota full (4), and the panel's quality removals, speeders (5) and bad
open-ended answers (7), which answered all 12 but were not in the authors' sample.

PERSONA (the deposit's own anonymised variables, labels from the codebooks)
  - gender <- d1 (Male / Female / Other; "Prefer not to say" blank). Asked first (screener).
  - age_band <- age, the depositors' recode of 18-24 .. 65+ into three: "18-34", "35-54",
    "55 or over". The codebook labels the third "over 55", but it is the recode of dumage 5
    (55-64) and 6 (65+), so a 55-year-old is in it; "55 or over" says what the band holds.
  - ethnicity <- d3, the five groups as worded ("Prefer not to say" blank); crosswalk scheme
    uk_ora_stepup added to persona_crosswalk_ethnicity.json.
  - employment_status <- d11, the codebook's labels ("Other [Please describe]" as "Other").
  - undergraduate_degree_or_higher <- graduate (Yes / No), the depositors' recode of d12
    (withheld); the codebook calls it "Education to undergraduate degree". Its Yes count is the
    paper's "Degree or higher" exactly for parents (327) and within 2 for adults (312 / 314).
  - married_or_partnered <- d13, "Are you currently married, in a civil partnership, or living
    with a partner?" (Yes / No; "Prefer not to say" blank).
  - INCOME NOT USED. The deposit withholds d14 and gives `income`, "Up to £29,999" /
    "£30,000 or more", and that recode puts "Prefer not to say" in the upper band: the paper's
    Table 2 has 369 adults (table arm) and 427 parents at £30,000 or more plus 50 and 40 who
    preferred not to say, and the deposit's upper band holds 419 and 467, exactly the sums. A
    non-answer cannot be told apart from a real upper-band answer, so the field is left out.
  - adults_in_household <- household, "1" / "2" / "More than 2" (recode of d17 adults; d17
    withheld). Not household_size: children are not counted.
  - dependent_children_in_household <- d15 (adults only; Yes / No).
  - children_under_18 <- d1x1130 (parents only: "Do you have one or more children under the
    age of 18?"; Yes for every complete, the screener).
  Not used: region (withheld), the antibiotic experience and knowledge, personality, format
  preference and risk items (asked after the 12 choices, about the topic of the experiment or
  about the person's reaction to the survey).
  Ids are "adult_<respid>" / "parent_<respid>": the two files' respids overlap and the two
  samples are different people.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is QSPLIT (adults) plus the fixed design
columns; the persona is the demographics above; the non-answers are blank cells and the
"Prefer not to say" codes; the condition carries no questionnaire directives.

ANSWER KEY (tests/test_gen_ora_stepup.py, from the BUILT rows): the paper's Table 4, a
random-intercept logit of choosing the back-up prescription on the seven attributes (symptoms
and format as dummies, the rest continuous), fitted here by adaptive-free 30-point
Gauss-Hermite quadrature: adults (table arm) and parents, every odds ratio to three decimals;
and the paper's descriptives (42% / 44% of choices delayed; 14% always immediate; per-question
range 22-67%).
"""

from __future__ import annotations

import argparse
import re
import subprocess
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "ora_stepup"
RAW = REPO / "data" / "raw" / STUDY_ID
PUBLIC = RAW / "extracted" / "STEPUP DCE deposit" / "STEP-UP public DCE"
SAMPLES = ("adult", "parent")
DEPOSIT = {s: PUBLIC / f"STEPUP {s} for deposit.xlsx" for s in SAMPLES}
SURVEY_PDF = {
    "adult": PUBLIC / "STEP-UP Adult DCE survey v11.pdf",
    "parent": PUBLIC / "STEP-UP Parent DCE survey v13.pdf",
}
SURVEY_TXT = {s: RAW / f"{s}_survey.txt" for s in SAMPLES}
DATA_FILE = {s: f"{STUDY_ID}_{s}.csv" for s in SAMPLES}
RECIPE = {s: REPO / "recipes" / f"{STUDY_ID}_{s}.yaml" for s in SAMPLES}

QUESTIONS = tuple(range(1, 13))
ATTRS = (
    "symptoms",
    "duration",
    "appointment",
    "disruption",
    "harm_risk",
    "adverse_risk",
    "backup_method",
)
DEPOSIT_ATTR = {
    "symptoms": "SYMPTOMS",
    "duration": "DURATION",
    "appointment": "APPOINTMENT",
    "disruption": "DISRUPTION",
    "harm_risk": "RISKNOT",
    "adverse_risk": "RISKTREAT",
    "backup_method": "MECHANISM",
}
N_COMPLETE = {"adult": {1: 802, 2: 806}, "parent": {1: 801}}
FORMATS = {"adult": (1, 2), "parent": (1,)}
FORMAT_NAME = {1: "table", 2: "text"}

# --- the words (instruments; asserted in check_instrument) ---------------------------------
YOU = {"adult": "you", "parent": "your child"}
INTRO = {
    "adult": [
        "Please imagine you have a respiratory tract infection. You think you might need "
        "antibiotics, and you have made an appointment to see your GP.",
        "If a doctor thinks that antibiotics might be the right treatment for you, they have "
        "two options:",
        "A standard prescription, for antibiotics that you start taking straight away",
        "A back-up prescription, for antibiotics that you can start in a few days if you need them",
        "Your situation is described below.",
    ],
    "parent": [
        "Please imagine your child is 2 years old, and has a respiratory tract infection. You "
        "think your child might need antibiotics, and you have made an appointment to take the "
        "child to see your GP.",
        "If a doctor thinks that antibiotics might be the right treatment, they have two options:",
        "A standard prescription, for antibiotics that your child starts taking straight away",
        "A back-up prescription, for antibiotics that your child can start in a few days if "
        "they need them",
        "The situation is described below.",
    ],
}
# Parent question 9 alone reads "if you need them" where the other eleven read "if they need
# them" (the instrument's own slip, kept: it is what those parents read).
INTRO_VARIANT = {
    ("parent", 9): (
        3,
        "A back-up prescription, for antibiotics that your child can start in a few days if you "
        "need them",
    )
}


def intro(sample: str, k: int) -> list[str]:
    """The choice screen's opening for question k: two paragraphs, two options, one line."""
    out = list(INTRO[sample])
    if (sample, k) in INTRO_VARIANT:
        i, words = INTRO_VARIANT[(sample, k)]
        out[i] = words
    return out


LABELS = {
    "adult": {
        "symptoms": "Symptoms you are experiencing",
        "duration": "How long you have had the symptoms",
        "appointment": "Length of appointment with the GP",
        "disruption": "How much longer your usual activities will be disrupted by your illness",
        "harm_risk": "Likelihood of harm from not having antibiotics straight away",
        "adverse_risk": "Likelihood of an adverse effect from having antibiotics",
        "backup_method": "If the GP gave a back-up prescription, how would it be issued?",
    },
    "parent": {
        "symptoms": "Symptoms your child is experiencing",
        "duration": "How long your child has had the symptoms",
        "appointment": "Length of appointment with the GP",
        "disruption": "How much longer your usual activities will be disrupted by your "
        "child’s illness",
        "harm_risk": "Likelihood of harm from not having antibiotics straight away",
        "adverse_risk": "Likelihood of an adverse effect from having antibiotics",
        "backup_method": "If the GP gave a back-up prescription, how would it be issued?",
    },
}
# Parent question 12 alone labels the last row "If the GP gave you a back-up prescription";
# the other 23 tables say "gave a". Kept: it is what those parents read.
LABEL_VARIANT = {
    ("parent", 12, "backup_method"): "If the GP gave you a back-up prescription, how would it "
    "be issued?"
}


def label(sample: str, k: int, attr: str) -> str:
    return LABEL_VARIANT.get((sample, k, attr), LABELS[sample][attr])


# The seven feature pages (Feature 1-7), definitional text only (see the docstring).
FEATURES_LEAD = "Before the choice questions, you read what each feature of the situations means:"
_DISRUPT = (
    "This could include disruption of your ability to work, take care of other people, or any "
    "other of your usual activities."
)
_APPT = (
    "The doctor will then explain what he or she thinks is wrong, offer advice, and prescribe "
    "medicines if they’re needed. A longer appointment provides more time for examination and "
    "discussion, allows the doctor to give you more detailed advice, and gives you more chance "
    "to ask questions."
)
_ADVERSE = (
    "An adverse effect might be an allergic reaction, or side effects such as diarrhoea or "
    "feeling sick. It could also be that next time "
)
FEATURES: dict[str, list[tuple[str, list[str]]]] = {
    "adult": [
        (
            "Symptoms",
            ["This feature describes the symptoms you are experiencing when you see the GP."],
        ),
        (
            "How long you have had your current symptoms",
            ["This refers to how long you have had the symptoms, by the time you see the GP."],
        ),
        (
            "Length of appointment with the GP",
            [
                "During your appointment, the doctor will listen to you describe your symptoms, "
                "ask you some questions and examine you. " + _APPT
            ],
        ),
        (
            "How much longer your usual activities will be disrupted by your illness, if you "
            "don’t have antibiotics",
            [
                _DISRUPT,
                "Your GP would be able to give you an idea of how long people with similar "
                "symptoms usually take to feel better.",
            ],
        ),
        (
            "How likely it is that you would experience harm from not having antibiotic "
            "treatment straight away",
            [
                "This harm might be that the symptoms start to get worse, which could happen "
                "after you had started to feel better. It could also be that the infection "
                "spreads, so you start to experience new symptoms.",
                "Your GP would be able to give you an idea of the likelihood that you will "
                "experience harm from not having antibiotics straight away.",
            ],
        ),
        (
            "How likely it is that you would experience an adverse effect from having "
            "antibiotic treatment",
            [
                _ADVERSE + "you have an infection, it will be resistant to antibiotic "
                "treatment, so some antibiotics won’t work well against it.",
                "Your GP would be able to give you an idea of the likelihood that you will "
                "experience an adverse effect from taking antibiotics.",
            ],
        ),
        (
            "How your GP would issue a back-up prescription",
            [
                "GP practices have different ways of giving back-up prescriptions, if the GP "
                "decides that’s the right way to treat your infection. They differ in how much "
                "control the GP has over when you collect the medication, and how convenient "
                "it is for you to collect it."
            ],
        ),
    ],
    "parent": [
        (
            "Symptoms",
            ["This feature describes the symptoms your child is experiencing when you see the GP."],
        ),
        (
            "How long your child has had their current symptoms",
            [
                "This refers to how long your child has had the symptoms, by the time you see "
                "the GP."
            ],
        ),
        (
            "Length of appointment with the GP",
            [
                "During your appointment, the doctor will listen to you describe your child’s "
                "symptoms, ask some questions and examine your child. " + _APPT
            ],
        ),
        (
            "How much longer your usual activities will be disrupted by your child’s illness, "
            "if they don’t have antibiotics",
            [
                _DISRUPT,
                "Your GP would be able to give you an idea of how long children with similar "
                "symptoms usually take to feel better.",
            ],
        ),
        (
            "How likely it is that your child would experience harm from not having "
            "antibiotic treatment straight away",
            [
                "This harm might be that the symptoms start to get worse, which could happen "
                "after your child had started to feel better. It could also be that the "
                "infection spreads, so your child starts to experience new symptoms.",
                # No full stop, as printed.
                "Your GP would be able to give you an idea of the likelihood that your child "
                "will experience harm from not having antibiotics straight away",
            ],
        ),
        (
            "How likely it is that your child would experience an adverse effect from having "
            "antibiotic treatment",
            [
                _ADVERSE + "your child has an infection, the infection will be resistant to "
                "antibiotic treatment, so some antibiotics won’t work well against it.",
                "Your GP would be able to give you an idea of the likelihood that your child "
                "will experience an adverse effect from taking antibiotics.",
            ],
        ),
        (
            "How your GP would issue a back-up prescription",
            [
                "GP practices have different ways of giving back-up prescriptions, if the GP "
                "decides that’s the right way to treat your child’s infection. They differ in "
                "how much control the GP has over when you collect the medication, and how "
                "convenient it is for you to collect it."
            ],
        ),
    ],
}

NECK = {"adult": "your neck", "parent": "their neck"}
LIKELY = {1: "Unlikely", 10: "Somewhat likely", 20: "Likely"}
_WORSE = {
    "adult": "if your symptoms get worse, or you don’t feel better in a few days.",
    "parent": "if your child’s symptoms get worse, or they don’t feel better in a few days.",
}


def cells(sample: str) -> dict[str, dict[int, str]]:
    """Attribute -> design code -> the table cell the instrument prints for it."""
    w, worse = YOU[sample], _WORSE[sample]
    days = (1, 3, 5) if sample == "parent" else (3, 7, 10)
    third = (
        "GP would not hand you a prescription now. Your prescription would be ready for you to "
        "pick up from the practice reception - without needing to see the GP again - "
        if sample == "adult"
        # The parent question pages say "ready for you to pick up from the practice reception";
        # the parent feature page's "available to collect from the practice" was not on them.
        else "GP would not hand you a prescription now. The prescription would be ready for you "
        "to pick up from the practice reception - without needing to see the GP again - "
    )
    return {
        "symptoms": {
            1: f"Sore throat and swollen glands in {NECK[sample]}",
            2: "Chesty cough and runny nose",
            3: f"Sore throat, swollen glands in {NECK[sample]}, and fever",
            4: "Chesty cough, fever and pain on breathing",
        },
        "duration": {d: f"{d} day" if d == 1 else f"{d} days" for d in days},
        "appointment": {m: f"{m} minutes" for m in (5, 10, 15)},
        "disruption": {d: f"{d} days" for d in (2, 5, 10, 14)},
        "harm_risk": {
            p: f"{LIKELY[p]}: for every 100 patients like {w}, {p} would experience harm"
            for p in LIKELY
        },
        "adverse_risk": {
            p: f"{LIKELY[p]}: for every 100 patients like {w}, {p} would experience an adverse "
            "effect"
            for p in LIKELY
        },
        "backup_method": {
            1: "GP would hand you a normal prescription now. They would recommend you wait, and "
            f"only collect the antibiotics {worse}",
            2: "GP would hand you a prescription that shows a date in the future. You could "
            f"collect the antibiotics on or after this date, {worse}",
            3: third + worse,
        },
    }


LEVEL_NAMES: dict[str, dict[int, str]] = {
    "symptoms": {
        1: "sore throat and swollen glands",
        2: "chesty cough and runny nose",
        3: "sore throat, swollen glands and fever",
        4: "chesty cough, fever and pain on breathing",
    },
    "backup_method": {
        1: "prescription now, advised to wait",
        2: "post-dated prescription",
        3: "collect from practice reception later",
    },
}


def level_name(attr: str, code: int) -> str:
    if attr in LEVEL_NAMES:
        return LEVEL_NAMES[attr][code]
    if attr in ("harm_risk", "adverse_risk"):
        return f"{code}%"
    if attr == "appointment":
        return f"{code} minutes"
    return f"{code} day" if code == 1 else f"{code} days"


QUESTION = "In this situation, which would you prefer?"
OPTIONS = ("A standard prescription", "A back-up prescription")
OUTCOME_QUESTION = f'{QUESTION} 1 means "{OPTIONS[0]}"; 2 means "{OPTIONS[1]}".'
BULLET = "\uf0b7"  # the PDF's Symbol-font bullet before each option
NARRATIVE_BREAKS = ("The GP spends ", "The GP also tells you ", "If the GP gave you ")

# --- persona ---------------------------------------------------------------------------------
GENDER = {1: "Male", 2: "Female", 3: "Other"}  # 4 Prefer not to say: blank
AGE_BAND = {1: "18-34", 2: "35-54", 3: "55 or over"}
ETHNICITY = {
    1: "White",
    2: "Mixed / multiple ethnic groups",
    3: "Black / African / Caribbean / Black British",
    4: "Asian / Asian British",
    5: "Other ethnic group",
}  # 6 Prefer not to say: blank
EMPLOYMENT = {
    1: "Employed full-time",
    2: "Employed part-time",
    3: "Self-employed full-time",
    4: "Self-employed part-time",
    5: "Unemployed",
    6: "Retired",
    7: "Long-term sick or disabled",
    8: "Looking after home or family",
    9: "In full-time education",
    10: "Other",
}
YES_NO = {1: "Yes", 2: "No"}  # d13 3 Prefer not to say: blank
ADULTS = {1: "1", 2: "2", 3: "More than 2"}
PERSONA: dict[str, list[tuple[str, str, dict[int, str]]]] = {
    "adult": [
        ("gender", "d1", GENDER),
        ("age_band", "age", AGE_BAND),
        ("ethnicity", "d3", ETHNICITY),
        ("employment_status", "d11", EMPLOYMENT),
        ("undergraduate_degree_or_higher", "graduate", YES_NO),
        ("married_or_partnered", "d13", YES_NO),
        ("adults_in_household", "household", ADULTS),
        ("dependent_children_in_household", "d15", YES_NO),
    ],
    "parent": [
        ("gender", "d1", GENDER),
        ("age_band", "age", AGE_BAND),
        ("ethnicity", "d3", ETHNICITY),
        ("children_under_18", "d1x1130", YES_NO),
        ("employment_status", "d11", EMPLOYMENT),
        ("undergraduate_degree_or_higher", "graduate", YES_NO),
        ("married_or_partnered", "d13", YES_NO),
        ("adults_in_household", "household", ADULTS),
    ],
}
# Codes the codebooks give that are not answers to put in a persona.
PERSONA_NON_ANSWERS = {"d1": {4}, "d3": {6}, "d13": {3}}


# --- reading the instrument ----------------------------------------------------------------
@cache
def survey(sample: str) -> str:
    """The instrument as text (pdftotext raw mode), page numbers and form feeds removed."""
    txt = SURVEY_TXT[sample]
    if not txt.exists():
        subprocess.run(["pdftotext", str(SURVEY_PDF[sample]), str(txt)], check=True)
    lines = txt.read_text().replace("\f", "\n").split("\n")
    return "\n".join(ln for ln in lines if not re.fullmatch(r"\s*\d+\s*", ln))


def squash(s: str) -> str:
    """No whitespace at all: the PDF's line breaks fall anywhere, words never change."""
    return re.sub(r"\s+", "", s.replace(BULLET, ""))


@cache
def blocks(sample: str) -> dict[int, str]:
    """Question number -> its page, from 'QUESTION k' to the answer options."""
    text = survey(sample)
    out: dict[int, str] = {}
    for m in re.finditer(r"^QUESTION (\d+)\n(.*?)\nIn this situation", text, re.S | re.M):
        k = int(m.group(1))
        assert k not in out, (sample, k)
        out[k] = m.group(2)
    assert sorted(out) == list(QUESTIONS), (sample, sorted(out))
    return out


def screen_order(sample: str) -> list[int]:
    text = survey(sample)
    return [int(k) for k in re.findall(r"^QUESTION (\d+)$", text, re.M)]


@cache
def narrative(k: int) -> str:
    """The adult TEXT version of question k: what follows 'OR:', paragraphs as printed."""
    parts = blocks("adult")[k].split("\nOR:\n")
    assert len(parts) == 2, k
    words = " ".join(parts[1].split())
    for start in NARRATIVE_BREAKS:
        assert words.count(start) == 1, (k, start)
        words = words.replace(" " + start, "\n\n" + start)
    return words


def check_instrument(sample: str, design: dict[int, dict[str, int]]) -> None:
    """Every word the rows carry is on that question's page, each cell under its own code."""
    page = squash(survey(sample))
    check_features(sample)
    for k, codes in design.items():
        block = blocks(sample)[k]
        sq = squash(block)
        assert sq.startswith(squash(" ".join(intro(sample, k)))), (sample, k, "intro")
        for attr in ATTRS:
            assert squash(label(sample, k, attr)) in sq, (sample, k, attr)
        lines = [" ".join(ln.split()) for ln in block.split("\n")]
        for attr, levels in cells(sample).items():
            want = levels[codes[attr]]
            if attr in ("duration", "appointment", "disruption"):
                assert want in lines, (sample, k, attr, want)
            else:
                assert squash(want) in sq, (sample, k, attr, want)
                for code, other in levels.items():
                    if code != codes[attr]:
                        assert squash(other) not in sq, (sample, k, attr, other)
        # Both day-valued cells are lines of their own; exactly these two, no third.
        day_lines = [ln for ln in lines if re.fullmatch(r"\d+ days?", ln)]
        want_days = [cells(sample)[a][codes[a]] for a in ("duration", "disruption")]
        assert sorted(day_lines) == sorted(want_days), (sample, k, day_lines)
        if sample == "adult":
            check_narrative(k, codes)
        else:
            assert "\nOR:\n" not in block, (sample, k)
    assert "randomi" not in survey(sample).lower(), sample
    assert page.count(squash(f"{QUESTION}{OPTIONS[0]}{OPTIONS[1]}")) == 12, sample


def check_narrative(k: int, codes: dict[str, int]) -> None:
    """The TEXT version names the same seven levels as the design."""
    t = " ".join(narrative(k).split())
    sym = {
        1: "a sore throat and swollen glands in your neck",
        2: "a chesty cough and runny nose",
        3: "a sore throat, swollen glands in your neck, and fever,",
        4: "a chesty cough, fever and pain on breathing",
    }[codes["symptoms"]]
    assert t.startswith(f"You have had {sym} for {codes['duration']} days."), (k, t[:90])
    assert f"The GP spends {codes['appointment']} minutes with you" in t, k
    assert f"for a further {codes['disruption']} days." in t, k
    harm, adv = codes["harm_risk"], codes["adverse_risk"]
    assert re.search(
        rf"it is {LIKELY[harm].lower()} that you (would|will) experience harm from not having "
        rf"antibiotics straight away \(for every 100 patients like you, {harm} would experience "
        r"harm\)",
        t,
    ), k
    assert re.search(
        rf"It is {LIKELY[adv].lower()} that you (would|will) experience an adverse effect from "
        rf"having antibiotics \(for every 100 patients like you, {adv} would experience an "
        r"adverse effect\)\.",
        t,
    ), k
    method = {
        1: "they would hand you a normal prescription now.",
        2: "they would hand you a prescription that shows a date in the future.",
        3: "they would not hand you a prescription now.",
    }[codes["backup_method"]]
    assert f"If the GP gave you a back-up prescription, {method}" in t, k


# --- reading the deposit -------------------------------------------------------------------
@cache
def deposit(sample: str) -> pd.DataFrame:
    return pd.read_excel(DEPOSIT[sample], sheet_name="values")


def code(v: Any) -> int:
    """A design cell as an integer: risks are stored as proportions (0.01), coded as percent."""
    f = float(v)
    return round(f * 100) if f < 1 else int(f)


@cache
def design(sample: str) -> dict[int, dict[str, int]]:
    """Question -> attribute -> code, from the deposit's design columns (one value each)."""
    df = deposit(sample)
    out: dict[int, dict[str, int]] = {}
    for k in QUESTIONS:
        out[k] = {}
        for attr in ATTRS:
            col = df[f"{DEPOSIT_ATTR[attr]}Q{k}"]
            assert col.nunique(dropna=False) == 1, (sample, k, attr)
            out[k][attr] = code(col.iloc[0])
    profiles = {tuple(v.values()) for v in out.values()}
    assert len(profiles) == 12, sample
    for attr in ATTRS:
        assert {out[k][attr] for k in QUESTIONS} == set(cells(sample)[attr]), (sample, attr)
    return out


def check_deposit(sample: str, df: pd.DataFrame) -> pd.DataFrame:
    """The authors' complete respondents; each answered all twelve."""
    assert df["respid"].is_unique
    done = df[df["surveystatus"] == 1]
    assert set(done["status"]) == {"complete"}
    got = done["qsplit"].value_counts().to_dict()
    assert {int(f): n for f, n in got.items()} == N_COMPLETE[sample], (sample, got)
    for k in QUESTIONS:
        assert set(done[f"q{k}"]) == {1, 2}, (sample, k)
    for var, labels in [(v, m) for _, v, m in PERSONA[sample]]:
        allowed = set(labels) | PERSONA_NON_ANSWERS.get(var, set())
        assert set(done[var].dropna().astype(int)) <= allowed, (sample, var)
    if sample == "parent":
        assert set(done["d1x1130"]) == {1}
    return done


def persona_value(var: str, labels: dict[int, str], v: Any) -> str | None:
    if pd.isna(v) or int(v) in PERSONA_NON_ANSWERS.get(var, set()):
        return None
    return labels[int(v)]


def item_vars(k: int, sample: str) -> list[str]:
    fmt = ["qsplit"] if sample == "adult" else []
    return fmt + [f"{a}_q{k}" for a in ATTRS]


def prep(sample: str) -> pd.DataFrame:
    """One row per complete respondent: format, each question's seven codes and the answer."""
    d = design(sample)
    check_instrument(sample, d)
    done = check_deposit(sample, deposit(sample))
    out = pd.DataFrame({"id": [f"{sample}_{int(r)}" for r in done["respid"]]})
    if sample == "adult":
        out["qsplit"] = done["qsplit"].astype(int).to_numpy()
    for k in QUESTIONS:
        for attr in ATTRS:
            out[f"{attr}_q{k}"] = d[k][attr]
        out[f"q{k}"] = done[f"q{k}"].astype(int).to_numpy()
    for field, var, labels in PERSONA[sample]:
        out[field] = [persona_value(var, labels, v) for v in done[var]]
    assert out["id"].is_unique
    return out


# --- rendering -----------------------------------------------------------------------------
def features_text(sample: str) -> str:
    """The seven feature definitions, each heading then its definition paragraphs."""
    blocks_ = ["\n".join([heading, *paras]) for heading, paras in FEATURES[sample]]
    return FEATURES_LEAD + "\n\n" + "\n\n".join(blocks_)


def shared_context(sample: str) -> str:
    """The feature definitions, then the paragraph every question opens with (the options
    below it vary: parent question 9)."""
    return features_text(sample) + "\n\n" + INTRO[sample][0]


def check_features(sample: str) -> None:
    """Each kept heading-plus-definition run is contiguous on the feature pages."""
    text = survey(sample).replace("\f", "\n")
    pages = squash(text[text.index("\nFeature 1\n") :].split("SUMMARY TABLE", 1)[0])
    for n, (heading, paras) in enumerate(FEATURES[sample], start=1):
        run = squash(f"Feature {n} {heading} {' '.join(paras)}")
        if n == 7:  # its first paragraph ("As described before, ...") is left out
            assert squash(f"Feature 7 {heading}") in pages, sample
            run = squash(" ".join(paras))
        assert run in pages, (sample, n)
    assert "As described before" not in features_text(sample)
    assert "In each situation" not in features_text(sample)


def opening(sample: str, k: int) -> str:
    """The rest of the opening, which the arm carries: the two options and the lead-in."""
    p2, b1, b2, p3 = intro(sample, k)[1:]
    return f"{p2}\n- {b1}\n- {b2}\n\n{p3}"


def table(sample: str, k: int, codes: dict[str, int]) -> str:
    rows = []
    for attr in ATTRS:
        name, cell = label(sample, k, attr), cells(sample)[attr][codes[attr]]
        rows.append(f"{name} {cell}" if name.endswith("?") else f"{name}: {cell}")
    return "\n".join(rows)


def arms(sample: str) -> list[dict[str, Any]]:
    d = design(sample)
    out = []
    for fmt in FORMATS[sample]:
        for k in QUESTIONS:
            codes = d[k]
            raw: dict[str, int] = {"qsplit": fmt} if sample == "adult" else {}
            raw |= {f"{a}_q1": codes[a] for a in ATTRS}
            factors = {"format": FORMAT_NAME[fmt]} if sample == "adult" else {}
            factors |= {a: level_name(a, codes[a]) for a in ATTRS}
            out.append(
                {
                    "raw_values": raw,
                    "condition_num": (fmt - 1) * 12 + k - 1,
                    "factors": factors,
                    "text": opening(sample, k)
                    + "\n\n"
                    + (narrative(k) if fmt == 2 else table(sample, k, codes)),
                }
            )
    return out


def outcomes(sample: str) -> list[dict[str, Any]]:
    return [
        {
            "var": f"q{k}",
            "task_num": k - 1,
            "question": OUTCOME_QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            **({"condition_vars": item_vars(k, sample)} if k > 1 else {}),
        }
        for k in QUESTIONS
    ]


TITLE = {
    "adult": "STEP-UP: whether UK adults would rather their GP gave them a standard or a back-up "
    "(delayed) antibiotic prescription for a respiratory infection, across 12 profiles of "
    "symptoms, illness duration, appointment length, disruption, risk of harm, risk of side "
    "effects and how the back-up prescription is issued, shown as a table or as text (UK "
    "adults, online panel, November 2018)",
    "parent": "STEP-UP: whether UK parents would rather their GP gave their 2-year-old child a "
    "standard or a back-up (delayed) antibiotic prescription for a respiratory infection, "
    "across 12 profiles of symptoms, illness duration, appointment length, disruption, risk of "
    "harm, risk of side effects and how the back-up prescription is issued (UK parents, online "
    "panel, January 2019)",
}
LICENCE = (
    "Oxford University Research Archive Terms and Conditions of Use for non-commercial "
    "research, read 18 Dec 2026 (the record, doi 10.5287/ora-kqbdzmxg6, states no item-specific "
    "licence): download for private study or research for non-commercial purposes, no use for "
    "profit-making activities or commercial gain. The project is non-commercial research "
    "(rich's NonCommercial ruling of 16 Dec 2026, applied here)."
)


def notes(sample: str) -> str:
    who = {
        "adult": "UK adults aged 18+, ResearchNow SSI online panel, quota-sampled by sex, age, "
        "ethnicity and UK country, November 2018; 1,608 completes, randomised (QSPLIT) to see the "
        "profiles as a table (802, the paper's sample) or as story-like text (806).",
        "parent": "UK parents of at least one child under 18, ResearchNow SSI online panel, quotas "
        "from Understanding Society, January 2019; 801 completes (the paper's sample), all shown "
        "the table. Asked to imagine their child is 2 years old.",
    }[sample]
    order = {
        "adult": "Screen order is the design's (questions 1-12).",
        "parent": "The instrument and the file put question 2 before question 1; each q<k> is "
        "matched to its profile by content.",
    }[sample]
    text_arm = {
        "adult": ' TEXT arms: the story-like version after the PDF\'s "OR:", word-for-word.',
        "parent": "",
    }[sample]
    return f"""\
Morrell L et al. (2021), "Public preferences for delayed or immediate antibiotic prescriptions in
UK primary care: a choice experiment", PLOS Medicine 18(8): e1003737. Data: Oxford ORA, doi
10.5287/ora-kqbdzmxg6.

GENERATED by scripts/gen_ora_stepup.py; every judgement is in its docstring.

{who} Each answered the same 12 choice questions (one fixed design, no blocks), each a single
profile of seven attributes, choosing a standard prescription (start now) or a back-up one
(start in a few days if needed). {order}

WORDING. The instrument, word-for-word. shared_context: the choice screen's first paragraph;
each arm opens with the rest of it (the two options and "... situation is described below."). TABLE
arms: "<row label>: <cell>" for the seven rows.{text_arm} OURS: line breaks, "- " bullets and the
colons. shared_context opens with the seven feature definitions respondents read once before
the questions (heading and definition, word-for-word; OURS the narrating line "Before the choice
questions, you read what each feature of the situations means:"); the level lists, diagrams and
Feature 7's "As described before" paragraph are left out. Not built:
the practice question, the ranking exercises, everything after the choices.

OUTCOME. "In this situation, which would you prefer?" word-for-word, then OURS: '1 means "A
standard prescription"; 2 means "A back-up prescription".' Nominal 1-2.

WHO. Completes only (surveystatus 1); the panel's speeders and bad open-ended answers, though
they answered all 12, are not in the authors' sample and are left out.

PERSONA: the deposit's anonymised recodes (age in three bands, graduate yes/no, adults in
household) and gender, ethnicity, employment, partner status{", dependent children" if sample == "adult" else ", has children under 18"}.

Reproduced from the built rows: the paper's Table 4 random-intercept logit, every odds ratio to
three decimals, and its descriptive shares. Income is left out: the deposit's two-band recode
puts "Prefer not to say" in "£30,000 or more" (the paper's Table 2 counts sum to it exactly)."""


def recipe(sample: str) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE[sample])
    assert len(coded) == sum(N_COMPLETE[sample].values())
    d = design(sample)
    for k in QUESTIONS:
        for a in ATTRS:
            assert set(coded[f"{a}_q{k}"]) == {d[k][a]}, (sample, k, a)
    considered = {
        "qpractice": "the practice question, one fixed profile for everyone; not built",
        "qrankingex qrankingex2": "attribute rankings before and after the choices; not "
        "manipulations",
        "d9": "format preference, asked after the choices",
    }
    if sample == "parent":
        considered["qsplit"] = "1 (Table) for every parent: the parent sample was not in the "
        considered["qsplit"] += "test of display formats (codebook)"
    return {
        "study_id": STUDY_ID,
        "source": "ora",
        "experiment": sample,
        "title": TITLE[sample],
        "data_file": DATA_FILE[sample],
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(sample),
        "condition": {
            "source_vars": item_vars(1, sample),
            "shared_context": shared_context(sample),
            "factors": (["format"] if sample == "adult" else []) + list(ATTRS),
            "considered_and_rejected": considered,
            "arms": arms(sample),
        },
        "outcomes": outcomes(sample),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {field: field for field, _, _ in PERSONA[sample]},
    }


def dump(sample: str) -> str:
    return yaml.dump(recipe(sample), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for s in SAMPLES:
            path = RAW / DATA_FILE[s]
            prep(s).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    status = 0
    for s in SAMPLES:
        text = dump(s)
        if args.check:
            same = RECIPE[s].exists() and RECIPE[s].read_text() == text
            print(("matches " if same else "DIFFERS ") + RECIPE[s].name)
            status |= 0 if same else 1
        else:
            RECIPE[s].write_text(text)
            print(f"wrote {RECIPE[s].relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
