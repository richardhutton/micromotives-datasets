#!/usr/bin/env python3
"""Write recipes/osf_euw9d_study{1,2}.yaml: a one-shot public goods game framed as giving to or
taking from a group project, decided under time pressure, after a forced delay, or freely.

Isler O, Gächter S, Maule AJ & Starmer C (2021), "Contextualised strong reciprocity explains
selfless cooperation despite selfish intuitions and weak social heuristics", Scientific Reports
11:13868, doi:10.1038/s41598-021-93412-4. OSF euw9d (https://osf.io/euw9d/), CC BY 4.0 (the
node's licence, read from the OSF API 28 Dec 2026). Fetched 28 Dec 2026 into data/raw/osf_euw9d/
(gitignored): the Qualtrics printouts of both experiments ("... EXPERIMENT 1 MATERIALS.pdf",
"... EXPERIMENT 2 MATERIALS.pdf"), the raw data with its Readme sheet ("... RAW DATA 2 June
2021.xlsx"), the authors' Stata do-file and analysis .dta; the article's full text (paper.xml,
Europe PMC PMC8260766) and its Supplementary Information (supp/, Europe PMC).

    uv run python scripts/gen_osf_euw9d.py --prep    # write the coded data files and the key
    uv run python scripts/gen_osf_euw9d.py           # write the recipes
    uv run python scripts/gen_osf_euw9d.py --check   # exit 1 if a recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE DESIGN (article, Methods; the printouts). Prolific, "restricted to native English-speaking
UK residents who were 18 years or older"; Study 1 (29 Sep - 3 Oct 2017, 2,056 people) and
Study 2 (28 Sep 2018, 1,597 people, nobody from Study 1), dates from the deposit's StartDate.
Four-person one-shot public goods game, 10 tokens of 10 pence, every token in the project worth
5 pence to each member. Between people, crossed: the DILEMMA (Provision, "P": each person holds
10 tokens and decides how many to contribute; Maintenance, "M": 40 tokens sit in the project
and each decides how many, up to 10, to withdraw) and the TIME LIMIT on the Part A decision and
the Part B belief (Study 1: 10 s pressure "P", 10 s delay "D", or none "N"; Study 2: 5 s pressure
or 10 s delay). The deposit's `Dilemma` and `Tlimit` columns are the assignment (values
asserted); every cell is 329-401 people.

ONE RECIPE PER STUDY (they differ in arms and in what follows Part B). Arms, condition_num:
  Study 1: 0 P-none, 1 P-pressure, 2 P-delay, 3 M-none, 4 M-pressure, 5 M-delay.
  Study 2: 0 P-pressure, 1 P-delay, 2 M-pressure, 3 M-delay.
Factors `dilemma` (provision | maintenance) and `time_limit` (none | pressure_10s | delay_10s |
pressure_5s).

THE INSTRUMENT is the printouts; no .qsf was deposited. Every screen's text below is written out
as constants, paragraph by paragraph as the printout breaks them (pdftotext -layout), and each
is asserted, whitespace collapsed, to sit inside its own named Qualtrics block of the PDF's text
(pdftotext reading order, page headers, footers and the "page timer metrics" lines removed). A
constant that drifts from the PDF stops the build. Typography normalised (curly quotes, the
"fi" ligature); the instrument's typo "You have competed Part A" is kept.

THE CONDITION, per arm, everything the person read up to the Part A decision, in order:
- shared_context: the Overview screen (pay: 50 pence, one part drawn at random for the bonus)
  and the opening of the Instructions screen up to "All of you receive this same set of
  instructions.", which both dilemmas share word for word. The pipeline joins it to the arm's
  text with a space, so that one paragraph break becomes a space (layout, not words).
- the arm: the rest of its dilemma's Instructions; its "Part A" screen (no limit: "Part A will now
  begin. Please continue."; pressure or delay: the announcement of the limit and that breaking it
  forfeits pay); and, under a limit, the decision screen's own prompt ("Please be quick. You must
  submit your decision in less than 10 seconds!" / "Please carefully consider your decision. You
  must think for more than 10 seconds ..."). The no-limit decision screen has no prompt.
NOT CARRIED: consent, the Prolific ID box, the slider practice screens (mechanics), the slider's
own answer label ("Your contribution:"), the countdown pages' fixed display times (not words), the
"Part B Complete" / "Part C Complete" bridges, the feedback and end screens. The Part A screen's
"Part A" heading and later screens' references to Part A are the instrument's names for its
sections, true for everyone; no screen number is cited (QC rule 15).

THE OUTCOMES, every decision in the dilemma's own terms. Study 1 task_num: 0 the Part A decision;
1 the belief; 2-12 the Part C table, one row per line; 13-15 the Part D appropriateness ratings;
16 the survey's intuitive-deliberative item. Study 2: 0 decision; 1 belief; 2-3 the two
manipulation-check statements; 4-14 the Part C table. The default question is the Provision,
first-arm wording; every arm whose screen differed carries its own words for that task as an item
override (outcome_question), so each row's question is its own screen. A Maintenance row reports
what that person answered: the deposit recodes every Maintenance answer into tokens left in the
project (Readme: "Amount contributed ... or not withdrawn from it in Maintenance"; the article:
"We recode all withdrawal-based decisions in the M condition as tokens kept"), so every
Maintenance cell reads the deposit's column and declares the recode k -> 10 - k (an item-level
response_recode on each Maintenance arm, in the recipe where a reviewer sees it), which gives
back exactly the tokens withdrawn. The coded CSV keeps the deposit's columns as stored.
- 0 DECISION: "How many tokens do you wish to contribute to [withdraw from] the group project?",
  slider 0-10 (whole numbers; the slider practice says so). Under a limit the prompt above it is in
  the condition (above), not repeated here.
- 1 BELIEF: the Part B announcement screen (its incentive, and under a limit the limit) then the
  belief screen (under a limit its prompt, then "What is the average number of tokens contributed
  by [withdrawn by] the other people in your group?"), 0-10. Deposit `Expectation` is in
  contribution terms for M too (Readme: "Average cooperation expected"); recoded the same way.
- PART C TABLE (strategy method). One screen: the Part C text, the "Contribution [Withdrawal]
  Table" heading, its question, eleven lines "0 tokens" ... "10 tokens" each with a slider, and the
  "Review" text the screen itself points to ("which you can review at the bottom of the screen").
  Each line is its own outcome, the whole screen its question, then one sentence of ours naming the
  line: 'Report only your entry on the line "3 tokens".' (CONVENTIONS, "One stem, several labelled
  answer fields"; osf_pa54z's form). The deposit's Attitude_k is indexed by the OTHERS'
  CONTRIBUTION k and holds the person's contribution (Readme), so for M the line "j tokens" (others
  withdrew j on average) reads Attitude_{10-j} (an item-level outcome_var) and the answer is 10 -
  Attitude_{10-j} (the same recode). Checked on
  the data: the M schedules rise with others' cooperation as the P ones do, and the article's
  free-rider shares (3.1%, 3.0%) come out of the built rows (tests).
  The lines were shown ascending or descending at random (article, Methods; two blocks in the
  printout) and the order is not recorded, so the row lists them ascending and adds a clause of
  ours: "(These eleven lines were shown in this order or in the reverse order, at random.)". The
  Provision descending block also words one sentence differently ("Once you have made an entry
  using all eleven sliders" for "for all eleven sliders"; asserted to be the only difference), so
  the clause says that too, quoting both.
- STUDY 1 PART D, APPROPRIATENESS (Krupka-Weber). One screen, three lines "Most people would agree
  that contributing [withdrawing] 0 / 5 / 10 tokens is..."; one outcome per line in the frame's
  own numbers, with 'Report only your rating for "<line>"'. The deposit's appropriateness_kN is
  indexed by contribution (Readme: "0N ... 0 contribution ... or full withdrawal"), so the M line
  "withdrawing j" reads appropriateness_{10-j}N (item-level outcome_var). Shown ascending or descending at random, the
  descending block also reversing the bracket "(0, 5 or 10 tokens ...)": same kind of clause.
  SCALE: the deposit stores -1, -2/3, -1/3, 1/3, 2/3, 1 (asserted); --prep writes them as whole
  thirds (-3 .. 3, column appropriateness_kN_thirds) and the outcome's recode codes them 1-6 in
  that order, an
  ordered six-point scale whose ends are "very socially inappropriate" (1) and "very socially
  appropriate" (6), the screen's own words; the article (and the supplement's signs: free riding
  -0.733, full contribution +0.724) fix the direction. The screen's six column headings are left
  out of the question, deliberately: on screen they run "very socially appropriate | socially
  appropriate | somewhat socially appropriate | somewhat socially inappropriate | socially
  inappropriate | very socially inappropriate", while the article's key gives "somewhat" the
  outer scores (+-2/3) and the plain labels the inner ones (+-1/3). Which interior heading each
  stored score came from therefore cannot be determined, and printing the headings would assert
  one reading; the two ends are the same under both.
- STUDY 1 SURVEY ITEM: "Please indicate the degree to which you decided intuitively vs.
  deliberatively while choosing how many tokens to contribute to [withdraw from] the group
  project.", after the survey's opening screen text; 1 "Very intuitively" to 4 "Very
  deliberatively" (the article: "a 4-point scale ranging from very intuitively (1) to very
  deliberatively (4)"; its means TP 2.23, TD 2.32, NTL 2.29 are reproduced in the tests).
- STUDY 2 MANIPULATION CHECK: the announcement ("You are still in Part B. ...") then the screen's
  question and its two statements, 'I decided based on my "gut reaction".' and 'I did not have
  time to think through my decision.', 1 "Strongly disagree" to 5 "Strongly agree", 3 "Neither
  agree nor disagree" (the printout numbers the columns 1-5). Presented in random order (article),
  so the same order clause; 'Report only your rating for the statement that begins "I decided
  based on my".' / '... "I did not have time".' Deposit columns Study2_ManCheck_Q2_Gut and
  Study2_ManCheck_Q1_Time (Readme); the article's means (time TP 3.37, TD 1.55; gut TP 4.06, TD
  3.76) are reproduced in the tests.
WORDS ADDED, the only ones: the three "Report only ..." forms and the order clauses quoted above.
NOT BUILT, with their cost in rows:
- the two understanding questions ("What level of contribution by you (in tokens) earns the most
  money for you personally? / for the group as a whole?"): comprehension checks with correct
  answers recoverable from the instructions (CONVENTIONS, "Attention and recall checks are not
  outcomes"; the article scores them correct or not). 2 x 3,653 = 7,306 rows.
- Study 2's CRT (three free-text numeric answers in pence, minutes, days, with no range) and its
  repeat 1.5 years later outside the experiment: a test with correct answers, not a response to
  the game. Study 2's survey items about the time-limit screen are not in the deposit.
SAMPLE: everyone in the deposit, as the authors analyse them ("We include all non-compliant
participants"; the do-file drops nobody; the 153 incomplete submissions are not deposited).
Study 1 2,056 x 17 = 34,952 rows; Study 2 1,597 x 15 = 23,955 rows. Ids: the deposit's ID
(1-3,653, unique), prefixed s1_/s2_.

PERSONA. Age (years, 18-75) and gender ("Female", "Male", "Other" as the survey offered them),
plus two survey answers about the person's history, asked after the game, which the condition
could not change: participated_in_public_goods_experiment ("Prior to today's study, have you ever
participated in any online or laboratory experiment on the Public Goods game?") and
knew_public_goods_game ("... did you know about the Public Goods game (e.g., from a university
course)?"), 1 Yes / 0 No in the deposit (the article's 89.9% and 89.2% with neither are
reproduced). Education was asked as free text and is not in the deposit.

INDEPENDENT REFERENCE. The Supplementary Information prints per-condition means and the article
prints Ns, shares and manipulation-check means; the tests recompute them from the BUILT rows
(converting M answers back to the authors' contribution terms): Study 1 contributions NTL P 6.58,
M 6.12; time-limited P 6.73, M 6.01, TP 6.31, TD 6.43; expectations NTL P 5.78, M 4.93; Study 2
contributions P-TP 6.56, P-TD 6.56, M-TP 5.84, M-TD 6.43; appropriateness P 0 -0.733, M full
withdrawal -0.496, P 5 0.386, M 5 0.318, P 10 0.724, M none 0.622; free riders 3.1% and 3.0%;
N 2,056 and 1,597; female 75.2% and 65.0%; mean age 36.6 and 34.2.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_euw9d"
RAW = REPO / "data" / "raw" / STUDY_ID
RECIPES = REPO / "recipes"
STEM = "Isler et al Contextualized Strong Reciprocity"
XLSX = RAW / f"{STEM} RAW DATA 2 June 2021.xlsx"
KEY_FILE = RAW / "deposit_variable_key.txt"
PAPER_XML = RAW / "paper.xml"
LICENCE = (
    "CC BY 4.0: the OSF node euw9d's licence ('CC-By Attribution 4.0 International', read from "
    "the OSF API 28 Dec 2026)."
)
PAPER = (
    "Isler O, Gächter S, Maule AJ & Starmer C (2021), 'Contextualised strong reciprocity "
    "explains selfless cooperation despite selfish intuitions and weak social heuristics', "
    "Scientific Reports 11:13868, doi:10.1038/s41598-021-93412-4; OSF euw9d."
)
_TYPO = {
    "\xa0": " ",
    "’": "'",
    "‘": "'",
    "“": '"',
    "”": '"',
    "–": "-",
    "—": "-",
    "ﬁ": "fi",
}

# ---------------------------------------------------------------------------
# The screens, paragraph by paragraph, as the printouts show them
# ---------------------------------------------------------------------------

OVERVIEW = [
    "Welcome",
    "Thank you for agreeing to participate in this study.",
    "You will receive 50 pence for completing the study, and you will have the opportunity to "
    "earn additional money.",
    "The study consists of different parts. After you complete the study, one of the parts will "
    "be randomly selected to determine your additional earnings.",
    "You will finally complete a brief questionnaire.",
    "You cannot participate in this study more than once.",
]
INST_OPEN = [
    "Instructions",
    "Please carefully read all of the instructions below before moving on.",
    "You have been randomly assigned to interact with 3 other people. All of you receive this "
    "same set of instructions.",
]
REVIEW = {
    "P": [
        "At the end of the interaction, each 10 pence token contributed to the group project "
        "will increase the value of the project by 20 pence, which will then be split evenly "
        "between the four of you. Thus, for every token contributed to the group project, each "
        "group member receives 5 pence.",
        "For example, if everyone keeps 10 tokens for oneself, then the value of the project "
        "would be zero and total earnings from the interaction for each person would be 100 "
        "pence.",
        "If everyone contributes 10 tokens to the project, then the value of the project would "
        "be 800 pence and each of you will earn 200 pence in total.",
        "But if everyone else contributes 10 tokens to the project, while you keep 10 tokens for "
        "yourself, you will earn 250 pence, while the others will earn only 150 pence. That is "
        "because for every token you contribute to the project, you get only 5 pence back.",
    ],
    "M": [
        "At the end of the interaction, each 10 pence token left in the group project will "
        "increase the value of the project by 20 pence, which will then be split evenly between "
        "the four of you. Thus, for every token left in the group project, each group member "
        "receives 5 pence.",
        "For example, if everyone leaves 10 tokens in the project, then the value of the project "
        "would be 800 pence and total earnings from the interaction for each person would be 200 "
        "pence.",
        "If everyone withdraws 10 tokens for themselves, then the value of the project would be "
        "zero and each of you will earn 100 pence in total.",
        "But if everyone else leaves 10 tokens in the project, while you withdraw 10 tokens for "
        "yourself, you will earn 250 pence, while the others will earn only 150 pence. That is "
        "because for every token you leave in the project, you get only 5 pence back.",
    ],
}
INST_REST = {
    "P": [
        "Each person in your group is given 10 tokens worth 100 pence in total (1 token = 10 "
        "pence).",
        "You must each decide how many of these 10 tokens to contribute to a group project and "
        "how many to keep for yourself.",
        *REVIEW["P"],
        "Once you and the other people have chosen how many tokens to contribute to the group "
        "project, the interaction is over.",
    ],
    "M": [
        "There are 40 tokens in a group project worth 400 pence in total (1 token = 10 pence).",
        "You must each decide how many of these tokens, up to a maximum of 10, to withdraw for "
        "yourself and how many to leave in the group project.",
        *REVIEW["M"],
        "Once you and the other people have chosen how many tokens to withdraw from the group "
        "project, the interaction is over.",
    ],
}
INST_BLOCK = {"P": "Give Inst", "M": "Take Inst"}
FRAME = {"P": "Give", "M": "Take"}
DECISION_Q = {
    "P": "How many tokens do you wish to contribute to the group project?",
    "M": "How many tokens do you wish to withdraw from the group project?",
}
BELIEF_Q = {
    "P": "What is the average number of tokens contributed by the other people in your group?",
    "M": "What is the average number of tokens withdrawn by the other people in your group?",
}


def part_a_intro(limit: str, seconds: int) -> list[str]:
    if limit == "N":
        return ["Part A", "Part A will now begin.", "Please continue."]
    head = ["Part A", "Please continue reading now.", "The next screen will appear very soon."]
    if limit == "P":
        return [
            *head,
            f"On the next screen, you will need to submit your decision in less than {seconds} "
            "seconds in order to be eligible for any payments.",
            f"If you take more than {seconds} seconds to submit your decision, then you will not "
            "get paid.",
        ]
    return [
        *head,
        f"On the next screen, you will need to think for more than {seconds} seconds before "
        "submitting your decision in order to be eligible for any payments.",
        f"If you submit your decision in less than {seconds} seconds, then you will not get paid.",
    ]


def prompt(limit: str, seconds: int) -> list[str]:
    """The line a time-limited decision (and belief) screen opens with."""
    if limit == "N":
        return []
    if limit == "P":
        return [f"Please be quick. You must submit your decision in less than {seconds} seconds!"]
    return [
        "Please carefully consider your decision.\nYou must think for more than "
        f"{seconds} seconds before submitting your decision."
    ]


def belief_intro(limit: str, seconds: int) -> list[str]:
    estimate = "You will next be asked to make an estimation (rounded to the nearest whole number)."
    if limit == "N":
        return [
            "Part B",
            "You have competed Part A. Please continue reading.",
            estimate,
            "The question has a correct answer. You will receive 50 pence if your estimate is "
            "correct.",
            "If your estimate is wrong, then you will not get paid for this question.",
        ]
    head = ["Part B", "You have competed Part A.", "Please continue reading now.", estimate]
    soon = "The question will appear very soon."
    if limit == "P":
        return [
            *head,
            soon,
            "The question has a correct answer. You will receive 50 pence if your estimate is "
            f"correct and if you answer in less than {seconds} seconds.",
            f"If your estimate is wrong or if you answer in more than {seconds} seconds, then you "
            "will not get paid for this question.",
        ]
    return [
        *head,
        soon,
        "The question has a correct answer. You will receive 50 pence if your estimate is correct "
        f"and if you answer after thinking for more than {seconds} seconds.",
        f"If your estimate is wrong or if you submit your answer in less than {seconds} seconds, "
        "then you will not get paid for this question.",
    ]


def table_text(d: str) -> list[str]:
    """Part C, ascending block, above the lines."""
    if d == "P":
        return [
            "Part C",
            "You and the other three people from Part A will interact again as a group in Part C. "
            "Tasks in Part A and Part C are the same with one exception: The level of "
            "contribution to the project by the other people in your group will be exactly the "
            "same in Part C as it was in Part A.",
            "In Part C, you must decide how many of 10 tokens to contribute to the group project "
            "for each possible average level of contribution that the other people in your group "
            "could have made in Part A. The outcome of Part C depends on what you will choose in "
            "Part C and what the other people in your group have actually chosen in Part A.",
            "The relationship between contributions to the group project and earnings is exactly "
            "the same as in Part A, which you can review at the bottom of the screen if you want "
            "to.",
            "Each possible average level of contribution by the other people in your group is "
            "stated on the left side of the sliders (rounded to the nearest whole number). Using "
            'the sliders below, please fill in the "Contribution Table" by indicating how many '
            "tokens you want to contribute to the project for each possible average contribution "
            "level of the other people in your group. Choices you make on a slider will be shown "
            "on the right side of the slider. Once you have made an entry for all eleven sliders, "
            'click the "SUBMIT" button at the end of the screen.',
            "Contribution Table",
            "How many tokens do you want to contribute to the group project if the other people in "
            "your group have on average contributed...",
        ]
    return [
        "Part C",
        "You and the other three people from Part A will interact again as a group in Part C. "
        "Tasks in Part A and Part C are the same with one exception: The level of withdrawal "
        "from the project by the other people in your group will be exactly the same in Part C "
        "as it was in Part A.",
        "In Part C, you must decide how many tokens, up to a maximum of 10, to withdraw from the "
        "group project for each possible level of withdrawal that the other people in your group "
        "could have made in Part A. The outcome of Part C depends on what you will choose in Part "
        "C and what the other people in your group have actually chosen in Part A.",
        "The relationship between withdrawals from the group project and earnings is exactly the "
        "same as in Part A, which you can review at the bottom of the screen if you want to.",
        "Each possible average level of withdrawal by the other people in your group is stated "
        "on the left side of the sliders (rounded to the nearest whole number). Using the sliders "
        'below, please fill in the "Withdrawal Table" by indicating how many tokens you want to '
        "withdraw from the project for each possible average withdrawal level of the other "
        "people in your group. Choices you make on a slider will be shown on the right side of "
        'the slider. Once you have made an entry using all eleven sliders, click the "SUBMIT" '
        "button at the end of the screen.",
        "Withdrawal Table",
        "How many tokens do you want to withdraw from the group project if the other people in "
        "your group have on average withdrawn...",
    ]


LINES = [f"{j} token" if j == 1 else f"{j} tokens" for j in range(11)]
# The descending block's one other difference, per dilemma (asserted against the PDF).
TABLE_DESC_SWAP = {"P": ("for all eleven sliders", "using all eleven sliders"), "M": None}


def norms_text(d: str) -> list[str]:
    verb = "contributed to" if d == "P" else "withdrawn from"
    return [
        "Part D",
        "Here we ask you to state your opinion on whether most people would agree that certain "
        'actions constitute "socially appropriate" behavior, in other words, whether these '
        'actions are "ethical", "right" or "consistent with moral or proper social behavior."',
        "How socially appropriate or socially inappropriate do you think would most people find "
        f"the following possible actions regarding the number of tokens {verb} the project by "
        "someone who is in exactly the same decision situation that you were in Part A?",
        "At the end of the study, we will randomly select one of the three possible actions below "
        f"(0, 5 or 10 tokens {verb} the project). You will earn 100 pence if your opinion of this "
        "action matches that of a randomly selected participant in this study and zero otherwise.",
    ]


def norms_swap(d: str) -> tuple[str, str]:
    verb = "contributed to" if d == "P" else "withdrawn from"
    return (f"(0, 5 or 10 tokens {verb} the project)", f"(10, 5 or 0 tokens {verb} the project)")


NORM_LEVELS = [0, 5, 10]


def norm_line(d: str, j: int) -> str:
    verb = "contributing" if d == "P" else "withdrawing"
    return f"Most people would agree that {verb} {j} tokens is..."


SURVEY_OPEN = [
    "Survey",
    "You have completed the decision-making part of the study. We are now going to ask you a "
    "series of survey questions. Please answer all of the questions.",
    "Your answers will be kept strictly anonymous and will have no effect on your earnings.",
]


def intuitive_q(d: str) -> str:
    verb = "contribute to" if d == "P" else "withdraw from"
    return (
        "Please indicate the degree to which you decided intuitively vs. deliberatively while "
        f"choosing how many tokens to {verb} the group project."
    )


MANIP_INTRO = [
    "You are still in Part B.",
    "You will next be rating various statements at your own pace.",
    "Your ratings will not affect your earnings.",
]


def manip_q(d: str) -> str:
    verb = "contribute to" if d == "P" else "withdraw from"
    return (
        "Please indicate how much you agree with the following statements about your decision "
        f"regarding how many tokens to {verb} the group project."
    )


STATEMENTS = [
    ("gut", 'I decided based on my "gut reaction".', "I decided based on my"),
    ("time", "I did not have time to think through my decision.", "I did not have time"),
]

# ---------------------------------------------------------------------------
# The studies
# ---------------------------------------------------------------------------

LIMIT_LEVEL = {("N", 10): "none", ("P", 10): "pressure_10s", ("D", 10): "delay_10s"}
LIMIT_LEVEL[("P", 5)] = "pressure_5s"
DILEMMA_LEVEL = {"P": "provision", "M": "maintenance"}


@dataclass(frozen=True)
class Study:
    name: str
    number: int
    pdf_name: str
    arms: tuple[tuple[str, str], ...]  # (dilemma, time limit), in condition_num order
    pressure_seconds: int
    n: int
    month: str

    @property
    def pdf(self) -> Path:
        return RAW / self.pdf_name

    @property
    def pdf_copy(self) -> Path:
        """The printout under a name without spaces, which --prep writes and the notes cite: the
        recipe's YAML folds long lines at spaces, and a path broken across lines is not found
        by the reviewers, who are handed the files a recipe cites."""
        return RAW / f"experiment{self.number}_materials.pdf"

    @property
    def data_file(self) -> str:
        return f"{STUDY_ID}_{self.name}.csv"

    def seconds(self, limit: str) -> int:
        return self.pressure_seconds if limit == "P" else 10

    def suffix(self, limit: str) -> str:
        """The printout's block-name suffix for a time limit."""
        if self.number == 2 and limit == "P":
            return "TP 5"
        return {"N": "NT", "P": "TP", "D": "TD"}[limit]


S1 = Study(
    "study1",
    1,
    f"{STEM} EXPERIMENT 1 MATERIALS.pdf",
    (("P", "N"), ("P", "P"), ("P", "D"), ("M", "N"), ("M", "P"), ("M", "D")),
    10,
    2056,
    "September-October 2017",
)
S2 = Study(
    "study2",
    2,
    f"{STEM} EXPERIMENT 2 MATERIALS.pdf",
    (("P", "P"), ("P", "D"), ("M", "P"), ("M", "D")),
    5,
    1597,
    "September 2018",
)
STUDIES = {s.name: s for s in (S1, S2)}


def factors(study: Study, d: str, limit: str) -> dict[str, str]:
    return {
        "dilemma": DILEMMA_LEVEL[d],
        "time_limit": LIMIT_LEVEL[(limit, study.seconds(limit))],
    }


# ---------------------------------------------------------------------------
# Checking the constants against the printouts
# ---------------------------------------------------------------------------


def typo(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return s


def flat(s: str) -> str:
    return re.sub(r"\s+", " ", typo(s)).strip()


_NOISE = re.compile(
    r"^(\d+/\d+/\d{4}|Qualtrics Survey Software|https://eu\.qualtrics\.com/.*|\d+/26|\d+/2\d"
    r"|These page timer metrics will not be displayed to the recipient\.|First Click: .*"
    r"|Last Click: .*|Page Submit: .*|Click Count: .*)$"
)


@cache
def pdf_lines(study: Study) -> tuple[str, ...]:
    out = subprocess.run(
        ["pdftotext", str(study.pdf), "-"], capture_output=True, text=True, check=True
    ).stdout
    lines = [ln.strip() for ln in out.replace("\x0c", "\n").splitlines()]
    return tuple(ln for ln in lines if ln and not _NOISE.match(ln))


BLOCK_ORDER = {
    "study1": [
        "Overview", "Slider", "Slider Repeat", "Give Inst", "A Cont NT Intro", "A Cont Give NT",
        "B Intro Belief NT", "B Belief Give NT", "B Intro Und NT", "B Und Give",
        "Part B Complete", "C Attitudes Give 0-10", "C Attitudes Give 10-0", "Part C Complete G",
        "D Norms Give 0-10", "D Norms Give 10-0", "Take Inst", "A Cont Take NT",
        "B Belief Take NT", "B Und Take", "C Attitudes Take 0-10", "C Attitudes Take 10-0",
        "Part C Complete T", "D Norms Take 0-10", "D Norms Take 10-0", "A Intro Cont TP",
        "A Cont Give TP", "B Intro Belief TP", "B Belief Give TP", "B Intro Und TPTD",
        "A Cont Take TP", "B Belief Take TP", "A Intro Cont TD", "A Cont Give TD",
        "B Intro Belief TD", "B Belief Give TD", "A Cont Take TD", "B Belief Take TD", "Survey",
        "Optional Feedback",
    ],
    "study2": [
        "Overview", "Slider", "Give Inst", "A Intro Cont TP 5", "A Cont Give TP 5",
        "B Intro Belief TP 5", "B Belief Give TP 5", "B Intro Manipulation Check TPTD",
        "B Manipulation Check Give", "B Und Intro TPTD", "B Und Give", "Part B Complete",
        "C Attitudes Give 0-10", "C Attitudes Give 10-0", "Part C Complete", "A Intro Cont TD",
        "A Cont Give TD", "B Intro Belief TD", "B Belief Give TD", "Take Inst",
        "A Cont Take TP 5", "B Belief Take TP 5", "B Manipulation Check Take", "B Und Take",
        "C Attitudes Take 0-10", "C Attitudes Take 10-0", "A Cont Take TD", "B Belief Take TD",
        "D CRT Intro", "Survey", "Optional Feedback",
    ],
}  # fmt: skip


@cache
def blocks(study: Study) -> dict[str, str]:
    """Each named Qualtrics block's text, flattened, found in printout order."""
    lines = pdf_lines(study)
    names = BLOCK_ORDER[study.name]
    starts: list[int] = []
    pos = 0
    for name in names:
        i = lines.index(name, pos)
        starts.append(i)
        pos = i + 1
    starts.append(len(lines))
    return {
        name: flat(" ".join(lines[starts[k] + 1 : starts[k + 1]])) for k, name in enumerate(names)
    }


def on_screen(study: Study, block: str, paras: list[str], contiguous: bool = True) -> None:
    """Every paragraph sits in the named block (and, if contiguous, all of them in order)."""
    text = blocks(study)[block]
    for p in paras:
        assert flat(p) in text, (study.name, block, p[:60])
    if contiguous:
        assert flat(" ".join(paras)) in text, (study.name, block, "order")


def lines_on_screen(study: Study, block: str, lines: list[str]) -> None:
    """The slider lines in this order. The sliders' axis numbers ("0", "10") fall between the
    lines in reading order wherever the layout puts them, so a bare 0 or 10 not followed by
    "token(s)" is set aside first."""
    text = re.sub(r"\b(?:0|10) (?!tokens?\b)", "", blocks(study)[block])
    assert flat(" ".join(lines)) in text, (study.name, block, "lines")


def time_block(study: Study, kind: str, d: str | None, limit: str) -> str:
    sfx = study.suffix(limit)
    if kind == "intro":
        return "A Cont NT Intro" if limit == "N" else f"A Intro Cont {sfx}"
    if kind == "decision":
        return f"A Cont {FRAME[d or 'P']} {sfx}"
    if kind == "belief_intro":
        return f"B Intro Belief {sfx}"
    return f"B Belief {FRAME[d or 'P']} {sfx}"


def check_instrument(study: Study) -> None:
    on_screen(study, "Overview", OVERVIEW)
    for d in ("P", "M"):
        on_screen(study, INST_BLOCK[d], INST_OPEN + INST_REST[d])
    for d, limit in study.arms:
        s = study.seconds(limit)
        on_screen(study, time_block(study, "intro", d, limit), part_a_intro(limit, s))
        on_screen(
            study, time_block(study, "decision", d, limit), [*prompt(limit, s), DECISION_Q[d]]
        )
        on_screen(study, time_block(study, "belief_intro", d, limit), belief_intro(limit, s))
        on_screen(study, time_block(study, "belief", d, limit), [*prompt(limit, s), BELIEF_Q[d]])
    for d in ("P", "M"):
        asc = f"C Attitudes {FRAME[d]} 0-10"
        desc = f"C Attitudes {FRAME[d]} 10-0"
        on_screen(study, asc, table_text(d))
        lines_on_screen(study, asc, LINES)
        on_screen(study, asc, ["Review", *REVIEW[d]])
        on_screen(study, desc, table_desc(d))
        lines_on_screen(study, desc, LINES[::-1])
        on_screen(study, desc, ["Review", *REVIEW[d]])
        if study is S1:
            on_screen(study, f"D Norms {FRAME[d]} 0-10", norms_text(d))
            on_screen(study, f"D Norms {FRAME[d]} 0-10", [norm_line(d, j) for j in NORM_LEVELS])
            a, b = norms_swap(d)
            on_screen(study, f"D Norms {FRAME[d]} 10-0", [t.replace(a, b) for t in norms_text(d)])
            on_screen(
                study,
                f"D Norms {FRAME[d]} 10-0",
                [norm_line(d, j) for j in NORM_LEVELS[::-1]],
                contiguous=False,
            )
            on_screen(study, "Survey", [*SURVEY_OPEN, intuitive_q(d)], contiguous=False)
            on_screen(study, "Survey", SURVEY_OPEN)
            on_screen(
                study,
                "Survey",
                [intuitive_q(d), "Very intuitively", "Very deliberatively"],
                contiguous=False,
            )
        else:
            on_screen(study, "B Intro Manipulation Check TPTD", MANIP_INTRO)
            block = f"B Manipulation Check {FRAME[d]}"
            on_screen(study, block, [manip_q(d)])
            on_screen(study, block, [s for _, s, _ in STATEMENTS])
            # The column headings, numbered 1-5. Reading order loses the Give block's last two
            # (the page image and pdftotext -layout show all five), so the Take block's are read.
            heads = "Strongly disagree 1 Somewhat disagree 2 Neither agree nor disagree 3"
            assert heads in blocks(study)[block], block
        heads = "Neither agree nor disagree 3 Somewhat agree 4 Strongly agree 5"
        if study is S2:
            assert heads in blocks(study)["B Manipulation Check Take"]


def table_desc(d: str) -> list[str]:
    """The descending block's text above the lines: the ascending one with its one swap."""
    swap = TABLE_DESC_SWAP[d]
    if swap is None:
        return table_text(d)
    a, b = swap
    paras = table_text(d)
    assert sum(p.count(a) for p in paras) == 1, a
    return [p.replace(a, b) for p in paras]


# ---------------------------------------------------------------------------
# Condition and outcome texts
# ---------------------------------------------------------------------------


def join(paras: list[str]) -> str:
    return "\n\n".join(paras)


SHARED = join(OVERVIEW + INST_OPEN)


def arm_text(study: Study, d: str, limit: str) -> str:
    s = study.seconds(limit)
    return join(INST_REST[d] + part_a_intro(limit, s) + prompt(limit, s))


def order_clause(what: str, swap: tuple[str, str] | None) -> str:
    text = f"(These {what} were shown in this order or in the reverse order, at random."
    if swap is not None:
        a, b = swap
        text += f' With the reverse order, the screen read "{b}" where it reads "{a}" here.'
    return text + ")"


def questions(study: Study, d: str, limit: str) -> list[tuple[str, str]]:
    """(var, question) for every outcome, in task order, as this arm's screens read."""
    s = study.seconds(limit)
    out: list[tuple[str, str]] = [
        ("decision", DECISION_Q[d]),
        ("belief", join(belief_intro(limit, s) + prompt(limit, s) + [BELIEF_Q[d]])),
    ]
    table_body = join(table_text(d)) + "\n\n" + "\n".join(LINES)
    table_tail = join([order_clause("eleven lines", TABLE_DESC_SWAP[d]), "Review", *REVIEW[d]])
    table = [
        (
            f"table_{j}",
            f'{table_body}\n\n{table_tail}\n\nReport only your entry on the line "{line}".',
        )
        for j, line in enumerate(LINES)
    ]
    if study is S1:
        out += table
        norms_body = join(norms_text(d)) + "\n\n" + "\n".join(norm_line(d, j) for j in NORM_LEVELS)
        clause = order_clause("three lines", norms_swap(d))
        for j in NORM_LEVELS:
            out.append(
                (
                    f"appropriate_{j}",
                    f'{norms_body}\n\n{clause}\n\nReport only your rating for "{norm_line(d, j)}"',
                )
            )
        out.append(("intuitive", join([*SURVEY_OPEN, intuitive_q(d)])))
    else:
        body = join([*MANIP_INTRO, manip_q(d)]) + "\n\n" + "\n".join(s for _, s, _ in STATEMENTS)
        clause = order_clause("two statements", None)
        for key, _, opening in STATEMENTS:
            out.append(
                (
                    f"manip_{key}",
                    f"{body}\n\n{clause}\n\nReport only your rating for the statement that "
                    f'begins "{opening}".',
                )
            )
        out += table
    return out


def scale(var: str) -> dict[str, Any]:
    if var.startswith("appropriate_"):
        return {
            "min": 1,
            "max": 6,
            "min_label": "very socially inappropriate",
            "max_label": "very socially appropriate",
        }
    if var == "intuitive":
        return {
            "min": 1,
            "max": 4,
            "min_label": "Very intuitively",
            "max_label": "Very deliberatively",
        }
    if var.startswith("manip_"):
        return {
            "min": 1,
            "max": 5,
            "min_label": "Strongly disagree",
            "max_label": "Strongly agree",
            "mid_label": "Neither agree nor disagree",
        }
    return {"min": 0, "max": 10}


# ---------------------------------------------------------------------------
# The coded data
# ---------------------------------------------------------------------------

APPROPRIATE_CODE = {-3: 1, -2: 2, -1: 3, 1: 4, 2: 5, 3: 6}  # thirds of a point -> code
YES_NO = {1: "Yes", 0: "No"}
GENDER = ("Female", "Male", "Other")
PRIOR_LAB = "participated_in_public_goods_experiment"
PRIOR_COURSE = "knew_public_goods_game"


@cache
def deposit() -> pd.DataFrame:
    df = pd.read_excel(XLSX, sheet_name="Data")
    assert len(df) == 3653 and df["ID"].is_unique, len(df)
    return df


FLIP = {k: 10 - k for k in range(11)}
THIRDS = "appropriateness_{}N_thirds"


def column(d: str, var: str) -> tuple[str, dict[int, int] | None]:
    """The deposit column holding this dilemma's answer to a task, and the recode it needs.

    The deposit stores every Maintenance answer as tokens LEFT in the project, and indexes the
    table and the appropriateness items by the others' (or the action's) contribution (Readme).
    So a Maintenance row reads the mirrored column and recodes k -> 10 - k back to tokens
    withdrawn, its own answer; the appropriateness codes are the same in both dilemmas.
    """
    m = d == "M"
    if var == "decision":
        return "Cooperation", FLIP if m else None
    if var == "belief":
        return "Expectation", FLIP if m else None
    if var.startswith("table_"):
        j = int(var.split("_")[1])
        return f"Attitude_{10 - j if m else j}", FLIP if m else None
    if var.startswith("appropriate_"):
        j = int(var.split("_")[1])
        return THIRDS.format(10 - j if m else j), None
    return {
        "intuitive": "Study1_ManCheck",
        "manip_gut": "Study2_ManCheck_Q2_Gut",
        "manip_time": "Study2_ManCheck_Q1_Time",
    }[var], None


def prep(study: Study) -> pd.DataFrame:
    """One row per person: id, arm, the deposit's answer columns as stored, the persona.

    The only change to an answer is the appropriateness score, stored as -1, -2/3, -1/3, 1/3,
    2/3, 1 (floats), written as a whole number of thirds (-3 .. 3) so the recipe can code it.
    """
    df = deposit()
    df = df[df["Study"] == study.number].reset_index(drop=True)
    assert len(df) == study.n, len(df)
    keys = list(zip(df["Dilemma"], df["Tlimit"], strict=True))
    arm_of = {arm: i for i, arm in enumerate(study.arms)}
    assert set(keys) == set(arm_of), set(keys)
    out = pd.DataFrame(
        {"pid": [f"s{study.number}_{i}" for i in df["ID"]], "arm": [arm_of[k] for k in keys]}
    )
    for col in ["Cooperation", "Expectation", *(f"Attitude_{k}" for k in range(11))]:
        assert df[col].between(0, 10).all() and (df[col] == df[col].round()).all(), col
        out[col] = df[col].astype(int).values
    if study is S1:
        for j in NORM_LEVELS:
            thirds = df[f"appropriateness_{j}N"] * 3
            assert ((thirds - thirds.round()).abs() < 1e-5).all()
            thirds = thirds.round().astype(int)
            assert thirds.isin(list(APPROPRIATE_CODE)).all()
            out[THIRDS.format(j)] = thirds.values
        mc = df["Study1_ManCheck"]
        assert mc.isin([1, 2, 3, 4]).all()
        out["Study1_ManCheck"] = mc.astype(int).values
    else:
        for col in ("Study2_ManCheck_Q2_Gut", "Study2_ManCheck_Q1_Time"):
            assert df[col].isin([1, 2, 3, 4, 5]).all(), col
            out[col] = df[col].astype(int).values
        assert df["appropriateness_0N"].isna().all() and df["Study1_ManCheck"].isna().all()
    assert df["Age"].between(18, 100).all()
    out["age"] = df["Age"].astype(int).values
    assert df["Gender"].isin(GENDER).all()
    out["gender"] = df["Gender"].values
    for field, col in ((PRIOR_LAB, "PGG_Lab_Experience"), (PRIOR_COURSE, "PGG_Course_Experience")):
        assert df[col].isin(list(YES_NO)).all(), col
        out[field] = df[col].map(YES_NO).values
    return out


def write_key() -> None:
    """The deposit's Readme sheet and the article's Methods paragraphs on the measures,
    word-for-word, for the reviewers (who are handed the files a recipe cites)."""
    readme = pd.read_excel(XLSX, sheet_name="Readme", header=None)
    lines = [
        " | ".join(str(v) for v in row if pd.notna(v)) for row in readme.itertuples(index=False)
    ]
    xml = PAPER_XML.read_text(encoding="utf-8")
    paras = [flat(re.sub(r"<[^>]+>", "", p)) for p in re.findall(r"<p[ >].*?</p>", xml, flags=re.S)]
    wanted = ("Prolific", "Social appropriateness was measured", "4-point scale",
              "5-point scale", "We recode all withdrawal", "preference elicitation task")  # fmt: skip
    picked = [p for p in paras if any(w in p for w in wanted)]
    assert len(picked) >= len(wanted), len(picked)
    KEY_FILE.write_text(
        "The deposit's Readme sheet (Isler et al Contextualized Strong Reciprocity RAW DATA 2 June "
        "2021.xlsx), word-for-word:\n\n"
        + "\n".join(lines)
        + "\n\nThe article's Methods (Scientific Reports 11:13868, Europe PMC PMC8260766), the "
        "paragraphs on the sample and the measures, word-for-word:\n\n" + "\n\n".join(picked) + "\n"
    )


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLES = {
    "study1": (
        "A one-shot four-person public goods game framed as contributing tokens to a group "
        "project or withdrawing them from it, decided in under 10 seconds, after at least 10, or "
        "with no limit; with beliefs, a conditional-contribution table and appropriateness "
        "ratings (Study 1, UK Prolific, 2017)"
    ),
    "study2": (
        "A one-shot four-person public goods game framed as contributing tokens to a group "
        "project or withdrawing them from it, decided in under 5 seconds or after at least 10; "
        "with beliefs, a manipulation check and a conditional-contribution table (Study 2, UK "
        "Prolific, 2018)"
    ),
}
ON_SCREEN_RANDOM = (
    "The Instructions screen's own words in both dilemmas, 'You have been randomly assigned to "
    "interact with 3 other people.' (shared_context): the grouping every player was told about, "
    "not the dilemma or the time limit, which are the arm."
)


def notes(study: Study) -> str:
    n_out = 17 if study is S1 else 15
    rows = study.n * n_out
    later = (
        "Part D's three appropriateness ratings (an ordered six-point scale, 1 very socially "
        "inappropriate to 6 very socially appropriate; the screen's interior column headings "
        "left out because the article's key and the screen's order disagree on which interior "
        "score each heading carried), and the survey's 1-4 intuitive-deliberative item"
        if study is S1
        else "the two manipulation-check statements (1 Strongly disagree to 5 Strongly agree)"
    )
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_euw9d.py; every judgement is in its docstring. "
        f"Study {study.number}, Prolific, UK residents, {study.month}, {study.n:,} people, all "
        f"kept (the authors include everyone), {n_out} outcomes each, {rows:,} rows. Arms: the "
        "dilemma (Provision: contribute up to 10 of your tokens; Maintenance: withdraw up to 10 "
        "of the project's 40) crossed with the time limit on the Part A decision and the Part B "
        "belief. The instrument is the Qualtrics printout, "
        f"data/raw/osf_euw9d/{study.pdf_copy.name} (a byte copy of the deposit's Experiment "
        f"{study.number} materials printout); every screen's text is asserted against it. The "
        "condition is the "
        "Overview and Instructions screens, the Part A announcement and the decision screen's "
        "time prompt, word-for-word. Outcomes in each dilemma's own terms. The deposit stores "
        "Maintenance answers as tokens left in the project and indexes the table and the ratings "
        "by contribution, so each Maintenance cell reads the mirrored column and recodes k -> "
        "10 - k (item overrides) back to the tokens withdrawn it asked about. Outcomes: the "
        "Part A decision, the belief (with its announcement screen), the eleven lines of the "
        f"Part C table (strategy method), {later}. WORDS ADDED, the only ones: 'Report only your "
        "entry on the line \"<line>\".', 'Report only your rating for \"<line>\"', 'Report only "
        'your rating for the statement that begins "<opening>".\', and the order clause after '
        "each multi-line screen, '(These <n> lines were shown in this order or in the reverse "
        "order, at random.)', with, where the reverse block also worded one phrase differently, "
        '\'With the reverse order, the screen read "<b>" where it reads "<a>" here.\'. Not '
        "built: the two understanding questions (comprehension checks with correct answers, "
        f"{study.n * 2:,} rows)"
        + ("" if study is S1 else ", the CRT (free-text test answers)")
        + ". Persona: age, gender (Female, Male, Other), and whether the person had taken part "
        "in, or knew of, a public goods game experiment before (Yes/No). The deposit's variable "
        "key and the article's Methods paragraphs: data/raw/osf_euw9d/deposit_variable_key.txt."
    )


def recipe(study: Study) -> dict[str, Any]:
    check_instrument(study)
    base = questions(study, *study.arms[0])
    arms = []
    for i, (d, limit) in enumerate(study.arms):
        arm: dict[str, Any] = {
            "raw_values": {"arm": i},
            "condition_num": i,
            "factors": factors(study, d, limit),
            "text": arm_text(study, d, limit),
        }
        mine = questions(study, d, limit)
        assert [v for v, _ in mine] == [v for v, _ in base]
        items: dict[int, dict[str, Any]] = {}
        for t, ((var, q), (_, q0)) in enumerate(zip(mine, base, strict=True)):
            cell: dict[str, Any] = {}
            col, flip = column(d, var)
            if col != column("P", var)[0]:
                cell["outcome_var"] = col
            if flip is not None:
                cell["response_recode"] = flip
            if q != q0:
                cell["outcome_question"] = q
            if cell:
                items[t] = cell
        if items:
            arm["items"] = items
        arms.append(arm)
    outcomes = []
    for t, (var, q) in enumerate(base):
        col, flip = column("P", var)
        assert flip is None
        outcome: dict[str, Any] = {"var": col, "task_num": t, "question": q, "scale": scale(var)}
        if var.startswith("appropriate_"):
            outcome["response_recode"] = APPROPRIATE_CODE
        outcomes.append(outcome)
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": study.name,
        "title": TITLES[study.name],
        "data_file": study.data_file,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(study),
        "condition": {
            "source_vars": ["arm"],
            "shared_context": SHARED,
            "factors": ["dilemma", "time_limit"],
            "on_screen_construction": {"randomly assigned": ON_SCREEN_RANDOM},
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(11)},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "gender": "gender",
            PRIOR_LAB: PRIOR_LAB,
            PRIOR_COURSE: PRIOR_COURSE,
        },
    }


def recipe_path(study: Study) -> Path:
    return RECIPES / f"{STUDY_ID}_{study.name}.yaml"


def render(study: Study) -> str:
    return yaml.safe_dump(recipe(study), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data, write the key")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for study in STUDIES.values():
            path = RAW / study.data_file
            prep(study).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        for study in STUDIES.values():
            shutil.copyfile(study.pdf, study.pdf_copy)
            print(f"wrote {study.pdf_copy.relative_to(REPO)}")
        write_key()
        print(f"wrote {KEY_FILE.relative_to(REPO)}")
        return 0
    bad = 0
    for study in STUDIES.values():
        path, text = recipe_path(study), render(study)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            bad += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
