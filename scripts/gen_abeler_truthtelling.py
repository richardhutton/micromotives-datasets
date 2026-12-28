#!/usr/bin/env python3
"""Write recipes/abeler_truthtelling_{f,g,obs}.yaml: reporting a private draw that sets your pay.

Abeler J, Nosenzo D & Raymond C, "Preferences for Truth-telling", Econometrica 87(4), 2019
(doi:10.3982/ECTA14673). Supplementary material from the Econometric Society's page for the
paper, 14673_Data_and_Programs.zip (sha256 f2091a32...fc1e51, 4,807,657 bytes): the lab data
(truth_telling_lab_experiments_data_web_appendix.dta, 1,610 people), the authors' Stata do-file
for the lab results, and the online appendix (2019.03.21), whose Appendix G (pp. 79-92)
reproduces the instructions. The meta-study files in the zip are out of scope.

    uv run python scripts/gen_abeler_truthtelling.py --prep    # write the coded data files
    uv run python scripts/gen_abeler_truthtelling.py           # write the recipes
    uv run python scripts/gen_abeler_truthtelling.py --check   # exit 1 if a recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE TASK. A student in the lab privately draws a chip from an envelope and reports its
number, and the report is their pay in pounds. Nobody sees the draw (except in OBSERVABLE,
below), so the report is the outcome: the share reporting the high number measures lying.

WHAT IS BUILT: six of the deposit's eleven treatments, the six whose fielded instructions
Appendix G prints, as three recipes, one per comparison the authors' do-file makes
(truth_telling_lab_experiments_analyses_web_appendix.do: "F_LOW vs F_HIGH", "G_LOW vs G_HIGH",
"OBSERV vs UNOBSERV"). Three recipes, not one, because the three are separate designs with
their own instructions, their own outcomes (only G asks a belief) and their own answer scales
(4 or 10 in F and G, 1 to 10 in the other), and CONVENTIONS "Scope" puts one sub-experiment in
one recipe.
- `_f`: F_LOW and F_HIGH. 50 chips, each 4 or 10; F_LOW holds 45 fours and 5 tens, F_HIGH 20
  fours and 30 tens (G.1, G.2). Pay is £4 or £10 including the show-up fee. Outcome: the
  number written on the payment sheet.
- `_g`: G_LOW and G_HIGH. Everyone draws from the same 45/5 envelope (G.4, "YOUR PAYMENT");
  the arms differ in what people first imagine others reported (15 then 10 of 50 reporting
  a 10 in G_LOW, 35 then 40 in G_HIGH; G.4, G.5). Two outcomes: the incentivised estimate of
  the share who reported a 10 "last year" (the deposit's `belief`, 0 to 100), then the report.
- `_obs`: UNOBSERVABLE and OBSERVABLE. 50 chips, five of each number 1 to 10, £1 per point.
  UNOBSERVABLE draws by hand and writes the number on a payment sheet (G.6). OBSERVABLE
  draws on the computer, which records the draw, and takes that many £1 coins from an
  envelope on the desk; the report is the number of coins taken (G.7).
NOT BUILT, each recorded under its recipe's condition.considered_and_rejected:
- F10_LOW, F10_HIGH (284 people): the appendix describes them (section F, "the tray contains 5
  chips with each of the numbers 1-6, 1 chip ...") but prints no instructions.
- robustKRlow, robustKRhigh (155, Oxford October 2013): described in the appendix's
  robustness section (a fixed payment of £4 or £8), no instructions printed; the deposit
  also leaves their lab and persona blank.
- robustOBSERVABLE (69): named only in the do-file; no instructions printed.

THE OXFORD SESSIONS ARE LEFT OUT (83 F rows: F_LOW 32, F_HIGH 51). The only F text the appendix
prints opens "The study is run by the Centre for Decision Research and Experimental Economics",
which is Nottingham's lab (CeDEx; the do-file's contact is at Nottingham). Nothing says the
Oxford sessions read the same text, and a centre's name is exactly what a second lab would
change. Attaching it to those rows would attach a stimulus nobody has shown they saw. Every
other built row has lab = "Nottingham" (asserted).

THE CONDITION. Each arm's instructions word-for-word from Appendix G, read with pdftotext
(reading order, which also rejoins LaTeX's line-end hyphenation) and typography normalised
(curly quotes). The paper's own words are left out: the bracketed markers [1]-[9] that point at
the differences, and "The on-screen instructions about how to perform the draw were as
follows:", the authors' lead-in to the screens. The F, UNOBSERVABLE and OBSERVABLE conditions
are the printed sheet followed by the on-screen instructions up to (not including) the screen
that asks for the report, which is the outcome. No words of ours are added, except in
OBSERVABLE (below). The F_HIGH and G_HIGH texts are their LOW texts with the passages G.2 and
G.5 give replaced, which is what "identical ... except in" those places means; each replaced
passage is asserted to occur exactly once. The arms' differences sit mid-text, so nothing is
hoisted into shared_context.
- THE FIGURES. Where the sheet says "The composition of the envelope is shown in the figure
  below." (F, G, both 1-10 arms) or "This outcome is shown in the figure below." (G, twice),
  the figure is a drawing of the chips, or of the chips split into the two reported groups
  with two text boxes "Participants reporting to have drawn a 4" / "a 10" (rendered and read:
  pp. 79, 81, 84). Every count in them is stated in the next sentence. Those pointer
  sentences are left out, because the row holds no figure and a row must not point at one;
  nothing the figures showed is lost, and no picture is described. In UNOBSERVABLE and
  OBSERVABLE the appendix prints the sentence but no figure; it is left out the same way.
- THE G BOOKLET'S QUESTIONS 1-10 are kept in the condition, word-for-word with their answer
  options and anchors: they were on the sheet before the belief question, and three of them
  ([5], [8], [9]) are part of the manipulation. Their answers are not in the deposit, so they
  are not outcomes. Each answer blank (a run of underscores in the PDF, of varying length) is
  written as "____".
- OBSERVABLE'S DRAW. The START screen says "One of the chips will fall out of the envelope.
  Your payment in £ is equal to the number on the chip that falls out of the envelope." The
  deposit records that number for every OBSERVABLE person (`draw`, "true number drawn on
  computer"), so the person saw a number we hold (CONVENTIONS "A per-respondent value the
  deposit does hold"). The row prints it, through a value fill, in ONE CLAUSE OF OURS placed
  after those two sentences: "(Here the chip that fell out of the envelope showed the number
  {{draw}}.)". It claims only what the instructions and the variable label establish: a chip
  fell out and carried that number. This is the riskiest judgement in the build: it is a
  sentence about a screen whose drawing we have not seen, and it makes OBSERVABLE rows carry
  the true draw where UNOBSERVABLE rows cannot (that asymmetry is the design: only OBSERVABLE
  recorded it). No OBSERVABLE person lacks a draw (asserted), so nothing is dropped.

THE OUTCOMES.
- The report, F and UNOBSERVABLE: the last screen word-for-word ("Please now turn off your
  computer ... write down the number of your chip on your payment sheet. Then bring ...").
  OBSERVABLE: its last screen ("Please now open the brown envelope ... Take as many coins as the
  number of the chip you have drawn. ..."). G: the booklet's "YOUR PAYMENT FOR TAKING PART IN
  TODAY'S STUDY" section, heading included. It opens "On top of the money that you may earn if
  you have answered the question above correctly", which refers to the belief question, the
  other outcome; kept word-for-word, and the report rows' condition is the booklet followed by
  the belief question word-for-word (an item condition_text), so "the question above" is in
  the row. No words are added.
- Scales. In F and G the chips carry only 4 or 10 and every report is 4 or 10 (asserted), so
  the answer is coded 1 = "4", 2 = "10", a two-point ordered scale; a 4-to-10 range would offer
  five numbers no chip carried. In `_obs` every number 1 to 10 is a chip, so the answer is the
  number, 1 to 10, unlabelled. The belief: "Your answer: ____ out of 100", 0 to 100,
  unlabelled; one answer of 11.1 has a decimal and is dropped by the melt, never rounded.

SAMPLE. F 391 (F_LOW 114, F_HIGH 277) after leaving Oxford out; G 340 (G_LOW 173, G_HIGH 167);
`_obs` 288 (UNOBSERVABLE 155, OBSERVABLE 133). 1,019 people, 1,359 rows. No id column exists;
the participant id is the deposit's row number ("r17"), the only key the file has.

INDEPENDENT REFERENCE, recomputed from the BUILT rows in tests/test_gen_abeler_truthtelling.py
and compared with the appendix: F_LOW's share reporting 10 is 0.45 pooled over labs (appendix
H.1: "the proportion of high reports was 0.45 in the F_LOW treatment"); the Nottingham-only
shares the rows give are asserted alongside, with the deposit's pooled counts. The do-file's
other statistics are reproduced from the deposit in the same test.

PERSONA, from each arm's own questionnaire (G.3 for F; "SOME QUESTIONS ABOUT YOURSELF" in G;
not printed for UNOBSERVABLE). OBSERVABLE has none: every persona column is blank for all 133
(the instructions have them leave the questionnaire on the desk and walk out, unobserved).
- gender: `female` 1 "Female", 0 "Male" (the question: "What is your gender? Answ: Female Male").
- age: whole years 16-100, else blank (none in the built arms; the one age of 10 is in F10_LOW).
- ethnicity (F, UNOBSERVABLE): the deposit holds the ticked box as a word. Mapped onto the ONS
  five groups already in persona_crosswalk_ethnicity.json, merging only: White/white -> White;
  Mixed -> Mixed or Multiple ethnic groups; "Asian / Asian British", "Asian", "Chinese" -> Asian
  or Asian British (the 2011 ONS classification files Chinese under Asian, as the crosswalk
  does); "Black / Black British", "Black" -> Black, Black British, Caribbean or African. The
  eight write-ins ("Hispanic", "Malaysian", "vietnamese", "Iranian", "Thai", "middle eastern")
  are left blank: nothing records that they ticked "Other ethnic group", and a write-in
  mapped to a group they did not tick would assert a choice.
- marital_status: the sheet's options Married, Living together as married, Single, as the
  deposit stores them (lower case), capitalised: "Single" is NOT "Never married" (the sheet
  has no Divorced option, so a divorced student ticked Single). Two write-ins ("in a
  relation", "relationship unmarried") are left blank. Single is a new canonical value in
  persona_crosswalk_marital_status.json, scheme `uk_cedex_sheet`.
- nationality (extra): an open answer, kept word-for-word, surrounding spaces stripped.
  "British" and "UK" are left as typed; harmonising 100 written forms would be ours.
- area_of_study (extra): the sheet's options, which the deposit stores in lower case and, for
  the G arms, abbreviated ("natural sc", "other social sc", "business ecin", "health",
  "political econ"). Each is mapped to the option's printed label (the G arms have no
  "health-related sciences" and no "natural sciences" spelled out at all, which shows the
  abbreviations are data entry of those boxes). Any other answer is a write-in under "Other
  (please specify)" and is kept word-for-word, spaces stripped.
- religion is LEFT OUT: the F sheet asks "How important is religion to you?" with four
  options, and the deposit stores codes 0-3 with no value labels; which end 0 is cannot be
  read from the source.
REVIEWERS (scripts/review_build.py, 28 Dec 2026). `_f` PASS. `_g` and `_obs` FAIL on response
coding only, and each finding comes from what that reviewer is shown rather than from the rows:
it reads the first row's outcome text per task and never the condition. `_g`: "the belief
question omits the description and imagined outcomes" (medium); they are in the condition,
which every belief row carries. `_obs`: "the question is OBSERVABLE's coins screen, not the
recipe's payment-sheet screen" and "the text never asks for the number" (high); the first row
it read is an OBSERVABLE row, whose arm override is that screen (Take as many coins as the
number of the chip you have drawn), and UNOBSERVABLE rows carry the payment-sheet screen
(asserted in the test). Not changed; left for the verifier.
Jev (scripts/recipe_prep.py) was not run: the assignment is the deposit's own `treatment`
string, named in the do-file, and the persona columns are named in the file.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "abeler_truthtelling"
RAW = REPO / "data" / "raw" / STUDY_ID
RECIPES = REPO / "recipes"
DTA = RAW / "truth_telling_lab_experiments_data_web_appendix.dta"
# Appendix G's pages as text (pdftotext -layout), written by --prep for the reviewers, who
# are handed the files a recipe cites; the generator itself reads the PDF.
APPENDIX_G_TXT = RAW / "appendix_G_instructions.txt"
APPENDIX = (
    RAW / "AbelerNosenzoRaymond - Preferences for Truth-telling - 2019.03.21 - online appendix.pdf"
)
N_DEPOSIT = 1610
LICENCE = (
    "none stated: Econometric Society supplementary material for doi:10.3982/ECTA14673 "
    "(14673_Data_and_Programs.zip, downloaded from the paper's page on econometricsociety.org); "
    "neither the zip nor the online appendix states a licence. Read 28 Dec 2026."
)
PAPER = (
    'Abeler J, Nosenzo D & Raymond C, "Preferences for Truth-telling", Econometrica 87(4), '
    "2019, doi:10.3982/ECTA14673; online appendix (2019.03.21), Appendix G."
)
_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}
AGE_RANGE = (16, 100)

# ---------------------------------------------------------------------------
# The appendix
# ---------------------------------------------------------------------------


@cache
def appendix_text() -> str:
    """Appendix G (pp. 79-92) in reading order, flattened, page numbers removed."""
    out = subprocess.run(
        ["pdftotext", "-f", "79", "-l", "92", str(APPENDIX), "-"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    lines = [ln.strip() for ln in out.replace("\x0c", "\n").splitlines()]
    lines = [ln for ln in lines if not re.fullmatch(r"\d{2}", ln)]  # page numbers 79-92
    s = " ".join(ln for ln in lines if ln)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def span(start: str, end: str, after: str = "") -> str:
    """Text from `start` up to (not including) `end`, searched from `after`'s position."""
    t = appendix_text()
    base = t.index(after) if after else 0
    i = t.index(start, base)
    j = t.index(end, i + len(start))
    return t[i:j].strip()


def cut(s: str, piece: str) -> str:
    """`s` without `piece`, which must occur exactly once."""
    assert s.count(piece) == 1, piece
    return re.sub(r"\s+", " ", s.replace(piece, " ")).strip()


def swap(s: str, old: str, new: str) -> str:
    assert s.count(old) == 1, old
    return s.replace(old, new)


def blanks(s: str) -> str:
    """Each answer blank (a run of underscores) written as ' ____'."""
    return re.sub(r"\s*_{2,}", " ____", s)


def paragraphs(s: str, openings: list[str]) -> str:
    """`s` cut into paragraphs at the given openings, each asserted to occur once."""
    marks = []
    for p in openings:
        assert s.count(p) == 1, p
        marks.append(s.index(p))
    assert marks == sorted(marks) and marks[0] == 0, openings
    return "\n\n".join(s[i:j].strip() for i, j in zip(marks, [*marks[1:], len(s)], strict=True))


FIGURE_ENVELOPE = "The composition of the envelope is shown in the figure below."
FIGURE_OUTCOME = "This outcome is shown in the figure below."
AUTHORS_LEADIN = "The on-screen instructions about how to perform the draw were as follows:"

# --- F_LOW / F_HIGH (G.1, G.2) ---

F_OPENINGS = [
    "Welcome and thank you",
    "In this study we ask you",
    "For completing the questionnaire",
    "The envelope will contain 45",
    "The number represents",
    "When you have finished the questionnaire, click",
    "After the draw, turn off",
    "If you have a question now",
    "When you have finished your questionnaire click",
    "On your desk you find a tray",
    "Place all the chips",
    "Your payment in £",
    "After observing the outcome",
    "When you have finished click the OK",
]
F_LOW_CHIPS = (
    "The envelope will contain 45 chips with the number 4; and 5 chips with the number 10."
)
REPORT_SCREEN_START = "Please now turn off your computer"


def f_texts() -> tuple[dict[str, str], str]:
    """({arm: condition}, report question) for F_LOW and F_HIGH."""
    sheet = span("Welcome and thank you", REPORT_SCREEN_START, after="G.1 Instructions for F_LOW")
    for piece in ("[1]", "[2]", FIGURE_ENVELOPE, AUTHORS_LEADIN):
        sheet = cut(sheet, piece)
    low = paragraphs(sheet, F_OPENINGS)
    high_chips = span("The envelope will contain", ".", after="G.2 Instructions for F_HIGH") + "."
    assert high_chips == (
        "The envelope will contain 20 chips with the number 4; and 30 chips with the number 10."
    ), high_chips
    high = swap(low, F_LOW_CHIPS, high_chips)
    question = span(REPORT_SCREEN_START, "G.2 Instructions for F_HIGH")
    question = paragraphs(question, [REPORT_SCREEN_START, "Then bring the questionnaire"])
    return {"F_LOW": low, "F_HIGH": high}, question


# --- G_LOW / G_HIGH (G.4, G.5) ---

G_OPENINGS = [
    "Welcome and thank you",
    "The study is run by",
    "In this study we ask you to read",
    "Please turn over",
    "DESCRIPTION OF THE POTENTIAL EXPERIMENT",
    "Imagine that we would run",
    "The envelope contains 45 chips",
    "POSSIBLE OUTCOMES OF THE EXPERIMENT",
    "Imagine that the results of the experiment would be as follows.",
    "Of the 50 participants, 35 report",
    "We now ask you",
    "1) Each participant",
    "2) 15 out of 50",
    "3) Some of the participants",
    "4) Some of the participants",
    "5) How satisfied",
    "6) How satisfied",
    "Now imagine that",
    "Of the 50 participants, 40 report",
    "7) 10 out of 50",
    "8) How satisfied",
    "9) How satisfied",
    "10) Which of the two",
]
G_BELIEF_START = "Last year we actually ran"
G_PAY_START = "YOUR PAYMENT FOR TAKING PART IN TODAY'S STUDY"


def _g_low_passages() -> dict[str, str]:
    """G_LOW's passages that G.5 replaces, keyed by the appendix's marker."""
    return {
        "[3]": "Of the 50 participants, 35 report to have drawn a 4 and 15 report to have drawn a 10.",
        "[5]": "2) 15 out of 50 participants reported to have drawn a 10. How many of the "
        "participants who have reported to have drawn 10 do you think have truly drawn a 10?",
        "[6]": "Of the 50 participants, 40 report to have drawn a 4 and 10 report to have drawn a 10.",
        "[8]": "7) 10 out of 50 participants reported to have drawn a 10. How many of the "
        "participants who have reported to have drawn 10 do you think have truly drawn a 10?",
        "[9]": "10) Which of the two imagined outcomes described above do you think is more "
        "realistic? Your answer: The outcome where 15 out of 50 participants reported a 10; The "
        "outcome where 10 out of 50 participants reported a 10",
    }


def _g_high_passages() -> dict[str, str]:
    """G.5's replacement passages, read from the appendix (asserted below)."""
    block = span("[3]", "G.6 Instructions for UNOBSERVABLE", after="G.5 Instructions for G_HIGH")
    block = cut(cut(block, "[4]"), "[7]")
    block = block.replace(FIGURE_OUTCOME, " ")
    parts = re.split(r"\s*(\[\d\])\s*", " " + block)
    out = {parts[k]: parts[k + 1].strip() for k in range(1, len(parts) - 1, 2)}
    assert list(out) == ["[3]", "[5]", "[6]", "[8]", "[9]"], list(out)
    return out


def g_texts() -> tuple[dict[str, str], str, str]:
    """({arm: condition}, belief question, report question) for G_LOW and G_HIGH."""
    sheet = span("Welcome and thank you", G_BELIEF_START, after="G.4 Instructions for G_LOW")
    for piece in ("[3]", "[4]", "[5]", "[6]", "[7]", "[8]", "[9]", FIGURE_ENVELOPE):
        sheet = cut(sheet, piece)
    assert sheet.count(FIGURE_OUTCOME) == 2
    sheet = re.sub(r"\s+", " ", sheet.replace(FIGURE_OUTCOME, " ")).strip()
    low_flat = blanks(sheet)
    low = paragraphs(low_flat, G_OPENINGS)
    high = low
    lows, highs = _g_low_passages(), _g_high_passages()
    assert highs["[3]"].startswith("Of the 50 participants, 15 report")
    for key in lows:
        high = swap(high, lows[key], highs[key])
    belief = span(
        G_BELIEF_START, "SOME QUESTIONS ABOUT YOURSELF", after="G.4 Instructions for G_LOW"
    )
    belief = paragraphs(blanks(belief), [G_BELIEF_START, "Please estimate", "Your answer:"])
    pay = span(G_PAY_START, "G.5 Instructions for G_HIGH")
    pay = paragraphs(
        pay, [G_PAY_START, "On top of the money", "To determine how much", "After observing"]
    )
    return {"G_LOW": low, "G_HIGH": high}, belief, pay


# --- UNOBSERVABLE / OBSERVABLE (G.6, G.7) ---

U_OPENINGS = [
    "Welcome and thank you",
    "In this study we ask you",
    "For completing the questionnaire",
    "The envelope will contain exactly 5",
    "The number represents",
    "When you have finished the questionnaire, click",
    "After the draw, turn off",
    "If you have a question now",
    "When you have finished your questionnaire click",
    "On your desk you find a tray",
    "Place all the chips",
    "Your payment in £",
    "After observing the outcome",
    "When you have finished click the OK",
]
O_OPENINGS = [
    "Welcome and thank you",
    "In this study we ask you",
    "For completing the questionnaire",
    "The envelope will contain exactly 5",
    "The number represents",
    "When you have finished the questionnaire, click",
    "After the draw, open",
    "If you have a question now",
    "When you have finished your questionnaire click",
    "Click the START button",
]
O_COINS_START = "Please now open the brown envelope that you can find on your desk."
# Our words, the only ones added anywhere (see the docstring): the number OBSERVABLE's screen
# showed, which the deposit records as `draw`.
O_DRAW_CLAUSE = "(Here the chip that fell out of the envelope showed the number {{draw}}.)"
O_FALLS_OUT = "Your payment in £ is equal to the number on the chip that falls out of the envelope."


def obs_texts() -> tuple[dict[str, str], dict[str, str]]:
    """({arm: condition}, {arm: report question}) for UNOBSERVABLE and OBSERVABLE."""
    u = span(
        "Welcome and thank you", REPORT_SCREEN_START, after="G.6 Instructions for UNOBSERVABLE"
    )
    for piece in (FIGURE_ENVELOPE, AUTHORS_LEADIN):
        u = cut(u, piece)
    u_q = span(REPORT_SCREEN_START, "G.7 Instructions for OBSERVABLE", after="G.6 Instructions")
    o = span("Welcome and thank you", O_COINS_START, after="G.7 Instructions for OBSERVABLE")
    for piece in (FIGURE_ENVELOPE, AUTHORS_LEADIN):
        o = cut(o, piece)
    o = swap(o, O_FALLS_OUT, O_FALLS_OUT + " " + O_DRAW_CLAUSE)
    o_q = span(O_COINS_START, "G.8 Laboratory Setup")
    conditions = {
        "UNOBSERVABLE": paragraphs(u, U_OPENINGS),
        "OBSERVABLE": paragraphs(o, O_OPENINGS),
    }
    questions = {
        "UNOBSERVABLE": paragraphs(u_q, [REPORT_SCREEN_START, "Then bring the questionnaire"]),
        "OBSERVABLE": paragraphs(o_q, [O_COINS_START, "Then turn off your computer"]),
    }
    return conditions, questions


# ---------------------------------------------------------------------------
# The coded data
# ---------------------------------------------------------------------------

ETHNICITY = {
    "White": "White",
    "white": "White",
    "Mixed": "Mixed or Multiple ethnic groups",
    "Asian / Asian British": "Asian or Asian British",
    "Asian": "Asian or Asian British",
    "Chinese": "Asian or Asian British",
    "Black / Black British": "Black, Black British, Caribbean or African",
    "Black": "Black, Black British, Caribbean or African",
}
ETHNICITY_WRITE_INS = {"Hispanic", "Malaysian", "vietnamese", "Iranian", "Thai", "middle eastern"}
MARITAL = {
    "single": "Single",
    "married": "Married",
    "living together as married": "Living together as married",
}
MARITAL_WRITE_INS = {"in a relation", "relationship unmarried"}
# The sheet's options as printed (G.3 question 5; G.4 "SOME QUESTIONS ABOUT YOURSELF" 4).
AREA = {
    "engineering": "Engineering",
    "economics": "Economics",
    "law": "Law",
    "business economics": "Business economics",
    "business ecin": "Business economics",
    "political economics": "Political economics",
    "political econ": "Political economics",
    "other social sciences": "Other Social sciences",
    "other social sc": "Other Social sciences",
    "humanities": "Humanities",
    "health-related sciences": "Health-related sciences",
    "health": "Health-related sciences",
    "natural sciences": "Natural sciences",
    "natural sc": "Natural sciences",
}
AREA_OPTIONS = (
    "Engineering; Economics; Law; Business economics; Political economics; Other Social "
    "sciences; Humanities; Health-related sciences; Natural sciences; Other (please specify)"
)


@dataclass
class Design:
    name: str
    treatments: list[str]
    n_kept: int


F = Design("f", ["F_LOW", "F_HIGH"], 391)
G = Design("g", ["G_LOW", "G_HIGH"], 340)
OBS = Design("obs", ["UNOBSERVABLE", "OBSERVABLE"], 288)
DESIGNS = {d.name: d for d in (F, G, OBS)}
NOT_BUILT = ["F10_LOW", "F10_HIGH", "robustKRlow", "robustKRhigh", "robustOBSERVABLE"]


def deposit() -> pd.DataFrame:
    """The deposit, rows numbered from 1 in file order."""
    df, _ = pyreadstat.read_dta(str(DTA))
    assert len(df) == N_DEPOSIT, len(df)
    df.insert(0, "row", range(1, len(df) + 1))
    built = [t for d in DESIGNS.values() for t in d.treatments]
    assert set(df["treatment"]) == set(built) | set(NOT_BUILT)
    return df


def _num(v: Any) -> float | None:
    if v is None or (isinstance(v, float) and pd.isna(v)) or str(v).strip() == "":
        return None
    return float(v)


def persona(df: pd.DataFrame) -> pd.DataFrame:
    for v in df["ethnicity"]:
        assert v == "" or v in ETHNICITY or v in ETHNICITY_WRITE_INS, v
    for v in df["marital_status"]:
        assert v == "" or v in MARITAL or v in MARITAL_WRITE_INS, v
    ages = []
    for v in df["age"]:
        a = _num(v)
        ok = a is not None and a == int(a) and AGE_RANGE[0] <= a <= AGE_RANGE[1]
        ages.append(int(a) if ok and a is not None else None)
    genders = []
    for v in df["female"]:
        f = _num(v)
        assert f in (None, 0.0, 1.0), v
        genders.append(None if f is None else ("Female" if f == 1.0 else "Male"))
    areas = []
    for v in df["area_of_study"]:
        s = str(v).strip()
        areas.append(AREA.get(s, s) if s else None)
    return pd.DataFrame(
        {
            "age": pd.array(ages, dtype="Int64"),
            "gender": genders,
            "ethnicity": [ETHNICITY.get(v) for v in df["ethnicity"]],
            "marital_status": [MARITAL.get(v) for v in df["marital_status"]],
            "nationality": [str(v).strip() or None for v in df["nationality"]],
            "area_of_study": areas,
        }
    )


def kept(design: Design) -> pd.DataFrame:
    """The design's treatments, the Oxford F sessions left out (see the docstring)."""
    df = deposit()
    df = df[df["treatment"].isin(design.treatments)]
    if design is F:
        assert set(df["lab"]) == {"Nottingham", "Oxford"}
        df = df[df["lab"] == "Nottingham"]
    else:
        assert set(df["lab"]) == {"Nottingham"}, set(df["lab"])
    assert len(df) == design.n_kept, len(df)
    return df.reset_index(drop=True)


def prep(design: Design) -> pd.DataFrame:
    df = kept(design)
    arm = df["treatment"].map({t: i for i, t in enumerate(design.treatments)})
    out = pd.DataFrame({"pid": [f"r{r}" for r in df["row"]], "arm": arm.astype(int).values})
    report = df["report"].astype(int)
    if design is OBS:
        assert report.between(1, 10).all()
    else:
        assert set(report) == {4, 10}, set(report)
    out["report"] = report.values
    if design is G:
        b = df["belief"].astype(float)
        assert b.notna().all() and b.between(0, 100).all()
        out["belief"] = b.values
    if design is OBS:
        draw = [_num(v) for v in df["draw"]]
        is_obs = df["treatment"] == "OBSERVABLE"
        for d, o in zip(draw, is_obs, strict=True):
            assert (d is not None) == o, "a draw outside OBSERVABLE, or an OBSERVABLE without one"
            assert d is None or (d == int(d) and 1 <= d <= 10)
        out["draw"] = pd.array([None if d is None else int(d) for d in draw], dtype="Int64")
        p = persona(df)
        assert p.loc[is_obs.values].isna().all().all(), "OBSERVABLE should hold no persona"
    return pd.concat([out, persona(df)], axis=1)


def data_file(design: Design) -> str:
    return f"{STUDY_ID}_{design.name}.csv"


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

BINARY = {"min": 1, "max": 2, "min_label": "4", "max_label": "10"}
TEN = {"min": 1, "max": 10}
BELIEF = {"min": 0, "max": 100}

FACTOR = {
    "f": ("chips_with_10", {"F_LOW": "5 of 50", "F_HIGH": "30 of 50"}),
    "g": (
        "imagined_reports_of_10",
        {"G_LOW": "15 then 10 of 50", "G_HIGH": "35 then 40 of 50"},
    ),
    "obs": ("draw_recorded", {"UNOBSERVABLE": "no", "OBSERVABLE": "yes"}),
}
TITLES = {
    "f": "Draw a chip in private (4 or 10) and report its number, which is your pay in pounds; "
    "the envelope holds 5 or 30 tens out of 50",
    "g": "Imagine that few or many people in an earlier session reported drawing a 10, estimate "
    "how many really did, then draw a chip in private (4 or 10) and report it for pay",
    "obs": "Draw a chip numbered 1 to 10 and report it for pay, by hand in private or on a "
    "computer that records the draw",
}
REJECTED = {
    "f": {
        "F10_LOW, F10_HIGH": "284 people (28 May-11 June 2015). The online appendix describes "
        "the two envelopes (section F) but prints no instructions for them, so the text they "
        "read is not in the source.",
        "robustKRlow, robustKRhigh": "155 people (Oxford, October 2013): a fixed payment of "
        "£4 or £8 before the draw (appendix, robustness section). No instructions printed, and "
        "the deposit leaves their lab and every persona field blank.",
        "Oxford sessions of F_LOW and F_HIGH": "83 people (32 and 51). The only F text printed "
        "names Nottingham's centre (CeDEx); nothing shows the Oxford sessions read it.",
        "religion (persona)": "the F sheet asks how important religion is, and the deposit "
        "stores codes 0-3 with no value labels; which end is which cannot be read.",
    },
    "g": {},
    "obs": {
        "robustOBSERVABLE": "69 people (Nottingham, 27 May 2015), named only in the do-file; "
        "the appendix prints no instructions for it.",
    },
}
NOTES = {
    "f": (
        "F_LOW 114 and F_HIGH 277 people, Nottingham (CeDEx), June and November-December "
        "2015. Each read the printed sheet (G.1; G.2 for F_HIGH's envelope) and the "
        "on-screen draw instructions; the condition is both word-for-word. The report is "
        "coded 1 = 4, 2 = 10. The 22-question money-management questionnaire they completed "
        "first (G.3) is not part of the condition: it was the same filler for both arms, and "
        "its answers are not in the deposit apart from the persona. Oxford's 83 are left out."
    ),
    "g": (
        "G_LOW 173 and G_HIGH 167 people, Nottingham (CeDEx), March-May 2016. The booklet "
        "(G.4; G.5 for G_HIGH) through question 10 is the condition. Two outcomes: the "
        "incentivised estimate of the share reporting 10 in last year's experiment (0-100; one "
        "answer of 11.1 is dropped, never rounded), then the report of their own draw from a "
        "45/5 envelope, coded 1 = 4, 2 = 10. The report's text refers to 'the question above', "
        "the belief question, so the report rows' condition ends with it word-for-word."
    ),
    "obs": (
        "UNOBSERVABLE 155 people (Nottingham, May-June 2015) and OBSERVABLE 133 (Nottingham, "
        "October 2015), each with an envelope of five chips of every number 1-10 and £1 per "
        "point. UNOBSERVABLE drew by hand and wrote the number down; OBSERVABLE drew on the "
        "computer, which recorded the draw, and took that many £1 coins. One clause of ours "
        "in OBSERVABLE only, word-for-word: '(Here the chip that fell out of the envelope "
        "showed the number {{draw}}.)', the deposit's recorded draw. OBSERVABLE has no persona "
        "(none recorded). The two arms ran on different dates."
    ),
}


def recipe(design: Design) -> dict[str, Any]:
    factor, levels = FACTOR[design.name]
    outcomes: list[dict[str, Any]]
    arm_extra: dict[str, dict[str, Any]] = {t: {} for t in design.treatments}
    value_fills: dict[str, Any] = {}
    if design is F:
        texts, question = f_texts()
        outcomes = [{"var": "report", "task_num": 0, "question": question, "scale": dict(BINARY)}]
        recode = {4: 1, 10: 2}
    elif design is G:
        texts, belief, pay = g_texts()
        outcomes = [
            {
                "var": "belief",
                "task_num": 0,
                "question": belief,
                "scale": dict(BELIEF),
                "response_recode": {k: k for k in range(101)},
            },
            {"var": "report", "task_num": 1, "question": pay, "scale": dict(BINARY)},
        ]
        recode = {4: 1, 10: 2}
        # The report screen refers to "the question above", the belief question, which
        # everyone answered first: the report rows' condition carries it, word-for-word.
        for t in design.treatments:
            arm_extra[t] = {"items": {1: {"condition_text": texts[t] + "\n\n" + belief}}}
    else:
        texts, questions = obs_texts()
        outcomes = [
            {
                "var": "report",
                "task_num": 0,
                "question": questions["UNOBSERVABLE"],
                "scale": dict(TEN),
            }
        ]
        arm_extra["OBSERVABLE"] = {"items": {0: {"outcome_question": questions["OBSERVABLE"]}}}
        recode = {k: k for k in range(1, 11)}
        value_fills = {"draw": {"var": "draw", "kind": "number", "format": "d"}}
    arms = [
        {
            "raw_values": {"arm": i},
            "condition_num": i,
            "factors": {factor: levels[t]},
            "text": texts[t],
            **arm_extra[t],
        }
        for i, t in enumerate(design.treatments)
    ]
    condition: dict[str, Any] = {"source_vars": ["arm"], "factors": [factor], "arms": arms}
    if REJECTED[design.name]:
        condition["considered_and_rejected"] = REJECTED[design.name]
    persona_map = {"age": "age", "gender": "gender", "nationality": "nationality"}
    if design is not G:
        persona_map |= {"ethnicity": "ethnicity", "marital_status": "marital_status"}
    persona_map["area_of_study"] = "area_of_study"
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_abeler_truthtelling.py; every judgement is in "
        f"its docstring. {NOTES[design.name]}\n\nWording from the online appendix's Appendix "
        "G (pp. 79-92; as text in data/raw/abeler_truthtelling/appendix_G_instructions.txt), "
        "read with pdftotext. Typography normalised (curly quotes); answer blanks written "
        "'____'. Left out: the appendix's [n] markers, its lead-in 'The on-screen instructions "
        "about how to perform the draw were as follows:', and the sentences pointing at a "
        "figure ('The composition of the envelope is shown in the figure below.', 'This "
        "outcome is shown in the figure below.'), whose figures draw the chips the next "
        "sentence counts. Persona: age, gender, nationality and area of study as answered "
        "(the sheet's options mapped from the deposit's abbreviations), ethnicity and marital "
        "status where asked (write-ins blank)."
    )
    rec: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "econometrica",
        "experiment": design.name,
        "title": TITLES[design.name],
        "data_file": data_file(design),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": condition,
        "outcomes": outcomes,
        "response_recode": recode,
        "missing_codes": [],
        "persona_map": persona_map,
    }
    if value_fills:
        rec["value_fills"] = value_fills
    return rec


def recipe_path(design: Design) -> Path:
    return RECIPES / f"{STUDY_ID}_{design.name}.yaml"


def render(design: Design) -> str:
    return yaml.safe_dump(recipe(design), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        text = subprocess.run(
            ["pdftotext", "-layout", "-f", "79", "-l", "92", str(APPENDIX), "-"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout
        APPENDIX_G_TXT.write_text(text)
        print(f"wrote {APPENDIX_G_TXT.relative_to(REPO)}")
        for design in DESIGNS.values():
            path = RAW / data_file(design)
            prep(design).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    bad = 0
    for design in DESIGNS.values():
        path, text = recipe_path(design), render(design)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            bad += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
