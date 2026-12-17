#!/usr/bin/env python3
"""Write recipes/reshare_858260_w1.yaml and _w2.yaml: given two imaginary years of their own
life, described on seven wellbeing dimensions (physical and mental health, loneliness,
household disposable income, employment, housing, neighbourhood safety), which do people
prefer?

    uv run python scripts/gen_reshare_858260.py --prep    # check the files, write the coded CSVs
    uv run python scripts/gen_reshare_858260.py           # write the recipes
    uv run python scripts/gen_reshare_858260.py --check   # exit 1 if a recipe differs

Ta A, Van Landeghem B, Tsuchiya A, "Eliciting public preferences across health and wellbeing
dimensions: an equivalent income value set for SIPHER-7", Health Economics 33(12), 2723-2741
(2024), doi:10.1002/hec.4890 (open access, CC BY; White Rose eprint 215853). Data: UK Data
Service ReShare record 858260, "Eliciting Public Preferences Across Health and Wellbeing
Dimensions: An Equivalent Income Value Set for SIPHER-7, 2020-2021", doi:10.5255/UKDA-SN-858260,
SAFEGUARDED (the bundle is `ukda_eul`, registered users), downloaded by rich with his UKDS
login, 17 Dec 2026. PureProfile online panel, UK adults; wave 1 October-November 2020, wave 2
November 2021.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

DATA HANDLING. UKDS safeguarded data. This script reads respondent rows locally and writes the
coded CSVs beside the deposit (gitignored); it prints nothing but counts. Nothing from it goes
to Jev or any other service.

FILES (data/raw/reshare_858260/, gitignored)
  858260_readme.txt, reshare_record.json (the record's JSON export: licence, dates).
  bundle/858260_bundle/
    TheMainSurveyDevelopment/2.3 .../SIPHER7-6-1-1-Main_Survey_Oct2020.qsf: the fielded Qualtrics
        survey. THE AUTHORITY ON EVERY WORD BELOW, and on the design: each choice block's
        loop-and-merge table holds the fourteen words or amounts shown in each of its ten tasks.
    TheMainDCEDataFiles/3. .../SIPHER7-Personal-6-1-1.xlsx: tabs WAVE1 (3,373 people, plus two
        empty trailing rows), WAVE2 (3,557), recontacted (wave-2 panel id -> wave-1 panel id).
        One row per person; `choice_1` .. `choice_1200` hold the answers, ten filled per person.
    TheMainDCEDataFiles/3. .../201025-Soft-launch-design-income1..10.dta: the authors' design in
        codes, one row per task and alternative, with the income shown in pounds a month.
    TheMainDCEDataFiles/3. .../20022023-full-reshaped-...dta: the authors' analysis file (138,600
        rows: person x task x alternative; truncated, see below), used only by the test.
    TheAnalysisFiles/4. .../SIPHER-DO-Main-survey-2waves-mixlogit-revision.do: their Stata code.
  paper/paper.pdf -> paper/paper.txt (`pdftotext -layout`), the article (White Rose eprint
    215853, fetched 17 Dec 2026).

THE DESIGN (qsf survey flow; article section 2.5). Consent; then `Intro`: an explanation page
(QID16) and the respondent's own state on the seven dimensions, then household size; then
`Practice` (three practice tasks); then a branch on the income answer to one of TEN income
variants (deciles of UKHLS disposable income; "I prefer not to answer" goes to the fourth, as
the article says), and within it a block randomiser showing ONE of twelve blocks. Each block
is a static loop of ten tasks, shown in random order (`Randomization: All`), every task the
same screen: two scenarios, A and B, as a table of seven rows. The variants differ only in
the incomes shown: the five income levels are 40, 60, 80, 100 and 120 per cent of the
variant's reference income (the article's Table 1). So a screen is fixed by (variant, block,
task): 10 x 12 x 10 = 1,200 screens. Then `Feedback`, `General_Qs` (year of birth, couple or
single, qualifications, general health, dependent children), `COVID19`, `End`.

THE DEPOSIT'S CODES. `choice_N`, N = 1..1200, in the survey flow's order: N = (10 - variant) x
120 + (block - 1) x 10 + task. This is asserted, not assumed: under it, every one of the 2,400
(task, alternative) rows of the authors' design files names the same seven words or amount as
the qsf's loop table, through one fixed code -> word map per attribute (the authors' codes,
which the do-file reorders; asserted injective), and each design file's income in pounds is
the month figure the qsf prints. Each person has exactly ten answers, all inside one block of
one variant; their variant always matches their own income answer (prefer-not -> 4). Answer
1 = scenario A, 2 = B: the 65 blocks whose options were coded 1/5 carry the recode 1/5 -> 1/2,
the other 55 are coded 1/2, and the do-file reads 1 as A (`pchoice = 1 if choice_ == 1 &
alt == 1`).

WAVE 2. The deposit holds only the October 2020 instrument. The article: "For the purpose of
this study, the two waves of the survey were set up identically to each other" and "We
repeated the same DCE survey for a second" wave; the do-file reads both waves' `choice_N` with
the same design files. So wave 2's screens are rendered from the same qsf. Its persona codes
take the qsf's labels on the same evidence; every value set equals wave 1's (asserted). What
changed between waves lies outside the rows: the COVID-19 block (not used).

TWO RECIPES, ONE STUDY. `reshare_858260_w1` and `_w2`, study_id `reshare_858260`, so a person in
both waves keeps one participant id (the Innovation Panel's rule; rule 24 counts within a
recipe, and a person whose income and block repeat between waves meets the same screens
again, so one recipe could not hold both). The link: the deposit's `recontacted` tab maps each
re-invited wave-2 panel id to a wave-1 one, and the authors' `repeat` flag marks the 1,185 the
article counts as both-wave respondents (P1 = P2 = 1,185). Three more pairs are linked by the
tab but carry `repeat` = 0; the authors keep them apart, and so does this build. A linked
wave-2 person takes the wave-1 `ResponseID` as participant id; everyone else their own.

WHAT EACH ROW SAYS (the condition)
  1. QID16's explanation, word-for-word: its two opening sentences, the seven dimensions as a
     list (the qsf's bullets), and its paragraph "We will show you two imaginary life
     scenarios at a time ... go back to "normal" after that." DROPPED: its last sentence,
     "Before we go on to the imaginary life scenarios, ... please think about your current
     actual life situation using these dimensions.", which introduces the persona questions,
     not the scenarios. The practice block's instruction page (QID407) is not used: it repeats
     the same framing and cites the previous questions and the practice pages.
  2. The task screen's second sentence, "Everything that is not mentioned is the same for A
     and B. After one year, you will return to your normal life."
  3. The table, one block per scenario under the screen's own column heading ("A", "B"), each
     row the screen's row label and that scenario's cell, word-for-word from the loop table:
     "- You accomplish less because of physical health: Little of the time". The amount of
     income is the one the respondent's variant showed ("£220/month or £60/week").
  OURS: the line breaks and the "- " before each list line. MOVED: the screen's first
  sentence, which asks the question, opens the outcome, after the table (rather than before
  it), so the question is the outcome's. DROPPED: "I prefer..." (the answer stem).

DIMENSIONS. Fourteen: seven attributes for A, then B, in the table's order. Codes ours, in the
article's Table 1 order (1 = best; employment 1 full-time ... 6 not working). Income: one
level per distinct text shown, 46 in all, coded in ascending order and named by its words
(three month amounts appear with two different week amounts, so are two levels each). The same words are one level whichever variant showed them (£560 a month is the
lowest variant's 100% and the third's 40%), because a level is what the screen said; the
percentage of the band's reference follows from the amount and the persona's income band.
Every level of every dimension occurs. Sparse; `cells_drawn` lists the screens each wave holds.
The ten tasks of any block are ten different screens (asserted), so no person meets a prompt
twice.

OUTCOME. The screen's question, word-for-word, "Please imagine a year of your life, to take
place in the next three to five years. If a year of your life in the near future could be
like A or B, which would you prefer?", then OURS: '1 means "Life scenario A"; 2 means "Life
scenario B".' (the answer options' own words), nominal 1-2. Ten slots, one per task of the
block (task_num = task - 1, the loop row, NOT the display order, which was randomised and not
recorded).

PERSONA. Asked BEFORE the choices (`Intro`): gender; the seven SIPHER-7 self-reports (physical
and mental health effect in the past four weeks, loneliness, household disposable income
band, main daily activity, home, neighbourhood safety); household size. Asked AFTER (in
`General_Qs`, stable facts no screen could move): age, couple or single, qualification,
general health, dependent children. Labels are the qsf's, each with its recode; "I prefer not
to answer" (-9) is blank; "Other (please describe if you wish)" (-7) reads "Other", and
"Other qualification (please describe if you wish)" reads "Other qualification" (the
invitation to type dropped; the typed text is not used). Household size: "I am living alone (1 person)" -> "1", "5 or more
people" -> "5 or more" (CONVENTIONS, household size top codes; the label itself says so).
Own field names throughout, as the deposit's schemes have no crosswalk entry (the income band
is disposable income AFTER housing costs, not the canonical gross household income). Age:
wave 1 asked year of birth, stored as its recode (1 = 2002 ... 103 = 1900), so age = code + 17,
the authors' `Age-recoded` on every row but one (asserted; the code, which is the answer, is
used); wave 2's `Age` is already in years (18-99; equal to `Age-recoded`). Dependent children
(QID64, tick all that apply) is read from the ticks: Yes if only "Yes, aged ..." options, No
if only "No", blank otherwise (prefer not, nothing, or Yes and No together). The authors'
`kids_recode` is not used: it disagrees with the ticks on a few dozen rows in each wave (for
instance "No" alone coded as not answered). The respondent's own income band also chose which amounts they saw; the
conditions print amounts, never the band, and state no attitude, so nothing follows by
substitution. Not used: the feedback statements and comments (about the tasks), the COVID-19
block (asked after, and it differs between waves), durations, panel ids.

EXCLUDED. Wave 1's two trailing rows with no data. Nobody else: the deposit already removed the
speeders. The article's analyses also drop those with no household size (11 and 24), because
its income is equivalised by it; those people's choices are real answers and are built.

JEV. scripts/recipe_prep.py was NOT run (paid calls; none approved). Its four questions are
answered from the files: the assignment is the block's position in `choice_N` (mapping
asserted above); the persona is above; the non-answers are the qsf's -9 and -7 recodes; the
only directives are the branch to an income variant and the loop randomisation, both handled.

ANSWER KEY (tests/test_gen_reshare_858260.py, from the BUILT rows): every person's ten screens,
parsed back out of the condition TEXT, with the answers, are what the authors' own route gives
(the workbook's `choice_N` merged by task number with their design files and recoded as the
do-file does, written out in the test); every intact row of the authors' analysis file is one
of that person's alternatives, with its attributes, income and choice; the article's sample
sizes (3,362 and 3,533 with a household size; P1 = P2 = 1,185; C1 = 2,177; C2 = 2,348); and the
readme's own model, `clogit pchoice i.Phy i.Men i.Lon lnY i.Em i.Hou i.Saf if wave==1,
group(csid)`, fitted on the built wave-1 rows and on the authors' route, pinned to 1e-8 (the
article's own estimates are mixed logits in an appendix not deposited).

THE DEPOSITED ANALYSIS FILE IS TRUNCATED. `20022023-full-reshaped-...dta` declares 138,600 rows,
but from row 91,198 on every number reads 0 and every string is empty, and its value-label table
cannot be read (pandas and pyreadstat both stop). The 91,198 intact rows are all checked; the
clogit cannot be run on the file itself, so it is pinned on the authors' route instead.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_858260"
RAW = REPO / "data" / "raw" / STUDY_ID
BUNDLE = RAW / "bundle" / "858260_bundle"
RECORD = RAW / "reshare_record.json"
QSF = (
    BUNDLE
    / "TheMainSurveyDevelopment"
    / "2.3 The main survey development"
    / "SIPHER7-6-1-1-Main_Survey_Oct2020.qsf"
)
DATA_DIR = BUNDLE / "TheMainDCEDataFiles" / "3. The main DCE data files"
XLSX = DATA_DIR / "SIPHER7-Personal-6-1-1.xlsx"
PAPER_TXT = RAW / "paper" / "paper.txt"  # pdftotext -layout paper/paper.pdf
WAVES = (1, 2)
RECIPE = {w: REPO / "recipes" / f"{STUDY_ID}_w{w}.yaml" for w in WAVES}
DATA_FILE = {w: f"{STUDY_ID}_w{w}.csv" for w in WAVES}

N_PEOPLE = {1: 3373, 2: 3557}
N_LINKED = 1185
VARIANTS = tuple(range(1, 11))
BLOCKS = tuple(range(1, 13))
SLOTS = tuple(range(1, 11))
SIDES = ("A", "B")
ATTRS = ("physical", "mental", "lonely", "income", "employment", "housing", "safety")

# --- the words (qsf; asserted in check_instrument) -------------------------------------------
INTRO = (
    "Academics and policymakers want to know what kind of lives people would like for "
    "themselves.\n\n"
    'In the survey, you will be presented with imaginary life "scenarios". Each life scenario '
    "will be described using the following seven life dimensions:\n"
    "- Physical health and accomplishment: this captures how the state of your body affects "
    "your activities.\n"
    "- Mental health and accomplishment: this captures how the state of your mind affects your "
    "activities.\n"
    "- Loneliness: this is about whether you feel lonely for whatever reason and left out from "
    "others.\n"
    "- Disposable Income: this means the amount of money that you and your immediate family can "
    "spend each month (or week). It is your monthly (or weekly) household income (wage, "
    "pensions, benefits, etc.), after deducting your tax, national insurance, any occupational "
    "pension contributions, and after deducting your rent, mortgage payments or other housing "
    "costs.\n"
    "- Employment: this is about your main daily activity. Being self-employed counts as being "
    "employed. Being on maternity/ parental/ sick or furlough leave count as being employed.\n"
    "- Housing: this is about whether your home is in a reasonable state of repair, has "
    "reasonable facilities for cooking and washing, and provides reasonable warmth when it is "
    "cold outside.\n"
    "- Neighbourhood safety: this is about the area you live in and how safe you feel within "
    "your immediate neighbourhood.\n\n"
    "We will show you two imaginary life scenarios at a time, described using these seven life "
    "domains. We would like you to indicate which one you think is better. Please imagine that "
    'both will last for one year and, either way, your life will go back to "normal" after that.'
)
INTRO_DROPPED = (
    "Before we go on to the imaginary life scenarios, to help you get a handle on each life "
    "dimension, please think about your current actual life situation using these dimensions."
)
QUESTION = (
    "Please imagine a year of your life, to take place in the next three to five years. If a "
    "year of your life in the near future could be like A or B, which would you prefer?"
)
SAME = (
    "Everything that is not mentioned is the same for A and B. After one year, you will return "
    "to your normal life."
)
ROW_LABEL = {
    "physical": "You accomplish less because of physical health:",
    "mental": "You accomplish less because of emotional problems:",
    "lonely": "You feel lonely and isolated from others:",
    "income": "Disposable income of your household is:",
    "employment": "Your employment situation is:",
    "housing": "Your home is in a reasonable state of repair, has reasonable facilities "
    "(cooking/washing) and provides reasonable warmth:",
    "safety": "You are concerned about the safety of the neighbourhood you live in:",
}
OPTIONS = {1: "Life scenario A", 2: "Life scenario B"}
ENUMERATION = '1 means "Life scenario A"; 2 means "Life scenario B".'
OUTCOME_QUESTION = f"{QUESTION} {ENUMERATION}"

# Non-income levels: code (ours, the article's Table 1 order, 1 = best) -> the screen's words.
# "All the time" for safety is the screen's spelling (Table 1 prints "All of the time").
LEVELS: dict[str, dict[int, str]] = {
    "physical": {
        1: "None of the time",
        2: "Little of the time",
        3: "Some of the time",
        4: "Most of the time",
        5: "All of the time",
    },
    "lonely": {1: "Hardly ever", 2: "Some of the time", 3: "Often"},
    "employment": {
        1: "Full-time employed",
        2: "Part-time employed",
        3: "Job-seeking",
        4: "Full-time education/ training/ apprenticeship",
        5: "Taking care of a family member with chronic illness or disability",
        6: "Not working, and not looking for paid employment",
    },
    "housing": {1: "All true", 2: "Partly true", 3: "Not true"},
    "safety": {1: "Hardly ever", 2: "Some of the time", 3: "All the time"},
}
LEVELS["mental"] = LEVELS["physical"]
PCT = {1: 40, 2: 60, 3: 80, 4: 100, 5: 120}
# The authors' design-file codes -> ours: the do-file's recode (`replace Phy=1 if PhyH==5`, ...).
AUTHOR_COL = {
    "physical": "PhyH",
    "mental": "MenH",
    "lonely": "Lone",
    "employment": "Emp",
    "housing": "Hous",
    "safety": "Safe",
}
AUTHOR_TO_OURS = {
    "physical": {5: 1, 1: 2, 2: 3, 3: 4, 4: 5},
    "mental": {5: 1, 1: 2, 2: 3, 3: 4, 4: 5},
    "lonely": {3: 1, 1: 2, 2: 3},
    "employment": {6: 1, 1: 2, 2: 3, 3: 4, 4: 5, 5: 6},
    "housing": {3: 1, 1: 2, 2: 3},
    "safety": {3: 1, 1: 2, 2: 3},
}
INCOME_TEXT = re.compile(r"£([\d,]+)/month or £([\d,]+)/week")

# --- persona -----------------------------------------------------------------------------------
# field -> (deposit column, qsf question id): labels read from the qsf with its recodes.
PERSONA_Q = {
    "gender": ("Gender", "QID22"),
    "past_4_weeks_accomplished_less_because_of_physical_health": ("PhyHealth", "QID354"),
    "past_4_weeks_accomplished_less_because_of_emotional_problems": ("MenHealth", "QID355"),
    "feels_lonely_and_left_out": ("isolation", "QID359"),
    "household_disposable_income_after_housing_costs": ("Income", "QID353"),
    "main_daily_activity": ("Employ", "QID61"),
    "home_in_repair_with_facilities_and_warmth": ("housing", "QID358"),
    "concerned_about_neighbourhood_safety": ("safety", "QID356"),
    "household_size": ("hhsize", "QID421"),
    "couple_or_single": ("marital", "QID360"),
    "qualification": ("Degree", "QID63"),
    "general_health": ("health", "QID361"),
}
AFTER_COLS = {"marital", "Degree", "health"}  # General_Qs, after the choices; age is apart
KIDS_FIELD = "responsible_for_dependent_children_under_18"
HHSIZE_REWRITE = {"I am living alone (1 person)": "1", "5 or more people": "5 or more"}
PERSONA_FIELDS = ["age", *PERSONA_Q, KIDS_FIELD]


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def strip_html(s: str) -> list[str]:
    """The text of a qsf field, one entry per line or table cell, typography normalised."""
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"</(td|tr|div|p|li)>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return [norm(line) for line in s.split("\n") if norm(line)]


@cache
def qsf() -> dict[str, Any]:
    out: dict[str, Any] = json.loads(QSF.read_text(encoding="utf-8"))
    return out


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["PrimaryAttribute"]: e["Payload"] for e in qsf()["SurveyElements"] if e["Element"] == "SQ"
    }


@cache
def blocks() -> dict[str, dict[str, Any]]:
    out = {}
    for e in qsf()["SurveyElements"]:
        if e["Element"] == "BL":
            pay = e["Payload"]
            for b in pay.values() if isinstance(pay, dict) else pay:
                out[b["ID"]] = b
    return out


def block_name(b: dict[str, Any]) -> str:
    return str(b["Description"]).strip()


def dce_block(variant: int, block: int) -> dict[str, Any]:
    name = f"MainBlock{block}" + ("" if variant == 1 else f"-{variant}")
    (b,) = [b for b in blocks().values() if block_name(b) == name]
    return b


def labels(qid: str) -> dict[int, str]:
    """Recode -> the option's words, as the deposit stores them."""
    q = questions()[qid]
    recode = q.get("RecodeValues") or {k: k for k in q["Choices"]}
    return {int(recode[k]): " ".join(strip_html(v["Display"])) for k, v in q["Choices"].items()}


def check_record() -> None:
    rec = json.loads(RECORD.read_text())
    assert rec["access_category"] == "safeguarded"
    lic = {d["main"]: (d["security"], d["license"]) for d in rec["documents"]}
    assert lic["858260_bundle.zip"] == ("validuser", "ukda_eul"), lic
    assert rec["collection_dates"] == {"date_from": "2020-10-01", "date_to": "2021-11-30"}
    assert rec["country"] == ["United Kingdom"]
    assert rec["doi"] == "10.5255/UKDA-SN-858260"


def check_instrument() -> None:
    """Every fixed word is the qsf's; the flow is as described."""
    q16 = strip_html(questions()["QID16"]["QuestionText"])
    flat = " ".join(q16)
    intro_flat = norm(INTRO.replace("\n- ", " ").replace("\n", " "))
    assert flat == f"{intro_flat} {INTRO_DROPPED}", "QID16"
    # The survey flow, top level.
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    std = [block_name(blocks()[f["ID"]]) for f in flow if f["Type"] == "Standard"]
    assert std == ["Intro_ALL", "Intro", "Practice", "Feedback", "General_Qs", "COVID19", "End"]
    # Ten income branches between Practice and Feedback, each one randomiser over its twelve.
    inc = labels("QID353")
    choice_to_code = questions()["QID353"]["RecodeValues"]
    branches = [
        f for f in flow if f["Type"] == "Branch" and f["Flow"][0]["Type"] == "BlockRandomizer"
    ]
    assert len(branches) == 10
    seen = set()
    for br in branches:
        logic = [v for v in br["BranchLogic"]["0"].values() if isinstance(v, dict)]
        codes = {int(choice_to_code[v["LeftOperand"].rsplit("/", 1)[1]]) for v in logic}
        variant = max(codes)
        assert codes == ({4, -9} if variant == 4 else {variant}), codes
        (rnd,) = br["Flow"]
        assert int(rnd["SubSet"]) == 1 and len(rnd["Flow"]) == 12
        names = {block_name(blocks()[x["ID"]]) for x in rnd["Flow"]}
        assert names == {block_name(dce_block(variant, b)) for b in BLOCKS}
        seen.add(variant)
    assert seen == set(VARIANTS)
    assert inc[-9] == "I prefer not to answer"
    # Every choice block: a ten-row static loop in random order, one question, this screen.
    screen = [QUESTION, SAME, "Domain", "A", "B"]
    for i, a in enumerate(ATTRS, 1):
        screen += [ROW_LABEL[a], f"${{lm://Field/{i}}}", f"${{lm://Field/{i + 7}}}"]
    screen.append("I prefer...")
    for v in VARIANTS:
        for b in BLOCKS:
            blk = dce_block(v, b)
            opts = blk["Options"]
            assert opts["Looping"] == "Static"
            assert opts["LoopingOptions"]["Randomization"] == "All"
            assert sorted(opts["LoopingOptions"]["Static"], key=int) == [str(s) for s in SLOTS]
            mc = [
                questions()[x["QuestionID"]]
                for x in blk["BlockElements"]
                if x.get("Type") == "Question"
                and questions()[x["QuestionID"]]["QuestionType"] == "MC"
            ]
            assert len(mc) == 1
            assert strip_html(mc[0]["QuestionText"]) == screen, (v, b)
            assert labels_of(mc[0]) == OPTIONS, (v, b)
    # The article on the protocol and the two waves.
    paper = norm(PAPER_TXT.read_text())
    assert "the two waves of the survey were set up identically to each other" in paper
    assert (
        "Those who did not answer the income question were allocated to the variant for the fourth decile"
        in paper
    )
    assert "P1 and P2 have the same 1185 respondents, while C1 has 2177 and C2 has 2348" in paper


def labels_of(q: dict[str, Any]) -> dict[int, str]:
    recode = q.get("RecodeValues") or {k: k for k in q["Choices"]}
    return {int(recode[k]): " ".join(strip_html(v["Display"])) for k, v in q["Choices"].items()}


# --- the design ----------------------------------------------------------------------------
@cache
def variant_incomes() -> dict[int, dict[int, str]]:
    """Variant -> {month amount: the words shown}, from the loop tables. Each variant's five
    amounts are 40, 60, 80, 100 and 120% of its 100% amount, rounded to the nearest £10
    (asserted)."""
    out = {}
    for v in VARIANTS:
        texts = set()
        for b in BLOCKS:
            for row in dce_block(v, b)["Options"]["LoopingOptions"]["Static"].values():
                texts |= {row["4"], row["11"]}
        month = {month_amount(t): t for t in texts}
        assert len(month) == len(texts) == 5, v
        ref = sorted(month)[3]
        for level, amount in enumerate(sorted(month), 1):
            assert amount == round(ref * PCT[level] / 1000) * 10, (v, amount)
        out[v] = month
    return out


def month_amount(text: str) -> int:
    m = INCOME_TEXT.fullmatch(text)
    assert m, text
    return int(m.group(1).replace(",", ""))


def week_amount(text: str) -> int:
    m = INCOME_TEXT.fullmatch(text)
    assert m, text
    return int(m.group(2).replace(",", ""))


@cache
def income_levels() -> dict[int, tuple[str, str]]:
    """Income code -> (level name, the words shown), the name being the words. One level per
    distinct text shown, codes in ascending order: the same words are the same level,
    whichever variant showed them (£560 a month is the lowest variant's 100% and the third's
    40%); three month amounts come with two week amounts ("£1,810/month or £450/week" and
    "... £460/week"), and are two levels, as the screens differed."""
    texts = {t for m in variant_incomes().values() for t in m.values()}
    assert len(texts) == 46
    ordered = sorted(texts, key=lambda t: (month_amount(t), week_amount(t)))
    return {c: (t, t) for c, t in enumerate(ordered, 1)}


def level_text(attr: str, code: int) -> str:
    return income_levels()[code][1] if attr == "income" else LEVELS[attr][code]


@cache
def text_code() -> dict[str, dict[str, int]]:
    out = {a: {t: c for c, t in LEVELS[a].items()} for a in ATTRS if a != "income"}
    out["income"] = {t: c for c, (_, t) in income_levels().items()}
    return out


@cache
def screens() -> dict[tuple[int, int, int], tuple[int, ...]]:
    """(variant, block, task) -> the fourteen codes shown (A's seven, then B's)."""
    out = {}
    for v in VARIANTS:
        for b in BLOCKS:
            static = dce_block(v, b)["Options"]["LoopingOptions"]["Static"]
            for s in SLOTS:
                row = static[str(s)]
                out[(v, b, s)] = tuple(
                    text_code()[a][row[str(i + 7 * j)]]
                    for j in range(2)
                    for i, a in enumerate(ATTRS, 1)
                )
            assert len({out[(v, b, s)] for s in SLOTS}) == 10, (v, b)
    return out


def choice_index(variant: int, block: int, task: int) -> int:
    return (10 - variant) * 120 + (block - 1) * 10 + task


def check_design_files() -> None:
    """The authors' design files agree with the qsf's tables under `choice_index`."""
    found: dict[str, dict[int, set[int]]] = {a: {} for a in AUTHOR_COL}
    for v in VARIANTS:
        d = pd.read_stata(DATA_DIR / f"201025-Soft-launch-design-income{v}.dta")
        assert len(d) == 240
        rows: dict[tuple[int, int], Any] = {
            (int(r.dce_task), int(r.alt)): r  # type: ignore[arg-type]
            for r in d.itertuples(index=False)
        }
        for b in BLOCKS:
            for s in SLOTS:
                codes = screens()[(v, b, s)]
                for j in range(2):
                    r = rows[(choice_index(v, b, s), j + 1)]
                    ours = dict(zip(ATTRS, codes[7 * j : 7 * j + 7], strict=True))
                    assert month_amount(level_text("income", ours["income"])) == int(r.Inc)
                    for a, col in AUTHOR_COL.items():
                        found[a].setdefault(int(getattr(r, col)), set()).add(ours[a])
    for a, m in found.items():
        assert {k: next(iter(v)) for k, v in m.items()} == AUTHOR_TO_OURS[a], a
        assert all(len(v) == 1 for v in m.values()), a


# --- the deposit ------------------------------------------------------------------------------
@cache
def sheet(name: str) -> pd.DataFrame:
    df = pd.read_excel(XLSX, sheet_name=name)
    return df[df["ResponseID"].notna()].reset_index(drop=True) if "ResponseID" in df else df


@cache
def wave(w: int) -> pd.DataFrame:
    df = sheet(f"WAVE{w}")
    if w == 1:  # two trailing rows with an id and nothing else
        empty = df["wave"].isna()
        assert empty.sum() == 2
        assert df.loc[empty].drop(columns=["ResponseID"]).isna().all().all()
        df = df[~empty].reset_index(drop=True)
    assert len(df) == N_PEOPLE[w] and df["ResponseID"].is_unique
    assert (df["wave"] == w).all()
    return df


CHOICE_COLS = [f"choice_{n}" for n in range(1, 1201)]


def assignment(df: pd.DataFrame) -> pd.DataFrame:
    """Per person: variant, block, and the ten answers in task order."""
    filled = df[CHOICE_COLS].notna().to_numpy()
    assert (filled.sum(axis=1) == 10).all()
    groups = filled.reshape(len(df), 120, 10)
    assert (groups.all(axis=2).sum(axis=1) == 1).all()  # ten answers, all in one block
    g = groups.all(axis=2).argmax(axis=1)
    variant = 10 - g // 12
    block = g % 12 + 1
    out = pd.DataFrame({"variant": variant, "block": block}, index=df.index)
    for s in SLOTS:
        col = [
            f"choice_{choice_index(int(v), int(b), s)}" for v, b in zip(variant, block, strict=True)
        ]
        out[f"choice_k{s}"] = [df.at[i, c] for i, c in zip(df.index, col, strict=True)]
    for s in SLOTS:
        assert out[f"choice_k{s}"].isin([1, 2]).all()
    # The variant is the person's own income answer (prefer-not -> 4).
    own = df["Income"].astype(int).replace({-9: 4})
    assert (own == out["variant"]).all()
    return out


def links() -> dict[str, str]:
    """Wave-2 ResponseID -> the same person's wave-1 ResponseID, for the authors' repeaters."""
    w1, w2 = wave(1), wave(2)
    rc = sheet("recontacted")
    old_of = dict(zip(rc["New id_wave 2"], rc["Old id_wave 1"], strict=True))
    # One wave-1 panel id occurs twice (two responses); it is never a linked one (asserted).
    dup = set(w1.loc[w1["recid"].duplicated(keep=False), "recid"])
    assert len(dup) == 1
    w1_rid = {k: r for k, r in zip(w1["recid"], w1["ResponseID"], strict=True) if k not in dup}
    out = {}
    tab_linked = 0
    for r in w2.itertuples(index=False):
        old = old_of.get(r.recid)
        assert old not in dup
        in_w1 = old in w1_rid
        tab_linked += in_w1
        assert (r.repeat == 1) <= in_w1
        if r.repeat == 1:
            out[str(r.ResponseID)] = str(w1_rid[old])
    assert tab_linked == N_LINKED + 3 and len(out) == N_LINKED
    assert len(set(out.values())) == N_LINKED
    assert set(out.values()) == set(w1.loc[w1["repeat"] == 1, "ResponseID"])
    return out


def persona_frame(df: pd.DataFrame, w: int) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    if w == 1:
        code = df["Age"].astype(int)
        age = (code + 17).where(code > 0)
        recoded = df["Age-recoded"].astype(int)
        assert ((age == recoded) | age.isna()).sum() == len(df) - 1
        assert (recoded[code == -9] == 8).all()  # the authors' recode of a blank
    else:
        age = df["Age"].astype(int)
        assert (age == df["Age-recoded"]).all() and age.between(18, 99).all()
    out["age"] = age.astype("Int64")
    for field, (col, qid) in PERSONA_Q.items():
        lab = labels(qid)
        # A blank cell: wave 1 has one person with no answers after the choices (asserted).
        blank = df[col].isna()
        assert blank.sum() == (1 if w == 1 and col in AFTER_COLS else 0), (field, blank.sum())
        vals = df[col].fillna(-9).astype(int)
        assert set(vals) <= set(lab), (field, set(vals) - set(lab))
        assert lab.get(-9) == "I prefer not to answer", field
        rendered: dict[int, str | None] = {}
        for c, text in lab.items():
            if c == -9:
                rendered[c] = None
            elif c == -7:
                assert text.endswith("(please describe if you wish)"), text
                rendered[c] = text.removesuffix(" (please describe if you wish)")
            elif field == "household_size":
                rendered[c] = HHSIZE_REWRITE.get(text, text.split(" ")[0])
            else:
                rendered[c] = text
        out[field] = [rendered[v] for v in vals]
    assert set(out["household_size"].dropna()) == {"1", "2", "3", "4", "5 or more"}
    out[KIDS_FIELD] = [kids(t) for t in ticks(df, w)]
    return out


def ticks(df: pd.DataFrame, w: int) -> list[set[int]]:
    """The options each person ticked on the dependent-children question (QID64, recodes 1-3
    "Yes, aged ...", 4 "No", -9 prefer not): wave 1 as one column per option (a cell holds a
    value when ticked), wave 2 as one comma-separated string of recodes."""
    if w == 1:
        cols = {1: "Kids_12less", 2: "Kids_13_17", 3: "Kids_18", 4: "Kids_no", -9: "Kids_notans"}
        return [{c for c, col in cols.items() if pd.notna(r[col])} for _, r in df.iterrows()]
    return [{int(x) for x in str(v).split(",")} if pd.notna(v) else set() for v in df["Kids"]]


def kids(t: set[int]) -> str | None:
    """Yes if only "Yes, aged ..." options were ticked, No if only "No"; anything else (prefer
    not, nothing, or Yes and No together) is blank."""
    yes, no = bool(t & {1, 2, 3}), 4 in t
    if -9 in t or yes == no:
        return None
    return "Yes" if yes else "No"


def check_value_sets() -> None:
    """Wave 2's codes are wave 1's (its instrument is not deposited; the article: identical)."""
    for col, _ in PERSONA_Q.values():
        assert set(wave(2)[col].dropna().astype(int)) == set(wave(1)[col].dropna().astype(int)), col


def var(a: str, side: str, slot: int) -> str:
    return f"{a}_{side}_k{slot}"


def condition_vars(slot: int) -> list[str]:
    return [var(a, s, slot) for s in SIDES for a in ATTRS]


def prep(w: int) -> pd.DataFrame:
    """One row per person in wave `w`: per task, the fourteen codes shown and the answer."""
    check_record()
    check_instrument()
    check_design_files()
    check_value_sets()
    df = wave(w)
    asg = assignment(df)
    if w == 1:
        pid = df["ResponseID"]
    else:
        link = links()
        pid = df["ResponseID"].map(lambda r: link.get(r, r))
    cols: dict[str, Any] = {"pid": pid, "variant": asg["variant"], "block": asg["block"]}
    for s in SLOTS:
        codes = [
            screens()[(int(v), int(b), s)]
            for v, b in zip(asg["variant"], asg["block"], strict=True)
        ]
        for i, name in enumerate(condition_vars(s)):
            cols[name] = [c[i] for c in codes]
        cols[f"choice_k{s}"] = asg[f"choice_k{s}"].astype(int)
    out = pd.concat([pd.DataFrame(cols, index=df.index), persona_frame(df, w)], axis=1)
    assert out["pid"].is_unique
    return out.sort_values("pid").reset_index(drop=True)


# --- rendering ------------------------------------------------------------------------------
def dim(a: str, side: str) -> str:
    return f"{a}_{side}"


DIM_ORDER = [(a, s) for s in SIDES for a in ATTRS]  # = condition_vars order


def template_text() -> str:
    def block(side: str) -> str:
        lines = [f"- {ROW_LABEL[a]} {{{dim(a, side)}}}" for a in ATTRS]
        return "\n".join([side, *lines])

    return "\n\n".join([INTRO, SAME, block("A"), block("B")])


def render(codes: tuple[int, ...]) -> str:
    text = template_text()
    for (a, s), c in zip(DIM_ORDER, codes, strict=True):
        text = text.replace("{" + dim(a, s) + "}", level_text(a, c))
    return text


def dimensions() -> dict[str, dict[str, Any]]:
    def levels(a: str) -> dict[int, dict[str, str]]:
        if a == "income":
            return {c: {"level": n, "text": t} for c, (n, t) in income_levels().items()}
        return {c: {"level": t, "text": t} for c, t in LEVELS[a].items()}

    return {dim(a, s): {"var": var(a, s, 1), "levels": levels(a)} for a, s in DIM_ORDER}


def cells(coded: pd.DataFrame) -> list[list[int]]:
    """Every screen the wave holds, as fourteen codes in dimension order."""
    drawn: set[tuple[int, ...]] = set()
    for s in SLOTS:
        drawn |= {
            tuple(int(x) for x in r) for r in coded[condition_vars(s)].itertuples(index=False)
        }
    assert drawn <= set(screens().values())
    return [list(c) for c in sorted(drawn)]


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_k{k}",
            "task_num": k - 1,
            "question": OUTCOME_QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            **({"condition_vars": condition_vars(k)} if k > 1 else {}),
        }
        for k in SLOTS
    ]


TITLE = {
    w: "SIPHER-7 equivalent income: which of two imaginary years of their own life people "
    "prefer, each described by its physical and mental health, loneliness, household disposable "
    "income (scaled to the respondent's own income band), employment, housing and neighbourhood "
    f"safety (UK adults, PureProfile panel, {when}; wave {w})"
    for w, when in ((1, "October-November 2020"), (2, "November 2021"))
}
LICENCE = (
    "UK Data Service ReShare 858260, safeguarded (End User Licence; the bundle is ukda_eul, "
    "registered users); downloaded by rich with his UKDS login, 17 Dec 2026. The article "
    "(doi:10.1002/hec.4890) is open access under CC BY."
)
PAPER = (
    'Ta A, Van Landeghem B, Tsuchiya A, "Eliciting public preferences across health and '
    'wellbeing dimensions: an equivalent income value set for SIPHER-7", Health Economics 33(12), '
    "2723-2741 (2024), doi:10.1002/hec.4890. Data: UK Data Service ReShare 858260, "
    "doi:10.5255/UKDA-SN-858260."
)


def notes(w: int, n_people: int, n_cells: int) -> str:
    other = 2 if w == 1 else 1
    return f"""\
{PAPER}

GENERATED by scripts/gen_reshare_858260.py; every judgement is in its docstring.

UK Data Service SAFEGUARDED data (End User Licence). PureProfile online panel, UK adults, age and
sex quotas. Wave {w} of two ({n_people:,} people); wave {other} is recipe reshare_858260_w{other}.
The 1,185 people the authors count in both waves keep one participant id (their wave-1
ResponseID) across the two recipes.

DESIGN. After an explanation page and questions on their own life on the same seven dimensions,
each person was routed by their household disposable income to one of ten income variants, and
within it to one of twelve blocks of ten paired choices, shown in random order. Each choice is
a table: two imaginary years of life, A and B, on seven rows (physical health effect, mental
health effect, loneliness, household disposable income, employment, housing, neighbourhood
safety). The variants differ only in the incomes, five levels at 40-120% of a reference income
for the respondent's own band. 1,200 screens; this wave holds {n_cells:,} of them.

WORDING. The fielded Qualtrics file (October 2020), word-for-word: the explanation page (its last
sentence, which introduces the questions about the respondent's own life, dropped), the screen's
second sentence, the table's headings, row labels and cells, and the question. OURS: the line
breaks, the "- " before list lines, and '1 means "Life scenario A"; 2 means "Life scenario B".'
after the question. MOVED: the question, which opens the screen, closes the row (as the
outcome). DROPPED: the answer stem "I prefer...". Wave 2 is rendered from the same file: the
article says the two waves were set up identically.

OUTCOME. Life scenario A (1) or B (2), nominal; ten slots, task_num = the task's row in the
block's loop table minus 1 (the display order was randomised and is not recorded).

PERSONA. Asked before the choices: gender; the seven SIPHER-7 self-reports (physical and mental
health effect in the past four weeks, loneliness, household disposable income band after
housing costs, main daily activity, home, neighbourhood safety); household size. Asked after
(stable facts): age (wave 1 from year of birth), couple or single, qualification, general
health, dependent children. "Other" and "Other qualification" drop the screen's "(please describe if you
wish)".

EXCLUDED. Nobody but {"wave 1's two empty trailing rows" if w == 1 else "no one"}; the deposit
already removed speeders. The article's models also drop those with no household size; they
are built here.

Reproduced from the built rows: every person's ten screens and answers against the authors'
route (workbook and design files) and against every intact row of their analysis file (the
deposited .dta is truncated after row 91,198); the article's sample sizes; and the readme's
wave-1 conditional logit (tests/test_gen_reshare_858260.py)."""


def recipe(w: int) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE[w])
    assert len(coded) == N_PEOPLE[w]
    drawn = cells(coded)
    return {
        "study_id": STUDY_ID,
        "source": "ukds_reshare",
        "title": TITLE[w],
        "data_file": DATA_FILE[w],
        "licence": LICENCE,
        "experiment": f"w{w}",
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(w, len(coded), len(drawn)),
        "condition": {
            "considered_and_rejected": {
                "variant block": "the income variant and block, recorded for checking; the "
                "fourteen attribute codes per task carry the screen",
            },
            "template": {
                "sparse": True,
                "text": template_text(),
                "dimensions": dimensions(),
                "cells_drawn": [_Flow(c) for c in drawn],
            },
        },
        "outcomes": outcomes(),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump(w: int) -> str:
    return yaml.dump(recipe(w), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for w in WAVES:
            path = RAW / DATA_FILE[w]
            frame = prep(w)
            frame.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(frame):,} people)")
        return 0
    status = 0
    for w in WAVES:
        text = dump(w)
        if args.check:
            same = RECIPE[w].exists() and RECIPE[w].read_text() == text
            print(("matches " if same else "DIFFERS ") + RECIPE[w].name)
            status |= 0 if same else 1
        else:
            RECIPE[w].write_text(text)
            print(f"wrote {RECIPE[w].relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
