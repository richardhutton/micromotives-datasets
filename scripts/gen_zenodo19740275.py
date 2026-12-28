#!/usr/bin/env python3
"""Write recipes/zenodo19740275.yaml: how many real-effort transcription jobs UK adults on
Prolific choose to do today, tomorrow and the day after at 1p to 9p a job, and how many they
predict they will choose, over three consecutive days.

    uv run python scripts/gen_zenodo19740275.py --prep    # read the deposit, write the coded CSV
    uv run python scripts/gen_zenodo19740275.py           # write the recipe (and the coded CSV)
    uv run python scripts/gen_zenodo19740275.py --check   # exit 1 if either differs

Zenodo record 19740275 (CC BY 4.0), replication package for Cerrone, Chakraborty, Kim and
Lades, "Estimating Present Bias and Sophistication over Effort and Money" (accepted
manuscript in the package, Manuscript/manuscript_accepted.tex). Every judgement is here, in
code, so the recipe can be re-derived and reviewed.

FILES (data/raw/zenodo19740275/, gitignored; rp.zip unpacked to x/Replication_package/)
  raw_data/raw_day{1,2,3}_qualtrics_export.xlsx   the three Qualtrics exports. Header row 1 is
        the variable name, row 2 the item's full question text, with each piped date written
        as a Qualtrics pipe, e.g. "[OtherDate-DM-+1%20day]". THE AUTHORITY on every slider's
        words and on the "Choosing Transcription Tasks and Jobs" page (Q599_2).
  raw_data/raw_prolific_export.csv   Prolific's record of ONE cohort (the 9 May 2022 session,
        64 submissions): age, country of residence and so on.
  experimental_materials/instructions/day{1,2,3}_instructions.pdf   a typed transcription of
        the three surveys, made for the package. The authority on the descriptive pages the
        export does not carry (payment details, the decision rule, the day 2 and 3 welcome
        pages, the prediction pages). Checked against the export wherever both hold a text:
        every slider stem agrees word for word, including the export's own slips ("9 pence per
        task" on one day-2 slider; the conversion table's "1+2+3+4+5+6+7+9+10+11", missing the
        8, for 11 to 13 jobs). Its defects: the dates are hard-coded and wrong ("Monday, July
        21st" is printed as the first day, the second day AND the third day's date; the study
        ran in 2021-22), it ends the conversion-table lead with ":" where the export has ".",
        and it shortens the example and practice tasks ("removed for brevity": random symbol
        strings only, no decision wording).
  data_preparation/data_cleaned_noQnA.csv   the authors' wide file, 159 ids (the answer key).
  data_preparation/data_MATLAB_h.csv, analysis/step3_stata/*   the authors' long file, sample
        selection and Stata log (the answer key's regression).

THE DESIGN. No randomised arms: everyone makes the same 45 slider decisions over three
consecutive days (asserted: each person's day-2 and day-3 records start exactly one and two
calendar days after day 1). Each slider asks how many "jobs" (3 to 13) to do at one wage
(1, 3, 5, 7 or 9 pence per job); J jobs mean J(J+1)/2 transcription tasks. Nine screens of five
sliders, in this order:
  day 1: jobs for the day after tomorrow (j13), for tomorrow (j12), for today (j11); then the
         work for one randomly drawn decision for today; then predictions of the choices they
         will make tomorrow for tomorrow (pj22) and for the day after (pj23); demographics.
  day 2: jobs for tomorrow (j23), for today (j22); the work; a prediction of tomorrow's choice
         for tomorrow (pj33).
  day 3: jobs for today (j33); the work; feedback questions.
The names are the authors' (J_{t tau}: decided on day t, for day tau; pj = a prediction). All
payments are made on day 3, which the instructions say, so a day-3 decision pays the same day
and earlier decisions pay later: the paper's money-delay variation.

WHO IS BUILT: the authors' 159 ids (data_cleaned_noQnA.csv). README: their file is the day-3
export filtered to finished, non-preview records (160), less the first, "dropped manually
because of incomplete answers"; ids follow row order. That is reproduced exactly (asserted),
which links each id to a Prolific ID and through it to that person's day-1 and day-2 records.
Where a Prolific ID has several records on one day (three people on day 1, three on day 2),
the finished record is used, as the study did: it is the one whose values were carried
forward. Three of the abandoned attempts had reached the decision sliders (one on day 1, two on
day 2), so those people met those screens twice; counted, kept. The two Nov 2021 soft-launch
people the authors keep are kept. People who dropped out after day 1 or 2 are not built; their
answers are real but the authors' sample and the answer key are the 159, and the deposit's
duplicate and preview records outside it would need rulings of their own. Prolific IDs never
leave data/raw: the coded CSV carries the authors' id only.

THE RESPONSE: THE QUALTRICS SLIDER, NOT THE AUTHORS' COPY. The deposit holds every decision
twice: the slider's own answer column in that day's export (e11_1.., p22_1.., e22_1..,
Q570_1..), and a copy written by the survey's JavaScript into embedded data (j11_1..,
pj22_1..), carried to later days and used by the authors. Of the 7,155 built answers the copy
is missing for 388 (the "Qualtrics bug" the paper mentions; the authors filled 37 of them with the
slider's value) and disagrees with the slider on 493, in 78 of the 159 people (asserted in the
tests); most often the slider stands at 13 and the copy at 3, or they are one step apart, the
pattern of a script that missed the last movement of the handle (the screen asked people to
"click the slider again if the numbers are not shown properly"). Wherever slider and copy agree,
the authors' file agrees too (6,240 of 6,240 cells). The copy decided the work and the pay
(day 1: JobsDay1 equals the copy's value for the drawn decision in 150 of 150, the slider's in
141), but the slider is what the respondent set and what the instrument recorded as the answer,
so it is the response here (project rule: build from the primary instrument; a reconstruction
is an answer key). Every built answer is a whole number from 3 to 13; all 159 people answered
all 45 sliders.

WHAT EACH ROW SAYS. Persona, condition (what the person had read, by stage), outcome (the
screen's own words and which slider), response (3 to 13).
  CONDITION, one arm per stage and work history (13 arms; factors stage, day1_work,
  day2_work), all OURS where marked:
  - day 1, decisions: the "Study Details" dates and how long each day takes, the payment
    details, the "Choosing Transcription Tasks and Jobs" page (export Q599_2: the conversion
    table, laid out "Jobs Chosen | Conversion | Transcription Tasks" with OUR " | "), the task
    description and "Decisions about Transcription Tasks" (the PDF), then OURS "You then
    completed 10 practice transcription tasks." (all 159 answered exactly 10, asserted).
  - day 1, predictions: the same, then OURS "You then decided how many jobs to complete today,
    tomorrow and the day after tomorrow.", then, for the 150 who did that day's work, OURS "One
    of your decisions for today was then drawn at random, and you completed the transcription
    tasks it set.", then the prediction page's heading and incentive. The other nine had no
    task to do (the script's copy of their decisions was lost: TasksDay1 blank, no task
    answered, asserted in `worked`), so for them the work is not narrated.
  - day 2, decisions: OURS "Yesterday, on the first day of this study, you read the instructions
    below, completed 10 practice transcription tasks, decided how many jobs to complete on each
    of the three study days, [completed the transcription tasks set by one of your decisions for
    that day, drawn at random,] and predicted some of your own later decisions." (the bracket
    for those who did day 1's work), the day-1 task pages again (read the day before; without
    them "job" means nothing), then the day-2 welcome, its participation line, the payment
    reminder and the decision lead.
  - day 2, predictions: the same, then OURS "You then decided how many jobs to complete today
    and tomorrow." and, for the 150 who did day 2's work, the drawn-decision sentence; then the
    prediction page.
  - day 3, decisions: OURS "On the first day of this study, two days ago, you read the
    instructions below and completed 10 practice transcription tasks. On the first and second
    days you decided how many jobs to complete on the study days and predicted some of your own
    later decisions." with, by history, "On each of those days / On the first day / On the
    second day you also completed the transcription tasks set by one of that day's decisions,
    drawn at random."; the day-1 task pages; then the day-3 page.
  Histories: 149 people did both days' work, 8 neither, 1 only day 1's, 1 only day 2's.
  DATES. Each date the screen showed was piped from the day it was taken (the export's
  "[OtherDate-DM-+1%20day]"), and the PDF prints a wrong hard-coded one in the same places.
  The deposit holds when each person started but not how the pipe rendered it, so every date
  is OUR clause "(here the screen showed the date)", in the place the date stood (CONVENTIONS,
  "A per-respondent fill the deposit does not hold"; true on every row, since every screen
  quoted here printed a date there). A date already in brackets keeps one pair.
  LEFT OUT: consent, Prolific ID, the comprehension quiz (Q603, Q605, Q606), the practice and
  real task screens, the example slider (testquestion_1, a demonstration), "Please participate
  only if ...", the hours, device and anonymity lines (the participation-time lines are kept), the day 2 and 3 overviews ("Here is an
  overview of today's study session" lists the session's steps) and "Recall that" lists
  (logistics), the "Pick the Task" pages (shown after the decisions), feedback boxes, and
  these sentences, which point at other pages: "We will explain these tasks on the next page."
  (day 1), "On this and the next page, you can decide how many transcription tasks you want to
  complete for different wages." (day 2), "The questions below and on the next page ask you to
  make predictions about how you will decide tomorrow." (day 1 predictions), "Now that you have
  understood how the tasks feel, the study begins." (day 1).
  OUTCOME. One per slider, 45, in screen order (task_num). The export's question text for that
  screen, with: the dates as above; the screen's "Note: Please click the slider again if the
  numbers are not shown properly." and "Please make a choice on every wage before moving to the
  next page, the software will not accept your responses otherwise." left out (interface
  mechanics); the prediction screens' headings "Prediction 1", "Prediction 2", "Prediction"
  left out (a position in a sequence, QC rule 15); paragraphs on their own lines. Then OURS,
  one sentence naming the slider, its label quoted from the export (CONVENTIONS, "One stem,
  several labelled answer fields"): 'Report only the number of jobs for "3 pence per job".'
  ("9 pence per task" on one day-2 slider, as fielded). Scale 3 to 13, no labels (a count).

PERSONA. Asked on day 1 after the decisions and predictions (Q583-Q585); standing facts.
  - gender <- Q583: Male, Female ("Other (e.g. not binary ...)" and "Skip question" occur
    in none of the 159; any would fail prep).
  - age <- the Prolific export's `age`, for the 43 people of the 9 May 2022 cohort it covers
    (linked by Prolific ID; all APPROVED, none "CONSENT REVOKED", asserted). Blank for the rest.
  - extra relationship_status <- Q584 as printed ("Married / living together" merges married
    and cohabiting, which no marital_status crosswalk category holds; kept as asked, not
    crosswalked). "Other (please specify" (sic) is written "Other".
  - extra money_could_spend_today_without_limiting_next_4_weeks <- Q585, "If you had to, how
    much money could you spend today without having to limit yourself financially in the next
    4 weeks.", the band as printed.

JEV. scripts/recipe_prep.py reads .sav/.dta value labels, which this deposit has none of (xlsx
exports with text answers). Its four questions are answered here from the files: no assignment
column (within-subject, every slider asked of everyone); the persona is Q583-Q585 and Prolific
age; the non-answers are "Skip question" (none in the sample); no questionnaire directives
beyond the date pipes, handled above.

ANSWER KEY (tests/test_gen_zenodo19740275.py and check_against_key below). The authors' 159-id
file equals the day-3 export's embedded copy except in 38 cells they filled or corrected, all to
the slider's value; the built answers equal the authors' values on every cell where slider and
copy agree, and the disagreements are listed by screen. The accepted manuscript's Table 2
(fixed effects, Jobs column; 80 people, 3,600 answers, the ids in step3_stata/selection90.csv)
is reproduced to its printed two decimals from the authors' long file: wage 0.42, phi_e future
0.52, phi_e predict 0.33, phi_m future -0.05, phi_m predict -0.07, distance 0.12. (The Stata
logs in the package are from other cutoffs and do not match the table.) Rerun on the built
answers for the same 80 people, where 130 of the 3,600 differ from the authors': 0.433, 0.677,
0.367, -0.136, 0.006, 0.197. Present bias over effort and partial sophistication remain; money
stays near zero.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY = "zenodo19740275"
RAW = REPO / "data" / "raw" / STUDY
PKG = RAW / "x" / "Replication_package"
EXPORT = {d: PKG / "raw_data" / f"raw_day{d}_qualtrics_export.xlsx" for d in (1, 2, 3)}
PROLIFIC = PKG / "raw_data" / "raw_prolific_export.csv"
CLEANED = PKG / "data_preparation" / "data_cleaned_noQnA.csv"
LONG = PKG / "data_preparation" / "data_MATLAB_h.csv"
PDFS = {
    d: PKG / "experimental_materials" / "instructions" / f"day{d}_instructions.pdf"
    for d in (1, 2, 3)
}
DERIVED = RAW / f"{STUDY}_coded.csv"
RECIPE = REPO / "recipes" / f"{STUDY}.yaml"

DATE = "(here the screen showed the date)"
WAGES = (1, 3, 5, 7, 9)
N_PEOPLE = 159

# The nine screens in the order a person met them: (authors' name, export day, the export's
# slider columns' stem, stage: an index into STAGE_COLUMNS). The slider columns are <stem>_1 .. <stem>_5, wages in order.
SCREENS: list[tuple[str, int, str, int]] = [
    ("j13", 1, "e13", 0),
    ("j12", 1, "e12", 0),
    ("j11", 1, "e11", 0),
    ("pj22", 1, "p22", 1),
    ("pj23", 1, "p23", 1),
    ("j23", 2, "e23", 2),
    ("j22", 2, "e22", 2),
    ("pj33", 2, "p33", 3),
    ("j33", 3, "Q570", 4),
]

# Each screen's stem as the rows carry it. check_instrument asserts that the export's own
# question text, put through `stem_from_export`, is exactly this.
STEMS: dict[str, str] = {
    "j13": (
        f"Jobs to complete on the DAY AFTER TOMORROW {DATE}\n"
        "How many transcription jobs would you want to complete on the day after tomorrow "
        f"{DATE} for the 5 different wages? Make every decision as if this is the decision "
        "that you would have to work out.\n"
        "Reminder: Only ONE of your decisions will be randomly selected and implemented on the "
        "day after tomorrow."
    ),
    "j12": (
        f"Jobs to complete TOMORROW ON {DATE}\n"
        f"How many transcription jobs do you want to complete tomorrow, {DATE}, for the 5 "
        "different wages?\n"
        "Reminder: Only ONE of your decisions will be selected and implemented. This determines "
        "how many tasks you have to complete tomorrow."
    ),
    "j11": (
        "Jobs to complete TODAY IN A FEW MOMENTS\n"
        "How many transcription jobs do you want to complete today (in this session) for the 5 "
        "different wages?\n"
        "Reminder: Only ONE of your decisions will be selected and implemented today. This will "
        "determine how many tasks you have to complete in a few moments."
    ),
    "pj22": (
        "How many transcription jobs do you think you will choose tomorrow to complete tomorrow "
        "(in the same session) (for the 5 different wages)?"
    ),
    "pj23": (
        "How many transcription jobs do you think you will choose tomorrow to complete on the "
        "day after tomorrow (for the 5 different wages)?"
    ),
    "j23": (
        f"Jobs to complete TOMORROW ON {DATE}\n"
        f"How many transcription jobs do you want to complete tomorrow {DATE} for the 5 "
        "different wages?\n"
        "Reminder: Only ONE of your decisions will be selected and implemented. This determines "
        "how many tasks you must complete tomorrow."
    ),
    "j22": (
        "Jobs to complete TODAY IN A FEW MOMENTS\n"
        "How many transcription jobs do you want to complete today (in this session) for the 5 "
        "different wages?\n"
        "Reminder: Only ONE of your decisions will be selected and implemented. This will "
        "determine how many tasks you have to complete in a few moments."
    ),
    "pj33": (
        f"How many transcription jobs do you think you will choose TOMORROW, {DATE}, to "
        "complete in the same session (for the 5 different wages)?"
    ),
    "j33": (
        "Jobs to complete TODAY IN A FEW MOMENTS\n"
        "How many transcription jobs do you want to complete today (in this session) for the 5 "
        "different wages?\n"
        "Reminder: Only ONE of your decisions will be selected and implemented. This determines "
        "how many tasks you must complete in a few moments."
    ),
}

# The slider labels as the export prints them (after " - "), one per wage; asserted.
LABEL = {
    1: "1 penny per job",
    3: "3 pence per job",
    5: "5 pence per job",
    7: "7 pence per job",
    9: "9 pence per job",
}
LABEL_EXCEPTIONS = {("j23", 9): "9 pence per task"}  # as fielded

FIELD = 'Report only the number of jobs for "{label}".'

DROPPED_FROM_STEMS = (
    "Note: Please click the slider again if the numbers are not shown properly.",
    "Please make a choice on every wage before moving to the next page, the software will not "
    "accept your responses otherwise.",
)
PREDICTION_HEADINGS = ("Prediction 1", "Prediction 2", "Prediction")
PIPE = re.compile(r"\[OtherDate-DM-\+[12]%20day\]")

# ---- the condition texts --------------------------------------------------------------------

# Day 1, "Study Details" (the dated lines only) and "Payment Details": the PDF, dates replaced.
DAY1_INTRO = (
    "This study takes place on three days:\n"
    f"Today: {DATE} (Day 1)\n"
    f"Tomorrow: {DATE} (Day 2)\n"
    f"The day after tomorrow: {DATE} (Day 3)\n"
    "Participation today will take at least 15 minutes (about 10 minutes for the instructions "
    "and 5 minutes for the experiment), but it can take up to 45 minutes (in that case you would "
    "also earn more money)\n"
    "Participation tomorrow and on the day after tomorrow will take at least 5 minutes. It can "
    "take longer if you decide to work for additional money.\n"
    "\n"
    "Payment Details\n"
    "In this study, you can get paid for 4 things:\n"
    "1. Baseline payments: The baseline payment for today is £2 and the baseline payments for "
    "tomorrow and the day after tomorrow are £1 each.\n"
    "2. Bonus payment of £5 for completing the study: If you successfully participate in all 3 "
    "study days, you will receive £5 as a completion payment.\n"
    '3. Bonus payments for completing "transcription tasks": On each of the 3 study days you '
    'have the opportunity to earn additional money by completing "transcription tasks".\n'
    "4. Additional bonus payments: We will explain this later.\n"
    "Important: If you miss one of the 3 study days, you will not receive the £5 completion "
    "payment and you will not participate in the following study days. You will only be paid "
    'for the "transcription tasks" that you have already completed. We cannot allow exceptions '
    "to this rule.\n"
    "We will pay you your total earnings from the study on the day after tomorrow "
    f"{DATE}, after you complete the last survey. All payments will be made on that day."
)

# The conversion table as the export's Q599_2 prints it (rows 11-13 omit the 8, as fielded).
TABLE_HEAD = ("Jobs Chosen", "Conversion", "Transcription Tasks")

EXAMPLE = "(here the screen showed an example task, which is not in the deposit)"


def table_lines() -> list[str]:
    rows = []
    for j in range(1, 14):
        terms = list(range(1, j + 1))
        if j >= 11:
            terms.remove(8)
        rows.append(f"{j} | {'+'.join(map(str, terms))} | {j * (j + 1) // 2}")
    return [" | ".join(TABLE_HEAD), *rows]


# Day 1, "Choosing Transcription Tasks and Jobs" (export Q599_2) and the PDF's continuation and
# "Decisions about Transcription Tasks" page, without its example slider.
CORE = "\n".join(
    [
        "Choosing Transcription Tasks and Jobs",
        'In this study, we will ask you how many "transcription tasks" and "jobs" you want to '
        "complete for different wages at different times.",
        "Relationship between Transcription Tasks and Jobs The number of transcription tasks you "
        "need to complete for each number of jobs is calculated in the following table.",
        *table_lines(),
        "Whenever you choose the number of jobs to complete in the following pages, we will show "
        "you the corresponding number of transcription tasks. You do not have to calculate it by "
        "yourself.",
        "What is a Transcription Task? Here is an example:",
        "Please transcribe the symbols on the left into the blank field on the right.",
        EXAMPLE,
        "If you make a mistake in the transcription, you will receive feedback and can correct "
        "the mistake immediately.",
        "On average, participants complete about 3 of these tasks in a minute.",
        "",
        "Decisions about Transcription Tasks",
        "You decide how many of these jobs (from 3 to 13) you want to complete. You can choose to "
        "complete a different number of jobs on different days and at different wages. You have "
        "to do at least 3 jobs (6 transcription tasks) and 13 jobs (91 transcriptions tasks) at "
        "the maximum.",
        "Your decisions determine how much you will work and get paid. For each day, the survey "
        "software will randomly select ONE of your decisions. For this randomly selected "
        "decision, you will be asked to complete your chosen number of tasks at the relevant "
        "wage. As a reminder, the number of transcription tasks you need to complete will be "
        "adding all numbers between 1 and the number of jobs you have chosen.",
        "If the number of jobs chosen is J, and the wage rate chosen is W, your total wage will "
        "be J times W for that day",
        "You will face wages between 1 penny per job and 9 pence per job. You only get the "
        "completion payment if you correctly type in at least 95% of the tasks you committed to "
        "complete.",
    ]
)

PRACTICE = "You then completed 10 practice transcription tasks."  # OURS
DAY1_DECIDED = (  # OURS
    "You then decided how many jobs to complete today, tomorrow and the day after tomorrow."
)
DAY1_PREDICT = (
    "Predict your choices tomorrow\n"
    "The survey software will randomly choose one of these predictions and compare it with your "
    "actual decision. You will earn 20 pence if the randomly selected prediction task is within "
    "2 jobs of your actual decision."
)

DAY2_RECAP = (  # OURS
    "Yesterday, on the first day of this study, you read the instructions below, completed 10 "
    "practice transcription tasks, decided how many jobs to complete on each of the three study "
    "days, and predicted some of your own later decisions."
)
REMINDER_2_3 = (
    "2. Bonus payment of £5 for completing the study. If you successfully participate in all 3 "
    "study days, you will receive £5 as a completion payment.\n"
    '3. Bonus payments for completing "transcription tasks". On each of the 3 study days you '
    'have the opportunity to earn additional money by completing "transcription tasks".\n'
)
IMPORTANT_2_3 = (
    "Important: If you miss one of the 3 study days, you will not receive the £5 completion "
    "payment and you will not be able to participate in the following days. You will only be "
    'paid for the "transcription tasks" that you have already completed. We cannot allow '
    "exceptions to this rule.\n"
)
PARTICIPATION_2_3 = (
    "Participation can take up to 45 minutes (if you decide to complete many tasks)."
)
MAKE_EACH = (
    "Make each decision carefully. The survey software will randomly choose one of your "
    "decisions and ask you to complete your chosen number of tasks at the relevant wage."
)
DAY2_PAGE = (
    "Welcome back to the 2nd day of the study!\n"
    f"Today {DATE} is the second day of the study. The study will end tomorrow {DATE}.\n"
    f"{PARTICIPATION_2_3}\n"
    "\n"
    "Reminder of the payment details\n"
    "In this study, you can get paid for 4 things.\n"
    "1. Baseline payments. The baseline payment for yesterday was £2 and the baseline payments "
    "for today and tomorrow are £1 each.\n"
    f"{REMINDER_2_3}"
    "4. Bonus payments for correct predictions. You will make predictions about your own future "
    "decisions. One of these predictions will be randomly chosen. If the prediction is accurate, "
    "you will get 20 pennies.\n"
    f"{IMPORTANT_2_3}"
    f"We will pay you tomorrow {DATE}. All payments will be made on that day.\n"
    "\n"
    "Decisions about transcription tasks\n"
    f"{MAKE_EACH}"
)
DAY2_DECIDED = "You then decided how many jobs to complete today and tomorrow."  # OURS
DAY2_PREDICT = (
    "Predict your choices TOMORROW\n"
    "One of the predictions you make in this study will be randomly chosen. If this prediction "
    "is accurate, you will get 20 pence."
)

DAY3_RECAP = (  # OURS
    "On the first day of this study, two days ago, you read the instructions below and completed "
    "10 practice transcription tasks. On the first and second days you decided how many jobs to "
    "complete on the study days and predicted some of your own later decisions."
)
DAY3_PAGE = (
    "Welcome back to the last day of the study!\n"
    f"Today {DATE} is the third day of the study. The study will end today and you will be paid "
    "today as well.\n"
    f"{PARTICIPATION_2_3}\n"
    "\n"
    "Reminder of the payment details\n"
    "In this study, you can get paid for 4 things.\n"
    "1. Baseline payments. The baseline payment for the first day and yesterday were £2 and £1 "
    "each. The baseline payments for today is £1.\n"
    f"{REMINDER_2_3}"
    "4. Bonus payments for correct predictions. You have made predictions about your own future "
    "decisions. One of these predictions will be randomly chosen. If the prediction is accurate, "
    "you will get 20 pence.\n"
    f"{IMPORTANT_2_3}"
    "All payments will be made today.\n"
    "\n"
    "Decisions about transcription tasks\n"
    "On this page, you can decide how many transcription tasks you want to complete for "
    "different wages.\n"
    f"{MAKE_EACH}"
)

# The work between the decisions and the predictions. Everyone met the "Pick the Task" page,
# but nine people a day had no task to do (the script's copy of their decisions was lost, so
# the page named no number and no task was recorded). The narration says the work happened
# only for those who did it, so each stage after day 1's decisions has one arm per history.
WORKED_TODAY = (  # OURS
    "One of your decisions for today was then drawn at random, and you completed the "
    "transcription tasks it set."
)
DAY2_RECAP_WORKED = (  # OURS
    "Yesterday, on the first day of this study, you read the instructions below, completed 10 "
    "practice transcription tasks, decided how many jobs to complete on each of the three study "
    "days, completed the transcription tasks set by one of your decisions for that day, drawn at "
    "random, and predicted some of your own later decisions."
)
DAY3_WORKED = {  # OURS, appended to DAY3_RECAP
    (True, True): " On each of those days you also completed the transcription tasks set by one "
    "of that day's decisions, drawn at random.",
    (True, False): " On the first day you also completed the transcription tasks set by one of "
    "that day's decisions, drawn at random.",
    (False, True): " On the second day you also completed the transcription tasks set by one of "
    "that day's decisions, drawn at random.",
    (False, False): "",
}
DONE, NO_TASKS, NOT_YET = "tasks completed", "no tasks recorded", "not yet"

# The five stages, each a column of per-person arm codes in the coded file.
STAGE_COLUMNS = (
    "arm_day1_decisions",
    "arm_day1_predictions",
    "arm_day2_decisions",
    "arm_day2_predictions",
    "arm_day3_decisions",
)


def _day1(w1: bool | None) -> str:
    text = f"{DAY1_INTRO}\n\n{CORE}\n\n{PRACTICE}"
    if w1 is None:
        return text
    done = f" {WORKED_TODAY}" if w1 else ""
    return f"{text}\n\n{DAY1_DECIDED}{done}\n\n{DAY1_PREDICT}"


def _day2(w1: bool, w2: bool | None) -> str:
    recap = DAY2_RECAP_WORKED if w1 else DAY2_RECAP
    text = f"{recap}\n\n{CORE}\n\n{DAY2_PAGE}"
    if w2 is None:
        return text
    done = f" {WORKED_TODAY}" if w2 else ""
    return f"{text}\n\n{DAY2_DECIDED}{done}\n\n{DAY2_PREDICT}"


def _day3(w1: bool, w2: bool) -> str:
    return f"{DAY3_RECAP}{DAY3_WORKED[(w1, w2)]}\n\n{CORE}\n\n{DAY3_PAGE}"


def _work(flag: bool | None) -> str:
    return NOT_YET if flag is None else DONE if flag else NO_TASKS


def build_arms() -> list[dict[str, Any]]:
    """Every arm: (stage column, day-1 work, day-2 work) -> code, factors and text."""
    keys: list[tuple[str, str, str, bool | None, bool | None, str]] = [
        (STAGE_COLUMNS[0], "day 1", "decision", None, None, _day1(None))
    ]
    for w1 in (True, False):
        keys.append((STAGE_COLUMNS[1], "day 1", "prediction", w1, None, _day1(w1)))
    for w1 in (True, False):
        keys.append((STAGE_COLUMNS[2], "day 2", "decision", w1, None, _day2(w1, None)))
    for w1 in (True, False):
        for w2 in (True, False):
            keys.append((STAGE_COLUMNS[3], "day 2", "prediction", w1, w2, _day2(w1, w2)))
    for w1 in (True, False):
        for w2 in (True, False):
            keys.append((STAGE_COLUMNS[4], "day 3", "decision", w1, w2, _day3(w1, w2)))
    return [
        {
            "code": i + 1,
            "column": col,
            "key": (col, w1, w2),
            "factors": {
                "stage": f"{day} {stage}s",
                "day1_work": _work(w1),
                "day2_work": _work(w2),
            },
            "text": text,
        }
        for i, (col, day, stage, w1, w2, text) in enumerate(keys)
    ]


ARMS = build_arms()
ARM_CODE = {a["key"]: a["code"] for a in ARMS}


def arm_code(column: str, w1: bool, w2: bool) -> int:
    """A person's arm at one stage, from what work they had done by then."""
    i = STAGE_COLUMNS.index(column)
    return ARM_CODE[(column, w1 if i >= 1 else None, w2 if i >= 3 else None)]


# Every place the PDF transcription printed a date we replace, as the PDF prints it (for the
# test that each passage above is the PDF's, dates aside).
PDF_DATES = ("Monday, July 21st", "Tuesday, July 22nd", "Wednesday, July 23rd")

# ---- persona ----------------------------------------------------------------------------------

GENDER = {"Male": "Male", "Female": "Female"}
RELATIONSHIP = {
    "Single": "Single",
    "Divorced": "Divorced",
    "Married / living together": "Married / living together",
    "Other (please specify": "Other",
}
MONEY = (
    "£0",
    "£0.01 - £20",
    "£20.01 - £50",
    "£50.01 - £100",
    "£100.01 - £200",
    "£200.01 - £500",
    "£500.01 - £1000",
    "£1000.01 and above",
)
MONEY_FIELD = "money_could_spend_today_without_limiting_next_4_weeks"
PERSONA = {
    "gender": "gender",
    "age": "age",
    "relationship_status": "relationship_status",
    MONEY_FIELD: MONEY_FIELD,
}

# ---- reading the deposit ----------------------------------------------------------------------


def read_export(day: int) -> tuple[pd.DataFrame, dict[str, str]]:
    """One day's export: the records, and each column's question text (header row 2)."""
    head = pd.read_excel(EXPORT[day], header=None, nrows=2)
    texts = {str(head.iat[0, c]): str(head.iat[1, c]) for c in range(head.shape[1])}
    df = pd.read_excel(EXPORT[day], header=0, skiprows=[1])
    return df, texts


def stem_from_export(text: str) -> tuple[str, str]:
    """The export's question text for one slider -> (stem as the rows carry it, its label)."""
    body, label = text.rsplit(" - ", 1)
    for drop in DROPPED_FROM_STEMS:
        body = body.replace(drop, "")
    body = re.sub(r"\(" + PIPE.pattern + r"\)", DATE, body)
    body = PIPE.sub(DATE, body)
    paras = [" ".join(p.split()) for p in re.split(r"\n\s*\n|\n", body)]
    paras = [p for p in paras if p and p not in PREDICTION_HEADINGS]
    return "\n".join(paras), label.strip()


def label_for(screen: str, wage: int) -> str:
    return LABEL_EXCEPTIONS.get((screen, wage), LABEL[wage])


def _finished(df: pd.DataFrame, pids: list[str]) -> pd.DataFrame:
    """Each sample person's finished, non-preview record of one day, in sample order."""
    rec = df[(df["Status"] == "IP Address") & (df["Finished"] == True)]  # noqa: E712
    rec = rec[rec["PROLIFIC_PID"].isin(pids)]
    assert not rec["PROLIFIC_PID"].duplicated().any()
    assert set(rec["PROLIFIC_PID"]) == set(pids)
    return rec.set_index("PROLIFIC_PID").loc[pids]


def sample() -> tuple[list[str], dict[int, pd.DataFrame]]:
    """The authors' 159 people as Prolific IDs (id order) and their record of each day."""
    d3, _ = read_export(3)
    f3 = d3[(d3["Status"] != "Survey Preview") & (d3["Finished"] == True)]  # noqa: E712
    f3 = f3.reset_index(drop=True)
    assert len(f3) == 160, len(f3)
    f3 = f3.iloc[1:].reset_index(drop=True)
    cleaned = pd.read_csv(CLEANED)
    assert cleaned["id"].tolist() == list(range(1, N_PEOPLE + 1))
    assert len(f3) == N_PEOPLE
    # Row order is the authors' id: the copy's values match the authors' file on all but the
    # cells they filled or corrected (counted in the tests).
    pids = f3["PROLIFIC_PID"].tolist()
    assert len(set(pids)) == N_PEOPLE
    d1, _ = read_export(1)
    d2, _ = read_export(2)
    recs = {1: _finished(d1, pids), 2: _finished(d2, pids), 3: f3.set_index("PROLIFIC_PID")}
    start = {d: pd.to_datetime(recs[d]["StartDate"]).dt.normalize() for d in recs}
    assert ((start[2].values - start[1].values) == pd.Timedelta(days=1)).all()
    assert ((start[3].values - start[2].values) == pd.Timedelta(days=1)).all()
    return pids, recs


def answers(recs: dict[int, pd.DataFrame]) -> pd.DataFrame:
    """The 45 slider answers, one column per slider named <screen>_<wage index>."""
    out = {}
    for screen, day, stem, _ in SCREENS:
        for k in range(1, 6):
            v = pd.to_numeric(recs[day][f"{stem}_{k}"], errors="raise")
            assert v.notna().all() and v.between(3, 13).all() and (v % 1 == 0).all(), (screen, k)
            out[f"{screen}_{k}"] = v.astype(int).to_numpy()
    return pd.DataFrame(out)


def copies(recs: dict[int, pd.DataFrame]) -> pd.DataFrame:
    """The script's embedded copy of each answer, as the day-3 record carries it."""
    cols = [f"{s}_{k}" for s, *_ in SCREENS for k in range(1, 6)]
    return recs[3][cols].apply(pd.to_numeric, errors="coerce").reset_index(drop=True)


def persona(pids: list[str], recs: dict[int, pd.DataFrame]) -> pd.DataFrame:
    d1 = recs[1]
    assert set(d1["Q583"]) <= set(GENDER), set(d1["Q583"])
    assert set(d1["Q584"]) <= set(RELATIONSHIP), set(d1["Q584"])
    assert set(d1["Q585"]) <= set(MONEY), set(d1["Q585"])
    prol = pd.read_csv(PROLIFIC)
    linked = prol[prol["participant_id"].isin(pids)].set_index("participant_id")
    assert len(linked) == 43 and (linked["status"] == "APPROVED").all()
    assert not (linked == "CONSENT REVOKED").any().any()
    age = pd.Series(pids).map(linked["age"].astype(int).to_dict())
    return pd.DataFrame(
        {
            "gender": d1["Q583"].map(GENDER).to_numpy(),
            "age": age.astype("Int64").to_numpy(),
            "relationship_status": d1["Q584"].map(RELATIONSHIP).to_numpy(),
            MONEY_FIELD: d1["Q585"].to_numpy(),
        }
    )


def check_deposit(recs: dict[int, pd.DataFrame]) -> None:
    """Facts the condition asserts about everyone: 10 practice tasks each."""
    d1 = recs[1]
    cols = list(d1.columns)
    practice = d1[cols[cols.index("Q754_1") : cols.index("Q853_1") + 1]].notna().sum(axis=1)
    assert (practice == 10).all(), practice.value_counts().to_dict()


def worked(recs: dict[int, pd.DataFrame]) -> tuple[pd.Series, pd.Series]:
    """Whether each person did the drawn decision's tasks on day 1 and on day 2.

    Yes: the number of tasks set (TasksDay1, TasksDay2) is recorded and every one of them was
    answered. No: no number was set and no task answered. Nothing else occurs (asserted).
    """
    out = []
    for day, need_col in ((1, "TasksDay1"), (2, "TasksDay2")):
        rec = recs[day]
        if day == 1:
            cols = list(rec.columns)
            tasks = cols[cols.index("Q15_1") : cols.index("Q577_1") + 1]
        else:
            tasks = [c for c in rec.columns if re.fullmatch(r"Q\d+_1", str(c))]
        assert len(tasks) == 100
        done = rec[tasks].notna().sum(axis=1).to_numpy()
        need = pd.to_numeric(rec[need_col], errors="coerce").to_numpy()
        yes = (need == done) & (done > 0)
        no = pd.isna(need) & (done == 0)
        assert (yes | no).all()
        out.append(pd.Series(yes))
    assert int(out[0].sum()) == 150 and int(out[1].sum()) == 150
    return out[0], out[1]


def check_instrument() -> None:
    """Every slider's stem and label, re-read from the export, is what the rows carry."""
    texts = {d: read_export(d)[1] for d in (1, 2, 3)}
    for screen, day, stem, _ in SCREENS:
        for k, wage in enumerate(WAGES, start=1):
            got, label = stem_from_export(texts[day][f"{stem}_{k}"])
            assert got == STEMS[screen], (screen, k, got)
            assert label == label_for(screen, wage), (screen, k, label)
    # The conversion table, read out of Q599_2's tab layout.
    cells = [c.strip() for c in texts[1]["Q599_2"].split("\t") if c.strip()]
    i = cells.index("Jobs Chosen")
    flat = [x for line in table_lines() for x in line.split(" | ")]
    assert cells[i : i + len(flat)] == flat
    for phrase in (
        'In this study, we will ask you how many "transcription tasks" and "jobs" you want to '
        "complete for different wages at different times.",
        "Relationship between Transcription Tasks and Jobs The number of transcription tasks "
        "you need to complete for each number of jobs is calculated in the following table.",
        "Whenever you choose the number of jobs to complete in the following pages, we will show "
        "you the corresponding number of transcription tasks. You do not have to calculate it by "
        "yourself.",
        "What is a Transcription Task? Here is an example:",
        "Please transcribe the symbols on the left into the blank field on the right.",
    ):
        assert phrase in " ".join(texts[1]["Q599_2"].split()), phrase


def derive() -> pd.DataFrame:
    pids, recs = sample()
    check_deposit(recs)
    out = pd.DataFrame({"pid": range(1, N_PEOPLE + 1)})
    w1, w2 = worked(recs)
    for col in STAGE_COLUMNS:
        out[col] = [arm_code(col, a, b) for a, b in zip(w1, w2, strict=True)]
    out = pd.concat([out, answers(recs), persona(pids, recs)], axis=1)
    assert "PROLIFIC_PID" not in out.columns
    return out


def check_against_key(wide: pd.DataFrame) -> dict[str, int]:
    """Built answers vs the authors' file: disagreeing cells per screen (where theirs is set)."""
    cleaned = pd.read_csv(CLEANED)
    diff: dict[str, int] = {}
    for screen, *_ in SCREENS:
        cols = [f"{screen}_{k}" for k in range(1, 6)]
        theirs = cleaned[cols].to_numpy(dtype=float)
        ours = wide[cols].to_numpy(dtype=float)
        diff[screen] = int(((theirs != ours) & ~pd.isna(theirs)).sum())
    return diff


# ---- the recipe -------------------------------------------------------------------------------


def outcomes() -> list[dict[str, Any]]:
    out = []
    t = 0
    for screen, _day, _stem, stage in SCREENS:
        for k, wage in enumerate(WAGES, start=1):
            out.append(
                {
                    "var": f"{screen}_{k}",
                    "task_num": t,
                    "question": f"{STEMS[screen]}\n{FIELD.format(label=label_for(screen, wage))}",
                    "scale": {"min": 3, "max": 13},
                    "condition_var": STAGE_COLUMNS[stage],
                }
            )
            t += 1
    return out


NOTES = """\
Cerrone, Chakraborty, Kim and Lades, "Estimating Present Bias and Sophistication over Effort
and Money" (accepted manuscript in the package). Zenodo record 19740275, CC BY 4.0. UK adults
on Prolific, three consecutive days, sessions of November-December 2021 and May 2022.

GENERATED by scripts/gen_zenodo19740275.py, which also writes the coded file
zenodo19740275_coded.csv from the three Qualtrics exports. Every judgement is in that
script's docstring; in brief:

- No randomised arms. Everyone sets 45 sliders (3 to 13 "jobs", J jobs = J(J+1)/2
  transcription tasks) at 1, 3, 5, 7 and 9 pence per job: on day 1 for the day after
  tomorrow, tomorrow and today, then predictions of tomorrow's choices for tomorrow and the
  day after; on day 2 for tomorrow and today, then a prediction of tomorrow's choice for
  tomorrow; on day 3 for today. One decision per day is drawn and worked; all pay on day 3.
- The condition is what the person had read and done by that stage (day 1, 2, 3 decisions;
  day 1, 2 predictions), by whether they had done that day's work: nine people a day had no
  task set (the survey's copy of their decisions was lost), 13 arms in all. Wording: the exports' question text for the sliders and the
  conversion-table page; the package's typed transcription (day1/2/3_instructions.pdf) for
  the other pages, whose hard-coded dates are wrong.
- ADDED BY US: every date is "(here the screen showed the date)" (piped per respondent;
  rendering not in the deposit); the table's " | " layout; "(here the screen showed an example
  task, which is not in the deposit)"; "You then completed 10 practice transcription tasks.";
  "You then decided how many jobs to complete today, tomorrow and the day after tomorrow.";
  "You then decided how many jobs to complete today and tomorrow."; "One of your decisions for
  today was then drawn at random, and you completed the transcription tasks it set." (for
  those who did the work); the day 2 recap
  "Yesterday, on the first day of this study, you read the instructions below, completed 10
  practice transcription tasks, decided how many jobs to complete on each of the three study
  days, and predicted some of your own later decisions." (with "completed the transcription
  tasks set by one of your decisions for that day, drawn at random," for those who did day 1's
  work); the day 3 recap "On the first day of
  this study, two days ago, you read the instructions below and completed 10 practice
  transcription tasks. On the first and second days you decided how many jobs to complete on
  the study days and predicted some of your own later decisions." with "On each of those days
  / On the first day / On the second day you also completed the transcription tasks set by one
  of that day's decisions, drawn at random." by history; and on every outcome
  'Report only the number of jobs for "<the slider's label>".'
- Left out: consent, IDs, the quiz, the practice and work screens, the example slider,
  logistics, the session overviews, the pick-the-task pages, sentences pointing at other
  pages, the screens' slider-mechanics notes and the "Prediction 1/2" headings.
- Response: the Qualtrics slider's own answer. The survey's script also copied each answer
  into embedded data, which drove the work and pay and which the authors analyse; the copy
  is missing for 388 of the 7,155 answers and disagrees with the slider on 493 (78 people).
  The slider is used throughout.
- The 159 people are the authors' sample (finished all three days); participant_id is the
  authors' id. Persona: gender, age (Prolific, one cohort only), relationship status as asked,
  money they could spend today without limiting themselves for 4 weeks (all day 1, after the
  sliders).
"""


class _Dumper(yaml.SafeDumper):
    """Multi-line strings as `|` blocks, so the recipe reads as the row will."""


def _str(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", str(data), style=style)


_Dumper.add_representer(str, _str)


def render() -> str:
    recipe = {
        "study_id": STUDY,
        "source": "zenodo",
        "title": (
            "Present bias over effort and money: how many real-effort transcription jobs UK "
            "adults choose to do today, tomorrow and the day after at 1p to 9p a job, and how "
            "many they predict they will choose (three days, Prolific, 2021-22)"
        ),
        "data_file": DERIVED.name,
        "licence": (
            "CC BY 4.0, stated on Zenodo record 19740275 (replication package for Cerrone, "
            "Chakraborty, Kim and Lades, 'Estimating Present Bias and Sophistication over "
            "Effort and Money'). Cite the record and the paper."
        ),
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": NOTES,
        "condition": {
            "source_var": STAGE_COLUMNS[0],
            "factors": ["stage", "day1_work", "day2_work"],
            "considered_and_rejected": {
                "Random1-7Tuesday Random1-14Wednesday Random1-21Thursday": (
                    "which decision was drawn for work: after the decisions, not shown before them"
                ),
                "TasksDay1 TasksDay2 TasksToDoED JobsDay1 JobsDay2 JobsDay3 WageDay1 WageDay2 "
                "WageDay3": "the drawn decision's work and pay, after the decisions",
            },
            "arms": [
                {
                    "raw": a["code"],
                    "condition_num": a["code"] - 1,
                    "factors": a["factors"],
                    "text": a["text"],
                }
                for a in ARMS
            ],
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(3, 14)},
        "persona_map": dict(PERSONA),
    }
    return yaml.dump(recipe, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def _csv(df: pd.DataFrame) -> str:
    return df.to_csv(index=False)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="only write the coded CSV")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    check_instrument()
    wide = derive()
    diff = check_against_key(wide)
    text = render()
    if args.check:
        ok_recipe = RECIPE.exists() and RECIPE.read_text() == text
        ok_csv = DERIVED.exists() and DERIVED.read_text() == _csv(wide)
        print(
            f"recipe {'matches' if ok_recipe else 'DIFFERS'}; "
            f"coded CSV {'matches' if ok_csv else 'DIFFERS'}"
        )
        return 0 if ok_recipe and ok_csv else 1
    DERIVED.write_text(_csv(wide))
    print(
        f"wrote {DERIVED.relative_to(REPO)} {wide.shape}; slider vs authors' value differs: {diff}"
    )
    if not args.prep:
        RECIPE.write_text(text)
        print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
