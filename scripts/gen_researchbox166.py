#!/usr/bin/env python3
"""Write recipes/researchbox166_*.yaml: how people treat money from a refund (2 recipes).

ResearchBox 166, "Refund-JCR" (https://researchbox.org/166), mirrored on Zenodo as record
15032507, ResearchBox_166.zip (16 studies: data, codebooks, Qualtrics survey printouts as
PDF, AsPredicted pre-registrations). CC BY 4.0 (the Zenodo record's licence and ResearchBox's
terms for every box). The box supports Yu T, Cryder C & LeBoeuf RA, "Refund Psychology",
Journal of Consumer Research 51(2), 238-255 (2024). The article is behind a paywall and was
not read; the authors' SJDM posters (dlab.sauder.ubc.ca) refused connection on 10 Dec 2026.
The box holds no analysis script. US samples (the 1c pre-registration: Prolific,
nationality and residence US; the post-test: MTurk via CloudResearch). Dollars kept as the
source has them.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE BOX DIFFERS FROM ITS SCREENING NOTE. The note described QuestionPro printouts, Studies
1-5, Web Appendices D and E.3 and a computer/mobile Study 4. The deposit holds Qualtrics
printouts for Pilot Studies 1-2, Studies 1a, 1b, 1c, 2, 2 post-test, 3a, 3b, 4, 4 pretest,
5a, 5b, Web Appendix F and two short surveys for Study 5a's discussion. Built from what is
there.

WHAT IS BUILT. The two experiments whose every screen is words:
- study1c (Study 1c, AsPredicted #62224, March 2021, Prolific): $20 in cash as a refund for
  a phone case, as a lottery prize, or as payment for pet-sitting (one factor, three levels,
  between people). Outcomes: would you buy a $20 shirt (the pre-registered DV), then four
  seven-point ratings of the money (earned by effort, expected, surprising, gain or loss),
  in a random order recorded per person (the _DO columns) and so narrated nowhere.
- study2_posttest (Study 2 post-test, AsPredicted #104092, August 2022, MTurk): $20 earned
  on MTurk received as a payment, or the same $20 spent on a T-shirt that was then returned
  and refunded. Outcomes: three seven-point ratings of how free the money is (available for
  spending, free to spend on anything, free from financial obligations), in a random order.

WHAT IS NOT BUILT, AND WHY.
- Picture stimuli, for the image list. Studies 1a, 1b, 3a, 3b, 4, 4 pretest, 5a, 5b and Web
  Appendix F each end the manipulation with "Below is a screenshot of your checking account
  activity" (or bank account, credit card activity, "the gift card that you received"), and
  the screenshot is a picture with words in it that differ by arm (Study 1a's reads "Refund
  from Amazon Purchase (113-5464576) $40.00"; the PDFs embed them, 800 x 209 and the like).
  The words in the picture are part of the stimulus, so the text set cannot carry these
  screens. Study 2 shows a photograph of the Bluetooth speaker it offers ("Below is a
  picture of the Bluetooth speaker and a short description"). All ten go to the image list.
- Pilot Studies 1 and 2 and the two surveys for Study 5a's discussion: no manipulation. One
  text for everyone, and the outcomes are an opinion of how refunds should be treated
  (Pilot 1) or whether something has ever happened to the respondent (Pilot 2, Survey 2;
  Survey 1's "What did you do with the refund?" follows a free-text recall of the person's
  own last refund). Not experiments; left for a separate decision on one-arm surveys.
- Not outcomes: the attention checks ("In the scenario that you just read, what were you
  asked about?"; CONVENTIONS, the answer is in the condition), comments (free text).

THE WORDING. The box has no .qsf, so each passage is transcribed here from the printout and
ASSERTED to appear in the PDF's own text (pdftotext, whitespace collapsed, ligatures and
curly quotes normalised as typography). Paragraph breaks are read from the rendered pages.
Questions are the .sav's own variable labels, which hold each question word-for-word, and
each is asserted to appear in the PDF too: that is the tie between a column and the screen.
- study1c: the condition is the arm's scenario screen (block "scenario"), one paragraph.
  Every outcome's wording names the arm ("on your way home from getting your refund"; "for
  returning the phone case"), and each arm has its own columns (buy_refund, effort_lottery,
  ...); so each outcome's question is set per arm (Arm.items), from that arm's own column
  label, and the outcome's base question is the refund arm's, which every arm overrides
  (the researchbox4018 pattern). The purchase screen came before the ratings; the ratings'
  rows do not repeat it (it would narrate a question whose answer the row does not carry,
  and each rating names the money itself).
- study2_posttest: the condition is the arm's intro, whose pages build up (each page shows
  the last one's words and adds a paragraph; asserted), so the last page holds all of it,
  then the "obligation" block's opening line, "To recap, you were asked to imagine that you
  received $20 as a payment." (or "as a refund."), shown above the three ratings (it is
  QID172/QID173 in the block, displayed first for every person: obligation_DO_QID172/173 = 1,
  asserted). The heading "Making Decisions" over each intro page is a page title, the same
  in both arms, and is left out. "Next, you will answer a few questions about this payment."
  is kept: it is the arm's own words and cites no position.

THE ASSIGNMENT. Each deposit records the arm as `experiment` (refund, lottery, payment;
refund, payment). Asserted, person by person: the arm's own columns are answered and every
other arm's are blank, so the assignment and the screens agree.

SCALES. Purchase: 1 "Yes, I would buy the shirt.", 2 "No, I would not buy the shirt." (the
.sav's value labels; the options' order was randomised, recorded in buy_*_DO). Ratings: 1
"Not at all" to 7 "Extremely", the numbers [1]..[7] printed under the points (the .sav's
labels "Not at all[1]" .. "Extremely[7]"). Gain or loss: the screen printed -3..3 under the
points, with "Definitely feels like a financial loss" at -3, "Feels like neither a gain or a
loss" at 0 and "Definitely feels like a financial gain" at 3; the .sav stores 1..7 with
those labels ("...loss[-3]" .. "...gain[3]"), so the answer is recoded to the number the
person clicked (1 -> -3 .. 7 -> 3; asserted from the labels).

EXCLUSIONS. Both pre-registrations exclude people who fail the attention check. Study 1c's
deposit is already filtered: all 602 answered "Buying a shirt for $20." (asserted), so all
are kept. The post-test deposit has all 400; the 4 who named the wrong kind of money (the
payment arm must answer "a payment", the refund arm "a refund"; 3 refund, 1 payment) are
dropped, leaving 396. Every DV was compulsory (pre-registrations); none is blank (asserted).

PERSONA. Age (typed; outside 18-100 left blank, which blanks one "1993" in study1c) and
gender identity with the .sav's labels: Male, Female, Other. In the post-test "Other" had a
text box (gender_3_TEXT); the option is still a category the person chose, so it is kept,
as researchbox2146 keeps it. The text is not read. Nothing else was asked. Jev
(scripts/recipe_prep.py) was not run: it is a paid call with no approval here, and the
assignment column (`experiment`) and the two persona questions are read in code from the
.sav's own labels.

NO PUBLISHED ANSWER KEY. The article is paywalled, the posters unreachable, the box has no
script. The tests recompute the figures the pre-registrations specify (the buy rate by arm
and its chi-squares; the post-test's composite by arm and its t-test) straight from the
.sav files by a path that does not go through this generator, and assert the built rows give
the same numbers.

    uv run python scripts/gen_researchbox166.py --prep   # code the data
    uv run python scripts/gen_researchbox166.py          # write the recipes
    uv run python scripts/gen_researchbox166.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import re
import subprocess
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox166"
RAW = REPO / "data" / "raw" / STUDY_ID
BOX = RAW / "ResearchBox 166"
MATERIALS = BOX / " Materials"
DATA = BOX / " Data"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC BY 4.0: the Zenodo mirror's licence (record 15032507) and ResearchBox's terms for "
    'every box ("All content posted to ResearchBox is under a CC By 4.0 License"). Read 10 '
    "Dec 2026."
)
PAPER = (
    'ResearchBox 166, "Refund-JCR" (https://researchbox.org/166; Zenodo record 15032507, '
    'ResearchBox_166.zip), for Yu T, Cryder C & LeBoeuf RA, "Refund Psychology", Journal of '
    "Consumer Research 51(2), 238-255 (2024)."
)

# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_TYPO = {"ﬀ": "ff", "ﬁ": "fi", "ﬃ": "ffi", "’": "'", "‘": "'", "“": '"', "”": '"'}


def flat(s: str) -> str:
    """One line, typography normalised: for comparing a transcription with the printout."""
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def pdf_text(name: str) -> str:
    out = subprocess.run(
        ["pdftotext", str(MATERIALS / name), "-"], capture_output=True, text=True, check=True
    ).stdout
    return flat(out)


def in_pdf(pdf: str, text: str) -> str:
    """Return `text` after asserting every paragraph of it is in the printout's words."""
    for para in text.split("\n\n"):
        assert flat(para) in pdf_text(pdf), (pdf, para)
    return text


def read_sav(name: str) -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_sav(str(DATA / name))


def label(meta: Any, col: str) -> str:
    return flat(str(meta.column_names_to_labels[col]))


def value_labels(meta: Any, col: str) -> dict[int, str]:
    return {int(k): flat(v) for k, v in meta.variable_value_labels[col].items()}


NOT_AT_ALL = {1: "Not at all[1]", **{k: f"[{k}]" for k in range(2, 7)}, 7: "Extremely[7]"}
GAIN = {
    1: "Definitely feels like a financial loss[-3]",
    2: "[-2]",
    3: "[-1]",
    4: "Feels like neither a gain or a loss[0]",
    5: "[1]",
    6: "[2]",
    7: "Definitely feels like a financial gain[3]",
}
GAIN_RECODE = {k: k - 4 for k in range(1, 8)}


def seven_point(meta: Any, col: str) -> dict[str, Any]:
    assert value_labels(meta, col) == NOT_AT_ALL, col
    return {"min": 1, "max": 7, "min_label": "Not at all", "max_label": "Extremely"}


def gain_scale(meta: Any, col: str) -> dict[str, Any]:
    labels = value_labels(meta, col)
    assert labels == GAIN, col
    # the number printed under each point is the one in brackets
    assert all(labels[k].endswith(f"[{v}]") for k, v in GAIN_RECODE.items())
    return {
        "min": -3,
        "max": 3,
        "min_label": "Definitely feels like a financial loss",
        "max_label": "Definitely feels like a financial gain",
        "mid_label": "Feels like neither a gain or a loss",
    }


# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------


@dataclass
class Arm:
    code: int
    level: str  # the deposit's `experiment` value, and the factor level
    text: str
    columns: dict[str, str]  # outcome var -> this arm's own column
    questions: dict[str, str] = field(default_factory=dict)  # outcome var -> its wording


@dataclass
class Outcome:
    var: str
    scale: dict[str, Any]
    recode: dict[int, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.recode:  # codes kept as stored, every one on the scale declared
            self.recode = {k: k for k in range(self.scale["min"], self.scale["max"] + 1)}


@dataclass
class Experiment:
    name: str
    label: str
    pdf: str
    sav: str
    title: str
    arms: list[Arm]
    outcomes: list[Outcome]
    notes: str
    per_arm_questions: bool


STUDY1C_PDF = "Study 1c - Qualtrics survey.pdf"
STUDY1C_TEXT = {
    "refund": "Imagine that last week you bought a $20 phone case but then later decided to "
    "return it. You went to the nearby store and asked for a refund. You received $20 in "
    "cash as the refund.",
    "lottery": "Imagine that last week you bought a lottery ticket and then later learned "
    "that you won $20 from it. You went to a nearby lottery retailer and redeemed the prize "
    "money. You received $20 in cash as the prize.",
    "payment": "Imagine that you work as a part-time pet sitter and last week you pet-sat for "
    "someone in your neighborhood. You received $20 in cash as your payment.",
}
STUDY1C_VARS = ["buy", "effort", "expect", "surprise", "gain"]
BUY_LABELS = {1: "Yes, I would buy the shirt.", 2: "No, I would not buy the shirt."}


def study1c() -> Experiment:
    _, meta = read_sav("Study 1c.sav")
    arms = []
    for i, (level, text) in enumerate(STUDY1C_TEXT.items()):
        cols = {v: f"{v}_{level}" for v in STUDY1C_VARS}
        arms.append(
            Arm(
                code=i + 1,
                level=level,
                text=in_pdf(STUDY1C_PDF, text),
                columns=cols,
                questions={v: in_pdf(STUDY1C_PDF, label(meta, c)) for v, c in cols.items()},
            )
        )
    first = arms[0].columns
    for a in arms:
        assert value_labels(meta, a.columns["buy"]) == BUY_LABELS
        for v in ("effort", "expect", "surprise"):
            seven_point(meta, a.columns[v])
        gain_scale(meta, a.columns["gain"])
    outcomes = [
        Outcome(
            "buy",
            {"min": 1, "max": 2, "min_label": BUY_LABELS[1], "max_label": BUY_LABELS[2]},
        ),
        *(Outcome(v, seven_point(meta, first[v])) for v in ("effort", "expect", "surprise")),
        Outcome("gain", gain_scale(meta, first["gain"]), dict(GAIN_RECODE)),
    ]
    return Experiment(
        name="study1c",
        label="1c",
        pdf=STUDY1C_PDF,
        sav="Study 1c.sav",
        title="$20 in cash as a refund, a lottery prize or a pet-sitting payment: would you "
        "spend it on a $20 shirt, and how does the money feel? (Study 1c)",
        arms=arms,
        outcomes=outcomes,
        notes=(
            "Study 1c (pre-registered 30 Mar 2021, AsPredicted #62224; Prolific, US), 602 "
            "people, all of whom passed the pre-registered attention check (the deposit is "
            "already filtered). Three arms between people: $20 in cash as a refund for a "
            "phone case, as a lottery prize, or as payment for pet-sitting. Outcomes: would "
            "you buy a $20 shirt (the pre-registered DV; 1 Yes, 2 No), then four ratings of "
            "the money in a random order (earned by effort, expected, surprising: 1 Not at "
            "all to 7 Extremely; gain or loss: -3 to 3 as printed, recoded from the .sav's "
            "1-7). Every question names the arm's money, so each is set per arm from that "
            "arm's own column label. Not built: the attention check, comments."
        ),
        per_arm_questions=True,
    )


POST_PDF = "Study 2 post-test - Qualtrics survey.pdf"
INTRO = "Imagine that every week you spend time completing HITs on Mturk. Last week you earned $20"
POST_PAGES = {
    "payment": [
        f"{INTRO}.",
        "Today, you received your payment.",
        "Next, you will answer a few questions about this payment.",
    ],
    "refund": [
        f"{INTRO} and bought a $20 T-shirt from Amazon using the money that you earned.",
        "You found that you no longer needed the T-shirt after you received it. You returned "
        "the product and submitted a refund request online.",
        "Today, you received your refund.",
        "Next, you will answer a few questions about this refund.",
    ],
}
# The intro's pages, each listed by how many of the paragraphs above it shows.
POST_PAGE_BREAKS = {"payment": [1, 3], "refund": [1, 2, 4]}
POST_RECAP = {
    "payment": "To recap, you were asked to imagine that you received $20 as a payment.",
    "refund": "To recap, you were asked to imagine that you received $20 as a refund.",
}
POST_VARS = ["available_for_spend", "free_to_spend", "obligation"]
HEADING = "Making Decisions"
# The printout's label over each arm's intro block, and the label that follows the block.
POST_BLOCKS = {
    "payment": ("payment intro", "refund intro"),
    "refund": ("refund intro", "obligation"),
}


def post_intro_pages(level: str) -> list[str]:
    """The arm's intro as printed: each page repeats the last and adds to it (asserted)."""
    paras = POST_PAGES[level]
    pages = [" ".join([HEADING, *paras[:n]]) for n in POST_PAGE_BREAKS[level]]
    # The whole block, from the printout's block label to the next one, so a page left out
    # (or one invented) cannot match a stretch in the middle.
    before, after = POST_BLOCKS[level]
    joined = " ".join([before, *(flat(p) for p in pages), after])
    assert joined in pdf_text(POST_PDF), level
    assert POST_PAGE_BREAKS[level][-1] == len(paras)
    return pages


def study2_posttest() -> Experiment:
    _, meta = read_sav("Study 2 post-test.sav")
    arms = []
    for i, level in enumerate(POST_PAGES):
        post_intro_pages(level)
        text = "\n\n".join([*POST_PAGES[level], POST_RECAP[level]])
        arms.append(Arm(code=i + 1, level=level, text=in_pdf(POST_PDF, text), columns={}))
    for v in POST_VARS:
        in_pdf(POST_PDF, label(meta, v))
    return Experiment(
        name="study2_posttest",
        label="2 post-test",
        pdf=POST_PDF,
        sav="Study 2 post-test.sav",
        title="$20 earned on MTurk, received as a payment or as a refund for a returned "
        "T-shirt: how free is the money to spend? (Study 2 post-test)",
        arms=arms,
        outcomes=[Outcome(v, seven_point(meta, v)) for v in POST_VARS],
        notes=(
            "Study 2 post-test (pre-registered 4 Aug 2022, AsPredicted #104092; MTurk via "
            "CloudResearch), 396 people: the deposit's 400 less the 4 who failed the "
            "pre-registered attention check (named the wrong kind of money). Two arms "
            "between people: the $20 arrives as a payment, or it was spent on a T-shirt that "
            "was returned and refunded. Outcomes: three ratings in a random order (available "
            "for spending, free to spend on anything, free from financial obligations), 1 "
            "Not at all to 7 Extremely; the pre-registered DV is their mean. Not built: the "
            "attention check, comments."
        ),
        per_arm_questions=False,
    )


def experiments() -> list[Experiment]:
    return [study1c(), study2_posttest()]


# ---------------------------------------------------------------------------
# Coded data
# ---------------------------------------------------------------------------

AGE_RANGE = (18, 100)
N_DEPOSIT = {"study1c": 602, "study2_posttest": 400}
N_KEPT = {"study1c": 602, "study2_posttest": 396}
GENDER = {1: "Male", 2: "Female", 3: "Other"}
# The attention check's right answer per arm: study1c the same for all, the post-test the arm.
ATTENTION = {
    "study1c": ("attention_check", {"refund": 2, "lottery": 2, "payment": 2}),
    "study2_posttest": ("QID47", {"payment": 0, "refund": 1}),
}
ATTENTION_LABELS = {
    "study1c": {1: "Buying a shirt for $100.", 2: "Buying a shirt for $20.", 3: "I don't know."},
    "study2_posttest": {-1: "a gift card", 0: "a payment", 1: "a refund"},
}


def data_file(name: str) -> str:
    return f"{STUDY_ID}_{name}.csv"


def kept(e: Experiment) -> pd.DataFrame:
    """The deposit, each person's 1-based row number as `row`, less the attention failures."""
    df, meta = read_sav(e.sav)
    assert len(df) == N_DEPOSIT[e.name], (e.name, len(df))
    df.insert(0, "row", range(1, len(df) + 1))
    assert (df["Finished"] == 1).all() and (df["consent"] == 1).all()
    assert set(df["experiment"]) == {a.level for a in e.arms}, e.name
    col, right = ATTENTION[e.name]
    assert value_labels(meta, col) == ATTENTION_LABELS[e.name], e.name
    passed = df[col] == df["experiment"].map(right)
    df = df[passed].reset_index(drop=True)
    assert len(df) == N_KEPT[e.name], (e.name, len(df))
    return df


def answers(e: Experiment, df: pd.DataFrame) -> pd.DataFrame:
    """One column per outcome: the arm's own column, every other arm's asserted blank."""
    out = pd.DataFrame(index=df.index)
    for o in e.outcomes:
        vals = pd.Series(pd.NA, index=df.index, dtype="Int64")
        for a in e.arms:
            mine = df["experiment"] == a.level
            col = a.columns.get(o.var, o.var)
            assert df.loc[mine, col].notna().all(), (e.name, col)
            if col != o.var:  # a per-arm column: blank for everyone else
                assert df.loc[~mine, col].isna().all(), (e.name, col)
            vals[mine] = df.loc[mine, col].astype(int)
        out[o.var] = vals
    return out


def prep(e: Experiment) -> pd.DataFrame:
    """One coded row per kept person: arm, answers (codes as stored), age, gender."""
    df = kept(e)
    if e.name == "study2_posttest":  # the recap is shown first in the block, for everyone
        for level, qid in (("payment", "QID172"), ("refund", "QID173")):
            mine = df["experiment"] == level
            assert (df.loc[mine, f"obligation_DO_{qid}"] == 1).all(), level
            assert df.loc[~mine, f"obligation_DO_{qid}"].isna().all(), level
    out = pd.DataFrame({"pid": [f"{e.name}_{r}" for r in df["row"]]})
    out["arm"] = df["experiment"].map({a.level: a.code for a in e.arms}).values
    ans = answers(e, df)
    for o in e.outcomes:
        out[o.var] = ans[o.var].values
    age = pd.to_numeric(df["age"], errors="coerce")
    out["age"] = age.where(age.between(*AGE_RANGE)).astype("Int64").values
    _, meta = read_sav(e.sav)
    assert value_labels(meta, "gender") == GENDER
    out["gender"] = df["gender"].map(lambda g: GENDER.get(int(g)) if pd.notna(g) else None).values
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe(e: Experiment) -> dict[str, Any]:
    arms = []
    for i, a in enumerate(e.arms):
        arm: dict[str, Any] = {
            "raw_values": {"arm": a.code},
            "condition_num": i,
            "factors": {"money_source": a.level},
            "text": a.text,
        }
        if e.per_arm_questions:
            arm["items"] = {
                t: {"outcome_question": a.questions[o.var]} for t, o in enumerate(e.outcomes)
            }
        arms.append(arm)
    outcomes = []
    for t, o in enumerate(e.outcomes):
        question = e.arms[0].questions[o.var] if e.per_arm_questions else None
        if question is None:
            _, meta = read_sav(e.sav)
            question = label(meta, o.var)
        out: dict[str, Any] = {"var": o.var, "task_num": t, "question": question}
        out["scale"] = o.scale
        out["response_recode"] = o.recode
        outcomes.append(out)
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox166.py; every judgement is in its "
        f"docstring. {e.notes}\n\nWording transcribed from {e.pdf} (the box has no .qsf) and "
        "asserted, paragraph by paragraph, to appear in the printout's text; paragraph breaks "
        "read from the rendered pages. Questions are the .sav's own variable labels, each "
        "asserted to appear in the printout. Typography normalised (ligatures, curly quotes). "
        "No words added. Persona: age (years; outside 18-100 left blank) and gender identity "
        "(Male, Female, Other)."
    )
    if e.name == "study2_posttest":
        notes += (
            ' Left out: the page title "Making Decisions" over each intro page (the same in '
            "both arms). The condition is the intro's last page (its pages build up, each "
            'repeating the last) and the line "To recap, ..." shown above the ratings.'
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
        "condition": {"source_vars": ["arm"], "factors": ["money_source"], "arms": arms},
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
