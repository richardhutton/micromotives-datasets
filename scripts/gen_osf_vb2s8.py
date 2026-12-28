#!/usr/bin/env python3
"""Write recipes/osf_vb2s8_t1.yaml and osf_vb2s8_t2.yaml: told that 33% of British people are cutting down on meat, a
number either rising every year or the same each year; interest in eating less meat, attitude
and intention straight away, guesses at how many are cutting down, and a week later the same
questions again and how often each food was eaten that week (UK adults, Prolific, July 2022).

    uv run python -I scripts/gen_osf_vb2s8.py --prep    # check the files, write the coded CSVs
    uv run python -I scripts/gen_osf_vb2s8.py           # write the two recipes
    uv run python -I scripts/gen_osf_vb2s8.py --check   # exit 1 if a recipe differs

Aldoh A, Sparks P & Harris PR, "Shifting norms, static behaviour: effects of dynamic norms on
meat consumption", Registered Report, Royal Society Open Science (2024). School of Psychology,
University of Sussex. OSF vb2s8 (materials, Stage 1 protocol, Stage 2 manuscript); data and
analysis code on GitHub, aaldoh/norms_rr.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_vb2s8/, gitignored; fetched 28 Dec 2026; sha256 asserted in --prep)
  01_survey_T1.pdf, 02_survey_T2.pdf  OSF vb2s8 Materials/: the Qualtrics print previews of the
        two FIELDED surveys (printed 1 June 2022); the sha256 OSF records matches. t1.txt and
        t2.txt are their `pdftotext -layout` text, which --prep rewrites and every quoted
        string below is asserted against (whitespace and typography folded).
  rr_stage2.pdf       OSF Registered Report/stage2/rr_stage2.pdf, the Stage 2 manuscript
        ("Communicating Dynamic Norm Information"): Tables 3-7, the answer key.
  stage1_IPA.docx     OSF Registered Report/stage1/Aldoh_etal_IPA.docx, the in-principle-
        accepted Stage 1 protocol: the preregistered exclusions.
  github/data/01_merged.csv   aaldoh/norms_rr data/01_merged.csv (commit e474e59): the two
        Qualtrics exports merged on the authors' pseudonym (their anonymisation.R replaced
        every Prolific ID with a random 10-character string), labels as text. 1,530 rows.
  github/data/no_outliers.rds the authors' final analysed sample (main_analysis.R, `no_out`),
        1,294 people; read with Rscript in --prep for its ids only.
  github/data/codebook.xlsx, github/r_docs/main_analysis.R, github/outputs/*.csv.

LICENCE. OSF vb2s8 is CC BY 4.0 (node licence, OSF API, read 28 Dec 2026), which covers the
materials and manuscripts there. The GitHub repository aaldoh/norms_rr states no licence
(GitHub API `license: null`); a missing licence does not block a build (rich, 9 Nov 2026).
The published article's supplement on Figshare is CC BY 4.0.

THE DESIGN (Stage 2 manuscript, Design and Procedure; the T1 print preview)
British residents on Prolific (the consent: "you have to be a British national/resident"),
July 2022. T1: consent and an information sheet saying the study has two parts a week apart,
nationality, a 15-food frequency table about a typical week (asked BEFORE the message), then
the "Conditions" page, then the outcomes and the demographics. Five arms, randomised
(`condition`, with `format` and `norm_info` beside it): dy_text, st_text, dy_graph, st_graph,
none. T2, a week later (Prolific message): the four attitude items again, the food table about
the past week, and two yes/no items with a free-text item between them.

THE CONDITIONS PAGE, as the T1 print preview shows it (pp. 5-7): "Please read the following
carefully."; "This survey is about meat consumption. We are defining meat as any animal flesh
(pork, chicken, beef, fish, etc.)."; then four message items: the dynamic sentence and list
followed by a rising line graph, the static sentence and list followed by a flat line graph,
then the dynamic and the static sentence and list alone. The graph arms are the two items with
a picture; the text arms are the last two. The print preview shows no display logic, so which
items an arm saw is read from the layout: the two opening sentences are taken to be shown to
every arm (the page timer `norm_time` is recorded for every person, the control included,
median 3.9 s for the control against 13-14 s for the text arms), and each arm saw its own
message item. The pilot study's printed survey (OSF gq6s3) has the same two sentences as an
"Introduction" block of their own shown to everyone, before the message blocks. This is the
build's riskiest reading and is recorded in notes.

BUILT: the two text arms only.
  dy_text: "In 2020, 33% of British people - a number increasing every year over the previous
    5 years - successfully engaged in one or more of the following behaviours:" and the list.
  st_text: "In 2020, 33% of British people - essentially the same number as in each of the
    previous 5 years - successfully engaged in one or more of the following behaviours:" and
    the same list.
  The list: Eating small portions of meat / Opting out of eating meat several days of the week
  / Adopting a vegan/vegetarian diet / Taking part in Veganuary-style events (one "- " line
  each; the screen shows bullets). The manuscript's quotation of the texts ("More and more
  people in the UK are changing.", "a figure increasing", "roughly the same figure", "to eat
  less meat") is NOT what the fielded survey shows; the print preview is followed.
  shared_context: the two opening sentences, joined to the arm text by the renderer's space.

WAVES, AS TWO RECIPES. The two surveys ask different outcomes (7 at T1, 21 at T2), so each is
its own recipe, osf_vb2s8_t1 and osf_vb2s8_t2, the same people linked by pid; one recipe would
leave its T1 arms measured on a third of its T2 arms' outcomes, which QC rule 10 flags. Each
has the two arms, condition_num 0 dynamic and 1 static (raw `arm` 1 and 2 in both coded files),
and each row's condition is everything that person had been shown up to then (CONVENTIONS,
"Repeated measures within one block"; the osf_6bjsn pattern):
  t1   the message.
  t2   the message; OURS "You were then asked some questions about eating less meat and some
       questions about yourself."; OURS "Before you began, you had been told:" + the
       information sheet's own sentence, quoted, "In a week's time, you will be invited to
       participate in a 2 minute survey on your eating behaviours." + OURS "In that survey:".
The week is stated only in the instrument's own words, which every respondent read; the
deposit's dates put T2 6.6 to 8.1 days after the end of T1 for the people built (asserted in
--prep). Nothing says "first" or "second" survey or "Part 2" (QC 15). Earlier questions are
narrated as asked, never as answered. The T1 food table, asked before the message, is not
narrated: rows begin at the message.

WHO (the Stage 1 protocol's preregistered exclusions, in its order, as main_analysis.R runs
them; each count asserted against the Stage 2 manuscript, Participants):
  1,530 export rows; people who started more than once dropped whole (10 people, 22 rows) ->
  1,508; no answer to the diet item (did not finish T1) -> 1,489 (19); vegan or vegetarian ->
  1,459 (30); under 5 s on the message page, the control exempt -> 1,402 (57); multivariate
  outliers on interest, attitude, intention and the mean of the three estimates (robust
  Mahalanobis, MCD) -> 1,294 (108). The MCD step is random in R and is not re-run here: the
  final sample is the authors' own `no_out` (no_outliers.rds, written by main_analysis.R with
  set.seed(1234)), and --prep asserts it is a subset of the first four steps' 1,402 and that
  each of its people's arm and T1 answers equal 01_merged.csv's. (The protocol says chi-square
  at p = .001; the script cuts at qchisq(.99). The script's sample is the published one.)
  Built: the final sample's dy_text (260) and st_text (259) people, 519 (Table 4's n). Of
  them 459 answered at T2 and 455 finished it (the four sliders come first).
  The manuscript also excludes FFQ answers above 3 MADs, for its FFQ analyses only; that is
  not a sample exclusion and the answers are kept.

OUTCOMES (word-for-word from the print previews; slider ranges from the manuscript, Measures,
and the data: whole numbers 0-100). task_num in t1 / t2:
  0 / 0 interest  "How interested are you in eating less meat?" 0 Not at all interested, 50
                  Somewhat interested, 100 Extremely interested (the three labels printed
                  across the slider, left, centre, right).
  1 / 1 attitude  '"My attitude towards eating less meat is..."' 0 Extremely unfavourable, 50
                  Neither unfavourable nor favourable, 100 Extremely favourable.
  2 / 2 intention '"I intend to eat less meat"' 0 Strongly disagree, 50 Neither disagree nor
                  agree, 100 Strongly agree (the manuscript's "within the next week" is not on
                  the screen).
  3 / 3 change    "Do you intend to increase or to decrease your meat consumption over the next
                  week (7 days)?" (T1); T2 reads "over the week (7 days)?". 0 Greatly
                  decrease, 50 Maintain current level, 100 Greatly Increase (sic, capital I).
                  The slider printed seven labels; the scale carries the ends and the centre,
                  and OURS lists all seven under the question, word-for-word in screen order:
                  "(The slider's labels, from left to right: Greatly decrease, Decrease,
                  Somewhat decrease, Maintain current level, Somewhat increase, Increase,
                  Greatly Increase.)" (added after the response-coding reviewer found the four
                  middle labels missing, 28 Dec 2026).
  4-6 / - estimates "What percentage of British people do you think are eating less meat THIS
                  year?" / "... will be eating less meat NEXT year?" / "... will be eating less
                  meat SIX years from now?", each with the slider's own label "Percentage of
                  people (%)" on the next line. 0-100, no end labels printed.
  - / 4-18 food   T2's table, one outcome per food row (CONVENTIONS, "One stem, several
                  labelled answer fields"): the page's sentence "The image below shows the
                  approximate size of a single serving for different categories of food." +
                  OURS "(The image is not shown here.)", the stem "Thinking about your diet over
                  the past week, please select the responses that best describe how often you
                  ate a serving of each of the following types of food.", OURS 'Report only the
                  answer for "<row label>".', and the eleven column labels numbered 1-11 in
                  screen order (Never ... 4 or more times per day; OURS: the numbers). All 15
                  rows, the non-meat foods included: each is an answer given a week after the
                  message.
  - / 19 reduced  "Do you think you reduced your meat consumption over the past week?" (1) Yes
                  (2) No.
  - / 20 trying   "Were you actively trying to reduce your meat consumption over the past
                  week?" (1) Yes (2) No.

NOT BUILT (each in considered_and_rejected): the graph arms (a picture; the image list), the
control (outside this build, below), the manipulation check (a recall check, CONVENTIONS), the
T1 food table (asked before the message, so it has no condition; not persona either, being the
same measure as the T2 outcome), "Why do you think so?" (free text), diet (constant after the
exclusions), UK residence (constant).

PERSONA (T1; none names the manipulation)
  - age <- age, typed, in years.
  - gender <- gender: Male, Female, Other.
  - left_right_self_placement <- politics_1, "Which best describes your political position?",
    a 1-7 slider with every point labelled on screen: 1 Very left wing, 2 Left wing, 3
    Somewhat left wing, 4 Centre, 5 Somewhat right wing, 6 Right wing, 7 Very right wing (the
    protocol: "1 = very left wing, 7 = very right wing"). Rendered as the label. Asked after
    the outcomes; kept on the osf_yu4cg ruling (a standing disposition the condition does not
    name).
  - nationality <- nationality, the first "What is your nationality?" (British, Irish, ...).
  - national_identity <- country, the second "What is your nationality?" (English, Welsh,
    Scottish, Northern Irish), shown only to those who answered British (asserted: blank for
    every other answer).

JEV. scripts/recipe_prep.py reads .sav/.dta and this deposit is a text-labelled CSV, so its
four questions are answered from the files: the assignment is `condition` (with `format` and
`norm_info`, asserted consistent); the persona is the five fields above; there are no
non-answer codes (forced response; a blank means not asked or not reached); the texts hold no
directives.

REFERENCE (tests/test_gen_osf_vb2s8.py). From the BUILT rows: Table 4's n and T1 means for the
two text arms (attitude, interest, intention, to 2 decimals) and the post hoc text-only simple
effects in the Results (b = -4.69, -5.29, -7.88). From the deposit with the exclusions above:
Table 3's n (1,294 at T1, 1,098 at T2, 1,092 for the FFQ meat change) and complete-case means
of every T1 and T2 item it reports. And every built answer and arm equal to the deposit's.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_vb2s8"
RAW = REPO / "data" / "raw" / STUDY_ID
MERGED = RAW / "github" / "data" / "01_merged.csv"
FINAL_RDS = RAW / "github" / "data" / "no_outliers.rds"
FINAL_IDS = RAW / "authors_final_sample.csv"
# One recipe per wave: the two waves ask different outcomes (7 and 21), so one recipe would
# leave its T1 arms measured on a third of its T2 arms' outcomes (QC rule 10).
WAVES = {1: "t1", 2: "t2"}
DATA_FILES = {w: f"{STUDY_ID}_{name}.csv" for w, name in WAVES.items()}
RECIPES = {w: REPO / "recipes" / f"{STUDY_ID}_{name}.yaml" for w, name in WAVES.items()}

SHA256 = {
    "01_survey_T1.pdf": "9acf40bf34dce9de0ea08e5cf5b56f7f95e454cdda9e93ca23883d5b91c751cb",
    "02_survey_T2.pdf": "98c91d2e388b6c5b68008533def4bd5d3d06a7c9ba730f4504c45e3b763f50a2",
    "rr_stage2.pdf": "953c0adbe8ded18297aa9921060b345839014c7267d819e650bc0d178b37afb4",
    "stage1_IPA.docx": "d260c0813b8307119a5dd5368c73c36bcaaee0cd1abce46affa6c7a4bea05147",
    "github/data/01_merged.csv": "c317ea1293d8b4f4a2f7b7c5ab8b6411972c245372125ec36f117f479f138597",
    "github/data/no_outliers.rds": "e26bfc5c277bddf93862497440557b69c2414c0a0aea762093210486ecc563fe",
}

LICENCE = (
    "CC BY 4.0 for OSF vb2s8 (materials, Stage 1 protocol, Stage 2 manuscript; node licence, "
    "OSF API, read 28 Dec 2026). The data's GitHub repository aaldoh/norms_rr states no "
    "licence (GitHub API license: null); a missing licence does not block a build (rich, 9 Nov "
    "2026)."
)
PAPER = (
    'Aldoh A, Sparks P & Harris PR, "Shifting norms, static behaviour: effects of dynamic '
    'norms on meat consumption", Registered Report, Royal Society Open Science (2024). '
    "University of Sussex. OSF vb2s8; data and code: GitHub aaldoh/norms_rr."
)

# --- the texts (T1 and T2 print previews) ----------------------------------------------------
READ_CAREFULLY = "Please read the following carefully."
DEFINITION = (
    "This survey is about meat consumption. We are defining meat as any animal flesh (pork, "
    "chicken, beef, fish, etc.)."
)
SHARED = f"{READ_CAREFULLY}\n\n{DEFINITION}"
BEHAVIOURS = [
    "Eating small portions of meat",
    "Opting out of eating meat several days of the week",
    "Adopting a vegan/vegetarian diet",
    "Taking part in Veganuary-style events",
]
DYNAMIC = (
    "In 2020, 33% of British people - a number increasing every year over the previous 5 years "
    "- successfully engaged in one or more of the following behaviours:"
)
STATIC = (
    "In 2020, 33% of British people - essentially the same number as in each of the previous 5 "
    "years - successfully engaged in one or more of the following behaviours:"
)
# The information sheet (T1 p. 1), read by everyone before consenting.
WEEK_SENTENCE = (
    "In a week's time, you will be invited to participate in a 2 minute survey on your eating "
    "behaviours."
)
# OURS, all of it listed here and in notes.
ASKED_T1 = (
    "You were then asked some questions about eating less meat and some questions about yourself."
)
TOLD_LEAD = "Before you began, you had been told:"
FOLLOW_UP = "In that survey:"
IMAGE_NOT_SHOWN = "(The image is not shown here.)"


def message(sentence: str) -> str:
    return sentence + "\n" + "\n".join(f"- {b}" for b in BEHAVIOURS)


def week_later(sentence: str) -> str:
    return f'{message(sentence)}\n\n{ASKED_T1}\n\n{TOLD_LEAD} "{WEEK_SENTENCE}" {FOLLOW_UP}'


# wave -> raw arm code -> (condition_num, norm, text)
ARMS: dict[int, dict[int, tuple[int, str, str]]] = {
    1: {1: (0, "dynamic", message(DYNAMIC)), 2: (1, "static", message(STATIC))},
    2: {1: (0, "dynamic", week_later(DYNAMIC)), 2: (1, "static", week_later(STATIC))},
}
CONDITION_CODE = {"dy_text": 1, "st_text": 2}

# --- outcomes --------------------------------------------------------------------------------
CHANGE_T1 = (
    "Do you intend to increase or to decrease your meat consumption over the next week (7 days)?"
)
CHANGE_T2 = "Do you intend to increase or to decrease your meat consumption over the week (7 days)?"
CHANGE_LABELS = [
    "Greatly decrease",
    "Decrease",
    "Somewhat decrease",
    "Maintain current level",
    "Somewhat increase",
    "Increase",
    "Greatly Increase",
]
# OURS: the slider's seven printed labels, listed under the question.
CHANGE_LEGEND = f"(The slider's labels, from left to right: {', '.join(CHANGE_LABELS)}.)"
PCT_LABEL = "Percentage of people (%)"
SERVING = "The image below shows the approximate size of a single serving for different categories of food."
FFQ_STEM_T2 = (
    "Thinking about your diet over the past week, please select the responses that best "
    "describe how often you ate a serving of each of the following types of food."
)
FFQ_OPTIONS = [
    "Never",
    "Once (during those 7 days)",
    "Twice",
    "Three times",
    "Four times",
    "Five times",
    "Six times",
    "Seven times",
    "2 times per day",
    "3 times per day",
    "4 or more times per day",
]
FOODS = [
    "Dairy (cheese, milk, yogurt, etc.)",
    "Chicken (fried chicken, in soup, grilled chicken, etc.)",
    "Turkey (turkey dinner, turkey sandwich, in soup, etc.)",
    "Fish and seafood (tuna, shrimp, crab, etc.)",
    "Pork (ham, pork chops, ribs, etc.)",
    "Beef (steak, meatballs, in tacos, etc.)",
    "Other meat (duck, lamb, venison, etc.)",
    "Eggs (omelet, in salad, in baked goods, etc.)",
    "Fruit (apples, bananas, oranges, etc.)",
    "Vegetables (carrots, mushrooms, potatoes, etc.)",
    "Nuts (almonds, cashews, walnuts, peanuts, etc.)",
    "Beans (soy, chickpeas, chili, etc.)",
    "Veggie meats (tofu, veggie dogs, veggie burgers, tempeh, etc.)",
    "Grains (breads, pasta, rice, etc.)",
    "Dairy alternatives (vegan cheese, non-dairy milk, etc.)",
]
YES_NO = ["Yes", "No"]
REDUCED_Q = "Do you think you reduced your meat consumption over the past week?"
TRYING_Q = "Were you actively trying to reduce your meat consumption over the past week?"


def numbered(options: list[str]) -> str:
    return "\n".join(f"({i}) {o}" for i, o in enumerate(options, start=1))


def ffq_question(food: str) -> str:
    return (
        f"{SERVING} {IMAGE_NOT_SHOWN}\n\n{FFQ_STEM_T2}\n"
        f'Report only the answer for "{food}".\n{numbered(FFQ_OPTIONS)}'
    )


SLIDER = (0, 100)
# (var, question, (min_label, mid_label, max_label) or None, waves); waves 1 = T1, 2 = T2.
OUTCOMES: list[tuple[str, str, tuple[str, ...] | None, set[int]]] = [
    ("interest", "How interested are you in eating less meat?",
     ("Not at all interested", "Somewhat interested", "Extremely interested"), {1, 2}),
    ("attitude", '"My attitude towards eating less meat is..."',
     ("Extremely unfavourable", "Neither unfavourable nor favourable", "Extremely favourable"),
     {1, 2}),
    ("intention", '"I intend to eat less meat"',
     ("Strongly disagree", "Neither disagree nor agree", "Strongly agree"), {1, 2}),
    ("change", CHANGE_T1, ("Greatly decrease", "Maintain current level", "Greatly Increase"),
     {1, 2}),
    ("pct_now", "What percentage of British people do you think are eating less meat THIS "
     f"year?\n{PCT_LABEL}", None, {1}),
    ("pct_next", "What percentage of British people do you think will be eating less meat NEXT "
     f"year?\n{PCT_LABEL}", None, {1}),
    ("pct_six", "What percentage of British people do you think will be eating less meat SIX "
     f"years from now?\n{PCT_LABEL}", None, {1}),
]  # fmt: skip

# source columns in 01_merged.csv, by wave
T1_COLS = {
    "interest": "interest_T1_1",
    "attitude": "attitude_T1_1",
    "intention": "intentionuni_T1_1",
    "change": "intentionbi_T1_1",
    "pct_now": "cons_now_perc_1",
    "pct_next": "cons_next_perc_1",
    "pct_six": "cons_six_perc_1",
}
T2_COLS = {
    "interest": "interest_T2_1",
    "attitude": "attitude_T2_1",
    "intention": "intentionuni_T2_1",
    "change": "intentionbi_T2_1",
    **{f"ffq_{i}": f"FFQ_T2_{i}" for i in range(1, 16)},
    "reduced": "think_reduce",
    "trying": "active_reduce",
}

# --- persona ---------------------------------------------------------------------------------
LEFT_RIGHT = {
    1: "Very left wing",
    2: "Left wing",
    3: "Somewhat left wing",
    4: "Centre",
    5: "Somewhat right wing",
    6: "Right wing",
    7: "Very right wing",
}
PERSONA = ["age", "gender", "left_right_self_placement", "nationality", "national_identity"]

# The Stage 2 manuscript's exclusion counts (Participants), and the built arms' sizes (Table 4).
STEPS = {"export": 1530, "unique": 1508, "complete": 1489, "no_veg": 1459, "no_care": 1402}
FINAL_N = 1294
TEXT_N = {"dy_text": 260, "st_text": 259}


# --- the instrument --------------------------------------------------------------------------
def fold(text: str) -> str:
    """What two transcriptions can disagree on without disagreeing: spacing and typography."""
    text = (
        text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
        .replace("—", "-").replace("–", "-").replace("\xa0", " ")
    )  # fmt: skip
    return re.sub(r"\s+", " ", text).strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pdf_text(name: str) -> str:
    return fold((RAW / name).read_text())


def check_instrument() -> None:
    """Every quoted string appears in its print preview."""
    t1, t2 = pdf_text("t1.txt"), pdf_text("t2.txt")
    for s in [READ_CAREFULLY, DEFINITION, DYNAMIC, STATIC, WEEK_SENTENCE, *BEHAVIOURS, CHANGE_T1,
              PCT_LABEL]:  # fmt: skip
        assert fold(s) in t1, s
    # the dynamic and static items each appear twice (graph and text versions)
    assert t1.count(fold(DYNAMIC)) == 2 and t1.count(fold(STATIC)) == 2
    assert fold(READ_CAREFULLY + " " + DEFINITION + " " + DYNAMIC) in t1
    for var, q, labels, waves in OUTCOMES:
        for line in q.split("\n"):
            for wave in waves:
                text = t1 if wave == 1 else t2
                if var == "change" and wave == 2:
                    continue
                assert fold(line) in text, (var, wave, line)
        # slider labels are printed in columns, wrapped: check each word
        for lab in labels or ():
            for wave in waves:
                text = t1 if wave == 1 else t2
                assert all(w in text.split() for w in lab.split()), (var, wave, lab)
    assert fold(CHANGE_T2) in t2 and fold(CHANGE_T1) not in t2
    for text in (t1, t2):
        assert all(w in text.split() for lab in CHANGE_LABELS for w in lab.split())
    for s in [SERVING, FFQ_STEM_T2, REDUCED_Q, TRYING_Q]:
        assert fold(s) in t2, s
    # the column labels as printed, wrapped over several lines: check each word in order
    header = "Never Once (during those 7 days) Twice Three times Four times Five times Six times"
    assert all(w in t2.split() for w in header.split())
    for food in FOODS:
        assert fold(food) in t2, food
    for lab in LEFT_RIGHT.values():
        assert all(w in t1.split() for w in lab.split()), lab
    assert "Which best describes your political position?" in t1


# --- the data --------------------------------------------------------------------------------
def check_files() -> None:
    for name, want in SHA256.items():
        assert sha256(RAW / name) == want, name


def write_pdf_text() -> None:
    for pdf, txt in (("01_survey_T1.pdf", "t1.txt"), ("02_survey_T2.pdf", "t2.txt")):
        subprocess.run(["pdftotext", "-layout", str(RAW / pdf), str(RAW / txt)], check=True)


def write_final_ids() -> None:
    """The authors' final sample: ids and arm from no_outliers.rds (needs Rscript)."""
    expr = (
        f'x <- readRDS("{FINAL_RDS}"); '
        "write.csv(data.frame(PROLIFIC_ID = as.character(x$PROLIFIC_ID), "
        "condition = as.character(x$condition), interest_T1 = x$interest_T1, "
        "attitude_T1 = x$attitude_T1, intentionuni_T1 = x$intentionuni_T1), "
        f'"{FINAL_IDS}", row.names = FALSE)'
    )
    subprocess.run(["Rscript", "-e", expr], check=True, capture_output=True)


@cache
def merged() -> pd.DataFrame:
    return pd.read_csv(MERGED)


def exclusions(m: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """The preregistered steps, as main_analysis.R runs them (bar the MCD step)."""
    out = {"export": m}
    unique = m[~m["PROLIFIC_ID"].duplicated(keep=False)]
    out["unique"] = unique
    complete = unique[unique["veg"].notna()]
    out["complete"] = complete
    no_veg = complete[complete["veg"].ne("Yes")]
    out["no_veg"] = no_veg
    fast = no_veg["norm_time_Page Submit"].lt(5) & no_veg["condition"].ne("none")
    out["no_care"] = no_veg[~fast]
    return out


@cache
def final_sample() -> pd.DataFrame:
    """The final 1,294, as 01_merged.csv rows indexed by pseudonym, checked against the authors'."""
    m = merged()
    steps = exclusions(m)
    for name, n in STEPS.items():
        assert len(steps[name]) == n, (name, len(steps[name]))
    care = steps["no_care"].set_index("PROLIFIC_ID")
    authors = pd.read_csv(FINAL_IDS).set_index("PROLIFIC_ID")
    assert len(authors) == FINAL_N and authors.index.is_unique
    assert authors.index.isin(care.index).all()
    final = care.loc[authors.index]
    assert (final["condition"] == authors["condition"]).all()
    for ours, theirs in (("interest_T1_1", "interest_T1"), ("attitude_T1_1", "attitude_T1"),
                         ("intentionuni_T1_1", "intentionuni_T1")):  # fmt: skip
        assert (final[ours] == authors[theirs]).all(), ours
    # condition, format and norm_info agree everywhere
    fmt = {"dy_text": "text", "st_text": "text", "dy_graph": "visual", "st_graph": "visual"}
    for c, f in fmt.items():
        rows = m[m["condition"].eq(c)]
        assert rows["format"].eq(f).all()
        assert rows["norm_info"].eq("dynamic" if c.startswith("dy") else "static").all()
    return final


def whole(s: pd.Series, lo: int, hi: int) -> pd.Series:
    x = s.dropna()
    assert x.between(lo, hi).all() and (x % 1 == 0).all(), s.name
    return s.astype("Int64")


def prep() -> dict[int, pd.DataFrame]:
    final = final_sample()
    text = final[final["condition"].isin(list(CONDITION_CODE))]
    assert text["condition"].value_counts().to_dict() == TEXT_N
    # persona
    assert set(text["gender"]) <= {"Male", "Female", "Other"}
    assert text[["age", "gender", "politics_1", "nationality"]].notna().all().all()
    british = text["nationality"].eq("British")
    assert text.loc[british, "country"].notna().all()
    assert text.loc[~british, "country"].isna().all()
    assert set(text["veg"]) == {"No"} and set(text["resident"]) == {"Yes"}
    persona = pd.DataFrame(
        {
            "age": whole(text["age"], 18, 100),
            "gender": text["gender"],
            "left_right_self_placement": whole(text["politics_1"], 1, 7).map(LEFT_RIGHT),
            "nationality": text["nationality"],
            "national_identity": text["country"],
        },
        index=text.index,
    )
    out = {}
    for wave, cols in ((1, T1_COLS), (2, T2_COLS)):
        d = pd.DataFrame(index=text.index)
        d["pid"] = text.index
        d["arm"] = text["condition"].map(CONDITION_CODE)
        for var, col in cols.items():
            s = text[col]
            if var.startswith("ffq_"):
                assert set(s.dropna()) <= set(FFQ_OPTIONS), col
                s = s.map({o: i for i, o in enumerate(FFQ_OPTIONS, start=1)})
            elif var in ("reduced", "trying"):
                assert set(s.dropna()) == set(YES_NO), col
                s = s.map({o: i for i, o in enumerate(YES_NO, start=1)})
            else:
                s = whole(s, *SLIDER)
            d[var] = s.astype("Int64")
        if wave == 1:
            assert d[list(T1_COLS)].notna().all().all()  # forced response at T1
        else:
            answered = d[list(T2_COLS)].notna().any(axis=1)
            assert int(answered.sum()) == 459
            # T2 is answered in screen order: the four sliders by everyone who started,
            # the rest by the 455 who reached the food table.
            assert (
                d.loc[answered, ["interest", "attitude", "intention", "change"]].notna().all().all()
            )
            later = [c for c in T2_COLS if c not in ("interest", "attitude", "intention", "change")]
            assert d[later].notna().sum().eq(455).all()
            d = d[answered]
        out[wave] = d.join(persona).reset_index(drop=True)
    return out


def t2_gap_days() -> pd.Series:
    text = final_sample()
    text = text[text["condition"].isin(list(CONDITION_CODE)) & text["StartDate.y"].notna()]
    gap = pd.to_datetime(text["StartDate.y"]) - pd.to_datetime(text["EndDate.x"])
    return gap.dt.total_seconds() / 86400


# --- the recipe ------------------------------------------------------------------------------
def scale(labels: tuple[str, ...] | None, lo: int = 0, hi: int = 100) -> dict[str, Any]:
    s: dict[str, Any] = {"min": lo, "max": hi}
    if labels:
        s["min_label"], s["mid_label"], s["max_label"] = labels
    return s


def outcomes(wave: int) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for var, q, labels, waves in OUTCOMES:
        if wave in waves:
            if var == "change":
                q = f"{CHANGE_T2 if wave == 2 else CHANGE_T1}\n{CHANGE_LEGEND}"
            question = q
            out.append({"var": var, "question": question, "scale": scale(labels)})
    if wave == 2:
        for j, food in enumerate(FOODS, start=1):
            out.append(
                {
                    "var": f"ffq_{j}",
                    "question": ffq_question(food),
                    "scale": {
                        "min": 1,
                        "max": len(FFQ_OPTIONS),
                        "min_label": FFQ_OPTIONS[0],
                        "max_label": FFQ_OPTIONS[-1],
                    },
                }
            )
        for var, q in (("reduced", REDUCED_Q), ("trying", TRYING_Q)):
            out.append(
                {
                    "var": var,
                    "question": f"{q}\n{numbered(YES_NO)}",
                    "scale": {"min": 1, "max": 2, "min_label": "Yes", "max_label": "No"},
                }
            )
    return [{"var": o["var"], "task_num": i, **{k: o[k] for k in ("question", "scale")}}
            for i, o in enumerate(out)]  # fmt: skip


REJECTED_COMMON = {
    "condition dy_graph, st_graph (format visual)": "the same sentence and list followed by a "
    "line graph of the share limiting meat, 2016-2020, rising or flat (T1 print preview p. 6): "
    "a picture, so these arms belong on the image list, not in a text recipe",
    "condition none": "the no-message control (252 in the final sample) is outside this build, "
    "which is the dynamic-static text contrast; on the same reading of the Conditions page it "
    "saw the two opening sentences only",
}
REJECTED = {
    1: {
        **REJECTED_COMMON,
        "man_check": "'What has happened to meat consumption in the last 5 years?', the "
        "manipulation check: its answer is in the condition text (CONVENTIONS, attention and "
        "recall checks are not outcomes)",
        "FFQ_1 to FFQ_15": "the T1 food table, asked BEFORE the message, so it has no "
        "condition; not persona either, being the same measure as the T2 food outcomes",
        "veg": "the diet item; every person built answered No (vegans and vegetarians were "
        "excluded, as preregistered)",
        "resident": "'Are you a UK resident?'; every person built answered Yes",
    },
    2: {
        **REJECTED_COMMON,
        "why_think": "'Why do you think so?', free text",
    },
}

NOTES_COMMON = f"""\
{PAPER}

GENERATED by scripts/gen_osf_vb2s8.py, with its sibling recipe for the other survey; every
judgement is in its docstring.

University of Sussex, School of Psychology. British residents on Prolific, July 2022, two
surveys a week apart (T2 began 6.6 to 8.1 days after T1 ended for the people built). The same
people in both recipes, linked by pid (the authors' pseudonym).

THE EXPERIMENT. A 2 x 2 (norm: dynamic or static; format: text or text with a line graph) and
a no-message control. Built: the two TEXT arms (`condition` dy_text, st_text; `format` and
`norm_info` agree). Dynamic: "In 2020, 33% of British people - a number increasing every year
over the previous 5 years - successfully engaged in ..."; static: "... - essentially the same
number as in each of the previous 5 years - ...", each with the same list of four behaviours.
The fielded survey's words are used; the manuscript quotes different ones ("a figure
increasing", "More and more people in the UK are changing.").

WORDS. Transcribed from the Qualtrics print previews of both surveys (OSF vb2s8 Materials:
data/raw/osf_vb2s8/01_survey_T1.pdf and data/raw/osf_vb2s8/02_survey_T2.pdf).
shared_context is the Conditions page's two opening sentences, which the print preview places
above the message items. RISKIEST READING: the preview shows no display logic, so these two
sentences are taken to be shown to every arm (the page timer is recorded for everyone, the
control included; the pilot's printed survey, OSF gq6s3, has them as an Introduction block of
their own). The list's bullets are written "- ".

WHO. The Registered Report's preregistered exclusions, as the authors' script runs them:
repeat starters, incomplete T1, vegans and vegetarians, under 5 s on the message page,
multivariate outliers. The final sample is the authors' own (1,294; the outlier step is random
and taken from their saved sample, checked against the first four steps). Built: its 260
dynamic-text and 259 static-text people; 459 of them answered at T2, 455 finished it.

PERSONA. Age, gender, left-right position (every point labelled on screen: Very left wing ...
Very right wing), nationality, and for those answering British the UK nationality (English,
Welsh, Scottish, Northern Irish). All asked at T1.

Checked (tests/test_gen_osf_vb2s8.py): Table 4's text-arm n and T1 means and the text-only
simple effects from the built rows; Table 3's n and complete-case means from the deposit; every
built answer and arm equal to the deposit's."""

NOTES = {
    1: """\
T1, STRAIGHT AFTER THE MESSAGE. Outcomes: interest, attitude and intention to eat less meat and
intended change in meat eating over the next week, 0-100 sliders; then the three estimates of
the share of British people eating less meat this year, next year and six years from now,
0-100. OURS: under the change question, "(The slider's labels, from left to right: Greatly
decrease, Decrease, Somewhat decrease, Maintain current level, Somewhat increase, Increase,
Greatly Increase.)", the seven labels it printed, word-for-word; its scale carries the ends and
the centre.""",
    2: """\
T2, A WEEK LATER (the sibling recipe osf_vb2s8_t1 holds T1). The condition is the T1 message,
then OURS: "You were then asked some questions about eating less meat and some questions about
yourself.", "Before you began, you had been told:" before the T1 information sheet's own
sentence, quoted ("In a week's time, you will be invited to participate in a 2 minute survey
on your eating behaviours."), and "In that survey:". The week is stated only in the
instrument's words; no survey is numbered (QC 15). Earlier questions are narrated as asked.
Outcomes: the four sliders again (the change item reads "over the week (7 days)"); the food
table, one outcome per food (1 Never to 11 4 or more times per day), all 15 foods; two yes/no
items. OURS: under the change question, the same list of the slider's seven printed labels as
in osf_vb2s8_t1; in the food outcomes, "(The image is not shown here.)" after the page's sentence
about the serving-size picture, 'Report only the answer for "<food>".', and the numbers
(1)-(11) before the eleven column labels; and (1) (2) before Yes and No.""",
}

TITLES = {
    1: "Dynamic or static meat norm as text ('33% of British people - a number increasing every "
    "year' or 'essentially the same number'): interest, attitude and intention to eat less "
    "meat, and estimates of how many are (Prolific, UK, July 2022)",
    2: "Dynamic or static meat norm as text ('33% of British people - a number increasing every "
    "year' or 'essentially the same number'), asked a week later: interest, attitude and "
    "intention to eat less meat, and the foods eaten that week (Prolific, UK, July 2022)",
}


def recipe(wave: int) -> dict[str, Any]:
    arms = [
        {"raw": raw, "condition_num": num, "factors": {"norm": norm}, "text": text}
        for raw, (num, norm, text) in ARMS[wave].items()
    ]
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": WAVES[wave],
        "title": TITLES[wave],
        "data_file": DATA_FILES[wave],
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": f"{NOTES_COMMON}\n\n{NOTES[wave]}",
        "condition": {
            "source_var": "arm",
            "shared_context": SHARED,
            "factors": ["norm"],
            "considered_and_rejected": REJECTED[wave],
            "arms": arms,
        },
        "outcomes": outcomes(wave),
        "response_recode": {k: k for k in range(0, 101)},
        "missing_codes": [],
        "persona_map": {p: p for p in PERSONA},
    }


def render(wave: int) -> str:
    return yaml.safe_dump(recipe(wave), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        check_files()
        write_pdf_text()
        check_instrument()
        write_final_ids()
        gap = t2_gap_days()
        assert gap.min() > 6.5 and gap.max() < 8.5, (gap.min(), gap.max())
        for wave, d in prep().items():
            d.to_csv(RAW / DATA_FILES[wave], index=False)
            print(f"wrote {(RAW / DATA_FILES[wave]).relative_to(REPO)}")
        return 0
    status = 0
    for wave, path in RECIPES.items():
        text = render(wave)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
