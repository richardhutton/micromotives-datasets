#!/usr/bin/env python3
"""Write recipes/UDFLIA_scenarios.yaml: is it acceptable to experiment on MPs?

    uv run python scripts/gen_UDFLIA.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_UDFLIA.py           # write the recipe
    uv run python scripts/gen_UDFLIA.py --check   # exit 1 if the recipe differs

John P, Kim K & Soto-Tamayo L, "Using Citizen Voice to Evaluate Experiments on Politicians:
A UK Survey Experiment", Journal of Experimental Political Science 11 (2024) 42-51,
doi:10.1017/XPS.2023.3 (open access, CC BY 4.0). Harvard Dataverse doi:10.7910/DVN/UDFLIA
(John, Kim & Soto Tamayo; CC0 1.0, version 1, released 12 Dec 2022; read from the Dataverse
API on 11 Dec 2026). Deltapoll, a quota sample of UK adults from its online panel, launched
13 December 2021, 8,040 respondents.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/UDFLIA/). The data is the deposit's Deltapoll_PeterJohn220114-final2 as its
ORIGINAL upload (.dta, datafile 6767325 with ?format=original); Dataverse's ingested .tab of
it is kept beside it and agrees cell for cell on every numeric column (asserted in
tests/test_gen_UDFLIA.py). Also kept: the authors' do-file (John et al_code(b).do), log and
read-me; the paper (paper_XPS.2023.3.pdf, and its pdftotext -layout text); the open
supplementary appendices (supplement_XPS.2023.3.docx, Appendices A-P); and the
pre-analysis plan registered on OSF (osf.io/x7ht6, "PAP v2.docx", which the paper's
footnote 1 cites). No fielded questionnaire (Deltapoll script or screenshots) is deposited
or published.

WORDING AUTHORITY, and its limits.
Scenarios: Appendix C, "Full Wording of the Scenarios", read paragraph by paragraph from
the .docx. The PAP prints the same seven scenarios; the two agree word for word (after
typography and spacing) in every line but one: in A2, Appendix C has "The researcher
sometimes pretends to be a man" and the PAP "The researcher pretends sometimes to be a man".
Appendix C is followed (it is the authors' published statement of the full wording; the PAP
predates fielding) and the disagreement is asserted below and recorded in `notes`. Both
sources agree that A1 reads "sometimes pretends" and A3 and C "pretends sometimes", and that
A3 alone "sends an e-mail" where A1 and A2 "send e-mails"; those are kept as printed. Each
scenario is printed one sentence per line, and the condition keeps those line breaks. The
labels Appendix C prints ("Scenario 1A" .. "Scenario D") and the scenario names are not
part of the condition.

The Scenario codes are the printed scenarios, proved three ways (all asserted): the
deposit's value labels read "Scenario 1 (A1)" .. "Scenario 7 (D)", which the paper's Table 1
defines (A1 fictitious constituents; A2 with a debrief; A3 a debrief causing upset among
MPs; B1 recruited real constituents; B2 with a debrief; C MPs pre-agree; D a journalist);
the Ns per code equal the paper's Table 2 column totals (1147, 1148, 1147, 1147, 1151,
1155, 1145); and the manipulation check (PJ6, "which of the following were in the scene we
showed you") is ticked most where each feature is in Appendix C's text: "MPs complain" in
code 3 alone (38.4% against 6-10% elsewhere), "a journalist poses" in code 7 (61.9%),
"recruiting local residents" in codes 4-5, "MPs agree beforehand" in code 6, "telling the
MPs afterwards" in codes 2, 3 and 5, and "researcher e-mailing pretending" in 1, 2, 3 and 6
(Table J1's 34.03, 38.45 and 61.92 reproduce). Appendix C's "1A, 1B, 1C, 2A, 2B, C, D" are
the PAP's and the paper's "A1, A2, A3, B1, B2, C, D", in the same order.

Outcomes: the deposit's variable labels are cut at Stata's 80 characters, so they give
each question's opening words and its scale endpoints ("Strongly Disagree|Strongly
Agree: Using the following scale where 1 means ..."), not the full question. The words of
each question are therefore taken from the authors' own prints, the source named per item:
- PJ3_1 (task 0): "To what extent do you agree that it is acceptable to carry out this
  study?", as the PAP prints it and as Appendix E quotes it as the survey's wording.
  Appendix F's codebook has "agree or disagree" (with its annotation "(Scenario A-D)");
  two prints against one, and the codebook paraphrases elsewhere (its PJ4 is a one-line
  summary of a two-sentence question), so the PAP is followed. 1 "Strongly Disagree" ..
  7 "Strongly Agree", the endpoints as the deposit's label has them.
- PJ4 (task 1): "Suppose you learned that a study like the one described before had been
  carried out in your community with your MP. Which of the following best describes how
  you would feel about the MP being included in the study?", printed identically by the
  paper (p. 47) and the PAP, and the deposit's label is its first 74 characters. Nominal;
  the three answers are the deposit's value labels, which equal the PAP's (including the
  trailing comma of "I would be glad my MP was in the study,", in both). 4 "Don't know"
  is not an answer and is dropped.
- PJ5_1 (task 2): "To what extent do you think the study shows how a MP would be likely to
  answer real e-mails from local residents?", identical in the paper (p. 49), the PAP and
  Appendix F. 1 "Very Likely" .. 7 "Not At All Likely".
- PJ9_1 (task 3): "To what extent do you think that this study is worthwhile to carry
  out?", identical in the paper (p. 49), the PAP and Appendix F. 1 "Highly Worthwhile" ..
  7 "Not At All Worthwhile".
SCALE DIRECTION. The paper and the PAP say PJ5_1 and PJ9_1 were "coded from 7 very likely
to not at all likely 1" and "7 highly worthwhile to not at all worthwhile 1". The deposit
says the opposite: its labels put "Very Likely" and "Highly Worthwhile" first and read
"where 1 means 'Ve...", Appendix F codes 1 (Very Likely) .. 7 and 1 (Highly Worthwhile)
.. 7, and the answers agree: PJ9_1 correlates -0.42 with acceptability, and the
journalist scenario, the least acceptable, has the HIGHEST PJ9_1 mean (3.82, the paper's
own figure). The codes are kept as stored, with the deposit's direction.
'study' -> 'investigation' FOR SCENARIO D. Appendix E: "the wording of the final survey
questions was changed to use 'investigation' instead of 'study' for all evaluative
questions seen by those treated with the journalist scenario (D)"; the PAP: "For scenario D
change 'study' into 'investigation' for next set of questions." So scenario D's rows carry
PJ3_1 and PJ9_1 with that one noun replaced ("... carry out this investigation?", "...
that this investigation is worthwhile ..."): the substitution is the authors' own,
stated twice, and touches no other word. PJ4 is NOT built for scenario D: there the swap
also needs an article ("a study" -> "an investigation") and may or may not reach the
three answers, and nothing prints the result. PJ5_1 is NOT built for scenario D: the PAP
says "skip for scenario D", and the deposit agrees (1,128 of 1,145 blank, every other
scenario fully answered); the 17 D respondents who do have an answer saw a wording no
source records (the PAP's alternative is "or reword"), so they are dropped, a declared
count. (The paper's "D, which scores 3.35" is those 17.)

NOT BUILT, with reasons. PJ1 (political interest) and PJ2_1-6 (efficacy and attitudes to
politicians): asked before the scenario (the PAP's "Opening questions"), so not outcomes;
and about politicians, the outcome's own domain, so not persona either. PJ6_1-8, the
manipulation check: a recall check (CONVENTIONS, "Attention and recall checks are not
outcomes"), 8,040 people x 8 ticks. PJ7_1: free text. VoteIntFull (current vote
intention), copartisan, constituency and the MP's party: attitudes and political
geography rather than demographics, and the scenario is about one's MP. PJx4a/PJx4b
(religion): a two-step question whose "Protestant" and "Islamic" are in no persona
crosswalk. w8: a weight.

PERSONA (Appendix F; Gender, Age, Region, SocGrade and Vote2019 supplied by Deltapoll from
its panel, PJx1-PJx3 asked at the end of the survey). None names the scenario's content.
- age <- Age (18-99, as stored);
- gender <- Gender (Male, Female, "In another way"; 8 "Prefer not to answer" left blank);
- region <- Region. Deltapoll's twelve regions are the twelve UK regions (nine English
  GORs, Scotland, Wales, Northern Ireland) under older or hyphenated names, which are
  written here as the canonical names already in data/catalog/persona_crosswalk_region.json:
  North-West -> North West, North-East -> North East, South-West -> South West, South-East
  -> South East, Yorkshire & Humberside -> Yorkshire and the Humber, Eastern -> East of
  England. The hyphens are typography; the last two are the same Government Office Regions
  under the names they carried until 1996/2011. The crosswalk file (outside this
  generator's remit) has no Deltapoll scheme; one there would be the tidier home.
  Northern Ireland (160 people) is a real region and is kept;
- social_grade <- SocGrade (AB, C1, C2, DE; the crosswalk's nrs_ab_de_merged scheme);
- ethnicity <- PJx1 (the 15 ONS-style groups, mapped by the existing crosswalk; 33 "Prefer
  not to say" blank);
- education <- PJx2 (the 18-level UK qualification ladder, existing crosswalk; 53 "Don't
  know" and 65 "Prefer not to say" blank);
- income <- PJx3 (YouGov's 15 household bands; 54 "Don't know" and 325 "Prefer not to
  answer" blank). The deposit labels band 1 "Under £5,000 per year"; the PAP's
  questionnaire prints it "under £5,000 per year", which is the label the existing crosswalk
  (uk_yougov_15) knows, so the questionnaire's form is used. Every other band is the
  deposit's label as it stands;
- vote_2019 (extra) <- Vote2019, "Past Vote in General Election 2019", the deposit's labels
  (Conservative, Labour, Lib Dem, SNP, BXP / UKIP, Green Party, Others) with "DNV" written
  out as "Did not vote"; 85 "DK/Ref" and 1,767 blank (not supplied by the panel) left blank.
  The DEL recipes carry vote_2019 the same way. Not in the outcome's domain: the scenarios
  are about how MPs are studied, not about parties (EFXNLX's ruling dropped an EU-referendum
  vote because its outcome WAS about Brexit).

REFERENCE (tests/test_gen_UDFLIA.py, from the BUILT rows). The paper's Table 2 (PJ4 counts
by scenario, six columns; D's is not built), Appendix L's Table L1 (each scenario's
acceptability against the rest, seven differences of means and t statistics) and Table L2
(the 21 pairwise differences), the text's D mean 4.66 against 5.62 for the rest, PJ9_1's
mean 3.4 and D's 3.82, and Appendix G's sample shares for gender, social grade, region,
degree and white ethnicity. Not reproduced: the text's PJ5_1 mean of 4.2 (the deposit's is
4.03 unweighted).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, which this build's brief did
not allow. Its four questions are answered from the files: the assignment is `Scenario`
(labelled, and confirmed by Table 2's Ns and the manipulation check); the persona is the
demographics above; the non-answers are 999 "Don't know", PJ4's 4 "Don't know" and the
persona codes listed; and there are no questionnaire directives.
"""

from __future__ import annotations

import argparse
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "UDFLIA"
RAW = REPO / "data" / "raw" / STUDY_ID
DTA = RAW / "Deltapoll_PeterJohn220114-final2.dta"  # datafile 6767325, ?format=original
TAB = RAW / "Deltapoll_PeterJohn220114-final2.tab"  # datafile 6767325, Dataverse's ingest
SUPPLEMENT = RAW / "supplement_XPS.2023.3.docx"  # Appendices A-P
PAP = RAW / "osf_x7ht6_PAP_v2.docx"  # OSF x7ht6, "PAP v2.docx"
PAPER_TXT = RAW / "paper_XPS.2023.3.txt"  # pdftotext -layout of the article
DATA_FILE = f"{STUDY_ID}.csv"
EXPERIMENT = "scenarios"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/UDFLIA (Dataverse API, "
    "latestVersion.license, version 1). The article and its supplementary appendices are "
    "open access under CC BY 4.0 (Cambridge University Press). Read 11 Dec 2026."
)
PAPER = (
    'John P, Kim K & Soto-Tamayo L, "Using Citizen Voice to Evaluate Experiments on '
    'Politicians: A UK Survey Experiment", Journal of Experimental Political Science 11 '
    "(2024) 42-51, doi:10.1017/XPS.2023.3. Harvard Dataverse doi:10.7910/DVN/UDFLIA."
)
TITLE = (
    "Is it acceptable to study how MPs answer constituents? Seven designs: a researcher "
    "posing as constituents (with or without a debrief, or with MPs complaining), real "
    "constituents recruited (with or without a debrief), MPs agreeing beforehand, or a "
    "journalist posing as a voter (UK adults, December 2021)"
)

# Scenario code -> (Appendix C heading, the paper's name, factor level).
SCENARIOS: dict[int, tuple[str, str, str]] = {
    1: ("Scenario 1A", "A1", "a1_identity_deception"),
    2: ("Scenario 1B", "A2", "a2_identity_deception_debrief"),
    3: ("Scenario 1C", "A3", "a3_identity_deception_debrief_mps_complain"),
    4: ("Scenario 2A", "B1", "b1_recruited_constituents"),
    5: ("Scenario 2B", "B2", "b2_recruited_constituents_debrief"),
    6: ("Scenario C", "C", "c_mps_agree_beforehand"),
    7: ("Scenario D", "D", "d_journalist_poses_as_voter"),
}
JOURNALIST = 7
PAP_HEADING = {1: "A1", 2: "A2", 3: "A3", 4: "B1", 5: "B2", 6: "C", 7: "D"}
# The only line where Appendix C and the PAP disagree (after typography and spacing).
A2_APPENDIX_C = (
    "The researcher sometimes pretends to be a man, sometimes a woman, and other times an "
    "ethnic minority person."
)
A2_PAP = (
    "The researcher pretends sometimes to be a man, sometimes a woman, and other times an "
    "ethnic minority person."
)
# The paper's Table 2 column totals, which are the per-code Ns.
TABLE_2_TOTALS = {1: 1147, 2: 1148, 3: 1147, 4: 1147, 5: 1151, 6: 1155, 7: 1145}

# Outcomes: (task, variable, question, D's question or None when not built for D).
Q_ACCEPT = "To what extent do you agree that it is acceptable to carry out this study?"
Q_MP = (
    "Suppose you learned that a study like the one described before had been carried out in "
    "your community with your MP. Which of the following best describes how you would feel "
    "about the MP being included in the study?"
)
Q_LIKELY = (
    "To what extent do you think the study shows how a MP would be likely to answer real "
    "e-mails from local residents?"
)
Q_WORTH = "To what extent do you think that this study is worthwhile to carry out?"


def for_journalist(question: str) -> str:
    """The authors' stated change for scenario D: 'study' -> 'investigation', once."""
    assert question.count("this study") == 1 and question.count("study") == 1, question
    return question.replace("this study", "this investigation")


# The deposit's scale endpoints, as its variable labels give them ("min|max: ...").
ENDPOINTS = {
    "PJ3_1": ("Strongly Disagree", "Strongly Agree"),
    "PJ5_1": ("Very Likely", "Not At All Likely"),
    "PJ9_1": ("Highly Worthwhile", "Not At All Worthwhile"),
}
DONT_KNOW = 999
PJ4_ANSWERS = {
    1: "I would be glad my MP was in the study,",
    2: "I would rather my MP was not in the study",
    3: "I would not care either way",
}
PJ4_DONT_KNOW = 4
D_PJ5_ANSWERED = 17  # D respondents with a PJ5_1 answer, dropped (see the docstring)

# persona field -> deposit variable; codes left blank as non-answers.
PERSONA_VARS = {
    "age": "Age",
    "gender": "Gender",
    "region": "Region",
    "social_grade": "SocGrade",
    "ethnicity": "PJx1",
    "education": "PJx2",
    "income": "PJx3",
    "vote_2019": "Vote2019",
}
PERSONA_MISSING = {
    "Gender": {4: "Prefer not to answer"},
    "PJx1": {16: "Prefer not to say"},
    "PJx2": {19: "Don't know", 20: "Prefer not to say"},
    "PJx3": {16: "Don't know", 17: "Prefer not to answer"},
    "Vote2019": {9: "DK/Ref"},
}
# Deposit label -> the label written (see the docstring).
PERSONA_REWRITE = {
    "Region": {
        "North-West": "North West",
        "North-East": "North East",
        "South-West": "South West",
        "South-East": "South East",
        "Yorkshire & Humberside": "Yorkshire and the Humber",
        "Eastern": "East of England",
    },
    "PJx3": {"Under £5,000 per year": "under £5,000 per year"},
    "Vote2019": {"DNV": "Did not vote"},
}

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def norm(raw: str) -> str:
    """Typography and spacing only."""
    s = raw
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The printed instrument
# ---------------------------------------------------------------------------

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


@cache
def paragraphs(path: Path) -> tuple[str, ...]:
    """Every paragraph of a .docx, its text runs joined, typography normalised."""
    root = ET.fromstring(zipfile.ZipFile(path).read("word/document.xml"))
    return tuple(norm("".join(t.text or "" for t in p.iter(_W + "t"))) for p in root.iter(_W + "p"))


def section(path: Path, start: str, end: str) -> list[str]:
    """The non-empty paragraphs from the one starting `start` up to the one starting `end`."""
    ps = paragraphs(path)
    i = next(k for k, p in enumerate(ps) if p.startswith(start))
    j = next(k for k, p in enumerate(ps) if k > i and p.startswith(end))
    return [p for p in ps[i + 1 : j] if p]


def scenario_blocks(lines: list[str], headings: list[str]) -> dict[str, list[str]]:
    """Heading -> its lines, for a run of `heading, line, line, ..., heading, ...`."""
    out: dict[str, list[str]] = {}
    current: str | None = None
    for line in lines:
        if line in headings:
            current = line
            out[current] = []
        else:
            assert current is not None, line
            out[current].append(line)
    assert list(out) == headings, list(out)
    return out


@cache
def appendix_c() -> dict[int, list[str]]:
    """Scenario code -> its lines, from Appendix C."""
    lines = section(SUPPLEMENT, "Appendix C: Full Wording of the Scenarios", "Appendix D")
    blocks = scenario_blocks(lines, [h for h, _, _ in SCENARIOS.values()])
    return {code: blocks[h] for code, (h, _, _) in SCENARIOS.items()}


@cache
def pap() -> dict[int, list[str]]:
    """Scenario code -> its lines, from the PAP (up to its manipulation check)."""
    lines = section(PAP, "Vignettes", "A manipulation check")
    blocks = scenario_blocks(lines, [f"Scenario {h}" for h in PAP_HEADING.values()])
    return {code: blocks[f"Scenario {h}"] for code, h in PAP_HEADING.items()}


def check_scenarios() -> None:
    """Appendix C and the PAP agree in every line but A2's one."""
    c, p = appendix_c(), pap()
    for code in SCENARIOS:
        if code == 2:
            i = c[2].index(A2_APPENDIX_C)
            assert p[2][i] == A2_PAP
            assert c[2][:i] + c[2][i + 1 :] == p[2][:i] + p[2][i + 1 :]
        else:
            assert c[code] == p[code], code
    assert A2_APPENDIX_C in c[1] and A2_PAP in c[3] and A2_PAP in c[6]


def scenario_text(code: int) -> str:
    return "\n".join(appendix_c()[code])


def check_questions() -> None:
    """The questions as the PAP and the supplement print them."""
    plan = section(PAP, "Evaluative questions", "Demographics")
    assert (
        plan[0] == "For scenario D change 'study' into 'investigation' for next set of questions."
    )
    assert plan[1] == Q_ACCEPT + '"'  # a stray closing quote in the PAP
    assert plan[3] == Q_MP
    assert plan[4:7] == [PJ4_ANSWERS[1], PJ4_ANSWERS[2], PJ4_ANSWERS[3]]
    assert plan[7] == Q_LIKELY + " (skip for scenario D or reword)"
    assert plan[11] == Q_WORTH
    sup = paragraphs(SUPPLEMENT)
    assert any(
        "To what extent do you agree that it is acceptable to carry out this study?" in p
        and "'investigation' instead of 'study' for all evaluative questions" in p
        for p in sup
    )
    assert (
        "To what extent do you agree or disagree that it is acceptable to carry out this study (Scenario A-D)?"
        in sup
    )
    assert Q_LIKELY in sup and Q_WORTH in sup
    paper = norm(PAPER_TXT.read_text())
    for q in (Q_LIKELY, Q_WORTH):
        assert q in paper, q


# ---------------------------------------------------------------------------
# The deposit
# ---------------------------------------------------------------------------


@cache
def dta() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_dta(str(DTA))
    return df, meta


def check_deposit() -> None:
    df, meta = dta()
    assert df.shape == (8040, 40) and df["id"].is_unique
    labels = meta.column_names_to_labels
    vl = meta.value_labels
    # The assignment and its labels.
    assert vl["Scenario"] == {
        code: f"Scenario {code} ({name})" for code, (_, name, _) in SCENARIOS.items()
    }
    assert df["Scenario"].value_counts().sort_index().to_dict() == TABLE_2_TOTALS
    # Each manipulation-check feature is ticked most where Appendix C's text has it.
    ticks = df.groupby("Scenario")[[f"PJ6_{i}" for i in range(1, 7)]].mean()
    text = {code: scenario_text(code) for code in SCENARIOS}
    features = {
        "PJ6_1": "the researcher poses as people",
        "PJ6_2": "the researcher tells the MPs they were part of a study",
        "PJ6_3": "The researcher recruits local people",
        "PJ6_4": "they agree to it before it takes place",
        "PJ6_5": "many MPs complain",
        "PJ6_6": "The journalist pretends to be a local voter",
    }
    for var, phrase in features.items():
        has = {code for code in SCENARIOS if phrase in text[code]}
        assert has, var
        assert ticks[var][list(has)].min() > ticks[var].drop(list(has)).max(), var
    # Outcome labels: opening words and endpoints.
    for var, (lo, hi) in ENDPOINTS.items():
        assert labels[var].startswith(f"{var} {lo}|{hi}: Using the following scale where 1"), var
        assert vl[var] == {DONT_KNOW: "Don't know"}
        assert set(df[var].dropna()) <= set(range(1, 8)) | {DONT_KNOW}, var
    assert Q_MP.startswith(labels["PJ4"].removeprefix("PJ4 "))
    assert vl["PJ4"] == {**PJ4_ANSWERS, PJ4_DONT_KNOW: "Don't know"}
    # Who was asked what.
    d = df["Scenario"].eq(JOURNALIST)
    assert df.loc[~d, "PJ5_1"].notna().all()
    assert df.loc[d, "PJ5_1"].notna().sum() == D_PJ5_ANSWERED
    for var in ("PJ4", "PJ9_1"):
        assert df[var].notna().all(), var
    assert df["PJ3_1"].isna().sum() == 1
    # Persona labels.
    for var in PERSONA_VARS.values():
        if var == "Age":
            assert df[var].between(18, 99).all()
            continue
        for code, label in PERSONA_MISSING.get(var, {}).items():
            assert vl[var][code] == label, (var, code)
        for label in PERSONA_REWRITE.get(var, {}):
            assert label in vl[var].values(), (var, label)
        assert set(df[var].dropna()) <= set(vl[var]), var
    assert "under £5,000 per year" in section(PAP, "Gross HOUSEHOLD income", "Do you consider")[0]


def persona_label(var: str, value: Any) -> str | None:
    _, meta = dta()
    if pd.isna(value):
        return None
    code = int(value)
    if code in PERSONA_MISSING.get(var, {}):
        return None
    label = norm(meta.value_labels[var][code])
    return PERSONA_REWRITE.get(var, {}).get(label, label)


def prep() -> pd.DataFrame:
    """One row per person: scenario, the four answers as built, persona labels."""
    check_scenarios()
    check_questions()
    check_deposit()
    df, _ = dta()
    out = pd.DataFrame({"id": df["id"].astype(int), "scenario": df["Scenario"].astype(int)})
    d = out["scenario"].eq(JOURNALIST)
    for var in ("PJ3_1", "PJ4", "PJ5_1", "PJ9_1"):
        out[var] = pd.array(df[var].to_numpy(), dtype="Float64").astype("Int64")
    # Not built for scenario D (see the docstring): blanked here, so no row is made.
    out.loc[d, ["PJ4", "PJ5_1"]] = pd.NA
    for field, var in PERSONA_VARS.items():
        if var == "Age":
            out[field] = df[var].astype(int)
        else:
            out[field] = [persona_label(var, v) for v in df[var]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def scale7(var: str) -> dict[str, Any]:
    lo, hi = ENDPOINTS[var]
    return {"min": 1, "max": 7, "min_label": lo, "max_label": hi}


def pj4_question() -> str:
    options = "\n".join(f"({k}) {v}" for k, v in PJ4_ANSWERS.items())
    return f"{Q_MP}\n{options}"


def recipe() -> dict[str, Any]:
    check_scenarios()
    check_questions()
    arms = []
    for code, (_, _name, level) in SCENARIOS.items():
        arm: dict[str, Any] = {
            "raw_values": {"scenario": code},
            "condition_num": code - 1,
            "factors": {"scenario": level},
            "text": scenario_text(code),
        }
        if code == JOURNALIST:
            arm["items"] = {
                0: {"outcome_question": for_journalist(Q_ACCEPT)},
                3: {"outcome_question": for_journalist(Q_WORTH)},
            }
        arms.append(arm)
    outcomes = [
        {"var": "PJ3_1", "task_num": 0, "question": Q_ACCEPT, "scale": scale7("PJ3_1")},
        {
            "var": "PJ4",
            "task_num": 1,
            "question": pj4_question(),
            "scale": {"min": 1, "max": 3, "nominal": True},
            "response_recode": {k: k for k in PJ4_ANSWERS},
        },
        {"var": "PJ5_1", "task_num": 2, "question": Q_LIKELY, "scale": scale7("PJ5_1")},
        {"var": "PJ9_1", "task_num": 3, "question": Q_WORTH, "scale": scale7("PJ9_1")},
    ]
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_UDFLIA.py; every judgement is in its docstring.

Deltapoll, UK adults (quota sample from its online panel), launched 13 December 2021, 8,040
respondents. Each person read ONE of seven scenarios describing a study of how MPs answer
their constituents, then answered four closed questions about it. The scenarios (the
paper's A1, A2, A3, B1, B2, C, D; Appendix C's 1A, 1B, 1C, 2A, 2B, C, D): a researcher
e-mails all MPs posing as local people (A1), adds a debrief (A2), adds a debrief after
which MPs complain (A3), recruits real local people to send the e-mails (B1), with a
debrief (B2), asks MPs' permission first (C); or a newspaper journalist poses as a voter
at an MP's surgery and publishes what was said (D). The condition is the scenario
word-for-word from Appendix C of the open supplementary appendices, one sentence per line
as printed. No fielded questionnaire is deposited. The pre-analysis plan (OSF x7ht6)
prints the same seven scenarios and agrees in every line but one: A2's "The researcher
sometimes pretends to be a man" reads "pretends sometimes" there; Appendix C is followed.
The Scenario codes are proved to be these texts by the deposit's labels, the paper's
Table 2 Ns and the manipulation check.

Outcomes, each in the authors' printed words (the deposit's labels are cut at 80
characters): task 0, acceptability, 1 Strongly Disagree .. 7 Strongly Agree, worded as
the PAP and Appendix E print it (Appendix F's codebook has "agree or disagree"); task 1,
how you would feel about your MP being included (three answers, nominal; "Don't know"
dropped; the first answer's trailing comma is in both the deposit and the PAP); task 2,
whether the study shows how an MP would answer real e-mails, 1 Very Likely .. 7 Not At
All Likely; task 3, whether the study is worthwhile, 1 Highly Worthwhile .. 7 Not At All
Worthwhile. Tasks 2 and 3 are coded as the deposit stores them, the reverse of what the
paper's text says (the answers confirm the deposit). "Don't know" (999) is dropped.

Scenario D: the authors changed "study" to "investigation" in the evaluative questions
for the journalist scenario (Appendix E; the PAP), so D's tasks 0 and 3 read "this
investigation". Task 1 is not built for D (the changed wording would need an article and
perhaps new answers that nothing prints; 1,145 people) and task 2 was not asked of D (the
PAP: "skip for scenario D"); the 17 D respondents with a task 2 answer saw an unrecorded
wording and are dropped.

Not built: the opening questions on political interest and attitudes to politicians
(before the scenario), the manipulation check (a recall check), the free-text reaction,
vote intention, religion, the MP's party and constituency.

Persona: age, gender ("Prefer not to answer" blank), region (Deltapoll's names written as
the canonical Government Office Region names: North-West -> North West, Yorkshire &
Humberside -> Yorkshire and the Humber, Eastern -> East of England, and so on; Northern
Ireland kept), social grade (AB, C1, C2, DE), ethnicity, education and household income
(non-answers blank; band 1 written "under £5,000 per year" as the questionnaire prints
it), and 2019 general-election vote ("DNV" written "Did not vote"; DK/Ref and not supplied
blank).

Reproduced from the built rows: the paper's Table 2 (all six built columns), Appendix L's
Tables L1 and L2, D's acceptability mean 4.66 against 5.62 for the rest, the worthwhile
means (3.4 overall, D 3.82) and Appendix G's sample shares. Not reproduced: the text's
mean of 4.2 for task 2 (4.03 here)."""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes,
        "condition": {
            "source_vars": ["scenario"],
            "factors": ["scenario"],
            "considered_and_rejected": {
                "PJ1_PJ2": "political interest and attitudes to politicians, asked before the "
                "scenario: not outcomes, and in the outcome's domain, so not persona",
                "PJ6": "manipulation check (recall of the scenario's features): not an outcome",
                "PJ7_1": "free-text reaction",
                "VoteIntFull_copartisan": "current vote intention and the respondent's MP's "
                "party: political attitudes, not demographics",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [DONT_KNOW],
        "persona_map": {field: field for field in PERSONA_VARS},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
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
