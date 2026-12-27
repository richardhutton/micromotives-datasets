#!/usr/bin/env python3
"""Write recipes/researchbox1523_study{2,3}.yaml: does gratitude lower the desire for money?

Gąsiorowska A, Manchanda R & Kościelniak M, "Gratitude and money", ResearchBox 1523
(https://researchbox.org/1523; "All content posted to ResearchBox is under a CC By 4.0
License"). Four studies, each with an SPSS .sav, a codebook, an AsPredicted pre-registration
and (Studies 2-4) a printout of the Qualtrics survey; jamovi (.omv) and Mplus (.out) results.

    uv run python scripts/gen_researchbox1523.py --prep    # write the coded data files
    uv run python scripts/gen_researchbox1523.py           # write the recipes
    uv run python scripts/gen_researchbox1523.py --check   # exit 1 if a recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

WHERE AND WHEN. The deposit never names a country. Agata Gąsiorowska answered rich by email
(December 2026): all four studies recruited on Prolific, and everyone was paid in GBP whatever
their country, because her Prolific account's currency is GBP. Study 1: Mexico 315, UK 314,
South Africa 316. Study 2: 330 UK participants. Study 3: 885 US participants. Study 4: 1,536 US
recruited, 1,029 kept. So the GBP in Study 3's donation task is her account's currency, not
evidence of a UK sample. Months come from the surveys' own "Please provide the current date"
item: Study 2's answers are overwhelmingly 25 July 2022 (25/07/2022 and variants), Study 3's
3 August 2022 written US-style (08/03/2022, 8/3/22, "August 3, 2022"), which agrees with the
author's US sample. Pre-registrations: Study 2 AsPredicted #103236 (created 25 Jul 2022),
Study 3 #103927 (created 3 Aug 2022).

WHAT IS BUILT. Studies 2 and 3, the two randomised experiments.
- Study 2 (UK, 330): two arms, a list of up to five things that happened during your day
  (control) or for which you feel grateful (gratitude). Then ten money statements (seven for
  money importance, three for the economic value of money; Lasaleta et al. 2014) and twelve
  mood adjectives, all 1-7.
- Study 3 (US, 885): three arms, a list of five nice things that happened during your day
  (control), five things for which you feel grateful to other people (social gratitude), or
  five abstract things for which you feel grateful (abstract gratitude). Then the reversed
  dictator game: the University plans to send 0.50 GBP to UNICEF for every participant, and
  the person may take any amount between 0 and 0.50 GBP for themselves (real money).
NOT BUILT. Study 1 is correlational (no manipulation) across three countries; Study 4 is a
two-part study the brief leaves out. Neither has a recipe.

THE CONDITION. Each arm's writing prompt, word-for-word from the printed Qualtrics survey
(Materials/study 2.pdf, study 3.pdf), every paragraph. The printout shows the arms' prompts
one after another in one block; which is which is plain from the words and is checked
against the data (below). The five numbered answer boxes ("1." to "5.") are left out: they
are the fields the person typed into, and what they typed is respondent text, which never
enters a row. No words are added to the condition: the prompt already says what the person was asked to do.
The two arms of Study 2 share no opening (one says "In this study", the other "In this
questionnaire"), so nothing is hoisted into shared_context; the same holds in Study 3, where
the three prompts differ from their first sentence.

WHICH CODE IS WHICH ARM. Study 2's `manipulation` holds the strings "control" and
"gratitude" (its value labels name codes "0"/"1" that the column does not use); Study 3's
`group` is labelled 0 "control condition", 1 "social gratitude", 2 "abstract gratitude".
Checked independently of the labels by reading the lists people wrote, aggregated and never
printed (tests/test_gen_researchbox1523.py): in Study 2 the gratitude arm's lists use
"grateful" or "thankful" far more than the control arm's; in Study 3 the social arm's lists
name people (friend, family, wife, mom ...) far more than the abstract arm's, and the
abstract arm's name things like health and weather. The manipulation-check means in the
box's jamovi file agree (MCH1, gratitude to others, highest in social; MCH2, to the World,
highest in abstract).

OUTCOMES, STUDY 2. Each statement is a matrix row under its intro; a row's question is the
intro, a blank line, then the statement, word-for-word from the printout. Columns are tied
to statements by the .sav's own variable labels (Qualtrics export labels, e.g. Q14_1 "Money
is important to me"), each asserted to be one of the printout's statements. The printout
lists them in a different order from the columns (it starts with "The best things in life
are free", which is Q14_4), so position is never used. The labels "calm.   " and "sad.  "
carry a stray full stop and spaces, stripped before matching. Scale 1-7, end labels from the
intro's own words: "1 = strongly disagree to 7 = strongly agree" (lower case, as printed),
middle points unlabelled. Answers kept as given: the authors reverse four money items in
analysis; the rows do not.

OUTCOMES, STUDY 3. One: the donation decision. Its question is the screen's two paragraphs
and the slider's question, word-for-word, including "UNICEF -" (an en dash, normalised) and
the slider question's own grammar ("How much money ... you would like to take ...?"). The
pre-registration quotes an earlier draft with 1 GBP; the fielded survey says 0.50 GBP, and
the survey governs. THE ANSWER IS CODED IN PENCE, 0 to 50, the deposit's DV_2 ("desire for
money (in pence)"), which is DV_1 (GBP) x 100 exactly for every row (asserted). The slider
is marked 0, 0.05, 0.1 ... 0.5 (asserted from the printout) and stored to the penny (0.01,
0.03 and 0.47 occur), so 0-50 is every answer the slider allowed and no answer is rounded.
Pence rather than a decimal amount because Scale's range is whole numbers: 0 to 0.5 cannot be
declared, and declaring 0 to 1 would offer a range no one saw. The scale's end labels are the
slider's own end marks, "0" and "0.5", word-for-word, so the instruction reads 0 means "0"
and 50 means "0.5", beside a question that says the unit (GBP). That makes it a 51-point
`wide_numeric` outcome, which training's eval scores (it scores wide scales up to 101 points;
a `decimal_amount` would be left out). ONE CLAUSE OF OURS follows the question, the only
words added anywhere: "(Answered on a slider marked from 0 to 0.5 in steps of 0.05, which
recorded the amount to the penny; the answer here is in pence.)" It describes the response
format, as CONVENTIONS "One stem, several labelled answer fields" permits, and is true of
every row. It was added after the instrument-fidelity reviewer read the printout's eleven
marks as eleven options and called 0-50 a range no one saw; the deposit shows otherwise
(answers of 0.01, 0.03, 0.47 GBP and 29 other off-mark values), and without the clause a
reader of the row could make the same mistake. This is the riskiest judgement in the build.
NOT BUILT, STUDY 3:
- The four self-transcendence statements (ST_1-ST_4) and the four gratitude statements
  (MCH_1-MCH_4). The .sav labels them only "self transcendence item k" and "MCH_k", so
  nothing in the deposit ties a column to a statement except position, and position is
  unreliable in this author's exports: Study 2's columns do not follow its printout's order
  (above). The data argue against assuming it here too: ST_4 correlates only 0.28-0.35 with
  the other three, which correlate 0.59-0.67 with each other, so the odd item out is ST_4,
  where "I can move beyond things that once seemed so important" (the conceptual odd one
  out) is printed FIRST. The gratitude pairs can be identified (MCH_1 and MCH_2 average to
  the box's MCH1, "to others"; MCH_3 and MCH_4 to MCH2, "to the World"), but not which of
  each pair is "I'd like to express my gratitude" and which "I feel grateful". A row that
  pairs an answer with the wrong statement is the one error nothing downstream catches, so
  all eight are left out (6,944 answers).
- The connectedness item (SC): six numbered diagrams, chosen as a picture. It is an answer
  scale made of pictures we do not hold; not text.
DROPPED AS SURVEY MECHANICS. Consent, Prolific id, the date question (the attention check)
and, in Study 2, nothing else.

SAMPLE. The authors' exclusions, both pre-registered (wrong date, or fewer than five things
listed), as the deposit records them. Study 2: VALID = 1, 323 of 330 (gratitude 158, control
165), the N of every analysis in S2.omv. Study 3: ach1 = 1, 868 of 885 (control 293, social
288, abstract 287), the filter in Code/S3.inp ("useobservations are ACH1==1") and the N in
S3.out and S3.omv. Ids are the deposit's row ("s2_17"), the only key the files have.

INDEPENDENT REFERENCE. Recomputed from the BUILT rows (the test): Study 2's per-arm N, mean
and SD of money importance (seven items, four reversed), economic value, positive and
negative affect equal S2.omv's table to four decimals. (The authors' money importance is the
pre-registered score plus 1/7 for every person, one reversed item scored 9 - x; the SDs match
without that shift, the means with it.) Study 3's arm Ns equal S3.omv's
(293, 288, 287) and S3.out's dummy means (SC 0.332, AC 0.331); the keep-amount equals
S3.out's univariate statistics for DV_1 (mean 0.249, variance 0.046, 33.06% at 0 and 34.33%
at 0.5 GBP). S3.out read "Other/S3 mplus.csv", whose values equal the .sav's. S3.omv's
descriptive table gives a different mean for DV_2 (24.8710, SD 21.4878, against 24.8594 and
21.4770 in the .sav, Mplus file and rows, at the same N of 868): its embedded data hold a
different version of the column (decoded from its data.bin, 656 of 885 rows differ and the
values are not a reordering). The .sav and the Mplus file the authors' model read agree,
so the rows follow them; the test asserts the jamovi mismatch so it stays visible.

PERSONA. Gender and age only (nothing else was asked). Gender: Study 2's value labels, 1
"Man", 2 "Woman", 3 "Other / I prefer not to say", the printout's options in printed order.
Study 3's Gender has no value labels; the same printed options in the same order, and the
lists people wrote agree (aggregated, in the test: men's lists say "wife" and "girlfriend",
women's "husband" and "boyfriend", in Study 3 76 to 1 and 83 to 3). Option 3 merges an answer
with a refusal and is left blank, as researchbox348 and osf_s4kwv do. Age is typed in
years; whole numbers 18-100 kept, anything else blank (none here). Jev
(scripts/recipe_prep.py) was not run: the assignment column is named and labelled in both
files, the persona is two columns, and the only non-answer (gender 3) is read from the
labels.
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
STUDY_ID = "researchbox1523"
RAW = REPO / "data" / "raw" / STUDY_ID
RECIPES = REPO / "recipes"
LICENCE = (
    'CC BY 4.0: the box page https://researchbox.org/1523 ("All content posted to '
    'ResearchBox is under a CC By 4.0 License"). Read 27 Dec 2026.'
)
PAPER = (
    'Gąsiorowska A, Manchanda R & Kościelniak M, "Gratitude and money", ResearchBox 1523 '
    "(https://researchbox.org/1523). Sample countries from the first author's email to rich, "
    "December 2026."
)
_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "ﬁ": "fi"}
AGE_RANGE = (18, 100)
GENDER = {1: "Man", 2: "Woman", 3: None}  # 3 "Other / I prefer not to say": blank
GENDER_OPTIONS = "Gender Man Woman Other / I prefer not to say Age"


# ---------------------------------------------------------------------------
# The printouts
# ---------------------------------------------------------------------------


@cache
def pdf_text(pdf: Path) -> str:
    """The printout's text layer (layout mode), page headers and footers removed.

    Layout mode keeps a line-end hyphen ("seven-" / "point") that the default mode drops.
    Lines are kept; callers collapse whitespace within the spans they read.
    """
    out = subprocess.run(
        ["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True
    ).stdout
    keep = []
    for line in out.replace("\x0c", "\n").splitlines():
        s = line.strip()
        if "Qualtrics Survey Software" in s or s.startswith("https://psychodpt.eu.qualtrics"):
            continue
        keep.append(s)
    s = "\n".join(keep)
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return s


def flat(s: str) -> str:
    """Whitespace collapsed; a hyphen left at a line end rejoined to its word."""
    s = re.sub(r"(\w)-\n\s*(\w)", r"\1-\2", s)
    return re.sub(r"\s+", " ", s).strip()


def span(text: str, start: str, end: str) -> str:
    """The text from `start` up to (not including) `end`, each asserted to occur once."""
    assert text.count(start) == 1, start
    i = text.index(start)
    assert text.count(end, i) >= 1, end
    return text[i : text.index(end, i)]


def paragraphs(block: str, openings: list[str]) -> str:
    """`block` cut into paragraphs at the given openings, each asserted to occur once."""
    s = flat(block)
    marks = []
    for p in openings:
        assert s.count(p) == 1, p
        marks.append(s.index(p))
    assert marks == sorted(marks) and marks[0] == 0, openings
    return "\n\n".join(s[i:j].strip() for i, j in zip(marks, [*marks[1:], len(s)], strict=True))


@dataclass
class ArmText:
    code: int
    level: str
    start: str  # first words of the prompt
    end: str  # first words after it
    openings: list[str] = field(default_factory=list)


@dataclass
class Study:
    name: str
    pdf: Path
    sav: Path
    n_raw: int
    n_kept: int
    arms: list[ArmText]
    population: str


S2 = Study(
    name="study2",
    pdf=RAW / "Materials" / "study 2.pdf",
    sav=RAW / "Data" / "S2.sav",
    n_raw=330,
    n_kept=323,
    population="UK",
    arms=[
        ArmText(
            1,
            "control",
            "In this study, you will think about and make a list of up to 5",
            "In this questionnaire, you will think about and make a list of up",
            [
                "In this study,",
                "These can be things that happened to you",
                "It doesn't matter what it is; if it happened",
            ],
        ),
        ArmText(
            2,
            "gratitude",
            "In this questionnaire, you will think about and make a list of up",
            "\n1.\n",
            [
                "In this questionnaire,",
                "These can be little things",
                "It doesn't matter what it is; as long as",
            ],
        ),
    ],
)
S3 = Study(
    name="study3",
    pdf=RAW / "Materials" / "study 3.pdf",
    sav=RAW / "Data" / "S3.sav",
    n_raw=885,
    n_kept=868,
    population="US",
    arms=[
        ArmText(
            0,
            "control",
            "In this questionnaire, you will think about and make a list of 5\nnice things",
            "In this questionnaire, you will think about and make a list of 5\nthings for",
            [
                "In this questionnaire,",
                "These can be things that happened to you",
                "It doesn't matter what it is; if it happened",
            ],
        ),
        ArmText(
            1,
            "social",
            "In this questionnaire, you will think about and make a list of 5\nthings for",
            "In this questionnaire, you will think about and make a list of 5\nabstract",
            [
                "In this questionnaire,",
                "These can be little things",
                "It doesn't matter what it is; as long as",
            ],
        ),
        ArmText(
            2,
            "abstract",
            "In this questionnaire, you will think about and make a list of 5\nabstract",
            "\n1.\n",
            [
                "In this questionnaire,",
                "These can be little things",
                "It doesn't matter what it is; as long as",
            ],
        ),
    ],
)
STUDIES = {s.name: s for s in (S2, S3)}


def arm_texts(study: Study) -> dict[int, str]:
    """Each arm's prompt, word-for-word, in paragraphs."""
    t = pdf_text(study.pdf)
    out = {}
    for a in study.arms:
        out[a.code] = paragraphs(span(t, a.start, a.end), a.openings)
    assert len(set(out.values())) == len(out), "two arms read the same text"
    return out


def gender_options(study: Study) -> None:
    """The printout's gender options, in printed order (asserted)."""
    assert GENDER_OPTIONS in flat(pdf_text(study.pdf)), study.name


# --- Study 2 statements ---

S2_MONEY_INTRO_START = "These statements refer to what you think right now."
S2_MOOD_INTRO_START = "How do you feel right now?"
S2_SCALE_TAIL = "from 1 = strongly disagree to 7 = strongly agree"


def s2_blocks() -> dict[str, tuple[str, str]]:
    """(intro, statements) for the two matrices, flattened."""
    t = pdf_text(S2.pdf)
    money = flat(span(t, S2_MONEY_INTRO_START, "\nmood\n"))
    mood = flat(span(t, S2_MOOD_INTRO_START, "Powered by Qualtrics"))
    out = {}
    for key, s in (("money", money), ("mood", mood)):
        cut = s.index(S2_SCALE_TAIL) + len(S2_SCALE_TAIL)
        intro, rest = s[:cut], s[cut:].strip()
        assert rest.startswith("1 2 3 4 5 6 7 "), key  # the matrix header
        out[key] = (intro, rest[len("1 2 3 4 5 6 7 ") :])
    return out


def s2_label(meta: Any, col: str) -> str:
    return str(meta.column_names_to_labels[col]).strip().rstrip(".").strip()


S2_MONEY = [f"Q14_{k}" for k in range(1, 11)]
S2_MOOD = [f"Q15_{k}" for k in range(1, 13)]


def s2_statements() -> list[tuple[str, str, str]]:
    """(column, intro, statement) for every Study 2 outcome, in column order.

    Each column's .sav label must be one of its matrix's printed statements, and every
    printed statement must be claimed by exactly one column.
    """
    _, meta = pyreadstat.read_sav(str(S2.sav), metadataonly=True)
    blocks = s2_blocks()
    out = []
    for key, cols in (("money", S2_MONEY), ("mood", S2_MOOD)):
        intro, printed = blocks[key]
        labels = [s2_label(meta, c) for c in cols]
        rest = printed
        for lab in sorted(labels, key=len, reverse=True):
            assert rest.count(lab) == 1, (key, lab)
            rest = rest.replace(lab, "", 1)
        assert rest.strip() == "", (key, rest)  # nothing printed that no column claims
        out += [(c, intro, lab) for c, lab in zip(cols, labels, strict=True)]
    return out


# --- Study 3 donation ---

S3_DV_START = "The University conducting this research"
S3_DV_SECOND = "The University has planned to send"
S3_SLIDER = "0 0.05 0.1 0.15 0.2 0.25 0.3 0.35 0.4 0.45 0.5"
S3_QUESTION = (
    "How much money (between 0 and 0.5 GBP) you would like to take for yourself in "
    "addition to the show-up fee?"
)


# Our words, the only ones added anywhere (see the docstring): what the slider recorded and
# the unit of the coded answer. True of every row: the deposit holds 0.01, 0.03, 0.47 ...
S3_FORMAT = (
    "(Answered on a slider marked from 0 to 0.5 in steps of 0.05, which recorded the amount "
    "to the penny; the answer here is in pence.)"
)


def s3_question() -> str:
    """The donation screen's two paragraphs, the slider's question, then S3_FORMAT."""
    s = flat(span(pdf_text(S3.pdf), S3_DV_START, "\nMCH\n"))
    assert s.count(S3_SLIDER) == 1, "slider marks not as expected"
    intro, after = s.split(S3_SLIDER)
    assert after.strip() == S3_QUESTION, after
    return paragraphs(intro, [S3_DV_START, S3_DV_SECOND]) + "\n\n" + S3_QUESTION + " " + S3_FORMAT


# ---------------------------------------------------------------------------
# The coded data
# ---------------------------------------------------------------------------


def _persona(df: pd.DataFrame, gcol: str) -> pd.DataFrame:
    age = pd.to_numeric(df["Age"], errors="coerce")
    whole = age.notna() & (age == age.round()) & age.between(*AGE_RANGE)
    g = df[gcol]
    assert g.isin(list(GENDER)).all(), gcol
    return pd.DataFrame(
        {
            "age": age.where(whole).astype("Int64").values,
            "gender": [GENDER[int(v)] for v in g],
        }
    )


def deposit(study: Study) -> pd.DataFrame:
    """The deposit, rows numbered, the authors' exclusions applied."""
    df, _ = pyreadstat.read_sav(str(study.sav))
    assert len(df) == study.n_raw, len(df)
    df.insert(0, "row", range(1, len(df) + 1))
    if study is S2:
        assert set(df["VALID"]) == {0, 1}
        df = df[df["VALID"] == 1]
    else:
        assert set(df["ach1"]) == {0, 1}
        df = df[df["ach1"] == 1]
    assert len(df) == study.n_kept, len(df)
    return df.reset_index(drop=True)


def data_file(study: Study) -> str:
    return f"{STUDY_ID}_{study.name}.csv"


S2_ARM = {"control": 1, "gratitude": 2}


def prep(study: Study) -> pd.DataFrame:
    df = deposit(study)
    pid = [f"{study.name.replace('study', 's')}_{r}" for r in df["row"]]
    if study is S2:
        assert set(df["manipulation"]) == set(S2_ARM)
        arm = df["manipulation"].map(S2_ARM)
        out = pd.DataFrame({"pid": pid, "arm": arm.astype(int).values})
        for col in S2_MONEY + S2_MOOD:
            v = df[col]
            assert v.notna().all() and v.isin(range(1, 8)).all(), col
            out[col] = v.astype(int).values
        persona = _persona(df, "gender")
    else:
        assert set(df["group"]) == {0, 1, 2}
        out = pd.DataFrame({"pid": pid, "arm": df["group"].astype(int).values})
        gbp, pence = df["DV_1"], df["DV_2"]
        assert gbp.notna().all() and pence.notna().all()
        assert ((gbp * 100).round(6) == pence).all(), "DV_2 is not DV_1 in pence"
        assert pence.isin(range(51)).all()
        out["keep"] = pence.astype(int).values
        persona = _persona(df, "Gender")
    return pd.concat([out, persona], axis=1)


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def outcomes(study: Study) -> list[dict[str, Any]]:
    if study is S2:
        scale = {
            "min": 1,
            "max": 7,
            "min_label": "strongly disagree",
            "max_label": "strongly agree",
        }
        intro_tail = "1 = strongly disagree to 7 = strongly agree"
        out = []
        for t, (col, intro, stmt) in enumerate(s2_statements()):
            assert intro.endswith(intro_tail)
            out.append(
                {"var": col, "task_num": t, "question": f"{intro}\n\n{stmt}", "scale": dict(scale)}
            )
        return out
    return [
        {
            "var": "keep",
            "task_num": 0,
            "question": s3_question(),
            "scale": {"min": 0, "max": 50, "min_label": "0", "max_label": "0.5"},
        }
    ]


TITLES = {
    "study2": "List things that happened today, or things you feel grateful for, then rate how "
    "important money is to you and how you feel (Study 2)",
    "study3": "List nice things from your day, or things you feel grateful to other people for, "
    "or abstract things you feel grateful for; then take up to 0.50 GBP for yourself from a "
    "donation to UNICEF (Study 3)",
}
NOTES = {
    "study2": (
        "Study 2 (pre-registered, AsPredicted #103236; Prolific, UK, July 2022), 330 people, "
        "323 kept: the authors' VALID = 1 (correct date and a full list), the N of their "
        "analyses (gratitude 158, control 165). Two arms, each the writing prompt "
        "word-for-word; the five answer boxes and what people wrote are left out. Outcomes: "
        "the ten money statements and the twelve mood adjectives, each its matrix's intro, a "
        "blank line and the statement, 1-7 as answered (no reversals). Columns are tied to "
        "statements by the .sav's own labels; the printout's order differs from the columns'."
    ),
    "study3": (
        "Study 3 (pre-registered, AsPredicted #103927; Prolific, US, August 2022), 885 people, "
        "868 kept: the authors' ach1 = 1 (correct date and a full list), the filter of their "
        "Mplus model (control 293, social 288, abstract 287). Three arms, each the writing "
        "prompt word-for-word; the five answer boxes and what people wrote are left out. One "
        "outcome, the reversed dictator game: the donation screen word-for-word, the answer "
        "in pence (the deposit's DV_2, = DV_1 x 100), 0 to 50, the slider's end marks 0 and "
        "0.5 as the scale's labels, and one added clause after the question (ours, word-for-word: "
        "'(Answered on a slider marked from 0 to 0.5 in steps of 0.05, which recorded the "
        "amount to the penny; the answer here is in pence.)'). Payment was in GBP for every country (the author's "
        "Prolific account currency). Not built: the four self-transcendence and four "
        "gratitude statements, whose columns the deposit does not tie to statements (labels "
        "'self transcendence item k', 'MCH_k'; this author's Study 2 columns do not follow "
        "printed order), and the connectedness item, a choice among six diagrams."
    ),
}


def recipe(study: Study) -> dict[str, Any]:
    gender_options(study)
    texts = arm_texts(study)
    arms = [
        {
            "raw_values": {"arm": a.code},
            "condition_num": i,
            "factors": {"gratitude": a.level},
            "text": texts[a.code],
        }
        for i, a in enumerate(study.arms)
    ]
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox1523.py; every judgement is in its "
        f"docstring. {NOTES[study.name]}\n\nWording from Materials/{study.pdf.name}, read "
        "with pdftotext -layout. Typography normalised (curly quotes, en dash, the fi "
        "ligature, line-end hyphens rejoined). "
        + ("No words added." if study is S2 else "No words added except the clause above.")
        + " Persona: age (whole years "
        "18-100) and gender (Man, Woman; 'Other / I prefer not to say' left blank)."
    )
    rec: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": study.name,
        "title": TITLES[study.name],
        "data_file": data_file(study),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["arm"],
            "factors": ["gratitude"],
            "arms": arms,
        },
        "outcomes": outcomes(study),
        "response_recode": {k: k for k in (range(1, 8) if study is S2 else range(51))},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }
    return rec


def recipe_path(study: Study) -> Path:
    return RECIPES / f"{STUDY_ID}_{study.name}.yaml"


def render(study: Study) -> str:
    return yaml.safe_dump(recipe(study), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for study in STUDIES.values():
            path = RAW / data_file(study)
            prep(study).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
        return 0
    bad = 0
    for study in STUDIES.values():
        path, text = recipe_path(study), render(study)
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
