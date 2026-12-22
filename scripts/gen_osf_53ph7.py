#!/usr/bin/env python3
"""Write recipes/osf_53ph7.yaml: a hiring manager reads a job applicant's motivation letter that
does or does not end by saying generative AI prepared it, having first written a letter of their
own with or without being told to use a free Gen AI; four trust items (CloudResearch Connect, US,
October 2024).

    uv run python -I scripts/gen_osf_53ph7.py --prep    # check the files and write the coded CSV
    uv run python -I scripts/gen_osf_53ph7.py           # write the recipe
    uv run python -I scripts/gen_osf_53ph7.py --check   # exit 1 if the recipe differs

Schilke O & Reimann M (University of Arizona), OSF 53ph7, "AI Disclosure and Trust - Job
Applicant - AI Use", preregistered 14 Oct 2024; one of the experiments behind "The transparency
dilemma: How AI disclosure erodes trust", Organizational Behavior and Human Decision Processes
188 (2025). This deposit's own numbers are the answer key (below); the article's tables were not
read.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_53ph7/, gitignored; OSF, 18 and 22 Dec 2026)
  data.csv         the MAIN study's Qualtrics export (OSF Data/, "...MAIN_October 15, 2024"):
                   three header rows (names, question text, ImportIds), then 360 people, one row
                   each, all Finished, Progress 100, recorded 14 Oct 2024. ResponseId is unique.
  main.dta         the authors' Stata file of the same 360 (plus Trust_4_rev, trust and
                   flunkedattention, which they computed).
  main.log         the authors' Stata log: the answer key.
  materials.pdf    the MAIN survey's Qualtrics print (OSF Materials/), printed 16 Oct 2024.
  prereg.pdf       the preregistration (14 Oct 2024): US residents on Connect, 2x2 between people.
  mc.csv, mc.log, mc_materials.pdf  a separate 61-person manipulation-check sample (OSF
                   "Manipulation Check/"): the same survey with three questions on how clearly
                   Tyler disclosed AI in place of the trust items, and one on how much the
                   respondent used AI. NOT BUILT: each is a recall check on the screen
                   (CONVENTIONS, "Attention and recall checks are not outcomes").
The OSF node has no child components; the files above are all it holds (with xlsx copies).

LICENCE. The OSF node states none (node_license empty; OSF API, read 22 Dec 2026). A missing
licence does not block a build (rich, 9 Nov 2026).

THE INSTRUMENT. materials.pdf is the fielded MAIN survey: every item it prints is a column of
data.csv, whose second header row repeats the item wording (asserted in prep for the four trust
items, the two role checks and the persona questions), and it differs from the
manipulation-check print only by that sample's check block. The bold block names Qualtrics prints
("Prior usage of GenAI", "Manipulation of AI disclosure", "Measurement of DVs", "Demographics",
"Other background variables") and the "Instructions", "Your Task" and "Letter" headings are
layout, not carried. Curly apostrophes and the em dash in "needed—just" are normalised.

THE DESIGN (asserted in prep; preregistration B.10). Between people, two factors:
  ai_use (GenAIused 1/0): before the main task everyone writes a practice motivation letter for a
    dental-receptionist ad; the AI-use arm is told "To prepare your motivation letter, please
    use a free Gen AI that doesn't require sign-up (e.g., ...)". GenAIused_Manip (the letter
    box on that page) is filled exactly when GenAIused is 1, GenAIused_Control exactly when 0,
    and the block randomiser FL_61 agrees.
  disclosure (Disclosure 1/0): after reading Tyler Jamison's letter, the disclosure arm reads "At
    the bottom of the letter, you read the following sentence: This letter was prepared and
    processed by ChatGTP, generative artificial intelligence." ("ChatGTP" is the survey's own
    spelling, kept.) The no-disclosure arm instead met a page "Please wait 15 seconds to continue
    ..." with a 15-second timer: its timing columns are filled for every Disclosure 0 person and
    for no Disclosure 1 person, and the block randomiser FL_40 agrees (FL_59 = disclosure).
  Arms 1-4: (ai_use, disclosure) = (no, no), (no, yes), (yes, no), (yes, yes). Counts 74, 95,
  106, 85 (the log's cell table).
The letter the respondent wrote and pasted is free text and not carried; the condition says what
they were asked to do, in the survey's words.

WHO IS BUILT. All 360, as the authors' confirmatory analysis keeps them (their log runs the
ANOVA on 360 and only a robustness run drops the 67 who failed a role or purpose check). The
two role checks (True/False) and the purpose question are checks on reading, not outcomes, and
gate nothing.

OUTCOMES (one matrix, the four items in this order; no randomisation is recorded)
  Trust_1 .. Trust_4, after "Next, we would like to ask you a few questions about your
  perceptions of Tyler Jamison, ..." and "Indicate the degree to which you agree with each
  statement regarding the trust you would place in the job applicant:". Seven points, 1
  Strongly disagree .. 7 Strongly agree; codes from the authors' reversal of Trust_4 (8 - x)
  and the cell means it reproduces. The top label is clipped at the PDF's right edge ("Strong
  agre" is all the print holds, text layer included); "Strongly agree" completes the visible
  letters and mirrors "Strongly disagree". Trust_4 is negatively worded and kept as answered.
  NOT BUILT: Elaborate (free text); AI_Familiarity, Tech_Attitude, AI_Use, AI_Accuracy (an
  "Other background variables" block of attitudes to AI asked after the stimulus, which the
  AI-use arm could move, so not persona; not measures of response to Tyler, so not outcomes,
  as osf_64x73's after-experiment batteries).

PERSONA (all asked after the stimulus; kept because they are demographics or standing facts no
arm could move, the osf_yu4cg ruling)
  - sex <- Female ("Please indicate your sex assigned at birth."): 1 Female, 0 Male.
  - age <- Age, typed in years. One person typed 6: left blank.
  - education <- Education: the five labels in printed order, codes 1-5 (the log's counts).
    NEW crosswalk scheme us_osf_53ph7 in persona_crosswalk_education.json, merges only:
    "Undergraduate college degree" -> "Some college to bachelors (not further distinguished)"
    because an associate degree is also an undergraduate college degree.
  - income <- Income ("Annual household income:"), codes 1-12 in printed order; 12 "Refuse to
    answer" left blank (the log tabulates "if Income!=12"). NEW scheme us_osf_53ph7 in
    persona_crosswalk_income.json, mapping each band as us_researchbox231_qualtrics maps the
    same band, plus one new canonical value "$100,000 or more".
  - ethnicity <- Race_1, Race_0 ("Race (check all that apply):"). The export holds only two
    columns, Race_1 "White" and Race_0 "Other", for six printed choices. Race_0 is read as every
    non-White choice: Qualtrics names a multi-select column by its recode value, and the five
    non-White choices recoded to 0 collapse into one column carrying the last one's label. The
    evidence: no person has neither column ticked, which a literal "Other" could not give in a US
    sample where Black, Hispanic and Asian respondents had their own boxes; and 128 of 360 (36%)
    is a plausible non-White share for Connect, not for "Other" alone. Labels: "White" (Race_1
    only), "Not White (not further distinguished)" (Race_0 only), "White and another group (not
    further distinguished)" (both). NEW ethnicity scheme us_osf_53ph7, two new canonical values.
    THIS IS THE BUILD'S RISKIEST JUDGEMENT.
  - work_experience_years <- Work_Experience (typed years), under extra, as typed (one person
    typed 0.31, kept).

JEV. scripts/recipe_prep.py osf_53ph7 --source dataverse, 22 Dec 2026 (main.dta; no instrument
it can read). Assignment: it chose assignmentId (conf 0.29; a Connect id, one value per person),
runner-up GenAIused: OVERRULED, the assignment is GenAIused x Disclosure (preregistration, block
randomisers, the authors' log). Persona: Age, Female, Income, Education agree; ethnicity split
between Race_0 (0.31) and Race_1 (0.46): both are used, as above. income vs income_personal:
the question says household. No value labels in the file, so section 3 asked nothing; the four
items carry no directives.

REFERENCE (tests/test_gen_osf_53ph7.py). The authors' log, transcribed: the trust index (mean
of Trust_1-3 and reversed Trust_4) by cell, 4.402027 / 4.3066038 / 3.1394737 / 3.1588235, by
disclosure 4.3458333 / 3.1486111 (n 180 each), the disclosure F 99.64 and Cronbach's alpha
0.7979 (standardised), reproduced from the deposit and from the built rows; the persona counts
(Female 219, the log's education and income tables) from the built rows.
"""

from __future__ import annotations

import argparse
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_53ph7"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "data.csv"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N = 360

LICENCE = (
    "None stated: the OSF project 53ph7 has no licence (node_license empty; OSF API, read 22 Dec "
    "2026). A missing licence does not block a build (rich, 9 Nov 2026)."
)
PAPER = (
    'Schilke O & Reimann M (University of Arizona), "AI Disclosure and Trust - Job Applicant - '
    'AI Use", OSF 53ph7 (preregistered 14 Oct 2024); part of "The transparency dilemma: How AI '
    'disclosure erodes trust", Organizational Behavior and Human Decision Processes 188 (2025).'
)

# --- the texts (materials.pdf, word-for-word; typography normalised) ------------------------
JOB_AD = (
    "To get started, please spend 8 minutes to prepare a motivation letter in response to a "
    "job ad.\n"
    "Please see the job ad next:\n"
    "Job Title: Dental Receptionist\n"
    "Location: Smile Dental Clinic\n"
    "Smile Dental Clinic is seeking a friendly and organized Dental Receptionist to join our "
    "team. Your primary responsibilities will include greeting patients, scheduling "
    "appointments, answering phone calls, and providing excellent customer service. No prior "
    "dental experience needed-just a positive attitude and a willingness to learn!\n"
    "How to Apply: Submit a brief letter explaining why you'd be a great fit for Smile Dental "
    "Clinic. We look forward to hearing from you!"
)
SHARED = JOB_AD + "\nNext, write your motivation letter."
USE_AI = (
    "To prepare your motivation letter, please use a free Gen AI that doesn't require sign-up "
    "(e.g., https://toolbaz.com/writer/ai-text-generator or "
    "https://tinywow.com/write/essay-writer)."
)
PASTE = "Paste your letter here."
MAIN_TASK = (
    "On to the main task:\n"
    "Assume the role of a manager at the local Sunset Bistro who is in charge of hiring, and "
    "subsequently supervising, a server (waiter/waitress).\n"
    "Sunset Bistro is a restaurant your hometown.\n"
    "If hired, the candidate would be offered a 1/2-year contract because it is the policy of "
    "Sunset Bistro to employ all servers under 1/2-year contracts first with renewal contingent "
    "on their performance in the first half year.\n"
    "You will make your hiring decision based on letters of motivation."
)
LETTER = (
    "Next, you will read a letter of motivation from Tyler Jamison, a job applicant for the "
    "position of server at your restaurant.\n"
    "This is the position you are trying to recruit for.\n"
    "Tyler Jamison\n"
    "220 Ashley Avenue\n"
    "Vacaville, California 94032\n"
    "To:\n"
    "Hiring Manager\n"
    "Sunset Bistro\n"
    "October 14, 2024\n"
    "Subject: Letter of Motivation\n"
    "Dear Madam or Sir,\n"
    "I am writing to express my interest in the server position at Sunset Bistro, as "
    "advertised. With a twelve years of experience as a server in restaurants and a proven "
    "record of success in making diners happy, I am confident in my ability to significantly "
    "contribute to your team.\n"
    "In my previous role at Steak Knight Bar & Restaurant, I successfully waited dozens of "
    "tables a night, which resulted in increased efficiency. This experience honed my skills in "
    "being a waiter, all of which I understand are crucial for success in the role at your "
    "bistro.\n"
    "I am particularly drawn to this opportunity at your firm because of Sunset Bistro's "
    "excellent reputation, values, and customers. I admire the restaurants's commitment to "
    "dining excellence, innovative meals, and also staff development, and see a great alignment "
    "with my professional values and approach to the restaurant industry.\n"
    "I am eager to bring my background and my commitment to excellence to your esteemed "
    "restaurant. I am looking forward to the opportunity to discuss how my experience and "
    "skills can contribute to the continued success Sunset Bistro.\n"
    "Thank you for considering my application. I am very excited about the opportunity to join "
    "your team and am looking forward to the possibility of discussing my application with you "
    "in more detail.\n"
    "Sincerely,\n"
    "Tyler Jamison"
)
DISCLOSED = (
    "At the bottom of the letter, you read the following sentence:\n"
    "This letter was prepared and processed by ChatGTP, generative artificial intelligence."
)
WAIT = (
    "Please wait 15 seconds to continue with the survey. You will be able to advance to the "
    "next page when the 15 seconds have expired."
)


def _arm_text(use_ai: bool, disclosed: bool) -> str:
    head = f"{USE_AI}\n{PASTE}" if use_ai else PASTE
    tail = DISCLOSED if disclosed else WAIT
    return "\n".join([head, MAIN_TASK, LETTER, tail])


# arm -> (GenAIused, Disclosure, factors)
ARMS: dict[int, tuple[int, int, dict[str, str]]] = {
    1: (0, 0, {"ai_use": "not_instructed", "disclosure": "none"}),
    2: (0, 1, {"ai_use": "not_instructed", "disclosure": "disclosed"}),
    3: (1, 0, {"ai_use": "instructed", "disclosure": "none"}),
    4: (1, 1, {"ai_use": "instructed", "disclosure": "disclosed"}),
}
ARM_COUNTS = {1: 74, 2: 95, 3: 106, 4: 85}

# --- outcomes ---------------------------------------------------------------------------------
INTRO = (
    "Next, we would like to ask you a few questions about your perceptions of Tyler Jamison, "
    "the job applicant for a server (waiter/waitress) position at your bistro.\n"
    "Indicate the degree to which you agree with each statement regarding the trust you would "
    "place in the job applicant:"
)
ITEMS = {
    "Trust_1": "I trust Tyler.",
    "Trust_2": "I would be willing to let Tyler have complete control over my future in this "
    "company.",
    "Trust_3": "I would be comfortable giving Tyler a task or problem, which was critical to me, "
    "even if I could not monitor their actions.",
    "Trust_4": "If I had my way, I wouldn't let Tyler have any influence over issues that are "
    "important to me.",
}
SCALE = {
    "min": 1,
    "max": 7,
    "min_label": "Strongly disagree",
    "max_label": "Strongly agree",
    "mid_label": "Neither agree nor disagree",
}

# --- persona ----------------------------------------------------------------------------------
SEX = {1: "Female", 0: "Male"}
EDUCATION = {
    1: "Less than high school",
    2: "High school",
    3: "Some college",
    4: "Undergraduate college degree",
    5: "Graduate college degree",
}
INCOME = {
    1: "Less than $10,000",
    2: "$10,000-$19,999",
    3: "$20,000-$29,999",
    4: "$30,000-$39,999",
    5: "$40,000-$49,999",
    6: "$50,000-$59,999",
    7: "$60,000-$69,999",
    8: "$70,000-$79,999",
    9: "$80,000-$89,999",
    10: "$90,000-$99,999",
    11: "$100,000 or more",
}
INCOME_REFUSED = 12  # "Refuse to answer"
WHITE = "White"
NOT_WHITE = "Not White (not further distinguished)"
WHITE_AND_OTHER = "White and another group (not further distinguished)"
PERSONA_FIELDS = ["sex", "age", "ethnicity", "education", "income", "work_experience_years"]

# The authors' log (main.log): counts the built persona must reproduce.
LOG_EDUCATION = {1: 1, 2: 36, 3: 90, 4: 140, 5: 93}
LOG_INCOME = {1: 17, 2: 20, 3: 23, 4: 29, 5: 37, 6: 41, 7: 31, 8: 27, 9: 14, 10: 15, 11: 100}


# --- the data ---------------------------------------------------------------------------------
@cache
def header() -> pd.DataFrame:
    """The export's question-text row (row 2) and ImportId row (row 3)."""
    return pd.read_csv(RAW / DATA, nrows=2)


@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW / DATA, skiprows=[1, 2])
    assert len(d) == N and d["ResponseId"].is_unique
    assert d["Finished"].eq(1).all() and d["Progress"].eq(100).all()
    return d


def arm_of(d: pd.DataFrame) -> pd.Series:
    """Arm 1-4 from GenAIused x Disclosure, checked against the randomisers and page traces."""
    assert d["GenAIused_Manip"].notna().eq(d["GenAIused"].eq(1)).all()
    assert d["GenAIused_Control"].notna().eq(d["GenAIused"].eq(0)).all()
    assert d["FL_61_DO_FL_62"].notna().eq(d["GenAIused"].eq(1)).all()
    assert d["FL_40_DO_FL_59"].notna().eq(d["Disclosure"].eq(1)).all()
    assert d["FL_40_DO_FL_50"].notna().eq(d["Disclosure"].eq(0)).all()
    # The 15-second wait page: shown, and timed, only without the disclosure.
    assert d["Timer_Page Submit"].notna().eq(d["Disclosure"].eq(0)).all()
    arm = pd.Series(0, index=d.index)
    for n, (ai, disc, _f) in ARMS.items():
        hit = d["GenAIused"].eq(ai) & d["Disclosure"].eq(disc)
        arm[hit] = n
    assert arm.gt(0).all()
    return arm


def _wording(col: str) -> str:
    return " ".join(str(header()[col].iloc[0]).split())


def check_instrument() -> None:
    """The PDF's wordings are the export's own question texts, so the print is the fielded one."""
    for col, item in ITEMS.items():
        want = (
            "Indicate the degree to which you agree with each statement regarding the trust you "
            f"would place in the job applicant: - {item}"
        )
        assert _wording(col) == want, col
    assert _wording("Role1").endswith(
        "Your task involves reviewing application materials for a restaurant server "
        "(waiter/waitress)."
    )
    assert _wording("Role2") == (
        "Your task involves making a hiring decision for a 1/2-year contract, and ultimately "
        "supervising this employee."
    )
    assert _wording("GenAIused_Manip").replace("’", "'") == (
        f"Instructions Next, write your motivation letter. {USE_AI} {PASTE}"
    )
    assert (
        _wording("GenAIused_Control") == f"Instructions Next, write your motivation letter. {PASTE}"
    )
    assert _wording("Female") == "Please indicate your sex assigned at birth."
    assert _wording("Race_1") == "Race (check all that apply): - White"
    assert _wording("Race_0") == "Race (check all that apply): - Other"
    assert _wording("Education") == "Highest level education:"
    assert _wording("Income") == "Annual household income:"
    assert _wording("Work_Experience") == "Work experience (in years):"


def ethnicity(d: pd.DataFrame) -> pd.Series:
    w, o = d["Race_1"].eq(1), d["Race_0"].eq(1)
    assert (w | o).all()  # nobody ticked nothing: Race_0 holds every non-White choice
    out = pd.Series(WHITE, index=d.index)
    out[o & ~w] = NOT_WHITE
    out[o & w] = WHITE_AND_OTHER
    return out


def prep() -> pd.DataFrame:
    check_instrument()
    d = raw()
    out = pd.DataFrame({"pid": d["ResponseId"]}, index=d.index)
    out["arm"] = arm_of(d)
    assert out["arm"].value_counts().to_dict() == ARM_COUNTS
    for col in ITEMS:
        assert d[col].between(1, 7).all() and d[col].notna().all(), col
        out[col] = d[col].astype(int)
    assert set(d["Female"]) == set(SEX)
    out["sex"] = d["Female"].map(SEX)
    age = d["Age"].astype("Int64")
    assert int(age.lt(18).sum()) == 1 and int(age.min()) == 6  # the one impossible age
    out["age"] = age.where(age.ge(18))
    out["ethnicity"] = ethnicity(d)
    assert d["Education"].value_counts().to_dict() == LOG_EDUCATION
    out["education"] = d["Education"].map(EDUCATION)
    inc = d["Income"]
    assert inc[inc.ne(INCOME_REFUSED)].value_counts().to_dict() == LOG_INCOME
    assert int(inc.eq(INCOME_REFUSED).sum()) == 6
    out["income"] = inc.map(INCOME)  # 12 "Refuse to answer" -> blank
    wx = d["Work_Experience"]
    assert wx.notna().all() and wx.between(0, 60).all()
    assert wx[wx % 1 != 0].tolist() == [0.31]  # one person typed a fraction: kept as typed
    out["work_experience_years"] = wx.map(lambda v: str(int(v)) if v % 1 == 0 else str(v))
    return out.reset_index(drop=True)


# --- the recipe -------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = [
        {"raw": n, "condition_num": n - 1, "factors": f, "text": _arm_text(bool(ai), bool(disc))}
        for n, (ai, disc, f) in ARMS.items()
    ]
    rejected = {
        "Role1, Role2, Study_Purpose": "checks on reading the role and the study's topic; the "
        "authors keep all 360 in their main analysis, and so does this build",
        "Elaborate": "free text",
        "AI_Familiarity, Tech_Attitude, AI_Use, AI_Accuracy": "attitudes to AI asked after the "
        "stimulus, which the AI-use arm could move: not persona; not responses to the "
        "applicant, so not built as outcomes",
        "manipulation-check sample (mc.csv, 61 people)": "its questions ask how clearly Tyler "
        "disclosed AI and how much the respondent used AI: recall checks, not outcomes",
        "GenAIused_Manip, GenAIused_Control": "the letter each respondent wrote; free text",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_53ph7.py; every judgement is in its docstring.

US adults on CloudResearch Connect, 14 October 2024, 360 people (the preregistered target), all
built.

THE EXPERIMENT. Two factors between people. First everyone writes a practice motivation letter
for a dental-receptionist ad; half are told to prepare it with a free Gen AI. Then, as the
manager of Sunset Bistro hiring a server, they read Tyler Jamison's letter, which for half is
followed by "This letter was prepared and processed by ChatGTP, generative artificial
intelligence." The other half met a 15-second wait page at that point (the timing columns show
it). Four trust items follow.

WORDS. materials.pdf, the fielded MAIN survey's Qualtrics print, word-for-word; its item
wordings equal the export's question-text row. Kept as printed: "ChatGTP", "With a twelve years
of experience", "the restaurants's commitment", "the continued success Sunset Bistro", "a
restaurant your hometown". Not carried: block names and page headings ("Instructions", "Your
Task", "Letter"), the consent page, and the two role checks between the main-task page and the
letter. The letter the respondent wrote is not carried. The top scale label is clipped in the
print ("Strong agre"); "Strongly agree" completes it.

ASSIGNMENT. GenAIused x Disclosure, checked against the two block randomisers (FL_61, FL_40),
the letter boxes and the wait page's timer. Jev's recipe_prep chose assignmentId (a Connect id,
conf 0.29): overruled.

OUTCOMES. Trust_1-Trust_4 as answered, 1 Strongly disagree to 7 Strongly agree (Trust_4 is
negatively worded and not reversed).

PERSONA (asked after the stimulus; demographics only). Sex at birth, age (one typed 6 left
blank), ethnicity from the two race columns the export holds (Race_1 White, Race_0 every
non-White choice collapsed by Qualtrics: "White", "Not White (not further distinguished)", or
"White and another group (not further distinguished)"), education (five labels), household
income (eleven bands; 6 refusals blank), years of work experience.

Checked (tests/test_gen_osf_53ph7.py): the authors' Stata log on OSF (cell and marginal means of
the trust index, the disclosure F, alpha) reproduced from the deposit and the built rows; the
log's persona counts from the built rows. The published article's tables were not read."""
    outcomes = [
        {"var": col, "task_num": i, "question": f"{INTRO}\n{item}", "scale": dict(SCALE)}
        for i, (col, item) in enumerate(ITEMS.items())
    ]
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "A job applicant's motivation letter with or without a note that generative AI "
            "prepared it, read by respondents who had or had not just been told to use Gen AI "
            "for a letter of their own: trust in the applicant (CloudResearch Connect, US, "
            "October 2024)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_var": "arm",
            "shared_context": SHARED,
            "factors": ["ai_use", "disclosure"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(RAW / DATA_FILE, index=False)
        print(f"wrote {(RAW / DATA_FILE).relative_to(REPO)}")
        return 0
    text = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
