#!/usr/bin/env python3
"""Write recipes/researchbox1749_study2a.yaml: digits or number words in an ad (1 recipe).

Romero M, Craig AW, Mormann M, Kumar A (2025), "Are '10 Grams of Protein' Better than 'Ten
Grams of Protein'? How Digits versus Number Words Influence Consumer Judgments", Journal of
Consumer Research 51(5):1006-1026, doi:10.1093/jcr/ucae030 (the box page). ResearchBox 1749,
"Number Format Effect" (https://researchbox.org/1749), mirrored on Zenodo as record 15039544,
ResearchBox_1749.zip. CC BY 4.0 (the Zenodo record's licence and ResearchBox's terms for
every box). Run from the University of Tennessee's Qualtrics account (utk.co1.qualtrics.com,
the printouts' header). The paper is not in the deposit and its full text was not reachable
(publisher paywall, the repository copy refused automated download); nothing here rests on
it. Study 2a's data: 50 people, all on 10 May 2023 (StartDate); the sample's platform and
country are not stated anywhere in the deposit.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

THE BOX. Two field ad campaigns (Studies 1a, 1b), six online experiments (2a, 2b, 2c, 3, 4a,
4b), five web-appendix experiments (G, K, L, M, N) and an R script for an Amazon review
analysis (Study 5, no data in the box). Instruments (Qualtrics printouts, PDF) exist for 2a,
2b, 2c, 3, 4a and 4b only.

WHAT IS BUILT. study2a, the only study whose stimulus is words alone AND whose file carries a
persona. People imagine working in an advertising agency; then, one question per screen,
eleven numbers (2, 4, 5, 8, 10, 12, 13, 15, 20, 31, 47) each shown as a digit and as a word
("2" and "Two"), and they pick which "would feel like the intuitively correct way to present
numerical information in an ad". Nothing was randomised between people: everyone answered
all eleven. Line-up: each number is its own condition (11 arms), each person eleven rows,
each outcome naming its own (constant) assignment column (Outcome.condition_var), as
researchbox1032_s1.

WHAT IS NOT BUILT, AND WHY.
- Studies 1a, 1b: field ad campaigns, deposited as two aggregate rows each (clicks and
  non-clicks per ad version). No person, no persona.
- Study 2b (energy drink, earbuds and charity ads), 2c (an influencer's energy bar post after
  a digit-norm or word-norm guide), 4a (an energy bar web page under high or low company
  credibility), 4b (a COVID-19 distancing message): every stimulus is a PICTURE, embedded
  in the printout as an image with no text layer (pdfimages: 2b 8, 2c 8, 4a 8, 4b 4 images;
  2a and Study 3 none). The pictures are in the deposit, inside the printouts, so these
  studies go to the image list, not the text set.
- Web Appendix G, K, L, M, N: no instrument in the deposit at all. Their .sav labels name an
  ad (G), a product (K), nutritional information on packaging (L) and a display (M), all of
  which an instrument would have to supply, and N's eleven items are labelled only "Lead
  level 1" .. "Lead level 11". No wording, so none can be built; G, K, L and M may be worth
  asking the authors for.
- Study 3: Amazon review snippets in digits or in words, between people, words only, and the
  printout carries both lists. NOT built: the file has no persona at all (no age, no
  gender, no other attribute; the 47 columns are timings, the 20 ratings and 6 agreement
  items), and a source with no persona is not built (the X08IVC / 3YCVOF precedent). Also
  unprovable: which of the 20 matrix rows is Pos1 .. Neg10 (labels "PositiveReview1" etc.
  only), and the agreement matrices offered an eighth button labelled "Click to write Scale
  Point 8" (code 20), an instrument defect some people clicked.

THE SCREENS, read from 2a.pdf (Qualtrics printout, printed 20 Apr 2024) top to bottom.
- "instructions": the heading "INSTRUCTIONS" (a page heading, dropped) and two paragraphs,
  word-for-word. They are the first part of the shared context. "a series of choices" names
  no position, so it stays.
- Eleven blocks, one question each. The question is two sentences. The first, "Take a look at
  the same number presented in two different formats below.", is the same on every screen
  and closes the shared context. Below it the number's two formats, side by side, the
  question's two choices. The arm is those two formats in the printout's left-to-right
  order, a line break between them (the row joins shared context and arm with a space, so
  the first follows the lead sentence on its line): the digit is on the left for 2, 4, 5, 8, 12, 15 and 47 and
  on the right for 10, 13, 20 and 31 (asserted). That line break is layout, not words. The
  second sentence, "Which of the formats would feel like the intuitively correct way to
  present numerical information in an ad?", is the outcome. Block titles ("two vs. 2",
  "31 vs thirtyone") are the authors' names for blocks, never shown, dropped.
- Then gender, age and a comment box (free text, dropped).

ORDER. The printout lists the eleven blocks in ascending order; whether that order was fixed
or randomised cannot be told (the printout does not show randomisation and the deposit has no
display-order column). So each row carries its own screen only and no row narrates another
(CONVENTIONS, repeated measures within one block; researchbox1032_s1). No row needs the
order: every screen stands alone.

WHICH SIDE EACH FORMAT WAS ON. Read from the printout. Its layout alternates (word on the
left for four of the eleven numbers), which a Qualtrics printout shows only when the author
set it so; a printout does not show a choice-randomisation setting either way. Recorded as
this build's riskiest judgement. The answer codes do not depend on it: 0 = the digit and 1 =
the word on every item (the .sav's value labels, e.g. {0: '10', 1: 'Ten'} although "Ten" is
printed first), kept as answered, labelled with the .sav's own labels.

ONE WORDING DISAGREEMENT. For the number 5 the .sav's variable label reads "Which of the TWO
formats would feel ...", where the printout, and every other item in both, reads "Which of the
formats would feel ...". The printout is the questionnaire, and CONVENTIONS ("Source
authority") makes the questionnaire the only authority on wording, so the printout's words
are used; the disagreement is asserted here (so a changed deposit is noticed) and recorded in
the notes. It sits in the outcome, not the condition, and changes no meaning.

OUTCOMES. Eleven, one per number, task_num in the printout's order. Binary, 0 to 1, the .sav's
value labels as the scale's two labels (the digit, the word). Every person answered every item
(no blank, asserted). The authors' own count_digits ("sum of trials in which digits (0's)
selected") is reproduced from the built rows (the test).

EXCLUSIONS. None in the deposit's own variables (no attention check in 2a; every row Finished,
Progress 100, Status IP Address). All 50 kept.

PERSONA. Age (typed; 19-65 here, asserted within 18-100) and gender, labels from the .sav's
own value labels (Female, Male, Not listed). "Not listed" is a category the printout offers
without a write-in box, so it is kept as a label, as researchbox3251 kept "Identity not
listed". Jev (scripts/recipe_prep.py) was NOT run: it is a paid call and this build was
briefed to make none. Nothing here needs it: there is no randomised assignment to find (the
arms are the eleven questions themselves), the persona is two plainly labelled questions, and
no value label is a non-answer (asserted by reading all of them).

    uv run python scripts/gen_researchbox1749.py --prep   # code the data
    uv run python scripts/gen_researchbox1749.py          # write the recipe
    uv run python scripts/gen_researchbox1749.py --check  # exit 1 if the recipe differs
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
STUDY_ID = "researchbox1749"
RAW = REPO / "data" / "raw" / STUDY_ID
BOX = RAW / "ResearchBox 1749"
MATERIALS = BOX / " Materials"  # the deposit's folder names start with a space
DATA = BOX / " Data"
RECIPES = REPO / "recipes"
PDF = MATERIALS / "2a.pdf"
SAV = DATA / "Study 2a.sav"
EXPERIMENT = "study2a"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = RECIPES / f"{STUDY_ID}_{EXPERIMENT}.yaml"
LICENCE = (
    "CC BY 4.0: the Zenodo mirror's licence (record 15039544, cc-by-4.0) and ResearchBox's "
    'terms ("All content posted to ResearchBox is under a CC By 4.0 License"); box page '
    "https://researchbox.org/1749."
)
SOURCE = (
    "Romero M, Craig AW, Mormann M, Kumar A (2025), \"Are '10 Grams of Protein' Better than "
    "'Ten Grams of Protein'? How Digits versus Number Words Influence Consumer Judgments\", "
    "Journal of Consumer Research 51(5):1006-1026, doi:10.1093/jcr/ucae030. ResearchBox 1749, "
    '"Number Format Effect" (https://researchbox.org/1749), Zenodo record 15039544. Study 2a.'
)

# ---------------------------------------------------------------------------
# The printout
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "ﬁ": "fi", "ﬂ": "fl"}


def norm(raw: str) -> str:
    """One line of plain text. Typography only: ligatures, quotes, whitespace."""
    s = raw or ""
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def printout() -> str:
    out = subprocess.run(
        ["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True
    ).stdout
    # Qualtrics' running header and footer on every page
    lines = [
        ln
        for ln in out.splitlines()
        if "Qualtrics Survey Software" not in ln and not re.search(r"\d+ of \d+\s{3,}", ln)
    ]
    return "\n".join(lines)


def check_no_pictures() -> None:
    """The printout embeds no image: every word of the stimulus is text."""
    out = subprocess.run(
        ["pdfimages", "-list", str(PDF)], capture_output=True, text=True, check=True
    ).stdout
    assert len(out.strip().splitlines()) == 2, out  # the two header lines only


INSTRUCTIONS = (
    "In this survey, you will be asked to make a series of choices based on your opinions. In "
    "particular, imagine that you are working in an advertising agency and you have to choose "
    "how to present numerical information.\n\n"
    "There are no right or wrong answers, we are simply looking for your opinion."
)
LEAD = "Take a look at the same number presented in two different formats below."
QUESTION = (
    "Which of the formats would feel like the intuitively correct way to present numerical "
    "information in an ad?"
)
SAV_A5_QUESTION = QUESTION.replace("Which of the formats", "Which of the two formats")
NUMBERS = [2, 4, 5, 8, 10, 12, 13, 15, 20, 31, 47]
WORD_LEFT = [10, 13, 20, 31]  # the screens printing the word on the left
_FORMATS = re.compile(r"^\s+(\d+|[A-Z][a-z]+(?:-[a-z]+)?)\s{3,}(\d+|[A-Z][a-z]+(?:-[a-z]+)?)\s*$")


@dataclass
class Screen:
    number: int
    shown: tuple[str, str]  # left, right, as printed
    digit: str
    word: str


def screens() -> list[Screen]:
    """The eleven question screens, in the printout's order, with each format's side."""
    text = printout()
    flat = norm(text)
    # the instructions, word-for-word (paragraphs joined)
    for para in INSTRUCTIONS.split("\n\n"):
        assert para in flat, para
    assert "INSTRUCTIONS" in flat
    full = f"{LEAD} {QUESTION}"
    assert flat.count(full) == len(NUMBERS), flat.count(full)
    pairs = [m.groups() for ln in text.splitlines() if (m := _FORMATS.match(ln))]
    assert len(pairs) == len(NUMBERS), pairs
    out = []
    for n, (left, right) in zip(NUMBERS, pairs, strict=True):
        digit, word = (left, right) if left.isdigit() else (right, left)
        assert digit == str(n) and not word.isdigit(), (n, left, right)
        out.append(Screen(n, (left, right), digit, word))
    assert [s.number for s in out if s.shown[0] == s.word] == WORD_LEFT
    return out


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def _sav() -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_sav(str(SAV))


def item_var(n: int) -> str:
    return f"A{n}"


def arm_var(n: int) -> str:
    return f"arm_{n}"


def check_labels() -> None:
    """The .sav agrees with the printout: each item's labels are its two formats, 0 = digit.

    And its question labels agree word-for-word except the one known difference, item A5.
    """
    meta = _sav()[1]
    for s in screens():
        v = item_var(s.number)
        assert meta.variable_value_labels[v] == {0.0: s.digit, 1.0: s.word}, v
        want = SAV_A5_QUESTION if s.number == 5 else QUESTION
        assert norm(meta.column_names_to_labels[v]) == f"{LEAD} {want}", v
    assert meta.variable_value_labels["gender"] == {1.0: "Female", 2.0: "Male", 3.0: "Not listed"}


AGE_RANGE = (18, 100)
N_PEOPLE = 50


def prep() -> pd.DataFrame:
    """One coded row per person: the eleven answers, the arm columns, the persona."""
    df, meta = _sav()
    assert len(df) == N_PEOPLE
    assert (df["Finished"] == 1).all() and (df["Progress"] == 100).all()
    assert (df["Status"] == 0).all()
    out = pd.DataFrame({"pid": [f"study2a_{i}" for i in range(1, len(df) + 1)]})
    for s in screens():
        col = df[item_var(s.number)]
        assert col.notna().all() and set(col) <= {0.0, 1.0}, s.number
        out[item_var(s.number)] = col.astype(int).to_numpy()
        out[arm_var(s.number)] = s.number  # everyone was shown every number
    age = pd.to_numeric(df["age"], errors="coerce")
    assert age.notna().all() and age.between(*AGE_RANGE).all()
    out["age"] = age.astype(int).to_numpy()
    labels = meta.variable_value_labels["gender"]
    assert df["gender"].notna().all()
    out["gender"] = [labels[g] for g in df["gender"]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def recipe() -> dict[str, Any]:
    check_labels()
    coded = prep()
    shown = screens()
    left_word = [s.number for s in shown if not s.shown[0].isdigit()]
    notes = (
        f"{SOURCE}\n\nGENERATED by scripts/gen_researchbox1749.py; every judgement is in its "
        "docstring. Fielded 10 May 2023 from the University of Tennessee's Qualtrics account; "
        f"{len(coded)} people, all kept, no exclusion variable in the deposit. People imagine "
        "working in an advertising agency and, for each of eleven numbers, pick which of its "
        "two formats, digit or word, would feel like the intuitively correct way to present "
        "numerical information in an ad. Everyone answered all eleven, so each number is its "
        "own condition and each person has eleven rows. Whether the eleven screens came in a "
        "fixed or a random order is not recorded, so no row mentions another.\n\nWording from "
        "2a.pdf (Qualtrics printout). Shared context: the instructions screen word-for-word "
        '(its heading "INSTRUCTIONS" dropped), then the first sentence of the question, the '
        "same on every screen. The arm is the number's two formats, shown side by side and "
        "written here left then right as printed, a line break between them (the word is on the "
        f"left for {', '.join(str(n) for n in left_word)}). The second sentence of the question "
        "is the outcome. Answer codes as the .sav has them, 0 = the digit and 1 = the word, "
        "labelled with the .sav's own value labels, whichever side the format was on. For the "
        'number 5 the .sav\'s variable label reads "Which of the two formats" where the '
        'printout reads "Which of the formats"; the printout\'s words are used. Dropped: block '
        "titles (never shown) and the closing comment box (free text). Typography normalised "
        "(ligatures). No words added. Persona: age (typed) and gender, labels from the .sav "
        "(Female, Male, Not listed).\n\nNot built from this box: Studies 1a and 1b (aggregate "
        "field campaign counts, no people), 2b, 2c, 4a and 4b (every stimulus a picture, "
        "embedded in the printouts; image list), Web Appendices G, K, L, M and N (no "
        "instrument, no wording), and Study 3 (words only, but its file holds no persona "
        "at all)."
    )
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": EXPERIMENT,
        "title": "Working in an advertising agency: should each of eleven numbers be shown in an "
        "ad as a digit or as a word? (Study 2a)",
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": [arm_var(shown[0].number)],
            "shared_context": f"{INSTRUCTIONS}\n\n{LEAD}",
            "factors": ["number"],
            "arms": [
                {
                    "raw_values": {arm_var(shown[0].number): s.number},
                    "condition_num": i,
                    "factors": {"number": str(s.number)},
                    "text": "\n".join(s.shown),
                }
                for i, s in enumerate(shown)
            ],
        },
        "outcomes": [
            {
                "var": item_var(s.number),
                "task_num": t,
                "question": QUESTION,
                "scale": {"min": 0, "max": 1, "min_label": s.digit, "max_label": s.word},
                "condition_var": arm_var(s.number),
            }
            for t, s in enumerate(shown)
        ],
        "response_recode": {0: 0, 1: 1},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    check_no_pictures()
    check_labels()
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
