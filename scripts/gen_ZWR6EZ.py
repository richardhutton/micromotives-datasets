#!/usr/bin/env python3
"""Write recipes/ZWR6EZ_{prep,diabetes,hpv}.yaml: 'lifestyle stigma' and NHS-funded prevention.

    uv run python scripts/gen_ZWR6EZ.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_ZWR6EZ.py           # write the three recipes
    uv run python scripts/gen_ZWR6EZ.py --check   # exit 1 if any recipe differs

Hildebrandt T, Bode L & Ng JSC, "Effect of 'lifestyle stigma' on public support for
NHS-provisioned pre-exposure prophylaxis (PrEP) and preventative interventions for HPV and
type 2 diabetes: a nationwide UK survey", BMJ Open 9 (2019) e029747,
doi:10.1136/bmjopen-2019-029747 (PMC6707679, read from Europe PMC on 11 Dec 2026). Harvard
Dataverse doi:10.7910/DVN/ZWR6EZ (Bode L, Hildebrandt T; CC0 1.0, version 2, released 26
Nov 2019; read from the Dataverse API on 11 Dec 2026). Prolific, 738 adults in Britain,
September 2016 (the .qsf was created and activated on 21 Sep 2016; the paper's ethics
approval is September 2016).

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES. The data is the deposit's one file, PREP_lifestyle_dataverse, as its ORIGINAL upload
(.sav, datafile 3207240 with ?format=original); Dataverse's ingested .tab of it is kept
beside it and agrees cell for cell (asserted in tests/test_gen_ZWR6EZ.py). The wording
authority is the fielded Qualtrics file, Attitudes_on_health.qsf (survey SV_efVV9k7zsnJmMwR,
"Attitudes on health", created and last activated 21 Sep 2016), sent by Dr Hildebrandt on
11 Dec 2026 (docs/email_ZWR6EZ.md). Its LastModified stamp is 11 Dec 2026, the day it was
exported. That it is the instrument the deposit came from is checked, not assumed: every
question variable's .sav label (cut at about 100 characters) is a prefix of the .qsf's
question text, every value label equals the .qsf's choice, including Q24's capital
"Strongly Approve" which no other question has, and the matrix's six row labels are the
.qsf's six statements (all asserted below).

THE DESIGN (the .qsf's survey flow, read node by node and asserted). One fixed sequence:
Introduction (consent; Q1 "Are you familiar with a pill that, if taken daily, can prevent
HIV?", Q2 "Are you familiar with a drug known as 'PrEP'?"); a BlockRandomizer showing ONE
of seven PrEP blocks; the RatingGroupNHS block (Q4, asked of everyone); a BlockRandomizer
showing ONE of two diabetes blocks; a BlockRandomizer showing ONE of three HPV blocks; the
General block (Q7 first, then questions not in the deposit, then demographics). So three
independent between-person experiments in a fixed order, each its own recipe: the order
was not randomised, so no CONVENTIONS ruling on unrecorded order is needed. Each block holds
one question, and each question has its own column in the deposit, so a person's arm is
the one filled column of their experiment (exactly one or none, asserted). The authors'
own condition variables agree wherever they are defined: prepcondition2 (1 = Q25 "people",
2 = Q29 "people who have frequent sex with multiple partners", blank for the other five),
conditiondia (1 = Q31, 2 = Q8), conditionhpv3 (1 = Q34, 2 = Q6, 3 = Q33), and
conditionhpv / conditionhpv2 likewise (asserted person by person). The arm codes in the
coded file are ours for PrEP (1-7, in the paper's order of listing) and the authors' for
diabetes (conditiondia) and HPV (conditionhpv3).

PrEP (ZWR6EZ_prep). Seven versions of one screen, differing only in who the trial was of:
"PrEP is a drug used to protect against exposure to the HIV virus. In a recent study of
approximately 500 <group>, this drug was shown to be almost entirely effective at
preventing HIV infection when used as directed. Based on this, would you approve or
disapprove of the NHS covering the costs of PrEP?" The groups (block names in brackets):
people (People, Q25), people who have frequent sex with multiple partners
(PeopleMulitplePartners, Q29), gay men (GayMen, Q24), gay men who have frequent sex with
multiple partners (GayMenMultiple, Q3), high risk gay men (HighriskGay, Q26), pregnant
women (PregnantWomen, Q28), non-UK born people (Immigrants, Q27). The condition is the two
sentences before the question; their shared opening sentence is `shared_context`, and each
arm carries the second sentence word-for-word. The question is the outcome. Q3's comma after
"partners" is bold in the .qsf (<strong>,</strong>); markup is dropped, as are &nbsp; and
the line breaks inside the HTML. Q24's top answer is labelled "Strongly Approve" (the other
six "Strongly approve"), so that arm's scale carries its own label.
Then Q4, the matrix asked of everyone on the next page: "Based upon what you know of this
drug, please rate your approval of the NHS covering the costs of it for the following
people:" with six rows (Gay men, Non-UK born people, Pregnant women, Sexually active
adolescents, Drug addicts, Sex workers; shown in a random order per person, not recorded;
each row is its own outcome). Its scale runs the other way: 1 "Strongly approve" .. 5
"Strongly disapprove", as the .qsf and the .sav both have it; codes are kept as stored.

Diabetes (ZWR6EZ_diabetes). A question-wording experiment: the lifestyle clause is inside
the question ("Would you approve of the NHS covering the cost of a drug that could
effectively prevent Type II Diabetes, which is often associated with unhealthy eating and
inactive lifestyles?", Q8, against the same question ending at "Type II Diabetes?", Q31).
No text precedes the question, so nothing can be split off as a stimulus without cutting a
sentence. The condition is therefore narrated, by the 9.14 / rpw4u precedent (the IP
environmental-tax recipe): `You were asked: "<the arm's question>"`, the outcome being the
same question. The words `You were asked:` and the quotation marks are ADDED.

HPV (ZWR6EZ_hpv). Three versions of the girls' vaccine screen, differing in the opening
sentence: "HPV, or 'human papilloma virus', is a common sexually transmitted disease in
women." (Q33, the paper's lifestyle arm), "... can cause cervical cancer in women." (Q34,
its control) or "... is a common sexually transmitted disease that can cause cervical
cancer in women." (Q6, the combined arm the paper leaves out). Each is followed by the same
question, "Do you approve of the NHS covering the cost of the HPV vaccine for all girls age
12 to 13?", the outcome. The opening sentence is the condition. Curly quotes straightened.
Then Q7, the first question of the next block, asked of everyone: "Men can also carry HPV.
Would you approve of the NHS covering the cost of the HPV vaccine for boys, as well?" Its
"as well" refers to the girls' question, so the condition of a Q7 row is the arm's sentence
then `You were asked: "<the girls' question>"` (ADDED words: `You were asked:` and the
quotation marks; CONVENTIONS, "Narrating what the respondent did"; true for every row,
since a row exists only for someone who answered the girls' question). The PrEP matrix
rows carry the same narration of the PrEP question, for the same reason and in the same
words, so every later item in either experiment reads the same way.

THE PAPER'S WORDING IS NOT USED. It quotes the HPV control as "... Do you approve of the
NHS funding of the HPV vaccine ..." and the lifestyle arm as "HPV, or the 'human papilloma
virus', ...", and the diabetes question as "Would you approve of NHS covering the cost of
a drug that could effectively prevent type 2 diabetes"; the .qsf (and the deposit's labels)
read "covering the cost of", no "the" before 'human papilloma virus', "the NHS" and
"Type II Diabetes". The .qsf is followed. The paper also prints the HPV lifestyle arm's n
as 255; the deposit has 225 (Q33), which is what its own Table 1 N (466 = 241 + 225) needs.

NOT BUILT, with reasons. Q1 and Q2 (familiarity with a pill that prevents HIV and with
PrEP): asked before the PrEP experiment, but about the very drug the PrEP outcomes judge,
so not persona there (the domain rule), and kept out of the other two for one persona
across the study. Q4 and Q7 for people with no arm in their experiment (the 11 with no
PrEP answer, one of whom answered all six Q4 rows; the 14 with no HPV answer, two of whom
answered Q7): their arm is unknown. The authors' derived columns (prepsupport, diasupport,
hpvsupport*, nhsoverall, ideology, sexuality, gendermf): the rows are built from the
question columns; one of them, prepsupport, holds a 4 for a person (file row 11) with no
answer in any PrEP column and no prepcondition2, a value no question column supports, so
it gives no row. The General block's other questions (Q5, Q9-Q15) and the consent screen
are not in the deposit. Ten rows of the file (the first ten) are empty but for one
ethnicity tick, and give no rows.

PERSONA, labels from the .sav's own value labels (which equal the .qsf's choices), asked at
the end of the survey (the General block), in no experiment's domain:
- age_band <- Q16 "What is your age?" (bands "18 - 24" .. "85 or older"; one person
  answered "Under 18", kept as answered: it is their answer, and Prolific's own age rule is
  not ours to apply);
- gender <- Q17 "With what gender do you identify?" (Male, Female, Other; 4 "Prefer not to
  say" left blank);
- sexual_orientation <- Q18 (Heterosexual or straight; Homosexual, gay, or queer; Other;
  4 "Prefer not to say" left blank). PrEP arms name gay men, and the persona can say a
  person is gay: the condition names a group but says nothing about what that group thinks
  or does, so this is the ruled-on "mention" case (CONVENTIONS, "The condition must not
  name the respondent's own persona category"), not a substitution;
- ideology <- Q20 (Very conservative .. Very liberal).
LEFT OUT: ethnicity (Q19). It is a tick-all question ("Which of the following best
describe your race or ethnicity?", .qsf selector MSB), and 10 people ticked two or more, so
for them there is no single answer to write; and two of its five labels, "Mixed race" and
"Black/African Caribbean/Black British", are in no persona crosswalk
(data/catalog/persona_crosswalk_ethnicity.json, outside this generator's remit), so QC rule
14 would report them. Writing only the mapped ones would blank exactly the Mixed and Black
respondents. Left out whole until a crosswalk entry and a multi-tick ruling exist.

REFERENCE. The paper's Table 1 is reproduced from the BUILT rows: every mean and SD (to the
two places printed), each N (220, 723, 466), the diabetes t (6.22) and the HPV t (4.80, the
unequal-variance form; the equal-variance form is 4.84), and the HIV p (0.38). The HIV t
computes to 0.875 (0.874 unequal-variance) against the printed 0.88. Also reproduced from
the built rows: the overall means and SDs of the Results (HPV 4.21/1.07 and HIV 3.80/1.08
over the two arms analysed, diabetes 3.78/1.11), girls 4.24 against boys 4.08 (girls over
all three HPV arms), the boys' question lower where sexual transmission is mentioned
(p < 0.01), the arm ns the Methods print (115, 105, 241, 367, 356), and the sample's age,
gender and ideology shares. Ethnicity shares are reproduced from the deposit (ethnicity is
not in the persona). Not reproduced: the three cross-disease t statistics (8.22, 10.33,
0.42), which no pairing of the deposit's columns tried gives. See tests/test_gen_ZWR6EZ.py.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, which this build's brief did
not allow. Its four questions are answered from the files: the assignment is the one filled
question column per experiment, set by the .qsf's BlockRandomizers and confirmed by the
authors' condition variables; the persona is the demographics block; the only non-answers
are the two "Prefer not to say" codes; and the questions carry no directives.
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
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "ZWR6EZ"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = RAW / "Attitudes_on_health.qsf"
SAV = RAW / "PREP_lifestyle_dataverse.sav"  # datafile 3207240, ?format=original
TAB = RAW / "PREP_lifestyle_dataverse.tab"  # datafile 3207240, Dataverse's ingest
PAPER_XML = RAW / "paper_PMC6707679.xml"  # Europe PMC full text
DATA_FILE = f"{STUDY_ID}.csv"
EXPERIMENTS = ("prep", "diabetes", "hpv")


def recipe_path(experiment: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{experiment}.yaml"


LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/ZWR6EZ (Dataverse "
    "API, latestVersion.license, version 2). The questionnaire (.qsf) was sent by the "
    "author, Dr Timothy Hildebrandt, on 11 Dec 2026 for this use. Read 11 Dec 2026."
)
PAPER = (
    "Hildebrandt T, Bode L & Ng JSC, \"Effect of 'lifestyle stigma' on public support for "
    "NHS-provisioned pre-exposure prophylaxis (PrEP) and preventative interventions for HPV "
    'and type 2 diabetes: a nationwide UK survey", BMJ Open 9 (2019) e029747, '
    "doi:10.1136/bmjopen-2019-029747. Harvard Dataverse doi:10.7910/DVN/ZWR6EZ."
)
TITLES = {
    "prep": "Should the NHS pay for PrEP, the HIV-prevention drug? Seven versions naming who "
    "it was tested on, from 'people' to 'gay men who have frequent sex with multiple "
    "partners' (adults in Britain, 2016)",
    "diabetes": "Should the NHS pay for a drug that prevents type 2 diabetes? Asked with or "
    "without saying the disease is often associated with unhealthy eating and inactive "
    "lifestyles (adults in Britain, 2016)",
    "hpv": "Should the NHS pay for the HPV vaccine for girls, and for boys? HPV described as "
    "a sexually transmitted disease, a cause of cervical cancer, or both (adults in "
    "Britain, 2016)",
}

# Block description -> (question id, export tag), as the .qsf has them.
PREP_BLOCKS = {
    "People": "Q25",
    "PeopleMulitplePartners": "Q29",
    "GayMen": "Q24",
    "GayMenMultiple": "Q3",
    "HighriskGay": "Q26",
    "PregnantWomen": "Q28",
    "Immigrants": "Q27",
}
# Arm code -> (export tag, factor level, the group as the .qsf words it). Paper's order.
PREP_ARMS: dict[int, tuple[str, str, str]] = {
    1: ("Q25", "people", "people"),
    2: ("Q29", "people_multiple_partners", "people who have frequent sex with multiple partners"),
    3: ("Q24", "gay_men", "gay men"),
    4: ("Q3", "gay_men_multiple_partners", "gay men who have frequent sex with multiple partners"),
    5: ("Q26", "high_risk_gay_men", "high risk gay men"),
    6: ("Q28", "pregnant_women", "pregnant women"),
    7: ("Q27", "non_uk_born_people", "non-UK born people"),
}
PREP_SHARED = "PrEP is a drug used to protect against exposure to the HIV virus."
PREP_SENTENCE = (
    "In a recent study of approximately 500 {group}, this drug was shown to be almost "
    "entirely effective at preventing HIV infection when used as directed."
)
PREP_Q = "Based on this, would you approve or disapprove of the NHS covering the costs of PrEP?"
MATRIX = "Q4"
MATRIX_ROWS = [f"Q4_{i}" for i in range(1, 7)]

DIA_BLOCKS = {"DiabetesNoInfo": "Q31", "DiabetesExtraInfo": "Q8"}
# Arm code (the authors' conditiondia) -> (export tag, factor level).
DIA_ARMS: dict[int, tuple[str, str]] = {1: ("Q31", "absent"), 2: ("Q8", "present")}

HPV_BLOCKS = {"HPVcancer": "Q34", "HPVcancerSTD": "Q6", "HPVwomenSTD": "Q33"}
# Arm code (the authors' conditionhpv3) -> (export tag, factor level).
HPV_ARMS: dict[int, tuple[str, str]] = {
    1: ("Q34", "cervical_cancer"),
    2: ("Q6", "sti_and_cervical_cancer"),
    3: ("Q33", "sti"),
}
HPV_Q = "Do you approve of the NHS covering the cost of the HPV vaccine for all girls age 12 to 13?"
BOYS = "Q7"

ASKED = 'You were asked: "{question}"'  # ADDED words: see the docstring

APPROVE_UP = {
    1: "Strongly disapprove",
    2: "Disapprove",
    3: "Neither approve nor disapprove",
    4: "Approve",
    5: "Strongly approve",
}
APPROVE_DOWN = {
    1: "Strongly approve",
    2: "Approve",
    3: "Neither approve nor disapprove",
    4: "Disapprove",
    5: "Strongly disapprove",
}

# persona field -> .sav variable; codes left blank as non-answers.
PERSONA_VARS = {
    "age_band": "Q16",
    "gender": "Q17",
    "sexual_orientation": "Q18",
    "ideology": "Q20",
}
PERSONA_MISSING = {"Q17": [4], "Q18": [4]}  # "Prefer not to say"

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def norm(raw: str) -> str:
    """HTML to one line of plain text. Typography only."""
    s = re.sub(r"<[^>]+>", "", raw or "")
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The questionnaire
# ---------------------------------------------------------------------------


@cache
def qsf() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(QSF.read_text())
    assert data["SurveyEntry"]["SurveyID"] == "SV_efVV9k7zsnJmMwR"
    assert data["SurveyEntry"]["SurveyCreationDate"].startswith("2016-09-21")
    assert data["SurveyEntry"]["LastActivated"].startswith("2016-09-21")
    return data


# QID -> (question type, opening words): the survey's closing screen and Prolific ID.
CLOSING = {
    "QID38": ("DB", "Thank you for completing this survey."),
    "QID39": ("TE", "Please enter your Prolific ID"),
}


@cache
def questions() -> dict[str, dict[str, Any]]:
    """Export tag (Q3, Q24, ...) -> question payload, for every question in a live block."""
    by_qid = {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }
    out: dict[str, dict[str, Any]] = {}
    for block in blocks().values():
        for qid in block["questions"]:
            if qid in CLOSING:
                continue
            tag = by_qid[qid]["DataExportTag"]
            assert tag not in out, tag
            out[tag] = by_qid[qid]
    # The two closing items reuse the tags Q33 and Q34 of HPV questions (Qualtrics
    # numbered them before the HPV blocks were added). Neither is in the deposit: the
    # thank-you screen collects nothing and the Prolific ID was removed.
    for qid, (kind, start) in CLOSING.items():
        assert by_qid[qid]["QuestionType"] == kind, qid
        assert norm(by_qid[qid]["QuestionText"]).startswith(start), qid
    return out


@cache
def blocks() -> dict[str, dict[str, Any]]:
    """Block ID -> description and question ids, trash excluded."""
    payload = next(e for e in qsf()["SurveyElements"] if e["Element"] == "BL")["Payload"]
    out: dict[str, dict[str, Any]] = {}
    for b in payload.values():
        if b["Type"] == "Trash":
            continue
        qids = [x["QuestionID"] for x in b.get("BlockElements", []) if x["Type"] == "Question"]
        out[b["ID"]] = {"description": b["Description"], "questions": qids}
    return out


def block_tags(block_id: str) -> list[str]:
    by_qid = {p["QuestionID"]: tag for tag, p in questions().items()}
    return [by_qid[q] for q in blocks()[block_id]["questions"] if q not in CLOSING]


def check_flow() -> None:
    """The survey flow is the fixed sequence the docstring describes."""
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    desc = {k: v["description"] for k, v in blocks().items()}
    shape = []
    for node in flow:
        if node["Type"] == "BlockRandomizer":
            assert node["SubSet"] == 1, node
            members = {desc[c["ID"]]: block_tags(c["ID"]) for c in node["Flow"]}
            for m in members.values():
                assert len(m) == 1
            shape.append({k: v[0] for k, v in members.items()})
        else:
            shape.append(desc[node["ID"]])
    assert shape == [
        "Introduction",
        PREP_BLOCKS,
        "RatingGroupNHS",
        DIA_BLOCKS,
        HPV_BLOCKS,
        "General",
    ], shape
    by_desc = {v["description"]: k for k, v in blocks().items()}
    assert block_tags(by_desc["RatingGroupNHS"]) == [MATRIX]
    assert block_tags(by_desc["Introduction"]) == ["Q32", "Q1", "Q2"]
    general = block_tags(by_desc["General"])
    assert general[0] == BOYS and general[-5:] == ["Q16", "Q17", "Q18", "Q19", "Q20"], general


def text(tag: str) -> str:
    return norm(questions()[tag]["QuestionText"])


def choices(tag: str) -> dict[int, str]:
    q = questions()[tag]
    assert "RecodeValues" not in q, tag
    assert [int(c) for c in q["ChoiceOrder"]] == sorted(int(c) for c in q["Choices"]), tag
    return {int(k): norm(v["Display"]) for k, v in q["Choices"].items()}


def scale_labels(tag: str) -> dict[int, str]:
    """A single-answer question's 1-5 labels; ForceResponse is off throughout."""
    q = questions()[tag]
    assert q["Validation"]["Settings"]["ForceResponse"] == "OFF", tag
    labels = choices(tag)
    want = dict(APPROVE_UP)
    if tag == "Q24":
        want[5] = "Strongly Approve"
    assert labels == want, (tag, labels)
    return labels


def prep_arm_text(code: int) -> str:
    """The arm's second sentence, after checking the whole screen."""
    tag, _, group = PREP_ARMS[code]
    sentence = PREP_SENTENCE.format(group=group)
    assert text(tag) == f"{PREP_SHARED} {sentence} {PREP_Q}", (tag, text(tag))
    return sentence


def matrix() -> tuple[str, list[str], dict[int, str]]:
    """Q4's stem, its six statements in .qsf order, and its 1-5 labels."""
    q = questions()[MATRIX]
    assert q["QuestionType"] == "Matrix" and q["Selector"] == "Likert"
    assert q["Randomization"]["Type"] == "All"  # rows in a random order, not recorded
    assert [int(c) for c in q["ChoiceOrder"]] == list(range(1, 7))
    statements = [norm(q["Choices"][str(i)]["Display"]) for i in range(1, 7)]
    labels = {int(k): norm(v["Display"]) for k, v in q["Answers"].items()}
    assert labels == APPROVE_DOWN
    assert "RecodeValues" not in q
    return text(MATRIX), statements, labels


def diabetes_question(code: int) -> str:
    tag, level = DIA_ARMS[code]
    q = text(tag)
    base = "Would you approve of the NHS covering the cost of a drug that could effectively prevent Type II Diabetes"
    clause = ", which is often associated with unhealthy eating and inactive lifestyles"
    assert q == base + (clause if level == "present" else "") + "?", (tag, q)
    return q


def hpv_sentence(code: int) -> str:
    tag, _ = HPV_ARMS[code]
    q = text(tag)
    assert q.endswith(" " + HPV_Q), (tag, q)
    sentence = q[: -len(HPV_Q) - 1]
    assert sentence.startswith("HPV, or 'human papilloma virus', ") and sentence.endswith(
        " in women."
    )
    return sentence


# ---------------------------------------------------------------------------
# The deposit
# ---------------------------------------------------------------------------


@cache
def sav() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(SAV))
    return df, meta


def check_labels() -> None:
    """The deposit's labels are this .qsf's wording, cut short; its value labels its choices."""
    df, meta = sav()
    labels = meta.column_names_to_labels
    vlabels = meta.variable_value_labels
    one = [t for t, _, _ in PREP_ARMS.values()]
    one += [t for t, _ in DIA_ARMS.values()] + [t for t, _ in HPV_ARMS.values()]
    one += [BOYS, "Q1", "Q2", "Q16", "Q17", "Q18", "Q20"]
    for tag in one:
        label = norm(labels[tag])
        stem = label[:-3] if label.endswith("...") else label
        assert text(tag).startswith(stem), (tag, label)
        assert {int(k): norm(v) for k, v in vlabels[tag].items()} == choices(tag), tag
    stem, statements, answer_labels = matrix()
    for var, statement in zip(MATRIX_ROWS, statements, strict=True):
        head, _, row = norm(labels[var]).rpartition("...-")
        assert stem.startswith(head) and row == statement, (var, labels[var])
        assert {int(k): norm(v) for k, v in vlabels[var].items()} == answer_labels, var
    for tag in one + MATRIX_ROWS:
        assert set(df[tag].dropna()) <= set(range(1, 10)), tag


def one_filled(df: pd.DataFrame, tags: list[str]) -> pd.Series:
    """Each person's one filled column among `tags`, or None; never two."""
    filled = df[tags].notna()
    assert filled.sum(axis=1).le(1).all(), tags
    return filled.idxmax(axis=1).where(filled.any(axis=1))


def arms_of(df: pd.DataFrame) -> pd.DataFrame:
    """Arm codes per experiment, from the filled columns, checked against the authors'."""
    prep_code = {tag: code for code, (tag, _, _) in PREP_ARMS.items()}
    dia_code = {tag: code for code, (tag, _) in DIA_ARMS.items()}
    hpv_code = {tag: code for code, (tag, _) in HPV_ARMS.items()}
    out = pd.DataFrame(
        {
            "prep_arm": one_filled(df, list(prep_code)).map(prep_code),
            "diabetes_arm": one_filled(df, list(dia_code)).map(dia_code),
            "hpv_arm": one_filled(df, list(hpv_code)).map(hpv_code),
        }
    ).astype("Int64")
    # The authors' condition variables, wherever they are defined.
    a = df["prepcondition2"]
    assert (out["prep_arm"][a.eq(1)] == 1).all() and (out["prep_arm"][a.eq(2)] == 2).all()
    assert out["prep_arm"].isin([1, 2]).sum() == a.notna().sum() == 220
    assert (out["diabetes_arm"] == df["conditiondia"].astype("Int64")).fillna(False).sum() == 723
    assert out["diabetes_arm"].notna().sum() == 723
    assert (out["hpv_arm"] == df["conditionhpv3"].astype("Int64")).fillna(False).sum() == 724
    assert out["hpv_arm"].notna().sum() == 724
    # conditionhpv: 1 = Q34, 2 = Q33; conditionhpv2: 1 = Q34, 2 = Q6.
    h1, h2 = df["conditionhpv"], df["conditionhpv2"]
    assert out["hpv_arm"][h1.eq(1)].eq(1).all() and out["hpv_arm"][h1.eq(2)].eq(3).all()
    assert out["hpv_arm"][h2.eq(1)].eq(1).all() and out["hpv_arm"][h2.eq(2)].eq(2).all()
    assert h1.notna().sum() == 466 and h2.notna().sum() == 499
    return out


def check_deposit() -> None:
    df, _ = sav()
    assert df.shape == (738, 45)
    check_labels()
    arms = arms_of(df)
    assert arms["prep_arm"].value_counts().sort_index().tolist() == [115, 105, 123, 90, 94, 101, 99]
    assert arms["diabetes_arm"].value_counts().sort_index().tolist() == [367, 356]
    assert arms["hpv_arm"].value_counts().sort_index().tolist() == [241, 258, 225]
    # The one prepsupport value with no PrEP answer behind it (file row 11).
    stray = df["prepsupport"].notna() & arms["prep_arm"].isna()
    assert stray.sum() == 1 and df.loc[stray, "prepcondition2"].isna().all()
    # Q19 is tick-all: ten people ticked more than one (why ethnicity is left out).
    ticks = df[[f"Q19_{i}" for i in range(1, 6)]].notna().sum(axis=1)
    assert (ticks > 1).sum() == 10


def prep() -> pd.DataFrame:
    """One row per person: the three arm codes, every answer, persona labels."""
    check_flow()
    check_deposit()
    df, meta = sav()
    out = pd.DataFrame({"pid": range(1, len(df) + 1)})
    arms = arms_of(df).reset_index(drop=True)
    out = pd.concat([out, arms], axis=1)
    answers = [t for t, _, _ in PREP_ARMS.values()] + MATRIX_ROWS
    answers += [t for t, _ in DIA_ARMS.values()] + [t for t, _ in HPV_ARMS.values()] + [BOYS]
    for tag in answers:
        out[tag] = pd.array(df[tag].to_numpy(), dtype="Float64").astype("Int64")
    for field, var in PERSONA_VARS.items():
        labels = {int(k): norm(v) for k, v in meta.variable_value_labels[var].items()}
        drop = set(PERSONA_MISSING.get(var, []))
        out[field] = [None if pd.isna(v) or int(v) in drop else labels[int(v)] for v in df[var]]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def scale(labels: dict[int, str]) -> dict[str, Any]:
    return {
        "min": 1,
        "max": 5,
        "min_label": labels[1],
        "max_label": labels[5],
        "mid_label": labels[3],
    }


PERSONA_MAP = {field: field for field in PERSONA_VARS}
PERSONA_NOTE = (
    "Persona, from the demographics at the end of the survey: age band (one person answered "
    '"Under 18", kept), gender and sexual orientation ("Prefer not to say" blank) and '
    "ideology (Very conservative .. Very liberal). Ethnicity left out: a tick-all question "
    "that ten people answered with two or more groups, two of whose labels are in no persona "
    "crosswalk."
)
COMMON_NOTE = (
    "Prolific, September 2016, 738 adults in Britain. One fixed sequence, three independent "
    "between-person experiments, each its own recipe: PrEP (seven versions), then type 2 "
    "diabetes (two), then the HPV vaccine (three). Wording from the fielded Qualtrics file the "
    "author sent on 11 Dec 2026, whose text the deposit's (truncated) labels match; the "
    "paper's quotations of the questions differ from it in small words and are not used. "
    "Each person's arm is the one filled question column of that experiment, which agrees "
    "with the authors' own condition variables wherever they are defined."
)


def recipe_prep() -> dict[str, Any]:
    stem, statements, down = matrix()
    asked = ASKED.format(question=PREP_Q)
    arms = []
    for code, (tag, level, _) in PREP_ARMS.items():
        sentence = prep_arm_text(code)
        up = scale_labels(tag)
        item0: dict[str, Any] = {"outcome_var": tag}
        if up != APPROVE_UP:
            item0["scale"] = scale(up)
        items: dict[int, Any] = {0: item0}
        for task in range(1, 7):
            items[task] = {"condition_text": f"{sentence}\n\n{asked}"}
        arms.append(
            {
                "raw_values": {"prep_arm": code},
                "condition_num": code - 1,
                "factors": {"trial_group": level},
                "text": sentence,
                "items": items,
            }
        )
    outcomes: list[dict[str, Any]] = [
        {"task_num": 0, "question": PREP_Q, "scale": scale(APPROVE_UP)}
    ]
    for task, (var, statement) in enumerate(zip(MATRIX_ROWS, statements, strict=True), start=1):
        outcomes.append(
            {"var": var, "task_num": task, "question": f"{stem} {statement}", "scale": scale(down)}
        )
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_ZWR6EZ.py; every judgement is in its docstring. {COMMON_NOTE}

PrEP: one screen in seven versions, differing only in who the trial of the drug was of
(people; people who have frequent sex with multiple partners; gay men; gay men who have
frequent sex with multiple partners; high risk gay men; pregnant women; non-UK born people).
The condition is the screen's two sentences before its question, word-for-word; the
question is task 0 (1 Strongly disapprove .. 5 Strongly approve; the gay-men version labels
5 "Strongly Approve", kept). Tasks 1-6: the next page, asked of everyone, rating approval of
the NHS covering the costs "for the following people" (six rows in a random order per
person, each its own outcome; 1 Strongly approve .. 5 Strongly disapprove, the other way
round, as fielded and stored). Their condition adds the ADDED words `You were asked:` and
quotation marks around the PrEP question, which they had just answered. The paper analyses
only the first two versions (Table 1: 3.73 against 3.86); the built rows reproduce it.
Not built: Q4 for the 11 people with no PrEP answer (their version is unknown).

{PERSONA_NOTE}"""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": "prep",
        "title": TITLES["prep"],
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["prep_arm"],
            "factors": ["trial_group"],
            "routing_check": True,
            "considered_and_rejected": {
                "Q1_Q2": "familiarity with a pill that prevents HIV and with PrEP, asked before "
                "the experiment: about the drug the outcomes judge, so not persona",
                "prepcondition2": "the authors' two-arm code (people / multiple partners); "
                "agrees with the filled column, which also covers the other five versions",
            },
            "shared_context": PREP_SHARED,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 6)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
    }


def recipe_diabetes() -> dict[str, Any]:
    arms = []
    for code, (tag, level) in DIA_ARMS.items():
        q = diabetes_question(code)
        scale_labels(tag)
        arms.append(
            {
                "raw_values": {"diabetes_arm": code},
                "condition_num": code - 1,
                "factors": {"lifestyle_clause": level},
                "text": ASKED.format(question=q),
                "items": {0: {"outcome_var": tag, "outcome_question": q}},
            }
        )
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_ZWR6EZ.py; every judgement is in its docstring. {COMMON_NOTE}

Type 2 diabetes: a question-wording experiment. Half were asked "Would you approve of the
NHS covering the cost of a drug that could effectively prevent Type II Diabetes?", half the
same question with ", which is often associated with unhealthy eating and inactive
lifestyles" before the question mark. Nothing preceded the question on screen, so the
condition is narrated, by the IP 9.14 / rpw4u precedent: `You were asked: "<the arm's
question>"`, the words `You were asked:` and the quotation marks ADDED; the outcome is the
same question (1 Strongly disapprove .. 5 Strongly approve). The paper's Table 1 (3.53
against 4.03, t = 6.22, N = 723) is reproduced from the built rows.

{PERSONA_NOTE}"""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": "diabetes",
        "title": TITLES["diabetes"],
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["diabetes_arm"],
            "factors": ["lifestyle_clause"],
            "routing_check": True,
            "arms": arms,
        },
        "outcomes": [{"task_num": 0, "question": diabetes_question(1), "scale": scale(APPROVE_UP)}],
        "response_recode": {k: k for k in range(1, 6)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
    }


def recipe_hpv() -> dict[str, Any]:
    asked = ASKED.format(question=HPV_Q)
    boys = text(BOYS)
    assert boys == (
        "Men can also carry HPV. Would you approve of the NHS covering the cost of the HPV "
        "vaccine for boys, as well?"
    )
    scale_labels(BOYS)
    arms = []
    for code, (tag, level) in HPV_ARMS.items():
        sentence = hpv_sentence(code)
        scale_labels(tag)
        arms.append(
            {
                "raw_values": {"hpv_arm": code},
                "condition_num": code - 1,
                "factors": {"hpv_described_as": level},
                "text": sentence,
                "items": {
                    0: {"outcome_var": tag},
                    1: {"condition_text": f"{sentence}\n\n{asked}"},
                },
            }
        )
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_ZWR6EZ.py; every judgement is in its docstring. {COMMON_NOTE}

HPV: one screen in three versions, differing in its first sentence: HPV "is a common
sexually transmitted disease in women", "can cause cervical cancer in women", or "is a
common sexually transmitted disease that can cause cervical cancer in women" (the combined
version, which the paper leaves out). That sentence is the condition, word-for-word (curly
quotes straightened); the question that followed it is task 0 (1 Strongly disapprove .. 5
Strongly approve). Task 1 is the next page's question about boys, asked of everyone; its
"as well" refers to the girls' question, so its condition adds the ADDED words `You were
asked:` and quotation marks around that question. The paper's Table 1 (3.96 against 4.43,
N = 466), its girls-against-boys means (4.24 and 4.08) and the boys' question being lower
where sexual transmission is mentioned are reproduced from the built rows. The paper prints
the lifestyle arm's n as 255; the deposit has 225, as its Table 1 N needs.
Not built: Q7 for the 14 people with no HPV answer (two answered it; their version is
unknown).

{PERSONA_NOTE}"""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": "hpv",
        "title": TITLES["hpv"],
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["hpv_arm"],
            "factors": ["hpv_described_as"],
            "routing_check": True,
            "arms": arms,
        },
        "outcomes": [
            {"task_num": 0, "question": HPV_Q, "scale": scale(APPROVE_UP)},
            {"var": BOYS, "task_num": 1, "question": boys, "scale": scale(APPROVE_UP)},
        ],
        "response_recode": {k: k for k in range(1, 6)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
    }


def recipe(experiment: str) -> dict[str, Any]:
    check_flow()
    return {"prep": recipe_prep, "diabetes": recipe_diabetes, "hpv": recipe_hpv}[experiment]()


def render(experiment: str) -> str:
    return yaml.safe_dump(recipe(experiment), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    status = 0
    for experiment in EXPERIMENTS:
        text_ = render(experiment)
        path = recipe_path(experiment)
        if args.check:
            same = path.exists() and path.read_text() == text_
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(text_)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
