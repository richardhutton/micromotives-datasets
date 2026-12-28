#!/usr/bin/env python3
"""Write recipes/psacr003_psa_{uk,us,au,ca,nz,ie}.yaml: a controlling, an autonomy-supportive
or no message about social distancing, then motivation, defiance and intentions to keep
distancing (Legate et al., "A global experiment on motivating social distancing during the
COVID-19 pandemic", PNAS 119(22), e2111091119, 2022; Psychological Science Accelerator
COVID-Rapid project 003, PSACR003).

    uv run python scripts/gen_psacr003.py --prep    # check the files, write the coded CSVs
    uv run python scripts/gen_psacr003.py           # write the six recipes
    uv run python scripts/gen_psacr003.py --check   # exit 1 if any recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/psacr003/, gitignored)
  From OSF fc9y7 ("Motivating social distancing", the authors' project; no licence stated):
  PSA_combined.csv   ("PSA combined data.csv") the authors' analysis file for the PSA arm:
        20,041 people, one row each: condition (autonomy_message / controlling_message /
        no_message), the 31 study items, age, gender, educ, essen_job, COUNID (country),
        month, study_order. The confirmatory Rmd reads it. Rows carry no participant id.
  SDT_combined.csv   ("SDT combined data.csv") the same for the 26 SDT-network labs (7,841).
  analysis.Rmd       the authors' confirmatory script: condition coding, the exclusions.
  survey.pdf         "SDT social distancing survey.pdf", a Qualtrics print preview of the SDT
        labs' survey dated 10 April 2020, with a Caesar-shifted text layer.
  supp_2022.pdf      the PNAS supplement (Table S1: sample sizes by country and network).
  PSACR003_Materials.docx   the study's materials document (a draft; see below).
  preregistration_social_distancing.pdf, prereg_update.pdf   the preregistrations.
  From OSF gvw56 ("Data and Scripts" of the PSACR parent, CC BY 4.0), the formr platform the
  PSA arm ran on:
  formr/English/PSACR_Study3_English.xlsx   THE AUTHORITY ON EVERY WORD BELOW: the formr survey
        sheet for this study in English, as fielded (gvw56 formr/English). Its "survey" tab has
        one row per screen element (name, showif, label in formr markdown, choice1-7); its
        "choices" tab lists the week options 0-24.
  formr/Prolific/PSACR_Study3_Prolific_English.xlsx, formr/Nudge/PSACR_Study3_Nudge_English.xlsx
        the Prolific and Nudge copies, identical to the English sheet in every name, label,
        showif and choice (asserted).
  formr/EnglishBritish/PSACR_Study3_EnglishBritish.xlsx   a British-English copy with
        different wording ("To what extent ...", "minimising", "make me feel aggravated");
        13 people took it, 1 in the UK. Not built (one person cannot carry a recipe).
  formr/English/PSACR_General_English.xlsx, formr/Prolific/PSACR_General_Prolific_English.xlsx
        the demographics sheets (age, gender, education, employment, community, household);
        identical in every persona item (asserted).
  gvw56/study3_data.csv   (from study3_data.csv.zip) every formr item event of study 3, one row
        per person and item: survey_name (the sheet the person was served), item_name, answer
        (the formr code), answer_choice (that code's label), label (the text shown),
        unique_id. 20,034 people.
  gvw56/participants.csv  one row per participant: unique_id, where (pool / prolific / ...),
        language, country (self-reported), timestamps, answerC3_group.
  gvw56/general_persona_items.csv   the rows of general_data.csv (from general_data.csv.zip,
        2.5 GB unzipped, not kept) whose item_name is C0_age, C0_gender, C0_education,
        C0_employment, C0_employment_essential, C0_community, C0_household_number or
        C0_country, cut with `(head -1 general_data.csv; grep -E
        '^"C0_(age|gender|education|employment|employment_essential|community|household_number|country)",'
        general_data.csv)`. A label spanning lines leaves a continuation line, which
        `general_items()` skips; every field read sits before the label.
  psacr003_instrument_english.txt   (written by --prep) the English formr sheet as text, every
        element in order with its showif and choices: the instrument file the recipes cite,
        so scripts/review_build.py reads the fielded sheet.

LICENCES. gvw56 (formr sheets, item data, participants): CC BY 4.0 (OSF node licence). The
PSACR parent node 3g7vq and the materials (myxzk/92eck): CC0 1.0. fc9y7 (the analysis files
and the SDT print): none stated (node_license null, OSF API, read 28 Dec 2026). A missing
licence does not block a private build (rich, 9 Nov 2026).

THE DESIGN. A between-subjects experiment within the PSA COVID-Rapid battery, April-October
2020. formr drew C3_group at random (1/3 each): 1 autonomy-supportive message, 2 controlling
message, 3 no message ("1 is automony, 2 is controlling, 3 is neutral", the sheet's own note).
Everyone first answered how far they were following the stay-at-home recommendation and
avoiding three activities (baseline), then the message arms read a short notice ("In the next
page, you will read a message from public health experts ...") and the message, five pages
(autonomy) or four (controlling), and the no-message arm went straight on. Then everyone
answered the post-message items: motivation (8), defiance (4), intention to distance next week
(1) and to avoid three activities (3), weeks of the next 24 they intend to cooperate (1) and
to avoid seven activities (7), and three items on the recommendations (the authors'
manipulation check). The message arms' questions refer to "this article"; the no-message arm's
own versions (showif == 3) do not.

WHO IS BUILT.
  1. The authors' final PSA sample, by their own rules applied to PSA_combined.csv (Rmd lines
     221-254): a country code (COUNID not blank), age blank or over 17, and fewer than 21 of
     the 27 post-message items missing. 18,710 people, Table S1's PSA total; the UK's 737 is
     Table S1's UK PSA figure (both asserted).
  2. Joined to the gvw56 item data, which names the sheet each person was served:
     PSA_combined holds no id, so each row is matched on its condition, its 31 item answers
     (formr codes recovered: 8 - x for every 7-point item except r_manip_2 and r_manip_3,
     which are stored as formr coded them, and weeks as stored; see CODES) and its country.
     A row matching exactly one gvw56 person takes that person's unique_id; a row matching
     none or several is not built (counted and asserted per country).
  3. Served the English sheet: survey_name PSACR_Study3, PSACR_Study3_Prolific or
     PSACR_Study3_Nudge (one text, asserted). Respondents who took a translation are out of
     scope (non-English instruments are not built here); in the UK they are 27 (18 Polish).
  4. In one of six English-speaking countries, one recipe each: UK (GBR), US (USA), Australia
     (AUS), Canada (CAN), New Zealand (NZL), Ireland (IRL). Other English-sheet respondents are
     not built: Kenya, Nigeria and South Africa ran through the separate Nudge panel with its
     own screener and demographics sheets (PSACR_Screen_Nudge_*), not read here; Pakistan,
     Singapore, the Philippines, India, Malaysia and the rest have fewer than 140 each, in
     countries where English is one language among several, and stay for a later decision.
  5. General-survey age 18 or over where recorded (the authors applied this to their own
     age column, which is blank for most PSA people; the general survey holds it for nearly
     everyone, and consent required adults). People under 18 there are not built (counted).

THE CONDITION (word-for-word from the English sheet; formr markdown removed: **bold**,
<u>, <style>, <center>, "##"; "&nbsp;" lines are paragraph breaks; trailing spaces dropped;
typography normalised: curly quotes straightened, the em dash to "-"; the bullet "●" kept,
its run of spaces cut to one):
  no message (C3_group 3): the sentinel "No stimulus was shown; the question was asked of
    everyone." (CONVENTIONS, "A source with no stimulus"; the jtgyq control arm.)
  autonomy-supportive (1): C3_autonomy_message_1-5, a page each, blank line between.
  controlling (2): C3_controlling_message_1-4 likewise.
  Left out: the welcome screen (shown to all, before the baseline items: the survey's
  framing, "try not to let your responses in other studies affect your responses"); the
  notice before the message (C3_instruct_manips_1, "In the next page, you will read a
  message from public health experts ... You will be asked some questions about it
  after.": survey mechanics citing a page position; the message's own first page names
  "public health experts"); the page buttons.
  study_order: 003_first, 003_only or 001_first (PSACR001's gain/loss framing study taken
  first, in the same session). Kept in the coded file as structured metadata, not a factor:
  the PSA allocated it, the row format cannot state a previous study, and the authors report
  the same pattern of results with and without those people (supplement, Table S3).

OUTCOMES (task_num in screen order; question = the screen's stem paragraphs and the item's
label, joined with spaces):
  0-7   motivation: "Please rate the degree ... based on the information you just read. I plan
        to follow these recommendations in this article because..." + the item (Others would
        disapprove of me if I did not; The recommendations reflect my values; I would feel
        guilty ...; It is personally important to me to follow them; I feel pressured to do
        so; I don't want to be criticized ...; I find these recommendations meaningful; I
        understand why these recommendations are important).
  8-11  defiance: "These recommendations in this article on social distancing, or staying
        home as much as possible..." + make me feel like I want to do exactly the opposite /
        feel aggravating / feel like an intrusion / make me want to resist attempts to
        influence me.
  12    the one-week distancing item (its own label is the question).
  13-15 "In the next week, how likely is it that you will follow the recommendations in this
        article to avoid the following in-person places or activities:" + Gatherings with
        friends / Going in crowded areas / Non-essential shopping trips.
  16    "The recommendations on social distancing ... how many weeks do you intend on
        cooperating? Indicate how long (in weeks)" (one stem for every arm).
  17-23 "Assuming the guidelines described in the article last for 24 weeks ... how many weeks
        do you intend on avoiding the following in-person places or activities?" + Restaurants
        / Gatherings with friends / Traveling / Going in crowded areas / Non-essential shopping
        trips / Getting a haircut or going to a salon / Going to the gym or fitness classes.
  24-26 "We want to know your impression of the article you read earlier on social distancing
        recommendations. I feel that social distancing recommendations in this article...." +
        provide people some choices and options / try to pressure people / aren't very
        sensitive to people's needs. These are perceptions of the message, not recall of it (no
        answer is recoverable from the text), so they are built as outcomes.
  The no-message arm carries its own wording for every task with an _article/_noarticle pair
  (Arm.items outcome_question: 0-15, 17-26). Task 16's stem has one version.
  NOT BUILT: the four baseline items (C3_socdistc and three C3_avoid_*c), asked before any
  message, so no condition preceded them; they are not used as persona either (a person's own
  answer on the same construct).

CODES. formr stores an mc answer as its choice position, top to bottom: choice1 = 1. The
sheet lists every 7-point scale positive end first, so 1 = "Strongly agree" / "Extremely
likely" and 7 = "Strongly disagree" / "Extremely unlikely". That order is built as fielded:
codes 1-7 with the end and midpoint labels of the sheet (Scale min/mid/max_label). The week
selects store the number of weeks (choices tab: 0 = "0 weeks" ... 24 = "24 weeks"), built as
0-24. The deposit's answer_choice column agrees, code by code, for every English-sheet mc
answer; formr records no label for a select's answer, so the week items carry none (both
asserted).
  THE REVERSAL (the riskiest judgement here). The authors' PSA_combined.csv stores 8 - code for
  every 7-point item EXCEPT r_manip_2 and r_manip_3 ("try to pressure people", "aren't very
  sensitive to people's needs"), which it stores as formr coded them (higher = more
  agreement elsewhere, so the Rmd's `8 - r_manip_*` turns those two the same way). Shown for
  every one of the 31 columns by matching each person's raw answers (asserted in --prep: every
  built row's raw code equals 8 - stored, or the stored value for those two columns and the
  weeks); the controlling arm agrees most with "try to pressure people" either way. The build
  therefore reads the RAW formr answer from gvw56, never the combined file's value.

SDT LABS NOT BUILT. The SDT network's 7,008 analysed people (195 in the UK, labs 1-3) answered
a Qualtrics survey whose only deposited form is the 10 April 2020 print preview. It is not
what was fielded: its defiance grid prints six points (Strongly disagree ... Agree) where every
lab's data, the UK labs' included, hold answers 1-7; it has no "provide people some choices
and options" item, which 6,547 SDT people answered (manip_1); and its six-month questions are
dropdowns whose options are not printed, while the data hold answers of 30, 34, 40, 52 and 72.
The message wording after that date cannot be confirmed from anything deposited, and no SDT
row can be tied to the version it saw. The print also runs every scale negative end first
("Not at all" ... "Completely", "Strongly Disagree" ... "Strongly Agree") with its own labels
("Somewhat agree", "Agree"), unlike the PSA sheet, so the two samples could not share a
recipe in any case.

PERSONA, from the general survey (PSACR_General_Questions / _Prolific, answered before study
3 by everyone built, asserted from participants.csv timestamps), coded by the sheet's choice
lists:
  - age <- C0_age ("How old are you, in years?"); kept 18-100, else blank.
  - gender <- C0_gender: Female, Male, "I don't fit these categories"; 4 "I'd rather not
    say" is a non-answer (blank).
  - education <- C0_education, as labelled: Less than high school, High school, Some college,
    Two year degree, Four year degree, Professional degree, Doctorate. Crosswalk scheme
    psacr003 (merges only): Some college and Two year degree -> Some college to associate;
    Four year degree, Professional degree, Doctorate -> Bachelors to postgraduate
    ("Professional degree" sits between a four-year degree and a doctorate on the ladder).
  - urban_rural <- C0_community: Urban, Suburban (a community within easy traveling distance
    from a larger city), Rural.
  - household_size <- C0_household_number ("Including you, how many members ..."), 1-30;
    0 (impossible, "including you") is blank.
  - extra: employment_and_income <- C0_employment ("How would you describe your current
    employment?"), the four labels as worded ("I am employed and earning an income", "I am
    employed, but not currently earning an income", "I am not employed but earning an income
    outside a formal job", "I am not employed and not earning an income"). Not the employment
    field: its canonical values (full time, part time, student, retired, looking ...) hold
    neither earning nor its absence, and the sheet asks nothing they need.
  LEFT OUT: C0_employment_essential (its labels are paragraphs defining essential services);
  the authors' combined age/gender/educ/essen_job (the same answers, blank for most PSA
  people: their merge kept them for 174 of 737 UK people); every COVID behaviour, trust and
  worry item of the general survey (the outcome's own domain).

BACKGROUND. The Psychological Science Accelerator's COVID-Rapid project, online through formr,
recruited through the PSA's lab pools and Prolific; dates from participants.csv (the months a
recipe's people began study 3). Recorded in data/catalog/backgrounds.json.

JEV. scripts/recipe_prep.py cannot read this deposit (formr long-format item data and
author CSVs with no value labels). Its four questions are answered from the files: the
assignment is C3_group, drawn by formr (the sheet's calculate row); the persona is the
general-survey block above; the non-answers are blanks and gender 4; the condition text has
no directives (formr showif rules decide which notes appear, and each arm's are read).

ANSWER KEY (tests/test_gen_psacr003.py): every built answer re-derived from both deposits
(the gvw56 raw code and its label, and PSA_combined's stored value through the reversal
above); the arm of every person equals C3_group in gvw56 and the condition in PSA_combined;
the authors' per-country PSA sample sizes (supplement Table S1) reproduced. The paper reports
pooled mixed models only, no means by country, so no per-country effect can be checked.
"""

from __future__ import annotations

import argparse
import csv
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "psacr003"
RAW = REPO / "data" / "raw" / STUDY_ID
SHEET = RAW / "formr" / "English" / "PSACR_Study3_English.xlsx"
SHEET_COPIES = [
    RAW / "formr" / "Prolific" / "PSACR_Study3_Prolific_English.xlsx",
    RAW / "formr" / "Nudge" / "PSACR_Study3_Nudge_English.xlsx",
]
GENERAL = RAW / "formr" / "English" / "PSACR_General_English.xlsx"
GENERAL_COPY = RAW / "formr" / "Prolific" / "PSACR_General_Prolific_English.xlsx"
COMBINED = RAW / "PSA_combined.csv"
SDT = RAW / "SDT_combined.csv"
ITEMS = RAW / "gvw56" / "study3_data.csv"
PARTICIPANTS = RAW / "gvw56" / "participants.csv"
GENERAL_ITEMS = RAW / "gvw56" / "general_persona_items.csv"
EXTRACT = RAW / "psacr003_instrument_english.txt"

LICENCE = (
    "Instrument and item data: CC BY 4.0 (OSF node gvw56, the PSACR 'Data and Scripts' "
    "component); PSACR parent and materials CC0 1.0. The authors' analysis files (OSF fc9y7): "
    "none stated (node_license null; OSF API, read 28 Dec 2026). A missing licence does not "
    "block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    'Legate N, Ngyuen T-v, Weinstein N, Moller A, Legault L, Vally Z, et al., "A global '
    'experiment on motivating social distancing during the COVID-19 pandemic", PNAS 119(22), '
    "e2111091119 (2022), doi:10.1073/pnas.2111091119; Psychological Science Accelerator "
    "COVID-Rapid project 003. OSF fc9y7 (https://osf.io/fc9y7/) and gvw56 "
    "(https://osf.io/gvw56/)."
)

ENGLISH_SHEETS = ("PSACR_Study3", "PSACR_Study3_Prolific", "PSACR_Study3_Nudge")
GENERAL_SHEETS = ("PSACR_General_Questions", "PSACR_General_Prolific")
# key -> (COUNID, name, PSA sample in supplement Table S1)
COUNTRIES: dict[str, tuple[str, str, int]] = {
    "uk": ("GBR", "the United Kingdom", 737),
    "us": ("USA", "the United States", 2892),
    "au": ("AUS", "Australia", 539),
    "ca": ("CAN", "Canada", 258),
    "nz": ("NZL", "New Zealand", 140),
    "ie": ("IRL", "Ireland", 55),
}
# Final-sample rows matching no gvw56 person or several, per country (not built): two US
# rows whose arm, answers and country each match two gvw56 people (identical answers).
UNMATCHED = {"uk": 0, "us": 2, "au": 0, "ca": 0, "nz": 0, "ie": 0}
FINAL_PSA = 18710  # supplement Table S1, PSA column
FINAL_ALL = 25718  # Table S1 total, PSA and SDT

ARMS = {  # C3_group -> (condition_num, factor level)
    3: (0, "none"),
    1: (1, "autonomy_supportive"),
    2: (2, "controlling"),
}
SENTINEL = "No stimulus was shown; the question was asked of everyone."

# The 31 study items: PSA_combined column -> formr item (the _article/_noarticle pair of the
# one-week item shares one column). Order of the combined file.
COMBINED_ITEMS = {
    "BL_adhere_1": "socdistc",
    "BL_avoid_1": "avoid_friendsc",
    "BL_avoid_2": "avoid_crowdsc",
    "BL_avoid_3": "avoid_shoppingc",
    "motiv_1": "motiv_disapprove",
    "motiv_2": "motiv_values",
    "motiv_3": "motiv_guilty",
    "motiv_4": "motiv_important",
    "motiv_5": "motiv_pressure",
    "motiv_6": "motiv_criticized",
    "motiv_7": "motiv_meaningful",
    "motiv_8": "motiv_understand",
    "defy_1": "defy_opposite",
    "defy_2": "defy_aggravating",
    "defy_3": "defy_intrusion",
    "defy_4": "defy_resist",
    "intention_1w": "socdistw",
    "avoid_1w_1": "avoid_friendsw",
    "avoid_1w_2": "avoid_crowdsw",
    "avoid_1w_3": "avoid_shoppingw",
    "intention_6m": "socdistm",
    "avoid_6m_1": "avoidm_restaurant",
    "avoid_6m_2": "avoidm_friends",
    "avoid_6m_3": "avoidm_traveling",
    "avoid_6m_4": "avoidm_crowds",
    "avoid_6m_5": "avoidm_shopping",
    "avoid_6m_6": "avoidm_salon",
    "avoid_6m_7": "avoidm_fitness",
    "manip_1": "manipcheck_choices",
    "r_manip_2": "manipcheck_pressure",
    "r_manip_3": "manipcheck_needs",
}
# Columns PSA_combined stores as formr coded them; every other 7-point column is 8 - code.
STORED_AS_CODED = {"r_manip_2", "r_manip_3"}
WEEKS = {c for c in COMBINED_ITEMS if c.startswith(("intention_6m", "avoid_6m"))}
BASELINE = [c for c in COMBINED_ITEMS if c.startswith("BL_")]
POST = [c for c in COMBINED_ITEMS if not c.startswith("BL_")]

# The built outcomes, in screen order: (formr item, stem for the message arms, stem for the
# no-message arm; None = the item's own label is the whole question). Stems are formr names.
OUTCOMES: list[tuple[str, str | None, str | None]] = [
    *[(f"motiv_{k}", "instruct_motiv_article", "instruct_motiv_noarticle")
      for k in ("disapprove", "values", "guilty", "important", "pressure", "criticized",
                "meaningful", "understand")],
    *[(f"defy_{k}", "instruct_defy_article", "instruct_defy_noarticle")
      for k in ("opposite", "aggravating", "intrusion", "resist")],
    ("socdistw", None, None),
    *[(f"avoid_{k}w", "instruct_avoidw_article", "instruct_avoidw_noarticle")
      for k in ("friends", "crowds", "shopping")],
    ("socdistm", "instruct_socdistm", "instruct_socdistm"),
    *[(f"avoidm_{k}", "instruct_avoidm_article", "instruct_avoidm_noarticle")
      for k in ("restaurant", "friends", "traveling", "crowds", "shopping", "salon", "fitness")],
    *[(f"manipcheck_{k}", "instruct_manipcheck_article", "instruct_manipcheck_noarticle")
      for k in ("choices", "pressure", "needs")],
]  # fmt: skip

GENDER = {1: "Female", 2: "Male", 3: "I don't fit these categories"}  # 4 = rather not say
_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "—": "-", "–": "-", "…": "...", "\xa0": " "}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


def _typo(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return s


def render(label: str) -> str:
    """A formr label as the respondent read it: markdown removed, paragraphs kept."""
    s = re.sub(r"<style>.*?</style>", "", label, flags=re.S)
    s = re.sub(r"</?(u|b|center)>", "", s)
    s = s.replace("**", "")
    s = re.sub(r"^##\s*", "", s, flags=re.M)
    paras: list[list[str]] = [[]]
    for line in s.split("\n"):
        line = line.strip()
        if line in ("", "&nbsp;"):
            if paras[-1]:
                paras.append([])
            continue
        line = re.sub(r"^●\s+", "● ", line)
        paras[-1].append(re.sub(r"\s{2,}", " ", line))
    out = "\n\n".join("\n".join(p) for p in paras if p)
    return _typo(out)


def _flat(s: str) -> str:
    """Paragraphs joined with a space (an outcome question is one line)."""
    return re.sub(r"\s+", " ", s).strip()


@cache
def sheet(path: Path = SHEET) -> dict[str, dict[str, Any]]:
    d = pd.read_excel(path, sheet_name="survey")
    out: dict[str, dict[str, Any]] = {}
    for _, r in d.iterrows():
        out[str(r["name"])] = {
            "type": str(r["type"]),
            "showif": None if pd.isna(r["showif"]) else str(r["showif"]),
            "label": None if pd.isna(r["label"]) else str(r["label"]),
            "choices": [str(r[f"choice{i}"]) for i in range(1, 13) if pd.notna(r[f"choice{i}"])],
        }
    return out


def el(name: str) -> dict[str, Any]:
    return sheet()[f"C3_{name}"]


def text(name: str) -> str:
    label = el(name)["label"]
    assert label, name
    return render(label)


@cache
def week_choices() -> dict[int, str]:
    c = pd.read_excel(SHEET, sheet_name="choices")
    assert (c["list_name"] == "socdistm").all()
    out = dict(zip(c["name"].astype(int), c["label"].astype(str), strict=True))
    assert list(out) == list(range(25)), out
    return out


def check_instrument() -> None:
    s = sheet()
    for copy in SHEET_COPIES:
        assert sheet(copy) == s, copy.name
    assert re.search(r"1 is automony, 2 is controlling, 3 is neutral", _sheet_notes()), "C3_group"
    # Message pages: each shown only to its arm.
    for k in range(1, 6):
        assert el(f"autonomy_message_{k}")["showif"] == "tail(C3_group,1) == 1"
    for k in range(1, 5):
        assert el(f"controlling_message_{k}")["showif"] == "tail(C3_group,1) == 2"
    assert not any(n.startswith(("C3_autonomy_message_6", "C3_controlling_message_5")) for n in s)
    # Every article stem is for the message arms, every noarticle stem for the control arm.
    for name, e in s.items():
        if name.endswith("_article"):
            assert e["showif"] == "tail(C3_group,1) != 3", name
        if name.endswith("_noarticle"):
            assert e["showif"] == "tail(C3_group,1) == 3", name
    agree = [
        "Strongly agree", "Moderately agree", "Slightly agree", "Neither agree nor disagree",
        "Slightly disagree", "Moderately disagree", "Strongly disagree",
    ]  # fmt: skip
    likely = [
        "Extremely likely", "Moderately likely", "Slightly likely", "Neither likely nor unlikely",
        "Slightly unlikely", "Moderately unlikely", "Extremely unlikely",
    ]  # fmt: skip
    for item, _, _ in OUTCOMES:
        for name in _variants(item):
            e = el(name)
            if item.startswith(("motiv_", "defy_", "manipcheck_")):
                assert e["type"] == "mc" and e["choices"] == agree, name
            elif item.startswith(("socdistw", "avoid_")):
                assert e["type"] == "mc" and e["choices"] == likely, name
            else:
                assert e["type"] == "select_one socdistm" and not e["choices"], name
    assert week_choices()[0] == "0 weeks" and week_choices()[24] == "24 weeks"
    assert week_choices()[1] == "1 week"
    # The demographics sheets agree on every persona item.
    g, gp = general_sheet(GENERAL), general_sheet(GENERAL_COPY)
    for name in ("C0_age", "C0_gender", "C0_education", "C0_employment", "C0_community",
                 "C0_household_number"):  # fmt: skip
        assert g[name] == gp[name], name
    assert g["C0_gender"]["choices"] == [*GENDER.values(), "I'd rather not say"]


def _sheet_notes() -> str:
    d = pd.read_excel(SHEET, sheet_name="survey")
    return " ".join(str(x) for x in d["explanations"].dropna())


def _variants(item: str) -> list[str]:
    """The formr element names of an item (the one-week item has an article pair)."""
    if item == "socdistw":
        return ["socdistw_article", "socdistw_noarticle"]
    return [item]


@cache
def general_sheet(path: Path) -> dict[str, dict[str, Any]]:
    d = pd.read_excel(path)
    return {
        str(r["name"]): {
            "label": None if pd.isna(r["label"]) else str(r["label"]),
            "choices": [str(r[f"choice{i}"]) for i in range(1, 11) if pd.notna(r[f"choice{i}"])],
        }
        for _, r in d.iterrows()
    }


def general_choices(name: str) -> dict[int, str]:
    return dict(enumerate(general_sheet(GENERAL)[name]["choices"], start=1))


def arm_text(group: int) -> str:
    if group == 3:
        return SENTINEL
    pages = (
        [f"autonomy_message_{k}" for k in range(1, 6)]
        if group == 1
        else [f"controlling_message_{k}" for k in range(1, 5)]
    )
    return "\n\n".join(text(p) for p in pages)


def question(item: str, article: bool) -> str:
    """The outcome question: the stem paragraphs and the item label, one line."""
    stems = {it: (a, n) for it, a, n in OUTCOMES}
    stem = stems[item][0 if article else 1]
    if item == "socdistw":
        return _flat(text("socdistw_article" if article else "socdistw_noarticle"))
    parts = ([text(stem)] if stem else []) + [text(item)]
    if item == "socdistm":
        # The stem note, then the select's own label ("Indicate how long (in weeks)").
        assert text(item) == "Indicate how long (in weeks)"
    return _flat(" ".join(parts))


def extract() -> str:
    """The English sheet as text: every element in order, word-for-word, markdown kept."""
    lines = [
        "PSACR_Study3_English.xlsx (formr survey sheet, OSF gvw56 formr/English), every element",
        "in order: name [type] {showif}, then its label and choices as the sheet holds them.",
        "",
    ]
    for name, e in sheet().items():
        head = f"{name} [{e['type']}]" + (f" {{showif: {e['showif']}}}" if e["showif"] else "")
        lines.append(head)
        if e["label"]:
            lines.extend("    " + ln for ln in e["label"].split("\n"))
        for i, c in enumerate(e["choices"], start=1):
            lines.append(f"    choice{i}: {c}")
        lines.append("")
    lines.append("choices tab (list socdistm): " + "; ".join(
        f"{k} = {v}" for k, v in week_choices().items()))  # fmt: skip
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def combined() -> pd.DataFrame:
    c = pd.read_csv(COMBINED).rename(columns={"Unnamed: 0": "row"})
    assert len(c) == 20041 and c["row"].is_unique
    missing_post = c[POST].isna().sum(axis=1)
    c["final"] = c["COUNID"].notna() & (c["age"].isna() | (c["age"] > 17)) & (missing_post < 21)
    assert c["final"].sum() == FINAL_PSA
    s = pd.read_csv(SDT)
    s_missing = s[POST].isna().sum(axis=1)
    s_final = s["COUNID"].notna() & (s["age"].isna() | (s["age"] > 17)) & (s_missing < 21)
    assert c["final"].sum() + s_final.sum() == FINAL_ALL
    return c


@cache
def raw_items() -> pd.DataFrame:
    """gvw56 study-3 item answers, wide: one row per unique_id, formr codes, plus the sheet."""
    d = pd.read_csv(
        ITEMS,
        usecols=["item_name", "survey_name", "answer", "answer_choice", "unique_id"],
        dtype=str,
    )
    d["item"] = (
        d["item_name"].str.removeprefix("C3_").str.replace(r"_(no)?article$", "", regex=True)
    )
    wanted = set(COMBINED_ITEMS.values()) | {"group"}
    d = d[d["item"].isin(wanted)]
    # One answer per person and item. One person holds an item twice: an Urdu-sheet
    # respondent shown both one-week versions. The first is kept; the person is not built
    # (translated sheet). No English-sheet item is duplicated.
    dup = d.duplicated(["unique_id", "item"], keep=False)
    assert not d.loc[dup, "survey_name"].isin(ENGLISH_SHEETS).any()
    assert d.loc[dup, "unique_id"].nunique() == 1
    d = d.drop_duplicates(["unique_id", "item"], keep="first")
    sheet_of = d.groupby("unique_id")["survey_name"].agg(lambda s: "|".join(sorted(set(s))))
    w = d.pivot(index="unique_id", columns="item", values="answer").apply(
        pd.to_numeric, errors="coerce"
    )
    w["sheet"] = sheet_of
    return w


@cache
def answer_labels() -> pd.DataFrame:
    """(unique_id, item) -> formr code and the label the deposit recorded for it."""
    d = pd.read_csv(
        ITEMS, usecols=["item_name", "survey_name", "answer", "answer_choice", "unique_id"],
        dtype=str,
    )  # fmt: skip
    d = d[d["survey_name"].isin(ENGLISH_SHEETS) & d["answer"].notna()]
    d["item"] = (
        d["item_name"].str.removeprefix("C3_").str.replace(r"_(no)?article$", "", regex=True)
    )
    return d[d["item"].isin(set(COMBINED_ITEMS.values()))]


def check_deposit_labels() -> None:
    """The gvw56 events agree with the sheet: each English-sheet element's recorded label is
    the sheet's label, and each answer's recorded label is the sheet's choice at that code."""
    d = pd.read_csv(ITEMS, usecols=["item_name", "survey_name", "label"], dtype=str)
    d = d[d["survey_name"].isin(ENGLISH_SHEETS)].drop_duplicates(["item_name", "label"])
    assert not d.duplicated("item_name").any(), "a label varies within the English sheets"
    norm = lambda s: re.sub(r"\s+", " ", str(s).replace("\\n", " ")).strip()  # noqa: E731
    for _, r in d.iterrows():
        mine = sheet()[r["item_name"]]["label"]
        if mine is None:
            continue
        assert norm(r["label"]) == norm(mine), r["item_name"]
    a = answer_labels()
    # formr records no label for a select's answer (the week items) and one for every mc.
    select = a["item_name"].map(lambda n: sheet()[n]["type"].startswith("select_one"))
    assert a.loc[select, "answer_choice"].isna().all()
    assert a.loc[~select, "answer_choice"].notna().all()
    for (item_name, code_, label), _ in a.groupby(["item_name", "answer", "answer_choice"]):
        e = sheet()[item_name]
        k = int(float(code_))
        want = e["choices"][k - 1]
        assert norm(label) == norm(want), (item_name, k, label, want)


@cache
def participants() -> pd.DataFrame:
    p = pd.read_csv(
        PARTICIPANTS,
        usecols=["unique_id", "where", "country", "first_createdgeneral", "first_createdstudy3",
                 "answerC3_group"],
        dtype=str,
    )  # fmt: skip
    assert p["unique_id"].is_unique
    return p.set_index("unique_id")


@cache
def general_items() -> pd.DataFrame:
    rows = []
    with open(GENERAL_ITEMS, newline="") as f:
        header = next(csv.reader([f.readline()]))
        n = header.index("unique_id") + 1
        for line in f:
            r = next(csv.reader([line]))
            if len(r) >= n and r[0].startswith("C0_"):
                rows.append(r[:n])
    d = pd.DataFrame(rows, columns=header[:n])
    d = d[d["survey_name"].isin(GENERAL_SHEETS)]
    d = d.drop_duplicates(["unique_id", "item_name"], keep="first")
    w = d.pivot(index="unique_id", columns="item_name", values="answer")
    w["general_sheet"] = d.groupby("unique_id")["survey_name"].first()
    return w


def _key(frame: pd.DataFrame, cond: pd.Series) -> pd.Series:
    out = cond.astype(object)
    for col in COMBINED_ITEMS:
        out = out + "|" + frame[col].map(lambda v: "NA" if pd.isna(v) else str(int(v)))
    return out


def stored(col: str, code: pd.Series) -> pd.Series:
    """What PSA_combined stores for a formr code (THE REVERSAL)."""
    if col in WEEKS or col in STORED_AS_CODED:
        return code
    return 8 - code


@cache
def matched() -> pd.DataFrame:
    """PSA_combined's final sample with each row's gvw56 person, sheet and raw answers."""
    c = combined()
    w = raw_items()
    groups = {1: "autonomy_message", 2: "controlling_message", 3: "no_message"}
    t = pd.DataFrame(index=w.index)
    for col, item in COMBINED_ITEMS.items():
        t[col] = stored(col, w[item])
    t["country"] = participants()["country"].reindex(w.index).astype(str).str[-3:]
    t["key"] = _key(t, w["group"].map(groups)) + "|" + t["country"]
    cf = c[c["final"]].copy()
    cf["key"] = _key(cf, cf["condition"]) + "|" + cf["COUNID"]
    hits = t.reset_index()[["unique_id", "key"]].merge(cf[["row", "key"]], on="key")
    n = hits.groupby("row")["unique_id"].nunique()
    one = hits[hits["row"].isin(n[n == 1].index)].drop_duplicates("row")
    # A gvw56 person matched by two combined rows would be built twice.
    assert one["unique_id"].is_unique
    cf = cf.merge(one[["row", "unique_id"]], on="row", how="left")
    cf["match"] = cf["row"].map(n).fillna(0).astype(int)
    cf["sheet"] = cf["unique_id"].map(w["sheet"])
    return cf


def country_people(key: str) -> pd.DataFrame:
    counid = COUNTRIES[key][0]
    m = matched()
    m = m[(m["COUNID"] == counid) & (m["match"] == 1) & m["sheet"].isin(ENGLISH_SHEETS)]
    g = general_items().reindex(m["unique_id"])
    age = pd.to_numeric(g["C0_age"].values, errors="coerce")
    m = m.assign(general_age=age)
    return m[~(m["general_age"] < 18)]


def code(key: str) -> pd.DataFrame:
    m = country_people(key)
    w = raw_items().loc[m["unique_id"]]
    p = participants().loc[m["unique_id"]]
    g = general_items().reindex(m["unique_id"])
    assert (g["general_sheet"].isin(GENERAL_SHEETS)).all(), key
    # The general survey came first for everyone built.
    assert (
        pd.to_datetime(p["first_createdgeneral"]) < pd.to_datetime(p["first_createdstudy3"])
    ).all()
    assert (p["answerC3_group"].astype(float).values == w["group"].values).all()
    out = pd.DataFrame({"pid": m["row"].astype(str).values, "unique_id": m["unique_id"].values})
    out["arm"] = w["group"].astype(int).values
    groups = {"autonomy_message": 1, "controlling_message": 2, "no_message": 3}
    assert (m["condition"].map(groups).values == out["arm"].values).all()
    for item, _, _ in OUTCOMES:
        out[item] = w[item].astype("Int64").values
    # THE REVERSAL, checked for every built person and item against the authors' file.
    for col, item in COMBINED_ITEMS.items():
        mine = stored(col, w[item]).values
        theirs = m[col].values
        assert ((mine == theirs) | (pd.isna(mine) & pd.isna(theirs))).all(), col
    out["study_order"] = m["study_order"].values
    out["month"] = m["month"].values
    out["sheet"] = m["sheet"].values
    out["recruited"] = p["where"].values
    age = pd.to_numeric(g["C0_age"], errors="coerce")
    out["age"] = age.where(age.between(18, 100)).astype("Int64").values
    gender = pd.to_numeric(g["C0_gender"], errors="coerce")
    assert gender.dropna().isin([1, 2, 3, 4]).all()
    out["gender"] = gender.map(GENDER).values
    for col, name in (("education", "C0_education"), ("urban_rural", "C0_community"),
                      ("employment", "C0_employment")):  # fmt: skip
        v = pd.to_numeric(g[name], errors="coerce")
        labels = general_choices(name)
        assert v.dropna().isin(list(labels)).all(), name
        out[col] = v.map(labels).values
    hh = pd.to_numeric(g["C0_household_number"], errors="coerce")
    out["household_size"] = hh.where(hh.between(1, 30)).astype("Int64").values
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe_path(key: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_psa_{key}.yaml"


def coded_path(key: str) -> Path:
    return RAW / f"{STUDY_ID}_psa_{key}.csv"


def title(key: str) -> str:
    return (
        "Motivating social distancing: a controlling message ('you must'), an autonomy-"
        "supportive message or none, then motivation, defiance and intentions to keep "
        f"distancing ({COUNTRIES[key][1]}, English-language sample of the PSA's global "
        "COVID-19 experiment, 2020)"
    )


def notes(key: str, people: int, months: str) -> str:
    counid, name, _ = COUNTRIES[key]
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_psacr003.py; every judgement is in its "
        "docstring.\n\n"
        f"{people} people in {name} (the authors' final PSA sample, country {counid}, who took "
        f"the English formr survey), {months}, recruited through the Psychological Science "
        "Accelerator's lab pools and Prolific. formr assigned each at random to an "
        "autonomy-supportive message (five pages), a controlling message (four pages) or no "
        "message, after four baseline questions (not built: asked before any message). 27 "
        "outcomes: motivation (8), defiance (4), intention to distance and avoid three "
        "activities next week (4), weeks of the next 24 they intend to cooperate and to avoid "
        "seven activities (8), and three perceptions of the recommendations.\n\n"
        "TEXT. Word-for-word from the English formr sheet (as text: "
        f"data/raw/psacr003/{EXTRACT.name}), formr markdown removed, typography normalised. "
        "The message arms read the pages of their message; the no-message arm carries the "
        "no-stimulus sentinel. Questions are the screen's stem and the item, the no-message "
        "arm's own wording where the survey had one (no reference to 'this article'). Left "
        "out: the welcome screen, the notice before the message, page buttons.\n\n"
        "CODES. As fielded: 1 is the first option on screen ('Strongly agree', 'Extremely "
        "likely'), 7 the last; weeks 0-24. The authors' analysis file stores most 7-point "
        "items reversed (8 - code); the build reads the raw formr answers.\n\n"
        "PERSONA. From the general survey, answered first: age, gender, education, area "
        "(urban, suburban, rural), household size, and as extra employment and income as worded."
    )


def months_of(key: str) -> str:
    m = pd.read_csv(coded_path(key))["month"]
    # The authors' month column ("Sept" for September).
    m = m.replace({"Sept": "September"})
    order = ["April", "May", "June", "July", "August", "September", "October"]
    seen = [x for x in order if x in set(m)]
    assert set(m) <= set(order), set(m)
    return f"{seen[0]}-{seen[-1]} 2020" if len(seen) > 1 else f"{seen[0]} 2020"


def recipe(key: str) -> dict[str, Any]:
    check_instrument()
    data = pd.read_csv(coded_path(key))
    agree = {"min": 1, "max": 7, "min_label": "Strongly agree",
             "mid_label": "Neither agree nor disagree", "max_label": "Strongly disagree"}  # fmt: skip
    likely = {"min": 1, "max": 7, "min_label": "Extremely likely",
              "mid_label": "Neither likely nor unlikely", "max_label": "Extremely unlikely"}  # fmt: skip
    weeks = {"min": 0, "max": 24, "min_label": week_choices()[0], "max_label": week_choices()[24]}
    outcomes = []
    control_items: dict[int, dict[str, str]] = {}
    for task, (item, _, _) in enumerate(OUTCOMES):
        if item.startswith(("motiv_", "defy_", "manipcheck_")):
            scale: dict[str, Any] = agree
        elif item.startswith(("socdistw", "avoid_")):
            scale = likely
        else:
            scale = weeks
        o: dict[str, Any] = {
            "var": item,
            "task_num": task,
            "question": question(item, article=True),
        }
        o["scale"] = dict(scale)
        if scale is weeks:
            o["response_recode"] = {k: k for k in range(25)}
        outcomes.append(o)
        q_none = question(item, article=False)
        if q_none != o["question"]:
            control_items[task] = {"outcome_question": q_none}
    arms = []
    for group in (3, 1, 2):
        num, level = ARMS[group]
        arm: dict[str, Any] = {
            "raw": group,
            "condition_num": num,
            "factors": {"message": level},
            "text": arm_text(group),
        }
        if group == 3:
            arm["items"] = control_items
        arms.append(arm)
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": f"psa_{key}",
        "title": title(key),
        "data_file": coded_path(key).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(key, len(data), months_of(key)),
        "condition": {
            "source_var": "arm",
            "factors": ["message"],
            "considered_and_rejected": {
                "study_order": "whether PSACR001 (gain/loss framing) was taken first in the "
                "same session: allocated by the PSA, kept in the coded file; a row cannot "
                "state a previous study, and the authors report the same results without "
                "those people",
                "baseline items": "C3_socdistc and C3_avoid_*c, asked before any message: no "
                "condition preceded them",
                "C3_instruct_manips_1": "the notice before the message ('In the next page, "
                "you will read a message ...'): survey mechanics citing a page position",
                "C3_instruct_welcome": "the welcome screen shown to all before the baseline "
                "items: survey framing",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "gender": "gender",
            "education": "education",
            "urban_rural": "urban_rural",
            "household_size": "household_size",
            "employment_and_income": "employment",
        },
    }


def render_recipe(key: str) -> str:
    return yaml.safe_dump(recipe(key), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        check_instrument()
        EXTRACT.write_text(extract())
        m = matched()
        check_deposit_labels()
        for key, (counid, _, table_s1) in COUNTRIES.items():
            final = m[m["COUNID"] == counid]
            assert len(final) == table_s1, (key, len(final), table_s1)
            # Every final row of these countries matches one gvw56 person, bar two US rows.
            assert len(final) - int((final["match"] == 1).sum()) == UNMATCHED[key], key
            data = code(key)
            data.to_csv(coded_path(key), index=False)
            eng = final[final["sheet"].isin(ENGLISH_SHEETS)]
            print(
                f"{key}: final {len(final)}, matched once {int((final['match'] == 1).sum())}, "
                f"English sheet {len(eng)}, built {len(data)} -> {coded_path(key).name}"
            )
        return 0
    status = 0
    for key in COUNTRIES:
        out = render_recipe(key)
        path = recipe_path(key)
        if args.check:
            same = path.exists() and path.read_text() == out
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(out)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
