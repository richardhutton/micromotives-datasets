#!/usr/bin/env python3
"""Write recipes/osf_3gahc_study2.yaml: a CV for an HR manager or a software engineer job,
from a man or a woman, showing each job's dates or only its length in years; how likely would
you be to advance the applicant, and how old and of what ethnicity do you think they are.

    uv run python -I scripts/gen_osf_3gahc.py --prep    # check the files and write the coded CSV
    uv run python -I scripts/gen_osf_3gahc.py           # write the recipe
    uv run python -I scripts/gen_osf_3gahc.py --check   # exit 1 if the recipe differs

Kristal AS, Nicks L, Gloor JL & Hauser OP, "Reducing discrimination against job seekers with
and without employment gaps", Nature Human Behaviour 7: 211-218 (2023),
doi:10.1038/s41562-022-01485-6. Data, code and materials: OSF 3gahc ("Résumé intervention").
University of Exeter (Oliver Hauser); UK participants on Prolific.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_3gahc/, gitignored; the whole OSF deposit, listed through the OSF API 18
Dec 2026: "Data and Code" and "Materials", nothing else, no child components)
  CV_Study1.csv          Study 1, the field audit (applications sent to employers): not built.
  pilot2_OSF.csv         Pilot 2: its CVs were Qualtrics images, not built (and not in the paper).
  pilot2.qsf             = Materials/CV_experience_vs_job_-_Pilot2.qsf.
  CV_Study2_OSF.csv      the paper's Study 2, 935 rows, one per person. Holds PROLIFIC_PID,
                         which the coded file never carries.
  study3.qsf             = Materials/Study_3_-_Pre-Registered-_CV_-_MaleFemale.qsf. Despite
                         its name, the instrument of the paper's STUDY 2 (below).
  study3_moderator.csv   the paper's Study 3 (5 or 15 years of experience): NOT built, no
                         instrument (below).
  CV_Study2_OSF.R, CV_Study3_moderator.R, CV_Study1_OSF.R, CV_pilot.R   the authors' scripts.

WHICH .qsf IS WHICH. The authors numbered their studies Pilot 1, Pilot 2, Study 3 before the
paper renumbered them; the file called "Study 3 ... Male/Female" is the paper's Study 2:
  - its flow randomises Job (HR, Software), then within each job one of four embedded-data
    sets (Cond, Name, Dates1, Dates2), and the deposit's CV_Study2_OSF.csv holds exactly those
    four columns with exactly those values (asserted in prep, per person);
  - its export tags are the Study 2 file's columns (hireability_HR, years_experience_H,
    prev_jobs_H, applicant_male, applicant_age, applicant_ethnicity; hireability_Software,
    years_experience_S, prev_jobs_S, Q226, Q227, Q228; Q3, Q5; male, birth_year, race, educ,
    Q43, Q117), asserted in prep;
  - it was uploaded on 8 March 2021 with CV_Study2_OSF.csv, the day after the Study 2 script
    was finalised ("Code Finalized: March 7, 2021"); study3_moderator.csv came in October 2021;
  - Study 2's preregistration (AsPredicted 4zq8a7, "Study 2 - Reframing Resumes", 8 Feb 2021)
    describes this design: calendar dates vs years, HR or software engineer, applicant gender.
The Study 3 file's values appear nowhere in either .qsf: Dates1 "Jan 2019 - Present", "2
years", "Jan 2016 - Present", "5 years"; its columns hire_10, years_experience, CVtime_*
match no export tag. So Study 3's instrument is not deposited and Study 3 is not built (no
fielded wording for its CV, and the trashed draft CVs in this .qsf are not evidence of what
Study 3 showed). What to ask the authors for: the Qualtrics .qsf of Study 3 (AsPredicted
MY9_14Z), i.e. the survey whose export has hire_10 and CVtime.

LICENCE. The OSF node 3gahc states none (node_license empty; OSF API, read 18 Dec 2026). A
missing licence does not block a build (rich, 9 Nov 2026). The article is Springer Nature,
under its accepted-manuscript terms (PMC7614241), no Creative Commons licence.

THE INSTRUMENT, as fielded (the flow, top to bottom)
  1. two attention checks (Q3 "select the last answer", Q5 "ice"), then consent. Those who
     failed one never reached randomisation: their Cond is blank (148 of 935; the authors'
     script: "exclude those who failed attention check before survey").
  2. instructions (QID120): "We are interested in understanding how people make hiring
     decisions and evaluate CVs. A number of Prolific members will be reviewing and rating
     several CVs ... On the following pages you will be shown a brief job description and a
     randomly selected applicant CV." Survey mechanics; not carried.
  3. Job randomised (HR or Software), then one of four even-presented sets (Cond, Name,
     Dates1, Dates2):
       Male Normal    Samuel Brown (HR) / James Smith (Software)   "Jan 2015 - Present."  "Jan 2011 - Jan 2015."
       Male Treat     the same names                               "6 years"              "4 years"
       Female Normal  Sarah Brown (HR) / Jessica Smith (Software)  dates as Male Normal
       Female Treat   the same names                               years as Male Treat
  4. the job's block. Page 1: the job description (QID196 HR, QID218 Software), the CV
     (QID270 HR, QID284 Software) with ${e://Field/Name}, ${e://Field/Dates1} and
     ${e://Field/Dates2} piped in, and the slider (hireability_HR / hireability_Software).
     Page 2: years of experience and number of previous jobs (recall), the applicant's
     gender (the authors' manipulation check), age and ethnicity.
  5. demographics: gender, year of birth, ethnicity, education, a free-text comment, line of
     work. Then the end.
No CV in Study 2 has a gap: the two jobs run Jan 2011 - Jan 2015 and Jan 2015 - Present, and
the paper says the control CV is "dates with no gap". The PTA lines ("at my daughter's primary
school") are in trashed questions only.

THE CONDITION (8 arms: job x applicant gender x CV format). The page's words in screen
order: the job description, then the CV, each rendered from the .qsf's HTML word-for-word
with the arm's own Name, Dates1 and Dates2 substituted where the .qsf pipes them. OURS: the
line breaks, a blank line between the job description and the CV, and "- " before each
bulleted item (the screen showed bullets). Typography only: the box-drawing dash "─" between
employer and job title and the en dash in "programme \u2013 this" become "-", "&amp;" becomes
"&", non-breaking spaces become spaces. Kept word-for-word: "Below is a job description for
an HR Manager." (the HR page has no second sentence), "for a software engineer. Followed by
the CV of an application.", "the stack", the
trailing full stop after each dates line ("Jan 2015 - Present."), and the software CV's
"Enterprise architect experience (5 years)". No shared_context: the two jobs share no
opening words.
LEFT OUT: the CV's second line, "Contact details: [email] [phone number]", a redaction
placeholder the screen showed under the name, identical in all eight arms. QC rule 21 fails
any bracket pair in a condition (in this corpus one has always meant an unapplied fill), and
the line says nothing about the applicant; keeping it would mean a pipeline exception for
words that carry no information. Recorded in notes and considered_and_rejected.

WHO IS BUILT. The 787 people randomised (Cond not blank), less the 26 who failed the
authors' preregistered gender manipulation check ("We will exclude all participants who fail
the gender manipulation check"; the script: app_male must be 1 for a male name and 0 for a
female one): 761, the paper's analysed N. The check is asked after the outcome, so it does not
gate what anyone saw; it is followed because the paper's sample is the answer key and the 26
did not register the one fact (the applicant's gender) that half the design manipulates.

OUTCOMES
  0 hire       "How likely are you to advance this candidate to the next stage in the
               process?" Slider 0-100, whole numbers, ends "Definitely not" and "Definitely
               yes" (the .qsf's labels, "<br>" dropped). Forced response.
  1 app_age    "How old do you think this applicant is?" Dropdown "18" to "60" and "Over 60",
               recoded 18-61 in the export (the .qsf's RecodeValues). Scale 18-61, ends "18"
               and "Over 60". No one chose "Over 60" (asserted). Page 2.
  2 app_race   "What ethnicity do you think this applicant is?" Dropdown Asian, Black, Mixed,
               White, Other (codes 4-8, in that order on screen), recoded 1-5 and listed under
               the question as other recipes list shown options. Unordered. Page 2.
Not built: hireability is the only page-1 item; years of experience and previous jobs (recall
of the CV, answerable from the condition: CONVENTIONS, "Attention and recall checks are not
outcomes") and the applicant's gender (the manipulation check, answerable from the name).

PERSONA (asked at the end, after the CV: stable facts no CV can move, as other recipes with
end-of-survey demographics; nothing asked before the CV beyond the two attention checks)
  - gender <- male: 1 Male, 0 Female, 10 "Non-binary/Other" (the .qsf's "Non-binary/Other:",
    whose colon opens a text box), 99 prefer not to answer -> blank.
  - year_of_birth <- birth_year: the dropdown's code n is the year 1919 + n ("1920" is code
    1, "2002" code 83); 84 "Prefer not to answer" -> blank. The authors' age is 2020 minus
    this year (their script), and the paper's mean age 36.15 (SD 10.68) is reproduced.
  - ethnic_group <- race: Black, White, Asian, Mixed Race, Other; 9 prefer not -> blank. The
    .qsf's own labels, not mapped to the ethnicity crosswalk.
  - education_level <- educ: the .qsf's recode values 1-8 with its labels ("Less than high
    school" to "Doctorate or Professional degree", "Not listed (please specify)" as "Not
    listed"); 999 prefer not -> blank. US-style labels, kept as asked.
  - line_of_work <- Q117: the .qsf's 18 labels; 45 prefer not -> blank; not forced (3 of the
    761 left it empty).
Not used: PROLIFIC_PID (dropped in prep), the free-text gender, education and comment fields.

ASSIGNMENT. Job and Cond, both recorded; Name, Dates1 and Dates2 are checked against the
.qsf's sets for every person. Arm number = (job, gender, format) in the order HR before
Software, Male before Female, dates before years.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, and none were approved for this
build. Its four questions are answered from the files: the assignment is Job x Cond (the flow
sets them, the data hold them); the persona is the five fields above; the non-answers are the
"Prefer not to answer" codes, each read from its own value label; no directive gates the
stimulus (the only piped text is the three embedded fields, all resolved per arm).

REFERENCE (tests/test_gen_osf_3gahc.py), from the BUILT rows: the paper's Study 2 regressions
of hireability on treatment and applicant gender (b = 2.13, SE 0.94; gender -1.31, SE 0.94)
and with their interaction (3.29, SE 1.33; -0.12, SE 1.35; -2.34, SE 1.89), n = 761; and the
mean age 36.15 (SD 10.68). From the deposit: the 26 failing the manipulation check, and the
intention-to-treat model on all 787 (p = 0.0548, printed 0.054 in Supplementary Table 4D).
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
STUDY_ID = "osf_3gahc"
EXPERIMENT = "study2"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "CV_Study2_OSF.csv"
QSF = "study3.qsf"  # the paper's Study 2 instrument (docstring, "WHICH .qsf IS WHICH")
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
N_ROWS, N_RANDOMISED, N_ANALYSED = 935, 787, 761

LICENCE = (
    "None stated: the OSF project 3gahc has no licence (node_license empty; OSF API, read 18 "
    "Dec 2026). The article (Nature Human Behaviour 7: 211-218) is under Springer Nature's "
    "accepted-manuscript terms, no Creative Commons licence. A missing licence does not block "
    "a build (rich, 9 Nov 2026)."
)
PAPER = (
    'Kristal AS, Nicks L, Gloor JL & Hauser OP, "Reducing discrimination against job seekers '
    'with and without employment gaps", Nature Human Behaviour 7: 211-218 (2023), '
    "doi:10.1038/s41562-022-01485-6. Data, code and materials: OSF 3gahc."
)

# --- the instrument --------------------------------------------------------------------------
JOB_AD = {"HR": "QID196", "Software": "QID218"}
CV = {"HR": "QID270", "Software": "QID284"}
SLIDER = {"HR": "QID198", "Software": "QID305"}
# (Job, Cond) -> (Name, Dates1, Dates2), as the flow sets them; read and asserted in flow_sets().
FLOW_SETS: dict[tuple[str, str], tuple[str, str, str]] = {
    ("HR", "Male Normal"): ("Samuel Brown", "Jan 2015 - Present.", "Jan 2011 - Jan 2015."),
    ("HR", "Male Treat"): ("Samuel Brown", "6 years", "4 years"),
    ("HR", "Female Normal"): ("Sarah Brown", "Jan 2015 - Present.", "Jan 2011 - Jan 2015."),
    ("HR", "Female Treat"): ("Sarah Brown", "6 years", "4 years"),
    ("Software", "Male Normal"): ("James Smith", "Jan 2015 - Present.", "Jan 2011 - Jan 2015."),
    ("Software", "Male Treat"): ("James Smith", "6 years", "4 years"),
    ("Software", "Female Normal"): ("Jessica Smith", "Jan 2015 - Present.", "Jan 2011 - Jan 2015."),
    ("Software", "Female Treat"): ("Jessica Smith", "6 years", "4 years"),
}  # fmt: skip
ARM_ORDER = list(FLOW_SETS)  # arm n = position + 1
JOB_FACTOR = {"HR": "hr_manager", "Software": "software_engineer"}
GENDER_FACTOR = {"Male": "male", "Female": "female"}
FORMAT_FACTOR = {"Normal": "dates", "Treat": "years"}

# Page-2 perception items, per job (export tags).
AGE_VAR = {"HR": "applicant_age", "Software": "Q227"}
RACE_VAR = {"HR": "applicant_ethnicity", "Software": "Q228"}
CHECK_VAR = {"HR": "applicant_male", "Software": "Q226"}
HIRE_VAR = {"HR": "hireability_HR_10", "Software": "hireability_Software_10"}
RACE_OPTIONS = {4: "Asian", 5: "Black", 6: "Mixed", 7: "White", 8: "Other"}

# Persona: the .qsf's own labels by export value; None = a non-answer, left blank.
GENDER = {1: "Male", 0: "Female", 10: "Non-binary/Other", 99: None}
ETHNIC = {1: "Black", 2: "White", 3: "Asian", 5: "Mixed Race", 8: "Other", 9: None}
EDUCATION = {
    1: "Less than high school",
    2: "High school",
    3: "Some college",
    4: "Associate's degree (2-year college)",
    5: "Bachelor's degree (4-year college)",
    6: "Master's degree",
    7: "Doctorate or Professional degree",
    8: "Not listed",
    999: None,
}
BIRTH_YEAR_PREFER_NOT = 84
BIRTH_YEAR_OFFSET = 1919  # code 1 is "1920"

_TYPO = str.maketrans({"─": "-", "–": "-", "—": "-", "’": "'", "‘": "'", "“": '"', "”": '"'})
_BLOCK = r"(?:p|div|h1|h2|h3|ul|ol|table|tbody|tr|td|br)"
CONTACT_LINE = "Contact details: [email] [phone number]"


@cache
def qsf() -> dict[str, Any]:
    data: dict[str, Any] = json.loads((RAW / QSF).read_text())
    return data


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def plain(s: str) -> str:
    """One label or question: tags and <br> dropped, entities and typography normalised."""
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\xa0", " ").translate(_TYPO)
    return re.sub(r"\s+", " ", s).strip()


def lines(fragment: str) -> list[str]:
    """An HTML fragment as screen lines: block tags break lines, <li> starts a '- ' item."""
    s = re.sub(r"<li\b[^>]*>", "\n\x01", fragment, flags=re.I)
    s = re.sub(rf"</?{_BLOCK}\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"</li>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ").translate(_TYPO)
    out = []
    for line in s.split("\n"):
        bullet = line.startswith("\x01")
        line = re.sub(r"\s+", " ", line.replace("\x01", "")).strip()
        if line:
            out.append(f"- {line}" if bullet else line)
    return out


def pipe(text: str, name: str, d1: str, d2: str) -> str:
    out = (
        text.replace("${e://Field/Name}", name)
        .replace("${e://Field/Dates1}", d1)
        .replace("${e://Field/Dates2}", d2)
    )
    assert "${" not in out, out
    return out


def arm_text(job: str, cond: str) -> str:
    name, d1, d2 = FLOW_SETS[(job, cond)]
    q = questions()
    ad = "\n".join(lines(q[JOB_AD[job]]["QuestionText"]))
    cv_lines = lines(pipe(q[CV[job]]["QuestionText"], name, d1, d2))
    # The CV's second line is a redaction placeholder, identical in every arm: dropped
    # (docstring, THE CONDITION). Nothing else in the page has a bracket.
    assert cv_lines[1] == CONTACT_LINE, cv_lines[1]
    cv = "\n".join(cv_lines[:1] + cv_lines[2:])
    assert "[" not in ad + cv and "]" not in ad + cv
    return f"{ad}\n\n{cv}"


def _walk(node: dict[str, Any]) -> list[dict[str, Any]]:
    out = [node]
    for child in node.get("Flow", []):
        out += _walk(child)
    return out


def flow_sets() -> dict[tuple[str, str], tuple[str, str, str]]:
    """(Job, Cond) -> (Name, Dates1, Dates2) read from the survey flow."""
    fl = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]
    found: dict[tuple[str, str], tuple[str, str, str]] = {}
    for node in _walk(fl):
        if node.get("Type") != "Branch":
            continue
        job = node["BranchLogic"]["0"]["0"]["RightOperand"]
        (rand,) = [c for c in node["Flow"] if c["Type"] == "BlockRandomizer"]
        assert rand["SubSet"] == "1" and rand.get("EvenPresentation") is True
        for ed in rand["Flow"]:
            v = {x["Field"]: x["Value"] for x in ed["EmbeddedData"]}
            found[(job, v["Cond"])] = (v["Name"], v["Dates1"], v["Dates2"])
        (block,) = [c for c in node["Flow"] if c["Type"] == "Standard"]
        elems = [
            x.get("QuestionID")
            for b in _blocks()
            if b["ID"] == block["ID"]
            for x in b["BlockElements"]
        ]
        assert elems[:3] == [JOB_AD[job], CV[job], SLIDER[job]], (job, elems)
    return found


def _blocks() -> list[dict[str, Any]]:
    bl = next(e for e in qsf()["SurveyElements"] if e["Element"] == "BL")["Payload"]
    return list(bl.values()) if isinstance(bl, dict) else list(bl)


def check_instrument() -> None:
    """The .qsf is Study 2's instrument: its flow and export tags are the data file's."""
    assert flow_sets() == FLOW_SETS
    q = questions()
    for job in ("HR", "Software"):
        cfg = q[SLIDER[job]]["Configuration"]
        assert (cfg["CSSliderMin"], cfg["CSSliderMax"], cfg["NumDecimals"]) == (0, 100, "0")
        labels = [plain(v["Display"]) for v in q[SLIDER[job]]["Labels"].values()]
        assert labels == ["Definitely not", "Definitely yes"], labels
        assert plain(q[SLIDER[job]]["QuestionText"]) == HIRE_Q
    tags = {p["DataExportTag"] for p in q.values()}
    cols = set(raw().columns)
    expected = {
        "hireability_HR", "years_experience_H", "prev_jobs_H", "applicant_male", "applicant_age",
        "applicant_ethnicity", "hireability_Software", "years_experience_S", "prev_jobs_S",
        "Q226", "Q227", "Q228", "Q3", "Q5", "male", "birth_year", "race", "educ", "Q43", "Q117",
    }  # fmt: skip
    assert expected <= tags
    assert {c.removesuffix("_10") for c in cols} - {"PROLIFIC_PID", "Job", "Cond", "Name",
                                                     "Dates1", "Dates2", "male_10_TEXT",
                                                     "educ_8_TEXT"} == expected  # fmt: skip
    # Study 3's recorded values appear in neither questionnaire.
    for f in (QSF, "pilot2.qsf"):
        text = (RAW / f).read_text()
        assert "Jan 2019 - Present" not in text and '"hire"' not in text, f
    for job in ("HR", "Software"):
        age = q[{"HR": "QID204", "Software": "QID227"}[job]]
        rc = age["RecodeValues"]
        shown = [(int(rc[k]), plain(age["Choices"][k]["Display"])) for k in age["ChoiceOrder"]]
        assert shown == [(n, str(n)) for n in range(18, 61)] + [(61, "Over 60")]
        race = q[{"HR": "QID202", "Software": "QID228"}[job]]
        shown2 = {int(k): plain(race["Choices"][str(k)]["Display"]) for k in race["ChoiceOrder"]}
        assert shown2 == RACE_OPTIONS and [int(k) for k in race["ChoiceOrder"]] == list(
            RACE_OPTIONS
        )
    persona_qs: dict[str, dict[int, str | None]] = {
        "QID34": GENDER, "QID36": ETHNIC, "QID37": EDUCATION,
    }  # fmt: skip
    for qid, mapping in persona_qs.items():
        p = q[qid]
        got = {
            int(p.get("RecodeValues", {}).get(k, k)): plain(v["Display"])
            for k, v in p["Choices"].items()
        }
        for code, label in mapping.items():
            want = label if label is not None else "Prefer not to answer"
            assert got[code].rstrip(":") == want or (
                label == "Not listed" and got[code] == "Not listed (please specify)"
            ), (qid, code, got[code])
        assert set(got) == set(mapping), qid
    by = q["QID35"]["Choices"]
    assert plain(by["1"]["Display"]) == "1920" and plain(by["83"]["Display"]) == "2002"
    assert plain(by[str(BIRTH_YEAR_PREFER_NOT)]["Display"]) == "Prefer not to answer"
    occ = q["QID195"]
    assert len(line_of_work()) == 18 and set(line_of_work()) | {45} == {
        int(k) for k in occ["Choices"]
    }


@cache
def line_of_work() -> dict[int, str]:
    """Q117's labels by export value, the .qsf's own; 45 "Prefer not to answer" excluded."""
    p = questions()["QID195"]
    out = {int(k): plain(v["Display"]) for k, v in p["Choices"].items()}
    assert out.pop(45) == "Prefer not to answer"
    return out


# --- outcomes --------------------------------------------------------------------------------
HIRE_Q = "How likely are you to advance this candidate to the next stage in the process?"
AGE_Q = "How old do you think this applicant is?"
RACE_Q = "What ethnicity do you think this applicant is?"


# --- the data --------------------------------------------------------------------------------
@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW / DATA)
    assert len(d) == N_ROWS
    return d


def randomised() -> pd.DataFrame:
    d = raw()
    d = d[d["Cond"].notna()]
    assert len(d) == N_RANDOMISED
    for (job, cond), (name, d1, d2) in FLOW_SETS.items():
        hit = d["Job"].eq(job) & d["Cond"].eq(cond)
        assert hit.sum() > 0
        sub = d[hit]
        assert sub["Name"].eq(name).all() and sub["Dates1"].eq(d1).all()
        assert sub["Dates2"].eq(d2).all(), (job, cond)
    assert set(zip(d["Job"], d["Cond"], strict=True)) == set(FLOW_SETS)
    return d


def by_job(d: pd.DataFrame, cols: dict[str, str]) -> pd.Series:
    """One value per person from the job's own column; the other job's column is blank."""
    hr, sw = d[cols["HR"]], d[cols["Software"]]
    assert (hr.isna() == d["Job"].eq("Software")).all() and (sw.isna() == d["Job"].eq("HR")).all()
    return hr.fillna(sw)


def fails_check(d: pd.DataFrame) -> pd.Series:
    """The authors' gender manipulation check: app_male 1 for a male name, 0 for a female one."""
    said = by_job(d, CHECK_VAR)
    male = d["Cond"].str.startswith("Male")
    return ~((male & said.eq(1)) | (~male & said.eq(0)))


def prep() -> pd.DataFrame:
    check_instrument()
    d = randomised()
    fail = fails_check(d)
    assert int(fail.sum()) == N_RANDOMISED - N_ANALYSED
    d = d[~fail]
    out = pd.DataFrame({"pid": "r" + d.index.astype(str)}, index=d.index)
    out["arm"] = [ARM_ORDER.index(k) + 1 for k in zip(d["Job"], d["Cond"], strict=True)]
    hire = by_job(d, HIRE_VAR)
    assert hire.notna().all() and hire.between(0, 100).all() and (hire % 1 == 0).all()
    out["hire"] = hire.astype(int)
    age = by_job(d, AGE_VAR)
    assert age.notna().all() and age.between(18, 60).all()  # no one chose "Over 60" (61)
    out["app_age"] = age.astype(int)
    race = by_job(d, RACE_VAR)
    assert race.notna().all() and set(race) <= set(RACE_OPTIONS)
    out["app_race"] = race.astype(int)
    # persona
    assert set(d["male"]) <= set(GENDER) and set(d["race"]) <= set(ETHNIC)
    assert set(d["educ"]) <= set(EDUCATION)
    out["gender"] = d["male"].map(GENDER)
    by = d["birth_year"]
    assert by.between(1, BIRTH_YEAR_PREFER_NOT).all()
    out["year_of_birth"] = (
        (by + BIRTH_YEAR_OFFSET).where(by.ne(BIRTH_YEAR_PREFER_NOT)).astype("Int64")
    )
    out["ethnic_group"] = d["race"].map(ETHNIC)
    out["education_level"] = d["educ"].map(EDUCATION)
    occ = d["Q117"]
    assert set(occ.dropna()) <= set(line_of_work()) | {45}
    out["line_of_work"] = occ.map(line_of_work())
    assert "PROLIFIC_PID" not in out.columns
    return out.reset_index(drop=True)


# --- the recipe ------------------------------------------------------------------------------
def arms() -> list[dict[str, Any]]:
    out = []
    for n, (job, cond) in enumerate(ARM_ORDER, start=1):
        gender, fmt = cond.split()
        out.append(
            {
                "raw": n,
                "condition_num": n - 1,
                "factors": {
                    "job": JOB_FACTOR[job],
                    "applicant_gender": GENDER_FACTOR[gender],
                    "cv_format": FORMAT_FACTOR[fmt],
                },
                "text": arm_text(job, cond),
            }
        )
    return out


NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_osf_3gahc.py; every judgement is in its docstring.

University of Exeter (Oliver Hauser), UK participants on Prolific, February-March 2021
(preregistered 8 Feb 2021 with no data collected; analysis script finalised 7 Mar 2021). The
paper's Study 2: 761 analysed. Study 1 (field audit), the pilots and Study 3 are not built;
Study 3 has no deposited instrument (ask the authors for its .qsf, AsPredicted MY9_14Z).

THE INSTRUMENT. The deposit's "Study_3_-_Pre-Registered-_CV_-_MaleFemale.qsf" is Study 2's
(the authors' own numbering counted two pilots): its flow sets Job, Cond, Name, Dates1 and
Dates2 to exactly the Study 2 file's values, and its export tags are that file's columns.

THE EXPERIMENT. One page: a job description (HR Manager or software engineer), then a CV for
it from a man or a woman (Samuel Brown or Sarah Brown for HR, James Smith or Jessica Smith for
software), whose two jobs show calendar dates ("Jan 2015 - Present.", "Jan 2011 - Jan 2015.")
or only their length ("6 years", "4 years"). No CV has a gap. Eight arms, between people.

WORDS. Each arm is the job description and the CV as the .qsf composes them, with the arm's
Name, Dates1 and Dates2 piped in, word-for-word. OURS: the line breaks, the blank line between
the job description and the CV, and "- " before each bulleted item. Typography only: "─" and
"–" become "-", "&amp;" "&". Not carried: the instructions screen (survey mechanics), and
the CV's redaction line "Contact details: [email] [phone number]" under the name, the same in
every arm (QC fails a bracket pair in a condition).

WHO. The 787 randomised, less the 26 who failed the authors' preregistered gender manipulation
check (asked after the outcome): 761, the paper's N.

OUTCOMES. Page 1: how likely to advance the candidate, slider 0-100 ("Definitely not",
"Definitely yes"). Page 2: the applicant's age (dropdown 18 to 60 and "Over 60", coded 18-61;
no one chose "Over 60") and ethnicity (Asian, Black, Mixed, White, Other; listed under the
question, coded 1-5 in screen order; unordered). Not built: the recall of years and previous
jobs and the applicant-gender check, answerable from the CV.

PERSONA (asked at the end, after the CV; stable facts only): gender (Male, Female,
Non-binary/Other), year of birth (dropdown code + 1919), ethnic group, education and line of
work, each under the .qsf's own labels; "Prefer not to answer" blank. No Prolific ID is kept.

Checked (tests/test_gen_osf_3gahc.py), from the built rows: the paper's Study 2 regressions
(treatment 2.13, SE 0.94, gender -1.31; with the interaction 3.29, -0.12, -2.34) and mean age
36.15 (SD 10.68), n = 761."""


def recipe() -> dict[str, Any]:
    rejected = {
        "years_experience_H/S, prev_jobs_H/S": "recall of the CV's years and jobs, answerable "
        "from the condition (CONVENTIONS, 'Attention and recall checks are not outcomes')",
        "applicant_male, Q226": "the applicant's gender: the authors' manipulation check, "
        "answerable from the name; used only to select the analysed sample",
        "Contact details line": "'Contact details: [email] [phone number]', a redaction "
        "placeholder under the name, identical in every arm; left out because QC fails a "
        "bracket pair in a condition and the line describes nothing",
        "instructions (QID120)": "survey mechanics ('On the following pages you will be shown "
        "a brief job description and a randomly selected applicant CV')",
        "Study 3 (study3_moderator.csv)": "no instrument deposited: its CV values ('Jan 2019 - "
        "Present', '5 years') and columns (hire_10, CVtime) are in neither .qsf",
        "26 failing the gender check": "excluded as the authors preregistered; the check is "
        "asked after the outcome and gates no text",
    }
    outcomes = [
        {
            "var": "hire",
            "task_num": 0,
            "question": HIRE_Q,
            "scale": {
                "min": 0,
                "max": 100,
                "min_label": "Definitely not",
                "max_label": "Definitely yes",
            },
        },
        {
            "var": "app_age",
            "task_num": 1,
            "question": AGE_Q,
            "scale": {"min": 18, "max": 61, "min_label": "18", "max_label": "Over 60"},
        },
        {
            "var": "app_race",
            "task_num": 2,
            "question": RACE_Q
            + "\n"
            + "\n".join(f"({i}) {o}" for i, o in enumerate(RACE_OPTIONS.values(), start=1)),
            "scale": {"min": 1, "max": 5, "nominal": True},
            "response_recode": {raw: i for i, raw in enumerate(RACE_OPTIONS, start=1)},
        },
    ]
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "A CV for an HR manager or a software engineer job, from a man or a woman, showing "
            "each job's calendar dates or only its length in years: how likely would you be to "
            "advance the applicant, and how old and of what ethnicity do you think they are "
            "(Prolific, UK, February-March 2021)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "notes": NOTES,
        "experiment": EXPERIMENT,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "condition": {
            "source_var": "arm",
            "factors": ["job", "applicant_gender", "cv_format"],
            "considered_and_rejected": rejected,
            "arms": arms(),
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 101)},
        "missing_codes": [],
        "persona_map": {
            "gender": "gender",
            "year_of_birth": "year_of_birth",
            "ethnic_group": "ethnic_group",
            "education_level": "education_level",
            "line_of_work": "line_of_work",
        },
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
