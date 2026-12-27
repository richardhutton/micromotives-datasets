#!/usr/bin/env python3
"""Write recipes/ukds_7886_dce.yaml and recipes/ukds_7886_wtp.yaml: managing minor ailments,
which of two community pharmacies (or neither) UK adults would visit with flu-like symptoms,
and the most they would pay to deal with those symptoms at a pharmacy.

    uv run python scripts/gen_ukds_7886.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_ukds_7886.py           # write both recipes
    uv run python scripts/gen_ukds_7886.py --check   # exit 1 if either recipe differs

UK Data Service SN 7886, "Managing Minor Ailments: the Public's Preferences for Attributes of
Community Pharmacies, 2013", doi 10.5255/UKDA-SN-7886-1 (Watson V, Ryan M, Porteous T,
University of Aberdeen; MRC Methodology Grant). Paper (the answer key): Porteous T, Ryan M,
Bond C, Watson M, Watson V (2016), "Managing Minor Ailments; The Public's Preferences for
Attributes of Community Pharmacies. A Discrete Choice Experiment", PLoS ONE 11(3): e0152257.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/ukds_7886/UKDA-7886-spss/, gitignored; the UKDS SPSS bundle rich downloaded on
27 Dec 2026)
  spss/spss19/mma_dataarchive.sav   1,049 respondents x 271 variables, one row per person.
  mrdoc/pdf/7886_questionnaire.pdf  THE AUTHORITY ON EVERY WORD BELOW. Read twice, by poppler:
        `pdftotext` (plain text, data/raw/ukds_7886/questionnaire.txt) for running text, and
        `pdftotext -bbox` (data/raw/ukds_7886/questionnaire_bbox.html, every word with its
        position) for the 48 choice tables, whose cells are read by column. Both written by
        this script.
  mrdoc/pdf/7886_user_guide.pdf     blocks, wide-format choice variables, missing values.
  paper: Tables 1 (attributes and levels), 4 (sample) and 5 (error components logit), read
        from journals.plos.org (the tables are images there).

LICENCE. UK Data Service End User Licence. rich's UKDS permission (docs/ukds_permission_granted.md,
EUL clause 5.5) covers derived rows on his private Hugging Face repo and RunPod pods and Jev on
the instrument; nothing here is published. Jev saw only labels and instrument text.

MODE. The paper and the user guide say Ipsos MORI interviewed people face to face in their homes
by computer-assisted personal interview, 4-24 March 2013, 1,049 interviews from 3,885
approaches. The deposited questionnaire is laid out for paper (a cover letter, tick boxes,
"return it to Ipsos MORI in the reply-paid envelope"), and the data carry "incorrect response"
codes typical of scanned forms. Which form a given person met is not recorded. The words are
the questionnaire's either way; the conditions carry no tick-box mechanics except where the
question itself says "tick".

=== EXPERIMENT 1: THE CHOICE EXPERIMENT (recipe ukds_7886_dce) ===

THE DESIGN (questionnaire pp. 7-32; user guide; paper, Methods). 48 choice sets in six blocks of
eight. Each set shows Pharmacy A and Pharmacy B, each described by eight attributes, and a third
column, "Do nothing", which is the same in every set. The block a person answered is `block`
(180/190/178/168/165/168). The user guide says respondents were randomised to a block
("Missing values because respondents were not asked that question e.g. they were randomised to a
different DCE block"); the paper adds that quota sampling aimed at an approximately equal number
of responses per block. Answers are
choice<k>_block<b>, 1 "I would visit pharmacy A", 2 "...pharmacy B", 3 "I would do nothing", 4
"incorrect response". Every person answered all eight of their block's sets (asserted: 8,392
answers, none blank, none code 4) and nothing outside it. The eight sets of a block are printed
in a fixed order; nothing says it was randomised, so task_num is the set's place in its block
(0-7), the order every member of the block met them.

BLOCK TO CONDITION. One arm per choice set, 48 arms, condition_num = 8 x (block - 1) + (set - 1).
--prep writes, per person, cs_1..cs_8 (that arm's number + 1, for the k-th set of their block)
and answer_1..answer_8 (choice<k>_block<block>); outcome k reads answer_k under condition_var
cs_k. The pharmacy that a set's column A or B describes is fixed by the instrument, so the row's
A and B are the ones that person saw.

READING THE TABLES. Words are assigned to a column by their horizontal centre (labels left of
192 pt, A to 314, B to 435, Do nothing beyond), lines grouped within 4 pt, and each column's
words read top to bottom. A column must then parse, in order, as exactly one printed level of
each attribute (LEVELS below), with nothing left over; the label column must read the eight
row labels and the Do nothing column its five cells, in every set. All 96 pharmacy columns
parse; every level appears; each set has one friendly and one unfriendly pharmacy, one asking
questions and one not, one where you understand your symptoms better and one where you do not
(asserted; the design is built that way). The levels as printed differ from the paper's Table 1
in small ways and the questionnaire wins: "Beside a Dr's surgery" (Table 1: "Beside a doctor's
surgery"), "Not friendly & unapproachable" (Table 1: "Not friendly and approachable"), "A
pharmacist", "&" for "and".

WHAT EACH ROW SAYS (the condition)
  shared_context, word-for-word from p. 7 ("Choosing between different pharmacies"): "Please
    continue to imagine this situation:", the two scenario bullets (the symptoms; no doctor's
    appointment for 7 days, no medicines at home), and the three paragraphs and three bullets
    that explain the task, down to "Your personal opinion is what matters." OURS: "- " bullets
    and line breaks. "Please continue to imagine" is the instrument's own phrase and is kept;
    the scenario it continues is printed in full beneath it, so nothing is missing.
  Each arm: the choice table, one alternative at a time in the printed column order: "Pharmacy
    A", then "<row label>: <cell>" for its eight rows; the same for "Pharmacy B"; then "Do
    nothing" with its five cells. The Do nothing column's cells span rows ("You go nowhere"
    sits across location and car park, "You don't speak to a health professional" across the
    three staff rows), so each carries the labels of the rows it spans joined by " / ". OURS:
    the colons, the " / ", the line breaks. The Do nothing column is the same in every set; it
    stays in the arm, after A and B, because hoisting it into shared_context would put the
    third column of the table before the first two.
  LEFT OUT: "Choice <k>:" (a row cannot say where it sat in a sequence) and "Please tick one
    box" (mechanics). "ON THE FOLLOWING PAGE THERE IS AN EXAMPLE ..." and the EXAMPLE CHOICE
    QUESTION (p. 8): a worked example of the format, with a filled-in answer and a paragraph on
    what that person's choice of Pharmacy B meant. It defines nothing the table does not show,
    and its own levels ("Beside Dr Surgery", "Pharmacist") differ from the 48 sets'; carrying a
    second, answered table into every row would put a choice no respondent made beside the one
    they did (the riskiest judgement in this build; CONVENTIONS, "Attribute definitions read
    before a choice task", keeps definitions and leaves out examples of the mechanics).
  NOT SHOWN either: questions 1-13 (pharmacy use, beliefs about medicines, single-attribute
    questions about location, parking, staff, questions and understanding), which come before
    the choices and are questions, not definitions, and question 14 (built below).

OUTCOME. "Please compare the pharmacies and tick which pharmacy, if any, you would visit"
(word-for-word, each set's heading after "Choice <k>:") then, OURS, '1 means "I would visit
pharmacy A"; 2 means "I would visit pharmacy B"; 3 means "I would do nothing".' (the three
answer boxes, word-for-word). Nominal 1-3, the data's codes; code 4 "incorrect response" is a
non-answer and declared missing (no occurrences).

FACTORS (structured metadata, one per attribute per pharmacy): a_location .. a_cost and
b_location .. b_cost, each the printed cell ("better understanding" / "no better understanding"
for the long understanding cells). The Do nothing column has no factor: it never varies.

=== EXPERIMENT 2: THE PAYMENT CARD (recipe ukds_7886_wtp) ===

Question 14a, asked of everyone before the choice experiment: the most they would be willing to
pay to deal with the symptoms at a pharmacy, ticked on a card of £0, £1.75, £3.00, £5.00, £8.50,
£14.00, £25.00, £40.00 and "More than £40.00" with the amount written in. The deposit's iq14a
holds the amount in pounds: the card's values, and 50 for three respondents (asserted: no
other value). The 50s sit where "More than £40.00" and its write-in box are; neither the user
guide nor the data dictionary (iq14a: numeric, scale, no value labels) says whether 50 is the
amount written in or a code for that box. Kept as stored, as an amount, with that caveat. Six respondents carry -2, which has no label and is no amount;
blank (dropped). Nothing was randomised: one arm, everyone in it.
  CONDITION: the scenario as Section 2 first states it ("Please imagine this situation:" and
    the symptoms paragraph) and the paragraph that follows question 6 ("We are interested in
    how people deal with symptoms ... pharmacy characteristics."), word-for-word. Questions 6-13
    between them are not shown (questions, not stimulus).
  OUTCOME: question 14a word-for-word, its two bullets as "- " lines (OURS), then the card's
    amounts as printed ("Maximum amount willing to pay: £0, £1.75, ... More than £40.00 (please
    write in below the maximum amount you would be prepared to pay)"; OURS the commas and
    brackets). Scale 0-100 with two decimals (the card's top printed amount is £40.00; 100
    is OURS, to hold an answer above £40, and no stored answer exceeds 50). A money amount: its
    outcome_type is decimal_amount, which the training project scores in training and leaves
    out of the eval.
  Question 14b (why not pay, for those at £0) is free text coded after the fact: not built.

=== WHO AND PERSONA (both recipes) ===

All 1,049 respondents (the paper's N: "Number of individuals 1049", "Number of observations
25176" = 1,049 x 8 x 3). Ids are "ukds7886_<serial_number>". Persona, Section 3 (asked after the
choices; stable facts no pharmacy table can move), labels in the questionnaire's words:
  - sex <- q18 "What is your sex?" Male / Female; 3 "incorrect response" blank (none).
  - year_of_birth <- q17; -1 (unlabelled; the paper's 8 "Missing") blank. Not converted to an
    age: 2013 minus the year reproduces the paper's age bands exactly, but a person born in
    a year has one of two ages in March, and the year is what was asked.
  - education <- q19, "Which of these qualifications do you have?", TICK EVERY BOX. Not a
    single answer, so a level is read only where the ticks fix it: the degree box ticked ->
    that box's words (crosswalk: Bachelors to postgraduate, as uk_k7tw5_osf, uk_pr8zu_osf and
    uk_xsfev_osf map the same merged box). That ASSERTS degree level for a box that also holds
    sub-degree NVQ/SVQ 4-5, HNC and HND; it is kept for consistency with those three schemes,
    and because no canonical value spans sub-degree higher education through postgraduate
    ("Some college to bachelors" stops short of the box's MA, PhD and PGCE); only "No qualifications" ticked -> "No qualifications" (Less than high school);
    only boxes among the six school, vocational and apprenticeship boxes ticked -> the
    canonical "Below degree level (not further distinguished)". Blank otherwise: professional,
    other or foreign qualifications without the degree box (their level is not stated), "No
    qualifications" beside another box, and "Prefer not to say". New crosswalk scheme
    uk_ukds_7886 (merge only).
  - general_health <- q20 Very good .. Very bad; 6 "incorrect response" blank.
  - limiting_health_problem <- q21 "Yes, limited a lot" / "Yes, limited a little" / "No".
  - chronic_illness <- q22 Yes / No.
  - employment <- q23 "Last week, were you:", TICK ALL THAT APPLY. Where exactly one box is
    ticked, that box's words (without the "?"); the coded write-ins (voluntary work, carer,
    other) are the "Other" box. Several boxes ticked -> blank. A lone "Unemployed" is blank
    too: the instrument offers it beside "Actively looking for a job", so it does not say
    whether the person was looking, and the canonical list distinguishes only looking from
    not looking (every existing scheme's plain "Unemployed" maps to looking, which this one
    cannot claim). Crosswalk scheme uk_ukds_7886: employee, family business, other paid work
    and temporarily away from work -> Employed (hours not distinguished) (all in employment
    by the Labour Force Survey's definition); self-employed -> Self employed; "A student" -> a
    new canonical "Student (hours not distinguished)", the student counterpart of "Employed
    (hours not distinguished)": the box never says full time, and the only student value,
    "Full time student", would split it (uk_k369t_osf maps a plain "Student" there and says
    so; that scheme is left unchanged); a Government training scheme is neither study nor
    a stated job -> Other (uk_ukhls_innovation_panel's "Full time student" for it is not
    followed, for the same reason); actively looking -> Unemployed looking; retired ->
    Retired; looking after home or family and Other -> Other; long-term sick or disabled ->
    Disabled.
  - work_status_last_week <- every q23 box ticked, in the questionnaire's order, joined by
    "; " (the whole answer, multiple ticks included).
  - income <- q24c, the deposit's merge of weekly (q24a) and annual (q24b) answers onto the
    annual bands (each weekly band is the annual one divided by 52: asserted, with q24c equal
    to whichever was ticked), in the annual column's words ("Up to £5,199 per year" ..
    "£52,000 and above per year"); 10 "Prefer not to say" and 11 "incorrect response" blank.
    Reproduces the paper's Table 4 counts exactly. Crosswalk scheme uk_ukds_7886: each band
    to the narrowest existing UK band that holds it; the two top bands (£36,400 to £51,999,
    £52,000 and above) sit inside none and are added as canonical values.
  - region <- region (the sampling region, not asked): the deposit's twelve labels in title
    case; "Yorkshire and Humberside" is the canonical "Yorkshire and the Humber" (crosswalk).
  - internet_access <- q26 Yes / No.
  Not used: q25 (Minor Ailments Scheme: about the topic), q27 (how they go online), q28
  (voting duty), q29 (comments), q15-q16 (about the choice task), ivl (interview length).

JEV. scripts/recipe_prep.py ukds_7886 --source ukds (27 Dec 2026): assignment `block`
(confidence 0.94); persona gender q18 (1.00) and region (1.00) accepted; income q24a (0.71,
REVIEW) overruled for q24c, the deposit's merge of q24a and q24b, since q24a alone is half the
sample; education q19_7 (0.47, REVIEW) and employment q23_1 (0.69, REVIEW) are single ticks of
tick-all questions, replaced by the readings above. Its labels pass judged 40 of 271 columns
(none of the persona or choice variables); "incorrect response", "prefer not to say" and -1/-2
were read here by eye against the questionnaire. No questionnaire was scanned by quex (the PDF
is not a format it reads); the instrument has no directives that gate stimulus text, only
routing (14a to 14b, 16a to 16b, 26 to 27).

ANSWER KEY (tests/test_gen_ukds_7886.py)
  - the paper's Table 4 from the coded file: sex 515/534, age bands 195/266/242/229/109 with 8
    missing (2013 minus year of birth), general health 320/434/220/61/14, the nine income bands
    and 314 prefer not, the twelve regions; and 61% always considered all attributes (q16a).
  - the paper's Table 5 from the BUILT rows: the error components logit (a normal random
    constant on both pharmacies, effects coding, waiting time in hours, cost in pounds), fitted
    by Gauss-Hermite quadrature: every coefficient and the log-likelihood. Waiting time is 5,
    12, 24 or 48 hours; the do-nothing column is the zero utility.
"""

from __future__ import annotations

import argparse
import html
import re
import subprocess
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "ukds_7886"
RAW = REPO / "data" / "raw" / STUDY_ID
BUNDLE = RAW / "UKDA-7886-spss"
SAV = BUNDLE / "spss" / "spss19" / "mma_dataarchive.sav"
PDF = BUNDLE / "mrdoc" / "pdf" / "7886_questionnaire.pdf"
TXT = RAW / "questionnaire.txt"
BBOX = RAW / "questionnaire_bbox.html"
DATA_FILE = f"{STUDY_ID}.csv"
EXPERIMENTS = ("dce", "wtp")
RECIPE = {e: REPO / "recipes" / f"{STUDY_ID}_{e}.yaml" for e in EXPERIMENTS}

N_PEOPLE = 1049
N_BLOCK = {1: 180, 2: 190, 3: 178, 4: 168, 5: 165, 6: 168}
BLOCKS = tuple(range(1, 7))
SETS = tuple(range(1, 9))

# --- the choice tables (questionnaire pp. 9-32) ------------------------------------------
ATTRS = (
    "location",
    "parking",
    "wait",
    "staff",
    "attitude",
    "questions",
    "understanding",
    "cost",
)
ROW_LABEL = {
    "location": "Pharmacy location",
    "parking": "Find a car park space nearby",
    "wait": "Waiting time until you can deal with symptoms",
    "staff": "You are served by",
    "attitude": "Who is",
    "questions": "Asks questions about your symptoms and general health",
    "understanding": "After speaking with pharmacy staff",
    "cost": "Cost",
}
UNDERSTAND = (
    "You understand your symptoms better and you feel like you know the best thing to do to "
    "manage them"
)
NOT_UNDERSTAND = (
    "You don’t understand your symptoms any better and you don’t feel like you know the best "
    "thing to do to manage them"
)
LEVELS: dict[str, tuple[str, ...]] = {
    "location": (
        "At the local shops",
        "In a shopping centre",
        "In a supermarket",
        "Beside a Dr’s surgery",
    ),
    "parking": ("Definitely", "Probably", "Unlikely", "No"),
    "wait": ("5 hours", "12 hours", "1 day", "2 days"),
    "staff": (
        "A pharmacist",
        "A trained medicine counter assistant",
        "An untrained medicine counter assistant",
    ),
    "attitude": ("Friendly & approachable", "Not friendly & unapproachable"),
    "questions": ("Yes", "No"),
    "understanding": (UNDERSTAND, NOT_UNDERSTAND),
    "cost": ("£2.50", "£7.50", "£15.00", "£25.00"),
}
FACTOR_NAME = {UNDERSTAND: "better understanding", NOT_UNDERSTAND: "no better understanding"}
WAIT_HOURS = {"5 hours": 5, "12 hours": 12, "1 day": 24, "2 days": 48}
# The Do nothing column: each cell with the row labels it spans.
DO_NOTHING = (
    (("location", "parking"), "You go nowhere"),
    (("wait",), "No wait"),
    (("staff", "attitude", "questions"), "You don’t speak to a health professional"),
    (("understanding",), "No different"),
    (("cost",), "£0"),
)
HEADING = "Please compare the pharmacies and tick which pharmacy, if any, you would visit"
ANSWERS = ("I would visit pharmacy A", "I would visit pharmacy B", "I would do nothing")
OUTCOME_DCE = f'{HEADING} 1 means "{ANSWERS[0]}"; 2 means "{ANSWERS[1]}"; 3 means "{ANSWERS[2]}".'
# Column boundaries, in points (header centres: A 249, B 377, Do nothing 491).
LABEL_MAX, A_MAX, B_MAX = 192.0, 314.0, 435.0

# --- running text (questionnaire pp. 4, 6, 7) ----------------------------------------------
SYMPTOMS = (
    "You have a headache and a fever, your bones are aching, you have a sore throat and your "
    "nose feels slightly blocked up. You are still able to do all the things you usually do but "
    "are more tired than usual. The symptoms started to appear four days ago, and were slightly "
    "worse when you woke up this morning."
)
NO_DOCTOR = (
    "A doctor’s appointment is not available for 7 days and you don’t have any of the medicines "
    "you might need at home."
)
DCE_INTRO = [
    "Most people can choose between a few different pharmacies to visit when they are ill. We "
    "would like to understand how a pharmacy’s characteristics affect whether or not you would "
    "visit it if you were in the situation described above. To help us understand how people "
    "choose a pharmacy, we are going to ask you to make a series of 8 choices.",
    "Each choice will describe two pharmacies that you can go to. We would like you to tell us "
    "if you would go to one of the pharmacies, and, if so, which one.",
]
DCE_BULLETS = [
    "In each choice, please imagine that you can only go to one of the two pharmacies or do "
    "nothing.",
    "If you choose to do nothing, this means that you would deal with your symptoms by "
    "yourself, you would not ask anyone for information or advice and would not take any "
    "medicines or treatment.",
    "At first glance the options for each choice may appear the same, but in fact each one is "
    "different.",
]
DCE_CLOSE = (
    "We understand that some of the choices will be difficult to make, but there are no right or "
    "wrong answers. Your personal opinion is what matters."
)
WTP_LEAD = (
    "We are interested in how people deal with symptoms like the ones described above. We would "
    "like to know what you would do if you had these symptoms. In particular, we would like to "
    "know if you would visit a pharmacy to deal with these symptoms."
)
WTP_LEAD2 = (
    "The pharmacies that you can visit will be different from each other in many respects. We "
    "would like to know what you think about different pharmacy characteristics."
)
Q14A = (
    "How much would you be prepared to spend dealing with the symptoms we described using a "
    "pharmacy?"
)
Q14A_COSTS = "Please think about all the costs involved with visiting a pharmacy, such as:"
Q14A_BULLETS = (
    "travel costs (including bus fares or petrol costs or car park charges)",
    "the cost of any treatment (including non-prescription medicines)",
)
Q14A_REMEMBER = (
    "Please remember that any money you spend dealing with your symptoms you would not have to "
    "spend on other things."
)
Q14A_TICK = (
    "Please tick below the maximum you would be willing to pay to deal with the symptoms "
    "described at a pharmacy?"
)
CARD_HEAD = "Maximum amount willing to pay"
CARD = ("£0", "£1.75", "£3.00", "£5.00", "£8.50", "£14.00", "£25.00", "£40.00")
CARD_MORE = "More than £40.00"
CARD_WRITE = "please write in below the maximum amount you would be prepared to pay"
CARD_VALUES = (0.0, 1.75, 3.0, 5.0, 8.5, 14.0, 25.0, 40.0)
WTP_MAX = 100
WTP_NOT_AMOUNT = {-2.0: 6}  # unlabelled; blank
WTP_WRITE_INS = {50.0: 3}  # stored 50: amount written in, or a code? (docstring)

# --- persona -------------------------------------------------------------------------------
SEX = {1: "Male", 2: "Female"}  # 3 incorrect response
HEALTH = {1: "Very good", 2: "Good", 3: "Fair", 4: "Bad", 5: "Very bad"}  # 6 incorrect
LIMITED = {1: "Yes, limited a lot", 2: "Yes, limited a little", 3: "No"}  # 4 incorrect
YES_NO = {1: "Yes", 2: "No"}  # 3 incorrect
INCOME = {
    1: "Up to £5,199 per year",
    2: "£5,200 and up to £10,399 per year",
    3: "£10,400 and up to £15,599 per year",
    4: "£15,600 and up to £20,799 per year",
    5: "£20,800 and up to £25,999 per year",
    6: "£26,000 and up to £31,199 per year",
    7: "£31,200 and up to £36,399 per year",
    8: "£36,400 and up to £51,999 per year",
    9: "£52,000 and above per year",
}  # 10 prefer not to say, 11 incorrect response
INCOME_WEEKLY = {
    1: "Up to £99 per week",
    2: "£100 and up to £199 per week",
    3: "£200 and up to £299 per week",
    4: "£300 and up to £399 per week",
    5: "£400 and up to £499 per week",
    6: "£500 and up to £599 per week",
    7: "£600 and up to £699 per week",
    8: "£700 and up to £999 per week",
    9: "£1000 and above per week",
}
REGION = {
    1: "North East",
    2: "North West",
    3: "Yorkshire and Humberside",
    4: "West Midlands",
    5: "East Midlands",
    6: "East of England",
    7: "South West",
    8: "South East",
    9: "London",
    10: "Wales",
    11: "Scotland",
    12: "Northern Ireland",
}
DEGREE = (
    "Degree (for example BA, BSc), Higher degree/Postgraduate qualifications (for example MA, "
    "PhD, PGCE), NVQ / SVQ Level 4-5, HNC, HND, RSA Higher Diploma, BTEC Higher Level or "
    "equivalent"
)
NO_QUALS = "No qualifications"
BELOW_DEGREE = "Below degree level (not further distinguished)"  # a canonical value
SCHOOL_BOXES = (
    1,
    2,
    3,
    4,
    5,
    6,
)  # q19_1..q19_6: GCSE, NVQ 1-2, 5+ GCSE, apprenticeship, A level, NVQ 3
WORK = {
    1: "Working as an employee",
    2: "Self-employed or freelance",
    3: "On a Government sponsored training scheme",
    4: "Working paid or unpaid for your own or your family’s business",
    5: "Away from work ill, maternity leave, on holiday or temporarily laid off",
    6: "Doing any other kind of paid work",
    7: "Actively looking for a job",
    8: "Unemployed",
    9: "Retired (whether receiving a pension or not)",
    10: "A student",
    11: "Looking after home or family",
    12: "Long-term sick or disabled",
    13: "Other",  # coded write-in: voluntary work
    14: "Other",  # coded write-in: carer
    15: "Other",
}
WORK_NO_SINGLE = {8}  # a lone "Unemployed": looking or not is not stated (docstring)
PERSONA_FIELDS = (
    "sex",
    "year_of_birth",
    "education",
    "general_health",
    "limiting_health_problem",
    "chronic_illness",
    "employment",
    "work_status_last_week",
    "income",
    "region",
    "internet_access",
)


# --- reading the instrument ----------------------------------------------------------------
def _pdftotext(out: Path, *flags: str) -> None:
    if not out.exists():
        subprocess.run(["pdftotext", *flags, str(PDF), str(out)], check=True)


@cache
def text() -> str:
    _pdftotext(TXT)
    return TXT.read_text()


def squash(s: str) -> str:
    """No whitespace and no Symbol-font glyphs: the PDF's line breaks fall anywhere, and its
    private-use glyphs (U+F000-U+F0FF: bullets, tick boxes, the tick in "Please tick [tick]
    below") are layout; words never change."""
    return re.sub(r"[\s\uf000-\uf0ff]+", "", s)


@cache
def squashed() -> str:
    return squash(text())


_WORD = re.compile(
    r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>'
)
Word = tuple[float, float, float, str]  # x centre, x min, y min, text


def _columns(region: list[Word]) -> dict[str, str]:
    cols: dict[str, list[Word]] = defaultdict(list)
    for w in region:
        xc, x0 = w[0], w[1]
        col = (
            "L" if x0 < 60 or xc < LABEL_MAX else "A" if xc < A_MAX else "B" if xc < B_MAX else "N"
        )
        cols[col].append(w)
    out = {}
    for col, ws in cols.items():
        ws.sort(key=lambda w: w[2])
        lines: list[list[Word]] = []
        for w in ws:
            if lines and w[2] - lines[-1][0][2] < 4:
                lines[-1].append(w)
            else:
                lines.append([w])
        out[col] = " ".join(w[3] for ln in lines for w in sorted(ln, key=lambda w: w[1]))
    return out


def parse_column(s: str) -> tuple[str, ...]:
    """A pharmacy column as exactly one printed level per attribute, in order."""
    cells = []
    for attr in ATTRS:
        hit = [v for v in LEVELS[attr] if s == v or s.startswith(v + " ")]
        assert len(hit) == 1, (attr, s[:60])
        cells.append(hit[0])
        s = s[len(hit[0]) :].strip()
    assert not s, s
    return tuple(cells)


@cache
def choice_sets() -> dict[tuple[int, int], dict[str, tuple[str, ...]]]:
    """(block, set) -> {"A": eight cells, "B": eight cells}, read from the PDF by column."""
    _pdftotext(BBOX, "-bbox")
    out: dict[tuple[int, int], dict[str, tuple[str, ...]]] = {}
    block = None
    label_line = " ".join(ROW_LABEL[a] for a in ATTRS)
    nothing_line = " ".join(cell for _, cell in DO_NOTHING)
    for page in BBOX.read_text().split("<page ")[1:]:
        words: list[Word] = [
            ((float(a) + float(c)) / 2, float(a), float(b), html.unescape(t))
            for a, b, c, _, t in _WORD.findall(page)
        ]
        words.sort(key=lambda w: (round(w[2]), w[1]))
        for i, w in enumerate(words):
            if w[3] == "BLOCK" and w[1] < 80:
                block = int(words[i + 1][3])
        anchors = [
            (w[2], int(words[i + 1][3][:-1]))
            for i, w in enumerate(words)
            if w[3] == "Choice" and w[1] < 80 and re.fullmatch(r"\d:", words[i + 1][3])
        ]
        for j, (y0, k) in enumerate(anchors):
            assert block is not None
            y1 = anchors[j + 1][0] if j + 1 < len(anchors) else 1e9
            region = [w for w in words if y0 < w[2] < y1]
            cost_y = [w[2] for w in region if w[3] == "Cost" and w[1] < 60]
            head_y = [w[2] for w in region if w[3] == "Pharmacy" and w[1] > 200]
            assert len(cost_y) == 1 and len(head_y) == 2, (block, k)
            cells = [w for w in region if min(head_y) + 2 < w[2] < cost_y[0] + 5]
            cols = _columns(cells)
            assert cols["L"] == label_line, (block, k, cols["L"])
            assert cols["N"] == nothing_line, (block, k, cols["N"])
            assert (block, k) not in out, (block, k)
            out[(block, k)] = {"A": parse_column(cols["A"]), "B": parse_column(cols["B"])}
    assert sorted(out) == [(b, k) for b in BLOCKS for k in SETS], sorted(out)
    return out


def check_instrument() -> None:
    """Every word the rows carry is in the questionnaire, as printed."""
    page = squashed()
    sets = choice_sets()
    for attr in ATTRS:
        seen = Counter(s[col][ATTRS.index(attr)] for s in sets.values() for col in "AB")
        assert set(seen) == set(LEVELS[attr]), (attr, seen)
    for key, s in sets.items():
        for attr in ("attitude", "questions", "understanding"):
            i = ATTRS.index(attr)
            assert s["A"][i] != s["B"][i], (key, attr)
    assert page.count(squash(f"{HEADING}")) == 49  # 48 sets and the example
    assert page.count(squash("I would visit pharmacy A I would visit pharmacy B")) >= 48
    shared = [
        "Please continue to imagine this situation:",
        SYMPTOMS,
        NO_DOCTOR,
        *DCE_INTRO,
        *DCE_BULLETS,
        DCE_CLOSE,
    ]
    assert squash(" ".join(shared)) in page
    assert squash(f"Please imagine this situation: {SYMPTOMS}") in page
    assert squash(f"{WTP_LEAD} {WTP_LEAD2}") in page
    q14 = " ".join([Q14A, Q14A_COSTS, *Q14A_BULLETS, Q14A_REMEMBER, Q14A_TICK, CARD_HEAD])
    assert squash(q14) in page
    for amount in (*CARD, CARD_MORE, CARD_WRITE):
        assert squash(amount) in page, amount
    for words in (DEGREE, NO_QUALS, *INCOME.values(), *INCOME_WEEKLY.values()):
        assert squash(words) in page, words
    for code, words in WORK.items():
        if code < 13 and code != 9:
            assert squash(words) in page, words
    # The PDF's text layer splits box 9 around its wrapped line ("Retired" ... "not)?" ...
    # "(whether receiving a pension or"); each piece is checked, and the deposit's own label
    # for q23_9 reads "retired (whether receiving a pension or not)".
    for piece in ("Retired", "(whether receiving a pension or", "not)?"):
        assert squash(piece) in page, piece
    assert "randomi" not in text().lower()


# --- reading the deposit -------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(SAV))
    return df


def choice_var(block: int, k: int) -> str:
    return f"choice{k}_block{block}"


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_PEOPLE and df["serial_number"].is_unique
    assert df["block"].value_counts().to_dict() == {float(b): n for b, n in N_BLOCK.items()}
    for b in BLOCKS:
        mine = df["block"] == b
        for k in SETS:
            col = df[choice_var(b, k)]
            assert set(col[mine]) <= {1.0, 2.0, 3.0}, (b, k)  # no blank, no code 4
            assert col[~mine].isna().all(), (b, k)
    wtp = df["iq14a"]
    valid = set(CARD_VALUES) | set(WTP_WRITE_INS) | set(WTP_NOT_AMOUNT)
    assert set(wtp) <= valid, set(wtp) - valid
    for v, n in {**WTP_WRITE_INS, **WTP_NOT_AMOUNT}.items():
        assert int((wtp == v).sum()) == n, v
    # Those at £0 were routed to 14b, and only they.
    assert (df["q14b_01"].notna() == (wtp == 0)).all()
    # q24c is whichever of the weekly or annual answers was ticked.
    a, b, c = df["q24a"], df["q24b"], df["q24c"]
    assert not (a.notna() & b.notna()).any()
    assert (c == a.fillna(b)).all()
    for v in ("q18", "q20", "q21", "q22", "q26"):
        assert df[v].notna().all(), v
    assert set(df["q18"]) <= {1, 2} and set(df["q22"]) <= {1, 2} and set(df["q26"]) <= {1, 2}
    assert set(df["q20"]) <= set(HEALTH) and set(df["q21"]) <= set(LIMITED)
    assert set(df["region"]) <= set(REGION)
    years = df["q17"]
    assert set(years[years < 1900]) == {-1.0} and years[years > 0].between(1900, 1995).all()


def education(row: pd.Series) -> str | None:
    ticked = {i for i in range(1, 13) if row[f"q19_{i}"] == 1}
    if 12 in ticked:
        return None
    if 7 in ticked:
        return DEGREE if 11 not in ticked else None
    if ticked == {11}:
        return NO_QUALS
    if ticked and ticked <= set(SCHOOL_BOXES):
        return BELOW_DEGREE
    return None


def work(row: pd.Series) -> tuple[str | None, str | None]:
    """(employment, work_status_last_week)."""
    ticked = [i for i in range(1, 16) if row[f"q23_{i}"] == 1]
    labels = list(dict.fromkeys(WORK[i] for i in ticked))
    status = "; ".join(labels) if labels else None
    if len(labels) != 1 or (len(ticked) == 1 and ticked[0] in WORK_NO_SINGLE):
        return None, status
    return labels[0], status


def label(mapping: dict[int, str], v: Any) -> str | None:
    if pd.isna(v) or int(v) not in mapping:
        return None
    return mapping[int(v)]


def prep() -> pd.DataFrame:
    check_instrument()
    df = deposit()
    check_deposit(df)
    out = pd.DataFrame({"id": [f"ukds7886_{int(s)}" for s in df["serial_number"]]})
    block = df["block"].astype(int).to_numpy()
    out["block"] = block
    for k in SETS:
        out[f"cs_{k}"] = 8 * (block - 1) + k
        out[f"answer_{k}"] = [
            int(df.at[i, choice_var(b, k)]) for i, b in zip(df.index, block, strict=True)
        ]
    out["asked"] = 1
    wtp = df["iq14a"].where(~df["iq14a"].isin(list(WTP_NOT_AMOUNT)))
    out["wtp"] = wtp.to_numpy()
    out["sex"] = [label(SEX, v) for v in df["q18"]]
    out["year_of_birth"] = [None if v < 1900 else str(int(v)) for v in df["q17"]]
    out["education"] = [education(r) for _, r in df.iterrows()]
    out["general_health"] = [label(HEALTH, v) for v in df["q20"]]
    out["limiting_health_problem"] = [label(LIMITED, v) for v in df["q21"]]
    out["chronic_illness"] = [label(YES_NO, v) for v in df["q22"]]
    pairs = [work(r) for _, r in df.iterrows()]
    out["employment"] = [p[0] for p in pairs]
    out["work_status_last_week"] = [p[1] for p in pairs]
    out["income"] = [label(INCOME, v) for v in df["q24c"]]
    out["region"] = [label(REGION, v) for v in df["region"]]
    out["internet_access"] = [label(YES_NO, v) for v in df["q26"]]
    assert out["id"].is_unique
    return out


# --- rendering -----------------------------------------------------------------------------
def bullets(lines: list[str] | tuple[str, ...]) -> str:
    return "\n".join(f"- {ln}" for ln in lines)


def shared_context_dce() -> str:
    return "\n\n".join(
        [
            "Please continue to imagine this situation:\n" + bullets([SYMPTOMS, NO_DOCTOR]),
            DCE_INTRO[0],
            DCE_INTRO[1] + "\n" + bullets(DCE_BULLETS),
            DCE_CLOSE,
        ]
    )


def pharmacy(name: str, cells: tuple[str, ...]) -> str:
    rows = [f"{ROW_LABEL[a]}: {c}" for a, c in zip(ATTRS, cells, strict=True)]
    return "\n".join([name, *rows])


def do_nothing() -> str:
    rows = [" / ".join(ROW_LABEL[a] for a in attrs) + f": {cell}" for attrs, cell in DO_NOTHING]
    return "\n".join(["Do nothing", *rows])


def arm_num(block: int, k: int) -> int:
    return 8 * (block - 1) + (k - 1)


def arms_dce() -> list[dict[str, Any]]:
    out = []
    for (block, k), s in sorted(choice_sets().items()):
        factors = {}
        for side in "AB":
            for attr, cell in zip(ATTRS, s[side], strict=True):
                factors[f"{side.lower()}_{attr}"] = FACTOR_NAME.get(cell, cell)
        out.append(
            {
                "raw": arm_num(block, k) + 1,
                "condition_num": arm_num(block, k),
                "factors": factors,
                "text": "\n\n".join(
                    [pharmacy("Pharmacy A", s["A"]), pharmacy("Pharmacy B", s["B"]), do_nothing()]
                ),
            }
        )
    return out


def outcome_wtp() -> str:
    card = ", ".join([*CARD, f"{CARD_MORE} ({CARD_WRITE})"])
    return "\n\n".join(
        [
            Q14A,
            Q14A_COSTS + "\n" + bullets(Q14A_BULLETS),
            Q14A_REMEMBER + "\n" + Q14A_TICK,
            f"{CARD_HEAD}: {card}",
        ]
    )


TITLE = {
    "dce": "Managing minor ailments: with flu-like symptoms and no doctor's appointment for 7 "
    "days, which of two community pharmacies UK adults would visit, or whether they would do "
    "nothing, as location, parking, waiting time, who serves them, staff friendliness, "
    "questions asked, whether they come away understanding their symptoms, and cost (£2.50 to "
    "£25) vary across 48 choice sets in six blocks of eight (UK adults, Ipsos MORI, March 2013)",
    "wtp": "Managing minor ailments: the most UK adults would pay to deal with flu-like symptoms "
    "at a pharmacy, on a payment card from £0 to more than £40 (UK adults, Ipsos MORI, March "
    "2013)",
}
LICENCE = (
    "UK Data Service End User Licence (SN 7886, doi 10.5255/UKDA-SN-7886-1). Used under rich's "
    "written UKDS permission (docs/ukds_permission_granted.md, EUL clause 5.5): derived rows on "
    "the private Hugging Face repo and RunPod Secure Cloud pods only; never published or "
    "redistributed."
)
PAPER = (
    'Porteous T, Ryan M, Bond C, Watson M, Watson V (2016), "Managing Minor Ailments; The '
    "Public's Preferences for Attributes of Community Pharmacies. A Discrete Choice Experiment\", "
    "PLoS ONE 11(3): e0152257. Data: UKDS SN 7886."
)
PERSONA_NOTE = (
    "PERSONA (Section 3, after the choices): sex, year of birth, education where the tick-all "
    "qualifications fix a level (degree box; only No qualifications; only school, vocational "
    "and apprenticeship boxes), general health, limiting health problem, chronic illness, "
    "employment where one box of the tick-all work question is ticked (a lone Unemployed "
    "blank), every work box ticked, household income (the deposit's weekly and annual answers "
    "on the annual bands), sampling region, internet access."
)


def notes(experiment: str) -> str:
    if experiment == "dce":
        body = """\
1,049 UK adults (Ipsos MORI, face to face, 4-24 March 2013; the deposited questionnaire is the
paper layout) imagine flu-like symptoms with no doctor's appointment for 7 days and answer 8
choice sets: Pharmacy A, Pharmacy B or do nothing. 48 sets in six blocks of eight (`block`;
the user guide: respondents "were randomised to a different DCE block"); one arm per set, condition_num = 8 x (block - 1) + set - 1;
outcome k is the k-th set of the person's block (fixed order).

WORDING. The questionnaire, word-for-word. shared_context: p. 7's scenario bullets and task
explanation. Each arm: the set's table, Pharmacy A's eight "<row label>: <cell>" lines, the
same for Pharmacy B, then the constant Do nothing column with the labels of the rows each cell
spans joined by " / ". OURS: colons, " / ", "- " bullets, line breaks. Cells read from the PDF
by column (pdftotext -bbox) and parsed against the printed levels. Left out: "Choice <k>:",
"Please tick one box", and the worked EXAMPLE CHOICE QUESTION (a second, answered table).

OUTCOME. Each set's heading word-for-word, then OURS: '1 means "I would visit pharmacy A"; 2
means "I would visit pharmacy B"; 3 means "I would do nothing".' Nominal 1-3; code 4
"incorrect response" missing (none)."""
    else:
        body = """\
1,049 UK adults (Ipsos MORI, face to face, 4-24 March 2013), question 14a, asked of everyone
before the choice experiment. No manipulation: one arm. Condition: the Section 2 scenario and
the paragraph that follows question 6, word-for-word. Outcome: question 14a and its payment card
word-for-word ("- " bullets, commas and brackets OURS). The deposit's iq14a is the amount in
pounds: the card's values, and 50 for three people, stored where "More than £40.00" is
(whether 50 is the written amount or a code is not stated); -2 (6, unlabelled) dropped. Scale
0-100 with two decimals (100 OURS, to hold an answer above £40): a money amount,
decimal_amount, training only."""
    return f"""\
{PAPER}

GENERATED by scripts/gen_ukds_7886.py; every judgement is in its docstring. Instrument:
data/raw/ukds_7886/UKDA-7886-spss/mrdoc/pdf/7886_questionnaire.pdf.

{body}

{PERSONA_NOTE}

Reproduced: the paper's Table 4 sample counts from the coded file and, from the built choice
rows, its Table 5 error components logit."""


CONSIDERED = {
    "q1 q2 q3 q4 q5a-q5l": "pharmacy use and beliefs about medicines, before the scenario; not "
    "manipulations",
    "q6 q7a-q7d q8 q9 q10a-q10c q11 q12a-q12b q13": "questions about the scenario and single "
    "pharmacy attributes, asked of everyone; not manipulations",
    "q14b": "reason for not paying (free text coded afterwards), routed from £0 at 14a",
    "q15a-q15g q16a q16b": "about the choice task itself, after it",
    "q25 q27 q28 q29": "minor ailments scheme registration, how they go online, voting duty, "
    "comments",
}


def persona_map() -> dict[str, str]:
    return {f: f for f in PERSONA_FIELDS}


def recipe(experiment: str) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == N_PEOPLE
    base: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "ukds",
        "experiment": experiment,
        "title": TITLE[experiment],
        "data_file": DATA_FILE,
        "min_respondent_age": 16,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(experiment),
    }
    if experiment == "dce":
        for k in SETS:
            assert set(coded[f"cs_{k}"]) == {arm_num(b, k) + 1 for b in BLOCKS}, k
        cond: dict[str, Any] = {
            "source_var": "cs_1",
            "shared_context": shared_context_dce(),
            "factors": [f"{s}_{a}" for s in "ab" for a in ATTRS],
            "considered_and_rejected": {
                "block": "the block, held per item as cs_1..cs_8 (the set's arm number + 1)",
                "iq14a": "built as its own recipe, ukds_7886_wtp",
                **CONSIDERED,
            },
            "arms": arms_dce(),
        }
        outcomes = [
            {
                "var": f"answer_{k}",
                "task_num": k - 1,
                "question": OUTCOME_DCE,
                "scale": {"min": 1, "max": 3, "nominal": True},
                "condition_var": f"cs_{k}",
            }
            for k in SETS
        ]
        recode: dict[int, int] = {1: 1, 2: 2, 3: 3}
        missing = [4]
    else:
        cond = {
            "source_var": "asked",
            "considered_and_rejected": {
                "block": "allocated for the choice experiment, which comes after 14a",
                **CONSIDERED,
            },
            "arms": [
                {
                    "raw": 1,
                    "condition_num": 0,
                    "factors": {},
                    "text": "\n\n".join(
                        [f"Please imagine this situation:\n{SYMPTOMS}", WTP_LEAD, WTP_LEAD2]
                    ),
                }
            ],
        }
        outcomes = [
            {
                "var": "wtp",
                "task_num": 0,
                "question": outcome_wtp(),
                "scale": {"min": 0, "max": WTP_MAX, "decimals": 2},
            }
        ]
        recode = {}
        missing = []
    return base | {
        "condition": cond,
        "outcomes": outcomes,
        "response_recode": recode,
        "missing_codes": missing,
        "persona_map": persona_map(),
    }


def dump(experiment: str) -> str:
    return yaml.dump(recipe(experiment), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    status = 0
    for e in EXPERIMENTS:
        text_ = dump(e)
        if args.check:
            same = RECIPE[e].exists() and RECIPE[e].read_text() == text_
            print(("matches " if same else "DIFFERS ") + RECIPE[e].name)
            status |= 0 if same else 1
        else:
            RECIPE[e].write_text(text_)
            print(f"wrote {RECIPE[e].relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
