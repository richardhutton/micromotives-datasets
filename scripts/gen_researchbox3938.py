#!/usr/bin/env python3
"""Write recipes/researchbox3938_ss1b.yaml: the charity capacity curse, working capital ratio.

Zhang L(S), Allard T, Hardisty D & Wang X(S), "The Charity Capacity Curse", Journal of
Consumer Psychology 36(1):36-58, doi:10.1002/jcpy.70000 (open access, White Rose eprint
227792). ResearchBox 3938 ("Charity Capacity Curse", https://researchbox.org/3938), mirrored
on Zenodo as record 15630242 (doi:10.5281/zenodo.15630242, file ResearchBox_3938.zip). CC BY
4.0 (the Zenodo record; "All content posted to ResearchBox is under a CC By 4.0 License").

    uv run python scripts/gen_researchbox3938.py --prep    # write the coded data file
    uv run python scripts/gen_researchbox3938.py           # write the recipe
    uv run python scripts/gen_researchbox3938.py --check   # exit 1 if the recipe differs

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE BOX. Eleven studies, each with an .xlsx data file and a codebook; ten with a Qualtrics
survey PDF (no .qsf anywhere). Donors choose between, rate, or split money across food (and
elderly-care, children's, disaster-relief) charities described as more or less able to
acquire resources. Wording is read from each PDF's text layer with pdftotext, never typed.

WHAT IS BUILT. One study: Supplementary Study 1B (the paper's SS1B; Table 2: "Replication in
the lab (financial capacity; N = 150, US Prolific)", collected October 2022). Everything it
showed is text: two medical charities, Charity A with a working capital ratio (WCR) of 0.8
and Charity B with 1.2, a definition of the ratio and what a value below or above 1 means.
Nothing in it was randomised (no assignment column in the data; the PDF shows one version;
every person saw A = 0.8, B = 1.2), so it is one condition, kind baseline, with five
outcomes: which charity will you support (Charity A or B), how much each needs help, how
competent each is (1-7).

NOT BUILT, AND WHY.
- Studies 1, 2A, 2B, 3, 5 and Supplementary Studies 2, 3, 4: the capacity manipulation is
  in PICTURES. Each charity is shown as an "ABOUT US" website card (an embedded image; the
  PDF's text layer has only the charity names under it), and the words that vary
  ("Most of our volunteers are entry-level workers" against "... are professionals", and
  the other capacity cues) are inside the image. A text-only row would carry no
  manipulation at all, the declared factor would not express, and the rows would teach a
  choice made without its reason. These go to the image list, not dead. Study 1 is the
  real-donation design the brief described ($10 bonus to 5 participants, give $2 to FoodAid
  or FoodBridge, or keep it); its capacity cue is likewise in the card pictures.
- Study 4: its hurricane manipulation is text ("Recently, town X was hit by a hurricane."),
  but the capacity cue (professionals or entry-level volunteers, counterbalanced across the
  two charities) is in the website-card pictures shown on the same screen, so the text
  alone omits half of what was varied. Image list.
- Supplementary Study 1A: field data on 8,915 charities from charitynavigator.org (charity
  name, type, contributions, assets, WCR). Organisations, not people; no instrument. Not an
  experiment.

THE INSTRUMENT. "Supplementary study 1B - Qualtrics survey.pdf". The DV block shows the same
context three times, each followed by its own question(s): (1) "Based on the information
above, which charity will you support?" Charity A / Charity B; (2) how much charity A, then
B, needs help; (3) how competent charity A, then B, is. The three copies of the context are
asserted word-identical, so each row carries the whole context and its own question and no
row narrates another screen; that is true whichever order the three screens came in.
Two text-layer repairs, both typography, both asserted to occur exactly where expected:
- pdftotext's default mode joins "pre-" + line break + "existing" as "preexisting"; the
  layout mode shows the hyphen at the line end (asserted, three times), so it is
  "pre-existing".
- the third copy loses the apostrophe glyph in "a charity's assets" ("a charity s
  assets"); the first two have it, so the copies are compared with that one glyph restored.
The WCR table is rendered as two rows of cells joined by " | " (header row: the two charity
names; then each charity's sentence), the PDF's own words. Paragraph breaks are placed at
the paragraph openings the PDF shows (listed in PARAGRAPHS, each asserted to occur once).
Bold and underline are dropped.

THE PICTURE IN THE CONTEXT. Each copy of the context contains one figure between the WCR
definition and the worked example: "Working Capital Ratio = Net Available Assets / Average
Total Expenses" with three small icons (read from the rendered page). Its words restate the
sentence before it ("WCR is the ratio of the charity's net available assets ... to average
total expenses ..."); it is left out, and the notes say so. This is the riskiest judgement in
the build: it drops something every respondent saw, on the ground that it adds nothing the
row's own words do not already state.

CODES. The PDF does not print codes. The deposit codes the choice 1/2, and the two
comprehension items 1-3 and 1-5; all 150 answer 2 to "Do you remember which charity has a
WCR of 1.2?" (Charity A, Charity B, I do not remember: the correct answer is the 2nd), and
97 answer 4 to "What would be the WCR of a charity that has $2M ... and $1M ...?" (0.5,
1.0, 1.5, 2, None: the correct answer is the 4th), so this survey codes in display order.
Choice 1 = Charity A, 2 = Charity B; the paper's choice share for the lower-capacity charity
(58.7%) is 88/150, the share of code 1, and Charity A (WCR 0.8) is the lower-capacity one.
Ratings 1 = "Not at all" to 7 = "To a great extent" (the PDF's end labels; middle points
unlabelled). The choice is a two-option nominal outcome, its options enumerated in the
question as the corpus does (researchbox2057): ' 1 means "Charity A"; 2 means "Charity B".'

THE COLUMNS. Need_CharityA / Need_CharityB / Competence_CharityA / Competence_CharityB are
tied to the PDF's questions by name. The codebook labels the need columns "Perceived need
FoodAid" / "FoodBridge" (a copy from the box's other studies; this study's charities are
A and B), and the competence columns "charity A" / "charity b". The tie is checked against
the paper: Table 2 gives perceived need 5.61 (1.08) for the lower-capacity charity and 3.64
(1.40) for the higher, which Need_CharityA and Need_CharityB reproduce to two decimals,
means and SDs (the test). Table 2's "Perceived capacity", 3.12 (1.52) and 5.86 (1.03), is
NOT reproduced by the competence columns (4.44 and 5.64): no column in the deposit gives
those figures, and the PDF asks no capacity question, so the paper's numbers come from a
measure not deposited or are misreported. The competence outcomes are built as what the
PDF asked ("is competent"), and the test asserts the mismatch rather than hiding it.

DROPPED. Prolific id and the honesty pledge (survey mechanics); "In a few words, please
explain your choice of the charity." (Reason, free text); the two comprehension checks
(CONVENTIONS: attention and recall checks are not outcomes; 300 answers); "Do you have any
comments on the study?" (free text).

SAMPLE. The deposit's 150 rows, all kept: every row Finished = 1 and every row answered the
WCR recall check correctly, so the file is already the analysed sample (N = 150, as Table 2).
The pre-registration (AsPredicted #109338) is a zero-byte file in the deposit, so its
exclusion rules cannot be read; nothing further is excluded here. Ids are the deposit row
("ss1b_17"), the only key the file has.

PERSONA. Age (typed; 19-77 here, kept within 18-100) and gender, labels from the PDF's own
options in display order (Female, Male, Non-binary), by the display-order coding shown above.
Jev (scripts/recipe_prep.py) was not run: it is a paid call and the questions it answers are
settled by the file itself (no assignment column exists, as there is one condition; the
persona is two columns named Age and Gender; gender has three codes and no non-answer).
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
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox3938"
RAW = REPO / "data" / "raw" / STUDY_ID
PDF = RAW / "Materials" / "Supplementary study 1B - Qualtrics survey.pdf"
XLSX = RAW / "Data" / "Supplementary study 1B.xlsx"
RECIPES = REPO / "recipes"
NAME = "ss1b"
N = 150
LICENCE = (
    "CC BY 4.0, stated on the Zenodo mirror of the box (record 15630242, "
    'doi:10.5281/zenodo.15630242) and the box page https://researchbox.org/3938 ("All '
    'content posted to ResearchBox is under a CC By 4.0 License"). Read 10 Dec 2026.'
)
PAPER = (
    'Zhang L(S), Allard T, Hardisty D & Wang X(S), "The Charity Capacity Curse", Journal of '
    "Consumer Psychology 36(1):36-58, doi:10.1002/jcpy.70000. ResearchBox 3938 "
    "(https://researchbox.org/3938), Zenodo record 15630242."
)

# ---------------------------------------------------------------------------
# The PDF
# ---------------------------------------------------------------------------

OPENING = "Imagine that you have recently received a cash windfall."
QUESTIONS = {
    "choice": "Based on the information above, which charity will you support?",
    "need_a": "To what extent do you think charity A needs help.",
    "need_b": "To what extent do you think charity B needs help.",
    "competence_a": "To what extent do you think charity A is competent.",
    "competence_b": "To what extent do you think charity B is competent.",
}
# the question that closes each of the three copies of the context
SCREEN_ENDS = [QUESTIONS["choice"], QUESTIONS["need_a"], QUESTIONS["competence_a"]]
PARAGRAPHS = [
    "Imagine that you have recently received a cash windfall.",
    "You have narrowed down your choice",
    "You are browsing the information about their financial performance.",
    "WCR is the ratio",
    "For example, if a charity",
    "You are browsing the WCR information",
    "Charity A Charity A has",
    "Working Capital Ratio (WCR) indicates",
    "A working capital ratio below 1",
    "Conversely, a working capital ratio above 1",
]
TABLE = "Charity A Charity A has a WCR of 0.8. Charity B Charity B has a WCR of 1.2."
TABLE_ROWS = "Charity A | Charity B\nCharity A has a WCR of 0.8. | Charity B has a WCR of 1.2."
_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "\x0c": ""}


def _pdftotext(*flags: str) -> str:
    out = subprocess.run(
        ["pdftotext", *flags, str(PDF), "-"], capture_output=True, text=True, check=True
    )
    return out.stdout


@cache
def pdf_text() -> str:
    """The PDF's text layer, one string, whitespace collapsed; repairs asserted."""
    layout = _pdftotext("-layout")
    hyphen = re.findall(r"its pre-\n\s*existing financial", layout)
    assert len(hyphen) == 3, len(hyphen)  # the hyphen is on the page, at a line end
    s = _pdftotext()
    assert s.count("its preexisting financial") == 3
    s = s.replace("its preexisting financial", "its pre-existing financial")
    assert s.count("a charity s assets") == 1  # the third copy lost its apostrophe glyph
    s = s.replace("a charity s assets", "a charity’s assets")
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def contexts() -> list[str]:
    """The three copies of the context, each up to the first question on its screen."""
    s = pdf_text()
    starts = [m.start() for m in re.finditer(re.escape(OPENING), s)]
    assert len(starts) == 3, starts
    out = []
    for start, end_q in zip(starts, SCREEN_ENDS, strict=True):
        end = s.index(end_q, start)
        out.append(s[start:end].strip())
    return out


def context() -> str:
    """The context every row carries: the three copies, asserted identical, laid out."""
    a, b, c = contexts()
    assert a == b == c, "the three screens' contexts differ"
    assert a.count(TABLE) == 1, "WCR table not where expected"
    marks = []
    for p in PARAGRAPHS:
        assert a.count(p) == 1, p
        marks.append(a.index(p))
    assert marks == sorted(marks) and marks[0] == 0
    paras = [a[i:j].strip() for i, j in zip(marks, [*marks[1:], len(a)], strict=True)]
    return "\n\n".join(TABLE_ROWS if p == TABLE else p for p in paras)


def scale_labels() -> tuple[str, str]:
    """The rating questions' end labels, read from the PDF (every one the same)."""
    s = pdf_text()
    for k in ("need_a", "need_b", "competence_a", "competence_b"):
        i = s.index(QUESTIONS[k]) + len(QUESTIONS[k])
        assert s[i:].startswith(" Not at all 1 2 3 4 5 6 To a great extent 7"), k
    return "Not at all", "To a great extent"


def choice_options() -> list[str]:
    s = pdf_text()
    i = s.index(QUESTIONS["choice"]) + len(QUESTIONS["choice"])
    assert s[i:].startswith(" Charity A Charity B " + OPENING)
    return ["Charity A", "Charity B"]


def gender_labels() -> dict[int, str]:
    """The PDF's gender options in display order (this survey codes in display order)."""
    s = pdf_text()
    i = s.index("What is your gender?") + len("What is your gender?")
    assert s[i:].startswith(" Female Male Non-binary Do you have any comments")
    return {1: "Female", 2: "Male", 3: "Non-binary"}


# ---------------------------------------------------------------------------
# The coded data
# ---------------------------------------------------------------------------

COLUMNS = {
    "choice": "Choice",
    "need_a": "Need_CharityA",
    "need_b": "Need_CharityB",
    "competence_a": "Competence_CharityA",
    "competence_b": "Competence_CharityB",
}
AGE_RANGE = (18, 100)


def deposit() -> pd.DataFrame:
    df = pd.read_excel(XLSX)
    assert len(df) == N, len(df)
    assert (df["Finished"] == 1).all()
    assert (df["Comprehension"] == 2).all()  # every row recalled B as the 1.2 charity
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def data_file() -> str:
    return f"{STUDY_ID}_{NAME}.csv"


def prep() -> pd.DataFrame:
    df = deposit()
    out = pd.DataFrame({"pid": [f"{NAME}_{r}" for r in df["row"]], "arm": 1})
    for var, col in COLUMNS.items():
        hi = 2 if var == "choice" else 7
        assert df[col].notna().all() and df[col].between(1, hi).all(), col
        out[var] = df[col].astype(int).values
    age = pd.to_numeric(df["Age"], errors="coerce")
    out["age"] = age.where(age.between(*AGE_RANGE)).astype("Int64").values
    labels = gender_labels()
    out["gender"] = [labels[int(g)] if pd.notna(g) else None for g in df["Gender"]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


@dataclass
class Outcome:
    var: str
    question: str
    scale: dict[str, Any]


def outcomes() -> list[Outcome]:
    lo, hi = scale_labels()
    opts = "; ".join(f'{i} means "{o}"' for i, o in enumerate(choice_options(), 1))
    rating = {"min": 1, "max": 7, "min_label": lo, "max_label": hi}
    return [
        Outcome("choice", f"{QUESTIONS['choice']} {opts}.", {"min": 1, "max": 2, "nominal": True}),
        *(
            Outcome(v, QUESTIONS[v], dict(rating))
            for v in ("need_a", "need_b", "competence_a", "competence_b")
        ),
    ]


NOTES = (
    "Supplementary Study 1B (the paper's SS1B; Prolific, US, October 2022), 150 people, all "
    "kept: the deposit is the analysed sample (every row finished and recalled Charity B as "
    "the 1.2 charity). Nothing was randomised: everyone saw Charity A with a working capital "
    "ratio of 0.8 and Charity B with 1.2, so one condition. The same context was shown on "
    "three screens, each with its own question(s) (which charity to support; how much each "
    "needs help; how competent each is); the copies are word-identical, so each row carries "
    "the whole context and its own question. 1 = Charity A, 2 = Charity B (the survey codes "
    "in display order); ratings 1-7, as answered. Left out of the context: a figure in each "
    'copy, "Working Capital Ratio = Net Available Assets / Average Total Expenses" with '
    "three icons, whose words restate the sentence before it. Not built: the free-text "
    "reason for the choice, two comprehension checks and the comments box. The paper's "
    'Table 2 "perceived capacity" (3.12, 5.86) does not match the competence columns (4.44, '
    "5.64); the competence outcomes are what the survey asked."
)


def recipe() -> dict[str, Any]:
    outs = []
    for t, o in enumerate(outcomes()):
        outs.append({"var": o.var, "task_num": t, "question": o.question, "scale": o.scale})
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox3938.py; every judgement is in its "
        f"docstring. {NOTES}\n\nWording from {PDF.name}, read with pdftotext. Typography "
        'normalised (curly quotes, page breaks; "preexisting" restored to the page\'s '
        '"pre-existing"; one apostrophe glyph the third copy dropped restored). The WCR table '
        'is laid out as two rows of cells joined by " | ". No words added except the choice '
        "outcome's enumeration of its two options. Persona: age (years; outside 18-100 left "
        "blank) and gender, labels from the PDF's own options."
    )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": NAME,
        "title": "Two medical charities, one with a working capital ratio of 0.8 and one of "
        "1.2: which would you support, and how much does each need help, and how competent "
        "is it? (Supplementary Study 1B)",
        "data_file": data_file(),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["arm"],
            "factors": [],
            "arms": [
                {"raw_values": {"arm": 1}, "condition_num": 0, "factors": {}, "text": context()}
            ],
        },
        "outcomes": outs,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }


def recipe_path() -> Path:
    return RECIPES / f"{STUDY_ID}_{NAME}.yaml"


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / data_file()
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    path, text = recipe_path(), render()
    if args.check:
        same = path.exists() and path.read_text() == text
        print(("matches " if same else "DIFFERS ") + path.name)
        return 0 if same else 1
    path.write_text(text)
    print(f"wrote {path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
