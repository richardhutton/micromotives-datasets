#!/usr/bin/env python3
"""Write recipes/osf_p8ux4.yaml: which electricity supply option US adults choose when a
greener plan costs more, takes more effort or longer to set up, and whether the default they
start from (15% or 30% renewable) changes that.

    uv run python scripts/gen_osf_p8ux4.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_p8ux4.py           # write the recipe
    uv run python scripts/gen_osf_p8ux4.py --check   # exit 1 if the recipe differs

OSF p8ux4 (registration d634a), "Role of Greener Default Options on Consumer Preferences for
Renewable Energy Procurement", Casey Canfield's group, Missouri University of Science and
Technology; folder "Role of Greener Default DCE" (Study 2). Fielded on Prolific, 2-7 September
2022 (sys_StartTime). Every judgement is here, in code, so the recipe can be re-derived and
reviewed.

FILES (data/raw/osf_p8ux4/, gitignored; fetched from OSF on 28 Dec 2026)
  Study_2.pdf   the Sawtooth printout of the FIELDED survey, both versions in turn (pp. 3-35
        basic15, pp. 36-68 ccadefault, then the shared closing questions). THE AUTHORITY ON
        EVERY WORD BELOW. Read twice, by poppler: `pdftotext` for running text and the four
        text rows of each choice task, and `pdfimages -list` for the renewable-content bars,
        which are pictures (one image object per level, reused on every page).
  Study_2_basic15_Design.csv, Study_2_ccadefault_Design.csv   the Sawtooth CBC designs: 650
        versions x 15 tasks x 2 concepts, five attribute codes each.
  Study2_Data.csv   631 records, one per survey start; `assign` (the version quota),
        sys_CBCVersion_<v> (the design version that person was given), <v>_Fixed1 and
        <v>_Random1..15 (the answers), and the closing questions.
  LCAStudy2basic15.xlsx, LCAStudy2CCA30.xlsx, PredictedProbs.xlsx   the authors' Sawtooth
        latent class output and predicted probabilities (the answer key).
  NOT FETCHED: "Choice Framing PV study.zip" and "Sloan Study 3 Preregistration_Final.docx",
        a sibling study in another folder of the node (PV vs utility green electricity), not
        this design.

LICENCE. None stated: the OSF node p8ux4 has no licence (node_license empty; OSF API, read 28
Dec 2026). Built on that basis as other unlicensed OSF deposits here; nothing is redistributed.

THE DESIGN (asserted in check_instrument and check_deposit)
Consent; Prolific ID; the version quota `assign` (1 basic15, 2 ccadefault). Each version then
runs: a scenario page; four pages describing the four renewable-content options; a True/False
check; a rooftop-solar page; seven tutorial pages (pictures of a choice screen with text boxes
explaining the five factors); a "which is NOT a factor" check; the Survey Guide; a guided
first task; and 15 randomised choice tasks. Each task shows three columns: two options drawn
from the design and a Default Option that is the same on every task. Then everyone answers
the same closing questions.

  The two versions differ in the default, and in the words around it:
  - basic15: the default is the utility's 15% renewable supply ("Due to state-level
    requirements, 15% ..."); the options offer 30%, 60% or 100%; columns "Option A" and
    "Option B".
  - ccadefault: the default is 30% renewable ("This option provides renewable electricity
    above state-level requirements ..."); the options offer 15%, 60% or 100%; columns "Option
    1" and "Option 2"; the scenario page drops the two "(i.e., ...)" glosses.
  The catalogue flagged that the second version's default is a US "community choice
  aggregation". It is named so only in the authors' file and folder names (ccadefault,
  LCAStudy2CCA30). The respondents' pages never say "community choice", "aggregation" or
  "CCA" (asserted over the whole printout): they read that the default is "provided by the
  utility company in your area" and is 30% renewable. The only US institutions on any page are
  "state-level requirements" (both versions) and "policy scenarios at the federal and state
  level" (the Survey Guide, both versions). BOTH VERSIONS ARE BUILT: the randomised default is
  the experiment, the institutional wording is shared by both, and "state-level" requirements
  read as an ordinary regulatory floor to someone outside the US. The population is recorded
  as US.

  THE GUIDED TASK IS NOT BUILT. The Survey Guide prints the first task and says "If you're
  reading this please select option A in the next page" (option 1 in ccadefault); <v>_Fixed1
  is that answer, 275/301 and 273/304 chose it. It is an instructed answer, not a choice, and
  the authors' estimation excludes it too ("Excluded tasks: basic15_Fixed1" in both LCA
  workbooks' Settings Summary). The 15 Random tasks are built.

  A SCRIPT ERROR IN ccadefault, KEPT (ledger 156). Its tutorial pp. 43-49 print the PV
  Installation page twice (pp. 45 and 46 are one image object, 471) and never the Annual
  Electricity Cost page that basic15 shows on p. 13; every ccadefault respondent met the same
  sequence. The rows render what they read: the PV paragraph twice and no cost paragraph.
  The tooltips behind the (i) icons were never printed and are not rendered.

DESIGN CODES TO PRINTED LEVELS. check_instrument reads all 15 printed tasks of each version
(pp. 21-35, 54-68: the text layer for four rows, the image object ids for the bar) and
asserts they are, cell for cell, the design file's version 1 under this mapping, with the
default column constant:
  Utility (renewable content): basic15 1 30%, 2 60%, 3 100%; ccadefault 1 15%, 2 60%, 3 100%.
     Coded here on one scale, rc 1 "15% / 85%", 2 "30% / 70%", 3 "60% / 40%", 4 "100%".
  PV 1 "Yes", 2 "No". Cost 1 "No Change", 2 "20% Increase", 3 "40% Increase", 4 "60%
  Increase". Engagement 1 "Low", 2 "Medium", 3 "High". Duration 1 "3 days", 2 "10 days",
  3 "30 days", 4 "60 days".
Concept 1 is the left column (Option A / Option 1), concept 2 the middle. Answers are 1 left,
2 middle, 3 Default Option (Sawtooth's "None" position, which the LCA output calls NONE).
<v>_RandomK is design task K: the authors' aggregate logit, refitted from the built rows on
that reading, reproduces their log-likelihood (below), which a misaligned task would not.

WHAT EACH ROW SAYS (the condition), per version, word-for-word except where marked OURS:
  1. The scenario page, without its lead "Thank you. Next, we'd like you to read the following
     scenario. Please take your time because we'll ask you some questions about what you
     read." (survey mechanics, and a promise of questions the row does not contain) and its
     close "In the next four pages, we will provide more detail on these options." (sequence
     signposting).
  2. The four option pages, each its two paragraphs. Each page also carries a picture of a
     bar (e.g. "15%" over "85%", "UTILITY SUPPLY", "YOUR HOME"); its figures repeat the
     paragraph above it and are not rendered.
  3. The rooftop-solar page.
  4. The tutorial text boxes in printed order: the opening box without "Click next to learn
     more about each factor." (navigation), its five factors as "- " bullets (OURS: the
     dashes; printed as round bullets), then one paragraph per factor box. Not rendered: the
     True/False and "NOT a factor" checks (attention checks), and the box "During the survey,
     hover your mouse over these icons ..." (interface mechanics).
  5. The Survey Guide's second and third sentences and second paragraph. DROPPED: "In the
     following pages you will see 16 sets of choices each consisting of 3 electricity supply
     options." (a count of tasks, the osf_yu4cg ruling) and the guided-example paragraph
     (about the practice task, not this one). "occurence" is the printout's spelling.
  6. The task's table: a header "| Option A | Option B | Default Option" and one line per
     factor, "<factor> | <A> | <B> | <Default>", factor names as the task screen prints them.
     OURS: the " | " separators and line layout. The bar is rendered as its printed figures,
     renewable share first, as "30% / 70%" (OURS: the " / "); a 100% bar prints one figure
     and is rendered "100%". Not rendered: the icons beside each level (houses, a laptop and
     envelope, a mailbox and phone, a meeting) and the slider positions, which restate the
     printed label beside them, and the "Select" buttons.
  "(N of 16)" is dropped (a position). Earlier tasks are not narrated: every task is its own
  draw from the design.

ARMS. A sparse template, as osf_yu4cg: the version (whose level carries the whole introduction
and, as parts, the two column names and the default's bar) and the five factors of each of the
two drawn options, eleven dimensions; `cells_drawn` lists the tables actually shown, since the
product is 2 x 384^2 = 294,912 cells. condition_num is the cell's odometer index. One
ccadefault person's design version shows the identical table in two tasks: the first showing
is kept and the second dropped as a repeated prompt (CONVENTIONS, "A prompt shown twice by
chance"), counted in the recipe.

OUTCOME. One per task (task_num K-1, condition_vars the K-th task's codes): "If these were your
only options, which would you choose?" (word-for-word, on every task screen), with OUR
enumeration '1 means "Option A"; 2 means "Option B"; 3 means "Default Option".' (Option 1 and
Option 2 in ccadefault), nominal 1-3. Because the column names differ by version, the option
labels differ between rows of one task: declared in data/catalog/option_sets_vary.json.

WHO IS BUILT. Every record given a design version: 301 basic15 and 304 ccadefault, 605 people,
all of whom answered all 15 tasks (9,075 answers, 9,074 rows after the repeat). Five of them stopped before the closing
questions and have no persona. 26 records never reached the tasks. Ten Prolific IDs occur
twice; in every case only one of the two records reached the tasks (asserted), so no one is
built twice. The participant id is sys_RespNum; Prolific IDs are never written out. Nobody is
excluded for the attention checks: none gates anything, and the authors keep the failures
(their ccadefault LCA has 304 respondents, 4,560 tasks). Their basic15 LCA filtered to
completed records ("CompleteFieldOnly": 300 people, 4,500 tasks); the one basic15 record
that answered every task but did not finish is built here, a real person's 15 choices.

PERSONA. All asked after the tasks (the only order there was); kept as demographics or standing
facts no electricity choice could move.
  - gender <- gender: Man, Woman, Non-binary or gender diverse; "I prefer not to disclose"
    blank.
  - education <- edu, the six printed labels; "Prefer not to answer" blank. NEW crosswalk
    scheme us_osf_p8ux4 (merges only): Less than High School -> Less than high school; High
    School / GED -> High school; Some College and Associate's degree -> Some college to
    associate; Bachelor's and Graduate or Professional -> Bachelors to postgraduate.
  - income <- income ("annual household income before taxes"), the seven printed bands;
    "Prefer not to answer" blank. NEW scheme us_osf_p8ux4: "$100,000 to $149,999" and "$200,000
    or more" map as existing schemes already map them (to "$100,000 to $149,999" and "$175,000
    or more"); the other five have no existing band that holds them and become canonical as
    printed ("Less than $25,000" as "Under $25,000", the crosswalk's "Under" form).
  - ideology <- ideology: Very Liberal .. Very Conservative as printed; "Don't Know or Not
    Political" and "Something else (describe)" blank (a non-answer, and a free-text answer
    the deposit does not hold in a usable form).
  - party_id <- politics: Republican, Democrat, Independent, "Another party" (the printed
    "Another party (please specify)" without its instruction), "None of these"; "Prefer not
    to answer" blank.
  - region <- state_NewVar, the state's US Census Bureau region (Northeast, Midwest, South,
    West; DC South): a merge of the state, in the crosswalk's existing us_amerispeak labels.
    The state itself is kept under extra as `state`, its full name as the survey's drop-down
    lists it.
  - housing_type <- hometype: Single Family House, Townhouse, Apartment, Other.
  - extra: year_of_birth <- Age_year ("What year were you born?") as typed; homeowner <- home
    ("Are you currently a homeowner?"), Yes / No, "I don't know" blank; race <- race_1..8
    ("How would you describe yourself? Please check all that apply."), the ticked labels in
    printed order joined by ", " ("Other, please specify" as "Other"), "Prefer not to answer"
    alone blank. Race stays under extra, not `ethnicity`: the shared crosswalk already maps
    the bare labels "Black" and "Other" to the UK ONS groups, so a US respondent written there
    would come out "Black, Black British, Caribbean or African".
  LEFT OUT: bill (the monthly electricity bill, typed with "Type 0 if you're not sure": 113
    zeros that mix unsure with zero, and entries such as "50000" and "-10"); pvaware,
    greenaware, otherEEA_*, otherLCT_* (awareness of solar and green tariffs, past efficiency
    work, owning a heat pump or EV: in the outcome's own domain, asked after the tasks);
    attimp_r* and Envt_r* (attribute importance and environmental attitudes, outcome-domain
    attitudes asked after the tasks); the race_7 and ideology/politics free text.

NOT BUILT. <v>_Fixed1 (the guided task), ac1-ac4 (attention checks), and the closing attitude
and awareness questions above (no manipulation, outcome-domain, after the tasks).

JEV. scripts/recipe_prep.py cannot read this deposit (a CSV with no value labels; the labels
are in the printout). Its four questions are answered from the files: the assignment is
`assign` and each person's design version; the persona is the demographics above; the
non-answers are the "Prefer not to ..." and "Don't know" codes; the condition carries no
questionnaire directives.

ANSWER KEY (tests/test_gen_osf_p8ux4.py, from the BUILT rows): the authors' aggregate
(one-group) logit in each LCA workbook: Utility linear in renewable percentage, PV and
Engagement effects-coded, Cost and Duration linear, and NONE. Refitted from the built rows,
with the default as the no-attributes alternative, it reproduces the ccadefault workbook's
log-likelihood -3329.054934 (to Sawtooth's 0.001 convergence limit) and raw utilities (to
2e-6) on the same 304 people, counting the repeated table's second showing as the workbook
does, and the basic15 workbook's -3907.364258 on its 300 completed records. This also fixes
the reading of the codes: linear values in tens (renewable percentage, cost percentage, days)
and RandomK = design task K.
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
STUDY_ID = "osf_p8ux4"
RAW = REPO / "data" / "raw" / STUDY_ID
PDF = RAW / "Study_2.pdf"
DEPOSIT = RAW / "Study2_Data.csv"
DESIGN = {v: RAW / f"Study_2_{v}_Design.csv" for v in ("basic15", "ccadefault")}
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

VERSIONS = ("basic15", "ccadefault")  # version code 1, 2 (= `assign`)
TASKS = range(1, 16)
SIDES = ("A", "B")
N_RECORDS = 631
N_BUILT = {"basic15": 301, "ccadefault": 304}

# --- the printed levels ---------------------------------------------------------------------
FACTORS = ("rc", "pv", "cost", "eng", "dur")
FACTOR_NAMES = {
    "rc": "Renewable Content",
    "pv": "PV Installation",
    "cost": "Annual Electricity Cost",
    "eng": "Engagement Level",
    "dur": "Procurement Duration",
}
LEVELS: dict[str, dict[int, str]] = {
    "rc": {1: "15% / 85%", 2: "30% / 70%", 3: "60% / 40%", 4: "100%"},
    "pv": {1: "Yes", 2: "No"},
    "cost": {1: "No Change", 2: "20% Increase", 3: "40% Increase", 4: "60% Increase"},
    "eng": {1: "Low", 2: "Medium", 3: "High"},
    "dur": {1: "3 days", 2: "10 days", 3: "30 days", 4: "60 days"},
}
LEVEL_NAMES = {"rc": {1: "15%", 2: "30%", 3: "60%", 4: "100%"}}
# The design file's Utility code -> rc code, per version.
RC_OF_UTILITY = {"basic15": {1: 2, 2: 3, 3: 4}, "ccadefault": {1: 1, 2: 3, 3: 4}}
DESIGN_COLS = {
    "rc": "Att 1 - Utility",
    "pv": "Att 2 - PV",
    "cost": "Att 3 - Cost",
    "eng": "Att 4 - Engagement",
    "dur": "Att 5 - Duration",
}
# The renewable-content bar is a picture; each level is one image object, reused on every page.
BAR_OBJECT = {230: 4, 246: 3, 223: 2, 227: 1}  # object id -> rc code
DEFAULT_RC = {"basic15": 1, "ccadefault": 2}
DEFAULT_COLUMN = {"pv": "No", "cost": "No Change", "eng": "Low", "dur": "3 days"}
COLUMNS = {"basic15": ("Option A", "Option B"), "ccadefault": ("Option 1", "Option 2")}
TASK_PAGES = {"basic15": range(21, 36), "ccadefault": range(54, 69)}
GUIDED_PAGE = {"basic15": 20, "ccadefault": 53}

# --- the words (the printout, word for word; asserted in check_instrument) ------------------
SCENARIO_LEAD = (
    "Thank you. Next, we’d like you to read the following scenario. Please take your time "
    "because we’ll ask you some questions about what you read."
)
SCENARIO_CLOSE = "In the next four pages, we will provide more detail on these options."
SCENARIO = {
    "basic15": (
        "Imagine you have moved to a new home and need to set up your electricity. There is a "
        "default or status quo option to get electricity from the local utility. However, "
        "there are several additional options available to you, which vary by renewable "
        "content (i.e., the percentage of electricity sourced from wind and solar), cost, and "
        "effort required (i.e., the level of engagement with the provider and the total time "
        "needed for procurement)."
    ),
    "ccadefault": (
        "Imagine you have moved to a new home and need to set up your electricity. There is a "
        "default or status quo option to get electricity from the local utility. However, "
        "there are several additional options available to you, which vary by renewable "
        "content, cost, and effort required."
    ),
}
_FIRST = "The first option is the default or status quo option provided by the utility company in your area."
_R15 = (
    "Due to state-level requirements, 15% of this electricity is from renewable sources like "
    "wind and solar. The remaining 85% is from fossil fuels."
)
_R30 = (
    "This option provides renewable electricity above state-level requirements. As a result, "
    "30% of this electricity is from renewable sources like wind and solar. The remaining 70% "
    "is from fossil fuels."
)
_R60 = (
    "In this option, 60% of this electricity is from renewable sources like wind and solar. "
    "The remaining 40% is from fossil fuels."
)
_LAST = (
    "Finally, you can choose an option which has the highest possible renewable content.",
    "In this option, 100% of this electricity is from renewable sources like wind and solar. "
    "As a result, 0% is from fossil fuels.",
)
OPTION_PAGES: dict[str, list[tuple[str, str]]] = {
    "basic15": [
        (_FIRST, _R15),
        (
            "Second, you can buy electricity with higher renewable content compared to the default option.",
            _R30,
        ),
        (
            "Third, you can also choose to buy electricity with higher renewable content than the previous option.",
            _R60,
        ),
        _LAST,
    ],
    "ccadefault": [
        (_FIRST, _R30),
        (
            "Second, you can buy electricity with less renewable content compared to the default option.",
            _R15,
        ),
        (
            "Third, you can choose to buy electricity with higher renewable content compared to the default option.",
            _R60,
        ),
        _LAST,
    ],
}
OPTION_PAGE_NUMS = {"basic15": (4, 5, 6, 7), "ccadefault": (37, 38, 39, 40)}
SOLAR = (
    "In addition, you receive an advertisement in the mail about installing rooftop solar.",
    "As a result, you are also considering installing solar on the roof of your home.",
)
SOLAR_PAGE = {"basic15": 9, "ccadefault": 42}

# The tutorial boxes are pictures: transcribed by reading the rendered pages (pp. 10-16 and
# 43-49), the only words here not checked against the text layer. Their image object ids are.
TUTORIAL_INTRO = (
    "In this survey, we’d like you to choose among 3 electricity supply options. Out of these, "
    "please select the best option for your household."
)
TUTORIAL_FACTORS_LEAD = "Each option will be described in terms of 5 factors:"
TUTORIAL_FACTORS = {
    "basic15": [
        "Renewable Content",
        "PV Installation",
        "Annual Electricity Costs",
        "Engagement Level",
        "Procurement Duration",
    ],
    "ccadefault": [
        "Renewable Content",
        "PV installation",
        "Annual Electricity Costs",
        "Engagement Level",
        "Procurement Duration",
    ],
}
TUTORIAL_NAVIGATION = "Click next to learn more about each factor."
BOX = {
    "rc": "Renewable Content – Shows the renewable content in the electricity from the utility.",
    "pv": (
        "PV Installation – This factor is labelled ‘Yes’ if solar panels will be installed on "
        "your rooftop and ‘No’ otherwise."
    ),
    "cost": (
        "Annual Electricity Cost – This accounts for both costs, such as green premium rate and "
        "upfront investment for solar panels, as well as benefits, such as tax rebates and "
        "net-metering. These benefits and costs are annualized over 10 years. Your annual cost "
        "may either not change at all or may increase by up to 60%."
    ),
    "eng": (
        "Engagement Level – This describes the amount of effort needed to set up the "
        "electricity supply option. This may range from filling out an online form to making "
        "phone calls to in-person meetings."
    ),
    "dur": (
        "Procurement Duration – This describes the amount of time it may take to complete the "
        "administrative and technical processes involved in getting your desired electricity "
        "option. The duration may vary from 3 days to 60 days depending on the option."
    ),
}
# The tutorial pages in printed order: (page, image object, the box it shows or None).
TUTORIAL = {
    "basic15": [
        (10, 148, "intro"),
        (11, 155, "rc"),
        (12, 162, "pv"),
        (13, 169, "cost"),
        (14, 176, "eng"),
        (15, 183, "dur"),
        (16, 190, None),  # "During the survey, hover your mouse over these icons ..."
    ],
    "ccadefault": [
        (43, 457, "intro"),
        (44, 464, "rc"),
        (45, 471, "pv"),
        (46, 471, "pv"),  # the script error: the PV page again, no cost page
        (47, 484, "eng"),
        (48, 183, "dur"),  # the very image basic15 shows on p. 15
        (49, 497, None),
    ],
}
GUIDE_COUNT = (
    "In the following pages you will see 16 sets of choices each consisting of 3 electricity "
    "supply options."
)
GUIDE = (
    "These are hypothetical choices representing several possible policy scenarios at the "
    "federal and state level.",
    "Your task is to choose the option that you feel is most suitable for your household. "
    "Please choose your option based on your preference alone without considering the "
    "likelihood of the choice's occurence.",
)
GUIDE_PAGE = {"basic15": 18, "ccadefault": 51}
QUESTION = "If these were your only options, which would you choose?"


def outcome_question(a: str, b: str) -> str:
    return f'{QUESTION} 1 means "{a}"; 2 means "{b}"; 3 means "Default Option".'


# --- persona --------------------------------------------------------------------------------
GENDER = {1: "Man", 2: "Woman", 3: "Non-binary or gender diverse"}  # 4 prefer not
EDUCATION = {
    1: "Less than High School",
    2: "High School / GED",
    3: "Some College (1-4 years, no degree)",
    4: "Associate's degree (including occupational or academic degrees)",
    5: "Bachelor's degree (BA, BS, AB, etc.)",
    6: "Graduate or Professional degree (MA, MS, MD, JD, PhD, etc.)",
}  # 7 prefer not
INCOME = {
    1: "Less than $25,000",
    2: "$25,000 to $49,999",
    3: "$50,000 to $74,999",
    4: "$75,000 to $99,999",
    5: "$100,000 to $149,999",
    6: "$150,000 to $199,999",
    7: "$200,000 or more",
}  # 8 prefer not
IDEOLOGY = {
    1: "Very Liberal",
    2: "Liberal",
    3: "Moderate or Middle of the Road",
    4: "Conservative",
    5: "Very Conservative",
}  # 6 don't know / not political, 7 something else
PARTY = {1: "Republican", 2: "Democrat", 3: "Independent", 4: "Another party", 5: "None of these"}
HOMEOWNER = {1: "Yes", 2: "No"}  # 3 I don't know
HOUSING_TYPE = {1: "Single Family House", 2: "Townhouse", 3: "Apartment", 4: "Other"}
RACE = [
    "White",
    "Black",
    "American Indian or Alaska Native",
    "Asian-American or Asian",
    "Hispanic",
    "Native Hawaiian or Other Pacific Islander",
    "Other",
]  # race_1..race_7; race_8 "Prefer not to answer"
# Printed label, where the persona label trims an instruction from it.
PRINTED = {"Another party": "Another party (please specify)", "Other": "Other, please specify"}
STATES = {
    "AL": ("Alabama", "South"), "AK": ("Alaska", "West"), "AZ": ("Arizona", "West"),
    "AR": ("Arkansas", "South"), "CA": ("California", "West"), "CO": ("Colorado", "West"),
    "CT": ("Connecticut", "Northeast"), "DE": ("Delaware", "South"),
    "DC": ("District of Columbia", "South"), "FL": ("Florida", "South"),
    "GA": ("Georgia", "South"), "HI": ("Hawaii", "West"), "ID": ("Idaho", "West"),
    "IL": ("Illinois", "Midwest"), "IN": ("Indiana", "Midwest"), "IA": ("Iowa", "Midwest"),
    "KS": ("Kansas", "Midwest"), "KY": ("Kentucky", "South"), "LA": ("Louisiana", "South"),
    "ME": ("Maine", "Northeast"), "MD": ("Maryland", "South"),
    "MA": ("Massachusetts", "Northeast"), "MI": ("Michigan", "Midwest"),
    "MN": ("Minnesota", "Midwest"), "MS": ("Mississippi", "South"),
    "MO": ("Missouri", "Midwest"), "MT": ("Montana", "West"), "NE": ("Nebraska", "Midwest"),
    "NV": ("Nevada", "West"), "NH": ("New Hampshire", "Northeast"),
    "NJ": ("New Jersey", "Northeast"), "NM": ("New Mexico", "West"),
    "NY": ("New York", "Northeast"), "NC": ("North Carolina", "South"),
    "ND": ("North Dakota", "Midwest"), "OH": ("Ohio", "Midwest"),
    "OK": ("Oklahoma", "South"), "OR": ("Oregon", "West"),
    "PA": ("Pennsylvania", "Northeast"), "RI": ("Rhode Island", "Northeast"),
    "SC": ("South Carolina", "South"), "SD": ("South Dakota", "Midwest"),
    "TN": ("Tennessee", "South"), "TX": ("Texas", "South"), "UT": ("Utah", "West"),
    "VT": ("Vermont", "Northeast"), "VA": ("Virginia", "South"),
    "WA": ("Washington", "West"), "WV": ("West Virginia", "South"),
    "WI": ("Wisconsin", "Midwest"), "WY": ("Wyoming", "West"),
}  # fmt: skip
PERSONA_FIELDS = [
    "gender",
    "education",
    "income",
    "ideology",
    "party_id",
    "region",
    "housing_type",
    "state",
    "year_of_birth",
    "homeowner",
    "race",
]


# --- reading the printout -------------------------------------------------------------------
def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def body(page: int) -> str:
    """A page's text without the navigation every page carries (Back, Next, progress bar)."""
    words = norm(page_text(page)).split(" ")
    while words and words[-1] in {"Back", "Next", "0%", "100%", ""}:
        words.pop()
    return " ".join(words)


@cache
def page_text(page: int, layout: bool = False) -> str:
    args = ["pdftotext", "-f", str(page), "-l", str(page)]
    args += ["-layout"] if layout else []
    return subprocess.run([*args, str(PDF), "-"], check=True, capture_output=True, text=True).stdout


@cache
def page_images() -> dict[int, list[tuple[int, int, int]]]:
    """page -> [(object id, width, height)] in the printout's drawing order."""
    out = subprocess.run(
        ["pdfimages", "-list", str(PDF)], check=True, capture_output=True, text=True
    ).stdout
    pages: dict[int, list[tuple[int, int, int]]] = {}
    for line in out.splitlines()[2:]:
        f = line.split()
        if f[2] == "image":
            pages.setdefault(int(f[0]), []).append((int(f[10]), int(f[3]), int(f[4])))
    return pages


def n_pages() -> int:
    out = subprocess.run(["pdfinfo", str(PDF)], check=True, capture_output=True, text=True)
    m = re.search(r"Pages:\s+(\d+)", out.stdout)
    assert m
    return int(m.group(1))


def printed_task(page: int) -> tuple[str, str, list[dict[str, Any]]]:
    """(question, column names, [three columns of {factor: printed level}]) for one task page."""
    lines = [ln for ln in page_text(page, layout=True).splitlines() if ln.strip()]
    cells = [re.split(r"\s{2,}", ln.strip()) for ln in lines]
    header = next(c for c in cells if len(c) == 3 and c[2] == "Default Option")
    cols: list[dict[str, Any]] = [{}, {}, {}]
    for c in cells:
        if len(c) != 3:
            continue
        for key, levels in LEVELS.items():
            if key != "rc" and all(x in levels.values() for x in c):
                for i in range(3):
                    assert key not in cols[i], (page, key)
                    cols[i][key] = c[i]
    bars = [BAR_OBJECT[o] for o, w, h in page_images()[page] if w > 800 and h < 400]
    assert len(bars) == 3, (page, bars)
    for i in range(3):
        cols[i]["rc"] = LEVELS["rc"][bars[i]]
    return norm(lines[0]), f"{header[0]} | {header[1]}", cols


def design(version: str) -> pd.DataFrame:
    return pd.read_csv(DESIGN[version])


def design_level(version: str, key: str, code: int) -> str:
    if key == "rc":
        return LEVELS["rc"][RC_OF_UTILITY[version][code]]
    return LEVELS[key][code]


def check_instrument() -> None:
    """Every word the rows carry, and every design fact the docstring states, from the PDF."""
    everything = norm(" ".join(page_text(p) for p in range(1, n_pages() + 1))).lower()
    for word in ("community choice", "aggregat", "cca"):
        assert word not in everything, word
    for v in VERSIONS:
        scen = body(OPTION_PAGE_NUMS[v][0] - 1)
        assert scen == norm(f"{SCENARIO_LEAD} {SCENARIO[v]} {SCENARIO_CLOSE}"), v
        for page, (p1, p2) in zip(OPTION_PAGE_NUMS[v], OPTION_PAGES[v], strict=True):
            assert body(page) == norm(f"{p1} {p2}"), (v, page)
        assert body(SOLAR_PAGE[v]) == norm(f"{SOLAR[0]} {SOLAR[1]}"), v
        guide = body(GUIDE_PAGE[v])
        assert guide.startswith(norm(f"Survey Guide {GUIDE_COUNT} {GUIDE[0]} {GUIDE[1]} ")), v
        # The tutorial: one picture per page, in this order (the boxes are read by eye).
        for page, obj, _ in TUTORIAL[v]:
            assert [o for o, _, _ in page_images()[page]] == [obj], (v, page)
            assert body(page) == "", (v, page)
        # The guided task is the Survey Guide's example, and is not in the design.
        q, header, cols = printed_task(GUIDED_PAGE[v])
        assert q == QUESTION and header == " | ".join(COLUMNS[v])
        assert cols[0] == {
            "rc": "100%",
            "pv": "Yes",
            "cost": "No Change",
            "eng": "Low",
            "dur": "3 days",
        }
        # The 15 printed tasks are design version 1, concept 1 left; the default never moves.
        d = design(v)
        v1 = d[d["Version"] == 1].set_index(["Task", "Concept"])
        for task, page in enumerate(TASK_PAGES[v], 1):
            assert f"({task + 1} of 16)" in page_text(page)
            q, header, cols = printed_task(page)
            assert q == QUESTION and header == " | ".join(COLUMNS[v]), (v, page)
            for concept in (1, 2):
                want = {
                    k: design_level(v, k, int(v1.loc[(task, concept), DESIGN_COLS[k]]))
                    for k in FACTORS
                }
                assert cols[concept - 1] == want, (v, page, concept)
            assert cols[2] == {"rc": LEVELS["rc"][DEFAULT_RC[v]], **DEFAULT_COLUMN}, (v, page)
    # The closing questions' labels (shared by both versions).
    closing = norm(" ".join(page_text(p) for p in (71, 72, 73, 74)))
    labels = [
        *GENDER.values(),
        *EDUCATION.values(),
        *INCOME.values(),
        *IDEOLOGY.values(),
        *[PRINTED.get(x, x) for x in PARTY.values()],
        *HOUSING_TYPE.values(),
        *[PRINTED.get(x, x) for x in RACE],
        "Are you currently a homeowner?",
        "What year were you born?",
        "Which state do you currently live in?",
        "What is your annual household income before taxes?",
    ]
    for label in labels:
        assert label in closing, label


# --- reading the deposit --------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, encoding="utf-8-sig", low_memory=False)


def tasks_of(df: pd.DataFrame, v: str) -> list[str]:
    return [f"{v}_Random{t}" for t in TASKS]


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_RECORDS and df["sys_RespNum"].is_unique
    for v in VERSIONS:
        d = design(v)
        assert len(d) == 650 * 15 * 2 and set(d["Task"]) == set(TASKS)
        has = df[f"sys_CBCVersion_{v}"].notna()
        assert has.sum() == N_BUILT[v]
        assert (df.loc[has, "assign"] == VERSIONS.index(v) + 1).all()
        assert df.loc[has, f"sys_CBCVersion_{v}"].is_unique
        answers = df.loc[has, tasks_of(df, v)]
        assert answers.notna().all().all() and set(answers.stack()) == {1, 2, 3}
        assert df.loc[~has, [f"{v}_Fixed1", *tasks_of(df, v)]].isna().all().all()
    both = df["sys_CBCVersion_basic15"].notna() & df["sys_CBCVersion_ccadefault"].notna()
    assert not both.any()
    built = df["sys_CBCVersion_basic15"].notna() | df["sys_CBCVersion_ccadefault"].notna()
    assert built.sum() == sum(N_BUILT.values())
    # A Prolific ID that occurs twice reached the tasks at most once.
    assert (df[built]["PROLIFICPID"].value_counts() == 1).all()
    for col, labels, blank in (
        ("gender", GENDER, {4}),
        ("edu", EDUCATION, {7}),
        ("income", INCOME, {8}),
        ("ideology", IDEOLOGY, {6, 7}),
        ("politics", PARTY, {6}),
        ("home", HOMEOWNER, {3}),
        ("hometype", HOUSING_TYPE, {}),
    ):
        assert set(df.loc[built, col].dropna()) <= set(labels) | set(blank), col
    assert set(df.loc[built, "state_NewVar"].dropna()) <= set(STATES)


def persona(rec: dict[str, Any]) -> dict[str, str | None]:
    def lab(col: str, labels: dict[int, str]) -> str | None:
        x = rec[col]
        return None if pd.isna(x) else labels.get(int(x))

    state = rec["state_NewVar"]
    races = [RACE[i - 1] for i in range(1, 8) if rec[f"race_{i}"] == 1]
    yob = rec["Age_year"]
    return {
        "gender": lab("gender", GENDER),
        "education": lab("edu", EDUCATION),
        "income": lab("income", INCOME),
        "ideology": lab("ideology", IDEOLOGY),
        "party_id": lab("politics", PARTY),
        "region": None if pd.isna(state) else STATES[state][1],
        "housing_type": lab("hometype", HOUSING_TYPE),
        "state": None if pd.isna(state) else STATES[state][0],
        "year_of_birth": None if pd.isna(yob) else str(int(yob)),
        "homeowner": lab("home", HOMEOWNER),
        "race": ", ".join(races) or None,
    }


def attr_var(key: str, side: str, t: int) -> str:
    return f"{key}_{side}_t{t}"


def condition_vars(t: int) -> list[str]:
    return ["version", *[attr_var(k, s, t) for s in SIDES for k in FACTORS]]


def prep() -> pd.DataFrame:
    """One row per person given a design version: version, each task's ten codes and answer,
    and persona."""
    check_instrument()
    df = deposit()
    check_deposit(df)
    out = []
    for v in VERSIONS:
        d = design(v).set_index(["Version", "Task", "Concept"])
        for rec in df[df[f"sys_CBCVersion_{v}"].notna()].to_dict("records"):
            w: dict[str, Any] = {"resp": int(rec["sys_RespNum"]), "version": VERSIONS.index(v) + 1}
            dv = int(rec[f"sys_CBCVersion_{v}"])
            for t in TASKS:
                for concept, side in ((1, "A"), (2, "B")):
                    row = d.loc[(dv, t, concept)]
                    for k in FACTORS:
                        c = int(row[DESIGN_COLS[k]])
                        w[attr_var(k, side, t)] = RC_OF_UTILITY[v][c] if k == "rc" else c
                w[f"choice_t{t}"] = int(rec[f"{v}_Random{t}"])
            w |= persona(rec)
            out.append(w)
    cols = ["resp", "version"]
    for t in TASKS:
        cols += [*condition_vars(t)[1:], f"choice_t{t}"]
    cols += PERSONA_FIELDS
    res = pd.DataFrame(out)[cols].sort_values("resp").reset_index(drop=True)
    assert len(res) == sum(N_BUILT.values())
    return res


# --- rendering ------------------------------------------------------------------------------
def introduction(v: str) -> str:
    parts = [SCENARIO[v]]
    parts += [f"{a}\n\n{b}" for a, b in OPTION_PAGES[v]]
    parts.append(f"{SOLAR[0]}\n\n{SOLAR[1]}")
    for _, _, box in TUTORIAL[v]:
        if box == "intro":
            bullets = "\n".join(f"- {f}" for f in TUTORIAL_FACTORS[v])
            parts.append(f"{TUTORIAL_INTRO}\n\n{TUTORIAL_FACTORS_LEAD}\n{bullets}")
        elif box is not None:
            parts.append(BOX[box])
    parts.append(f"{GUIDE[0]}\n\n{GUIDE[1]}")
    return "\n\n".join(parts)


def table(v: str, codes: dict[str, dict[str, int]]) -> str:
    a, b = COLUMNS[v]
    default = {"rc": LEVELS["rc"][DEFAULT_RC[v]], **DEFAULT_COLUMN}
    lines = [f"| {a} | {b} | Default Option"]
    for k in FACTORS:
        lines.append(
            f"{FACTOR_NAMES[k]} | {LEVELS[k][codes['A'][k]]} | {LEVELS[k][codes['B'][k]]} | "
            f"{default[k]}"
        )
    return "\n".join(lines)


def render(v: str, codes: dict[str, dict[str, int]]) -> str:
    return f"{introduction(v)}\n\n{table(v, codes)}"


DIM_NAMES = ["version", *[f"{k}_{s}" for s in SIDES for k in FACTORS]]  # condition_vars order


def template_text() -> str:
    lines = ["| {version.a} | {version.b} | Default Option"]
    for k in FACTORS:
        default = "{version.default_rc}" if k == "rc" else DEFAULT_COLUMN[k]
        lines.append(f"{FACTOR_NAMES[k]} | {{{k}_A}} | {{{k}_B}} | {default}")
    return "{version}\n\n" + "\n".join(lines)


def dimensions() -> dict[str, dict[str, Any]]:
    dims: dict[str, dict[str, Any]] = {
        "version": {
            "var": "version",
            "levels": {
                i: {
                    "level": f"default_{LEVEL_NAMES['rc'][DEFAULT_RC[v]].rstrip('%')}_percent",
                    "text": introduction(v),
                    "parts": {
                        "a": COLUMNS[v][0],
                        "b": COLUMNS[v][1],
                        "default_rc": LEVELS["rc"][DEFAULT_RC[v]],
                    },
                }
                for i, v in enumerate(VERSIONS, 1)
            },
        }
    }
    for s in SIDES:
        for k in FACTORS:
            dims[f"{k}_{s}"] = {
                "var": attr_var(k, s, 1),
                "levels": {
                    c: {"level": LEVEL_NAMES.get(k, LEVELS[k])[c], "text": t}
                    for c, t in LEVELS[k].items()
                },
            }
    return dims


def _codes(vals: tuple[int, ...]) -> tuple[str, dict[str, dict[str, int]]]:
    v = VERSIONS[vals[0] - 1]
    n = len(FACTORS)
    return v, {
        s: dict(zip(FACTORS, vals[1 + i * n : 1 + (i + 1) * n], strict=True))
        for i, s in enumerate(SIDES)
    }


def build(wide: pd.DataFrame) -> tuple[list[tuple[int, ...]], int]:
    """The tables actually shown (cells in DIM_NAMES order), and the number of later repeats
    of an identical table within one person. Each cell is checked to render, through the
    template, exactly what `render` writes for it."""
    drawn: set[tuple[int, ...]] = set()
    per_resp: dict[int, list[tuple[int, ...]]] = {}
    for t in TASKS:
        for rec in wide[["resp", *condition_vars(t)]].itertuples(index=False):
            vals = tuple(int(x) for x in rec[1:])
            per_resp.setdefault(int(rec[0]), []).append(vals)
            drawn.add(vals)
    tpl, dims = template_text(), dimensions()
    for vals in drawn:
        v, codes = _codes(vals)
        filled = tpl
        ver = dims["version"]["levels"][vals[0]]
        for part, frag in ver["parts"].items():
            filled = filled.replace(f"{{version.{part}}}", frag)
        for name, c in zip(DIM_NAMES, vals, strict=True):
            filled = filled.replace(f"{{{name}}}", dims[name]["levels"][c]["text"])
        assert filled == render(v, codes), vals
    repeats = sum(len(x) - len(set(x)) for x in per_resp.values())
    return sorted(drawn), repeats


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_t{t}",
            "task_num": t - 1,
            "question": outcome_question(*COLUMNS["basic15"]),
            "scale": {"min": 1, "max": 3, "nominal": True},
            **({"condition_vars": condition_vars(t)} if t > 1 else {}),
        }
        for t in TASKS
    ]


TITLE = (
    "Greener electricity defaults: US adults choose between two electricity supply options and "
    "a default (15% or 30% renewable, randomised) varying renewable content, rooftop solar, "
    "annual cost (no change to +60%), effort and set-up time (Prolific, 2022)"
)
LICENCE = (
    "None stated: the OSF node p8ux4 has no licence (node_license empty; OSF API, read 28 Dec "
    "2026). Nothing is redistributed."
)


def notes(repeats: int) -> str:
    return f"""\
OSF p8ux4 (registration d634a), "Role of Greener Default Options on Consumer Preferences for
Renewable Energy Procurement", Canfield group, Missouri University of Science and Technology,
Study 2 (folder "Role of Greener Default DCE").

GENERATED by scripts/gen_osf_p8ux4.py; every judgement is in its docstring.

US adults on Prolific, 2-7 September 2022. A quota assigned each person to one of two versions
of a Sawtooth choice experiment: the default electricity supply is 15% renewable (basic15,
columns Option A / Option B) or 30% renewable (ccadefault, columns Option 1 / Option 2). After
a scenario, four pages describing the renewable-content options, a rooftop-solar page and a
tutorial on the five factors, each person met a guided practice task (not built: it says which
option to select) and 15 tasks, each two options drawn from the version's design plus the same
Default Option. 605 people, all 15 tasks each; one repeated table dropped, 9,074 rows.

WORDING. The Sawtooth printout of the fielded survey (Study_2.pdf), per version: the scenario,
the four option pages, the rooftop-solar page, the tutorial's text boxes (pictures, transcribed
from the page), the Survey Guide's instructions, then the task as a table. DROPPED: survey
mechanics and counts ("Please take your time ...", "In the next four pages ...", "Click next
...", the hover note, "16 sets of choices", "(N of 16)"), the guided-example paragraph, and the
attention checks. OURS: the table's " | " separators and layout, and the " / " between the
renewable bar's two printed figures (renewable share first). Icons and slider positions, which
restate the printed labels, are not rendered. ccadefault's tutorial shows the PV Installation
box twice and never the Annual Electricity Cost box (a script error every ccadefault respondent
met alike, kept as shown: ledger 156); the arms are therefore not a clean contrast on that
paragraph.

US WORDING. No page names a community choice aggregator (the version's file name only). Both
versions say the 15% floor is "Due to state-level requirements" and call the tasks "policy
scenarios at the federal and state level"; both are built.

OUTCOME. One per task: "{QUESTION}", nominal 1-3 with OUR enumeration of the version's column
names and "Default Option". Option labels differ by version (option_sets_vary.json).
{repeats} later showing(s) of a table a person had already answered dropped as repeated prompts.

PERSONA (all asked after the tasks): gender, education, household income, ideology, party,
Census region from state, housing type; under extra: state, year of birth, homeowner, race
(ticked labels; not `ethnicity`, whose crosswalk reads bare "Black" and "Other" as UK groups).
Not persona: monthly bill (typed, 0 = unsure), solar and green-tariff awareness, efficiency
work, owned technologies, attribute importance and environmental attitudes.

Reproduced from the built rows: the authors' aggregate logit (Sawtooth LCA, one group) for each
version, log-likelihood and raw utilities."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    cells, repeats = build(pd.read_csv(RAW / DATA_FILE))
    out: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "resp",
        "notes": notes(repeats),
    }
    if repeats:
        out["repeated_prompts"] = {
            "keep": "first",
            "dropped": repeats,
            "reason": "a design version can show one person the identical table twice",
        }
    out |= {
        "condition": {
            "considered_and_rejected": {
                "assign": "the version quota; the condition reads `version`, which equals it",
                "Fixed1": "the guided task (instructed answer), not built",
                "ac1_ac4": "attention checks, not outcomes",
                "attimp_Envt": "attribute importance and environmental attitudes, asked after",
            },
            "template": {
                "sparse": True,
                "text": template_text(),
                "dimensions": dimensions(),
                "cells_drawn": [_Flow(c) for c in cells],
                "outcome_questions": {
                    t - 1: outcome_question("{version.a}", "{version.b}") for t in TASKS
                },
            },
        },
        "outcomes": outcomes(),
        "response_recode": {1: 1, 2: 2, 3: 3},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }
    return out


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump() -> str:
    return yaml.dump(recipe(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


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
    text = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
