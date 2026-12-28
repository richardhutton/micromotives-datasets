#!/usr/bin/env python3
"""Write recipes/reshare_851498.yaml: choosing among four energy-style tariffs with a pre-selected
default (never the best), in a UEA lab, under four randomised attention treatments.

    uv run python scripts/gen_reshare_851498.py --prep    # check the files, write the coded CSV
    uv run python scripts/gen_reshare_851498.py           # write the recipe
    uv run python scripts/gen_reshare_851498.py --check   # exit 1 if the recipe differs

UK Data Service ReShare 851498, doi 10.5255/UKDA-SN-851498, "Inattentive Consumers in Markets
for Services" (Sitzia S, Zheng J, Zizzo DJ, University of East Anglia). Paper (the answer key):
Sitzia, Zheng & Zizzo (2015), "Inattentive consumers in markets for services", Theory and
Decision 79: 307-332 (open-access copy, UEA eprint 52021, saved as UEA_eprint_52021.pdf).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

PARTIAL BUILD: FOUR-TARIFF TASKS ONLY (12 of 36 tasks). Decided 28 Dec 2026 (coordinator, for
rich). Why the rest is out is under EXCLUDED below.

FILES (data/raw/reshare_851498/, gitignored)
  "1. Dataset - Inattentive Consumers in Markets for Services - Sitzia, Zhen, Zizzo.xlsx"
        sheet Dataset: 460 people x 36 tasks = 16,560 rows, all three of the authors'
        experiments (12 treatments). Sheet Variables / the .xls: the variable descriptions.
  "Metadata - ... .docx"  the design (the paper's section 2-3 text).
  2014ZhengJPhD.pdf  Jiwei Zheng's UEA PhD thesis (2014, ueaeprints 52072), whose chapter 2 is
        this study and whose appendices are the "online appendix" the paper and deposit cite:
        Appendix D, the experimental instructions (PDF pages 181-188), Table E2, the 144 tariffs
        (PDF pages 195-197), Figures 2.2 and 2.5, screenshots of the tariff screens (PDF pages
        57 and 67). THE AUTHORITY ON EVERY WORD BELOW. Appendix D and Table E2 are read by
        `pdftotext` into thesis_appendix_d.txt and thesis_table_e2.txt (written by --prep);
        the screenshots are images, transcribed here by eye.
  UEA_eprint_52021.pdf, CCP-12-13.pdf  the paper and its 2012 working paper.

LICENCE. UK Data Service End User Licence (ReShare, safeguarded). rich's UKDS permission
(docs/ukds_permission_granted.md, EUL clause 5.5) covers derived rows on his private Hugging
Face repo and RunPod pods; nothing is published. No respondent row was printed while building.

THE DESIGN (paper s.2-3; metadata docx; thesis 2.3-2.5). 160 people (Experiment 2 of the
deposit) in four between-subject treatments, each doing 36 tariff tasks in a random order
(`period` is the order, `task` the task). In each task a default tariff, never the best, is
pre-selected; a person keeps it or switches, within two minutes, then picks how many units to
buy. One task paid at random, about £20 on average. Goods are "Good A" and "Good B" (the paper
models them on electricity and gas; respondents were told only "services such as electricity
and gas"). Treatments (`treatment`; the variables file: "3=Salient; 5=Baseline; 6=Web; 7=Grid";
30, 30, 50, 50 people, asserted):
  Baseline (5): default, search engine, nothing else.
  Web (6): a second computer to browse the web, unpaid.
  Grid (7): a second computer with an unpaid counting task (count the 1s in 0-1 grids).
  Salient (3): the same counting task, on the first screen of every task, beside the default.
The other eight codes (0, 1, 2, 4, 8-11) are Experiments 1 and 3; the variables file does not
name them, so they are not built.

TREATMENT TEXTS, AND A LABEL CONFLICT IN THE THESIS. Appendix D gives one set of instructions
with bracketed per-treatment paragraphs, labelled with the thesis's treatment names. Its brackets
put "At the beginning of each task you will have the chance to do a counting exercise" under DEA
and "You will have the chance to use another computer to do a counting exercise" under DEAD. The
thesis's own prose (s.2.5.1) and figure captions say the opposite: DEA is the counting task on
another screen (Figure 2.4, a photo of two monitors) and DEAD "the key treatment", the grid on
the first screen (Figure 2.5). The labels conflict; the TEXTS do not, since each describes one
mechanic. Each treatment therefore gets the text that describes what it did (ruled 28 Dec 2026):
Salient the "At the beginning of each task" bracket, Grid the "another computer to do a counting
exercise" bracket, Web the "another computer to browse websites" bracket (labelled DEAI, whose
prose and labels agree), Baseline none. All four get the default-and-search-engine bracket
(labelled for every one of them). The bracket labels themselves and the D and DF brackets are
not shown.

WHAT THE DATA HOLDS, AND THE TWO NUMBERINGS
  `tariff_name` is the tariff a person ended on, in the deposit's own numbering (1-144), which
    is NOT Table E2's. The conversion (`e2_number`): the deposit numbers each of Table E2's six
    blocks of 24 as two halves of 12, the first halves at 1-72 and the second halves at 73-144,
    so deposit 12k+j (j = 1..12) is E2 24k+j and deposit 72+12k+j is E2 24k+12+j. Checked by
    arithmetic: each row's recorded `expenditure` equals that tariff's E2 cost at the row's
    `consumption1`/`consumption2` (to within 0.5 point) in 15,845 of 16,560 rows (identity
    numbering: under 4,000), and in every row of the 12 built tasks, in all 12 treatments
    (asserted). The 715 that do not are six tariffs whose recorded spending departs from the
    printed price by a fixed pattern (a misprint in the table or a change after it); two of
    them sit in four-tariff tasks (EXCLUDED); no other four-tariff row departs (asserted).
  `TariffChosen` is NOT the place on screen. It is a code: 1 the task's default, 2 its best
    tariff, 3 and 4 the others (asserted in the built rows: code 1 iff `default_tariff`, code 2
    iff `best_tariff`), and each (task, code) is one fixed tariff for everyone. So each
    four-tariff task's set of tariffs, its default and its best are known exactly; the ORDER on
    screen is not recorded. The thesis screenshots show it was not default-first: the menu of
    deposit task 12 appears (Figure 2.2) as codes 4, 2, 1, 3, and that of task 36 (Figure 2.4)
    as 2, 3, 4, 1.
  ORDER RULING (CONVENTIONS, "Choice sets whose on-screen order was randomised and not
    recorded", 16 Nov 2026; applied here 28 Dec 2026). Each row lists the four tariffs in Table
    E2's order with one clause of ours, "(the tariffs are listed in the order of the
    experimenters' tariff table; the order on screen was not recorded)". NOT the data's code
    order, which would put the default first and the best second in every row. The screen's
    labels ("Tariff 1".."Tariff 4", by position) cannot be attached to tariffs and are not
    printed; the list uses OUR labels "Option 1".."Option 4", in that E2 order, and the answer
    is coded to them. Each option's E2 number is a structured factor (option_1..option_4), so
    training can re-order and remap.

EXCLUDED (condition.considered_and_rejected and notes)
  The 18 TWENTY-FOUR-TARIFF tasks (1-6, 13-18, 25-30): the deposit records only the tariff each
    person ended on, so a menu's membership is visible only where every tariff in it was chosen
    by somebody; in these tasks 4-13 tariffs per task (8.6 on average) never were, among our
    160 (and the mixed tasks' membership is a selection the thesis describes but does not
    list). Their menus cannot be stated without reconstructing them.
  Four-tariff tasks 20, 23 and 24 hold deposit tariff 39 (E2 75), whose recorded spending is
    exactly 670 points below its printed Table E2 price at every consumption level (consistent
    with good B's Tier 1 being 4.126 on screen, not the printed 5.126); tasks 31, 35 and 36 hold
    deposit tariff 55 (E2 103), whose spending is 0.01 point per unit of good B below it
    (consistent with 7.649, not 7.659). Both asserted. A price we would have to infer is not a
    price we can print, and a row showing the printed one may show a price nobody saw. (Tasks
    31, 35 and 36 were found when the spending check was tightened from a relative tolerance
    to half a point, 28 Dec 2026; the ruling that excluded 20, 23 and 24 covers them.)

WHAT EACH ROW SAYS (the condition)
  shared_context, word-for-word from Appendix D: the opening paragraph, "The Tasks", the
    default-and-search-engine paragraph, and the buying paragraph.
  Each arm (treatment x task, 48 arms):
    1. The treatment's counting-exercise paragraph under its heading "The Counting Exercise"
       (Salient, Grid, Web; for Web it is about browsing, heading as printed), word-for-word.
    2. The rest of Appendix D word-for-word, in its order: The Tariffs and its three
       definitions; Two Goods Tariffs, Table 1 (three example tariffs, one per line) and its
       three worked examples; Returns, Table 2 (OURS: one line per amount, "Amount Bought:
       1,000; GOOD A Returns: 45,000; GOOD B Returns: 35,000"); Earnings and its worked
       example; One Good Tariffs; Final Payment. Shown to everyone, though only one-good or
       two-good tasks follow, because everyone read it. ("This return will be as specified for
       Good A in Table 1 above" is the instructions' own slip for Table 2; kept.)
    3. OURS, narrating: "After reading these instructions, you did the tasks. In this task, the
       first screen showed:" (no task number: a row cannot say where it sat).
    4. The first screen, from the screenshots. Baseline, Web, Grid (Figure 2.2; the paper: Web
       and Grid had "the tariff task implemented as in the baseline"): "Your default tariff
       is:", the default as the screen prints it ("GOOD A - Tier 1: 15.740;"), the buttons
       "Keep your tariff" and "See all 4 tariffs" (OURS: 'Buttons:' and quotes), and "You will be
       asked to select how many units to buy in a follow up screen". Salient (Figure 2.5): the
       default the same way, then the counting task, "Table:", "How many 1s are in this
       table?", OURS "(a grid of 0s and 1s)" in place of the picture, "Answer", the button
       "Submit the answer and move to the next table" (OURS: 'Button:'), then the buttons "Keep default tariff
       and go ahead" and "Choose among 4 tariffs task".
    5. OURS: 'Clicking "See all 4 tariffs" opened a second screen, which showed:' (Salient:
       "Choose among 4 tariffs task"). That the Salient second screen is Figure 2.2's is the
       paper's "select the tariff of their choice as usual"; no screenshot of it exists.
    6. The second screen (Figure 2.2): "Your default tariff is in bold.", the ORDER clause, the
       four tariffs in E2 order as "Option k: <tariff>", the default followed by OURS "(your
       default tariff; shown in bold)", the buttons "OK" and "Use search engine", and the
       follow-up line. The first half of the screen's instruction line is the outcome.
  Tariff format, from the screenshots: each good as "GOOD A - Tier 1: 16.325; Ceiling: 900;
    Tier 2: 15.263;" (the list screen prints an en dash, the first screen a hyphen), prices to three
    decimals ("15.740", "21.940"), ceilings whole; a two-good tariff is good A then good B. No
    built menu has a standing charge (asserted), whose on-screen format is unseen.
  LEFT OUT: the header "Period <n> with 4 tariffs. There are 36 periods in total." (a row's
    position in the sequence), the "Remaining time" countdown, the calculator panel (its
    heading and unit buttons; the instructions describe the calculator), Salient's "Table: <n>"
    number and its running counts (per person, unrecorded), the search engine's own screens,
    the comprehension questionnaire after the instructions (questions, not stimulus), and the
    consumption screen that follows.

OUTCOME. "Select your preferred tariff and click OK when you are satisfied." (the second
screen, word-for-word) then OURS '1 means "Option 1"; ... 4 means "Option 4".' Nominal 1-4: the
tariff the person ended the task on, by its place in the E2-ordered list. A person who kept the
default on the first screen, or let the time run out, ended on the default (the instructions say
so, in shared_context) and is coded to it, as the deposit does.

FACTORS. Declared (crossed, so QC's minimal-pair test runs): treatment; task (the deposit's
number; its numbering does not follow thesis Table E1, e.g. its task 11 has a complex default
where E1's has a simple one, so E1 is not used). Carried on each arm as undeclared structured
metadata, as researchbox482 carries time_01..: goods (one/two); tariffs (real/derived: deposit
tasks 7-24 real, 31-36 derived, by E2 block; built derived: 32-34); complexity (`mix_tariff`:
simple/complex/mixed); default_complexity (`ComplexityDefaultTariff`); option_1..option_4 (E2
numbers in listed order); default_option; best_option. Undeclared, because each is a function
of the task, so QC can find no minimal pair for it.

ITEMS. One outcome per task (12), task_num its place in TASKS; per person `cs_<task>` is the arm
(treatment x task) + 1 and `answer_<task>` the coded choice. The order each person met the
tasks (`period`) was random and is not used.

WHO AND PERSONA. All 160 Experiment 2 people (UEA students and others recruited to the CBESS
lab; ages 17-38). Ids "reshare851498_<subject>". Persona: age (`age`, whole years), gender
(`Male`: 1 Male, 0 Female), nationality (`subject_nationality`, the deposit's country names in
title case). Not used: `Nationality` (British or not: the same fact, coarser), the social
desirability scale (sds171..SDS17, T0-T9: a questionnaire about the respondent, but scored
after the tasks and not a stable fact the model should condition on).

JEV. Not run: the deposit has no value labels, its 70 columns are all read and declared here,
and the assignment (`treatment`) is named by the variables file.

REVIEWERS (scripts/review_build.py, 28 Dec 2026, $0.43): FAIL on one finding, judged a false
positive and not acted on. RESPONSE CODING (high, "omission"): the options "Option 1".."Option 4"
show none of the tariffs' attributes, "so unless they are supplied elsewhere the four options
cannot be told apart". They are supplied in the condition, which that reviewer is not sent:
every row's second screen lists "Option k: GOOD A, Tier 1: ..." for k = 1..4, and
tests/test_gen_reshare_851498.py checks each row's list against Table E2. INSTRUMENT FIDELITY:
only low "not checkable" notes (the screen wording is in the screenshots, which are images,
not in Appendix D or Table E2); it confirmed the tariff values shown match Table E2. Its other
note, that the outcome wording is not in the appendix, is the same: the sentence is Figure 2.2's.

ANSWER KEY (tests/test_gen_reshare_851498.py). The paper's Table 2, "4 Tariffs" column, from the
raw data over all 18 four-tariff tasks: default rates Baseline 0.146, Web 0.274, Grid 0.274,
Salient 0.438; suboptimal outcome rates 0.331, 0.428, 0.392, 0.538 (and the Overall column over
all 36 tasks). Then the built rows: the same rates over the 12 built tasks, from the coded
answers and the default_option / best_option factors, equal to the raw data's over those tasks.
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
STUDY_ID = "reshare_851498"
RAW = REPO / "data" / "raw" / STUDY_ID
XLSX = RAW / "1. Dataset - Inattentive Consumers in Markets for Services - Sitzia, Zhen, Zizzo.xlsx"
THESIS = RAW / "2014ZhengJPhD.pdf"
APPD_TXT = RAW / "thesis_appendix_d.txt"
E2_TXT = RAW / "thesis_table_e2.txt"
APPD_PAGES = (181, 188)
E2_PAGES = (195, 197)
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

N_ROWS_ALL = 16560
TREATMENT = {5: "Baseline", 6: "Web", 7: "Grid", 3: "Salient"}  # arm order
N_TREATMENT = {5: 30, 6: 30, 7: 50, 3: 50}
N_PEOPLE = 160
N_TASKS_ALL = 36
TASKS = (7, 8, 9, 10, 11, 12, 19, 21, 22, 32, 33, 34)
# deposit tariff -> the four-tariff tasks holding it; its printed E2 price disagrees with the
# recorded spending (docstring, EXCLUDED)
CONTRADICTED = {39: (20, 23, 24), 55: (31, 35, 36)}
CONTRADICTED_TASKS = tuple(sorted(t for ts in CONTRADICTED.values() for t in ts))
N_SPENDING_MATCH = 15845
TWENTY_FOUR_TASKS = (1, 2, 3, 4, 5, 6, 13, 14, 15, 16, 17, 18, 25, 26, 27, 28, 29, 30)
OPTIONS = ("Option 1", "Option 2", "Option 3", "Option 4")

# --- Appendix D, word-for-word ----------------------------------------------------------------
INTRO = (
    "This is an experiment on the choices of services such as electricity and gas. You will be "
    "asked to choose one service (Good A) or two services (Good A and Good B) for which a number "
    "of tariffs are available. You will then be asked to choose how much of each service you "
    "wish to buy. The experiment is divided into 36 tasks, in each of which you can earn "
    "experimental points."
)
TASKS_HEAD = "The Tasks"
TASKS_TEXT = (
    "In each task you will be given a choice of 4 or 24 tariffs. Tariffs can be either for one "
    "good (Good A) or two goods (Good A and Good B) depending on the task. In each task you will "
    "be told whether the tariffs are for one good or two goods. You will pay for what you buy "
    "based on the tariff that you are on."
)
DEFAULT_PARA = (
    "There is a default tariff that you are automatically assigned to and it is up to you "
    "whether to keep it or switch from it. If you decide to switch, you will be given a certain "
    "time to decide which tariff you wish to switch to. There is a search engine available to "
    "compare tariffs; were you to wish to use it, you will be required to input some "
    "information. If the time expires before you choose, you will automatically keep the "
    "default tariff."
)
BUYING = (
    "You are asked to choose separately how much of each good you wish to buy. You will be given "
    "5 buying options for each good: 1,000, 2,000, 3,000, 4,000 or 5,000 units. You can buy "
    "different amounts of each good."
)
COUNTING_HEAD = "The Counting Exercise"
COUNTING = {
    3: "At the beginning of each task you will have the chance to do a counting exercise. You "
    "can do this exercise for as little or as long as you like until time elapses. If you do it "
    "for the entire duration of the task, you will automatically keep the default tariff.",
    7: "You will have the chance to use another computer to do a counting exercise. You can do "
    "this for as little or as long as you like until time elapses. If you do it for the entire "
    "duration of the task, you will automatically keep the default tariff; you will still need "
    "to use the experimental computer, at the end of each task, to choose how much of each good "
    "you wish to buy.",
    6: "You will have the chance to use another computer to browse websites. You can do this for "
    "as little or as long as you like until time elapses. If you do it for the entire duration "
    "of the task, you will automatically keep the default tariff; you will still need to use "
    "the experimental computer, at the end of each task, to choose how much of each good you "
    "wish to buy.",
}
# The bracket label each text sits under in Appendix D (the conflict in the docstring).
BRACKET_LABEL = {
    3: "[DEA WDEA and BDEA treatments",
    7: "[DEAD WDEAD and BDEAD treatments",
    6: "[DEAI treatment",
}
EXAMPLE_TARIFFS = (
    "Example Tariff 1: GOOD A – Tier 1: 34.52; GOOD B – Tier 1: 16.18;",
    "Example Tariff 2: GOOD A – Tier 1: 20.89; Ceiling: 900; Tier 2: 16.52; GOOD B – Tier 1: "
    "15.89; Ceiling: 1100; Tier 2: 12.59;",
    "Example Tariff 3: GOOD A – Standing Charge: 10,875; Tier 1: 30.59; GOOD B – Standing "
    "Charge: 6,345; Tier 1: 10.26;",
)
RETURNS = (
    ("1,000", "45,000", "35,000"),
    ("2,000", "80,000", "61,000"),
    ("3,000", "106,000", "78,000"),
    ("4,000", "122,000", "88,000"),
    ("5,000", "128,000", "89,000"),
)
RETURNS_A = {1000: 45000, 2000: 80000, 3000: 106000, 4000: 122000, 5000: 128000}
RETURNS_B = {1000: 35000, 2000: 61000, 3000: 78000, 4000: 88000, 5000: 89000}
# (heading or None, paragraphs); "TABLE1" and "TABLE2" mark where the tables go.
REST: tuple[tuple[str | None, tuple[str, ...]], ...] = (
    (
        "The Tariffs",
        (
            "During the experiment you will be presented with tariffs having different "
            "structures. Tariffs can have a Tier 1 price, a Tier 2 price, a Ceiling and a "
            "Standing Charge.",
            "Standing Charge. The standing charge is a fixed amount that you pay if you are on "
            "a given tariff, independently of how much you consume.",
            "Tier 1 Price. The Tier 1 price is the price that you pay on each unit bought up to "
            "a certain number of units, which we label Ceiling. If the ceiling is not specified, "
            "then the Tier 1 price applies for any number of units bought.",
            "Tier 2 Price. The Tier 2 price is the price that you pay for each unit bought above "
            "the Ceiling.",
        ),
    ),
    (
        "Two Goods Tariffs",
        (
            "The following table contains illustrative examples of two goods tariffs. While "
            "they are not tariffs actually used in the tasks you will face, they will give you "
            "an idea of the kind of tariffs that you may encounter.",
            "TABLE1",
            "Example tariff 1. Good A has a Tier 1 price of 34.52. This means that you pay 34.52 "
            "points for every unit of Good A you buy. As an illustration, were you to buy 1,000 "
            "units, you would pay 34,520 points; and, were you to buy 5,000 units, you would pay "
            "five times as much, and so 5 *34,520 = 172,600 points. Similar computations apply "
            "to Good B, except that the Tier 1 price is 16.18 for this good.",
            "Example tariff 2. Good A has a Tier 1 price of 20.89, a Ceiling of 900 units and a "
            "Tier 2 price of 16.52. This means that you pay 20.89 points per unit for every unit "
            "of Good A you buy up to 900 units, and you pay 16.52 for any extra units you buy. "
            "As an illustration, were you to buy 1,000 units, you would pay 900 *20.89 = 18,801 "
            "and 100 *16.52 = 1,652 points, for a total of 18,801 + 1,652 = 20,453 points. Were "
            "you to buy 5,000 units you would pay 900 *20.89 = 18,801 and 4,100 *16.52 = 67,732 "
            "points, for a total of 18,801 + 67,732 points = 85,533 points. Similar computations "
            "apply to Good B, except that the Tier 1 and Tier 2 prices, and the Ceiling, are "
            "different.",
            "Example tariff 3. Good A has a Standing Charge of 10,875 and a Tier 1 price of "
            "30.59, with no Ceiling specified. This means that you always pay 10,875 points and, "
            "on top of that, you pay 30.59 points for every unit of Good A you buy. As an "
            "illustration, were you to buy 1,000 units, you would pay 1,000 *30.59 = 30,590 on "
            "top of the Standing Charge of 10,875, for a total of 10,875 + 30,590 = 41,465 "
            "points. Were you to buy 5,000 units, you would pay 5,000 *30.59 = 152,950 points on "
            "top of the Standing Charge of 10,875, for a total of 10,875 + 152,950 = 163,825 "
            "points. Similar computations apply to Good B, except that the Standing Charge and "
            "Tier 1 prices are different.",
        ),
    ),
    (
        "Returns with Two Goods Tariffs",
        (
            "For every tariff you choose you will get a return that depends on how much you "
            "buy. This return is specified in the table below.",
            "TABLE2",
            "As you can see from the table, returns depend on how much you buy. As an "
            "illustration, if you buy 1,000 units of Good A, your return is 45,000 points, while "
            "if you buy 3,000 units of Good A, your return is 106,000 points; if you buy 1,000 "
            "units of Good B, your return is 35,000 points, while if you buy 5,000 units of Good "
            "B, your return is 89,000 points.",
        ),
    ),
    (
        "Earnings with Two Goods Tariffs",
        (
            "Your net earnings are the difference between your returns on the services you buy "
            "and how much you spend to buy them. Specifically, for each tariff, they can be "
            "computed as follows:",
            "Good A returns MINUS Good A buying cost PLUS Good B returns MINUS Good B buying cost.",
            "Example. Suppose that you choose Example Tariff 1 in Table 1 and you buy 3,000 "
            "units of Good A and 4,000 units of Good B. From Table 2, you can find that your "
            "return from 3,000 units of Good A is 106,000 points. From Table 1, and using the "
            "calculator on the computer display, you can find that you pay 3,000*34.52 = 103,560 "
            "points for buying 3,000 units of Good A. Your net earnings from Good A are then "
            "106,000 – 103,560 = 2,440 points. This can also be computed for you by the computer "
            "display calculator.",
            "Similarly, from Table 2, you can find that your return from 4,000 units of Good B "
            "is 88,000 points. You can also find that you pay 4,000 *16.18 = 64,720 points for "
            "buying 4,000 units of Good B. Your net earnings from Good B are then 88,000 – "
            "64,720 = 23,280 points.",
            "Your overall net earnings are equal to (2,440 + 23,280) = 25,720 points. Note that "
            "this amount could have been higher or lower had you been on a different tariff "
            "and/or bought different amounts of Good A and/or B.",
        ),
    ),
    (
        "One Good Tariffs",
        (
            "One good tariffs have the same structure as above, but this time the tariff is "
            "only defined in relation to Good A rather than both Good A and Good B.",
        ),
    ),
    (
        "Returns with One Good Tariffs",
        (
            "Again, for every tariff you choose you will get a return that depends on how much "
            "you buy. This return will be as specified for Good A in Table 1 above.",
        ),
    ),
    (
        "Earnings with One Good Tariffs",
        (
            "Your net earnings are again the difference between your returns on the services "
            "you buy and how much you spend to buy them. Specifically, for each tariff, they can "
            "be computed as follows:",
            "Good A returns MINUS Good A buying cost",
            "Example. Suppose that you choose Example Tariff 1 in Table 1 and you buy 3,000 "
            "units of Good A. From Table 2, you can find that your return from 3,000 units of "
            "Good A is 106,000 points. From Table 1, and using the calculator on the computer "
            "display, you can find that you pay 3,000 *34.52 = 103,560 points for buying 3,000 "
            "units of Good A. Your net earnings from Good A are then 106,000 – 103,560 = 2,440 "
            "points. This can also be computed for you by the computer display calculator. Note "
            "that this amount could have been higher or lower had you been on a different tariff "
            "and/or bought different amounts of Good A.",
        ),
    ),
    (
        "Final Payment",
        (
            "At the end of the experiment one of the 36 tasks will be randomly selected by the "
            "computer.",
            "If it is a task with one good tariffs, you will be paid for your net earnings at "
            "the rate of 1 penny for every 35 points earned in that task (or, equivalently, 1 "
            "pound for each 3,500 points earned).",
            "If it is a task with two goods tariffs, you will be paid for your net earnings at "
            "the rate of 1 penny for every 70 points earned in that task (or, equivalently, 1 "
            "pound for each 7,000 points earned).",
        ),
    ),
)
TABLE1_CAPTION = "Table 1: Example Tariffs"
TABLE2_CAPTION = "Table 2: Returns on Good A and Good B"
TABLE2_HEAD = ("Amount Bought", "GOOD A Returns", "GOOD B Returns")

# --- the screens, transcribed from thesis Figures 2.2 and 2.5 (images) -------------------------
NARRATE_1 = (
    "After reading these instructions, you did the tasks. In this task, the first screen showed:"
)
DEFAULT_IS = "Your default tariff is:"
KEEP = {"plain": "Keep your tariff", "salient": "Keep default tariff and go ahead"}
SEE_ALL = {"plain": "See all 4 tariffs", "salient": "Choose among 4 tariffs task"}
FOLLOW_UP = "You will be asked to select how many units to buy in a follow up screen"
GRID_LINES = (
    "Table:",
    "How many 1s are in this table?",
    "(a grid of 0s and 1s)",  # OURS, in place of the picture
    "Answer",
    'Button: "Submit the answer and move to the next table"',  # OURS: Button:, quotes
)
SELECT = "Select your preferred tariff and click OK when you are satisfied."
IN_BOLD = "Your default tariff is in bold."
ORDER_CLAUSE = (
    "(the tariffs are listed in the order of the experimenters' tariff table; the order on "
    "screen was not recorded)"
)
DEFAULT_MARK = "(your default tariff; shown in bold)"
LIST_BUTTONS = 'Buttons: "OK", "Use search engine"'  # OURS: Buttons:, quotes
OUTCOME = f"{SELECT} " + "; ".join(f'{i} means "{o}"' for i, o in enumerate(OPTIONS, start=1)) + "."

Tariff = tuple[float | None, ...]  # good A sc, t1, ceil, t2, good B sc, t1, ceil, t2


def squash(s: str) -> str:
    """No whitespace: pdftotext breaks lines anywhere; words never change."""
    return re.sub(r"\s+", "", s)


def _pdftotext(out: Path, pages: tuple[int, int], *flags: str) -> None:
    if not out.exists():
        cmd = ["pdftotext", *flags, "-f", str(pages[0]), "-l", str(pages[1]), str(THESIS), str(out)]
        subprocess.run(cmd, check=True)


@cache
def appendix_d() -> str:
    _pdftotext(APPD_TXT, APPD_PAGES)
    return APPD_TXT.read_text()


def _num(cell: str) -> float | None:
    if cell == "-":
        return None
    if re.fullmatch(r"\d+,\d{2}", cell):  # "5421,15": a decimal comma (tariff 142)
        return float(cell.replace(",", "."))
    return float(cell.replace(",", ""))


@cache
def table_e2() -> dict[int, Tariff]:
    """Table E2, E2 number -> (good A: standing charge, tier 1, ceiling, tier 2; good B: same)."""
    _pdftotext(E2_TXT, E2_PAGES, "-layout")
    out: dict[int, Tariff] = {}
    for line in E2_TXT.read_text().splitlines():
        cells = line.split()
        if len(cells) == 9 and cells[0].isdigit():
            n = int(cells[0])
            assert n not in out, n
            out[n] = tuple(_num(c) for c in cells[1:])
    assert sorted(out) == list(range(1, 145)), len(out)
    return out


def e2_number(deposit: int) -> int:
    """The deposit's tariff number -> Table E2's (docstring, 'the two numberings')."""
    assert 1 <= deposit <= 144, deposit
    if deposit <= 72:
        k, j = divmod(deposit - 1, 12)
        return 24 * k + j + 1
    k, j = divmod(deposit - 73, 12)
    return 24 * k + 12 + j + 1


def good_cost(
    sc: float | None, t1: float | None, ceil: float | None, t2: float | None, q: float
) -> float:
    if t1 is None:
        return 0.0
    base = sc or 0.0
    if ceil is None:
        return base + t1 * q
    assert t2 is not None
    return base + t1 * min(q, ceil) + t2 * max(q - ceil, 0.0)


def cost(tariff: Tariff, q1: float, q2: float) -> float:
    return good_cost(*tariff[:4], q1) + good_cost(*tariff[4:], q2)


def is_dual(tariff: Tariff) -> bool:
    return tariff[5] is not None


def earnings_at_4000(tariff: Tariff) -> float:
    q2 = 4000 if is_dual(tariff) else 0
    ret = RETURNS_A[4000] + (RETURNS_B[4000] if q2 else 0)
    return ret - cost(tariff, 4000, q2)


def _price(x: float) -> str:
    s = f"{x:.3f}"
    assert abs(float(s) - x) < 1e-9, x  # three decimals never round a printed price
    return s


def show_good(name: str, cells: tuple[float | None, ...], dash: str) -> str:
    sc, t1, ceil, t2 = cells
    assert sc is None, "no built menu has a standing charge (its screen format is unseen)"
    assert t1 is not None
    out = f"GOOD {name} {dash} Tier 1: {_price(t1)};"
    if ceil is not None:
        assert t2 is not None and ceil == int(ceil)
        out += f" Ceiling: {int(ceil)}; Tier 2: {_price(t2)};"
    return out


def show_tariff(tariff: Tariff, dash: str) -> str:
    parts = [show_good("A", tariff[:4], dash)]
    if is_dual(tariff):
        parts.append(show_good("B", tariff[4:], dash))
    return " ".join(parts)


@cache
def deposit() -> pd.DataFrame:
    return pd.read_excel(XLSX, sheet_name="Dataset")


def check_instrument() -> None:
    """Every Appendix D word a row carries is in the thesis, as printed; the bracket labels are
    where the docstring says."""
    page = squash(appendix_d())
    shared = [
        INTRO,
        TASKS_HEAD,
        TASKS_TEXT,
        "[DE mDE DEAI DEA DEAD WDEAD WDEA BDEAD and BDEA treatments]",
        DEFAULT_PARA,
        "]",
        "[D treatment",
    ]
    assert squash(" ".join(shared)) in page
    assert squash(BUYING) in page
    for t, text in COUNTING.items():
        assert squash(f"{BRACKET_LABEL[t]} {COUNTING_HEAD} {text}]") in page, t
    for head, paras in REST:
        assert head is None or squash(head) in page, head
        for p in paras:
            if p not in ("TABLE1", "TABLE2"):
                assert squash(p) in page, p[:60]
    assert squash(" ".join([*EXAMPLE_TARIFFS, TABLE1_CAPTION])) in page
    assert squash(TABLE2_CAPTION) in page
    for col in zip(*RETURNS, strict=True):
        assert squash(" ".join(col)) in page, col
    assert squash("Amount Bought") in page and squash("GOOD A Returns GOOD B Returns") in page
    # the order the arms put them in is Appendix D's
    order = [squash(x) for x in (INTRO, BUYING, COUNTING[3], COUNTING[7], COUNTING[6])]
    order += [squash(paras[0]) for _, paras in REST]
    pos = [page.index(x) for x in order]
    assert pos == sorted(pos), pos


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_ROWS_ALL and df["subject"].nunique() == 460
    ours = df[df["treatment"].isin(list(TREATMENT))]
    assert ours.groupby("treatment")["subject"].nunique().to_dict() == N_TREATMENT
    assert ours.groupby("subject").size().eq(N_TASKS_ALL).all()
    for col in ("age", "Male", "subject_nationality", "treatment"):
        assert ours.groupby("subject")[col].nunique(dropna=False).max() == 1, col
    four_tasks = sorted(set(df.loc[df["number_tariff"] == 4, "task"]))
    assert four_tasks == sorted([*TASKS, *CONTRADICTED_TASKS]), four_tasks
    assert sorted(set(df.loc[df["number_tariff"] == 24, "task"])) == list(TWENTY_FOUR_TASKS)
    # the tariff numbering: recorded spending equals E2's price
    e2 = table_e2()
    spent = [
        cost(e2[e2_number(int(r.tariff_name))], r.consumption1, r.consumption2)
        for r in df.itertuples()
    ]
    resid = (df["expenditure"] - pd.Series(spent, index=df.index)).round(1)
    ok = resid.abs() < 0.5
    assert int(ok.sum()) == N_SPENDING_MATCH, int(ok.sum())
    built = df["task"].isin(TASKS)
    assert ok[built].all(), "a built task's recorded spending disagrees with Table E2"
    # 39: 670 points below at every consumption level; 55: 0.01 per unit of good B below
    bad39 = df["tariff_name"] == 39
    assert (resid[bad39] == -670.0).all()
    bad55 = df["tariff_name"] == 55
    assert (resid[bad55] == (-0.01 * df.loc[bad55, "consumption2"]).round(1)).all()
    four = df["number_tariff"] == 4
    for tariff, tasks in CONTRADICTED.items():
        mine = df["tariff_name"] == tariff
        assert not ok[mine].any(), tariff
        assert set(df.loc[mine & four, "task"]) == set(tasks), tariff
    assert not (~ok & four & ~df["tariff_name"].isin(list(CONTRADICTED))).any()


@cache
def menus() -> dict[int, dict[int, int]]:
    """task -> {code: E2 number}, from the built rows; each (task, code) one tariff."""
    df = deposit()
    rows = df[df["treatment"].isin(list(TREATMENT)) & df["task"].isin(TASKS)]
    out: dict[int, dict[int, int]] = {}
    for (task, code), g in rows.groupby(["task", "TariffChosen"]):
        ids = set(g["tariff_name"])
        assert len(ids) == 1, (task, code)
        out.setdefault(int(task), {})[int(code)] = e2_number(int(ids.pop()))
    for task in TASKS:
        assert sorted(out[task]) == [1, 2, 3, 4], task
    return out


def task_facts(task: int) -> dict[str, Any]:
    """The task's tariffs in E2 order, its default and best options, and its features."""
    df = deposit()
    rows = df[df["treatment"].isin(list(TREATMENT)) & (df["task"] == task)]
    menu = menus()[task]
    order = sorted(menu.values())
    e2 = table_e2()
    duals = {is_dual(e2[n]) for n in order}
    assert len(duals) == 1, task
    best = max(order, key=lambda n: earnings_at_4000(e2[n]))
    assert best == menu[2], task  # code 2 is the best, by the returns table
    assert menu[1] != best
    mix = set(rows["mix_tariff"])
    dflt = set(rows["ComplexityDefaultTariff"])
    assert len(mix) == 1 and len(dflt) == 1, task
    return {
        "order": order,
        "default": menu[1],
        "best": best,
        "goods": "two" if duals.pop() else "one",
        "tariffs": "derived" if task >= 31 else "real",
        "complexity": {0: "simple", 1: "complex", 2: "mixed"}[int(mix.pop())],
        "default_complexity": {0: "simple", 1: "complex"}[int(dflt.pop())],
    }


def arm_num(treatment: int, task: int) -> int:
    return list(TREATMENT).index(treatment) * len(TASKS) + TASKS.index(task)


def prep() -> pd.DataFrame:
    check_instrument()
    df = deposit()
    check_deposit(df)
    ours = df[df["treatment"].isin(list(TREATMENT)) & df["task"].isin(TASKS)]
    assert ((ours["TariffChosen"] == 1) == (ours["default_tariff"] == 1)).all()
    assert ((ours["TariffChosen"] == 2) == (ours["best_tariff"] == 1)).all()
    assert set(ours["TariffChosen"]) == {1, 2, 3, 4}
    facts = {t: task_facts(t) for t in TASKS}
    menu = menus()
    people = ours.groupby("subject").first().sort_index()
    assert len(people) == N_PEOPLE
    out = pd.DataFrame({"id": [f"reshare851498_{int(s)}" for s in people.index]})
    out["treatment"] = people["treatment"].astype(int).to_numpy()
    for task in TASKS:
        mine = ours[ours["task"] == task].set_index("subject").loc[people.index]
        out[f"cs_{task}"] = [arm_num(int(t), task) + 1 for t in out["treatment"]]
        out[f"answer_{task}"] = [
            facts[task]["order"].index(menu[task][int(c)]) + 1 for c in mine["TariffChosen"]
        ]
    out["age"] = [str(int(a)) for a in people["age"]]
    out["gender"] = [{1: "Male", 0: "Female"}[int(m)] for m in people["Male"]]
    out["nationality"] = [str(n).strip().title() for n in people["subject_nationality"]]
    assert out["id"].is_unique
    return out


def screen_one(treatment: int, tariff: Tariff) -> str:
    style = "salient" if treatment == 3 else "plain"
    head = f"{DEFAULT_IS}\n{show_tariff(tariff, '-')}"
    buttons = f'Buttons: "{KEEP[style]}", "{SEE_ALL[style]}"'
    if style == "salient":
        return "\n\n".join([head, "\n".join(GRID_LINES), buttons])
    return "\n\n".join([head, buttons, FOLLOW_UP])


def screen_two(facts: dict[str, Any]) -> str:
    e2 = table_e2()
    lines = []
    for i, n in enumerate(facts["order"]):
        line = f"{OPTIONS[i]}: {show_tariff(e2[n], '–')}"
        if n == facts["default"]:
            line += f" {DEFAULT_MARK}"
        lines.append(line)
    return "\n\n".join(
        [IN_BOLD + "\n" + ORDER_CLAUSE + "\n" + "\n".join(lines), LIST_BUTTONS, FOLLOW_UP]
    )


def instructions_rest() -> str:
    blocks = []
    for head, paras in REST:
        body = []
        for p in paras:
            if p == "TABLE1":
                body.append("\n".join([*EXAMPLE_TARIFFS, TABLE1_CAPTION]))
            elif p == "TABLE2":
                rows = [
                    "; ".join(f"{h}: {v}" for h, v in zip(TABLE2_HEAD, r, strict=True))
                    for r in RETURNS
                ]
                body.append("\n".join([*rows, TABLE2_CAPTION]))
            else:
                body.append(p)
        body[0] = f"{head}\n{body[0]}" if head else body[0]
        blocks.extend(body)
    return "\n\n".join(blocks)


def shared_context() -> str:
    return "\n\n".join([INTRO, f"{TASKS_HEAD}\n{TASKS_TEXT}", DEFAULT_PARA, BUYING])


def arm_text(treatment: int, task: int) -> str:
    facts = task_facts(task)
    e2 = table_e2()
    parts = []
    if treatment in COUNTING:
        parts.append(f"{COUNTING_HEAD}\n{COUNTING[treatment]}")
    parts.append(instructions_rest())
    parts.append(NARRATE_1)
    parts.append(screen_one(treatment, e2[facts["default"]]))
    see = SEE_ALL["salient" if treatment == 3 else "plain"]
    parts.append(f'Clicking "{see}" opened a second screen, which showed:')
    parts.append(screen_two(facts))
    return "\n\n".join(parts)


def arms() -> list[dict[str, Any]]:
    out = []
    for treatment, name in TREATMENT.items():
        for task in TASKS:
            f = task_facts(task)
            factors = {
                "treatment": name,
                "task": str(task),
                "goods": f["goods"],
                "tariffs": f["tariffs"],
                "complexity": f["complexity"],
                "default_complexity": f["default_complexity"],
                **{f"option_{i}": str(n) for i, n in enumerate(f["order"], start=1)},
                "default_option": str(f["order"].index(f["default"]) + 1),
                "best_option": str(f["order"].index(f["best"]) + 1),
            }
            out.append(
                {
                    "raw": arm_num(treatment, task) + 1,
                    "condition_num": arm_num(treatment, task),
                    "factors": factors,
                    "text": arm_text(treatment, task),
                }
            )
    return out


TITLE = (
    "Inattentive consumers: choosing among four electricity-and-gas-style tariffs (real UK "
    "tariffs from Which?, 2011, and derived ones, for one or two goods) when a default that is "
    "never the best is pre-selected, with no distraction, an unpaid web browser or counting "
    "task on a second computer, or the counting task on the first screen beside the default "
    "(UEA lab, real money; four-tariff tasks only)"
)
LICENCE = (
    "UK Data Service End User Licence (ReShare 851498, doi 10.5255/UKDA-SN-851498). Used under "
    "rich's written UKDS permission (docs/ukds_permission_granted.md, EUL clause 5.5): derived "
    "rows on the private Hugging Face repo and RunPod Secure Cloud pods only; never published or "
    "redistributed. Instrument: Zheng J (2014), UEA PhD thesis, ueaeprints 52072, Appendix D, "
    "Table E2, Figures 2.2 and 2.5."
)
PAPER = (
    'Sitzia S, Zheng J, Zizzo DJ (2015), "Inattentive consumers in markets for services", '
    "Theory and Decision 79: 307-332. Data: UKDS ReShare 851498."
)


def notes() -> str:
    return f"""\
{PAPER}

GENERATED by scripts/gen_reshare_851498.py; every judgement is in its docstring. Instrument:
the thesis's Appendix D (instructions), Table E2 (tariff prices) and Figures 2.2 and 2.5
(screenshots), in the 261-page thesis PDF in the same folder; the two parts the
rows quote, extracted by the generator: data/raw/reshare_851498/thesis_appendix_d.txt and
data/raw/reshare_851498/thesis_table_e2.txt. The screens are images (pages 57 and 67).

PARTIAL: four-tariff tasks only, 12 of 36. The 24-tariff tasks are out because the deposit
records only the tariff each person ended on, so their menus are not fully visible; tasks 20,
23, 24 (tariff E2 75) and 31, 35, 36 (E2 103) are out because a tariff in each disagrees with
its printed price.

160 UEA lab participants (Experiment 2), four treatments (Baseline 30, Web 30, Grid 50, Salient
50), 12 four-tariff tasks each: arms are treatment x task (48). Condition: Appendix D
word-for-word (each treatment's own counting-exercise paragraph; the thesis's bracket labels
for Grid and Salient conflict with its prose, and each treatment gets the text describing what
it did), then the task's two screens from the screenshots. OURS: "Button(s):" and quotes,
"(a grid of 0s and 1s)", the narrating lines, the Table 2 line layout, the default's "(your
default tariff; shown in bold)", the order clause, and the labels "Option 1".."Option 4": the
on-screen order was not recorded, so the four tariffs are listed in Table E2's order and the
screen's own position labels are not printed. Left out: period header, countdown, calculator
panel, counting-task counters, search-engine screens, the comprehension questionnaire, the
consumption screen.

OUTCOME: the second screen's instruction, word-for-word, with OUR option coding. Nominal 1-4:
the tariff ended on, by its place in the listed order (keeping the default on the first screen,
or timing out, is the default). Factors carry each option's Table E2 number, the default and
best options, and the task's features.

PERSONA: age, gender, nationality.

Reproduced: the paper's Table 2 "4 Tariffs" default and suboptimal outcome rates per treatment
from the raw data, and the same rates from the built rows over the 12 built tasks."""


def recipe() -> dict[str, Any]:
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == N_PEOPLE
    for task in TASKS:
        assert set(coded[f"cs_{task}"]) == {arm_num(t, task) + 1 for t in TREATMENT}, task
    cond: dict[str, Any] = {
        "source_var": f"cs_{TASKS[0]}",
        "shared_context": shared_context(),
        "factors": ["treatment", "task"],
        "considered_and_rejected": {
            "treatment": "between-subject treatment, held per item in cs_<task> (arm = "
            "treatment x task)",
            "tasks 1-6 13-18 25-30": "the 24-tariff tasks: the deposit records only the tariff "
            "each person ended on, and 4-13 tariffs per task were chosen by nobody, so their "
            "menus cannot be stated",
            "tasks 20 23 24": "four-tariff tasks holding deposit tariff 39 (Table E2 75), whose "
            "recorded spending is 670 points below its printed price at every consumption level",
            "tasks 31 35 36": "four-tariff tasks holding deposit tariff 55 (Table E2 103), whose "
            "recorded spending is 0.01 point per unit of good B below its printed price",
            "treatments 0 1 2 4 8 9 10 11": "Experiments 1 and 3 of the deposit; the variables "
            "file does not name these codes",
            "period": "the random order each person met the tasks in; not part of a row",
            "TariffChosen": "the deposit's choice code (1 default, 2 best, 3 and 4 others), "
            "recoded to the listed order as answer_<task>",
            "consumption1 consumption2": "units bought, the second decision of each task; not "
            "built",
            "Calculator SearchEngine Default_from_first_screen Default_not_first_screen runout "
            "EngagementCountingTask GamePlayed": "process measures of how the task was done, "
            "not manipulations",
            "expenditure revenue earning standardisedearnings best_tariff default_tariff "
            "SubChoices SubSwitches": "derived from the choice",
            "sds171-sds1716 T0-T9 SDS17": "social desirability scale, not a manipulation",
        },
        "arms": arms(),
    }
    outcomes = [
        {
            "var": f"answer_{task}",
            "task_num": i,
            "question": OUTCOME,
            "scale": {"min": 1, "max": 4, "nominal": True},
            "condition_var": f"cs_{task}",
        }
        for i, task in enumerate(TASKS)
    ]
    return {
        "study_id": STUDY_ID,
        "source": "ukds_reshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "min_respondent_age": 16,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(),
        "condition": cond,
        "outcomes": outcomes,
        "response_recode": {1: 1, 2: 2, 3: 3, 4: 4},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender", "nationality": "nationality"},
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
