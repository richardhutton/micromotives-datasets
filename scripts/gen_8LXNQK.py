#!/usr/bin/env python3
"""Write recipes/8LXNQK_proposals.yaml and recipes/8LXNQK_validation.yaml: which tax and
spending levels do people in the UK prefer, the current ones or a proposed change?

    uv run python scripts/gen_8LXNQK.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_8LXNQK.py           # write the recipes
    uv run python scripts/gen_8LXNQK.py --check   # exit 1 if a recipe differs

Barnes L, Blumenau J & Lauderdale BE, "Measuring Attitudes Toward Public Spending Using a
Multivariate Tax Summary Experiment", American Journal of Political Science 66(1): 205-21
(2022). Replication data: Harvard Dataverse doi:10.7910/DVN/8LXNQK (version 1, released 27 April
2022; read from the Dataverse API on 16 Dec 2026).

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/8LXNQK/, gitignored; Dataverse originals, ?format=original)
  main_experiment_data.orig  main_experiment_data.sav: YouGov, 3,533 respondents, 3-7 October
        2018 (starttime/endtime). exp1-exp5 = the treat_no shown in task 1-5; experiment1-5 =
        the answer; YouGov profile variables; W8 (weight).
  yg_allocations.orig  yg_allocations_sept_27_2018.csv: 20,000 pre-drawn proposals, one per
        treat_no, every value the screen printed already formatted as text ("-£12", "-5.6%",
        "decrease"). The authors index it by row (treatments$policy_1[Tflat]); asserted that
        treat_no is the row number.
  validation_experiment_data.orig  validation_experiment_data.sav: the authors' second YouGov
        survey (3,587 respondents), one fixed proposal. Its value labels are stored doubly
        encoded (UTF-8 read as cp1252: "Â£5,000"); repaired here and asserted equal to the
        main file's (except
        pastvote_2017 codes 8 and 9, "N/A" there, which no respondent in either file has).
  exp_1_p_1.png, exp_1_p_2.png  screenshots of the main experiment's two screens: the
        introduction (with the current allocation of all fifteen categories) and one task.
  exp2_yg.png  screenshot of the validation survey's screen.
  Codebook.pdf, analysis.R, manuscript.Rmd, supplemental_information.Rmd, main_estimates.RData.
No questionnaire is deposited. The screenshots are images of the fielded screens and are the
authority on every word; the allocation strings are the authority on every piped value.

LICENCE. The deposit states no licence; its terms read "This dataset is made available with
limited information on how it can be used. You may wish to communicate with the Contact(s)
specified before use." rich decides before anything is committed (precedent 0EIQXL, osf_yu4cg).

=== 8LXNQK_proposals: the main experiment (five tasks per respondent) =========================

THE SCREENS. An introduction page (exp_1_p_1.png), then five task pages. Each task page
(exp_1_p_2.png) shows a table of three spending categories and the total tax, with the current
and proposed levels and the change in pounds and per cent, a list of what would change, and the
question. The screenshot is treat_no 1466 (Welfare 991->981, Health 828->864, Overseas Aid
45->19, total tax unchanged), which this script renders and compares word-for-word with the
screenshot's transcription (TASK_SCREENSHOT). Neither screenshot shows a task number; the
rows carry none.

WHAT EACH ROW SAYS (the condition), every word transcribed from the two screenshots:
  1. The introduction page, whole: two sentences, the current-allocation table (fifteen
     categories and "Total tax (£)"), and the paragraph saying what the task is for. Shown
     once, before the five tasks; every row carries it, as osf_yu4cg carries its introduction.
     "a few questions" cites no count or position and is kept.
  2. The task page: its bold heading, the table, "Under the proposed tax plan, compared with
     current tax and spending levels:" and the five bullets. The bullets are word-for-word,
     including the screen's own punctuation: the tax bullet and the "all other categories"
     bullet end with a full stop, the three spending bullets do not.
  OURS (layout only): tables as lines with cells joined by " | " and the header line opening
  with "| " (the osf_yu4cg form); "- " for each bullet; blank lines between the parts. Bold is
  not rendered. Every other word is the screens'.
The three categories sit in the table, and in the bullets, in the allocation file's order
policy_1, policy_2, policy_3, which is always the order of the introduction table (asserted
for all 20,000 proposals), as the screenshot shows. The values are the allocation's strings
word-for-word, including where they disagree with the pounds beside them: the per cents
were evidently computed before the pounds were rounded (treat_no 7 prints Housing and
Utilities 61 -> 85, "+£24", "+38.1%"; 224 category changes of £1 in the file print "0%"),
and the row prints what the screen printed. Current levels are asserted equal to the
introduction table's, every change in pounds to proposed minus current, the tax change to
within £2 of the sum of the spending changes (the paper's deficit neutrality, after each
figure was rounded to whole pounds: 9,214 of the 20,000 add up exactly, the rest are 1 or 2
out), every per cent to the sign of its
change, and every "increase"/"decrease"/"stay the same" to its sign.
Earlier tasks are not narrated: each is an independent draw (the osf_yu4cg treatment).
INFERRED, NOT SEEN (checker, 16 Dec 2026): the only task screenshot (treat_no 1466) has the
total tax unchanged. For the 13,254 of 20,000 proposals that change it, the bullet "The total
tax paid would increase." / "...decrease." fills the screenshot's sentence with the
allocation file's stored word, the same fill every spending bullet uses; it is the template's
evident reading but no deposited screen or document shows it. To confirm with the authors.

ARMS. A sparse template (the osf_yu4cg pattern) with four dimensions: row1, row2, row3 (one
table line per category slot, with a part `bullet`, that slot's bullet) and tax (the "Total
tax" line, with its bullet). A level is one distinct line as the screen printed it, among
the proposals fielded; levels are numbered in order of first appearance by treat_no.
condition_num is the cell's odometer index (asserted below 2^63). The 17,665 tasks fielded
used 17,665 distinct treat_nos, which print 17,664 distinct tables (two proposals print
identically, to two different people); `cells_drawn` lists them. No respondent saw one table
twice (asserted), so no repeated prompt is dropped.

OUTCOME. One per task (task_num t-1): "Which tax and spending levels do you prefer?", answers
1 "I prefer the current levels", 2 "I prefer the proposed changes", 3 "I am not sure", the
deposit's codes, in the screen's order. Nominal 1-3 (nominal_choice), enumerated as '1 means
"I prefer the current levels"; ...' (OUR words, the 0EIQXL convention). "I am not sure" is one
of the options the screen offered beside the two others (CONVENTIONS, "Outcome types", the
0EIQXL ruling), and it is a large share of the answers (27%), so it is kept, not dropped. The
authors' model treats the three as ordered (current < not sure < proposed, cut points at -1
and +1); the row does not claim that order. No answer is Skipped (8) or Not Asked (9).

=== 8LXNQK_validation: the validation survey (one proposal, one question) =====================

A second YouGov survey, fielded by the authors to test their model: everyone saw ONE screen
(exp2_yg.png) comparing the current allocation with the model's estimated preferred budget
(all fifteen categories, total tax +£299), and answered "You may like some of the proposed
changes and dislike others. Overall, which do you prefer?" (the codebook's prompt and the
.sav's variable label). One arm, condition_num 0, no factors: nothing was randomised, so these
rows carry no contrast of their own; they are kept because each is a real answer to a fully
recorded screen, and because the main experiment's design is a comparison against exactly this
kind of proposal. The screen is transcribed whole: two sentences, the paragraph introducing
the table ('Current' and 'Proposed' in straightened quotes), the sixteen-line table in the
screen's order, and the summary sentence. The screen's percentages are kept as printed even
where they do not round alike (+19% for 12/61, -12% for -13/102); the pounds are asserted to
add up. Outcome nominal 1-3 as above. The deposit's IDs restart at 1 and are a different
sample (age, region and weight disagree with the main file's same ID), so the coded file
writes the participant id as "validation-<ID>" to keep the two from merging under study 8LXNQK.

=== PERSONA (both recipes) =====================================================================

All are YouGov panel profile variables (the "profile_" prefix, the codebook): stored by
YouGov, not asked on the experiment's screens; the deposit does not say when each was last
updated. Labels are the .sav's, word-for-word (typography normalised).
  KEPT: age (-8/-9 blank; one validation respondent's 118 blank, as no age a person could
  have; the next oldest in either file is 91); gender <- profile_gender; education <-
  profile_education_level (19 Don't know, 20 Prefer not to say blank); income <-
  profile_gross_household (gross household; 16 Don't know, 17 Prefer not to answer blank);
  region <- profile_GOR (13 "Non UK & Invalid" blank; 12 Northern Ireland is real, though
  absent here); marital_status <- profile_marital_stat; social_grade <-
  profile_socialgrade_cie (7 Refused, 8 Unknown blank); employment <- profile_work_stat
  ("Other" is a real answer).
  POLITICAL, KEPT: party_id <- partyid_2017 (main only; 99 Don't know blank; "No - None" and
  "Other" are answers); ideology <- politics_scale_profile_update ("Very left-wing" ..
  "Very right-wing"; 8 Don't know blank); extra.vote_2017 <- pastvote_2017 (99 Don't know
  blank; blank for non-voters); extra.voted_2017 <- voted2017 (99 blank); extra.eu_referendum_vote
  <- pastvote_EURef (4 Can't remember blank, the DEL precedent). Why: (a) they are panel
  profile answers, not answers given after the tables; (b) the condition names no party, no
  politician and no ideology and says nothing about what any group thinks, so no answer can be
  read off it by substitution (CONVENTIONS, "The condition must not name the respondent's own
  persona category"); (c) rich ruled on 16 Dec 2026 (osf_yu4cg) that party vote and left-right
  are acceptable beside a non-party stimulus, and these were not even asked after it; (d) the
  authors use 2017 vote, 2016 referendum vote, age, income, education and gender as moderators.
  The case against: a preference over tax and spending IS political, and one of the thirteen
  varied categories is "UK contributions to the EU budget", which a referendum vote predicts.
  That is correlation, which persona is for, not derivation; removing a field is one line in
  PERSONA below.
  LEFT OUT: W8 (a weight), starttime/endtime (process data).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is exp1-exp5 (treat_no, the codebook);
the persona is the profile variables above; the non-answers are the labels blanked above; the
screens hold no questionnaire directives.

ANSWER KEY (tests/test_gen_8LXNQK.py, from the BUILT rows). The authors' estimates are Bayesian
posteriors (rstan, 10-14 days to rerun) and cannot be recomputed from rows here. Pinned
instead, from the authors' own analysis.R data steps run once in R on the deposit: the answer
table per task, the chi-squared test of its stability, the distribution of "not sure" counts
per respondent (the manuscript's percentages), and, for every category and the total tax, the
sum of the change in pounds by answer, the count of tasks that changed it and the SD of the
nonzero changes (the model's Treatment_sd), all recomputed in the test from the CONDITION TEXT
of the built rows, so the table each row prints is checked against the answer it carries. For
the validation survey: the manuscript's weighted shares, from the built rows joined to W8.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "8LXNQK"
RAW = REPO / "data" / "raw" / STUDY_ID
MAIN_SAV = RAW / "main_experiment_data.orig"
VALIDATION_SAV = RAW / "validation_experiment_data.orig"
ALLOCATIONS = RAW / "yg_allocations.orig"
EXPERIMENTS = ("proposals", "validation")
DATA_FILE = {e: f"{STUDY_ID}_{e}.csv" for e in EXPERIMENTS}
RECIPE = {e: REPO / "recipes" / f"{STUDY_ID}_{e}.yaml" for e in EXPERIMENTS}

N_MAIN = 3_533
N_VALIDATION = 3_587
N_ALLOCATIONS = 20_000
N_TABLES = 17_664
TASKS = (1, 2, 3, 4, 5)
SCREENSHOT_TREAT = 1466

# --- the words: exp_1_p_1.png (the introduction page), word for word --------------------------
INTRO_LEAD = (
    "We are now going to ask you a few questions about how the UK government spends the "
    "money you pay in tax."
)
INTRO_TAX = (
    "Under the current tax system, an individual in the UK earning £23200 each year would "
    "typically pay £4078 in income tax and national insurance contributions. The table below "
    "shows how these taxes are currently allocated to different spending categories."
)
# The introduction table, in the screen's order: (category, current level in £).
BASELINE: list[tuple[str, int]] = [
    ("Welfare", 991),
    ("Health", 828),
    ("Education", 526),
    ("State Pensions", 502),
    ("National Debt Interest", 224),
    ("Defence", 212),
    ("Criminal Justice", 171),
    ("Transport", 171),
    ("Business and Industry", 102),
    ("Government Administration", 86),
    ("Culture", 65),
    ("Environment", 65),
    ("Housing and Utilities", 61),
    ("Overseas Aid", 45),
    ("UK contributions to the EU budget", 29),
]
TOTAL_TAX = 4078
INTRO_TABLE = "\n".join(
    ["| Current level (£)"]
    + [f"{name} | {amount}" for name, amount in BASELINE]
    + [f"Total tax (£) | {TOTAL_TAX}"]
)
INTRO_PURPOSE = (
    "The purpose of this task is to compare current tax and spending levels to alternative "
    "tax and spending proposals. The proposals might change the overall amount of tax paid by "
    "individuals, or change the amount spent on different categories, or both. You will be "
    "asked to indicate which tax and spending levels you would prefer."
)
INTRO = "\n\n".join([INTRO_LEAD, INTRO_TAX, INTRO_TABLE, INTRO_PURPOSE])

# --- the words: exp_1_p_2.png (a task page), word for word ------------------------------------
TASK_HEADING = (
    "Consider the current tax and spend levels and the proposed tax and spend levels given "
    "below, for an individual with a yearly income of £23200."
)
TASK_HEADER = "| Current level (£) | Proposed level (£) | Change (£) | Change (%)"
SUMMARY_LEAD = "Under the proposed tax plan, compared with current tax and spending levels:"
OTHERS_BULLET = "Spending on all other categories would stay the same."
QUESTION = "Which tax and spending levels do you prefer?"
ANSWERS = ["I prefer the current levels", "I prefer the proposed changes", "I am not sure"]
ENUMERATION = "; ".join(f'{i} means "{a}"' for i, a in enumerate(ANSWERS, 1)) + "."


def tax_bullet(word: str) -> str:
    return f"The total tax paid would {word}."


def spending_bullet(name: str, word: str) -> str:
    return f"Spending on {name} would {word}"  # no full stop: as the screenshot prints it


# The screenshot, typed from exp_1_p_2.png by eye in this layout (treat_no 1466). check_screenshot
# renders treat_no 1466 through the template and requires this exact text.
TASK_SCREENSHOT = """\
Consider the current tax and spend levels and the proposed tax and spend levels given below, \
for an individual with a yearly income of £23200.

| Current level (£) | Proposed level (£) | Change (£) | Change (%)
Welfare | 991 | 981 | -£10 | -1%
Health | 828 | 864 | +£36 | +4.3%
Overseas Aid | 45 | 19 | -£26 | -57%
Total tax | 4078 | 4078 | £0 | 0%

Under the proposed tax plan, compared with current tax and spending levels:
- The total tax paid would stay the same.
- Spending on Welfare would decrease
- Spending on Health would increase
- Spending on Overseas Aid would decrease
- Spending on all other categories would stay the same."""

# --- the words: exp2_yg.png (the validation screen), word for word -------------------------
VALIDATION_TEXT = """\
We are now going to ask you about how the UK government spends the money you pay in tax.

Under the current tax system, an individual in the UK earning £23200 each year would typically \
pay £4078 in income tax and national insurance contributions.

The table below shows how these taxes are currently allocated to different spending categories \
('Current') and also an alternative proposal, where the amount of tax and how that tax is spent \
are different ('Proposed').

| Current (£) | Proposed (£) | Change (£) | Change (%)
Health | 828 | 951 | +£123 | +15%
Welfare | 991 | 1061 | +£70 | +7%
State Pensions | 502 | 565 | +£63 | +13%
Education | 526 | 584 | +£58 | +11%
Criminal Justice | 171 | 183 | +£12 | +7%
Housing and Utilities | 61 | 73 | +£12 | +19%
Environment | 65 | 76 | +£11 | +17%
Transport | 171 | 180 | +£9 | +5%
Defence | 212 | 218 | +£6 | +3%
National Debt Interest | 224 | 224 | £0 | 0%
Government Administration | 86 | 86 | £0 | 0%
Culture | 65 | 55 | -£10 | -15%
Business and Industry | 102 | 89 | -£13 | -12%
UK contributions to the EU budget | 29 | 12 | -£17 | -58%
Overseas Aid | 45 | 20 | -£25 | -55%
Total tax | 4078 | 4377 | +£299 | +7%

Under the proposed plan, compared with current levels, both total spending and total taxes \
would increase by an average of £299 (7%) per person."""
VALIDATION_QUESTION = (
    "You may like some of the proposed changes and dislike others. Overall, which do you prefer?"
)

# --- persona ---------------------------------------------------------------------------------
# field -> (.sav variable, codes blanked). Every other labelled code is written as its label.
PERSONA: dict[str, tuple[str, set[int]]] = {
    "gender": ("profile_gender", {8, 9}),
    "education": ("profile_education_level", {19, 20, 98, 99}),
    "income": ("profile_gross_household", {16, 17, 98, 99}),
    "region": ("profile_GOR", {13, 98, 99}),
    "marital_status": ("profile_marital_stat", {8, 9}),
    "social_grade": ("profile_socialgrade_cie", {7, 8, 98, 99}),
    "employment": ("profile_work_stat", {98, 99}),
    "party_id": ("partyid_2017", {99, 998, 999}),
    "ideology": ("politics_scale_profile_update", {8, 98, 99}),
    "vote_2017": ("pastvote_2017", {99, 998, 999}),
    "voted_2017": ("voted2017", {99, 998, 999}),
    "eu_referendum_vote": ("pastvote_EURef", {4, 8, 9}),
}
AGE_MISSING = {-9, -8}
AGE_MAX = 100  # an age above this is blanked: one validation respondent is recorded as 118
AGE_IMPLAUSIBLE = 1
NOT_IN_VALIDATION = {"party_id"}  # partyid_2017 is not in the validation file


def persona_fields(experiment: str) -> list[str]:
    fields = [f for f in PERSONA if experiment == "proposals" or f not in NOT_IN_VALIDATION]
    return ["age", *fields]


def typography(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}.items():
        s = s.replace(a, b)
    return s.replace("\xa0", " ")


def repair(s: str) -> str:
    """The validation file's labels: UTF-8 bytes that were decoded as cp1252."""
    try:
        return s.encode("cp1252").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return s


# --- reading the deposit -----------------------------------------------------------------------
@cache
def main_sav() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(MAIN_SAV))
    return df, meta


@cache
def validation_sav() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(VALIDATION_SAV))
    return df, meta


@cache
def allocations() -> pd.DataFrame:
    return pd.read_csv(ALLOCATIONS, dtype=str, keep_default_na=False)


def pounds(s: str) -> int:
    m = re.fullmatch(r"([+-]?)£(\d+)", s)
    assert m, s
    return int(m.group(2)) * (-1 if m.group(1) == "-" else 1)


def percent(s: str) -> float:
    m = re.fullmatch(r"([+-]?)(\d+(?:\.\d+)?)%", s)
    assert m, s
    return float(m.group(2)) * (-1 if m.group(1) == "-" else 1)


def direction(change: int) -> str:
    return "increase" if change > 0 else "decrease" if change < 0 else "stay the same"


def check_allocations(a: pd.DataFrame) -> None:
    """Every fact the docstring states about the 20,000 proposals."""
    assert len(a) == N_ALLOCATIONS
    assert [int(x) for x in a["treat_no"]] == list(range(1, N_ALLOCATIONS + 1))
    order = [name for name, _ in BASELINE]
    baseline = dict(BASELINE)
    for rec in a.to_dict("records"):
        names = [rec[f"policy_{k}"] for k in (1, 2, 3)]
        pos = [order.index(n) for n in names]
        assert pos == sorted(pos) and len(set(pos)) == 3, rec["treat_no"]
        total = 0
        for k, name in zip((1, 2, 3), names, strict=True):
            cur, prop = int(rec[f"policy_{k}_current"]), int(rec[f"policy_{k}_proposed"])
            chg = pounds(rec[f"policy_{k}_change_pound"])
            assert cur == baseline[name] and prop - cur == chg != 0, rec["treat_no"]
            assert rec[f"policy_{k}_text"] == direction(chg), rec["treat_no"]
            pct = percent(rec[f"policy_{k}_change_pct"])
            assert pct == 0 or (pct > 0) == (chg > 0), rec["treat_no"]
            assert abs(pct - 100 * chg / cur) < 5, rec["treat_no"]
            total += chg
        tax = pounds(rec["total_tax_change_pounds"])
        assert int(rec["total_tax_proposed"]) - TOTAL_TAX == tax, rec["treat_no"]
        assert abs(tax - total) <= 2, rec["treat_no"]  # whole pounds: rounding only
        assert rec["total_tax_text"] == direction(tax), rec["treat_no"]
        tpct = percent(rec["total_tax_change_pct"])
        assert tpct == 0 or (tpct > 0) == (tax > 0)
        assert abs(tpct - 100 * tax / TOTAL_TAX) < 1


def check_validation_screen() -> None:
    """The validation table adds up: proposed = current + change, the total too."""
    table = VALIDATION_TEXT.split("\n\n")[3].split("\n")
    assert table[0] == "| Current (£) | Proposed (£) | Change (£) | Change (%)"
    baseline = dict(BASELINE)
    total = 0
    names = []
    for line in table[1:-1]:
        name, cur, prop, chg, pct = line.split(" | ")
        assert int(cur) == baseline[name] and int(prop) - int(cur) == pounds(chg), line
        assert (percent(pct) > 0) == (pounds(chg) > 0), line
        total += pounds(chg)
        names.append(name)
    assert sorted(names) == sorted(baseline)
    name, cur, prop, chg, pct = table[-1].split(" | ")
    assert (name, int(cur), int(prop) - int(cur), pounds(chg)) == (
        "Total tax",
        TOTAL_TAX,
        total,
        total,
    )
    assert f"£{total} ({pct.lstrip('+')})" in VALIDATION_TEXT


def labels_of(meta: Any, var: str, fix: bool = False) -> dict[int, str]:
    raw = meta.variable_value_labels.get(var, {})
    return {int(k): typography(repair(v) if fix else v) for k, v in raw.items()}


def check_deposit() -> None:
    df, meta = main_sav()
    vdf, vmeta = validation_sav()
    assert len(df) == N_MAIN and df["ID"].is_unique
    assert len(vdf) == N_VALIDATION and vdf["ID"].is_unique
    for t in TASKS:
        lab = labels_of(meta, f"experiment{t}")
        assert [lab[i] for i in (1, 2, 3)] == ANSWERS, t
        assert set(df[f"experiment{t}"]) == {1, 2, 3}, t
        assert meta.column_names_to_labels[f"experiment{t}"] == QUESTION
    vlab = labels_of(vmeta, "experiment1", fix=True)
    assert [vlab[i] for i in (1, 2, 3)] == ANSWERS
    assert set(vdf["experiment1"]) == {1, 2, 3}
    assert vmeta.column_names_to_labels["experiment1"] == VALIDATION_QUESTION
    # The treatments: five per person, all distinct, all in the allocation file.
    shown = pd.concat([df[f"exp{t}"].astype(int) for t in TASKS])
    assert shown.between(1, N_ALLOCATIONS).all() and shown.is_unique
    # Persona: every code is labelled, and the two files label alike.
    for field, (var, blank) in PERSONA.items():
        lab = labels_of(meta, var)
        assert set(df[var].dropna().astype(int)) <= set(lab), field
        assert blank <= set(lab) | {98, 99, 998, 999, 8, 9}, field
        if field not in NOT_IN_VALIDATION:
            vlab = labels_of(vmeta, var, fix=True)
            used = set(vdf[var].dropna().astype(int))
            assert used <= set(lab) and all(vlab[c] == lab[c] for c in used), field
            # The one disagreement: pastvote_2017 8 and 9 (BNP, Women's Equality Party) are
            # labelled "N/A" in the validation file, and nobody in either file has them.
            differ = {c for c in set(lab) | set(vlab) if lab.get(c) != vlab.get(c)}
            assert differ == ({8, 9} if field == "vote_2017" else set()), (field, differ)
            assert not used & differ and not set(df[var].dropna().astype(int)) & differ
    for d, implausible in ((df, 0), (vdf, AGE_IMPLAUSIBLE)):
        ages = d["age"].dropna().astype(int)
        assert (ages > AGE_MAX).sum() == implausible
        assert set(ages[ages <= AGE_MAX]) - AGE_MISSING <= set(range(18, AGE_MAX + 1))
    # What is blanked, by label: only non-answers and sentinels (read, not assumed).
    nonanswer = re.compile(
        r"^(Don't know|Prefer not to (say|answer)|Skipped|Not Asked|Non UK & Invalid|"
        r"Refused|Unknown|Can't remember)$"
    )
    for field, (var, blank) in PERSONA.items():
        lab = labels_of(meta, var)
        for code in blank:
            if code in lab:
                assert nonanswer.match(lab[code]), (field, code, lab[code])
        kept = {c: v for c, v in lab.items() if c not in blank}
        assert not any(nonanswer.match(v) for v in kept.values()), (field, kept)
    # The two samples are different people: one ID names different respondents.
    m = df.merge(vdf, on="ID", suffixes=("_m", "_v"))
    assert (m["W8_m"] != m["W8_v"]).mean() > 0.99


def persona_columns(d: pd.DataFrame, meta: Any, fields: list[str], fix: bool) -> pd.DataFrame:
    out = pd.DataFrame(index=d.index)
    age = d["age"].astype("Int64")
    out["age"] = age.where(~age.isin(AGE_MISSING) & (age <= AGE_MAX))
    for field in fields[1:]:
        var, blank = PERSONA[field]
        lab = labels_of(meta, var, fix)
        out[field] = [
            None if pd.isna(v) or int(v) in blank else lab[int(v)] for v in d[var].tolist()
        ]
    return out


# --- rendering the task screen -----------------------------------------------------------------
def row_line(name: str, cur: str, prop: str, chg: str, pct: str) -> str:
    return f"{name} | {cur} | {prop} | {chg} | {pct}"


def slot_level(rec: dict[Any, Any], k: int) -> tuple[str, str]:
    """(table line, bullet) for policy slot k of one proposal."""
    line = row_line(
        rec[f"policy_{k}"],
        rec[f"policy_{k}_current"],
        rec[f"policy_{k}_proposed"],
        rec[f"policy_{k}_change_pound"],
        rec[f"policy_{k}_change_pct"],
    )
    return line, spending_bullet(rec[f"policy_{k}"], rec[f"policy_{k}_text"])


def tax_level(rec: dict[Any, Any]) -> tuple[str, str]:
    line = row_line(
        "Total tax",
        str(TOTAL_TAX),
        rec["total_tax_proposed"],
        rec["total_tax_change_pounds"],
        rec["total_tax_change_pct"],
    )
    return line, tax_bullet(rec["total_tax_text"])


DIMS = ("row1", "row2", "row3", "tax")


def levels_of(rec: dict[Any, Any]) -> dict[str, tuple[str, str]]:
    return {
        "row1": slot_level(rec, 1),
        "row2": slot_level(rec, 2),
        "row3": slot_level(rec, 3),
        "tax": tax_level(rec),
    }


def task_screen(lv: dict[str, tuple[str, str]]) -> str:
    table = "\n".join([TASK_HEADER] + [lv[d][0] for d in DIMS])
    bullets = "\n".join(
        [SUMMARY_LEAD]
        + [f"- {lv['tax'][1]}"]
        + [f"- {lv[d][1]}" for d in DIMS[:3]]
        + [f"- {OTHERS_BULLET}"]
    )
    return "\n\n".join([TASK_HEADING, table, bullets])


def render(lv: dict[str, tuple[str, str]]) -> str:
    return "\n\n".join([INTRO, task_screen(lv)])


def template_text() -> str:
    lv = {d: (f"{{{d}}}", f"{{{d}.bullet}}") for d in DIMS}
    return render(lv)


def check_screenshot() -> None:
    rec = allocations().iloc[SCREENSHOT_TREAT - 1].to_dict()
    assert int(rec["treat_no"]) == SCREENSHOT_TREAT
    assert task_screen(levels_of(rec)) == TASK_SCREENSHOT


@cache
def level_codes() -> dict[str, dict[tuple[str, str], int]]:
    """Per dimension: (line, bullet) -> code, for the proposals fielded only (a level never
    shown would fail QC rule 2), numbered by first appearance in treat_no order."""
    df, _ = main_sav()
    fielded = set(pd.concat([df[f"exp{t}"].astype(int) for t in TASKS]))
    codes: dict[str, dict[tuple[str, str], int]] = {d: {} for d in DIMS}
    for rec in allocations().to_dict("records"):
        if int(rec["treat_no"]) not in fielded:
            continue
        for d, lv in levels_of(rec).items():
            codes[d].setdefault(lv, len(codes[d]) + 1)
    return codes


def var(d: str, t: int) -> str:
    return f"{d}_t{t}"


def condition_vars(t: int) -> list[str]:
    return [var(d, t) for d in DIMS]


# --- the coded files ---------------------------------------------------------------------------
def prep_proposals() -> pd.DataFrame:
    check_allocations(allocations())
    check_screenshot()
    check_deposit()
    df, meta = main_sav()
    alloc = allocations().to_dict("records")
    codes = level_codes()
    out = pd.DataFrame({"ID": df["ID"].astype(int)})
    for t in TASKS:
        recs = [alloc[int(x) - 1] for x in df[f"exp{t}"]]
        for d in DIMS:
            out[var(d, t)] = [codes[d][levels_of(r)[d]] for r in recs]
        out[f"choice_t{t}"] = df[f"experiment{t}"].astype(int)
    out = pd.concat([out, persona_columns(df, meta, persona_fields("proposals"), False)], axis=1)
    return out.sort_values("ID").reset_index(drop=True)


def prep_validation() -> pd.DataFrame:
    check_validation_screen()
    check_deposit()
    vdf, vmeta = validation_sav()
    out = pd.DataFrame(
        {
            "participant": [f"validation-{int(i)}" for i in vdf["ID"]],
            "proposal": 1,
            "choice": vdf["experiment1"].astype(int),
        }
    )
    out = pd.concat([out, persona_columns(vdf, vmeta, persona_fields("validation"), True)], axis=1)
    return out


# --- the recipes -------------------------------------------------------------------------------
def build_cells(wide: pd.DataFrame) -> list[list[int]]:
    """The cells drawn (four codes each). Each is checked to render, through the template,
    exactly what `render` writes for its proposal."""
    codes = level_codes()
    back = {d: {c: lv for lv, c in codes[d].items()} for d in DIMS}
    tpl = template_text()
    per_resp: dict[int, list[tuple[int, ...]]] = {}
    drawn: set[tuple[int, ...]] = set()
    for t in TASKS:
        for rec in wide[["ID", *condition_vars(t)]].itertuples(index=False):
            cell = tuple(int(v) for v in rec[1:])
            per_resp.setdefault(int(rec[0]), []).append(cell)
            drawn.add(cell)
    assert all(len(v) == len(set(v)) for v in per_resp.values()), "a table shown twice"
    assert len(drawn) == N_TABLES, len(drawn)  # 17,665 proposals, two print identically
    for cell in drawn:
        lv = {d: back[d][c] for d, c in zip(DIMS, cell, strict=True)}
        filled = tpl
        for d in DIMS:
            filled = filled.replace(f"{{{d}.bullet}}", lv[d][1])
        for d in DIMS:
            filled = filled.replace(f"{{{d}}}", lv[d][0])
        assert filled == render(lv), cell
    size = 1
    for d in DIMS:
        size *= len(codes[d])
    assert size < 2**63, size
    return sorted(list(c) for c in drawn)


def dimensions() -> dict[str, dict[str, Any]]:
    codes = level_codes()
    return {
        d: {
            "var": var(d, 1),
            "levels": {
                c: {"level": line, "text": line, "parts": {"bullet": bullet}}
                for (line, bullet), c in codes[d].items()
            },
        }
        for d in DIMS
    }


TITLE = {
    "proposals": (
        "Tax summary experiment: five times, the current UK tax and spending levels for a "
        "£23,200 income against a proposal changing three of thirteen spending categories "
        "and the total tax by drawn amounts, and which the respondent prefers (YouGov, Great "
        "Britain, October 2018)"
    ),
    "validation": (
        "Tax summary validation: the current UK tax and spending levels for a £23,200 income "
        "against one proposal changing every category and raising tax by £299, and which the "
        "respondent prefers (YouGov, Great Britain)"
    ),
}
LICENCE = (
    "Harvard Dataverse doi:10.7910/DVN/8LXNQK states no licence; its terms read 'This dataset "
    "is made available with limited information on how it can be used. You may wish to "
    "communicate with the Contact(s) specified before use.' (read via the Dataverse API on 16 "
    "Dec 2026). Built on rich's approval (16 Dec 2026), as for 0EIQXL and osf_yu4cg."
)
PAPER = (
    'Barnes L, Blumenau J & Lauderdale BE, "Measuring Attitudes Toward Public Spending Using a '
    'Multivariate Tax Summary Experiment", American Journal of Political Science 66(1): 205-21 '
    "(2022). Replication data: Harvard Dataverse doi:10.7910/DVN/8LXNQK."
)
PERSONA_NOTE = """\
PERSONA (YouGov panel profile variables, not asked on the experiment's screens): age, gender,
education, gross household income, region, marital status, social grade (chief income earner),
work status; and, political, KEPT: party identification (main survey only), left-right
self-description, 2017 general election vote and turnout, 2016 EU referendum vote. Kept because
they are profile answers, not answers given after the tables; the condition names no party,
politician or ideology and says nothing about what any group thinks; rich ruled (16 Dec 2026)
that party vote and left-right are acceptable beside a non-party stimulus; the authors use them
as moderators. The case against: tax and spending preferences are political, and "UK
contributions to the EU budget" is one of the varied categories. Don't know, Prefer not to
say/answer, Refused, Unknown, Can't remember and "Non UK & Invalid" blank."""


def notes(experiment: str) -> str:
    if experiment == "proposals":
        return f"""\
{PAPER}

GENERATED by scripts/gen_8LXNQK.py; every judgement is in its docstring.

YouGov, 3,533 respondents, 3-7 October 2018. After an introduction page showing how the
£4,078 in tax paid on a £23,200 income is allocated across fifteen categories, five task pages,
each comparing the current levels with a proposal (pre-drawn by the authors, one of 20,000)
changing three of thirteen categories and, in about two thirds, the total tax by the same net
amount. Each page asks which tax and spending levels the respondent prefers.

WORDING. The two screenshots of the fielded screens (exp_1_p_1.png, exp_1_p_2.png) and the
allocation file's strings, word-for-word. The condition is the introduction page whole, then
the task page: heading, table, and the bullet list with the screen's own punctuation (the
three spending bullets have no full stop). OURS: tables as lines with " | " between cells,
"- " before each bullet, blank lines between parts. Neither screen shows a task number.

ARMS. A sparse template: the three category lines (each with its bullet) and the total-tax
line are four dimensions whose levels are the distinct lines printed; the cells are the
17,664 distinct tables the 17,665 fielded proposals print; nobody saw a table twice.

OUTCOME. One per task: "Which tax and spending levels do you prefer?", nominal 1-3 in the
deposit's codes and the screen's order: 1 "I prefer the current levels", 2 "I prefer the
proposed changes", 3 "I am not sure" (the enumeration is OUR words; "I am not sure" is one of
the options offered, as in 0EIQXL). The authors model the three as ordered (current < not
sure < proposed); the row does not claim it. No answer is missing.

{PERSONA_NOTE}

Reproduced from the built rows (no published estimate is recomputable: the authors' are Stan
posteriors): the answer table per task and its chi-squared test, the distribution of "not
sure" counts per respondent, and, per category and for the total tax, the sum of the change
in pounds by answer, the number of tasks changing it and the SD of the nonzero changes, all
from analysis.R's data steps run in R on the deposit and pinned."""
    return f"""\
{PAPER}

GENERATED by scripts/gen_8LXNQK.py; every judgement is in its docstring.

The authors' validation survey (YouGov, 3,587 respondents; the deposit does not record the
date): everyone saw ONE screen (exp2_yg.png) comparing the current allocation of all fifteen
categories with the budget their model estimated the public prefers (total tax +£299), and
answered one question. One arm; nothing was randomised.

WORDING. The screenshot, word-for-word: the screen's text, the table in the screen's order
with its percentages as printed, and the summary sentence. OURS: the table as lines with " | "
between cells, blank lines between parts. 'Current' and 'Proposed' in straightened quotes.

OUTCOME. "You may like some of the proposed changes and dislike others. Overall, which do you
prefer?", nominal 1-3 as in 8LXNQK_proposals. No answer is missing.

The participant id is written "validation-<ID>": the deposit's IDs restart at 1 and name
different people from the main survey's (age, region and weight disagree).

{PERSONA_NOTE}

Reproduced from the built rows: the manuscript's weighted shares (W8 joined from the deposit),
pinned from R."""


def outcome_question(question: str) -> str:
    return f"{question} {ENUMERATION}"


def recipe(experiment: str) -> dict[str, Any]:
    head: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": experiment,
        "title": TITLE[experiment],
        "data_file": DATA_FILE[experiment],
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "ID" if experiment == "proposals" else "participant",
        "notes": notes(experiment),
    }
    scale = {"min": 1, "max": 3, "nominal": True}
    persona = {"persona_map": {f: f for f in persona_fields(experiment)}}
    if experiment == "validation":
        return (
            head
            | {
                "condition": {
                    "source_var": "proposal",
                    "factors": [],
                    "considered_and_rejected": {
                        "W8": "survey weight",
                    },
                    "arms": [
                        {"raw": 1, "condition_num": 0, "factors": {}, "text": VALIDATION_TEXT}
                    ],
                },
                "outcomes": [
                    {
                        "var": "choice",
                        "task_num": 0,
                        "question": outcome_question(VALIDATION_QUESTION),
                        "scale": scale,
                    }
                ],
                "response_recode": {1: 1, 2: 2, 3: 3},
                "missing_codes": [],
            }
            | persona
        )
    cells = build_cells(pd.read_csv(RAW / DATA_FILE["proposals"]))
    return (
        head
        | {
            "condition": {
                "considered_and_rejected": {
                    "W8": "survey weight",
                    "starttime_endtime": "interview timestamps (process data)",
                },
                "template": {
                    "sparse": True,
                    "text": template_text(),
                    "dimensions": dimensions(),
                    "cells_drawn": [_Flow(c) for c in cells],
                },
            },
            "outcomes": [
                {
                    "var": f"choice_t{t}",
                    "task_num": t - 1,
                    "question": outcome_question(QUESTION),
                    "scale": scale,
                    **({"condition_vars": condition_vars(t)} if t > 1 else {}),
                }
                for t in TASKS
            ],
            "response_recode": {1: 1, 2: 2, 3: 3},
            "missing_codes": [],
        }
        | persona
    )


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump(experiment: str) -> str:
    return yaml.dump(
        recipe(experiment), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100
    )


def prep(experiment: str) -> pd.DataFrame:
    return prep_proposals() if experiment == "proposals" else prep_validation()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for e in EXPERIMENTS:
            path = RAW / DATA_FILE[e]
            prep(e).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    status = 0
    for e in EXPERIMENTS:
        text = dump(e)
        if args.check:
            same = RECIPE[e].exists() and RECIPE[e].read_text() == text
            print(("matches " if same else "DIFFERS ") + RECIPE[e].name)
            status |= 0 if same else 1
        else:
            RECIPE[e].write_text(text)
            print(f"wrote {RECIPE[e].relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
