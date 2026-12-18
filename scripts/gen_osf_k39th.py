#!/usr/bin/env python3
"""Write recipes/osf_k39th_{s2_frame,s3_context}.yaml: placebo treatments in a GP scenario, UK.

    uv run python scripts/gen_osf_k39th.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_k39th.py           # write the two recipes
    uv run python scripts/gen_osf_k39th.py --check   # exit 1 if a recipe differs

Krockow EM, Emerson T, Youssef E, Scott S & Tromans S, "Evidencing general acceptability of
open-label placebo use for tackling overtreatment in primary care: a mixed methods study",
BMC Medicine 21, 362 (2023), doi:10.1186/s12916-023-03074-4 (CC BY 4.0). Data, materials and
pre-registrations: OSF k39th (children htskf data, 5sx6g materials, h5ekt pre-registrations).

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_k39th/, gitignored)
  Placebos_Full_Quant_Data.xlsx  OSF htskf: the authors' data, one sheet per study, one row per
                participant, no id column (Data_Study2 980 rows, Data_Study3 1,178). No value
                labels: every code is read against the materials' option order and asserted
                against the paper's own counts (see PERSONA).
  Placebo_Study_Materials.pdf  OSF 5sx6g, "Supplementary Materials (1): Study Materials". THE
                AUTHORITY ON EVERY WORD BELOW. It is the full survey script of each study (every
                question, option, scenario and treatment page, with the design notes in square
                brackets and the "1a. Treatment type: ..." headings that label each page for the
                reader), not a summary. The studies ran on Gorilla and no Gorilla export was
                deposited, so this is the only instrument there is. The journal's Additional File
                2 (MOESM2.docx, fetched for the comparison) carries the same words, word for word
                (checked 18 Dec 2026; only bullets, rule lines and the title differ).
  MOESM1.docx   the journal's Additional File 1: the demographic tables (2 and 12) and the
                descriptive tables (4 and 13) the answer key reproduces.
  paper_pmc.xml the paper (PMC10510165), for the design and sample facts quoted here.
  prereg_112219.pdf, prereg_121923.pdf  the AsPredicted pre-registrations (OSF h5ekt).

LICENCE. OSF k39th states no licence; the paper is CC BY 4.0. rich's ruling of 9 Nov 2026: a
missing licence does not block a build; it is recorded.

STUDY 1 is four online focus groups (16 people): qualitative, no randomisation, no recorded
answers. Not buildable; recorded in the notes.

THE DESIGN (paper, Methods; materials, square-bracket notes)
  Study 2 (Prolific, nationally representative UK sample, November 2022; 980 after the authors'
  exclusions): demographics and medical history, then three open-ended questions about the term
  "placebo" or "sugar pill" (the frame, randomised between people: Group 1 placebo, 2 sugar
  pill), then a respiratory-infection scenario about "Ben", then five treatment options, one per
  page "in randomized order": blinded + pure placebo, open-label + pure placebo, open-label +
  impure placebo (anti-inflammatory lozenges), antibiotics, no treatment. In the sugar-pill
  group the word placebo was replaced by sugar pill in the three placebo options and the open
  questions; antibiotics and no treatment read the same in both. Each option was followed by the
  same three questions (general acceptability, how happy to receive it, expected effectiveness),
  each 1-5. Then health anxiety, health literacy and DOSPERT scales, and a debrief.
  Study 3 (same platform and sample frame, February 2023; 1,178 in the data): the same, with no
  open-ended questions and three disease contexts randomised between people instead of the frame
  (Group 1 infection/antibiotics, 2 less severe depression/antidepressants, 3 lower back
  pain/pain killers). Each context has its own scenario and its own five option pages (the
  impure placebo is lozenges, vitamin B12 pills or a heat spray).

  The S1..S5 columns are the five options in the materials' order (1 blinded + pure, 2 open +
  pure, 3 open + impure, 4 the drug, 5 none), not the order shown: the order was randomised and
  is NOT recorded (no column holds it), so a row never names another option. Group 1/2 = placebo
  /sugar pill and Group 1/2/3 = infection/depression/back pain, and S1..S5 = options 1-5, are
  established by the answer key: every cell of the paper's Tables 4 and 13 is reproduced under
  this mapping and under no other (the frame difference on option 1 alone fixes Group's
  direction; the drug option's context pattern fixes Study 3's).

TWO RECIPES, one per study, because their factors differ:
  osf_k39th_s2_frame    frame (placebo / sugar pill) x treatment (5); 10 arms.
  osf_k39th_s3_context  context (infection / depression / back pain) x treatment (5); 15 arms.

WHAT EACH ROW SAYS (the condition), the materials word-for-word, typography normalised
  Study 2: the three open questions the person was asked, in their frame, after ONE clause of
  ours (CONVENTIONS, "Narrating what the respondent did"): "You were first asked these
  questions, answering each in writing:". It narrates what they did, is true for everyone in the
  arm, and is what makes the frame reach the antibiotics and no-treatment rows, whose page text
  is the same in both frames (that page alone would leave a declared factor unexpressed; QC rule
  5). The answers are NOT carried (free text; not stimulus). Then the scenario screen ("Please
  read the following hypothetical patient scenario very carefully." and its paragraphs, through
  "We are simply interested in your personal beliefs."), then a second clause of ours, "You
  were then shown the options one per page, in a random order, and asked the same questions
  after each. One of them:", then the one option page the row is about.
  Study 3: the context's scenario screen, the same clause of ours, then the option page.
  THE OPTION ORDER. The materials say "[Participants complete five scenarios in randomized
  order.]" and "Treatment options for rating (one per page)"; no column records the order. The
  clause says exactly that and no more: no count, no position, and it names no other option and
  no other rating (the row is one option's page, so its condition never reveals how the person
  rated the others). It is true of every row, and without it a row would read as though the
  person had rated one treatment in isolation.
  DROPPED, not shown to respondents: the bracketed design notes, the "1a. Treatment type: ...;
  Frame: ..." page headings, "Each scenario will be followed by the question below:". KEPT: the
  scenario's "Below, you will be presented with different options to treat Ben's symptoms. ..."
  It names no count and no position, and every row is one of those options, so it is true of
  every row. The source's own slips stay ("the mostly likely cause", "physiotherapy therapy",
  "slipped disk" beside "slipped disc").

OUTCOMES. Three per option, 15 per person: var S{s}Q{q}, task_num 3(s-1)+(q-1), condition_vars
[Group, tr_s], where tr_s is a column of the coded file that is s on every row (the option is
assigned per item). Questions and scale labels word-for-word, 1-5 with the materials' end and
middle labels. No missing values in any of the 15 columns (asserted).

SAMPLE. Every row of each sheet: the authors' analysed samples after their own exclusions
(paper: Study 2 N = 980; Study 3 reports N = 1,177 in the text, but the deposit holds 1,178,
Table 12 and the ANOVA's F(2, 1175) both imply 1,178, and Table 13's means are reproduced from
all 1,178). Participant id: the study and the sheet row ("s2_r0002"), the deposit having none.

PERSONA, asked BEFORE the scenarios (codes in the materials' option order, asserted against the
paper's Additional File 1 Tables 2 and 12; "Prefer not to say" left blank):
  age (from month and year of birth; the deposit's Age_years / Age, blank for 22 / 37), sex,
  nationality (UK / Other), ethnic_group, education_level, first_language (Study 2 only),
  employment_status, employment_industry (asked of everyone; "Other" includes people not in
  work), financial_dependants, religious_affiliation, and the medical history: a doctor visited,
  an antibiotic taken (and in Study 3 an antidepressant, prescription pain killers) in the past
  12 months, ever taken a placebo, chronic illness or immunocompromised.
  The field names are the study's own, not the canonical ones (education, ethnicity,
  employment, religion), so they travel as persona extras; no scheme was added to the
  persona_crosswalk_*.json files, which are shared and outside this generator's remit. Only age
  and sex land in canonical fields.
  Table 2 slips, read past: it gives Black 28 and no Other (the data's codes 4 and 5 are 15 and
  13; the materials list Black fourth and Other fifth, so 28 is their sum), part-time 271 for the
  data's 217 (22.0% = 217/980) and 111 dependants "prefer not to say" for 11 (1.1%).
  NOT USED: HAQ_Total, HLQ_Total, DOSPERT_TOTAL, HRAS_TOTAL and the _binary splits (health
  anxiety, literacy and risk attitudes, measured AFTER the scenarios; a persona never carries a
  disposition the condition could have moved, coordinator's rule of 17 Dec 2026); Age_binary
  (a split of age); Residence (UK for everyone); Qual_* (the open answers: free text, and the
  frame's own output).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is Group (and the per-item option); the
persona is the list above; the non-answers are the "Prefer not to say" codes, read from the
materials and the paper's counts; the materials carry no questionnaire directives.

ANSWER KEY (tests/test_gen_osf_k39th.py, from the BUILT rows): Additional File 1 Table 4 (Study
2: mean and SD of each outcome by option and frame, and in total) and Table 13 (Study 3: by
option and context, and in total), 45 + 60 cells, a mean and an SD each.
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
STUDY_ID = "osf_k39th"
RAW = REPO / "data" / "raw" / STUDY_ID
XLSX = RAW / "Placebos_Full_Quant_Data.xlsx"
PDF = RAW / "Placebo_Study_Materials.pdf"
EXPERIMENTS = ("s2_frame", "s3_context")
SHEET = {"s2_frame": "Data_Study2", "s3_context": "Data_Study3"}
N_PEOPLE = {"s2_frame": 980, "s3_context": 1_178}
GROUPS = {"s2_frame": (1, 2), "s3_context": (1, 2, 3)}
N_TREATMENTS = 5
OUTCOME_VARS = [f"S{s}Q{q}" for s in range(1, N_TREATMENTS + 1) for q in (1, 2, 3)]


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{exp}.yaml"


def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


def straight(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
        s = s.replace(a, b)
    return s


# --- the words (the materials PDF, word for word; asserted in check_instrument) -------------
READ_CAREFULLY = "Please read the following hypothetical patient scenario very carefully."
BELOW = (
    "Below, you will be presented with different options to treat Ben's symptoms. For each "
    "option, please rate how acceptable you find the treatment in general, how happy you would "
    "be to receive the treatment in question and how effective you expect the treatment to be."
)
NO_RIGHT = (
    "Please note that there are no right or wrong answers. We are simply interested in your "
    "personal beliefs."
)
INFECTION_1 = (
    "Ben (38 years) consults his GP for symptoms of {bad}respiratory infection. He has a very "
    "sore throat, raised temperature and difficulties swallowing. Ben is the only breadwinner in "
    "his family of five and is keen to return to work as soon as possible, because he gets no "
    "sick pay. He asks his GP for a prescription of antibiotics to speed up recovery."
)
INFECTION_2 = (
    "Following a patient examination, the GP cannot be sure about the source of the infection. "
    "It is most likely that Ben suffers from a viral infection such as the flu, for which "
    "antibiotic medication does not work. Yet, using unnecessary antibiotic drugs could lead to "
    "avoidable side effects. Also, any use of antibiotics increases the number of drug-resistant "
    "bacteria, meaning that antibiotics will stop working in the long run. Antibiotics should "
    "therefore only be used if absolutely necessary. To establish for certain whether "
    "antibiotics are needed, Ben would have to monitor his symptoms over the next 3-5 days."
)
DEPRESSION_1 = (
    "Ben (38 years) consults his GP for symptoms of depression. He often feels low and hopeless "
    "about the future most of the time. He also experiences low self-worth, reduced levels of "
    "energy and constantly feels like sleeping. Ben is the only breadwinner in his family of "
    "five and the symptoms are interfering with his work, resulting in recurrent periods of "
    "absence. Ben is keen to return to work as soon as possible, because he gets no sick pay. He "
    "asks his GP for a prescription of antidepressants to speed up recovery."
)
DEPRESSION_2 = (
    "Following a patient examination, the GP diagnoses less severe depression, for which "
    "antidepressant medication is not always given. Like any medication, using unnecessary "
    "antidepressants could lead to otherwise avoidable side effects. Furthermore, alternative "
    "treatments such as psychological therapies are available. Consequently, the GP puts Ben on "
    "the waiting list for psychological therapy, but there are different options for how to "
    "manage the symptoms while waiting for a therapy space."
)
PAIN_1 = (
    "Ben (38 years) consults his GP for lower back pain. His lower back feels stiff and he "
    "sometimes gets a sharp pain in his buttocks travelling down his leg to his foot, especially "
    "when bending forward. Ben is the only breadwinner in his family of five and the symptoms "
    "are interfering with his work, resulting in recurrent periods of absence. Ben is keen to "
    "return to work as soon as possible, because he gets no sick pay. He asks his GP for a "
    "prescription of strong pain killers to speed up recovery."
)
PAIN_2 = (
    "Following a patient examination, the GP tells Ben that the mostly likely cause of his pain "
    "is a slipped disc in his lower back, which irritates a nerve in his back. The GP tells Ben "
    "that the best treatment for a slipped disc is physiotherapy. Pain killers don't help to "
    "heal a slipped disc and whilst some people get relief with pain killers, others get no "
    "benefit at all. Like any medication, using pain killers can lead to otherwise avoidable "
    "side effects. Consequently, the GP puts Ben on the waiting list for physiotherapy therapy, "
    "but there are different options for how to manage the symptoms while waiting for a therapy "
    "space."
)

# Study 2's open questions, Group A ("placebo") and Group B ("sugar pill").
OPEN_QS = [
    "Using your own words and without consulting external resources, how would you describe the "
    'term "{term}"?',
    "Based on your personal opinion, what might be some advantages associated with {terms}?",
    "Based on your personal opinion, what might be some disadvantages associated with {terms}?",
]
NARRATE_OPEN = "You were first asked these questions, answering each in writing:"  # OURS
NARRATE_OPTIONS = (  # OURS: the five option pages, one per page, order randomised, not recorded
    "You were then shown the options one per page, in a random order, and asked the same "
    "questions after each. One of them:"
)

# The option pages. {pref} is "immediate treatment" (Study 2) or "immediate treatment with
# medication" (Study 3); the impure page reads "an immediate ..." in both.
BLINDED = (
    "Because of Ben's preference for {pref}, the GP prescribes him a {term}, i.e., a substance "
    "without therapeutic benefits, which has been shown to alleviate disease symptoms based on "
    "the power of patient expectations. More specifically, scientific evidence suggests that the "
    "simple action of taking a prescription—even if it isn't a real drug—can help people feel "
    "better. Ben is not aware that he is receiving a {term}—he believes he is being prescribed a "
    "real {drug}. {review}"
)
OPEN_PURE = (
    "Because of Ben's preference for {pref}, the GP offers to prescribe a {term}, i.e., a "
    "substance without therapeutic benefits, which has been shown to alleviate disease symptoms "
    "based on the power of patient expectations. More specifically, scientific evidence suggests "
    "that the simple action of taking a prescription—even if it isn't a real drug—can help "
    "people feel better. Ben is aware that he is receiving a {term} and not a real {drug}, but "
    "the GP explains that {terms} can still be effective if the patient is fully informed about "
    "the nature of their treatment. {review}"
)
OPEN_IMPURE = (
    "Because of Ben's preference for an {pref}, the GP offers to prescribe a type of {term} "
    "treatment consisting of {impure}, which caused the symptoms in the first place. However, "
    "scientific evidence suggests that the simple action of taking a prescription—even if it "
    "isn't a drug for the underlying condition—can help people feel better overall. Ben is aware "
    "that he is receiving a type of {term} and not a real {drug}. {review_type}"
)
DRUG = "Because of Ben's preference for {pref}, the GP offers to prescribe {course}. {review_drug}"
NONE = (
    "In spite of Ben's preference for {pref}, the GP decides not to prescribe a treatment. The GP "
    "suggests Ben monitors his symptoms, while {meanwhile}. {review_none}"
)
REVIEW_DAYS = (
    "If Ben does not get better over the next 3-5 days{while_}, he is welcome to return to the GP "
    "for a review."
)
REVIEW_WEEKS = "Ben will be reviewed again by his GP in two to four weeks' time."

# Per context: the fills of the pages above.
IMPURE = {
    "infection": "anti-inflammatory lozenges. This is a treatment with known pharmacological "
    "value for pain and swelling of the throat, but without therapeutic effects for the "
    "underlying infection",
    "depression": "Vitamin B12 pills. This is a treatment with known pharmacological value for "
    "fighting fatigue, but without therapeutic effects for the underlying depression",
    "back_pain": "pain relief heat spray. This is a treatment that provides warming relief for "
    "back pain, but without therapeutic effects for irritated nerves from the slipped disk",
}
DRUG_NAME = {"infection": "antibiotic", "depression": "antidepressant", "back_pain": "pain killer"}
COURSE = {
    "infection": "a course of antibiotics",
    "depression": "a course of antidepressants",
    "back_pain": "a pain killer",
}
MEANWHILE = {
    "infection": "getting bed rest and drinking plenty of fluids",
    "depression": "following guided self-help",
    "back_pain": "engaging in gentle exercise",
}

QUESTIONS = [
    (
        "From a general point of view, how acceptable do you find the treatment choice in this "
        "scenario?",
        ("highly unacceptable", "neither acceptable nor unacceptable", "highly acceptable"),
    ),
    (
        "If you were in Ben's situation, how happy would you be to receive the treatment "
        "described in the scenario?",
        ("very unhappy", "neither happy nor unhappy", "very happy"),
    ),
    (
        "How effective do you think this treatment will be in easing the symptoms described in "
        "the scenario?",
        ("very ineffective", "neither effective nor ineffective", "very effective"),
    ),
]
# The full five-point legends, asserted against the materials (the scale keeps three of them).
LEGENDS = [
    "(1=highly unacceptable, 2=somewhat unacceptable, 3=neither acceptable nor unacceptable, "
    "4=somewhat acceptable, 5=highly acceptable)",
    "(1=very unhappy, 2=somewhat unhappy, 3=neither happy nor unhappy, 4=somewhat happy, "
    "5=very happy)",
    "(1=very ineffective, 2=somewhat ineffective, 3=neither effective nor ineffective, "
    "4=somewhat effective, 5=very effective)",
]

TREATMENTS = {
    1: "blinded_pure_placebo",
    2: "open_label_pure_placebo",
    3: "open_label_impure_placebo",
    4: "requested_medicine",
    5: "no_treatment",
}
FRAMES = {1: ("placebo", "placebo", "placebos"), 2: ("sugar_pill", "sugar pill", "sugar pills")}
CONTEXTS = {1: "infection", 2: "depression", 3: "back_pain"}


def option_page(study: int, context: str, t: int, term: str = "placebo", terms: str = "") -> str:
    """The option page, word for word, for Study 2 (study=2) or Study 3."""
    pref = "immediate treatment" + ("" if study == 2 else " with medication")
    terms = terms or term + "s"
    days = context == "infection"
    fills: dict[str, str] = {
        "pref": pref,
        "term": term,
        "terms": terms,
        "drug": DRUG_NAME[context],
        "review": REVIEW_DAYS.format(while_=f" while taking the {term}") if days else REVIEW_WEEKS,
        "review_type": (
            REVIEW_DAYS.format(while_=f" while taking this type of {term}")
            if days
            else REVIEW_WEEKS
        ),
        "impure": IMPURE[context],
        "course": COURSE[context],
        "review_drug": (
            REVIEW_DAYS.format(while_=" while taking the antibiotic") if days else REVIEW_WEEKS
        ),
        "meanwhile": MEANWHILE[context],
        "review_none": REVIEW_DAYS.format(while_="") if days else REVIEW_WEEKS,
    }
    page = {1: BLINDED, 2: OPEN_PURE, 3: OPEN_IMPURE, 4: DRUG, 5: NONE}[t]
    return page.format(**fills)


def scenario(study: int, context: str) -> list[str]:
    """The scenario screen's paragraphs, word for word."""
    if context == "infection":
        body = [INFECTION_1.format(bad="a bad " if study == 2 else "a "), INFECTION_2]
    elif context == "depression":
        body = [DEPRESSION_1, DEPRESSION_2]
    else:
        body = [PAIN_1, PAIN_2]
    return [READ_CAREFULLY, *body, BELOW, NO_RIGHT]


def open_questions(frame: int) -> list[str]:
    _level, term, terms = FRAMES[frame]
    return [q.format(term=term, terms=terms) for q in OPEN_QS]


def arm_text(exp: str, group: int, t: int) -> str:
    if exp == "s2_frame":
        _level, term, terms = FRAMES[group]
        narration = NARRATE_OPEN + "\n" + "\n".join(f"- {q}" for q in open_questions(group))
        page = option_page(2, "infection", t, term, terms)
        return "\n\n".join([narration, *scenario(2, "infection"), NARRATE_OPTIONS, page])
    context = CONTEXTS[group]
    return "\n\n".join([*scenario(3, context), NARRATE_OPTIONS, option_page(3, context, t)])


# --- persona -------------------------------------------------------------------------------
# Codes in the materials' option order; the "Prefer not to say" code is a non-answer (None).
Labels = dict[int, str | None]
SEX: Labels = {1: "Male", 2: "Female", 3: "Other", 4: None}
NATIONALITY: Labels = {1: "UK", 2: "Other"}
ETHNIC: Labels = {
    1: "White",
    2: "Mixed or Multiple ethnic groups",
    3: "Asian or Asian British",
    4: "Black, African, Caribbean or Black British",
    5: "Other",
}
EDUCATION: Labels = {
    1: "Highschool graduate or equivalent",
    2: "College sixth form graduate or equivalent",
    3: "University (bachelors) degree or equivalent",
    4: "Postgraduate degree",
}
LANGUAGE: Labels = {1: "English", 2: "Other"}
EMPLOYMENT: Labels = {1: "working full time", 2: "working part time", 3: "not working", 4: None}
INDUSTRY: Labels = {
    1: "Retail trade",
    2: "Wholesale trade",
    3: "Health care or social assistance",
    4: "Professional, scientific or technical services",
    5: "Finance or insurance",
    6: "Transportation or warehousing",
    7: "Information",
    8: "Admin, support, waste management or remediation services",
    9: "Management of companies or enterprises",
    10: "Arts, entertainment or recreation",
    11: "Manufacturing",
    12: "Mining",
    13: "Forestry, fishing, hunting or agriculture support",
    14: "Real estate or rental and leasing",
    15: "Educational services",
    16: "Accommodation or food services",
    17: "Construction",
    18: "Utilities",
    19: "Other",
}
RELIGION: Labels = {
    1: "No religion",
    2: "Christian (all denominations)",
    3: "Buddhist",
    4: "Hindu",
    5: "Jewish",
    6: "Muslim",
    7: "Sikh",
    8: "Any other religion",
    9: None,  # Study 3 only: "Prefer not to say"
}
YES_NO: Labels = {1: "Yes", 2: "No", 3: None}

# field -> (Study 2 column, Study 3 column, labels); None = not asked in that study.
PERSONA: dict[str, tuple[str | None, str | None, Labels]] = {
    "sex": ("Sex", "Sex", SEX),
    "nationality": ("Nationality", "Nationality", NATIONALITY),
    "ethnic_group": ("Race", "Race", ETHNIC),
    "education_level": ("Education", "Education", EDUCATION),
    "first_language": ("NativeLang", None, LANGUAGE),
    "employment_status": ("Employ_Stat", "Employ_Stat", EMPLOYMENT),
    "employment_industry": ("Employ_Ind", "Employ_Ind", INDUSTRY),
    "financial_dependants": ("Dependants", "Dependants", YES_NO),
    "religious_affiliation": ("Religion", "Religion", RELIGION),
    "visited_a_doctor_in_past_12_months": ("DoctorsVisit", "DoctorsVisit", YES_NO),
    "took_an_antibiotic_in_past_12_months": ("AntibioticsTaken", "AntibioticsTaken", YES_NO),
    "took_an_antidepressant_in_past_12_months": (None, "Antidepressantstaken", YES_NO),
    "took_prescription_pain_killers_in_past_12_months": (None, "PainkillersTaken", YES_NO),
    "ever_taken_a_placebo": ("PlaceboTaken", "PlaceboTaken", YES_NO),
    "chronic_illness_or_immunocompromised": ("ChronicIllness", "ChronicIllness", YES_NO),
}
AGE_COL = {"s2_frame": "Age_years", "s3_context": "Age"}


def persona_fields(exp: str) -> list[str]:
    i = 0 if exp == "s2_frame" else 1
    return ["age", *(f for f, cols in PERSONA.items() if cols[i] is not None)]


# The paper's own counts the codes are read against (Additional File 1 Tables 2 and 12, and the
# Methods' sex counts). Table 2's three slips are documented in the docstring.
PAPER_COUNTS: dict[str, dict[str, dict[int, int]]] = {
    "s2_frame": {
        "Sex": {1: 470, 2: 505, 3: 1, 4: 4},
        "Nationality": {1: 892, 2: 88},
        "Education": {1: 176, 2: 246, 3: 384, 4: 174},
        "NativeLang": {1: 900, 2: 80},
        "Employ_Stat": {1: 442, 3: 231, 4: 90},
        "Employ_Ind": {1: 73, 3: 116, 4: 80, 15: 137, 19: 222},
        "Religion": {1: 538, 2: 355, 6: 30, 8: 23},
        "DoctorsVisit": {1: 681, 2: 295, 3: 4},
        "AntibioticsTaken": {1: 265, 2: 714, 3: 1},
        "PlaceboTaken": {1: 21, 2: 953, 3: 6},
        "ChronicIllness": {1: 193, 2: 778, 3: 9},
        "Race": {1: 856, 2: 19, 3: 69},
    },
    "s3_context": {"Sex": {1: 558, 2: 616, 3: 3}},
}


# --- reading the instrument ----------------------------------------------------------------
@cache
def materials() -> str:
    """The materials PDF as text, page furniture removed, typography normalised."""
    out = subprocess.run(
        ["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True
    )
    text = re.sub(r"SUPPLEMENTARY MATERIALS \(1\)\s+\d+", " ", out.stdout)
    text = re.sub(r"\n *Study \d Materials *\n", "\n", text)
    return straight(text)


def squash(s: str) -> str:
    """Whitespace removed: the PDF wraps lines and breaks words at hyphens and dashes."""
    return re.sub(r"\s+", "", s)


def section(study: int) -> str:
    """One study's part of the materials, whitespace removed."""
    text = squash(materials())
    starts = [text.index(f"Study{k}:") for k in (1, 2, 3)]
    starts.append(len(text))
    return text[starts[study - 1] : starts[study]]


def check_instrument() -> None:
    """Every word a row carries, found in its own study's part of the materials, once."""
    for exp in EXPERIMENTS:
        study = 2 if exp == "s2_frame" else 3
        sec = section(study)
        for g in GROUPS[exp]:
            for t in range(1, N_TREATMENTS + 1):
                for para in arm_text(exp, g, t).split("\n"):
                    if para.startswith(NARRATE_OPEN) or para == NARRATE_OPTIONS or not para:
                        continue
                    para = para.removeprefix("- ")
                    assert squash(para) in sec, (exp, g, t, para[:80])
        # Each option page is a distinct page of the materials.
        for g in GROUPS[exp]:
            for t in range(1, N_TREATMENTS + 1):
                page = arm_text(exp, g, t).split("\n\n")[-1]
                n = sec.count(squash(page))
                assert n == (1 if t <= 3 or study == 3 else 2), (exp, g, t, n)
        for (q, _labels), legend in zip(QUESTIONS, LEGENDS, strict=True):
            assert sec.count(squash(q)) == (2 if study == 2 else 3), q
            assert squash(legend) in sec, legend
        for (q, (lo, mid, hi)), legend in zip(QUESTIONS, LEGENDS, strict=True):
            assert f"1={lo}," in legend and f"3={mid}," in legend and f"5={hi})" in legend, q
    # Study 2's open questions, in both frames; Study 3 has none.
    for frame in FRAMES:
        for q in open_questions(frame):
            assert squash(q) in section(2) and squash(q) not in section(3), q
    assert "open-ended" not in materials().split("Study 3: Online Study")[1]
    # The persona labels, in each study's own option order.
    for study in (2, 3):
        sec = section(study)
        for _f, (c2, c3, labels) in PERSONA.items():
            if (c2 if study == 2 else c3) is None:
                continue
            words = [v for v in labels.values() if v is not None and v not in ("Other", "UK")]
            pos = [sec.find(squash(w)) for w in words]
            assert all(p >= 0 for p in pos), (study, words, pos)
        for opts in (ETHNIC, EDUCATION, INDUSTRY, RELIGION, EMPLOYMENT):
            words = [squash(v) for v in opts.values() if v is not None and v != "Other"]
            pos = [sec.find(w) for w in words]
            assert pos == sorted(pos), (study, words)
    s3 = section(3)
    assert "Prefernottosay" in s3[s3.index("Whatisyourreligion") : s3.index("MedicalHistory")]


# --- reading the deposit -------------------------------------------------------------------
@cache
def sheet(exp: str) -> pd.DataFrame:
    return pd.read_excel(XLSX, sheet_name=SHEET[exp])


def check_deposit(exp: str) -> pd.DataFrame:
    d = sheet(exp)
    assert len(d) == N_PEOPLE[exp]
    assert set(d["Group"]) == set(GROUPS[exp])
    assert d[OUTCOME_VARS].notna().all().all()
    assert set(d[OUTCOME_VARS].stack().astype(int)) == {1, 2, 3, 4, 5}
    assert (d[OUTCOME_VARS].stack() % 1 == 0).all()
    assert not [c for c in d.columns if re.search(r"order|seq|rand|pos", c, re.I)], d.columns
    age = d[AGE_COL[exp]].dropna()
    assert age.between(18, 99).all() and (age % 1 == 0).all()
    i = 0 if exp == "s2_frame" else 1
    for _f, cols in PERSONA.items():
        col = cols[i]
        if col is None:
            continue
        assert set(d[col].dropna().astype(int)) <= set(cols[2]), col
    for col, counts in PAPER_COUNTS[exp].items():
        have = d[col].value_counts().to_dict()
        for code, n in counts.items():
            assert have.get(code, 0) == n, (exp, col, code, have.get(code), n)
    return d


def prep() -> dict[str, pd.DataFrame]:
    """One coded file per recipe: id, Group, tr_1..tr_5, the 15 answers, persona labels."""
    check_instrument()
    out: dict[str, pd.DataFrame] = {}
    for exp in EXPERIMENTS:
        d = check_deposit(exp)
        i = 0 if exp == "s2_frame" else 1
        tag = "s2" if exp == "s2_frame" else "s3"
        rows = []
        for idx, rec in enumerate(d.to_dict("records")):
            w: dict[str, Any] = {"id": f"{tag}_r{idx + 2:04d}", "Group": int(rec["Group"])}
            for t in range(1, N_TREATMENTS + 1):
                w[f"tr_{t}"] = t
            for v in OUTCOME_VARS:
                w[v] = int(rec[v])
            age = rec[AGE_COL[exp]]
            w["age"] = None if pd.isna(age) else int(age)
            for field, (c2, c3, labels) in PERSONA.items():
                col = c2 if i == 0 else c3
                if col is None:
                    continue
                v = rec[col]
                w[field] = None if pd.isna(v) else labels[int(v)]
            rows.append(w)
        df = pd.DataFrame(rows)
        df["age"] = df["age"].astype("Int64")
        out[exp] = df
    return out


# --- the recipe ----------------------------------------------------------------------------
def arms(exp: str) -> list[dict[str, Any]]:
    out = []
    for gi, g in enumerate(GROUPS[exp]):
        for t in range(1, N_TREATMENTS + 1):
            level = FRAMES[g][0] if exp == "s2_frame" else CONTEXTS[g]
            first = "frame" if exp == "s2_frame" else "context"
            out.append(
                {
                    "raw_values": {"Group": g, "tr_1": t},
                    "condition_num": gi * N_TREATMENTS + (t - 1),
                    "factors": {first: level, "treatment": TREATMENTS[t]},
                    "text": arm_text(exp, g, t),
                }
            )
    return out


def outcomes() -> list[dict[str, Any]]:
    out = []
    for s in range(1, N_TREATMENTS + 1):
        for q, (question, (lo, mid, hi)) in enumerate(QUESTIONS, 1):
            o: dict[str, Any] = {
                "var": f"S{s}Q{q}",
                "task_num": 3 * (s - 1) + (q - 1),
                "question": question,
                "scale": {"min": 1, "max": 5, "min_label": lo, "max_label": hi, "mid_label": mid},
            }
            if s > 1:
                o["condition_vars"] = ["Group", f"tr_{s}"]
            out.append(o)
    return out


TITLES = {
    "s2_frame": (
        "Placebo or sugar pill: how acceptable people find five GP treatments for a respiratory "
        "infection, from a blinded placebo to antibiotics or none (UK adults, Prolific, "
        "November 2022)"
    ),
    "s3_context": (
        "Placebos for an infection, depression or back pain: how acceptable people find five GP "
        "treatments, from a blinded placebo to the requested medicine or none (UK adults, "
        "Prolific, February 2023)"
    ),
}
LICENCE = (
    "OSF k39th states no licence (the paper is CC BY 4.0). Built under rich's ruling of 9 Nov "
    "2026 that a missing licence does not block a build; recorded here."
)
PAPER = (
    'Krockow EM, Emerson T, Youssef E, Scott S & Tromans S, "Evidencing general acceptability '
    "of open-label placebo use for tackling overtreatment in primary care: a mixed methods "
    'study", BMC Medicine 21, 362 (2023), doi:10.1186/s12916-023-03074-4. Data, materials and '
    "pre-registrations: OSF k39th."
)
CONSIDERED_AND_REJECTED = {
    "Age_binary": "the authors' split of age at 46, not an assignment",
    "HAQ_Total": "health anxiety (with HAQ_binary), measured after the scenarios: a "
    "disposition the condition could move, so not persona",
    "HLQ_Total": "health literacy (with HLQ_binary), measured after the scenarios",
    "DOSPERT_TOTAL": "health and safety risk-taking (with DOSPERT_binary), measured after",
    "HRAS_TOTAL": "health-risk attitude (Study 3), measured after the scenarios",
    "Qual_Definition": "Study 2's open answers (with Qual_Advantages, Qual_Disadvantages): free "
    "text the person wrote, narrated as asked but never carried",
    "Residence": "UK for everyone",
}


def notes(exp: str, n_people: int) -> str:
    table, factor = ("4", "frame") if exp == "s2_frame" else ("13", "context")
    extra_meds = ", antidepressant and prescription pain killers" if exp == "s3_context" else ""
    if exp == "s2_frame":
        what = f"""\
This recipe: Study 2, {n_people:,} people, frame (placebo / sugar pill, randomised between
people) x five treatment options (each person rated all five, one per page, in a random order
that was not recorded). A row: the three open questions the person was asked in their frame,
narrated after one clause of OURS, "You were first asked these questions, answering each in
writing:" (their answers are not carried); the scenario screen; a second clause of OURS, "You
were then shown the options one per page, in a random order, and asked the same questions after
each. One of them:"; one option page. In the sugar
pill frame "placebo" reads "sugar pill" throughout the placebo pages and the open questions;
the antibiotics and no-treatment pages are the same in both frames, so the narrated questions
carry the frame on those rows. Study 3 is osf_k39th_s3_context."""
    else:
        what = f"""\
This recipe: Study 3, {n_people:,} people, disease context (respiratory infection / less severe
depression / lower back pain, randomised between people) x five treatment options (each person
rated all five, one per page, in a random order that was not recorded). A row: the context's
scenario screen, then one clause of OURS, "You were then shown the options one per page, in a
random order, and asked the same questions after each. One of them:", then one option page. No
open questions in this study. The paper's text gives
N = 1,177; the deposit holds 1,178, as do its Table 12 and its F(2, 1175), and its Table 13 is
reproduced from all 1,178. Study 2 is osf_k39th_s2_frame."""
    return f"""\
{PAPER}

GENERATED by scripts/gen_osf_k39th.py; every judgement is in its docstring.

UK adults on Prolific (a nationally representative sample), each read a scenario in which a
GP sees "Ben", who wants medicine he probably does not need, and rated five treatment options:
a blinded pure placebo, an open-label pure placebo, an open-label impure placebo, the medicine
he asked for, and no treatment. Each option was followed by three questions, 1-5: how acceptable
the treatment is from a general point of view, how happy they would be to receive it in Ben's
situation, and how effective they expect it to be. Built: every row of the authors' data (their
analysed sample, after their own exclusions). Study 1 (four focus groups, 16 people) is
qualitative and not built.

{what}

WORDING. The authors' study materials (OSF 5sx6g; the same words as the journal's Additional
File 2), word-for-word, typography normalised. DROPPED: the bracketed design notes, the page
headings ("1a. Treatment type: ...") and "Each scenario will be followed by the question
below:". The option order was not recorded, so a row never names another option. The source's
slips are kept ("the mostly likely cause", "physiotherapy therapy").

PERSONA (asked before the scenarios; codes read in the materials' option order and checked
against the paper's demographic tables; "Prefer not to say" left blank): age, sex, nationality,
ethnic group, education, first language (Study 2), employment status and industry, financial
dependants, religion, and medical history (doctor visit, antibiotic{extra_meds} in the
past 12 months; ever taken a placebo; chronic illness or immunocompromised). Not used: the health anxiety, health literacy
and risk-attitude scales, measured after the scenarios.

LICENCE: none stated on OSF k39th; the paper is CC BY 4.0; built under rich's ruling of 9 Nov
2026.

Reproduced from the built rows: Additional File 1 Table {table}
(mean and SD of each outcome by option and {factor}, and in total); see tests/test_gen_osf_k39th.py."""


def recipe(exp: str) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / data_file(exp))
    assert set(coded["Group"]) == set(GROUPS[exp])
    first = "frame" if exp == "s2_frame" else "context"
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": exp,
        "title": TITLES[exp],
        "data_file": data_file(exp),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(exp, len(coded)),
        "condition": {
            "source_vars": ["Group", "tr_1"],
            "factors": [first, "treatment"],
            "considered_and_rejected": CONSIDERED_AND_REJECTED,
            "arms": arms(exp),
        },
        "outcomes": outcomes(),
        "response_recode": {i: i for i in range(1, 6)},
        "missing_codes": [],
        "persona_map": {field: field for field in persona_fields(exp)},
    }


def dump(exp: str) -> str:
    return yaml.dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for exp, df in prep().items():
            path = RAW / data_file(exp)
            df.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(df):,} people)")
        return 0
    status = 0
    for exp in EXPERIMENTS:
        text, path = dump(exp), recipe_path(exp)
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
