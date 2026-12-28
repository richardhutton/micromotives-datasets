#!/usr/bin/env python3
"""Write the five recipes recipes/reshare_aberdeen_prp_<experiment>.yaml: how stressed people feel,
how hard they work, and which contract they pick, when ten minutes of mental arithmetic is paid
by the number of correct answers (performance-related pay, PRP) or by a fixed sum for reaching
ten correct answers.

    uv run python scripts/gen_reshare_aberdeen_prp.py --prep    # check the files, write 5 coded CSVs
    uv run python scripts/gen_reshare_aberdeen_prp.py           # write the five recipes
    uv run python scripts/gen_reshare_aberdeen_prp.py --check   # exit 1 if any recipe differs

Bender K, Allan J, Powell D, Theodossiou I, with Andelic N (research fellow), "Performance Related
Pay and Health: An Interdisciplinary Study", ESRC ES/R01163X/1, University of Aberdeen. Five lab
experiments in the Scottish Economics Experimental Laboratory (SEEL), students recruited through
ORSEE, each deposited separately on UK Data Service ReShare, every one access category "open"
(no registration), read from each record's JSON export on 28 Dec 2026:

  856870  Experiment 1.1, "Evidence from a Cross-over Study, 2019"     data CC BY-NC-SA, docs CC BY-SA
  856873  Experiment 1.2, "Sample Selection, 2022"                     data CC BY-SA,    docs CC BY-SA
  856876  Experiment 2.1, "Higher Stakes, 2020"                        data CC BY-SA,    docs CC BY-SA
  856877  Experiment 2.2, "Performance-related Pay Penalty, 2020"      data CC BY-NC-SA, docs CC BY-SA
  856878  Experiment 2.3, "... and Social-Evaluative Threat, 2021-2022" data CC BY-SA,   docs CC BY-SA

Every file's MD5 matched the record's. Papers: Allan, Andelic, Bender, Powell, Stoffel &
Theodossiou, "Employment contracts and stress: experimental evidence", JEBO 187 (2021) 360-373
(experiment 1.1; GLO DP 838 text in papers/); Andelic et al., "Stress in performance-related pay:
the effect of payment contracts and social-evaluative threat", Stress 26(1) 2283435 (2023)
(experiment 2.3; papers/). Andelic et al., "Performance-related pay and sorting into stress",
Oxford Economic Papers 77(4) 938-953 (2025) reports experiment 1.2 (not downloaded: its
repository copy returned a web page).

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/reshare_aberdeen_prp/<deposit>/, gitignored, downloaded 28 Dec 2026)
  <deposit>_Data.zip -> data/*.csv; <deposit>_Documentation.zip -> doc/ (the z-Tree programs
  *.ztt, the protocol, the paper surveys, the variable descriptions, consent and information
  sheets; each pdf also as .txt via pdftotext -layout); reshare_record.json; readme.txt.
  papers/: the two papers above, as .pdf and .txt.

THE INSTRUMENT. The screens were z-Tree programs, deposited as the .ztt files: a binary MFC
archive whose texts are length-prefixed cp1252 strings (one length byte, or 0xFF and two). Each
screen is read here by finding a unique anchor phrase, walking the chain of length-prefixed
strings from the last NUL before it, and returning the string that contains it (`ztt_string`).
Screen texts are either RTF ({\\rtf ... \\line \\par ...}) or plain text with hard line wraps;
`rtf_text` and `plain_text` turn both into paragraphs. Formatting is dropped (bold, colour,
underline, font size); a \\line or \\par is a paragraph break; RTF ignores the source's own line
breaks, so they are spaces; a plain text's single line breaks are wraps, its blank lines
paragraphs; runs of spaces are one space. No word changes. The typos stay ("if your answer less
than 10 questions correctly"). The post-task questions were on PAPER (Survey 2): their wording and
the column headings of each block are the surveys' pdfs, word for word.

WHAT EACH ROW SAYS (the condition). The screens up to the moment the task began, in order:
  1. the welcome screen ("Hello and welcome to the Scottish Experimental Economics Lab. ...");
     it states the show-up fee and that the study is about wellbeing and the way people are paid;
  2. the main-task screen ("Thank you for your saliva sample. We will now start with the main
     task of the experiment. ..."), which says what the calculations are and that there is a
     practice round;
  3. the screen announcing the paid task ("Next, we will ask you to do similar calculations for
     10 minutes. ..."); in experiment 2.3's threat sessions it also says "The scores of all
     participants will be displayed on a leaderboard. Lab staff will be present to monitor your
     performance.";
  4. the payment screen of the person's own contract.
  Left out, and true for everyone: the phone-number entry, the relaxation and colouring
  screens, the saliva instructions, Survey 1, and the practice questions themselves. Left out
  because they depend on the person's own answers (rich, 19 Nov 2026: never narrate a person's
  own earlier answer): the practice score, the per-question feedback during the task, the
  banner a fixed-pay worker saw on reaching ten correct answers ("You have hit your minimum
  performance contract and will receive the £5 payment."), the live rank shown in the threat
  sessions ("Your rank is <Rank>"), and the results and payoff screens shown after the task and
  BEFORE Survey 2. Not text, so not in any row: the member of lab staff who walked round the room
  in experiment 2.3's threat sessions.
  OURS: only the paragraph breaks between screens. No words.

THE OUTCOMES.
  * The four post-task items of Survey 2 (Dohmen and Falk's items, as the protocols say), each
    word for word with its block's column headings as the scale: stress, exhaustion, effort,
    strain. Experiment 1.1 printed five headings and no opt-out ("Not at all" .. "Very";
    "None at all" .. "Considerate" .. "Great", the print's word); 2.1-2.3 printed four and a
    fifth column "Care not to answer", which is a non-answer: blanked in --prep and counted.
    2.3 adds two threat items under the strain block's headings and "After the task, how would
    you rate your arithmetic skills?" (Very well .. Very poor).
  * TASK OUTPUT, the number of correct answers in the ten paid minutes (z-Tree's `total`).
    RULING (new, 28 Dec 2026; CONVENTIONS "Real-effort output as a response"): a real-effort
    task's output IS a response. It is something the person did, under the condition, in answer
    to an instruction they were given, and it is the outcome incentive pay exists to move. The
    row's outcome is the instruction that started the task, word for word (the "We will start
    with the mathematical calculations once everybody is ready. ..." screen), followed by the
    label of the counter that every task screen showed, "Number of correct answers:". Both are
    the program's words; putting them together is ours. The scale is 0-50, the most the task
    offered (asserted: no total exceeds 50), with no end labels: the counter label says what is
    counted. The precedent is abeler_truthtelling, whose outcome is the instruction and whose
    response is what the person then did.
  * NOT rows: salivary cortisol (a biological measure, not an answer), the pre-task Survey 1
    (GHQ-12 and items before the manipulation), the confounder checklists, the lottery item in
    1.2, the contract-attitude items in 1.2 (asked about the person's own choice), the incorrect
    count in 2.2 and 2.3 (a by-product of the same work, and in 2.2 it is what the penalty is
    levied on, so a second, entangled reading of one behaviour), payoffs.

PERSONA (Survey 2 in 1.1, 2.1, 2.2, 2.3; Survey 1 in 1.2: demographics only, the print's labels):
  age_band ("18-20", "21-23", "24-26", "27-29", "30 or older"); year_of_study ("1st", "2nd",
  "3rd", "4th", "Other"); area_of_study ("Business school", "Arts and Social Sciences",
  "Physical Sciences", "Life Sciences"); gender ("Which do you identify most with?" Female /
  Male; one 2.2 respondent's "nonbinary" is kept as "Non-binary", the person's own answer) in
  1.1, 2.1, 2.2; sex ("What was your sex assigned at birth?" Female / Male) in 1.2 and 2.3;
  taken_part_before ('Have you taken part in a "Work, Pay and Stress" experiment before?' Yes /
  No) in 1.2 and 2.3 (2.3: the FIRST session's answer, because at the second the first counts).
  Where a person answered twice (1.1, 2.3), the first session's answers; the second's fill a
  blank only in 1.1 (asserted: they agree but for one age band). One 2.3 code "sub_py" matches no
  label: blank (not guessed to be "sub_phy").

EXPERIMENT 1.1, CROSSOVER (recipe _crossover; 856870). Day A: each person randomised to fixed pay
(£5 for at least 10 correct) or 20p per correct answer; a week later (paper), day B, the other.
155 people, 144 returned; every returner switched (asserted). Wide file, one line per person:
tasks 0-4 day A (stress, exhaustion, effort, strain, output), 5-9 day B. ARM = the day-A
contract (0 fixed first, 1 PRP first); every task carries its own condition (`items`): day A
the deposited `exp1.1_program_sessionA.ztt` screens with that contract, day B
`exp1.1_program_sessionB.ztt` ("Hello and welcome back to the Scottish Experimental Economics
Lab.") with the other. The two programs differ in that one word and in how prp_group is set;
asserted. Arm from the z-Tree output (`prp_group`), joined to the survey on session and desk;
it agrees with the cortisol file's own label for all 299 rows that have both (asserted).
  NOT BUILT, day A of sessions 1A-4A (44 people): their z-Tree output has different stage names
  ("IntroductionToSalivaTest", "1stSalivaTest", no "Survey1" stage) from both deposited
  programs, so they ran a version of the program that was not deposited and their screens
  cannot be read. Cannot determine from source; their day-B rows are built. Also dropped: one
  survey line with no z-Tree line (no arm) and three z-Tree lines with no survey line (no
  person). One strain answer coded 6 on a five-box item: blanked.

EXPERIMENT 1.2, SELECTION (recipe _selection; 856873). Morning practice: two hypothetical ten-
minute tasks, one under each contract, in an order set by desk (`prp_group` of the practice
file, 0 = fixed first; Survey 1 and the cortisol file record the same order as Practice_PRP,
asserted). Afternoon: each person CHOSE a contract and worked under it. The one outcome built is
the choice: "How would you like to be paid?" (1) "£5 for having correctly solved at least 10
mathematical problems" (2) "20p for each correctly solved mathematical problem" (the radio
labels; z-Tree codes 0/1 -> 1/2). ARM = the practice order. Condition: the practice welcome
screen, the practice explanation, the first and second practice payment screens in the person's
order, then the main session's choice screen with its example table (the grid's cells read from
the program, one line per table row, cells separated by " | ", ours). Left out: the two practice
task start screens and the main session's welcome (the same for all, and the practice welcome
already says "after participating in the second session today, you will earn £10").
  NOT BUILT: the afternoon stress items and output. They are answers given under the contract
  the person CHOSE, so their condition would have to state the person's own earlier answer.
  The practice outputs (hypothetical pay) are not built either: kept to the incentivised work.

EXPERIMENT 2.1, STAKES (recipe _stakes; 856876). One session; three arms by desk: fixed £5
(0), 20p (1), 60p (2) per correct answer; 54 each. shared_context = welcome, main-task and
paid-task screens; arm text = the payment screen. 161 people (one z-Tree line has no survey
line: dropped). Arm agrees with the cortisol file's Condition for every person (asserted).

EXPERIMENT 2.2, PENALTY (recipe _penalty; 856877). As 2.1 with fixed £5 (0), 20p (1), 20p less
10p per wrong answer (2). 158 people (two z-Tree lines have no survey line). Asserted against the
cortisol file's PRP column.

EXPERIMENT 2.3, SOCIAL-EVALUATIVE THREAT (recipe _set; 856878). Two sessions a week apart. Each
SESSION was randomised to threat (leaderboard and monitoring) or control (the cortisol file's
PRP column, e.g. "PRP_Exp"; one label per session, asserted) and alternated at the return; each
PERSON's contract was set at the first session and kept (two people's changed: kept as they
happened, and their second session is NOT built: 16 rows). Four programs, exp/con x
PRP/nonPRP, identical but for the threat sentence and the assignment line (asserted for every
screen used). 218 people, 202 returned. Wide file: tasks 0-7 first session (stress,
exhaustion, effort, strain, negatively evaluated, others believe, arithmetic skills, output),
8-15 second. ARM = (contract, threat first); `seq` = 10*contract + threat-first. Each task
carries its session's condition (the second session: the same contract, the other threat arm). Dropped: one survey line with no
z-Tree line; ten z-Tree lines with no survey line (session 10B1 among them).

JEV. scripts/recipe_prep.py was not run: the deposits are CSV exports of z-Tree and paper
surveys with no value labels, and its four questions are answered from the files above (the
assignment is `prp_group`, cross-checked with the cortisol file; the persona is the survey's
demographics; the only non-answer is "Care not to answer"; the texts carry no directives).

ANSWER KEY (tests/test_gen_reshare_aberdeen_prp.py). 1.1: the paper's Table 1 "First Sample"
(155: sex, year, age band, discipline, contract on day A) exactly, from the built rows; its
output means (PRP 18.89, fixed 16.33) and Table 2 stress means within the difference its seven
dropped cortisol outliers allow. 2.3: the paper's 206 + 9 = 215 (here 218: three more people in
the deposit) and Table 2's self-report means by contract and threat, within that allowance. 1.2,
2.1, 2.2: no published table was available; the arm counts are checked against the cortisol
file, a second record of the same assignment.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_aberdeen_prp"
RAW = REPO / "data" / "raw" / STUDY_ID
RECIPES = REPO / "recipes"
EXPERIMENTS = ("crossover", "selection", "stakes", "penalty", "set")

DEPOSIT = {
    "crossover": "856870",
    "selection": "856873",
    "stakes": "856876",
    "penalty": "856877",
    "set": "856878",
}
LICENCE = {
    "crossover": "data CC BY-NC-SA, documentation CC BY-SA",
    "selection": "data CC BY-SA, documentation CC BY-SA",
    "stakes": "data CC BY-SA, documentation CC BY-SA",
    "penalty": "data CC BY-NC-SA, documentation CC BY-SA",
    "set": "data CC BY-SA, documentation CC BY-SA",
}
TITLE = {
    "crossover": "Ten minutes of mental arithmetic paid 20p per correct answer or a fixed £5 for "
    "reaching ten, each person under both contracts a week apart: stress, effort and output "
    "(University of Aberdeen students, 2019)",
    "selection": "Choosing to be paid 20p per correct answer or a fixed £5 for reaching ten, after "
    "practising under both in a random order (University of Aberdeen students)",
    "stakes": "Ten minutes of mental arithmetic paid a fixed £5 for reaching ten correct answers, "
    "20p or 60p per correct answer: stress, effort and output (University of Aberdeen students)",
    "penalty": "Ten minutes of mental arithmetic paid a fixed £5 for reaching ten correct answers, "
    "20p per correct answer, or 20p less 10p per wrong answer: stress, effort and output "
    "(University of Aberdeen students)",
    "set": "Ten minutes of mental arithmetic paid 20p per correct answer or a fixed £5 for "
    "reaching ten, with and without a leaderboard and monitoring staff, a week apart: stress, "
    "effort and output (University of Aberdeen students, 2021-2022)",
}
EXPERIMENT_NAME = {
    "crossover": "Experiment 1.1, Evidence from a Cross-over Study",
    "selection": "Experiment 1.2, Sample Selection",
    "stakes": "Experiment 2.1, Higher Stakes",
    "penalty": "Experiment 2.2, Performance-related Pay Penalty",
    "set": "Experiment 2.3, Performance-related Pay and Social-Evaluative Threat",
}


def doc(exp: str, name: str) -> Path:
    return RAW / DEPOSIT[exp] / "doc" / name


def data(exp: str, name: str) -> Path:
    return RAW / DEPOSIT[exp] / "data" / name


# --- reading z-Tree programs -------------------------------------------------------------------


@cache
def ztt(path: Path) -> bytes:
    return path.read_bytes()


def _chain(b: bytes, pos: int) -> Any:
    """Length-prefixed strings laid end to end from `pos`: (start, end, bytes)."""
    while pos < len(b):
        n, pre = b[pos], 1
        if n == 0xFF:
            n, pre = int.from_bytes(b[pos + 1 : pos + 3], "little"), 3
        start, end = pos + pre, pos + pre + n
        yield start, end, b[start:end]
        pos = end


# Every program string read, in order: --prep writes them out per experiment as the reviewers'
# copy of the screens (the .ztt itself is binary).
SCREENS_READ: dict[tuple[str, str], None] = {}


def ztt_string(path: Path, anchor: str, *, unique: bool = True) -> str:
    """The whole length-prefixed string containing `anchor` (cp1252)."""
    b = ztt(path)
    key = anchor.encode("cp1252")
    if unique:
        assert b.count(key) == 1, (path.name, anchor, b.count(key))
    at = b.find(key)
    assert at >= 0, (path.name, anchor)
    for start, end, raw in _chain(b, b.rfind(b"\x00", 0, at) + 1):
        if start <= at and end >= at + len(key):
            text = raw.decode("cp1252")
            SCREENS_READ.setdefault((path.name, text), None)
            return text
        assert start <= at, (path.name, anchor)
    raise AssertionError((path.name, anchor))


def grid_cells(path: Path, first: str) -> list[str]:
    """The info items of the grid window whose first cell is `first`, in order."""
    b = ztt(path)
    start = b.find(b"\x0bEEXInfoItem" + bytes([len(first)]) + first.encode("cp1252"))
    assert start > 0 and b.rfind(b"EEXGridWindow", 0, start) > b.rfind(b"EEXStage", 0, start)
    stop = b.find(b"EEXStage", start)
    cells = []
    pos = start
    while (pos := b.find(b"\x0bEEXInfoItem", pos, stop)) >= 0:
        _, _, raw = next(_chain(b, pos + 12))
        cells.append(raw.decode("cp1252"))
        pos += 12
    cells = [c for c in cells if c]
    SCREENS_READ.setdefault((path.name, "grid cells, in order: " + " / ".join(cells)), None)
    return cells


def _paras(text: str) -> str:
    out = [re.sub(r"\s+", " ", p).strip() for p in text.split("\n")]
    return "\n\n".join(p for p in out if p)


def rtf_text(s: str) -> str:
    # The choice screen of 1.2 never closes its group; z-Tree showed it all the same.
    assert s.startswith("{\\rtf"), s[:40]
    s = re.sub(r"\{\\colortbl[^}]*\}", "", s)
    s = s.replace("\r\n", " ").replace("\n", " ")  # RTF ignores the source's line breaks
    s = re.sub(r"\\(?:line|par)(?![a-z])\s?", "\n", s)
    s = re.sub(r"\\[a-z]+-?\d* ?", "", s)
    assert "\\" not in s, s
    return _paras(s.replace("{", "").replace("}", ""))


def plain_text(s: str) -> str:
    """A plot text: blank lines are paragraphs, single line breaks are wraps."""
    paras = re.split(r"\r?\n\s*\r?\n", s)
    return "\n\n".join(re.sub(r"\s+", " ", p).strip() for p in paras if p.strip())


def screen(path: Path, anchor: str, *, unique: bool = True) -> str:
    s = ztt_string(path, anchor, unique=unique)
    return rtf_text(s) if s.startswith("{\\rtf") else plain_text(s)


WELCOME = "Hello and welcome"
MAIN_TASK = "Thank you for your saliva sample. We will now start with the main task"
PAID_TASK = "Next, we will ask you to do similar calculations for 10 minutes."
START = "We will start with the mathematical calculations once everybody is ready."
COUNTER = "Number of correct answers:"
FIXED = "a minimum performance contract."
PRP20 = "£0.20 (20 pence)."


def start_question(path: Path) -> str:
    """The output outcome: the task's start screen and the counter label of every task screen."""
    assert ztt(path).count(f"{COUNTER} <total|1>".encode()) >= 40, path.name
    return f"{screen(path, START)}\n\n{COUNTER}"


def lab_screens(path: Path, contract_anchor: str) -> str:
    return "\n\n".join(
        [
            screen(path, WELCOME),
            screen(path, MAIN_TASK),
            screen(path, "Next, we will ask you to do similar calculations"),
            screen(path, contract_anchor),
        ]
    )


# --- the paper surveys --------------------------------------------------------------------------

STRESS = "After the task, how stressed do you feel?"
EXHAUSTED = "After the task, how exhausted do you feel?"
EFFORT = (
    "How much effort did you exert solving the mathematical problems in the previous 10 minutes?"
)
STRAIN = (
    "Did you feel under strain when solving the mathematical problems in the previous 10 minutes?"
)
NEG_EVAL = "After the task, do you feel at risk of being negatively evaluated by others?"
ABILITY = "Do you feel that others will believe that your performance reflects your ability?"
SKILLS = "After the task, how would you rate your arithmetic skills?"

# Experiment 1.1's print: five headings per block, no opt-out.
SCALES_11 = {
    "stress": ["Not at all", "Not very", "Neutral", "Somewhat", "Very"],
    "exhausted": ["Not at all", "Not very", "Neutral", "Somewhat", "Very"],
    "effort": ["None at all", "Very little", "Some", "Considerate", "Great"],
    "strain": ["Not at all", "Not very", "Neutral", "Somewhat", "Very"],
}
# 2.1, 2.2, 2.3: four headings and "Care not to answer" (code 5, blanked).
SCALES_2X = {
    "stress": ["Not at all", "No more than usual", "Rather more", "Much more"],
    "exhausted": ["Not at all", "No more than usual", "Rather more", "Much more"],
    "effort": ["None at all", "Very little", "Some", "Great"],
    "strain": ["Not at all", "Neutral", "Somewhat", "Great"],
    "neg_eval": ["Not at all", "Neutral", "Somewhat", "Great"],
    "ability": ["Not at all", "Neutral", "Somewhat", "Great"],
    "skills": ["Very well", "Well", "Neutral", "Poor", "Very poor"],
}
QUESTION = {
    "stress": STRESS,
    "exhausted": EXHAUSTED,
    "effort": EFFORT,
    "strain": STRAIN,
    "neg_eval": NEG_EVAL,
    "ability": ABILITY,
    "skills": SKILLS,
}


def survey_text(exp: str, name: str) -> str:
    return re.sub(r"\s+", " ", doc(exp, name).with_suffix(".txt").read_text())


def check_survey(exp: str, name: str, items: list[str], scales: dict[str, list[str]]) -> None:
    """Each question's words appear in the print, and each scale's headings in order."""
    words = survey_text(exp, name)
    flat = re.sub(r"\s+", " ", words.replace("□", " "))
    for key in items:
        q = QUESTION[key].split()
        # pdftotext interleaves the box rows with the wrapped question: check word order.
        pos = 0
        for w in q:
            pos = flat.find(w, pos)
            assert pos >= 0, (exp, key, w)
        for head in scales[key]:
            # A heading can wrap over two lines of the table header: each word must be there.
            assert all(w in words for w in head.split()), (exp, key, head)


# --- persona ------------------------------------------------------------------------------------

YEAR = {"1st": "1st", "2nd": "2nd", "3rd": "3rd", "4th": "4th", "other": "Other"}
AGE = {
    "age_18": "18-20",
    "age_21": "21-23",
    "age_24": "24-26",
    "age_27": "27-29",
    "age_30": "30 or older",
}
AREA = {
    "sub_bus": "Business school",
    "sub_art": "Arts and Social Sciences",
    "sub_phy": "Physical Sciences",
    "sub_lif": "Life Sciences",
}
GENDER = {"female": "Female", "male": "Male", "nonbinary": "Non-binary"}
YESNO = {"y": "Yes", "n": "No"}


def label(v: Any, mapping: dict[str, str], unresolved: list[str] | None = None) -> str | None:
    if pd.isna(v):
        return None
    key = str(v).strip()
    if key not in mapping:
        assert unresolved is not None and key in unresolved, key
        return None
    return mapping[key]


def answer(v: Any, valid: range, blank: tuple[int, ...] = ()) -> int | None:
    """A survey code: in range, or a declared non-answer (blank), or the run stops."""
    if pd.isna(v):
        return None
    f = float(v)
    assert f == int(f), v
    if int(f) in blank:
        return None
    assert int(f) in valid, v
    return int(f)


def count_blanked(df: pd.DataFrame, cols: list[str], codes: tuple[int, ...]) -> int:
    return int(df[cols].isin(codes).sum().sum())


# --- experiment 1.1: crossover ------------------------------------------------------------------

X11_A = doc("crossover", "exp1.1_program_sessionA.ztt")
X11_B = doc("crossover", "exp1.1_program_sessionB.ztt")
X11_ITEMS = ["stress", "exhausted", "effort", "strain"]


def x11_texts() -> dict[tuple[str, int], str]:
    """(day, contract) -> the condition. Day B's program differs only in 'welcome back'."""
    out = {}
    for day, path in (("A", X11_A), ("B", X11_B)):
        for contract, anchor in ((0, FIXED), (1, PRP20)):
            out[(day, contract)] = lab_screens(path, anchor)
    for c in (0, 1):
        a, b = out[("A", c)], out[("B", c)]
        assert a.replace("Hello and welcome to", "Hello and welcome back to") == b, c
    assert start_question(X11_A) == start_question(X11_B)
    return out


# People whose two Survey 2 answers differ: the first session's answer is used.
CLASHES_11 = {"year_of_study": 3, "age_band": 1, "gender": 0, "area_of_study": 3}


def prep_crossover() -> pd.DataFrame:
    a = pd.read_csv(data("crossover", "exp1.1_performance_data1A-4A.csv"))
    b = pd.read_csv(data("crossover", "exp1.1_performance_data1B-17B.csv"))
    # The 1A-4A file comes from an undeposited program version (see docstring).
    assert "TimeContinueIntroductionToSalivaTestOK" in a.columns
    assert "TimeContinueSurvey1OK" not in a.columns and "TimeContinueSurvey1OK" in b.columns
    assert sorted(a["session"].unique()) == ["1A", "2A", "3A", "4A"]
    keep = ["session", "player_id", "prp_group", "total"]
    perf = pd.concat([a[keep].assign(deposited=False), b[keep].assign(deposited=True)])
    assert not perf.duplicated(["session", "player_id"]).any()
    assert perf["total"].between(0, 50).all() and perf["prp_group"].isin([0, 1]).all()
    s = pd.read_csv(data("crossover", "exp1.1_survey.csv"))
    m = s.merge(
        perf,
        left_on=["Session", "Desk"],
        right_on=["session", "player_id"],
        how="outer",
        indicator=True,
    )
    assert m["_merge"].value_counts().to_dict() == {"both": 299, "left_only": 1, "right_only": 3}
    m = m[m["_merge"].eq("both")].copy()
    cort = pd.read_csv(data("crossover", "exp1.1_cortisol.csv")).drop_duplicates(
        ["Subject", "Session"]
    )
    lab = m.merge(cort[["Subject", "Session", "PRP?"]], on=["Subject", "Session"], how="left")
    assert lab["PRP?"].map({"PRP": 1, "nonPRP": 0}).eq(lab["prp_group"]).all()
    m["day"] = m["Session"].str[-1]
    assert not m.duplicated(["Subject", "day"]).any()
    day = {d: m[m["day"].eq(d)].set_index("Subject") for d in ("A", "B")}
    people = sorted(day["A"].index)
    # 155 people on day A; the survey line with no z-Tree line is a day-B line.
    assert len(people) == 155 and set(day["B"].index) <= set(people) and len(day["B"]) == 144
    out = pd.DataFrame({"id": [f"x11-{int(p)}" for p in people]})
    first = day["A"].loc[people, "prp_group"].to_numpy()
    out["first_prp"] = first.astype(int)
    back = day["B"].reindex(people)
    returned = back["prp_group"].notna().to_numpy()
    assert (back["prp_group"].to_numpy()[returned] == 1 - first[returned]).all()
    assert returned.sum() == 144
    blank_6 = count_blanked(m, ["q2_1", "q2_2", "q2_3", "q2_4"], (6,))
    assert blank_6 == 1
    undeposited = 0
    for d, offset in (("A", 0), ("B", 5)):
        frame = day[d].reindex(people)
        ok = frame["deposited"].eq(True).to_numpy()
        if d == "A":
            undeposited = int((~ok).sum())
        for i, item in enumerate(X11_ITEMS):
            col = f"q2_{i + 1}"
            vals = [answer(v, range(1, 6), (6,)) for v in frame[col]]
            out[f"{d}_{item}"] = pd.array(
                [v if k else None for v, k in zip(vals, ok, strict=True)], dtype="Int64"
            )
        out[f"{d}_output"] = pd.array(
            [
                int(v) if k and pd.notna(v) else None
                for v, k in zip(frame["total"], ok, strict=True)
            ],
            dtype="Int64",
        )
        _ = offset
    assert undeposited == 44
    first_survey = day["A"].reindex(people)
    second_survey = day["B"].reindex(people)
    for name, col, mapping in (
        ("year_of_study", "q2_5", YEAR),
        ("age_band", "q2_6", AGE),
        ("gender", "q2_7", GENDER),
        ("area_of_study", "q2_8", AREA),
    ):
        one = [label(v, mapping) for v in first_survey[col]]
        two = [label(v, mapping) for v in second_survey[col]]
        clash = sum(1 for x, y in zip(one, two, strict=True) if x and y and x != y)
        assert clash == CLASHES_11[name], (name, clash)
        out[name] = [x if x is not None else y for x, y in zip(one, two, strict=True)]
    return out


# --- experiment 1.2: selection ------------------------------------------------------------------

X12_P = doc("selection", "exp1.2_program_sessionPRACTICE.ztt")
X12_M = doc("selection", "exp1.2_program_sessionMAIN.ztt")
CHOICE_Q = "How would you like to be paid?"
CHOICE = [
    "£5 for having correctly solved at least 10 mathematical problems",
    "20p for each correctly solved mathematical problem",
]


def x12_texts() -> dict[int, str]:
    """practice order (0 fixed first, 1 PRP first) -> the condition."""
    welcome = screen(X12_P, WELCOME)
    explain = screen(X12_P, "Next, we will ask you to do addition, multiplication and division")
    first = {
        0: screen(
            X12_P,
            "In your first practice task you have been randomly chosen to be "
            "hypothetically paid by a minimum",
        ),
        1: screen(
            X12_P,
            "In your first practice task you have been randomly chosen to be "
            "hypothetically paid by the number",
        ),
    }
    second = {
        0: screen(
            X12_P,
            "In your next practice task you have been randomly chosen to be "
            "hypothetically paid by the number",
        ),
        1: screen(
            X12_P,
            "In your next practice task you have been randomly chosen to be paid by a minimum",
        ),
    }
    choice = screen(X12_M, "You will choose between the payment contracts that you practiced")
    cells = grid_cells(X12_M, "Number of correct answers")
    assert len(cells) % 3 == 0 and cells[:3] == [
        "Number of correct answers",
        "£5 for 10 correct",
        "£0.20 per correct",
    ], cells
    table = "\n".join(" | ".join(cells[i : i + 3]) for i in range(0, len(cells), 3))
    radio = ztt_string(X12_M, "0='£5 for having correctly solved")
    assert all(f"'{c}'" in radio for c in CHOICE) and CHOICE_Q in ztt_string(X12_M, CHOICE_Q)
    return {k: "\n\n".join([welcome, explain, first[k], second[k], choice, table]) for k in (0, 1)}


def prep_selection() -> pd.DataFrame:
    pp = pd.read_csv(data("selection", "exp1.2_performance_practice.csv"))
    pm = pd.read_csv(data("selection", "exp1.2_performance_main.csv"))
    s1 = pd.read_csv(data("selection", "exp1.2_survey1.csv"), encoding="cp1252")
    assert not s1.duplicated("Subject").any() and len(s1) == 156
    s1["session"] = s1["Session"].str.rstrip("A").astype(int)
    pp = pp.rename(columns={"Session": "session"})
    m = s1.merge(
        pp[["session", "player_id", "prp_group"]],
        left_on=["session", "Desk"],
        right_on=["session", "player_id"],
        how="left",
    ).merge(
        pm[["session", "player_id", "prp_group"]].rename(columns={"prp_group": "chosen"}),
        left_on=["session", "Desk"],
        right_on=["session", "player_id"],
        how="left",
    )
    order = m["Practice_PRP"].map({"PRP_first": 1, "nonPRP_first": 0})
    assert order.notna().all()
    both = m["prp_group"].notna()
    assert (m.loc[both, "prp_group"] == order[both]).all() and (~both).sum() == 0
    cort = pd.read_csv(data("selection", "exp1.2_cortisol.csv"))
    assert cort.groupby("Subject")["Chosen_PRP"].nunique().eq(1).all()
    cort = cort.drop_duplicates("Subject").set_index("Subject")
    lab_order = cort["Practice_PRP"].reindex(m["Subject"]).to_numpy()
    has = pd.notna(lab_order)
    assert has.sum() == 155 and (lab_order[has] == m["Practice_PRP"].to_numpy()[has]).all()
    lab_choice = cort["Chosen_PRP"].map({"PRP": 1, "nonPRP": 0}).reindex(m["Subject"]).to_numpy()
    assert m["chosen"].isna().sum() == 1  # one person has no main-session z-Tree line
    # The z-Tree record of the click and the lab's own label disagree for three people: which
    # contract they chose cannot be determined, so their choice is blank (not guessed).
    disagree = m["chosen"].notna().to_numpy() & (lab_choice != m["chosen"].to_numpy())
    assert disagree.sum() == 3
    m.loc[disagree, "chosen"] = None
    out = pd.DataFrame(
        {
            "id": [f"x12-{int(p)}" for p in m["Subject"]],
            "practice_first_prp": order.astype(int),
            "choice": pd.array(
                [None if pd.isna(v) else int(v) + 1 for v in m["chosen"]], dtype="Int64"
            ),
            "year_of_study": [label(v, YEAR) for v in m["q1_4"]],
            "age_band": [label(v, AGE) for v in m["q1_5"]],
            "sex": [label(v, GENDER) for v in m["q1_6"]],
            "taken_part_before": [label(v, YESNO) for v in m["q1_7"]],
            "area_of_study": [label(v, AREA) for v in m["q1_8"]],
        }
    )
    return out


# --- experiments 2.1 and 2.2: stakes, penalty ---------------------------------------------------

X21 = doc("stakes", "exp2.1_program.ztt")
X22 = doc("penalty", "exp2.2_program.ztt")
X2X_ITEMS = ["stress", "exhausted", "effort", "strain"]
ARMS_2X = {
    "stakes": {0: ("fixed £5", FIXED), 1: ("20p", PRP20), 2: ("60p", "£0.60 (60 pence).")},
    "penalty": {
        0: ("fixed £5", FIXED),
        1: ("20p", "paid by the number of correct answers."),
        2: ("20p less 10p per wrong answer", "paid by the number of correct and incorrect"),
    },
}
CORT_LABEL = {
    "stakes": ("Condition", {"nonPRP": 0, "PRP": 1, "PRP_plus": 2}),
    "penalty": ("PRP", {"nonPRP": 0, "PRP": 1, "PRPminus": 2}),
}


def program(exp: str) -> Path:
    return X21 if exp == "stakes" else X22


def x2x_texts(exp: str) -> tuple[str, dict[int, str]]:
    path = program(exp)
    shared = "\n\n".join(
        [
            screen(path, WELCOME),
            screen(path, MAIN_TASK),
            screen(path, "Next, we will ask you to do similar calculations"),
        ]
    )
    arms = {k: screen(path, anchor) for k, (_, anchor) in ARMS_2X[exp].items()}
    for k, (_, anchor) in ARMS_2X[exp].items():
        assert lab_screens(path, anchor) == f"{shared}\n\n{arms[k]}"
    return shared, arms


def prep_2x(exp: str) -> pd.DataFrame:
    tag = "2.1" if exp == "stakes" else "2.2"
    p = pd.read_csv(data(exp, f"exp{tag}_performance.csv"))
    s = pd.read_csv(data(exp, f"exp{tag}_survey.csv"))
    assert not s.duplicated("Subject").any()
    assert p["total"].between(0, 50).all()
    m = s.merge(
        p[["session", "player_id", "prp_group", "total"]],
        left_on=["Session", "Desk"],
        right_on=["session", "player_id"],
        how="outer",
        indicator=True,
    )
    n_extra = {"stakes": 1, "penalty": 2}[exp]
    assert m["_merge"].value_counts().to_dict() == {
        "both": len(s),
        "left_only": 0,
        "right_only": n_extra,
    }
    m = m[m["_merge"].eq("both")]
    col, codes = CORT_LABEL[exp]
    cort = pd.read_csv(data(exp, f"exp{tag}_cortisol.csv")).drop_duplicates("Subject")
    c = m.merge(cort[["Subject", col]], on="Subject", how="inner")
    assert c[col].map(codes).eq(c["prp_group"]).all(), exp
    out = pd.DataFrame({"id": [f"x{tag.replace('.', '')}-{int(p)}" for p in m["Subject"]]})
    out["arm"] = m["prp_group"].astype(int).to_numpy()
    for i, item in enumerate(X2X_ITEMS):
        out[item] = pd.array(
            [answer(v, range(1, 5), (5,)) for v in m[f"q2_{i + 1}"]], dtype="Int64"
        )
    out["output"] = m["total"].astype(int).to_numpy()
    out["year_of_study"] = [label(v, YEAR) for v in m["q2_5"]]
    out["age_band"] = [label(v, AGE) for v in m["q2_6"]]
    out["gender"] = [label(v, GENDER) for v in m["q2_7"]]
    out["area_of_study"] = [label(v, AREA) for v in m["q2_8"]]
    return out


# --- experiment 2.3: social-evaluative threat --------------------------------------------------

X23 = {
    (contract, threat): doc("set", f"exp2.3_program_{t}_{c}.ztt")
    for contract, c in ((0, "nonPRP"), (1, "PRP"))
    for threat, t in ((0, "con"), (1, "exp"))
}
X23_ITEMS = ["stress", "exhausted", "effort", "strain", "neg_eval", "ability", "skills", "output"]
LEADERBOARD = (
    "The scores of all participants will be displayed on a leaderboard. Lab staff will be "
    "present to monitor your performance."
)


def x23_texts() -> dict[tuple[int, int], str]:
    """(contract, threat) -> the condition. All four programs carry both payment screens; each
    person saw the one of their contract, from the program of their session's threat arm."""
    out = {}
    for (contract, threat), path in X23.items():
        anchor = FIXED if contract == 0 else PRP20
        out[(contract, threat)] = lab_screens(path, anchor)
        for other in X23.values():
            if ("_exp_" in other.name) == bool(threat):
                assert lab_screens(other, anchor) == out[(contract, threat)]
        assert (LEADERBOARD in out[(contract, threat)]) == bool(threat)
    q = {start_question(p) for p in X23.values()}
    assert len(q) == 1
    return out


# seq (10 * contract + threat first) -> people.
SET_SEQ_N = {0: 47, 1: 53, 10: 55, 11: 63}


def prep_set() -> pd.DataFrame:
    p = pd.read_csv(data("set", "exp2.3_performance.csv"))
    s = pd.read_csv(data("set", "exp2.3_survey.csv"))
    assert p["total"].between(0, 50).all()
    m = s.merge(
        p[["Session", "Desk", "prp_group", "total"]],
        on=["Session", "Desk"],
        how="outer",
        indicator=True,
    )
    assert m["_merge"].value_counts().to_dict() == {"both": 420, "left_only": 1, "right_only": 10}
    m = m[m["_merge"].eq("both")].copy()
    cort = pd.read_csv(data("set", "exp2.3_cortisol.csv")).drop_duplicates(["Subject", "Session"])
    m = m.merge(cort[["Subject", "Session", "PRP"]], on=["Subject", "Session"], how="left")
    assert m["PRP"].notna().all()
    contract = m["PRP"].str.split("_").str[0].map({"PRP": 1, "nonPRP": 0})
    assert contract.eq(m["prp_group"]).all()
    m["threat"] = m["PRP"].str.split("_").str[1].map({"Exp": 1, "Con": 0})
    assert m.groupby("Session")["threat"].nunique().eq(1).all()  # set per session
    assert not m.duplicated(["Subject", "Order"]).any()
    first = m[m["Order"].eq("First")].set_index("Subject")
    second = m[m["Order"].eq("Second")].set_index("Subject").reindex(first.index)
    assert set(m["Subject"]) == set(first.index) and len(first) == 218
    back = second["threat"].notna()
    assert back.sum() == 202 and (second.loc[back, "threat"] != first.loc[back, "threat"]).all()
    switched = back & (second["prp_group"] != first["prp_group"])
    assert switched.sum() == 2
    # The two whose contract changed at the return: their second session is not built (their
    # arm's second-session text would name the wrong contract), the first is.
    second.loc[switched] = None
    c1 = first["prp_group"].astype(int)
    out = pd.DataFrame({"id": [f"x23-{int(i)}" for i in first.index]})
    out["seq"] = (10 * c1 + first["threat"].astype(int)).to_numpy()
    assert out["seq"].value_counts().to_dict() == SET_SEQ_N
    blanked = 0
    for prefix, frame in (("s1", first), ("s2", second)):
        for i, item in enumerate(X23_ITEMS[:-1]):
            col = f"q2_{i + 1}"
            if item == "skills":
                vals = [answer(v, range(1, 6)) for v in frame[col]]
            else:
                vals = [answer(v, range(1, 5), (5,)) for v in frame[col]]
                blanked += int(frame[col].eq(5).sum())
            out[f"{prefix}_{item}"] = pd.array(vals, dtype="Int64")
        out[f"{prefix}_output"] = pd.array(
            [None if pd.isna(v) else int(v) for v in frame["total"]], dtype="Int64"
        )
    assert blanked == 0
    out["year_of_study"] = [label(v, YEAR) for v in first["q2_8"]]
    out["age_band"] = [label(v, AGE) for v in first["q2_9"]]
    out["sex"] = [label(v, GENDER) for v in first["q2_10"]]
    out["taken_part_before"] = [label(v, YESNO) for v in first["q2_11"]]
    out["area_of_study"] = [label(v, AREA, ["sub_py"]) for v in first["q2_12"]]
    return out


# --- recipes ------------------------------------------------------------------------------------


def survey_scale(levels: list[str]) -> dict[str, Any]:
    scale: dict[str, Any] = {
        "min": 1,
        "max": len(levels),
        "min_label": levels[0],
        "max_label": levels[-1],
    }
    if len(levels) % 2:
        scale["mid_label"] = levels[len(levels) // 2]
    return scale


OUTPUT_SCALE = {"min": 0, "max": 50}


def outcome(var: str, task: int, item: str, scales: dict[str, list[str]], start: str) -> dict:
    if item == "output":
        return {"var": var, "task_num": task, "question": start, "scale": dict(OUTPUT_SCALE)}
    return {
        "var": var,
        "task_num": task,
        "question": QUESTION[item],
        "scale": survey_scale(scales[item]),
    }


PERSONA_COMMON = ["year_of_study", "age_band", "area_of_study"]


SURVEY = {
    "crossover": "exp1.1_doc_survey2.pdf",
    "selection": "exp1.2_doc_survey1.pdf",
    "stakes": "exp2.1_doc_survey2.pdf",
    "penalty": "exp2.2_doc_survey2.pdf",
    "set": "exp2.3_doc_survey2.pdf",
}


def screens_file(exp: str) -> Path:
    return RAW / DEPOSIT[exp] / "doc" / f"{exp}_ztt_screens.txt"


def write_screens(exp: str) -> None:
    """The raw program strings this experiment's rows are read from, as the programs hold them."""
    SCREENS_READ.clear()
    if exp == "crossover":
        x11_texts()
    elif exp == "selection":
        x12_texts()
    elif exp == "set":
        x23_texts()
        start_question(X23[(1, 1)])
    else:
        x2x_texts(exp)
        start_question(program(exp))
    body = "\n\n".join(f"=== {name} ===\n{text}" for name, text in SCREENS_READ)
    screens_file(exp).write_text(body + f"\n\n=== every task screen's counter ===\n{COUNTER}\n")


def notes(exp: str) -> str:
    rel = f"data/raw/{STUDY_ID}/{DEPOSIT[exp]}/doc"
    if exp == "selection":
        what = (
            "Condition: the practice session's z-Tree screens (welcome, explanation, the two "
            "practice payment screens in the person's order) and the main session's choice "
            "screen with its example table, word for word, paragraph breaks and ' | ' between "
            "table cells ours. Outcome: the choice, the program's own question and radio "
            "labels. Persona: Survey 1's demographics."
        )
    else:
        what = (
            "Condition: the z-Tree screens up to the start of the paid task, word for word "
            "(welcome, main task, paid task, the person's payment screen), paragraph breaks ours. "
            "Outcomes: the paper Survey 2's post-task items, word for word, and the number of "
            "correct answers in the ten paid minutes (outcome: the task's start screen and the "
            "counter label). Not in any row: feedback that depends on the person's own answers "
            "(practice score, the banner on reaching ten correct, rank, results and payoff), "
            "saliva and cortisol, Survey 1."
        )
    return (
        f"{EXPERIMENT_NAME[exp]}: Bender, Allan, Powell & Theodossiou, ESRC ES/R01163X/1, "
        f"University of Aberdeen (SEEL). UK Data Service ReShare {DEPOSIT[exp]}.\n\n"
        "GENERATED by scripts/gen_reshare_aberdeen_prp.py; every judgement is in its docstring.\n\n"
        f"{what}\n\nInstrument: {rel}/{SURVEY[exp]} (the paper survey) and "
        f"{rel}/{exp}_ztt_screens.txt (the program strings each screen is read from, written by "
        "--prep from the deposited .ztt files)."
    )


def base(exp: str, data_file: str) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "experiment": exp,
        "source": "reshare",
        "title": TITLE[exp],
        "data_file": data_file,
        "licence": f"UK Data Service ReShare record {DEPOSIT[exp]}, access category open "
        f'("available to any user without the requirement for registration"), {LICENCE[exp]}. '
        "Read from the ReShare JSON export 28 Dec 2026.",
        "comparable_to_socsci210": False,
        "min_respondent_age": 16,
        "participant_id_var": "id",
        "notes": notes(exp),
    }


def identity(lo: int, hi: int) -> dict[int, int]:
    return {k: k for k in range(lo, hi + 1)}


def recipe_crossover() -> dict[str, Any]:
    texts = x11_texts()
    start = start_question(X11_A)
    items = [*X11_ITEMS, "output"]
    outcomes = [
        outcome(f"{d}_{item}", off + i, item, SCALES_11, start)
        for d, off in (("A", 0), ("B", 5))
        for i, item in enumerate(items)
    ]
    arms = []
    for first, level in ((0, "fixed pay first"), (1, "PRP first")):
        arms.append(
            {
                "raw_values": {"first_prp": first},
                "condition_num": first,
                "factors": {"order": level},
                "text": texts[("A", first)],
                "items": {
                    off + i: {"condition_text": texts[(d, c)]}
                    for d, off, c in (("A", 0, first), ("B", 5, 1 - first))
                    for i in range(len(items))
                },
            }
        )
    return {
        **base("crossover", f"{STUDY_ID}_crossover.csv"),
        "condition": {
            "source_vars": ["first_prp"],
            "factors": ["order"],
            "considered_and_rejected": {
                "cortisol": "saliva samples: a biological measure, not an answer",
                "q1_1-q1_13": "Survey 1 (GHQ-12 and today's stress), before the manipulation",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": identity(0, 50),
        "missing_codes": [],
        "persona_map": {n: n for n in [*PERSONA_COMMON, "gender"]},
    }


def recipe_selection() -> dict[str, Any]:
    texts = x12_texts()
    question = CHOICE_Q + "".join(f"\n({i}) {c}" for i, c in enumerate(CHOICE, start=1))
    return {
        **base("selection", f"{STUDY_ID}_selection.csv"),
        "condition": {
            "source_vars": ["practice_first_prp"],
            "factors": ["practice_order"],
            "considered_and_rejected": {
                "chosen contract": "the person's own answer (the outcome), never a condition",
                "q1_1-q1_3": "risk, arithmetic and resilience ratings after the practice: not "
                "demographics",
            },
            "arms": [
                {
                    "raw_values": {"practice_first_prp": k},
                    "condition_num": k,
                    "factors": {"practice_order": level},
                    "text": texts[k],
                }
                for k, level in ((0, "fixed pay first"), (1, "PRP first"))
            ],
        },
        "outcomes": [
            {
                "var": "choice",
                "task_num": 0,
                "question": question,
                "scale": {"min": 1, "max": 2, "nominal": True},
            }
        ],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {n: n for n in [*PERSONA_COMMON, "sex", "taken_part_before"]},
    }


def recipe_2x(exp: str) -> dict[str, Any]:
    shared, texts = x2x_texts(exp)
    start = start_question(program(exp))
    items = [*X2X_ITEMS, "output"]
    return {
        **base(exp, f"{STUDY_ID}_{exp}.csv"),
        "condition": {
            "source_vars": ["arm"],
            "shared_context": shared,
            "factors": ["pay"],
            "considered_and_rejected": {
                "cortisol": "saliva samples: a biological measure, not an answer",
                "q1_1-q1_13": "Survey 1 (GHQ-12), before the manipulation",
            },
            "arms": [
                {
                    "raw_values": {"arm": k},
                    "condition_num": k,
                    "factors": {"pay": level},
                    "text": texts[k],
                }
                for k, (level, _) in ARMS_2X[exp].items()
            ],
        },
        "outcomes": [outcome(item, i, item, SCALES_2X, start) for i, item in enumerate(items)],
        "response_recode": identity(0, 50),
        "missing_codes": [],
        "persona_map": {n: n for n in [*PERSONA_COMMON, "gender"]},
    }


def recipe_set(seqs: list[int]) -> dict[str, Any]:
    texts = x23_texts()
    start = start_question(X23[(1, 1)])
    outcomes = [
        outcome(f"{s}_{item}", off + i, item, SCALES_2X, start)
        for s, off in (("s1", 0), ("s2", 8))
        for i, item in enumerate(X23_ITEMS)
    ]
    arms = []
    for n, seq in enumerate(sorted(seqs)):
        c1, t1 = seq // 10, seq % 10
        words = {0: "fixed pay", 1: "PRP"}
        arms.append(
            {
                "raw_values": {"seq": seq},
                "condition_num": n,
                "factors": {
                    "contract": words[c1],
                    "threat_first": "yes" if t1 else "no",
                },
                "text": texts[(c1, t1)],
                "items": {
                    off + i: {"condition_text": texts[(c, t)]}
                    for off, c, t in ((0, c1, t1), (8, c1, 1 - t1))
                    for i in range(len(X23_ITEMS))
                },
            }
        )
    return {
        **base("set", f"{STUDY_ID}_set.csv"),
        "condition": {
            "source_vars": ["seq"],
            "factors": ["contract", "threat_first"],
            "considered_and_rejected": {
                "cortisol": "saliva samples: a biological measure, not an answer",
                "q1_1-q1_14": "Survey 1 (GHQ-12), before the manipulation",
                "rank": "the leaderboard position: a function of the person's own output",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": identity(0, 50),
        "missing_codes": [],
        "persona_map": {n: n for n in [*PERSONA_COMMON, "sex", "taken_part_before"]},
    }


def coded(exp: str) -> pd.DataFrame:
    return pd.read_csv(RAW / f"{STUDY_ID}_{exp}.csv")


def recipe(exp: str) -> dict[str, Any]:
    if exp == "crossover":
        return recipe_crossover()
    if exp == "selection":
        return recipe_selection()
    if exp == "set":
        seqs = sorted(coded("set")["seq"].unique())  # consume --prep's output
        return recipe_set([int(s) for s in seqs])
    return recipe_2x(exp)


def prep(exp: str) -> pd.DataFrame:
    if exp == "crossover":
        return prep_crossover()
    if exp == "selection":
        return prep_selection()
    if exp == "set":
        return prep_set()
    return prep_2x(exp)


def check_surveys() -> None:
    check_survey("crossover", "exp1.1_doc_survey2.pdf", X11_ITEMS, SCALES_11)
    check_survey("stakes", "exp2.1_doc_survey2.pdf", X2X_ITEMS, SCALES_2X)
    check_survey("penalty", "exp2.2_doc_survey2.pdf", X2X_ITEMS, SCALES_2X)
    check_survey("set", "exp2.3_doc_survey2.pdf", X23_ITEMS[:-1], SCALES_2X)
    s1 = survey_text("selection", "exp1.2_doc_survey1.pdf")
    assert "What was your sex assigned at birth?" in s1.replace("birth? ", "birth? ")


def path(exp: str) -> Path:
    return RECIPES / f"{STUDY_ID}_{exp}.yaml"


def render(exp: str) -> str:
    return yaml.safe_dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        check_surveys()
        for exp in EXPERIMENTS:
            out = RAW / f"{STUDY_ID}_{exp}.csv"
            prep(exp).to_csv(out, index=False)
            write_screens(exp)
            print(f"wrote {out.relative_to(REPO)} and {screens_file(exp).name}")
        return 0
    bad = 0
    for exp in EXPERIMENTS:
        text = render(exp)
        if args.check:
            same = path(exp).exists() and path(exp).read_text() == text
            print(("matches " if same else "DIFFERS ") + path(exp).name)
            bad += not same
        else:
            path(exp).write_text(text)
            print(f"wrote {path(exp).relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
