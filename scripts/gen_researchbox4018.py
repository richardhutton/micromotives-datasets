#!/usr/bin/env python3
"""Write recipes/researchbox4018_*.yaml: cash versus card and the pain of paying (2 recipes).

ResearchBox 4018, "A Mega-Replication of the Effect of Cash versus Card Payment on Pain of
Paying" (https://researchbox.org/4018), mirrored on Zenodo as record 21854459,
ResearchBox_4018.zip (zipped 8 Aug 2026; 282 files). CC BY 4.0 (the Zenodo record's licence,
cc-by-4.0, and ResearchBox's terms for every box). Authors anonymous in the
pre-registrations; the consent screen names Dr. Christopher Bechler, University of Notre
Dame. US adults online (the consent screen: "an adult residing in the United States"),
December 2022 (the data's StartDate). Dollars kept as the source has them.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE BOX. 13 studies (1.1-1.7, 2.1-2.6) and 14 pilots, one .qsf, one data file and one
AsPredicted pre-registration each. In every one a person is told they will pay by cash, or by
card, and then bids for or chooses products; afterwards they rate how spending felt (the
"smiley face measure from Thomas et al. 2011", thomas_POP1). Payment habits (Pay_Freq) and
demographics come last.

WHAT IS BUILT. The two studies whose stimulus is words alone:
- study1_1: an upscale steak house dinner certificate worth up to $175, paid for by cash or by
  credit card if the person wins; one bid, then pain of paying. 1,606 people.
- study1_3: three Starbucks cards (bid at most $10 each), paid for by cash or by debit card;
  three bids, then pain of paying. 1,606 people (the deposit's 1,617 less 11 with no
  assignment, see EXCLUSIONS).
The stim_1 PNGs filed with these two studies are screenshots of the instructions' own text
(read: the same words as the .qsf), not pictures anyone was shown as a stimulus.

WHAT IS NOT BUILT, AND WHY.
- Studies 1.2, 1.4, 1.5, 1.6 and 2.1-2.6: each product is a PICTURE (the .qsf's choices and
  loop fields are <img> tags; the stim PNGs show a photograph, a name and a price, e.g.
  "Leather Gloves, Price: $22"). Picture studies go to the image list, not the text set.
- Study 1.7: in-lab at several universities (pre-registration: "across our universities").
  The bid screen lists three gift cards and the third differs between the deposited .qsf
  ("A Biggby Coffee gift card ($5)") and the deposited survey PDF ("A Coupa Cafe gift card
  ($5)"). The file pools at least three fielded versions (271 rows with FL_49_DO, 411 without,
  45 with a `student` question neither document contains), and nothing in a row says which
  list that person saw. The condition would have to name item C, so it cannot be written
  for any row. Failed, not guessed.
- The 14 pilots: not built here. Pilots 2 (a dinner certificate) and 9 (three cafe cards) are
  words-only and could be built the same way; the rest show pictures.

THE ASSIGNMENT. A BlockRandomizer (SubSet 1, EvenPresentation) sets embedded data: `cond`
and its siblings carry the arm's words, written into the screens with ${e://Field/...}. The
deposit records each person's fields, so the arm is `cond` (1 cash, 2 card) and every other
fill is asserted equal, row by row, to the randomizer's value for that arm; FL_49_DO (which
branch the randomizer took) is asserted to agree. The words a person read are therefore the
.qsf's text with that arm's fills put in, which is what each condition is. Jev
(scripts/recipe_prep.py) was NOT run: it is a paid call and this build had no approval for
one. The assignment is an embedded-data field the .qsf's randomizer itself writes, read in
code; the persona fields are the three demographic questions, read in code. Recorded so a
reviewer can ask for the run.

THE SCREENS, read through the flow by QuestionID (export tags repeat in these files: Q38,
Q15 and Q53 each name more than one question, so a lookup by tag reads the wrong one).
- study1_1. The consent block (an information box, a zip code "to determine whether you
  qualify", a loading picture, "you are located close to one of the upscale steak houses that
  we are partnered with", the consent form) is screening and consent, not built. Then
  Experiment_Set_Up: QID199 (information about the study, the bid "in cash" or "with your
  credit card", one winner) and QID177 (the certificate, the procedure, "we will need
  payment in cash" or "in a credit card"). These two screens are the condition,
  word-for-word, one blank line between them. Then a reprint of QID177 (QID208, asserted
  identical after its "(Information reprinted for reference)" heading) with three
  comprehension questions, a thank-you page, and the bid page (another identical reprint,
  QID210, and bid_A). The comprehension questions are checks on the instructions and are
  not outcomes; every kept person answered all three correctly (asserted: 2, 2 and 4). The
  bid's question is bid_A's own text.
- study1_3. QID39 (information about the study: bids "in cash" or "via debit card" for items
  at Starbucks, maximum $10; three winners get "$10 in cash" or "$10 via debit card" to pay
  with) and QID177 (the three items A, B and C, the procedure, "The buyer pays for the item
  with cash" or "with a debit card"). Then a reprint (QID223) with a practice question and
  two comprehension questions (checks, not outcomes; every kept person answered both
  correctly, asserted), a thank-you page, and the bid page: a reprint (QID224) and three
  boxes, bid_A, bid_B and bid_C, on one page under bid_A's heading "Please write down your
  bids". Each box is one outcome, the heading plus that box's own label ("For the Starbucks
  card for 2 coffees (...), I bid:"), the source's words (CONVENTIONS: one stem, several
  labelled answer fields). The boxes were in a fixed order on one page, so no row narrates
  another's answer. A private-use bullet glyph (U+F0B7) before two lines of the procedure is
  dropped as typography.

PAIN OF PAYING (the paper's primary outcome). After the bids, one page says thank you and
repeats the payment in the arm's words (study1_1, QID200: "... to collect your cash
payment" or "credit card payment"; study1_3, QID95: "... whatever of the $10 cash is
remaining" or "$10 credit"), and the next page asks "How did you feel about spending cash?"
("via your credit card?", "via debit card?"). The question's own wording carries the arm, so
it is set per arm (Arm.items; the outcome's base question is the cash arm's wording, which
every arm overrides, as in 3jwnf), and the thank-you page joins that row's condition, after the
instructions (ItemOverride.condition_text); the bid pages between are not repeated, the
thank-you page says a bid was made. The answer was given on a Qualtrics graphic slider
(QuestionType SS, Selector TA, Scale SmileHorizontal): one face drawn at five positions, no
words. Our description of it, added to the question as "(answered on a row of five faces, from a
frowning face at 1 to a smiling face at 5)", without the source's quote marks, is OUR
DESCRIPTION, not transcription (CONVENTIONS, the layout exception: the source has no words to
transcribe). Their direction rests on the deposit: every R script recodes POP = 6 - answer so
that higher means more pain, which puts the frown at 1, and the pre-registrations name the
smiley face measure. Codes kept as answered, 1 to 5.

BIDS. Typed numbers, validated by the .qsf (ValidNumber, minimum 0, two decimals; study1_3
also a maximum of 10). Kept exactly as typed (Scale.decimals 2); the authors log and sum them,
the rows do not. Study1_1's box had no maximum, so its scale runs 0 to the largest bid given,
300 (the researchbox3251 precedent); study1_3's runs 0 to the .qsf's 10.

NOT BUILT AS OUTCOMES. Pay_Freq (how often the person uses ten payment methods), asked after
the pain-of-paying item: a measure of habit, analysed by the authors as a moderator, not a
response to the scenario. The attention check ("Which of the following has wheels?") and the
comprehension checks. Comments (free text).

EXCLUSIONS. None pre-registered ("N/A"). Study1_1: all 1,606 kept, including 6 who failed the
wheels question, as the authors keep them. Study1_3: the deposit's 11 rows with no `cond` are
blank in every answer column (asserted: only the wheels question and its order), so they met
no arm; the authors' N is 1,606 too.

PERSONA. Age (typed; outside 18-100 left blank, which blanks one age of 774 in study1_3) and
gender, labels from the .qsf's choices: 1 Male, 2 Female; 3 is "Self-identify:" (1.1) or
"Self-identify" (1.3) with a text box, an invitation rather than a category, left blank (the researchbox547 and 3520 rulings).
Household income ($10,000 or less ... $150,001 or more, 8 bands) is NOT mapped: no scheme in
data/catalog/persona_crosswalk_income.json lists these bands, and a band may reach the persona
only through the crosswalk.

    uv run python scripts/gen_researchbox4018.py --prep   # code the data
    uv run python scripts/gen_researchbox4018.py          # write the recipes
    uv run python scripts/gen_researchbox4018.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox4018"
RAW = REPO / "data" / "raw" / STUDY_ID
MATERIALS = RAW / "Materials"
DATA = RAW / "Data"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC BY 4.0: the Zenodo mirror's licence (record 21854459, cc-by-4.0) and ResearchBox's "
    'terms for every box ("All content posted to ResearchBox is under a CC By 4.0 License"). '
    "Read 10 Dec 2026."
)
PAPER = (
    'ResearchBox 4018, "A Mega-Replication of the Effect of Cash versus Card Payment on Pain '
    'of Paying" (https://researchbox.org/4018; Zenodo record 21854459, ResearchBox_4018.zip).'
)

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "\u200b": "", "’": "'", "‘": "'", "“": '"', "”": '"', "\uf0b7": ""}


def norm(raw: str) -> str:
    """HTML to one line of plain text. Typography only."""
    s = re.sub(r"<br\s*/?>|</p>|</div>", " ", raw or "")
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


FILL = re.compile(r"\$\{e://Field/(\w+)\}")


def fill(text: str, values: dict[str, str]) -> str:
    """Put the arm's embedded-data values where the screen showed them."""
    out = FILL.sub(lambda m: values[m.group(1)], text)
    assert "${" not in out, out
    return out


# ---------------------------------------------------------------------------
# The questionnaires
# ---------------------------------------------------------------------------


class Survey:
    """One .qsf, read by QuestionID (export tags repeat in these files)."""

    def __init__(self, qsf: str) -> None:
        self.path = MATERIALS / qsf
        els = json.loads(self.path.read_text())["SurveyElements"]
        self.qs: dict[str, dict[str, Any]] = {
            e["PrimaryAttribute"]: e["Payload"] for e in els if e["Element"] == "SQ"
        }
        self.blocks: dict[str, dict[str, Any]] = {}
        for e in els:
            if e["Element"] == "BL":
                p = e["Payload"]
                for b in p.values() if isinstance(p, dict) else p:
                    self.blocks[b["ID"]] = b
        self.flow: dict[str, Any] = next(e for e in els if e["Element"] == "FL")["Payload"]

    def raw(self, qid: str) -> str:
        return str(self.qs[qid]["QuestionText"])

    def text(self, qid: str) -> str:
        return norm(self.raw(qid))

    def tag(self, qid: str) -> str:
        return str(self.qs[qid]["DataExportTag"])

    def flow_nodes(self) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []

        def walk(n: dict[str, Any]) -> None:
            out.append(n)
            for c in n.get("Flow", []):
                walk(c)

        walk(self.flow)
        return out

    def block_pages(self, description: str) -> list[list[str]]:
        """The QuestionIDs of a block IN THE FLOW, split at its page breaks."""
        ids = {n["ID"] for n in self.flow_nodes() if n.get("Type") in ("Block", "Standard")}
        (b,) = [b for b in self.blocks.values() if b["Description"] == description]
        assert b["ID"] in ids, description
        pages: list[list[str]] = [[]]
        for x in b["BlockElements"]:
            if x["Type"] == "Page Break":
                pages.append([])
            elif x["Type"] == "Question":
                pages[-1].append(x["QuestionID"])
        return pages

    def arms(self) -> list[dict[str, str]]:
        """The randomizer's embedded data, one dict per branch, in flow order."""
        (rand,) = [n for n in self.flow_nodes() if n.get("Type") == "BlockRandomizer"]
        assert rand["SubSet"] == 1 and rand["EvenPresentation"], self.path.name
        out = []
        for branch in rand["Flow"]:
            assert branch["Type"] == "EmbeddedData", branch
            out.append({f["Field"]: f["Value"] for f in branch["EmbeddedData"]})
        return out


REPRINT = "(Information reprinted for reference) "


def assert_reprint(sv: Survey, reprint: str, original: str) -> None:
    """A reprint page shows the original instructions again, word-for-word."""
    assert sv.text(reprint) == REPRINT + sv.text(original), reprint


def pop_scale(sv: Survey, qid: str) -> None:
    """The pain-of-paying item: a five-position smiley graphic slider with no words."""
    q = sv.qs[qid]
    assert q["DataExportTag"] == "thomas_POP1", qid
    assert (q["QuestionType"], q["Selector"], q.get("Scale")) == ("SS", "TA", "SmileHorizontal")
    assert [str(q["Choices"][k]["Display"]) for k in sorted(q["Choices"], key=int)] == [
        "1",
        "2",
        "3",
        "4",
        "5",
    ]
    assert not q.get("RecodeValues"), qid


def bid_validation(sv: Survey, qid: str) -> dict[str, str]:
    q = sv.qs[qid]
    assert (q["QuestionType"], q["Selector"]) == ("TE", "SL"), qid
    v = q["Validation"]["Settings"]
    assert v["ForceResponse"] == "ON" and v["ContentType"] == "ValidNumber", qid
    return dict(v["ValidNumber"])


def gender_labels(sv: Survey) -> dict[int, str]:
    (qid,) = [k for k, q in sv.qs.items() if q["DataExportTag"] == "Gender"]
    q = sv.qs[qid]
    assert norm(q["QuestionText"]) == "What is your gender?"
    labels = {int(k): norm(v["Display"]) for k, v in q["Choices"].items()}
    assert {k: v.rstrip(":") for k, v in labels.items()} == {
        1: "Male",
        2: "Female",
        3: "Self-identify",
    }, labels
    return {1: "Male", 2: "Female"}  # 3 is a text box's invitation, not a category


# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------

# The answer, in the scale's words, at each end of the face slider. OURS (see docstring).
POP_LOW, POP_HIGH = "a frowning face", "a smiling face"
# Our description of the picture scale, set in the question without quote marks so it cannot
# be read as the source's words (checker, 10 Dec 2026).
POP_DESC = f" (answered on a row of five faces, from {POP_LOW} at 1 to {POP_HIGH} at 5)"


@dataclass
class Arm:
    code: int
    payment: str
    cond: str  # the randomizer's `cond`, which the data records
    fills: dict[str, str]
    text: str  # the instructions, for the bids
    pop_condition: str  # the instructions and the thank-you page, for pain of paying
    pop_question: str


@dataclass
class Outcome:
    var: str
    question: str
    scale: dict[str, Any]
    recode: dict[int, int] | None = None


@dataclass
class Experiment:
    name: str
    label: str  # the deposit's study label, "1.1"
    qsf: str
    title: str
    arms: list[Arm]
    outcomes: list[Outcome]
    bids: list[str]
    notes: str
    pop_task: int = field(init=False)

    def __post_init__(self) -> None:
        (self.pop_task,) = [i for i, o in enumerate(self.outcomes) if o.var == "pop"]


def make_arms(
    sv: Survey, instructions: list[str], thanks: str, pop: str, payments: list[str]
) -> list[Arm]:
    arms = []
    for i, (values, payment) in enumerate(zip(sv.arms(), payments, strict=True)):
        text = "\n\n".join(fill(sv.text(q), values) for q in instructions)
        arms.append(
            Arm(
                code=i + 1,
                payment=payment,
                cond=values["cond"],
                fills=values,
                text=text,
                pop_condition=f"{text}\n\n{fill(sv.text(thanks), values)}",
                pop_question=fill(sv.text(pop), values) + POP_DESC,
            )
        )
    return arms


POP_SCALE = {"min": 1, "max": 5}


def study1_1() -> Experiment:
    sv = Survey("POP_11.qsf")
    pages = sv.block_pages("Experiment_Set_Up")
    assert pages == [
        ["QID199"],
        ["QID177"],
        ["QID208", "QID180", "QID181", "QID209"],
        ["QID211"],
        ["QID210", "QID182"],
    ], pages
    assert_reprint(sv, "QID208", "QID177")
    assert_reprint(sv, "QID210", "QID177")
    assert sv.block_pages("Other_constructs_we_want_to_measure") == [["QID200"], ["QID201"]]
    pop_scale(sv, "QID201")
    assert sv.tag("QID182") == "bid_A"
    assert bid_validation(sv, "QID182") == {"Min": "0", "Max": "", "NumDecimals": "2"}
    arms = make_arms(sv, ["QID199", "QID177"], "QID200", "QID201", ["cash", "credit_card"])
    assert [a.cond for a in arms] == ["cash", "a credit card"]
    return Experiment(
        name="study1_1",
        label="1.1",
        qsf=sv.path.name,
        title="Bid for an upscale steak house dinner certificate (up to $175), to be paid for "
        "in cash or by credit card, then say how spending felt (Study 1.1)",
        arms=arms,
        outcomes=[
            Outcome(
                "bid_A",
                sv.text("QID182"),
                {"min": 0, "max": BID_MAX["study1_1"], "decimals": 2},
            ),
            Outcome("pop", arms[0].pop_question, dict(POP_SCALE), {k: k for k in range(1, 6)}),
        ],
        bids=["bid_A"],
        notes=(
            "Study 1.1 (pre-registered 2 Dec 2022, AsPredicted #115133), 1,606 people, all "
            "kept (no exclusions pre-registered). Two arms between people: if they win the "
            "certificate they pay in cash, or by credit card. Outcomes: the bid in dollars "
            "(typed; the box had no maximum, so the scale runs to the largest bid given, "
            "300), and the pain-of-paying item. Not built: the comprehension checks (all "
            "answered correctly), Pay_Freq, comments."
        ),
    )


def study1_3() -> Experiment:
    sv = Survey("POP_13.qsf")
    assert sv.block_pages("consent") == [["QID156"], ["QID39"]]
    pages = sv.block_pages("Experiment_Set_Up")
    assert pages == [
        ["QID177"],
        ["QID223", "QID179", "QID180", "QID181"],
        ["QID216"],
        ["QID224", "QID182", "QID183", "QID184"],
    ], pages
    assert sv.text("QID223") == REPRINT + sv.text("QID177").replace(
        "receives only the $10", "keeps the $10"
    ), "the first reprint differs from the original in one phrase only"
    assert_reprint(sv, "QID224", "QID177")
    assert sv.block_pages("Other_constructs_we_want_to_measure") == [["QID95"], ["QID220"]]
    pop_scale(sv, "QID220")
    tags = [sv.tag(q) for q in ("QID182", "QID183", "QID184")]
    assert tags == ["bid_A", "bid_B", "bid_C"]
    for q in ("QID182", "QID183", "QID184"):
        assert bid_validation(sv, q) == {"Min": "0", "Max": "10", "NumDecimals": "2"}, q
    heading = "Please write down your bids"
    assert sv.text("QID182").startswith(heading + " For the Starbucks card")
    questions = [sv.text("QID182")] + [f"{heading} {sv.text(q)}" for q in ("QID183", "QID184")]
    arms = make_arms(sv, ["QID39", "QID177"], "QID95", "QID220", ["cash", "debit_card"])
    assert [a.cond for a in arms] == ["cash", "a debit card"]
    bid_scale = {"min": 0, "max": BID_MAX["study1_3"], "decimals": 2}
    return Experiment(
        name="study1_3",
        label="1.3",
        qsf=sv.path.name,
        title="Bid up to $10 each for three Starbucks cards, to be paid for in cash or by debit "
        "card, then say how spending felt (Study 1.3)",
        arms=arms,
        outcomes=[Outcome(t, q, dict(bid_scale)) for t, q in zip(tags, questions, strict=True)]
        + [Outcome("pop", arms[0].pop_question, dict(POP_SCALE), {k: k for k in range(1, 6)})],
        bids=tags,
        notes=(
            "Study 1.3 (pre-registered 2 Dec 2022, AsPredicted #115135), 1,606 people: the "
            "deposit's 1,617 less 11 who met no arm (blank in every answer column). Two arms "
            "between people: the three winners pay in cash, or by debit card. Outcomes: three "
            "bids in dollars (typed, 0 to 10, as the .qsf validated; one page, one row each, "
            "each the page's heading \"Please write down your bids\" and that box's own "
            "label), and the pain-of-paying item. Not built: the practice and comprehension "
            "questions (all kept people answered correctly), Pay_Freq, comments."
        ),
    )


def experiments() -> list[Experiment]:
    return [study1_1(), study1_3()]


# ---------------------------------------------------------------------------
# Coded data
# ---------------------------------------------------------------------------

AGE_RANGE = (18, 100)
N = {"study1_1": 1606, "study1_3": 1606}
NO_ARM = {"study1_1": 0, "study1_3": 11}
BID_MAX = {"study1_1": 300, "study1_3": 10}
# Every kept person's answers to the comprehension checks (the correct ones).
CHECKS = {
    "study1_1": {"payment_response": 2, "payment_response2": 2, "payment_response3": 4},
    "study1_3": {"payment_response": 2, "payment_response2": 2},
}


def data_file(name: str) -> str:
    return f"{STUDY_ID}_{name}.csv"


def read_deposit(label: str) -> pd.DataFrame:
    """The deposit's file as it is, with each person's row number (1-based) as `row`."""
    df = pd.read_csv(DATA / f"Study {label}.csv")
    df.insert(0, "row", range(1, len(df) + 1))
    return df


ANSWER_COLS_ALLOWED_IN_A_NO_ARM_ROW = {"bike", "bike_DO", "ResponseID"}
QUALTRICS_META = {
    "row",
    "StartDate",
    "EndDate",
    "Status",
    "Progress",
    "Duration (in seconds)",
    "Finished",
    "RecordedDate",
    "ResponseId",
    "DistributionChannel",
    "UserLanguage",
}


def deposit(e: Experiment) -> pd.DataFrame:
    """The kept rows: everyone the randomizer assigned."""
    df = read_deposit(e.label)
    no_arm = df["cond"].isna()
    assert no_arm.sum() == NO_ARM[e.name], (e.name, int(no_arm.sum()))
    stray = df.loc[no_arm].drop(columns=list(QUALTRICS_META)).notna().any()
    assert set(stray[stray].index) <= ANSWER_COLS_ALLOWED_IN_A_NO_ARM_ROW, stray[stray]
    df = df[~no_arm].reset_index(drop=True)
    assert len(df) == N[e.name], (e.name, len(df))
    return df


def prep(e: Experiment) -> pd.DataFrame:
    """One coded row per kept person: arm, answers, age, gender."""
    sv = Survey(e.qsf)
    df = deposit(e)
    by_cond = {a.cond: a for a in e.arms}
    arm = df["cond"].map(by_cond)
    assert arm.notna().all()
    for i, a in enumerate(arm):  # every fill the screens used is the row's own
        for k, v in a.fills.items():
            if k in df.columns:
                assert df.at[i, k] == v, (e.name, i, k)
    flow = {"cash": "FL_50"}.get
    assert (df["FL_49_DO"] == df["cond"].map(lambda c: flow(c, "FL_51"))).all()
    for col, right in CHECKS[e.name].items():
        assert (df[col] == right).all(), (e.name, col)
    out = pd.DataFrame({"pid": [f"{e.name}_{r}" for r in df["row"]]})
    out["arm"] = [a.code for a in arm]
    for b in e.bids:
        x = df[b]
        assert x.notna().all() and (x >= 0).all() and (x <= BID_MAX[e.name]).all(), b
        assert ((x * 100).round(6) % 1 == 0).all(), b  # at most two decimals, as validated
        out[b] = x.values
    assert df["thomas_POP1"].isin([1, 2, 3, 4, 5]).all()
    out["pop"] = df["thomas_POP1"].astype(int).values
    labels = gender_labels(sv)
    age = pd.to_numeric(df["Age"], errors="coerce")
    out["age"] = age.where(age.between(*AGE_RANGE)).astype("Int64").values
    out["gender"] = [labels.get(int(g)) if pd.notna(g) else None for g in df["Gender"]]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe(e: Experiment) -> dict[str, Any]:
    arms = []
    for i, a in enumerate(e.arms):
        arms.append(
            {
                "raw_values": {"arm": a.code},
                "condition_num": i,
                "factors": {"payment": a.payment},
                "text": a.text,
                "items": {
                    e.pop_task: {
                        "condition_text": a.pop_condition,
                        "outcome_question": a.pop_question,
                    }
                },
            }
        )
    outcomes = []
    for t, o in enumerate(e.outcomes):
        out: dict[str, Any] = {"var": o.var, "task_num": t, "question": o.question}
        out["scale"] = o.scale
        if o.recode is not None:
            out["response_recode"] = o.recode
        outcomes.append(out)
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox4018.py; every judgement is in its "
        f"docstring. {e.notes}\n\nWording from {e.qsf}, read through the flow by QuestionID, "
        "with each arm's embedded-data fills put in (asserted equal to the row's own recorded "
        "fills). The condition is the two instruction screens, word-for-word, one blank line "
        "between them; for pain of paying it adds the thank-you page that came next, and the "
        "question names the arm's payment as the screen did. The pain-of-paying answer was a "
        "five-position smiley-face slider with no words: the clause added to the question "
        f"(from {POP_LOW} at 1 to {POP_HIGH} at 5) is OUR DESCRIPTION, not transcription; the "
        "direction follows the authors' recode (pain = 6 - answer). Bids kept as typed, with "
        "cents. Typography normalised (HTML entities, non-breaking spaces, curly quotes, a "
        "private-use bullet glyph). No words added. Persona: age (years; outside 18-100 left "
        "blank) and gender (Male, Female; the self-identify box left blank). Household income "
        "not mapped: no crosswalk scheme holds its eight dollar bands."
    )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": e.name,
        "title": e.title,
        "data_file": data_file(e.name),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {"source_vars": ["arm"], "factors": ["payment"], "arms": arms},
        "outcomes": outcomes,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }


def recipe_path(e: Experiment) -> Path:
    return RECIPES / f"{STUDY_ID}_{e.name}.yaml"


def render(e: Experiment) -> str:
    return yaml.safe_dump(recipe(e), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    if args.prep:
        for e in experiments():
            path = RAW / data_file(e.name)
            prep(e).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    bad = 0
    for e in experiments():
        path, text = recipe_path(e), render(e)
        if args.check:
            same = path.exists() and path.read_text() == text
            bad += not same
            print(("matches " if same else "DIFFERS ") + path.name)
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
