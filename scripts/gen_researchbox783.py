#!/usr/bin/env python3
"""Write recipes/researchbox783_*.yaml: rank position and list length (5 recipes).

Barnea U, Moon A, Silverman J (2026), "How rank position and list length shape people's
evaluations", Organizational Behavior and Human Decision Processes 194, 104492. ResearchBox
783, "How Consumers Use Rank Position and List Length" (https://researchbox.org/783),
mirrored on Zenodo as record 19928609, ResearchBox_783.zip (zipped 30 Apr 2026; 41 files).
CC BY 4.0 (the Zenodo record's licence, cc-by-4.0, and ResearchBox's terms for every box).
US online samples (Prolific and MTurk), 2021-2025 (the data's StartDate). The paper was read
from the third author's site (the PDF the Vanderbilt news page links to) for its printed
results only; it is never an authority on wording.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE BOX. Ten studies (1, 2a, 2b, 3-7, Supplemental 1 and 2), each with a data file (.csv,
author-trimmed and renamed columns), a codebook, an AsPredicted pre-registration and a survey
printout (a Qualtrics PDF export the authors annotated in square brackets). There is no .qsf,
so the printouts are the instrument. One R script (Code/Multiple studies - Code.r) analyses
all of them; it prints nothing that is deposited, so the answer key is the paper.

THE WORDING. Every sentence below is transcribed from the study's printout and asserted, in
code, to occur in `pdftotext`'s text of that printout (typography normalised, whitespace
collapsed: check_in_printout). Where the printout compresses the arms as "[a / b]" (Study 1)
or "a/b" (Study 6), the bracketed template itself is asserted and each arm's text is derived
from it mechanically. The authors' bracketed notes ("[Participants saw one of two
counterbalanced orders ...]", "[Percent-salient condition only]", "Absolute ranking
condition:") are annotations, not screen text, and are never in a condition. Screens are
joined by a blank line, as in the other ResearchBox builds; a table is one line per row, its
cells joined by " | " (researchbox755, 2057, 3938). Survey mechanics are dropped: consent,
IDs, "In this second study, you will read a scenario and make a product choice." (Study 3),
"In this first/second study, you will imagine a scenario and answer some questions." (Study
6, whose order was random and not recorded: CONVENTIONS, sequence signposting), and Supp. 2's
"You have completed the first study in this HIT. ..." page.

WHAT IS BUILT (each in its own recipe).
- study1: a hiring manager reads about an internal candidate, Monica Sheffield, ranked "#3
  out of the 12" or "#6 out of the 24" employees by her manager, rates her on three 1-7
  items, then reads about Jessica Hatton (the other rank), rates her, then sees both side by
  side and chooses one. 301 people (all). The rank is the deposit's own `firstrank`
  (asserted the complement of `secondrank`), so the words each person saw are in the row
  as the data hold them. Jessica's rows narrate Monica's screen and its three questions AS
  ASKED (CONVENTIONS, repeated measures: the order is fixed by the flow), then "You were then
  shown:"; the choice row does the same for both, then the reminder page. The reminder says
  "the two candidates you read about on the previous pages"; it is kept, because that row
  states both earlier screens, so the reference is true inside the row (it is not a
  numbered position, which QC rule 15 tests). Added words, OURS: 'You were asked "How would
  you evaluate this candidate?", "How well do you think this candidate would perform in this
  new position?" and "How likely would you be to hire this candidate?".' and 'You were then
  shown:'. The choice's options are the printout's, with the arm's rank put in.
- study3: two water bottles, one ranked 2nd of 8 on one website and one ranked 4th of 20 on
  another; which would you buy. ONLY the order with 2nd of 8 first (231 of 439; see
  DROPPED).
- study6: a pizzeria ranked 2nd of 8 or 4th of 16 on Yelp, with no framing, "ranked above
  six/twelve other restaurants" or "ranked behind one other restaurant"; three 1-7 ratings of
  the pizzeria on one page, then the quality of the whole list on the next. Five of the six
  cells, 746 of 898 people (see DROPPED). The deposit's `saliencetext` (one, three, six,
  twelve) is asserted to match each person's list and framing.
- study7: a manager chooses which of two employees, Dave and James, gets a bonus, from a table
  of each one's team size (8 or 16) and rank, shown as an absolute rank (2 or 4) or a
  percentile (25%); then which employee, and which team, they expect is better (1-6). ONLY
  the 195 people who saw the printed layout, Dave first and in the team of 8 (see DROPPED).
- supp2: two restaurants, Restaurant A ranked 2nd of 8 in its neighbourhood and Restaurant B
  4th of 16 in another, with or without the sentence "That is, each restaurant is better than
  75% of the other restaurants, ..."; which would you prefer (1-7). ONLY the 649 people
  whose Restaurant A was the 2nd of 8 (see DROPPED).

DROPPED, AND WHY (the counts are asserted in prep).
- Study 2a (image list): the options are screenshots of OpenTable, AllTrails and TripAdvisor
  listings (12 pictures in the printout); the rank is inside the picture.
- Study 4 (NOT an image-list candidate): respondents chose between two OpenTable pizzeria
  listings, and the listings they saw are absent from the deposit. Its printout holds no
  stimulus picture (its 18 images are Qualtrics display-logic icons and their masks), so
  there is neither text nor a picture to build a condition from. Failed, not guessed.
- Study 2b (image list): pens, each shown in a photograph above its rank caption (8 pictures),
  in a lab at a university; the choice was incentive-compatible.
- Study 5 (image list): two beaches, each shown in a photograph (4 pictures) beside its rank.
- Supplemental Study 1: two ranked lists of 8 and 16 Israeli songs (a table, shown in the
  printout as a screenshot), one song highlighted in each. All 24 songs were shuffled across
  the lists for each person (randomizedList3_*), and the deposit records only the two
  highlighted titles, so no row's table can be written; its second outcome rates an audio
  clip. Failed, not guessed.
- study3, the order with 4th of 20 first (208 people). The printout codes that screen's
  options "The water bottle ranked 4th out of 20 (1)" and "... 2nd out of 8 (0)", but the
  codebook says `choice` is "0 = longer list, 1 = shorter list", and `choice` equals
  `choice4of20` in every row (asserted). The instrument and the deposit's own documentation
  disagree on what a 1 means there, and nothing in the deposit settles which option a person
  clicked, so those answers are unknown. In the 2nd-of-8-first order both agree (1 = 2nd of 8).
- study6, 4th of 16 with the "behind" framing (152 people). The printout's only text for it is
  "ranked behind one other/three other restaurant on Yelp's list. That is, one restaurant
  is/three restaurants are ranked higher", which does not say whether that arm read "three
  other restaurant" or "three other restaurants" (the paper writes "restaurant(s)", and is no
  authority on wording). The 2-of-8 "behind" arm reads the same either way and is kept.
- study7, 605 of 800 people: everyone whose table differed from the one layout the printout
  shows. The printout says "Employee names and rank information order counterbalanced; for
  simplicity, we present just one of the orders below" and prints only Dave first, in the
  team of 8 ("Dave | 8 | 2", "James | 16 | 4", or 25% for both). The other three layouts
  (James first: 399; Dave first but in the team of 16: 206) are never shown; their row order,
  and whether the sentence "..., Dave and James, will get a bonus" and the answer options
  followed the swap, could only be inferred from the emp1/set1 columns, and inferred
  condition text is not built (never fabricate; checker, 10 Dec 2026). The 195 kept people
  (emp1 = Dave, set1 = 8) saw exactly the printout's words and table, and the R script's
  coding (rank == 1 is the employee in emp1's row) gives 1 = Dave.
- supp2, Restaurant A ranked 4th of 16 (651 people). The printout gives that question's
  options the codes "Definitely Restaurant A - 1 (7)" ... "Definitely Restaurant B - 7 (1)",
  so a 7 is Restaurant A; the R script treats A4_B2's 7 as preferring Restaurant B (it
  reverses only A2_B4), and the data pattern sides with the script (Study 5, the same design
  with unreversed codes, shows the same skew). The instrument and the analysis disagree on
  what a 7 means, so those answers are unknown. Where Restaurant A is the 2nd of 8 both
  agree (1 = Definitely Restaurant A).
These dropped halves are each one counterbalanced presentation order (or one framing cell),
so every arm that IS built is exactly as its people saw it.

NOT BUILT AS OUTCOMES. Comments (free text); Supp. 2 and Study 6 page timers; Study 1's
"Have you held a management position ..." (a persona attribute, below).

RESPONSES. 1-7 and 1-6 ratings as answered, labelled with the printout's end-point words
(Supp. 2's "Definitely Restaurant A - 1" is "Definitely Restaurant A" at 1: the "- 1" is the
point's number). Choices are nominal, their options enumerated in the question as the other
ResearchBox builds do ('1 means "..."; 2 means "..."'), coded 1 and 2 in screen order: Study
1's choiceDV as recorded; Study 3's 1 (2nd of 8) -> 1 and 0 (4th of 20) -> 2; Study 7's
rank/percentile column (whichever the arm filled; asserted exactly one, and its page timer
with it) as recorded.

PERSONA. Age (typed; outside 18-100 left blank, which blanks Study 3's one "6") and gender,
labels from each printout: Male, Female, and "Non-binary / third gender / other" (1, 7) or
"Neither of these describe me" (6). A label that joins a category to a non-answer ("Other/
prefer not to answer", Study 3; "Something else / prefer not to say", Supp. 2) and "I'd
prefer not to say" (6) are left blank. Study 1 adds hiring_experience, the answer to "Have
you held a management position where you had to make hiring decisions?" in the printout's
words; it describes the person, not the scenario.

THE ASSIGNMENT. The deposit's own columns, read in code: firstrank (1), which choice column
is filled (3; Supp. 2's four preference columns, asserted to agree with rankingcond and
restA), listcond and framingcond (6), rank versus percentile and emp1/set1/rank1 (7; set1 = 8
always with rank1 = 2, asserted). Jev (scripts/recipe_prep.py) was NOT run: it reads .sav/
.dta/.por and this box is .csv; every assignment and persona column is named by the
codebooks.

    uv run python scripts/gen_researchbox783.py --prep   # code the data
    uv run python scripts/gen_researchbox783.py          # write the recipes
    uv run python scripts/gen_researchbox783.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import re
import subprocess
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "researchbox783"
RAW = REPO / "data" / "raw" / STUDY_ID
MATERIALS = RAW / "Materials"
DATA = RAW / "Data"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC BY 4.0: the Zenodo mirror's licence (record 19928609, cc-by-4.0) and ResearchBox's "
    'terms for every box ("All content posted to ResearchBox is under a CC By 4.0 License"). '
    "Read 10 Dec 2026."
)
PAPER = (
    "Barnea U, Moon A, Silverman J (2026), \"How rank position and list length shape people's "
    'evaluations", Organizational Behavior and Human Decision Processes 194, 104492. '
    'ResearchBox 783, "How Consumers Use Rank Position and List Length" '
    "(https://researchbox.org/783; Zenodo record 19928609, ResearchBox_783.zip)."
)

# ---------------------------------------------------------------------------
# The printouts
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(raw: str) -> str:
    """One line of plain text. Typography only."""
    s = raw or ""
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def printout_path(label: str) -> Path:
    return MATERIALS / f"{label} - Materials - pdf _ survey.pdf"


@cache
def printout(label: str) -> str:
    """The printout's text, typography normalised and whitespace collapsed."""
    out = subprocess.run(
        ["pdftotext", str(printout_path(label)), "-"], capture_output=True, text=True, check=True
    ).stdout
    return norm(out)


@cache
def picture_count(label: str) -> int:
    out = subprocess.run(
        ["pdfimages", "-list", str(printout_path(label))],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return len(out.strip().splitlines()) - 2  # two header lines


def check_in_printout(label: str, *texts: str) -> None:
    """Every transcribed passage occurs in the printout, word-for-word."""
    page = printout(label)
    for t in texts:
        assert norm(t) in page, (label, t)


_ALT = re.compile(r"\[([^\]/]+?) / ([^\]]+?)\]")


def pick(template: str, i: int) -> str:
    """Resolve each "[a / b]" in a printout template to its i-th alternative."""
    out = _ALT.sub(lambda m: m.group(i + 1).strip(), template)
    assert "[" not in out and "]" not in out, out
    return out


def options(*labels: str) -> str:
    return "; ".join(f'{i} means "{x}"' for i, x in enumerate(labels, start=1)) + "."


def scale(lo: int, hi: int, lo_label: str, hi_label: str) -> dict[str, Any]:
    return {"min": lo, "max": hi, "min_label": lo_label, "max_label": hi_label}


def nominal(n: int) -> dict[str, Any]:
    return {"min": 1, "max": n, "nominal": True}


def identity(lo: int, hi: int) -> dict[int, int]:
    return {k: k for k in range(lo, hi + 1)}


# ---------------------------------------------------------------------------
# The experiments
# ---------------------------------------------------------------------------


@dataclass
class Arm:
    code: int
    factors: dict[str, str]
    text: str
    items: dict[int, dict[str, str]] = field(default_factory=dict)


@dataclass
class Outcome:
    var: str
    question: str
    scale: dict[str, Any]
    recode: dict[int, int]


@dataclass
class Experiment:
    name: str
    label: str  # the box's section name, "Study 1"
    title: str
    factors: list[str]
    arms: list[Arm]
    outcomes: list[Outcome]
    notes: str
    persona: dict[str, str]
    added: list[str] = field(default_factory=list)  # words of OURS, quoted in the notes


# --- Study 1 ---------------------------------------------------------------

S1 = "Study 1"
S1_MONICA = [
    "Imagine that you are a manager at a large company. You are in charge of hiring decisions "
    "for your department. Right now, you are looking to hire a new employee.",
    "You receive an application from an internal candidate. She is currently employed in a "
    "different but related department at your company. Here is some information from this "
    "person's application:",
    "Name: Monica Sheffield\nEducation: Relevant undergraduate degree, graduate-level "
    "certificate program completion\nTime with company: 4 years",
    "Among other relevant details, this employee's current manager has told you that they would "
    "rank Monica [#3 out of the 12 / #6 out of the 24] employees at her level within the "
    "department based on her work output and performance.",
    "Please answer the following questions about Monica based on this information.",
]
S1_JESSICA = [
    "You also receive an application from another internal candidate, who is currently employed "
    "in another different but related department. Here is some information from this person's "
    "application:",
    "Name: Jessica Hatton\nEducation: Relevant graduate degree\nTime with company: 2 years",
    "Among other relevant details, this employee's current manager has told you that they would "
    "rank Jessica [#6 out of the 24 / #3 out of the 12] employees at her level within their "
    "department based on her work output and performance.",
    "Please answer the following questions about Jessica based on this information.",
]
S1_REMINDER = (
    "As a reminder, here is the same application information for Jessica and Monica, the two "
    "candidates you read about on the previous pages:"
)
# The two columns of the reminder page, top to bottom (no "Name:" or "Education:" changes).
S1_MONICA_COL = [
    "Monica Sheffield",
    "Education: Relevant undergraduate degree, graduate-level certificate",
    "Time with company: 4 years",
    "Rank: [#3 out of the 12 / #6 out of the 24] employees in her department",
]
S1_JESSICA_COL = [
    "Jessica Hatton",
    "Education: Relevant graduate degree",
    "Time with company: 2 years",
    "Rank: [#6 out of the 24 / #3 out of the 12] employees in her department",
]
S1_CHOICE = "Which candidate would you hire?"
S1_OPTIONS = [
    "Monica, who is ranked [#3 out of the 12 / #6 out of the 24] employees in her department",
    "Jessica, who is ranked [#6 out of the 24 / #3 out of the 12] employees in her department",
]
S1_ITEMS = [  # (variable stem, question, 1 label, 7 label)
    ("eval", "How would you evaluate this candidate?", "Not particularly well", "Extremely well"),
    (
        "perform",
        "How well do you think this candidate would perform in this new position?",
        "Very poorly",
        "Very well",
    ),
    (
        "likely",
        "How likely would you be to hire this candidate?",
        "Extremely unlikely",
        "Extremely likely",
    ),
]
S1_RANKS = ["#3 out of the 12", "#6 out of the 24"]  # Monica's, arm 1 and arm 2
THEN = "You were then shown:"


def s1_asked() -> str:
    qs = [q for _, q, _, _ in S1_ITEMS]
    return "You were asked " + ", ".join(f'"{q}"' for q in qs[:-1]) + f' and "{qs[-1]}".'


def study1() -> Experiment:
    lab = S1
    for _, q, lo, hi in S1_ITEMS:
        check_in_printout(lab, f"{q} o 1 - {lo} (1)", f"o 7 - {hi} (7)")
    check_in_printout(
        lab,
        *S1_MONICA,
        *S1_JESSICA,
        S1_REMINDER,
        " ".join(S1_MONICA_COL),
        " ".join(S1_JESSICA_COL),
        f"{S1_CHOICE} o {S1_OPTIONS[0]} (1) o {S1_OPTIONS[1]} (2)",
        "End of Block: ranking 1 Start of Block: ranking 2",
    )
    assert picture_count(lab) == 0
    asked = s1_asked()
    arms = []
    for i, rank in enumerate(S1_RANKS):
        monica = "\n\n".join(pick(p, i) for p in S1_MONICA)
        assert f"rank Monica {rank} employees" in monica
        jessica = "\n\n".join(pick(p, i) for p in S1_JESSICA)
        table = "\n".join(
            f"{pick(a, i)} | {pick(b, i)}"
            for a, b in zip(S1_MONICA_COL, S1_JESSICA_COL, strict=True)
        )
        to_jessica = f"{monica}\n\n{asked}\n\n{THEN}\n\n{jessica}"
        to_choice = f"{to_jessica}\n\n{asked}\n\n{THEN}\n\n{S1_REMINDER}\n\n{table}"
        items = {t: {"condition_text": to_jessica} for t in (3, 4, 5)}
        items[6] = {
            "condition_text": to_choice,
            "outcome_question": f"{S1_CHOICE} {options(*(pick(o, i) for o in S1_OPTIONS))}",
        }
        arms.append(Arm(i + 1, {"monica_rank": rank}, monica, items))
    outcomes = [
        Outcome(f"{stem}{n}", q, scale(1, 7, lo, hi), identity(1, 7))
        for n in (1, 2)
        for stem, q, lo, hi in S1_ITEMS
    ]
    outcomes.append(
        Outcome("choiceDV", f"{S1_CHOICE} {options('Monica', 'Jessica')}", nominal(2), {1: 1, 2: 2})
    )
    return Experiment(
        name="study1",
        label=lab,
        title="A hiring manager rates an internal candidate ranked #3 of 12 or #6 of 24 in her "
        "department, then a second candidate with the other rank, then chooses one (Study 1)",
        factors=["monica_rank"],
        arms=arms,
        outcomes=outcomes,
        notes=(
            "Study 1 (AsPredicted #204837; December 2024), 301 people, all kept. Two arms "
            "between people: Monica Sheffield, the first candidate, is ranked #3 out of the 12 "
            "or #6 out of the 24 employees in her department, and Jessica Hatton, the second, "
            "the other. Outcomes: three 1-7 ratings of Monica (task 0-2), the same three of "
            "Jessica (3-5; their condition narrates Monica's screen and its questions as "
            "asked), and which candidate you would hire (6; the condition adds Jessica's screen "
            "and the reminder page, whose two columns are one line per row, cells joined by "
            "' | '; options with the arm's ranks put in, 1 Monica, 2 Jessica, as recorded)."
        ),
        persona={"age": "age", "gender": "gender", "hiring_experience": "hiring_experience"},
        added=[s1_asked(), THEN],
    )


# --- Study 3 ---------------------------------------------------------------

S3 = "Study 3"
S3_TEXT = [
    "Imagine that you are searching online to buy a new reusable water bottle. You find two "
    "water bottles that you like on two different websites. Both websites rank-order their "
    "products, meaning they list their products in order from highest ranking to lowest.",
    "On one website, the water bottle is ranked number 2 (i.e., 2nd best) out of 8 water bottles.",
    "On the other website, the water bottle is ranked number 4 (i.e., 4th best) out of 20 water "
    "bottles.",
]
S3_QUESTION = "Which water bottle would you buy?"
S3_OPTIONS = ["The water bottle ranked 2nd out of 8", "The water bottle ranked 4th out of 20"]


def study3() -> Experiment:
    lab = S3
    check_in_printout(
        lab,
        *S3_TEXT,
        f"{S3_TEXT[1]} {S3_TEXT[2]} {S3_QUESTION} o {S3_OPTIONS[0]} (1) o {S3_OPTIONS[1]} (0)",
        # the order NOT built: the printout codes its FIRST option, 4th of 20, as 1
        f"{S3_QUESTION} o {S3_OPTIONS[1]} (1) o {S3_OPTIONS[0]} (0)",
    )
    assert picture_count(lab) == 0
    return Experiment(
        name="study3",
        label=lab,
        title="Buy a water bottle ranked 2nd of 8 on one website or one ranked 4th of 20 on "
        "another (Study 3)",
        factors=[],
        arms=[Arm(1, {}, "\n\n".join(S3_TEXT))],
        outcomes=[
            Outcome("choice", f"{S3_QUESTION} {options(*S3_OPTIONS)}", nominal(2), {1: 1, 2: 2})
        ],
        notes=(
            "Study 3 (AsPredicted #61363; March 2021), MTurk. The deposit's 439 people saw one "
            "of two orders; only the 231 who saw 2nd of 8 first are built, because the "
            "printout codes the other order's first option (4th of 20) as 1 while the codebook "
            "and every row say 1 = the shorter list (2nd of 8), and nothing in the deposit "
            "says which option those 208 people clicked. One arm, no factor. Outcome: which "
            "bottle (1 the 2nd of 8, 2 the 4th of 20; raw 1 and 0)."
        ),
        persona={"age": "age", "gender": "gender"},
    )


# --- Study 6 ---------------------------------------------------------------

S6 = "Study 6"
S6_INTRO = [
    "Restaurant survey",
    "Imagine that there is no pandemic and you can go about your normal daily activities freely.",
    "You decide you want to try a new restaurant in your neighborhood this weekend. You use "
    "Yelp, an app that provides reviews of restaurants, to find one.",
]
S6_LIST = [
    "For each restaurant, the app displays its ranking out of all the restaurants in the "
    "surrounding area. That is, each restaurant has a ranking that reflects how positively "
    "users reviewed it compared to other similar restaurants in the same neighborhood.",
    "On Yelp's list of nearby restaurants, you notice a pizzeria that is ranked as {rank} "
    "restaurants in your neighborhood.",
]
S6_RANK = {"2of8": "2nd best out of 8", "4of16": "4th best out of 16"}
S6_BEHIND = (
    "Importantly, this pizzeria is ranked behind one other/three other restaurant on Yelp's "
    "list. That is, one restaurant is/three restaurants are ranked higher than this pizzeria."
)
S6_AHEAD = (
    "Importantly, this pizzeria is ranked above six/twelve other restaurants on Yelp's list. "
    "That is, six/twelve restaurants are ranked lower than this pizzeria."
)
# The data's saliencetext for each built (list, framing) cell.
S6_SALIENCE = {("2of8", "behind"): "one", ("2of8", "ahead"): "six", ("4of16", "ahead"): "twelve"}
S6_ITEMS = [
    (
        "quality",
        "How good do you expect this pizzeria to be?",
        "Not particularly good",
        "Extremely good",
    ),
    (
        "enjoy",
        "If you were to eat at this pizzeria, how much do you think you would enjoy it?",
        "A little",
        "A lot",
    ),
    (
        "likelyvisit",
        "How likely would you be to eat at this pizzeria?",
        "Very unlikely",
        "Very likely",
    ),
    (
        "listquality",
        "What do you think about the overall quality of all of the restaurants on this list "
        "from Yelp?",
        "Very low",
        "Very high",
    ),
]
# (code, list, framing); 4of16 x behind is not built (see the docstring).
S6_CELLS = [
    (1, "2of8", "control"),
    (2, "2of8", "ahead"),
    (3, "2of8", "behind"),
    (4, "4of16", "control"),
    (5, "4of16", "ahead"),
]


def s6_framing(lst: str, framing: str) -> str | None:
    if framing == "control":
        return None
    word = S6_SALIENCE[(lst, framing)]
    if framing == "ahead":
        out = S6_AHEAD.replace("six/twelve", word)
    else:
        assert word == "one"  # the only behind arm whose words the printout settles
        out = S6_BEHIND.replace("one other/three other", "one other").replace(
            "one restaurant is/three restaurants are", "one restaurant is"
        )
    assert "/" not in out, out
    return out


def study6() -> Experiment:
    lab = S6
    for _, q, lo, hi in S6_ITEMS:
        check_in_printout(lab, f"{q} o 1 - {lo} (1)", f"o 7 - {hi} (7)")
    check_in_printout(lab, *S6_INTRO, S6_LIST[0], S6_BEHIND, S6_AHEAD)
    for r in S6_RANK.values():
        check_in_printout(lab, " ".join(S6_LIST).format(rank=r))
    assert picture_count(lab) == 0
    arms = []
    for code, lst, framing in S6_CELLS:
        parts = [*S6_INTRO, S6_LIST[0], S6_LIST[1].format(rank=S6_RANK[lst])]
        extra = s6_framing(lst, framing)
        if extra is not None:
            parts.append(extra)
        arms.append(Arm(code, {"list_length": lst, "framing": framing}, "\n\n".join(parts)))
    return Experiment(
        name="study6",
        label=lab,
        title="A pizzeria ranked 2nd of 8 or 4th of 16 on Yelp, with or without being told how "
        "many restaurants it beats or trails: how good, enjoyable and likely (Study 6)",
        factors=["list_length", "framing"],
        arms=arms,
        outcomes=[Outcome(v, q, scale(1, 7, lo, hi), identity(1, 7)) for v, q, lo, hi in S6_ITEMS],
        notes=(
            "Study 6 (AsPredicted #68091; June 2021), MTurk, 898 people in a 2 (list: 2nd of "
            "8, 4th of 16) x 3 (framing: none, ranked above six/twelve others, ranked behind "
            "one/three others) between-people design. Built: five cells, 746 people. Not "
            "built: 4th of 16 with the 'behind' framing (152 people), whose sentence the "
            "printout gives only as 'one other/three other restaurant ... one restaurant "
            "is/three restaurants are', which does not settle 'three other restaurant' versus "
            "'restaurants'. Outcomes: three 1-7 ratings of the pizzeria (one page) and the "
            "quality of the whole list (the next page), as answered."
        ),
        persona={"age": "age", "gender": "gender"},
    )


# --- Study 7 ---------------------------------------------------------------

S7 = "Study 7"
S7_TEXT = [
    "Imagine that you are a manager at a large company. One of your responsibilities is to "
    "allocate bonuses to employees.",
    "You need to decide which of two employees who work in different teams, Dave and James, "
    "will get a bonus.",
    "To inform your decision, you talk with the employees' respective supervisors. They "
    "describe the employees similarly: generally good workers, even if not the best within "
    "their teams.",
    "You ask the supervisors how these two employees do relative to their co-workers within "
    "their respective teams. Specifically, you ask them to tell you how many employees "
    "overall work in the team, and how they would rank these specific employees.",
    "The table summarizes the supervisors' answers:",
]
S7_HEAD = ["Employee name", "Number of employees in the team", "Employee rank"]
S7_QUESTION = "Which employee would you give the bonus to?"
S7_EVAL = [
    (
        "eval_employee",
        "What would you expect about the quality of the two employees?",
        "Dave is better",
        "James is better",
    ),
    (
        "eval_department",
        "What would you expect about the overall quality of the two teams the employees belong to?",
        "The small team is better",
        "The large team is better",
    ),
]
S7_RANK = {8: 2, 16: 4}  # team size -> absolute rank (asserted against set1/rank1)
# (code, format, Dave's team size)
# Only the printed layout (Dave first, in the team of 8); see DROPPED.
S7_CELLS = [(1, "absolute", 8), (2, "percentile", 8)]


def s7_table(fmt: str, dave: int) -> str:
    james = 24 - dave

    def rank(n: int) -> str:
        return str(S7_RANK[n]) if fmt == "absolute" else "25%"

    rows = [S7_HEAD, ["Dave", str(dave), rank(dave)], ["James", str(james), rank(james)]]
    return "\n".join(" | ".join(r) for r in rows)


def study7() -> Experiment:
    lab = S7
    check_in_printout(
        lab,
        *S7_TEXT,
        f"{S7_HEAD[0]} Dave James Number of employees in the team 8 16 {S7_HEAD[2]}",
        "Employee rank 2 4 Percentile ranking condition: Employee name Dave James 25% 25%",
        f"{S7_QUESTION} o Dave o James",
        "*Employee names and rank information order counterbalanced; for simplicity, we present "
        "just one of the orders below.",
    )
    for _, q, lo, hi in S7_EVAL:
        check_in_printout(lab, f"{q} o {lo} (1)", f"o {hi} (6)")
    assert picture_count(lab) == 0
    arms = [
        Arm(
            code,
            {"rank_format": fmt},
            "\n\n".join([*S7_TEXT, s7_table(fmt, dave)]),
        )
        for code, fmt, dave in S7_CELLS
    ]
    return Experiment(
        name="study7",
        label=lab,
        title="A manager gives a bonus to Dave (2nd in a team of 8) or James (4th in a team of "
        "16), shown as absolute ranks or as percentiles (Study 7)",
        factors=["rank_format"],
        arms=arms,
        outcomes=[
            Outcome(
                "choice", f"{S7_QUESTION} {options('Dave', 'James')}", nominal(2), {1: 1, 2: 2}
            ),
            *(Outcome(v, q, scale(1, 6, lo, hi), identity(1, 6)) for v, q, lo, hi in S7_EVAL),
        ],
        notes=(
            "Study 7 (AsPredicted #216257; March 2025), Prolific people managers. 800 people: "
            "absolute rank (2 in a team of 8, 4 in a team of 16) or percentile (25% in both) "
            "between people, crossed with the counterbalanced table layout. Built: the 195 "
            "who saw the one layout the printout shows (Dave first, in the team of 8). Not "
            "built: the 605 who saw one of the three layouts the printout never shows (James "
            "first, 399; Dave first in the team of 16, 206), whose table order, sentence and "
            "options could only be inferred from the data's emp1/set1 columns. One factor, "
            "rank format. Outcomes: who gets the "
            "bonus (1 Dave, 2 James, as recorded in rank or percentile), then on the next page "
            "which employee and which team you expect is better (1-6, as answered). The table "
            "is one line per row, cells joined by ' | '."
        ),
        persona={"age": "age", "gender": "gender"},
    )


# --- Supplemental Study 2 --------------------------------------------------

SS2 = "Supplemental Study 2"
SS2_INTRO = [
    "Restaurant survey",
    "Imagine that there is no pandemic and you can go about your normal daily activities freely.",
    "You decide you want to try a new restaurant in a nearby neighborhood this weekend. You use "
    "Yelp, an app that provides reviews of restaurants, to find one.",
]
SS2_LIST = [
    "You search for restaurants in two nearby neighborhoods.",
    "In each neighborhood, Yelp displays the rankings (based on reviews) for all the "
    "restaurants. That is, for each restaurant, Yelp shows a ranking that reflects how "
    "positively it is reviewed compared to other restaurants in the same neighborhood.",
    "You notice two restaurants, each in a different neighborhood:\n"
    "*Restaurant A is ranked number 2 (i.e., 2nd best) out of 8 restaurants in neighborhood A.\n"
    "*Restaurant B is ranked number 4 (i.e., 4th best) out of 16 restaurants in neighborhood B.",
]
SS2_PERCENT = (
    "That is, each restaurant is better than 75% of the other restaurants, and worse than 25% "
    "of the other restaurants, Yelp lists in their neighborhood."
)
SS2_QUESTION = "Which restaurant do you think you would prefer?"
SS2_ENDS = ("Definitely Restaurant A", "Definitely Restaurant B")


def supp2() -> Experiment:
    lab = SS2
    check_in_printout(
        lab,
        *SS2_INTRO,
        " ".join(SS2_LIST),
        f"[Percent-salient condition only] {SS2_PERCENT}",
        f"{SS2_QUESTION} o {SS2_ENDS[0]} - 1 (1)",
        f"o {SS2_ENDS[1]} - 7 (7) Display This Question: restA = 4of16",
        # the arm NOT built: Restaurant A (4th of 16) is coded 7
        f"{SS2_QUESTION} o {SS2_ENDS[0]} - 1 (7)",
    )
    assert picture_count(lab) == 0
    base = [*SS2_INTRO, *SS2_LIST]
    arms = [
        Arm(1, {"percentile_sentence": "absent"}, "\n\n".join(base)),
        Arm(2, {"percentile_sentence": "present"}, "\n\n".join([*base, SS2_PERCENT])),
    ]
    return Experiment(
        name="supp2",
        label=lab,
        title="Restaurant A ranked 2nd of 8 or Restaurant B ranked 4th of 16 in its "
        "neighbourhood, with or without their shared percentile (Supplemental Study 2)",
        factors=["percentile_sentence"],
        arms=arms,
        outcomes=[
            Outcome("preference", SS2_QUESTION, scale(1, 7, *SS2_ENDS), identity(1, 7)),
        ],
        notes=(
            "Supplemental Study 2 (AsPredicted #73214; August 2021), MTurk, 1,300 people: "
            "the percentile sentence absent (control) or present, crossed with which "
            "restaurant (A or B) is the 2nd of 8. Built: the 649 whose Restaurant A was the "
            "2nd of 8. Not built: the 651 whose Restaurant A was the 4th of 16, because the "
            "printout codes that question's 'Definitely Restaurant A' as 7 while the authors' "
            "R script treats its 7 as preferring Restaurant B, and nothing in the deposit "
            "says which end a person chose. Outcome: preference 1 (Definitely Restaurant A) "
            "to 7 (Definitely Restaurant B), as answered; the printout's end labels carry the "
            "point's number ('Definitely Restaurant A - 1'), which the instruction states."
        ),
        persona={"age": "age", "gender": "gender"},
    )


def experiments() -> list[Experiment]:
    return [study1(), study3(), study6(), study7(), supp2()]


# ---------------------------------------------------------------------------
# Coded data
# ---------------------------------------------------------------------------

AGE_RANGE = (18, 100)
# Gender labels from each printout; None = left blank (a non-answer, or joined to one).
GENDER: dict[str, dict[int, str | None]] = {
    S1: {1: "Male", 2: "Female", 3: "Non-binary / third gender / other"},
    S3: {1: "Male", 2: "Female", 3: None},  # "Other/prefer not to answer"
    S6: {1: "Male", 2: "Female", 3: "Neither of these describe me", 4: None},
    S7: {1: "Male", 2: "Female", 3: "Non-binary / third gender / other"},
    SS2: {1: "Male", 2: "Female", 3: None},  # "Something else / prefer not to say"
}
GENDER_PRINTED = {
    S1: "What is your gender o Male (1) o Female (2) o Non-binary / third gender / other (3)",
    S3: "What is your gender? o Male (1) o Female (2) o Other/prefer not to answer (3)",
    S6: "Please indicate your gender identification o Male (1) o Female (2) o Neither of these "
    "describe me (3) o I'd prefer not to say (4)",
    S7: "What is your gender o Male (1) o Female (2) o Non-binary / third gender / other (3)",
    SS2: "What is your gender? o Male (1) o Female (2) o Something else / prefer not to say (3)",
}
HIRING_Q = "Have you held a management position where you had to make hiring decisions?"
HIRING = {
    1: "Yes, I currently have this type of job",
    2: "Yes, I used to have this type of job",
    3: "No, I have never had this type of job",
}
DEPOSIT_N = {"study1": 301, "study3": 439, "study6": 898, "study7": 800, "supp2": 1300}
BUILT_N = {"study1": 301, "study3": 231, "study6": 746, "study7": 195, "supp2": 649}


def data_file(name: str) -> str:
    return f"{STUDY_ID}_{name}.csv"


def read_deposit(label: str) -> pd.DataFrame:
    """The deposit's file as it is, with each person's row number (1-based) as `row`."""
    df = pd.read_csv(DATA / f"{label} - Data.csv")
    df.insert(0, "row", range(1, len(df) + 1))
    return df


def persona(df: pd.DataFrame, label: str, age_col: str, gender_col: str) -> pd.DataFrame:
    check_in_printout(label, GENDER_PRINTED[label])
    labels = GENDER[label]
    g = df[gender_col]
    assert g.dropna().isin(list(labels)).all(), label
    age = pd.to_numeric(df[age_col], errors="coerce")
    return pd.DataFrame(
        {
            "age": age.where(age.between(*AGE_RANGE)).astype("Int64").values,
            "gender": [labels.get(int(x)) if pd.notna(x) else None for x in g],
        }
    )


def coded(
    name: str, df: pd.DataFrame, arm: pd.Series, answers: dict[str, pd.Series]
) -> pd.DataFrame:
    out = pd.DataFrame({"pid": [f"{name}_{r}" for r in df["row"]], "arm": arm.astype(int).values})
    for k, v in answers.items():
        out[k] = v.astype(int).values
    return out


def prep_study1(df: pd.DataFrame) -> pd.DataFrame:
    assert (df["firstrank"] != df["secondrank"]).all()
    assert set(df["firstrank"]) | set(df["secondrank"]) == set(S1_RANKS)
    arm = df["firstrank"].map({r: i + 1 for i, r in enumerate(S1_RANKS)})
    cols = [f"{s}{n}" for n in (1, 2) for s, *_ in S1_ITEMS] + ["choiceDV"]
    for c in cols:
        assert df[c].notna().all(), c
    out = coded("study1", df, arm, {c: df[c] for c in cols})
    check_in_printout(S1, f"{HIRING_Q} " + " ".join(f"o {v} ({k})" for k, v in HIRING.items()))
    assert df["relevant_exp"].isin(list(HIRING)).all()
    p = persona(df, S1, "age", "gender")
    p["hiring_experience"] = df["relevant_exp"].map(HIRING).values
    return pd.concat([out, p], axis=1)


def prep_study3(df: pd.DataFrame) -> pd.DataFrame:
    first = df["choice2of8"].notna()
    assert (first ^ df["choice4of20"].notna()).all()
    assert (df["choice"] == df["choice2of8"].fillna(df["choice4of20"])).all()
    assert int((~first).sum()) == 208
    df = df[first].reset_index(drop=True)
    choice = df["choice2of8"].map({1: 1, 0: 2})
    assert choice.notna().all()
    out = coded("study3", df, pd.Series(1, index=df.index), {"choice": choice})
    return pd.concat([out, persona(df, S3, "age", "gender")], axis=1)


def prep_study6(df: pd.DataFrame) -> pd.DataFrame:
    for (lst, framing), word in S6_SALIENCE.items():
        m = (df["listcond"] == lst) & (df["framingcond"] == framing)
        assert (df.loc[m, "saliencetext"] == word).all(), (lst, framing)
    assert df.loc[df["framingcond"] == "control", "saliencetext"].isna().all()
    dropped = (df["listcond"] == "4of16") & (df["framingcond"] == "behind")
    assert (df.loc[dropped, "saliencetext"] == "three").all() and int(dropped.sum()) == 152
    df = df[~dropped].reset_index(drop=True)
    cell = {(lst, fr): code for code, lst, fr in S6_CELLS}
    arm = pd.Series([cell[(a, b)] for a, b in zip(df["listcond"], df["framingcond"], strict=True)])
    cols = [v for v, *_ in S6_ITEMS]
    for c in cols:
        assert df[c].between(1, 7).all(), c
    out = coded("study6", df, arm, {c: df[c] for c in cols})
    return pd.concat([out, persona(df, S6, "Age", "Gender")], axis=1)


def prep_study7(df: pd.DataFrame) -> pd.DataFrame:
    absolute = df["rank"].notna()
    assert (absolute ^ df["percentile"].notna()).all()
    assert (absolute == df["rank_t_Page Submit"].notna()).all()
    assert (~absolute == df["percentile_t_Page Submit"].notna()).all()
    assert (df["set1"] + df["set2"] == 24).all() and (df["emp1"] != df["emp2"]).all()
    assert (df["rank1"] == df["set1"].map(S7_RANK)).all()
    assert (df["rank2"] == df["set2"].map(S7_RANK)).all()
    printed = (df["emp1"] == "Dave") & (df["set1"] == 8)  # the printout's one layout
    assert int((df["emp1"] == "James").sum()) == 399
    assert int(((df["emp1"] == "Dave") & (df["set1"] == 16)).sum()) == 206
    df = df[printed].reset_index(drop=True)
    absolute = df["rank"].notna()
    cell = {(fmt, dave): code for code, fmt, dave in S7_CELLS}
    arm = pd.Series(
        [
            cell[("absolute" if a else "percentile", int(s))]
            for a, s in zip(absolute, df["set1"], strict=True)
        ]
    )
    choice = df["rank"].fillna(df["percentile"])
    assert choice.isin([1, 2]).all()
    answers = {"choice": choice}
    for v, *_ in S7_EVAL:
        assert df[v].between(1, 6).all(), v
        answers[v] = df[v]
    out = coded("study7", df, arm, answers)
    return pd.concat([out, persona(df, S7, "age", "gender")], axis=1)


SS2_COLS = {
    ("control", "2of8"): "A2_B4_control",
    ("control", "4of16"): "A4_B2_control",
    ("percent", "2of8"): "A2_B4_percent",
    ("percent", "4of16"): "A4_B2_percent",
}


def prep_supp2(df: pd.DataFrame) -> pd.DataFrame:
    for (cond, rest), col in SS2_COLS.items():
        m = (df["rankingcond"] == cond) & (df["restA"] == rest)
        assert df.loc[m, col].notna().all(), col
        others = [c for c in SS2_COLS.values() if c != col]
        assert df.loc[m, others].isna().all().all(), col
    assert set(df["rankingcond"]) == {"control", "percent"} and set(df["restA"]) == {
        "2of8",
        "4of16",
    }
    dropped = df["restA"] == "4of16"
    assert int(dropped.sum()) == 651
    df = df[~dropped].reset_index(drop=True)
    arm = df["rankingcond"].map({"control": 1, "percent": 2})
    pref = df["A2_B4_control"].fillna(df["A2_B4_percent"])
    assert pref.between(1, 7).all()
    out = coded("supp2", df, arm, {"preference": pref})
    return pd.concat([out, persona(df, SS2, "age", "gender")], axis=1)


PREP: dict[str, Callable[[pd.DataFrame], pd.DataFrame]] = {
    "study1": prep_study1,
    "study3": prep_study3,
    "study6": prep_study6,
    "study7": prep_study7,
    "supp2": prep_supp2,
}


def prep(e: Experiment) -> pd.DataFrame:
    df = read_deposit(e.label)
    assert len(df) == DEPOSIT_N[e.name], (e.name, len(df))
    out = PREP[e.name](df)
    assert len(out) == BUILT_N[e.name], (e.name, len(out))
    assert out["pid"].is_unique
    assert set(out["arm"]) == {a.code for a in e.arms}, e.name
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
            "factors": a.factors,
            "text": a.text,
        }
        if a.items:
            arm["items"] = a.items
        arms.append(arm)
    outcomes = []
    for t, o in enumerate(e.outcomes):
        outcomes.append(
            {
                "var": o.var,
                "task_num": t,
                "question": o.question,
                "scale": o.scale,
                "response_recode": o.recode,
            }
        )
    added = ""
    if e.added:
        added = (
            " Words of OURS (CONVENTIONS, narrating what the respondent did): "
            + " ".join(f"'{w}'" for w in e.added)
            + "."
        )
    persona_note = (
        "Persona: age (years; outside 18-100 left blank) and gender (the printout's labels; a "
        "non-answer, or a label joining one to a category, left blank)"
        + (
            f', and hiring_experience, the answer to "{HIRING_Q}" in the printout\'s words.'
            if "hiring_experience" in e.persona
            else "."
        )
    )
    notes = (
        f"{PAPER}\n\nGENERATED by scripts/gen_researchbox783.py; every judgement is in its "
        f"docstring. {e.notes}\n\nWording from the box's printout '{printout_path(e.label).name}' "
        "(no .qsf is deposited), every passage asserted to occur in it word-for-word; the "
        "authors' bracketed annotations and survey mechanics are not in any condition. "
        "Screens are joined by a blank line. Typography normalised (curly quotes). No other "
        f"words added.{added} {persona_note}"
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
        "condition": {"source_vars": ["arm"], "factors": e.factors, "arms": arms},
        "outcomes": outcomes,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {k: k for k in e.persona},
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
