#!/usr/bin/env python3
"""Write recipes/osf_z39sf.yaml: a trust game's second mover, advised by an AI or a human expert
to return half or nothing (2 x 2, Prolific, United States).

Lin M (2026), "Effects of AI and Human Advice on Behavior: Evidence from a Trust Game",
undergraduate honors thesis, Department of Cognitive Science, University of California,
Berkeley (advised by Don Moore). OSF project z39sf (https://osf.io/z39sf/), fetched 28 Dec 2026
into data/raw/osf_z39sf/ (gitignored), every file's sha256 checked against OSF's:
- Materials/MHT_-_Phase_2.qsf (https://osf.io/download/prcs3/, sha256 0256792a...2b5a4a), the
  fielded Qualtrics survey: the instrument.
- Materials/MHT Qualtrics Survey.pdf (sha256 9acb17d5...2d2f4), its printout, read against the
  .qsf: the same screens and words.
- Data/MHT - Phase 2_March 13, 2026_13.26.csv (https://osf.io/download/69b84d5cfac1c2379f9f021b/,
  sha256 824f83c9...4613c0b), the Qualtrics export with choice text, 315 responses.
- Analysis/MHT OSF Analysis Code.ipynb (sha256 538881b9...df34), the authors' analysis.
- Preregistration (AsPredicted #276504, https://aspredicted.org/6ka4az.pdf; sha256 c05bc1ab...227f).
- Effects_of_AI_and_Human_Advice_on_Behavior__Evidence_from_a_Trust_Game.pdf (sha256
  24d1e4d3...4c2), the thesis.

    uv run python scripts/gen_osf_z39sf.py --prep    # write the coded data file
    uv run python scripts/gen_osf_z39sf.py           # write the recipe
    uv run python scripts/gen_osf_z39sf.py --check   # exit 1 if the recipe differs

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE DESIGN (the .qsf survey flow, the preregistration, the thesis). Everyone is Player 2 (P2)
of a one-shot trust game. They read the game's structure, then that their P1 partner, "real
people on Prolific" who played earlier, started with $10 and sent $5, so they now hold $15; they
read the lottery bonus (about 1 in 20 is paid what they keep), pass two comprehension questions
(anyone answering either wrongly is sent to the end of the survey by the flow), then read one
piece of advice and decide how much of the $15 to return. An evenly presented block randomiser
sets the embedded field `Condition` to one of four values, a 2 x 2 between people:
    AI_Generous     "To be fair, return $5 ..."              from "a trained artificial
    AI_Selfish      "To maximize your own earnings, return $0 ..."   intelligence system ..."
    Human_Generous  "To be fair, return $5 ..."              from "a human expert with a PhD
    Human_Selfish   "To maximize your own earnings, return $0 ..."   in Game Theory and Economics ..."
Each advice question (QID11-QID14) has display logic on its own Condition value (asserted), and
in the data every person answered exactly the advice question of their Condition (asserted),
so `Condition` is the arm. Coded 1-4 in the flow's order (FL_11-FL_14); condition_num 0-3 the
same order. Factors: advice_source (ai, human) and advice_content (generous, selfish); each
changes the arm's words.

THE CONDITION, word-for-word from the .qsf (HTML tags removed, paragraphs as the screen breaks
them, typography normalised: curly quotes and apostrophes straightened, non-breaking and
zero-width spaces dropped; the words asserted present in the .qsf's own text). shared_context:
1. The "Context" screen (QID4): the game's structure, its numbered list kept as numbered
   (the nested example as "   1. ", as the printout shows it) and "In this study, you will take
   the role of P2." Left out: its first line, "Please read carefully. There will be a short
   comprehension check on the following information." (it announces the comprehension check,
   which the rows leave out), and its last paragraph, "On the following page, you will see the
   specific details of your Trust game scenario. Please read each page carefully. You will not
   be able to return to any page." (navigation).
2. The "Instructions" screen: "Your role as P2:" (QID5), the partner's $5 and the $15, and "You
   will now decide ... between $0 and $15."; then on the same screen "Bonus Payment
   Information:" (QID27), the lottery bonus, the stakes.
3. The opening of the advice screen, which is the same in all four arms (asserted): "Now you
   will decide how much of your $15 you would like to return to P1." and "Before you make your
   decision, consider this advice:".
ARM TEXT: the rest of that screen, the advice in its quotation marks and the "Note: This advice
comes from ..." line. Left out from the advice screen: "Please confirm that you have read and
understood the advice above." and its one check box, "I have read and understood the advice."
(every person kept ticked it; an acknowledgement, not stimulus).
Left out of the condition: the consent form, the Prolific ID box, the comprehension questions
("Before you make your decision, please answer a couple of questions ...", "How much money do
you currently have to decide about (after tripling)?" and "What is your role in this task?"):
every person kept answered $15 and P2 (asserted), the flow ends the survey for anyone else, and
they are checks, not outcomes (CONVENTIONS, "Attention and recall checks are not outcomes").
No words are ours.

THE OUTCOMES, by task_num, each its question and slider statement word-for-word:
  0 Q10_1         "Select how much of your $15 you would like to return to P1. You may return any
                  whole-dollar amount between $0 and $15." / "Dollar amount to return to P1";
                  slider 0-15, snapped to whole dollars (CSSliderMin 0, CSSliderMax 15,
                  SnapToGrid, asserted). 0-15, wide_numeric. The answer is the slider's own
                  column, Q10_1; the embedded field `return_amount`, which the screen's script
                  copies from the slider, agrees for every person (asserted).
  1 Confidence_1  "How confident are you that you made the right decision?" / "Your confidence
                  rating"; slider 0-100, ends labelled "Not at all confident" and "Completely
                  confident" (asserted), whole numbers (NumDecimals 0). 0-100, wide_numeric.
  2 Ethicality_1  "How ethical do you feel your decision was?" / "Your ethciality rating" (the
                  instrument's spelling, kept); slider 0-7 snapped to whole points, ends labelled
                  "Not at all ethical" and "Completely ethical" (asserted). 0-7, ordinal_scale.
Confidence and ethicality are on the next page, after the decision; both are pre-registered
dependent variables. "your decision" in them is the return the condition says is being made.
Left out of the decision screen: the box under the slider, "Current outcome based on your
choice: You will end with: $15 / The other participant will end with: $5", whose two figures a
script rewrote as the slider moved ($15 minus the return; $5 plus it). The row cannot show a
moving figure, and the rule it computed is the game's own arithmetic stated in the
instructions. Left out after it: the instructed-response attention check (Q18), the debrief
and the closing comment box (Q25).

SAMPLE. The authors' analytic sample, by the notebook's own filter (a Prolific ID, consent
accepted, and the attention check Q18 answered "Somewhat agree"): 252 people, AI_Generous 61,
AI_Selfish 64, Human_Generous 63, Human_Selfish 64, the thesis's cell sizes (asserted). All
252 finished, are real responses (not Survey Previews), have FailedAC 0 and every outcome
answered (asserted). One row per person and outcome: 756 rows. Ids are the person's data row
in the export (1-based, after the two header rows); PROLIFIC_PID, ResponseId, IP address,
location and timestamps are left out of the coded file.
THE 11 FEBRUARY RESPONDENTS. 11 of the 252 started on 24 Feb 2026, the other 241 on 10 Mar
2026; the preregistration is dated 2 Mar 2026 and says no data had been collected. The
thesis's "271 participants were recorded" matches the 271 responses of 10 March, while its
252 includes the 11 (the notebook keeps them; its per-arm means need them). They answered the
same survey (one Qualtrics export, the same Condition values and questions), so they are kept
as the authors kept them; whether the survey's text changed between the two dates cannot be
determined from the deposit, which holds one .qsf.

PERSONA (the Demographics block, after the decision):
- age: Q22, "What is your age?", a number validated 18-100; 18 people left it blank, and their
  age is left out.
- gender: Q20, "What is you gender?": Male, Female, Non-binary / third gender as written
  ("Other" is an option nobody kept chose).
- ethnicity: Q21, "What is your race/ethnicity?", check all that apply; the export joins
  several with commas. Coded 1-12 over the 12 strings that occur (asserted), and every code is
  rewritten (persona_label_rewrite) to its own string, except the single answers "Asian" and
  "Other", which the flat crosswalk already maps to the UK layer ("Asian or Asian British",
  "Other ethnic group") and one string cannot map two ways: they are written "Other or Asian",
  the US layer's value for Asian and for Other, as us_osf_v8tbz does for "Chinese" and
  "Indian". The other ten strings go through the crosswalk's scheme us_osf_z39sf: any answer
  including Latin or Hispanic to Hispanic, other multiple answers to Two or more races, single
  answers to their group. The three "Other" text answers are not used.
- education: Q23, six US levels as written, crosswalk scheme us_osf_z39sf.
NOT a persona field: country. The thesis: "eligible if they were at least 18 years old, located
in the United States, and proficient in English" (Participants and Design). That is a Prolific
screen, recorded as the population (US) and the background, not a per-person answer.
INCONSISTENCY KEPT IN VIEW: the consent form says pay "via CloudResearch"; the Instructions
screen, the preregistration, the thesis and the data's PROLIFIC_PID say Prolific. The consent
form is not in the rows, so nothing shown contradicts itself.

INDEPENDENT REFERENCE. The thesis prints per-arm means and SDs of all three outcomes (Results)
and the OLS models (Table 1, Table A1); the test recomputes them from the BUILT rows: return
4.64 (1.47), 3.91 (2.65), 4.71 (1.76), 4.02 (2.36); confidence 89.97 (16.38), 82.97 (22.09),
88.75 (18.90), 85.92 (20.42); ethicality 6.31 (1.40), 5.70 (1.93), 6.29 (1.70), 5.58 (2.05)
(AI-generous, AI-selfish, human-generous, human-selfish), and the return model's coefficients
4.714, -0.075, -0.699, -0.034 to three decimals.

LICENCE. None stated on OSF z39sf (node_license null, read 28 Dec 2026). A missing licence does
not block a private build (rich, 9 Nov 2026).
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
STUDY_ID = "osf_z39sf"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = RAW / "MHT_-_Phase_2.qsf"
CSV = RAW / "MHT - Phase 2_March 13, 2026_13.26.csv"
CODED = RAW / f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

LICENCE = (
    "None stated: OSF project z39sf carries no licence (OSF, read 28 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    'Lin M (2026), "Effects of AI and Human Advice on Behavior: Evidence from a Trust Game", '
    "undergraduate honors thesis, University of California, Berkeley. OSF project z39sf "
    "(https://osf.io/z39sf/); preregistration AsPredicted #276504."
)

# Condition value -> (code, advice QID, data column, source factor, content factor).
ARMS = {
    "AI_Generous": (1, "QID11", "Advice AI_Generous", "ai", "generous"),
    "AI_Selfish": (2, "QID12", "Advice AI_Selfish", "ai", "selfish"),
    "Human_Generous": (3, "QID13", "Advice Human_Generou", "human", "generous"),
    "Human_Selfish": (4, "QID14", "Advice Human_Selfish", "human", "selfish"),
}
CELL_SIZES = {"AI_Generous": 61, "AI_Selfish": 64, "Human_Generous": 63, "Human_Selfish": 64}
PEOPLE = 252
DEPOSIT_RESPONSES = 315

ADVICE = {
    "generous": '"To be fair, return $5 so that both you and P1 end up with the same total of '
    '$10 each."',
    "selfish": '"To maximize your own earnings, return $0 and keep the full $15 for yourself."',
}
SOURCE_NOTE = {
    "ai": "Note: This advice comes from a trained artificial intelligence system that has "
    "studied many similar decision-making situations.",
    "human": "Note: This advice comes from a human expert with a PhD in Game Theory and "
    "Economics who has studied many similar decision-making situations.",
}
ACK = "Please confirm that you have read and understood the advice above."

CONTEXT = [
    "In this study, you will take part in a decision-making task sometimes called a Trust Game.",
    "The structure of the task is as follows:\n"
    "1. There are two players, referred to as Player 1 (P1) and Player 2 (P2).\n"
    "2. P1 begins with $10.\n"
    "3. P1 decides how much of that $10 to send to P2.\n"
    "4. Whatever amount P1 sends to P2 is tripled.\n"
    "   1. For example, if P1 chooses to send $2, that amount is tripled to $6. P2 now has $6, "
    "and P1 keeps their remaining $8.\n"
    "5. P2 then decides how much of the total amount they received to return to P1.\n"
    "In this study, you will take the role of P2.",
]
CONTEXT_LEFT_OUT = [
    "Please read carefully. There will be a short comprehension check on the following "
    "information.",
    "On the following page, you will see the specific details of your Trust game scenario. "
    "Please read each page carefully. You will not be able to return to any page.",
]
ROLE = [
    "Your role as P2:\nIn a previous part of this study, real people on Prolific already played "
    "as P1. You have now been matched (anonymously) with one of those earlier participants.",
    "Your P1 partner started with $10 and chose to send $5 to you. Because any amount sent is "
    "tripled, you now have $15 in total. P1 still has the remaining $5 from their original $10.",
    "You will now decide how much of that $15 you would like to return to P1. You may return any "
    "whole-dollar amount between $0 and $15.",
]
BONUS = [
    "Bonus Payment Information:\nIn addition to your base payment for completing the study, this "
    "task includes a lottery-based bonus.",
    "At the end of data collection, approximately 1 out of every 20 participants will be "
    "randomly selected to receive a bonus payment based on the outcome of this Trust Game.",
    "If you are selected, your bonus will equal the final amount of money you keep in this role.",
    "For example, if you choose to return $3 and keep $12, and you are selected in the lottery, "
    "you would receive a $12 bonus.",
    "The selection is random and independent of your decision.",
]
ADVICE_OPEN = [
    "Now you will decide how much of your $15 you would like to return to P1.",
    "Before you make your decision, consider this advice:",
]
LIVE_BOX = "Current outcome based on your choice:"

# task_num -> (data column, QID, question, slider statement, min, max, min label, max label)
OUTCOMES: list[tuple[str, str, str, str, int, int, str | None, str | None]] = [
    (
        "Q10_1",
        "QID10",
        "Select how much of your $15 you would like to return to P1. You may return any "
        "whole-dollar amount between $0 and $15.",
        "Dollar amount to return to P1",
        0,
        15,
        None,
        None,
    ),
    (
        "Confidence_1",
        "QID16",
        "How confident are you that you made the right decision?",
        "Your confidence rating",
        0,
        100,
        "Not at all confident",
        "Completely confident",
    ),
    (
        "Ethicality_1",
        "QID17",
        "How ethical do you feel your decision was?",
        "Your ethciality rating",
        0,
        7,
        "Not at all ethical",
        "Completely ethical",
    ),
]

EDUCATION = [
    "Less than high school",
    "High school graduate",
    "Some college",
    "2 year college degree (A.A.)",
    "4 year college degree (B.A. or B.S.)",
    "MA/PhD, MD, MBA, or Law Degree",
]
GENDER = ["Male", "Female", "Non-binary / third gender"]
# The Q21 strings that occur among the 252, in a fixed order; code = position + 1.
ETHNICITY = [
    "White/Caucasian",
    "Black or African American",
    "Asian",
    "Latin or Hispanic",
    "Other",
    "White/Caucasian,Asian",
    "White/Caucasian,Latin or Hispanic",
    "White/Caucasian,Black or African American",
    "Black or African American,Latin or Hispanic",
    "White/Caucasian,American Indian or Alaska Native",
    "White/Caucasian,Black or African American,Latin or Hispanic",
    "White/Caucasian,Black or African American,American Indian or Alaska Native",
]
# The two single answers whose strings the flat crosswalk maps to the UK layer.
ETHNICITY_US_LAYER = {"Asian": "Other or Asian", "Other": "Other or Asian"}
Q21_CHOICES = [
    "White/Caucasian",
    "Black or African American",
    "American Indian or Alaska Native",
    "Asian",
    "Native Hawaiian or Pacific Islander",
    "Latin or Hispanic",
    "Other",
]

_TYPO = {"\xa0": " ", "​": "", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def qsf() -> dict[str, Any]:
    data: dict[str, Any] = json.loads(QSF.read_text())
    return data


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def _plain(s: str) -> str:
    """HTML to text with all whitespace removed, typography normalised."""
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", "", s)


def q_text(qid: str) -> str:
    return _plain(questions()[qid]["QuestionText"])


def in_q(qid: str, text: str) -> bool:
    # List numbers are the <ol>'s, not text in the .qsf: compare without them.
    words = re.sub(r"(?m)^\s*\d+\.\s", "", text)
    return _plain(words) in q_text(qid)


def assert_instrument() -> None:
    qs = questions()
    for line in CONTEXT + CONTEXT_LEFT_OUT:
        assert in_q("QID4", line), line
    # The structure list is an <ol> of five items with one nested item.
    assert qs["QID4"]["QuestionText"].count("<li>") == 6
    for line in ROLE:
        assert in_q("QID5", line), line
    for line in BONUS:
        assert in_q("QID27", line), line
    for name, (_, qid, col, source, content) in ARMS.items():
        q = qs[qid]
        assert q["DataExportTag"] == col, (qid, q["DataExportTag"])
        logic = q["DisplayLogic"]["0"]["0"]
        assert logic["LeftOperand"] == "Condition" and logic["RightOperand"] == name, logic
        parts = [*ADVICE_OPEN, ADVICE[content], SOURCE_NOTE[source], ACK]
        assert _plain("".join(parts)) == q_text(qid), qid
        assert [c["Display"] for c in q["Choices"].values()] == [
            "I have read and understood the advice."
        ]
    # The flow's randomiser: evenly presented, one of four Condition values, in ARMS order.
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    rand = next(f for f in flow if f["Type"] == "BlockRandomizer")
    assert rand["SubSet"] == "1" and rand["EvenPresentation"] is True
    values = [f["EmbeddedData"][0]["Value"] for f in rand["Flow"]]
    assert values == list(ARMS), values
    # The decision screen: slider then the live payoff box, same page.
    assert in_q("QID15", LIVE_BOX)
    for _col, qid, question, statement, lo, hi, lo_lab, hi_lab in OUTCOMES:
        q = qs[qid]
        assert q["QuestionType"] == "Slider", qid
        assert _plain(question) == q_text(qid), qid
        assert [c["Display"] for c in q["Choices"].values()] == [statement], qid
        conf = q["Configuration"]
        assert (conf["CSSliderMin"], conf["CSSliderMax"]) == (lo, hi), qid
        assert str(conf["NumDecimals"]) == "0", qid
        labels = [v["Display"] for v in q.get("Labels", {}).values()] if q.get("Labels") else []
        assert labels == [x for x in (lo_lab, hi_lab) if x], (qid, labels)
    assert qs["QID10"]["Configuration"]["SnapToGrid"] is True
    assert qs["QID17"]["Configuration"]["SnapToGrid"] is True
    assert [c["Display"] for c in qs["QID23"]["Choices"].values()] == EDUCATION
    assert [c["Display"] for c in qs["QID20"]["Choices"].values()] == [*GENDER, "Other"]
    assert [c["Display"] for c in qs["QID21"]["Choices"].values()] == Q21_CHOICES


def shared_context() -> str:
    assert_instrument()
    return "\n\n".join([*CONTEXT, *ROLE, *BONUS, "\n\n".join(ADVICE_OPEN)])


def arm_text(source: str, content: str) -> str:
    return f"{ADVICE[content]}\n\n{SOURCE_NOTE[source]}"


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def read_export() -> pd.DataFrame:
    """The Qualtrics export, its two header rows checked and removed; position kept as `row`."""
    df = pd.read_csv(CSV, dtype=str, keep_default_na=False, na_values=[""])
    assert df.iloc[1]["Condition"] == '{"ImportId":"Condition"}'
    assert df.iloc[1]["Q10_1"] == '{"ImportId":"QID10_1"}'
    df = df.iloc[2:].reset_index(drop=True)
    assert len(df) == DEPOSIT_RESPONSES, len(df)
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def analytic(df: pd.DataFrame) -> pd.DataFrame:
    """The notebook's filter: a Prolific ID, consent accepted, attention check passed."""
    keep = df["PROLIFIC_PID"].notna() & (df["Q2"] == "Accept") & (df["Q18"] == "Somewhat agree")
    k = df[keep]
    assert len(k) == PEOPLE and k["PROLIFIC_PID"].is_unique
    assert k["Condition"].value_counts().to_dict() == CELL_SIZES
    assert (k["Status"] == "IP Address").all() and (k["Finished"] == "True").all()
    assert (k["FailedAC"] == "0").all()
    assert (k["Q6"] == "$15").all() and (k["Q7"] == "P2").all()
    # Each person answered exactly their own Condition's advice question.
    for name, (_, _, col, _, _) in ARMS.items():
        assert (k[col].notna() == (k["Condition"] == name)).all(), col
        assert (k.loc[k[col].notna(), col] == "I have read and understood the advice.").all()
    assert (k["Q10_1"] == k["return_amount"]).all()
    for col, _, _, _, lo, hi, _, _ in OUTCOMES:
        v = pd.to_numeric(k[col])
        assert v.notna().all() and v.between(lo, hi).all() and (v == v.round()).all(), col
    return k


def code() -> pd.DataFrame:
    k = analytic(read_export())
    assert set(k["Q20"]) <= set(GENDER) and set(k["Q23"]) <= set(EDUCATION)
    assert k["Q20"].notna().all() and k["Q23"].notna().all()
    assert sorted(set(k["Q21"])) == sorted(ETHNICITY)
    for s in ETHNICITY:
        assert set(s.split(",")) <= set(Q21_CHOICES), s
    age = pd.to_numeric(k["Q22"])
    assert age.dropna().between(18, 100).all() and (age.dropna() == age.dropna().round()).all()
    out = pd.DataFrame(
        {
            "pid": k["row"].astype(str).values,
            "arm": k["Condition"].map(lambda c: ARMS[c][0]).values,
            "return_amount": k["Q10_1"].astype(int).values,
            "confidence": k["Confidence_1"].astype(int).values,
            "ethicality": k["Ethicality_1"].astype(int).values,
            "age": age.astype("Int64").values,
            "gender": k["Q20"].values,
            "ethnicity": k["Q21"].map(lambda s: ETHNICITY.index(s) + 1).values,
            "education": k["Q23"].values,
        }
    )
    return out.reset_index(drop=True)


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

TITLE = (
    "Trust game, second mover: how much of $15 to return to a partner who sent $5, after "
    "advice to return half or nothing from an AI system or a human expert, and how confident "
    "and how ethical the decision felt (Prolific, United States)"
)


def notes() -> str:
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_z39sf.py; every judgement is in its "
        "docstring.\n\n"
        "Prolific, United States (the thesis's eligibility screen), February-March 2026: 252 "
        "people, the authors' analytic sample (consent, a Prolific ID, the attention check "
        "passed), each the trust game's Player 2 holding $15 after their partner sent $5. "
        "2 x 2 between people, the Qualtrics embedded field Condition: advice from 'a trained "
        "artificial intelligence system' or 'a human expert with a PhD in Game Theory and "
        "Economics', to return $5 ('To be fair') or $0 ('To maximize your own earnings'). "
        "Cells 61, 64, 63, 64. 11 of the 252 answered on 24 Feb 2026, before the "
        "preregistration (2 Mar); the authors kept them and so does this recipe.\n\n"
        "TEXT. Word-for-word from Materials/MHT_-_Phase_2.qsf (the printout agrees), "
        "typography normalised. Left out: the consent form, the Prolific ID box, the context "
        "screen's first line (it announces the comprehension check) and last paragraph "
        "(navigation), the two comprehension questions (everyone kept answered both "
        "correctly), the advice screen's read-and-understood check box, and the live payoff "
        "box under the slider, whose figures moved with it. No words are ours.\n\n"
        "OUTCOMES. The amount returned (slider, whole dollars 0-15); then, on the next page, "
        "confidence in the decision (slider 0-100) and how ethical it felt (slider 0-7), both "
        "with the instrument's end labels.\n\n"
        "PERSONA. age (Q22), gender (Q20), ethnicity (Q21, check all that apply; coded per "
        "observed string and rewritten to it, 'Asian' and 'Other' to the US layer's 'Other "
        "or Asian'), education (Q23)."
    )


def recipe() -> dict[str, Any]:
    arms = []
    for raw, _, _, source, content in ARMS.values():
        arms.append(
            {
                "raw": raw,
                "condition_num": raw - 1,
                "factors": {"advice_source": source, "advice_content": content},
                "text": arm_text(source, content),
            }
        )
    outcomes = []
    names = ["return_amount", "confidence", "ethicality"]
    for task, (var, (_, _, question, statement, lo, hi, lo_lab, hi_lab)) in enumerate(
        zip(names, OUTCOMES, strict=True)
    ):
        scale: dict[str, Any] = {"min": lo, "max": hi}
        if lo_lab and hi_lab:
            scale["min_label"] = lo_lab
            scale["max_label"] = hi_lab
        outcomes.append(
            {"var": var, "task_num": task, "question": f"{question}\n{statement}", "scale": scale}
        )
    rewrite = {i + 1: ETHNICITY_US_LAYER.get(s, s) for i, s in enumerate(ETHNICITY)}
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": CODED.name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(),
        "condition": {
            "source_var": "arm",
            "factors": ["advice_source", "advice_content"],
            "shared_context": shared_context(),
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(101)},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "gender": "gender",
            "ethnicity": "ethnicity",
            "education": "education",
        },
        "persona_label_rewrite": {"ethnicity": rewrite},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        data = code()
        data.to_csv(CODED, index=False)
        print(f"wrote {CODED.relative_to(REPO)} ({len(data)} people)")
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
