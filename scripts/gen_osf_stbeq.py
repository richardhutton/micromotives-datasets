#!/usr/bin/env python3
"""Write recipes/osf_stbeq_*.yaml: how people in the UK judge, and would share, green messages.

    uv run python scripts/gen_osf_stbeq.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_stbeq.py           # write the three recipes
    uv run python scripts/gen_osf_stbeq.py --check   # exit 1 if any recipe differs

Liu S, Altay S & Mercier H, "Being green or being nice? People are more likely to share nicer
but potentially less impactful green messages", Climatic Change (2022),
doi:10.1007/s10584-022-03429-5; preprint PsyArXiv jmhwq. Data, instruments and code: OSF stbeq.
Three experiments, each run with a UK and a US sample (1,197 people in all). ONLY THE UK RUNS ARE
BUILT, one recipe per experiment:
  osf_stbeq_e1_bleak       E1 UK: a neutral or a bleak statement; judge the person sharing it
  osf_stbeq_e2_accusatory  E2 UK: three statements, control or accusatorial; judge the sharer
  osf_stbeq_e3_share       E3 UK: the same statements; how likely would you share each

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_stbeq/, gitignored; OSF API, plain User-Agent, 16 Dec 2026)
  E1_UK.qsf                 the FIELDED Qualtrics survey for E1 UK ("Climate breakdown").
  E1_UK_April+30,+2021_09.54.tsv  its raw Qualtrics export (UTF-16, three header rows: names,
        question text, import ids), 200 respondents. It carries IP address and location columns;
        nothing but the columns named below is ever read out of it.
  Data_E1_UK.xlsx           the authors' analysis file (Strict OOXML), 199 respondents: the
        export less the one the paper removes for the attention check. Read only by the test.
  E1_UK.R                   the authors' E1 code (the answer key's formulas).
  E2+E3_UK.qsf              the FIELDED Qualtrics survey for E2 and E3 UK, one survey: its
        outer randomiser sends each person to E2 or E3 (see THE DESIGN). The brief expected no UK
        .qsf here; there is one, in OSF's "Experiment 3" folder, beside E2+E3_UK.docx and .R.
  E2+E3_UK_February+22,+2021_17.01.tsv  the authors' cleaned export (UTF-16, ONE header row of
        names, a `Participants` number 1-400, the display-order columns kept). Equal cell for cell
        to Data_E2+E3_UK.xlsx but for one age (see PERSONA).
  E2+E3_UK.R                the authors' E2/E3 code (the answer key's formulas).
  E1_UK.docx, E2+E3_UK.docx prints of the two surveys; every statement is asserted in them.
  Pre-reg_E1_UK.pdf, Pre-reg_E2+E3_UK.pdf  pre-registrations (E2/E3: 19 Feb 2021).
  E1_US.qsf, E2_US.qsf, E3_US.qsf (+ .docx)  the US instruments, for comparison only.
  us_compare/  the E2 US export, fetched only to settle the paper's swapped E2 sample lines.
  preprint_jmhwq.pdf        the accepted manuscript (CC BY 4.0), with the published results.

LICENCE. The OSF node stbeq states no licence (node_license null, read 16 Dec 2026). The
preprint is CC BY 4.0. Recorded, not blocking, per the brief.

WORDING. The .qsf is the authority (CONVENTIONS, "Source authority"). Every text below is read
from it and asserted in check_instrument; the export's own question-text row (E1) and both .docx
prints agree. The UK E2+E3 survey is the UK's own: "United Kingdom" and "The U.K. government"
where the US file has "United States" and "The U.S. federal government", and its discussion item
reads "in a discussion" where E3 US reads "with someone". E1's UK and US statements are identical.

THE DESIGN (the .qsf survey flows; asserted)
E1 UK. Consent; a block randomiser (SubSet 1, even presentation) shows ONE of two blocks,
Climate_Change or Climate_Breakdown; then environmental attitudes (EA_A1-5), the attention check
(Q7) and demographics (Q3 gender, Q4 age, Q5 education). Each block is one page: the statement,
then four ratings of the person who shared it. The export records the block in FL_339_DO
(101 Climate_Change, 99 Climate_Breakdown); each person answered their own block's four items
and none of the other's (asserted).
E2+E3 UK. Consent; one sentence, "We will show you several statements, and ask questions about
the statements."; then an outer randomiser (FL_339, SubSet 1, even) picks ONE of four inner
randomisers, each of which shows ALL THREE of its blocks (SubSet 3) in a random order:
  FL_419  accusatorial statements, judge the sharer   (E2)  100 people
  FL_426  control statements, judge the sharer        (E2)  100 people
  FL_466  accusatorial statements, likelihood of sharing (E3)  100 people
  FL_471  control statements, likelihood of sharing   (E3)  100 people
Then environmental attitudes, attention check, demographics, as E1. The export records the inner
randomiser in FL_339_DO and each person's block order in its FL_*_DO; each person answered all
fifteen (E2) or six (E3) of their own items and none of anyone else's (asserted).

WHAT EACH ROW SAYS (the condition)
  E1 and E2: "Imagine that someone has shared the following statement with you:" then the
  statement in quotation marks, as on screen (shared_context + arm). E3: "Consider the following
  statement:" then the statement. Word-for-word; typography normalised (curly quotes, the
  &nbsp; after the colon). The source closes three statements with a straight quote after a curly
  opening one; both become ASCII quotes, so nothing distinguishes them.
  DROPPED: E2+E3's "We will show you several statements, and ask questions about the
  statements." (survey mechanics, and it describes the sequence: CONVENTIONS, "Sequence
  signposting"). No words of ours anywhere in any condition.
WITHIN-PERSON ORDER (E2, E3). Each person saw their three statements one per page in a random,
recorded order. Each row carries ITS OWN page only: every page opens afresh ("Imagine that
someone has shared ..." / "Consider the following statement:") and asks about "this individual"
or "this statement", so a page states nothing about the others. This is the b87sm treatment of
within-person vignettes, not the global_goals narration (there the ORDER was the manipulation;
here it is counterbalancing). The checker read the repeated-measures rule as applying by its
letter; decided 16 Dec 2026 to keep one page per row on the evidence that position does not
move the answers: E2 negativity by screen position 3.75/3.74/3.74 (accusatorial) and
3.20/3.15/3.23 (control); E3 sharing 2.64/2.68/2.76 and 3.07/3.08/3.18. The paper says the three statements were "described as coming
from the same source"; the .qsf says no such thing on any page, so the rows do not either.

ARMS
  E1: source_var `arm` = 0 Climate_Change (the paper's control statement), 1 Climate_Breakdown
      (the bleak statement). Factor `statement`: control / bleak.
  E2, E3: six arms, statement topic x version; arm code = 2 x topic + version:
      0/1 richest 1% (control/accusatorial), 2/3 agriculture, 4/5 the U.K. government.
      Each person has three condition columns, cond_rich, cond_agri, cond_gov, and each outcome
      names its own (Outcome.condition_var), so a person's three statements are three conditions.
      Factors `topic` (rich, agriculture, government) and `version` (control, accusatorial).

OUTCOMES (one page per statement, items in the page's order; task_num topic-major)
  E1 (4): judgmental, likeable, friendly, committed to pro-environmental causes.
  E2 (5 per statement, 15): judgmental, likeable, friendly, critical of you, committed.
      The first item on the page reads "Would you think that:" above "This individual is
      judgmental"; the others read "This individual is likeable" and so on, under it on the
      same page. Every outcome carries the stem: "Would you think that:\\nThis individual is
      likeable". The stem is the instrument's own, printed once on the page that holds every
      item (the 1V3H2N grid-stem treatment); no word is ours.
      Scales 1-6, as displayed: "Not at all", "Slightly <x>", "Somewhat <x>", "Quite <x>",
      "Very <x>", "Extremely <x>"; endpoints "Not at all" and "Extremely <x>" (the item's own
      adjective, e.g. "Extremely critical").
  E3 (2 per statement, 6): "How likely would you be to share this statement in a discussion?"
      and "... on social media like Facebook or Twitter?", 1 "Very unlikely" .. 6 "Very likely".
  CODES. The exports hold the .qsf's RecodeValues. For judgmental, critical, committed and
  both sharing items these equal the display position (asserted). For LIKEABLE and FRIENDLY the
  .qsf recodes in reverse, "Not at all" = 6 .. "Extremely" = 1, so the authors' Negativity can
  add them straight; --prep writes 7 - stored, the display position, so every built answer reads
  1 = "Not at all". (Written in order in the coded file, as 1V3H2N does, because QC rule 7
  reads a recipe recode as a quantity.) The answer key recomputes the authors' Negativity from
  the built rows by reversing these back, and it reproduces the paper to two decimals.
  Every item was answered by every person shown it (forced response; asserted). No missing codes.
NOT BUILT. EA_A1-5 (environmental attitudes): asked after the statements, in the outcomes'
domain, so neither persona nor outcome (their condition would be the ratings just given).
Q7: the attention check (CONVENTIONS, "Attention and recall checks are not outcomes").

WHO IS BUILT. Everyone in the export who answered, attention check passed or not (the 3krjz
precedent: a real person's real answers). E1: 200; the paper removes one, whose attention answer
was not the phrase asked for, and the answer key applies that exclusion (identified as the one
export row absent from the authors' .xlsx). E2: 200, E3: 200, nobody excluded: the authors' R
analyses all 400 and the published UK means are those of all 400.
THE PAPER'S E2 SAMPLE LINES ARE SWAPPED. It reports E2 UK as "removed one participant who failed
the attention check, leaving 199 (105 women, MAge = 32.18, SD = 12.10)" and E2 US as "No US
participants failed ... (140 women, MAge = 36.72, SD = 12.33)". The UK file's E2 half has 140
women, mean age 36.72 (12.33), and no failure; the E2 US export (us_compare/) has 105 women, one
attention answer "No", and mean age 32.18 (12.10) without that person. The UK file's E2 means
reproduce the paper's E2 UK RESULTS exactly, and no UK respondent's answers recur in the US file.
So the data are the UK's; only the paper's two participant paragraphs are exchanged.

PERSONA (demographics, asked at the end; none names the statements' content)
  gender <- Q3 (Male, Female, Other).
  age    <- Q4, as typed. One E2+E3 respondent (Participants 11, E3) typed 278; the authors'
         .xlsx has 27. Not adopted: a guess at what was meant is not what the person said, so
         that age is blank. (With 27 the E3 sample's mean age is the paper's 35.36.)
  education_level <- Q5, the instrument's labels word-for-word. The UK surveys fielded the US
         ladder ("High School / GED", "2-year College Degree", "Professional Degree (JD, MD)",
         ...), which no crosswalk scheme holds, so it is kept under its own name (the osf_yu4cg
         treatment). These are the answers UK respondents gave to the options they were shown.
  E1's ResponseId is the participant id; E2/E3's `Participants` number (unique 1-400 across
  the two, which share one survey).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is FL_339_DO (and the cond_* columns
derived from it); the persona is Q3-Q5; there are no non-answer labels; the conditions carry no
questionnaire directives.

ANSWER KEY (tests/test_gen_osf_stbeq.py, from the BUILT rows): the paper's UK means and SDs of
Negativity and commitment (E1, E2) and of Sharing (E3) by version, E1's t(197) for both, and the
E1/E3 sample descriptions; each person's arm against the export's FL_339_DO, read independently.
"""

from __future__ import annotations

import argparse
import csv
import html
import io
import json
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_stbeq"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF_E1 = RAW / "E1_UK.qsf"
QSF_E23 = RAW / "E2+E3_UK.qsf"
EXPORT_E1 = RAW / "E1_UK_April+30,+2021_09.54.tsv"
EXPORT_E23 = RAW / "E2+E3_UK_February+22,+2021_17.01.tsv"
DOCX_E1 = RAW / "E1_UK.docx"
DOCX_E23 = RAW / "E2+E3_UK.docx"

EXPERIMENTS = ("e1_bleak", "e2_accusatory", "e3_share")


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{exp}.yaml"


def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


# --- the words (the .qsf, word for word after typography; asserted in check_instrument) ------
LEAD_JUDGE = "Imagine that someone has shared the following statement with you:"
LEAD_SHARE = "Consider the following statement:"
INTRO_E23_DROPPED = "We will show you several statements, and ask questions about the statements."

E1_STATEMENTS = {  # arm code -> (block, factor level, statement)
    0: (
        "Climate_Change",
        "control",
        "Climate change is a pattern of change affecting global or regional climate. It is "
        "measured by average temperature and rainfall, and the frequency of extreme weather "
        "events. Scientists believe climate change may be caused by both natural processes and "
        "by humans.",
    ),
    1: (
        "Climate_Breakdown",
        "bleak",
        "Climate breakdown is a pattern of abrupt changes affecting global or regional climate. "
        "It results in vast swings in temperature and in rainfall, as well as more hurricanes, "
        "tornados or droughts. Scientists have shown that humans are responsible for climate "
        "breakdown.",
    ),
}
E1_PREFIX = {0: "CC", 1: "CB"}  # the export's column prefix per arm

TOPICS = ("rich", "agriculture", "government")
TOPIC_BLOCK = {"rich": "Rich", "agriculture": "Agriculture", "government": "Government"}
TOPIC_COL = {"rich": "Rich", "agriculture": "Agri", "government": "Gov"}  # the export's prefix
VERSIONS = ("control", "accusatorial")
VERSION_BLOCK = {"control": "NoJudg", "accusatorial": "Judg"}
VERSION_COL = {"control": "NJudg", "accusatorial": "Judg"}
STATEMENTS: dict[tuple[str, str], str] = {
    ("rich", "control"): "The richest 1% in the world is responsible for most of the greenhouse "
    "gas emissions.",
    ("rich", "accusatorial"): "The richest 1% in the world is responsible for most of the "
    "greenhouse gas emissions, because most citizens in countries like the United Kingdom "
    "consume too much energy.",
    ("agriculture", "control"): "Agriculture, forestry and other land use are accountable for "
    "24% of the world's greenhouse gas emissions.",
    ("agriculture", "accusatorial"): "Agriculture, forestry and other land use are accountable "
    "for 24% of the world's greenhouse gas emissions, in large part because of those who eat "
    "meat.",
    ("government", "control"): "The U.K. government doesn't do enough to reduce emissions of "
    "greenhouse gases and to tackle climate change.",
    ("government", "accusatorial"): "The U.K. government doesn't do enough to reduce emissions "
    "of greenhouse gases and to tackle climate change, but this is largely because most "
    "citizens do not mobilize enough for this cause.",
}
# Inner randomiser -> (experiment, version); its three blocks are "<Topic>_<Version>_<Kind>".
RANDOMISERS = {
    "FL_419": ("e2_accusatory", "accusatorial"),
    "FL_426": ("e2_accusatory", "control"),
    "FL_466": ("e3_share", "accusatorial"),
    "FL_471": ("e3_share", "control"),
}
BLOCK_KIND = {"e2_accusatory": "Perception", "e3_share": "Share"}
COL_KIND = {"e2_accusatory": "Perc", "e3_share": "Shr"}


def arm_code(topic: str, version: str) -> int:
    return 2 * TOPICS.index(topic) + VERSIONS.index(version)


STEM = "Would you think that:"
# Perception items: key -> (export suffix E1, export suffix E2, item text, max label, reversed)
PERCEPTION: dict[str, tuple[str | None, str, str, str, bool]] = {
    "judgmental": ("Judg", "Jdgm", "This individual is judgmental", "Extremely judgmental", False),
    "likeable": ("Lkbl", "Lkbl", "This individual is likeable", "Extremely likeable", True),
    "friendly": ("Frdl", "Frnd", "This individual is friendly", "Extremely friendly", True),
    "critical": (None, "Crtc", "This individual is critical of you", "Extremely critical", False),
    "committed": (
        "ProE",
        "ProE",
        "This individual is committed to pro-environmental causes",
        "Extremely committed",
        False,
    ),
}
E1_ITEMS = ["judgmental", "likeable", "friendly", "committed"]
E2_ITEMS = ["judgmental", "likeable", "friendly", "critical", "committed"]
PERCEPTION_DISPLAY = ["Not at all", "Slightly", "Somewhat", "Quite", "Very", "Extremely"]
SHARE: dict[str, tuple[str, str]] = {  # key -> (export suffix, question)
    "discussion": ("NSM", "How likely would you be to share this statement in a discussion?"),
    "social_media": (
        "SM",
        "How likely would you be to share this statement on social media like Facebook or Twitter?",
    ),
}
SHARE_DISPLAY = [
    "Very unlikely",
    "Moderately unlikely",
    "Slightly unlikely",
    "Slightly likely",
    "Moderately likely",
    "Very likely",
]
GENDER = {1: "Male", 2: "Female", 3: "Other"}
EDUCATION = {
    1: "Less than High School",
    2: "High School / GED",
    3: "Some College",
    4: "2-year College Degree",
    5: "3- or 4-year College Degree",
    6: "Master's Degree",
    7: "Doctoral Degree",
    8: "Professional Degree (JD, MD)",
}
PERSONA_FIELDS = ["gender", "age", "education_level"]
MAX_AGE = 110  # an age above this is not an age (one person typed 278)

N_E1 = 200
N_E1_ARMS = {"Climate_Change": 101, "Climate_Breakdown": 99}
N_PER_RANDOMISER = 100


# --- reading the instrument ---------------------------------------------------------------
def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def plain(s: str) -> str:
    s = re.sub(r"<(?:br|/?div|/?p)\b[^>]*>", " ", s)  # block breaks: a space
    s = re.sub(r"<[^>]+>", "", s)  # inline tags (span, strong): nothing
    return norm(html.unescape(s))


@cache
def qsf(path: Path) -> dict[str, Any]:
    out: dict[str, Any] = json.loads(path.read_text())
    return out


def blocks(path: Path) -> dict[str, dict[str, Any]]:
    """Block description -> block, for the blocks the survey flow uses."""
    out = {}
    for e in qsf(path)["SurveyElements"]:
        if e["Element"] == "BL":
            payload = e["Payload"]
            for b in payload.values() if isinstance(payload, dict) else payload:
                out[b["ID"]] = b
    return out


def questions(path: Path) -> dict[str, dict[str, Any]]:
    """QuestionID -> payload."""
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf(path)["SurveyElements"]
        if e["Element"] == "SQ"
    }


def flow(path: Path) -> list[dict[str, Any]]:
    fl = next(e for e in qsf(path)["SurveyElements"] if e["Element"] == "FL")
    out: list[dict[str, Any]] = fl["Payload"]["Flow"]
    return out


def block_items(path: Path, block_id: str) -> list[dict[str, Any]]:
    """The block's elements, in order; a page break would show as a non-question element."""
    q = questions(path)
    out = []
    for el in blocks(path)[block_id]["BlockElements"]:
        assert el["Type"] == "Question", f"{block_id}: {el['Type']} (a page break?)"
        out.append(q[el["QuestionID"]])
    return out


def desc(path: Path, block_id: str) -> str:
    return str(blocks(path)[block_id]["Description"])


def check_choices(p: dict[str, Any], display: list[str], reverse: bool) -> None:
    """Display order and RecodeValues: position k (1-based) is stored as k, or 7-k if reversed."""
    shown = [plain(p["Choices"][str(c)]["Display"]) for c in p["ChoiceOrder"]]
    assert shown == display, (p["DataExportTag"], shown)
    stored = [int(p["RecodeValues"][str(c)]) for c in p["ChoiceOrder"]]
    want = [7 - k if reverse else k for k in range(1, 7)]
    assert stored == want, (p["DataExportTag"], stored)


def perception_display(key: str) -> list[str]:
    adjective = PERCEPTION[key][3].split(" ", 1)[1]
    return ["Not at all"] + [f"{w} {adjective}" for w in PERCEPTION_DISPLAY[1:]]


def check_perception_page(items: list[dict[str, Any]], lead: str, keys: list[str]) -> None:
    for p, key in zip(items[1:], keys, strict=True):
        _, _, text, _, reverse = PERCEPTION[key]
        want = f"{STEM} {text}" if key == keys[0] else text
        assert plain(p["QuestionText"]) == want, (p["DataExportTag"], plain(p["QuestionText"]))
        check_choices(p, perception_display(key), reverse)


def check_instrument() -> None:
    """Every word the rows carry, and every design fact the docstring states, from the .qsf."""
    # --- E1 ---
    f = flow(QSF_E1)
    assert [x["Type"] for x in f] == ["Block", "BlockRandomizer", "Block", "Block", "Block"]
    assert [desc(QSF_E1, f[i]["ID"]) for i in (0, 2, 3, 4)] == [
        "Consent form",
        "Environmental attitudes",
        "Attention check",
        "Demographics",
    ]
    rnd = f[1]
    assert rnd["SubSet"] == "1" and rnd["EvenPresentation"] is True
    assert [desc(QSF_E1, b["ID"]) for b in rnd["Flow"]] == [
        E1_STATEMENTS[a][0] for a in sorted(E1_STATEMENTS)
    ]
    for b in rnd["Flow"]:
        items = block_items(QSF_E1, b["ID"])
        arm = next(a for a, v in E1_STATEMENTS.items() if v[0] == desc(QSF_E1, b["ID"]))
        assert items[0]["QuestionType"] == "DB"
        assert plain(items[0]["QuestionText"]) == f'{LEAD_JUDGE} "{E1_STATEMENTS[arm][2]}"'
        check_perception_page(items, LEAD_JUDGE, E1_ITEMS)
        prefix = E1_PREFIX[arm]
        assert [p["DataExportTag"] for p in items[1:]] == [
            f"{prefix}_{PERCEPTION[k][0]}" for k in E1_ITEMS
        ]
    check_demographics(QSF_E1)
    # --- E2 + E3 ---
    f = flow(QSF_E23)
    assert [x["Type"] for x in f] == [
        "Block",
        "Standard",  # Qualtrics' name for an ordinary block placed in the flow
        "BlockRandomizer",
        "Block",
        "Block",
        "Block",
    ]
    assert [desc(QSF_E23, f[i]["ID"]) for i in (0, 1, 3, 4, 5)] == [
        "Consent form",
        "Explications_of_study",
        "Environmental attitudes",
        "Attention check",
        "Demographics",
    ]
    (intro,) = block_items(QSF_E23, f[1]["ID"])
    assert plain(intro["QuestionText"]) == INTRO_E23_DROPPED
    outer = f[2]
    assert outer["FlowID"] == "FL_339" and outer["SubSet"] == "1" and outer["EvenPresentation"]
    assert [x["FlowID"] for x in outer["Flow"]] == list(RANDOMISERS)
    for inner in outer["Flow"]:
        exp, version = RANDOMISERS[inner["FlowID"]]
        assert inner["Type"] == "BlockRandomizer" and inner["SubSet"] == 3
        assert inner["EvenPresentation"] is True and len(inner["Flow"]) == 3
        names = {desc(QSF_E23, b["ID"]): b["ID"] for b in inner["Flow"]}
        assert set(names) == {block_name(exp, t, version) for t in TOPICS}, names
        for topic in TOPICS:
            items = block_items(QSF_E23, names[block_name(exp, topic, version)])
            stmt = STATEMENTS[(topic, version)]
            lead = LEAD_JUDGE if exp == "e2_accusatory" else LEAD_SHARE
            assert items[0]["QuestionType"] == "DB"
            assert plain(items[0]["QuestionText"]) == f'{lead} "{stmt}"', (exp, topic, version)
            if exp == "e2_accusatory":
                check_perception_page(items, lead, E2_ITEMS)
            else:
                assert len(items) == 1 + len(SHARE)
                for p, (_, question) in zip(items[1:], SHARE.values(), strict=True):
                    assert plain(p["QuestionText"]) == question, p["DataExportTag"]
                    check_choices(p, SHARE_DISPLAY, reverse=False)
    check_demographics(QSF_E23)
    # The printed surveys carry every statement (typography aside).
    for path, stmts in [
        (DOCX_E1, [v[2] for v in E1_STATEMENTS.values()]),
        (DOCX_E23, list(STATEMENTS.values())),
    ]:
        text = docx_text(path)
        for s in stmts:
            assert s in text, (path.name, s[:50])


def block_name(exp: str, topic: str, version: str) -> str:
    return f"{TOPIC_BLOCK[topic]}_{VERSION_BLOCK[version]}_{BLOCK_KIND[exp]}"


def check_demographics(path: Path) -> None:
    by_tag = {p["DataExportTag"]: p for p in questions(path).values()}
    assert plain(by_tag["Q3"]["QuestionText"]) == "What is your gender?"
    assert {int(k): plain(v["Display"]) for k, v in by_tag["Q3"]["Choices"].items()} == GENDER
    assert plain(by_tag["Q4"]["QuestionText"]) == "What is your age?"
    assert (
        plain(by_tag["Q5"]["QuestionText"])
        == "What is the highest level of education you have completed?"
    )
    assert {int(k): plain(v["Display"]) for k, v in by_tag["Q5"]["Choices"].items()} == EDUCATION


def docx_text(path: Path) -> str:
    xml = zipfile.ZipFile(path).read("word/document.xml").decode()
    xml = re.sub(r"</w:p>", " ", xml)
    return norm(html.unescape(re.sub(r"<[^>]+>", "", xml)))


# --- reading the exports ------------------------------------------------------------------
def read_utf16_tsv(path: Path) -> list[list[str]]:
    return list(csv.reader(io.StringIO(path.read_bytes().decode("utf-16")), delimiter="\t"))


E1_COLUMNS = [
    "ResponseId",
    "Status",
    "Finished",
    "Q1",
    *[f"{E1_PREFIX[a]}_{PERCEPTION[k][0]}" for a in E1_PREFIX for k in E1_ITEMS],
    "Q3",
    "Q4",
    "Q5",
    "FL_339_DO",
]


@cache
def export_e1() -> pd.DataFrame:
    """The E1 export's needed columns only (it also holds IP and location: never read)."""
    rows = read_utf16_tsv(EXPORT_E1)
    names, text, ids = rows[0], rows[1], rows[2]
    # The question-text and import-id rows tie each item column to the .qsf.
    q = questions(QSF_E1)
    by_tag = {p["DataExportTag"]: p for p in q.values()}
    for col in E1_COLUMNS[4:-4]:
        i = names.index(col)
        assert json.loads(ids[i])["ImportId"] == by_tag[col]["QuestionID"], col
        assert norm(text[i]) == plain(by_tag[col]["QuestionText"]), col
    idx = [names.index(c) for c in E1_COLUMNS]
    return pd.DataFrame([[r[i] for i in idx] for r in rows[3:]], columns=E1_COLUMNS)


def e23_item_columns(exp: str, topic: str, version: str) -> list[str]:
    keys = (
        [PERCEPTION[k][1] for k in E2_ITEMS]
        if exp == "e2_accusatory"
        else [s for s, _ in SHARE.values()]
    )
    return [f"{TOPIC_COL[topic]}_{VERSION_COL[version]}_{COL_KIND[exp]}_{k}" for k in keys]


@cache
def export_e23() -> pd.DataFrame:
    rows = read_utf16_tsv(EXPORT_E23)
    return pd.DataFrame(rows[1:], columns=rows[0])


def as_int(s: pd.Series) -> pd.Series:
    return s.map(lambda v: int(v) if str(v).strip() != "" else None)


def persona(df: pd.DataFrame) -> pd.DataFrame:
    age = as_int(df["Q4"])
    return pd.DataFrame(
        {
            "gender": as_int(df["Q3"]).map(GENDER),
            "age": age.map(lambda a: a if a is not None and a <= MAX_AGE else None).astype("Int64"),
            "education_level": as_int(df["Q5"]).map(EDUCATION),
        }
    )


def item_value(stored: int, reverse: bool) -> int:
    """The display position (1 = first option shown) of a stored RecodeValue."""
    assert 1 <= stored <= 6, stored
    return 7 - stored if reverse else stored


def prep_e1() -> pd.DataFrame:
    df = export_e1()
    assert len(df) == N_E1 and df["ResponseId"].is_unique
    assert (df["Status"] == "0").all() and (df["Finished"] == "1").all() and (df["Q1"] == "1").all()
    assert df["FL_339_DO"].value_counts().to_dict() == N_E1_ARMS
    out = pd.DataFrame({"ResponseId": df["ResponseId"]})
    arm = df["FL_339_DO"].map({v[0]: a for a, v in E1_STATEMENTS.items()})
    out["arm"] = arm
    for key in E1_ITEMS:
        suffix, _, _, _, reverse = PERCEPTION[key]
        vals = []
        for a, rec in zip(arm, df.to_dict("records"), strict=True):
            own, other = rec[f"{E1_PREFIX[a]}_{suffix}"], rec[f"{E1_PREFIX[1 - a]}_{suffix}"]
            assert own != "" and other == "", (key, a)  # own block answered, the other not
            vals.append(item_value(int(own), reverse))
        out[key] = vals
    assert set(as_int(df["Q3"])) <= set(GENDER) and set(as_int(df["Q5"])) <= set(EDUCATION)
    out = pd.concat([out, persona(df)], axis=1)
    assert out["age"].notna().all()
    return out


def prep_e23(exp: str) -> pd.DataFrame:
    df = export_e23()
    assert len(df) == 400 and (df["Participants"] == [str(i) for i in range(1, 401)]).all()
    assert df["FL_339_DO"].value_counts().to_dict() == dict.fromkeys(RANDOMISERS, N_PER_RANDOMISER)
    all_items = {
        c for e in BLOCK_KIND for t in TOPICS for v in VERSIONS for c in e23_item_columns(e, t, v)
    }
    rows = []
    for rec in df.to_dict("records"):
        fl = rec["FL_339_DO"]
        rexp, version = RANDOMISERS[fl]
        # The person's block order is recorded and names exactly this randomiser's blocks.
        order = rec[f"{fl}_DO"].split("|")
        assert sorted(order) == sorted(block_name(rexp, t, version) for t in TOPICS), order
        own = {c for t in TOPICS for c in e23_item_columns(rexp, t, version)}
        assert all(rec[c] != "" for c in own) and all(rec[c] == "" for c in all_items - own)
        if rexp != exp:
            continue
        row: dict[str, Any] = {"Participants": int(rec["Participants"])}
        for topic in TOPICS:
            row[f"cond_{topic}"] = arm_code(topic, version)
            cols = e23_item_columns(exp, topic, version)
            if exp == "e2_accusatory":
                for key, col in zip(E2_ITEMS, cols, strict=True):
                    row[f"{topic}_{key}"] = item_value(int(rec[col]), PERCEPTION[key][4])
            else:
                for key, col in zip(SHARE, cols, strict=True):
                    row[f"{topic}_{key}"] = item_value(int(rec[col]), reverse=False)
        rows.append(row)
    out = pd.DataFrame(rows)
    mine = df[df["FL_339_DO"].map(lambda f: RANDOMISERS[f][0] == exp)].reset_index(drop=True)
    assert len(out) == 2 * N_PER_RANDOMISER
    assert set(as_int(mine["Q3"])) <= set(GENDER) and set(as_int(mine["Q5"])) <= set(EDUCATION)
    return pd.concat([out, persona(mine)], axis=1)


def prep() -> dict[str, pd.DataFrame]:
    check_instrument()
    return {"e1_bleak": prep_e1(), **{e: prep_e23(e) for e in EXPERIMENTS[1:]}}


# --- the recipes ----------------------------------------------------------------------------
def quoted(s: str) -> str:
    return f'"{s}"'


def perception_outcome(key: str, task: int, condition_var: str | None) -> dict[str, Any]:
    _, _, text, max_label, _ = PERCEPTION[key]
    out: dict[str, Any] = {
        "task_num": task,
        "question": f"{STEM}\n{text}",
        "scale": {"min": 1, "max": 6, "min_label": "Not at all", "max_label": max_label},
    }
    if condition_var:
        out["condition_var"] = condition_var
    return out


def outcomes(exp: str) -> list[dict[str, Any]]:
    if exp == "e1_bleak":
        return [{"var": k, **perception_outcome(k, i, None)} for i, k in enumerate(E1_ITEMS)]
    out: list[dict[str, Any]] = []
    for topic in TOPICS:
        if exp == "e2_accusatory":
            for key in E2_ITEMS:
                o = perception_outcome(key, len(out), f"cond_{topic}")
                out.append({"var": f"{topic}_{key}", **o})
        else:
            for key, (_, question) in SHARE.items():
                out.append(
                    {
                        "var": f"{topic}_{key}",
                        "task_num": len(out),
                        "question": question,
                        "scale": {
                            "min": 1,
                            "max": 6,
                            "min_label": "Very unlikely",
                            "max_label": "Very likely",
                        },
                        "condition_var": f"cond_{topic}",
                    }
                )
    return out


def arms(exp: str) -> list[dict[str, Any]]:
    if exp == "e1_bleak":
        return [
            {"raw": a, "condition_num": a, "factors": {"statement": lvl}, "text": quoted(s)}
            for a, (_, lvl, s) in sorted(E1_STATEMENTS.items())
        ]
    return [
        {
            "raw": arm_code(t, v),
            "condition_num": arm_code(t, v),
            "factors": {"topic": t, "version": v},
            "text": quoted(STATEMENTS[(t, v)]),
        }
        for t in TOPICS
        for v in VERSIONS
    ]


PAPER = (
    'Liu S, Altay S & Mercier H, "Being green or being nice? People are more likely to share '
    'nicer but potentially less impactful green messages", Climatic Change (2022), '
    "doi:10.1007/s10584-022-03429-5; preprint PsyArXiv jmhwq. Data, instruments and code: OSF "
    "stbeq."
)
LICENCE = (
    "OSF node stbeq states no licence (node_license empty; OSF API, read 16 Dec 2026). The "
    "preprint (PsyArXiv jmhwq) is CC BY 4.0."
    " Built on rich's approval (16 Dec 2026), as for 0EIQXL and osf_yu4cg."
)
TITLES = {
    "e1_bleak": "Climate change or climate breakdown: how people judge someone who shares a "
    "neutral or a bleak description of climate change (judgmental, likeable, friendly, committed "
    "to the environment; UK adults, Prolific, April 2021)",
    "e2_accusatory": "Blaming the audience: how people judge someone who shares a statement on "
    "emissions (the richest 1%, farming and land use, the UK government) with or without "
    "blaming ordinary citizens (UK adults, Prolific, February 2021)",
    "e3_share": "Blaming the audience: how likely people are to share a statement on emissions "
    "(the richest 1%, farming and land use, the UK government) with or without blaming ordinary "
    "citizens, in a discussion or on social media (UK adults, Prolific, February 2021)",
}
NOTES = {
    "e1_bleak": """\
UK adults on Prolific, 29 April 2021, 200 people (Experiment 1, UK). Each saw one statement
about climate change, the paper's control ("Climate change is a pattern of change ...") or its
bleak version ("Climate breakdown is a pattern of abrupt changes ..."), as shared by someone,
and rated that person on four 6-point items: judgmental, likeable, friendly, committed to
pro-environmental causes.

WORDING. The fielded .qsf (E1_UK.qsf), word-for-word after typography; the export's question
row and the .docx print agree. No words of ours in the condition. Each outcome carries the page's
stem "Would you think that:", printed once above the four items on the same page.

CODES. 1-6 in the order shown ("Not at all" .. "Extremely <x>"). The export stores likeable and
friendly reversed (the .qsf's RecodeValues, so the authors can add them into Negativity); the
coded file writes them in display order. Everyone answered every item shown.

SAMPLE. All 200 are built. The paper removes one whose attention answer was not the phrase
asked for; the answer key applies that exclusion and reproduces the paper's UK means.""",
    "e2_accusatory": """\
UK adults on Prolific, February 2021 (pre-registered 19 Feb, exported 22 Feb), the 200 of 400
whom the survey's outer randomiser sent to Experiment 2 (the other 200 are E3, its own recipe).
Each was shown three statements on emissions, all control or all accusatorial (the latter adds
who is to blame: UK citizens' energy use, meat eaters, citizens who do not mobilise), one per
page in a random order, each as shared by someone, and rated that person on five 6-point items:
judgmental, likeable, friendly, critical of you, committed to pro-environmental causes.

WORDING. The fielded .qsf (E2+E3_UK.qsf), the UK's own survey ("United Kingdom", "The U.K.
government"), word-for-word after typography; the .docx print agrees. DROPPED: the opening
"We will show you several statements, and ask questions about the statements." (mechanics).
No words of ours in the condition. Each outcome carries the page's stem "Would you think that:".

WITHIN-PERSON. A person's three statements are three conditions (one condition column per
statement, named by each outcome). Each row carries its own page only: each page stands alone
("Imagine that someone has shared ..."). The order is recorded in the export but not in the
rows.

CODES. 1-6 in the order shown; likeable and friendly are stored reversed in the export and
written in display order in the coded file. Everyone answered every item shown. Nobody
excluded: the authors analyse all 200, and the paper's UK and US participant lines for E2 are
swapped (see the generator's docstring).""",
    "e3_share": """\
UK adults on Prolific, February 2021 (pre-registered 19 Feb, exported 22 Feb), the 200 of 400
whom the survey's outer randomiser sent to Experiment 3 (the other 200 are E2, its own recipe).
Each was shown three statements on emissions, all control or all accusatorial, one per page in
a random order, and asked of each how likely they would be to share it in a discussion and on
social media like Facebook or Twitter (6-point, "Very unlikely" .. "Very likely").

WORDING. The fielded .qsf (E2+E3_UK.qsf), word-for-word after typography; the .docx print
agrees. The UK discussion item reads "in a discussion" (the US survey's "with someone" was not
fielded here). DROPPED: the opening "We will show you several statements, and ask questions
about the statements." (mechanics). No words of ours in the condition.

WITHIN-PERSON. A person's three statements are three conditions; each row carries its own page
only. The order is recorded in the export but not in the rows.

SAMPLE. All 200 built; none failed the attention check by the authors' reading, and their
analysis uses all 200. One age typed as 278 is left blank (the authors' file reads 27).""",
}
COMMON_NOTES = """\
PERSONA (end of survey): gender, age as typed, and education level under its own name: the UK
surveys fielded a US-style ladder ("High School / GED", "2-year College Degree", ...), kept
word-for-word because no crosswalk scheme holds it. Not built: environmental attitudes (EA_A1-5,
asked after the statements, in the outcomes' domain) and the attention check (Q7).

Reproduced from the built rows: the paper's UK means and SDs."""


def recipe(exp: str) -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / data_file(exp))
    pid = "ResponseId" if exp == "e1_bleak" else "Participants"
    assert coded[pid].is_unique
    lead = LEAD_SHARE if exp == "e3_share" else LEAD_JUDGE
    rejected = {
        "EA_A1_EA_A5": "environmental attitudes, asked after the statements and in the "
        "outcomes' domain",
        "Q7": "attention check (free text)",
    }
    if exp != "e1_bleak":
        rejected["FL_DO"] = (
            "each person's statement order (FL_419_DO .. FL_471_DO): counterbalancing, "
            "recorded; each row carries its own page only"
        )
    condition: dict[str, Any] = {
        "source_var": "arm" if exp == "e1_bleak" else "cond_rich",
        "shared_context": lead,
        "factors": ["statement"] if exp == "e1_bleak" else ["topic", "version"],
        "considered_and_rejected": rejected,
        "arms": arms(exp),
    }
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": exp,
        "title": TITLES[exp],
        "data_file": data_file(exp),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": pid,
        "notes": f"{PAPER}\n\nGENERATED by scripts/gen_osf_stbeq.py; every judgement is in its "
        f"docstring.\n\n{NOTES[exp]}\n\n{COMMON_NOTES}",
        "condition": condition,
        "outcomes": outcomes(exp),
        "response_recode": {k: k for k in range(1, 7)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }


def dump(exp: str) -> str:
    return yaml.safe_dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    if args.prep:
        for exp, df in prep().items():
            path = RAW / data_file(exp)
            df.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(df)} people)")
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
