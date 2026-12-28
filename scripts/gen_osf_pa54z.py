#!/usr/bin/env python3
"""Write recipes/osf_pa54z_study{1,2}.yaml: five economic games under three payment schemes.

Koppel L, Lindkvist AM & Tinghög G, "Money talks? How different incentive schemes influence
prosocial behavior in economic games", Experimental Economics (2026),
doi 10.1017/eec.2026.10044. OSF pa54z, data and code CC BY 4.0 (the deposit's README:
"The data are licensed under a CC-By Attribution 4.0 International license"). Fetched 28 Dec
2026 into data/raw/osf_pa54z/ (gitignored): for each experiment the fielded Qualtrics survey
(Qualtrics-survey_study{1,2}.qsf) and its printout (survey_study{1,2}.pdf), the data
(data_study{1,2}.csv), the analysis code (.Rmd) and its knitted output (.html), the
pre-registration; the README; the payoff tables and icons the surveys show, fetched from the
Qualtrics graphic URLs the .qsf names (IM_*); the article's text (paper.txt, from the DOI
page). The registrations eg2j4 and 2q3da hold only the pre-registrations and an older copy of
the Study 1 data with Prolific IDs in it, which is not used or kept.

    uv run python scripts/gen_osf_pa54z.py --prep    # write the coded data files
    uv run python scripts/gen_osf_pa54z.py           # write the recipes
    uv run python scripts/gen_osf_pa54z.py --check   # exit 1 if a recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

THE DESIGN (the .qsf survey flow, the pre-registrations, the article). Prolific, paid
£1.50. Experiment 1, April 2023, 1,501 people, stakes of £1; Experiment 2, April 2024, 750
people who had not taken part in Experiment 1, the same survey with every stake ten times
larger. A block randomiser (evenly presented) sets `cond` to one of three payment schemes:
hyp (decisions hypothetical), one_inc (a bonus from one randomly drawn task), all_inc (a
bonus from every task). Each person reads the scheme's introduction, then plays the games in
a random order (a second block randomiser over six blocks): the dictator game, the public
goods game, the prisoner's dilemma, the ultimatum game in one randomly assigned role
(proposer or responder, its own randomiser), the trust game in one randomly assigned role
(sender or receiver, likewise), and an attention check. Then the background questions.
The data confirm the routing: every person has the dictator, public goods and prisoner's
dilemma answers, exactly one ultimatum role and exactly one trust role, and a responder or a
receiver answered every line of their screen (asserted by --prep).

ONE RECIPE PER EXPERIMENT, three arms each: the payment scheme, between people, from the
data's own `cond` (the embedded field the randomiser sets; values asserted). condition_num
0 hyp, 1 one_inc, 2 all_inc.

THE CONDITION. What the scheme changed is two screens' words, and both go in, word-for-word
from the .qsf (the printouts agree):
- the introduction (QID182 hyp, QID37 one_inc, QID185 all_inc), less the Prolific ID box
  on the same screen (survey mechanics). Its first sentence and the opening of its second
  ("In each of these tasks, we want you to") are the same in every arm, so they are the
  shared_context; each arm carries the rest of its two paragraphs.
- the "Remember:" line at the top of every game screen, shown only to its own scheme
  (display logic on `cond`; three per game block). It is the same words in all five game
  blocks of a scheme (asserted), so it is stated once, after the introduction, as the last
  paragraph of the arm's text. It is not repeated in the outcome, whose words are the same
  in every arm.
Nothing narrates the games played between the introduction and a given game: their order was
randomised and the data do not record it (no order or timing columns), so it cannot be told
(CONVENTIONS, "Narrating what the respondent did"). The introduction's "a series of tasks"
is true of every row.

UNFIELDED DRAFTS. Each .qsf also holds a "Trash / Unused Questions" block (34 questions in
Study 1, 35 in Study 2) that the survey flow never shows (asserted): among them earlier
drafts of the game texts written for the hypothetical scheme ("Imagine that the other person
receives ...", "Imagine that your choice influences ...", tags Q188-Q201), a numeracy test
and a race question. None was fielded. In the fielded game blocks only the "Remember:" lines
carry display logic (asserted), so every scheme read the same game text, and the rows say so.
The recipes cite the printout (survey_study{1,2}.pdf) as the instrument, not the .qsf: the
instrument-fidelity reviewer reads every question in a .qsf, trash included, and on the
first review called the drafts "the hypothetical version" the rows contradict.

THE OUTCOMES. Each decision is its own outcome, and its question is that game's screen
word-for-word, top to bottom, less three things:
- the "Task A" to "Task E" heading. Each game keeps its letter whatever its position, so
  with the order randomised the letter states a sequence that was false for most people
  (Task B could come first); a row cannot cite its position (CONVENTIONS, "Sequence
  signposting"; QC rule 15).
- the icon floated beside each game's text (IM_5pqC... dictator, IM_0Txe... public goods,
  IM_cNir... prisoner's dilemma, IM_6uk0... ultimatum, IM_ekyB... trust): line drawings of
  people, coins and a safe, with no words or numbers in them (read). Decoration, not
  stimulus.
- the prisoner's dilemma payoff table (Study 1 QID150, IM_51hl...; Study 2 QID232,
  IM_cNfs...) and its one sentence of introduction ("The following table provides a
  summary of the payment ..."). The table is a picture, and it restates exactly the four
  payoffs the bullet list above it gives in words (read against the pictures: £1/£1,
  £0/£1.5, £1.5/£0, £0.5/£0.5 in Study 1; £10/£10, £0/£15, £15/£0, £5/£5 in Study 2), so
  nothing a respondent learned from it is missing. The sentence is dropped with it, since it
  points at a table the row cannot show.
The games' own words "randomly assigned" (the public goods group, the trust game role) were
on screen for every row that carries them; the recipe declares them under
on_screen_construction, as QC rule 17 asks, since they describe the game, not the arm.
Paragraphs as the screen breaks them; bullet points as "- " lines; typography normalised
(curly quotes, en dashes, non-breaking spaces); the words kept, typos and all ("the amounts
that was allocated to both", "the proposer" with no full stop in "You have randomly been
assigned the role of the proposer").
Outcomes, by task_num:
  0 DG                 dictator game, amount transferred to the other person
  1 PGG                public goods game, amount contributed to the group account
  2 PD                 prisoner's dilemma, Option A or Option B
  3 UG_proposer        ultimatum game, the proposer's offer
  4-14 UG_responder_k  ultimatum game, the responder's accept or reject for offer band k
  15 TG_sender         trust game, the sender's transfer
  16-18 TG_reciever_*  trust game, the receiver's return for each possible transfer
                       (the deposit's own spelling, "reciever")
A person answers DG, PGG, PD, then either 3 or 4-14, and either 15 or 16-18: five to 17
rows. The role line ("You have randomly been assigned the role of the proposer") is part of
the question, since the role is which question was asked, not what the scheme changed.

THE STRATEGY METHOD. A responder saw all eleven offer bands on one screen, each "The
proposer offers 30-39 pence. Do you:" with Accept and Reject, under "For each of the
following offers, please indicate your choice:"; a receiver saw all three possible transfers
on one screen, each a full question with its own range. Each line is its own outcome (the
data hold one answer per line), and each row's question is the whole screen, every line
word-for-word, so a row never claims the person saw one offer alone, which they did not;
the answer to one line was given in sight of the others. Then ONE SENTENCE OF OURS names the
line this row reports (CONVENTIONS, "One stem, several labelled answer fields"), quoting the
line's own opening words:
    Report only your choice for "The proposer offers 30-39 pence."
    Report only the amount for "The sender transfers £0.3 to you."
These are the only words added anywhere. Accept and Reject are coded 1 and 2 (the .qsf's
choice ids) as an ordered pair with its two labels, a yes-or-no decision; nothing is
derived from them (the authors' minimum acceptable offer, and their exclusion of
responders who switch more than once from that measure only, are analyses, not answers).

THE PRISONER'S DILEMMA is coded 1 Option A, 2 Option B (the .qsf's choice ids) and is
NOMINAL: the letters carry no order, so the question ends with the options enumerated
(' 1 means "Option A"; 2 means "Option B".'), the corpus's form for an unordered pair.

MONEY. The unit is the instrument's, and the outcome type follows from it.
- Study 1 asked for whole pence: "Please type the amount in pence (between 0-100)", the
  text box validated as a whole number in that range (ValidNumber, NumDecimals 0; asserted
  for every amount question). The answers are integers (asserted) and are kept as typed.
  Each amount outcome is its box's range: 0-100 (DG, PGG, the proposer's offer), 0-90 (the
  sender), 0-180, 0-270 and 0-360 (the receiver at £0.3, £0.6 and £0.9; the box allowed
  the tripled amount plus the receiver's own £0.9; 82 answers from 40 receivers exceed the
  tripled transfer, so the box's range is the scale; asserted in the test). These are `wide_numeric`, in the unit the
  question itself names, so no clause is needed (researchbox1523_study3 needed one because
  its slider read in pounds and the deposit stored pence). DG, PGG, the offer and the
  transfer have 101 or fewer points and are scored by training's eval; the receiver's three
  are wider and are not, which is a property of the game, not of a choice here.
- Study 2 asked for pounds to the penny: "Please type the amount in pounds (between 0-10,
  with up to 2 decimals)", validated NumDecimals 2. Its answers carry pence (4.5, 13.5;
  none has more than two places, asserted), so each amount outcome declares `decimals: 2`
  and keeps the amount exactly as typed (CONVENTIONS, "Amounts answered in decimals"), a
  `decimal_amount`. Converting to whole pence was considered and rejected: it would put a
  unit on the row that no respondent saw, needing an added clause to say so, and a 0-1000
  pence scale is beyond the eval's 101 points anyway, so it would buy nothing. The question
  says pounds; the answer is pounds.
- The trust game's sender was told "They can transfer £0, £0.3, £0.6 or £0.9" but typed any
  whole number from 0 to 90 (Study 2: any amount 0-9). The pre-registration says such an
  answer "will be interpreted as the closest of the four fixed ... amounts"; that is the
  authors' analysis, so the rows keep what each sender typed, and the scale is the box's
  range (0-90; 0-9).

SAMPLE. Everyone in the deposit: 1,501 and 750. The authors' main analyses use every
participant; their pre-registered exclusions are already applied in the deposit (the README:
non-consenting rows removed; one duplicate Prolific ID per study, the later submission
removed), and their one robustness check (the 96 and 48 who failed the attention check) is a
re-analysis, not an exclusion, so nobody is dropped here. Ids are the deposit's row number,
prefixed s1_ or s2_; Study 2's Qualtrics ResponseId and every timestamp are left out.

PERSONA. Read from the background questions at the end (Demo + experience block):
- age, typed in years (validated 18-100; 18-76 and 18-75 here).
- gender: Female, Male, Non-binary / third gender as written; "Prefer not to say" blank.
- income, "Please state your annual family income:", 16 bands in pounds. The bands map into
  the income crosswalk as scheme gbp_osf_pa54z (named for the currency: the sample's country
  is not recorded). Study 1's option reads "£30,000 - £39,000" (the authors' code: "this was
  labelled wrong in qualtrics"; Study 2 reads "£39,999"); both sit inside "£30,000 to
  £39,999 per year" and merge there. "Prefer not to say" blank.
- education, six US-style levels as written ("No High school" ... "Post-grad"), crosswalk
  scheme osf_pa54z.
- participated_in_similar_studies, "Have you participated in studies like this one before?
  (i.e., where you choose how much money to keep for yourself versus contribute to benefit
  others)": Yes or No; "Unsure/Don't know" blank. Asked after the games; it describes the
  person's history, not anything the scheme could change.
NOT RECORDED: nationality and country of residence. Prolific's pre-screens were English
fluency, 50 or more previous studies, a 95% approval rate and a computer (both
pre-registrations and the article); none names a country. Pay, stakes and the income bands
are in pounds, which says what currency the study paid in, not where respondents lived
(CONVENTIONS, "Population": a Prolific sample with no stated country stays unknown).
Population is therefore recorded as unknown, and no background entry is written (where
cannot be sourced).

LEFT OUT. Consent, the Prolific ID box, the attention check (a check, not behaviour; 96 and
48 failed it, kept as answered elsewhere), the closing screens, and every Qualtrics metadata
column.

INDEPENDENT REFERENCE. The knitted analysis outputs (analysis_code_study{1,2}.html) print,
per scheme, the N and mean of every game measure; the test recomputes each from the BUILT
rows with the authors' own transformations (percent of endowment; the sender's typed amount
rounded to the nearest allowed transfer, ties down; the receiver's three returns summed over
the boxes' maxima, 180+270+360 in Study 1 and 9+18+27 in Study 2; the responder's lowest
accepted band, as the band midpoint, for responders who switch once from reject to accept;
the share choosing Option A) and requires agreement to the printed precision. REFERENCE
below holds those printed numbers.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_pa54z"
RAW = REPO / "data" / "raw" / STUDY_ID
RECIPES = REPO / "recipes"
LICENCE = (
    "CC BY 4.0: the OSF deposit's README.html (\"The data are licensed under a CC-By "
    'Attribution 4.0 International license"; the analysis scripts likewise). Read 28 Dec 2026.'
)
PAPER = (
    'Koppel L, Lindkvist AM & Tinghög G, "Money talks? How different incentive schemes '
    'influence prosocial behavior in economic games", Experimental Economics (2026), '
    "doi 10.1017/eec.2026.10044; OSF pa54z (pre-registrations eg2j4 and 2q3da)."
)
_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-"}

ARMS = [("hyp", "hypothetical"), ("one_inc", "one_random_task_paid"), ("all_inc", "all_tasks_paid")]
ARM_CODE = {cond: i for i, (cond, _) in enumerate(ARMS)}
INTRO_QID = {"hyp": "QID182", "one_inc": "QID37", "all_inc": "QID185"}
SHARED = (
    "In this study, you are going to complete a series of tasks, in which you will be asked "
    "to distribute money between yourself and other people. In each of these tasks, we want "
    "you to"
)

# The game blocks, by the .qsf's block description, with the letter each screen is headed by.
BLOCKS = {
    "DG": ("DG", "A"),
    "PGG": ("PGG", "B"),
    "PD": ("PD", "C"),
    "UGP": ("ULTIMATUM GAME - proposer", "D"),
    "UGR": ("ULTIMATUM GAME - responder", "D"),
    "TGS": ("TRUST GAME - trustor", "E"),
    "TGR": ("TRUST GAME - receiver", "E"),
}
# The icons beside each game's text, and the payoff table in the prisoner's dilemma: the only
# pictures in the game blocks (asserted), all left out (see the docstring).
ICONS = {
    "IM_5pqCpwVgkfCm38W",
    "IM_0TxeMMqJ8xiXVD8",
    "IM_cNirXy0OJ5A7MDI",
    "IM_6uk0YrFNZZ1Uv4y",
    "IM_ekyBpAC1G0U34HA",
}
TABLES = {"study1": "IM_51hlnawW5iIEBwO", "study2": "IM_cNfshoVZeAxvwOO"}
TABLE_SENTENCE = (
    "The following table provides a summary of the payment you and the other receives "
    "depending on the combination of your choices. Your payment is printed in bold-face; the "
    "other's payment is printed in italics."
)
UG_LINES = [f"UG_responder_{k}" for k in range(1, 12)]
TG_LINES = ["TG_reciever_03", "TG_reciever_06", "TG_reciever_09"]
AMOUNTS = ["DG", "PGG", "UG_proposer", "TG_sender", *TG_LINES]
OUTCOME_VARS = ["DG", "PGG", "PD", "UG_proposer", *UG_LINES, "TG_sender", *TG_LINES]
PD_OPTIONS = ("Option A", "Option B")
UG_OPTIONS = ("Accept", "Reject")

GENDER = {
    "Female": "Female",
    "Male": "Male",
    "Non-binary / third gender": "Non-binary / third gender",
}
INCOME_BANDS = [
    "Less than £10,000",
    "£10,000 - £19,999",
    "£20,000 - £29,999",
    "£30,000 - £39,000",  # Study 1's label; Study 2 reads £39,999
    "£30,000 - £39,999",
    "£40,000 - £49,999",
    "£50,000 - £59,999",
    "£60,000 - £69,999",
    "£70,000 - £79,999",
    "£80,000 - £99,999",
    "£100,000 - £119,999",
    "£120,000 - £149,999",
    "£150,000 - £199,999",
    "£200,000 - £249,999",
    "£250,000 - £349,999",
    "£350,000 - £499,999",
    "£500,000 or more",
]
EDUCATION = [
    "No High school",
    "High school graduate",
    "Some college",
    "2-year college",
    "4-year college",
    "Post-grad",
]
PRIOR = {"Yes": "Yes", "No": "No"}
BLANK = {"Prefer not to say", "Unsure/Don't know"}
PRIOR_FIELD = "participated_in_similar_studies"
ON_SCREEN_RANDOM = (
    "The games' own instructions, word-for-word on every screen that carries them: the public "
    "goods game's 'you will be randomly assigned to a group with three other people' and the "
    "trust game's 'You have been randomly assigned the role of the sender' / '... receiver'. "
    "They describe the game's pairing and role, which every player was told, not the payment "
    "scheme, which is the arm."
)


@dataclass(frozen=True)
class Study:
    name: str
    n: int
    unit: str  # what the amount boxes ask for
    decimals: int
    maxima: tuple[tuple[str, int], ...]  # amount outcome -> the box's maximum
    month: str

    @property
    def qsf(self) -> Path:
        return RAW / f"Study_{self.name[-1]}__Materials__Qualtrics-survey_{self.name}.qsf"

    @property
    def pdf(self) -> Path:
        return RAW / f"Study_{self.name[-1]}__Materials__survey_{self.name}.pdf"

    @property
    def csv(self) -> Path:
        return RAW / f"Study_{self.name[-1]}__Data_and_code__data_{self.name}.csv"

    @property
    def data_file(self) -> str:
        return f"{STUDY_ID}_{self.name}.csv"

    def maximum(self, var: str) -> int:
        return dict(self.maxima)[var]


S1 = Study(
    "study1",
    1501,
    "pence",
    0,
    (
        ("DG", 100),
        ("PGG", 100),
        ("UG_proposer", 100),
        ("TG_sender", 90),
        ("TG_reciever_03", 180),
        ("TG_reciever_06", 270),
        ("TG_reciever_09", 360),
    ),
    "April 2023",
)
S2 = Study(
    "study2",
    750,
    "pounds",
    2,
    (
        ("DG", 10),
        ("PGG", 10),
        ("UG_proposer", 10),
        ("TG_sender", 9),
        ("TG_reciever_03", 9),
        ("TG_reciever_06", 18),
        ("TG_reciever_09", 27),
    ),
    "April 2024",
)
STUDIES = {s.name: s for s in (S1, S2)}

# The knitted analysis outputs' per-scheme tables (analysis_code_study{1,2}.html), as printed:
# measure -> {cond: (n, mean)}. Read by the test against the built rows.
REFERENCE: dict[str, dict[str, dict[str, tuple[int, float]]]] = {
    "study1": {
        "DG_perc": {"hyp": (501, 34.194), "one_inc": (500, 34.760), "all_inc": (500, 31.924)},
        "PGG_perc": {"hyp": (501, 47.2), "one_inc": (500, 46.7), "all_inc": (500, 49.4)},
        "TG_sent_perc": {"hyp": (249, 47.791), "one_inc": (270, 48.765), "all_inc": (232, 46.121)},
        "TG_rec_perc": {"hyp": (252, 31.779), "one_inc": (230, 30.849), "all_inc": (268, 29.932)},
        "UG_prop_perc": {"hyp": (264, 44.136), "one_inc": (239, 46.904), "all_inc": (250, 45.428)},
        "UG_res_mao": {"hyp": (204, 26.740), "one_inc": (216, 26.574), "all_inc": (222, 24.640)},
        "PD_A": {"hyp": (501, 0.647), "one_inc": (500, 0.624), "all_inc": (500, 0.614)},
        "TG_rec_09_perc": {
            "hyp": (252, 34.545),
            "one_inc": (230, 33.167),
            "all_inc": (268, 32.448),
        },
    },
    "study2": {
        "DG_perc": {"hyp": (250, 36.896), "one_inc": (250, 36.502), "all_inc": (250, 39.160)},
        "PGG_perc": {"hyp": (250, 49.794), "one_inc": (250, 42.463), "all_inc": (250, 48.981)},
        "TG_sent_perc": {"hyp": (126, 50.529), "one_inc": (120, 43.889), "all_inc": (132, 49.242)},
        "TG_rec_perc": {"hyp": (124, 42.897), "one_inc": (130, 42.899), "all_inc": (118, 46.422)},
        "UG_prop_perc": {"hyp": (124, 48.057), "one_inc": (122, 47.910), "all_inc": (131, 49.344)},
        "UG_res_mao": {"hyp": (104, 3.649), "one_inc": (114, 2.702), "all_inc": (96, 2.219)},
        "PD_A": {"hyp": (250, 0.620), "one_inc": (250, 0.624), "all_inc": (250, 0.700)},
        "TG_rec_09_perc": {
            "hyp": (124, 41.756),
            "one_inc": (130, 42.379),
            "all_inc": (118, 47.034),
        },
    },
}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


def typo(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return s


def html_text(raw: str) -> str:
    """Qualtrics HTML as the screen reads: paragraphs split by blank lines, bullets as '- '.

    A raw newline in the HTML is only whitespace; <br>, </p>, </div> and list tags break the
    line, two breaks in a row make a paragraph, and consecutive bullets stay together.
    """
    s = re.sub(r"<img[^>]*>", "", raw.replace("\n", " "))
    s = re.sub(r"(?i)<li[^>]*>", "\n\x01", s)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</div>|</li>|</?ul>|<o:p>|</o:p>", "\n", s)
    s = typo(html.unescape(re.sub(r"<[^>]+>", "", s)))
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in s.split("\n")]
    out: list[str] = []
    prev_item = False
    for ln in lines:
        if not ln:
            continue
        item = ln.startswith("\x01")
        text = "- " + ln[1:].strip() if item else ln
        if out:
            out.append("\n" if item and prev_item else "\n\n")
        out.append(text)
        prev_item = item
    return "".join(out)


@cache
def qsf(study: Study) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(study.qsf.read_text())
    return data


def _elements(study: Study, kind: str) -> list[dict[str, Any]]:
    return [e for e in qsf(study)["SurveyElements"] if e["Element"] == kind]


@cache
def questions(study: Study) -> dict[str, dict[str, Any]]:
    return {e["PrimaryAttribute"]: e["Payload"] for e in _elements(study, "SQ")}


def block(study: Study, description: str) -> list[dict[str, Any]]:
    """The questions of one block, in order. Asserts the block is one page."""
    payload = _elements(study, "BL")[0]["Payload"]
    blocks = payload.values() if isinstance(payload, dict) else payload
    found = [b for b in blocks if b.get("Description", "").strip() == description]
    assert len(found) == 1, description
    elements = found[0]["BlockElements"]
    assert all(e["Type"] == "Question" for e in elements), f"{description}: not one page"
    return [questions(study)[e["QuestionID"]] for e in elements]


def shown_to(q: dict[str, Any]) -> str | None:
    """The scheme a question's display logic shows it to, or None if shown to everyone."""
    logic = q.get("DisplayLogic")
    if not logic:
        return None
    conds = re.findall(r'"RightOperand": "([^"]*)"', json.dumps(logic))
    assert len(conds) == 1 and conds[0] in ARM_CODE, conds
    return conds[0]


def _validation(q: dict[str, Any]) -> dict[str, str]:
    v: dict[str, str] = q["Validation"]["Settings"]["ValidNumber"]
    return v


@dataclass(frozen=True)
class Screen:
    """One game block: the reminder per scheme, the texts above the question, the questions."""

    reminders: dict[str, str]
    texts: list[str]
    items: dict[str, dict[str, Any]]


def screen(study: Study, game: str) -> Screen:
    desc, letter = BLOCKS[game]
    reminders: dict[str, str] = {}
    texts: list[str] = []
    items: dict[str, dict[str, Any]] = {}
    for q in block(study, desc):
        raw = q["QuestionText"]
        for im in re.findall(r"IM=(IM_\w+)", raw):
            assert im in ICONS or im == TABLES[study.name], (game, im)
        cond = shown_to(q)
        text = html_text(raw)
        if cond is not None:
            reminders[cond] = text
            continue
        if q["QuestionType"] == "DB":
            if TABLES[study.name] in raw:
                assert text == TABLE_SENTENCE, text
                continue
            heading = f"Task {letter}"
            if text.startswith(heading):
                assert not texts, "the heading opens the screen"
                text = text[len(heading) :].lstrip()
            texts.append(text)
        else:
            items[q["DataExportTag"]] = q
    assert set(reminders) == set(ARM_CODE), (game, reminders)
    assert texts, game
    return Screen(reminders, texts, items)


def check_trash_unfielded(study: Study) -> None:
    """The draft questions in the trash block are not in the survey flow."""
    payload = _elements(study, "BL")[0]["Payload"]
    blocks = payload.values() if isinstance(payload, dict) else payload
    trash = [b for b in blocks if b.get("Type") == "Trash"]
    assert len(trash) == 1 and trash[0]["Description"].startswith("Trash")
    flow = json.dumps(_elements(study, "FL")[0]["Payload"])
    assert trash[0]["ID"] not in flow, "the trash block is fielded"
    for b in blocks:
        assert b is trash[0] or b["ID"] in flow, f"block {b['Description']!r} not in the flow"


@cache
def screens(study: Study) -> dict[str, Screen]:
    check_trash_unfielded(study)
    out = {g: screen(study, g) for g in BLOCKS}
    first = out["DG"].reminders
    for g, s in out.items():
        assert s.reminders == first, f"{g}: reminders differ between game blocks"
        assert not any(t.startswith("Task ") for t in s.texts), g
    return out


def reminder(study: Study, cond: str) -> str:
    text = screens(study)["DG"].reminders[cond]
    assert text.startswith("Remember: In each task, we want you to "), text
    return text


def intro(study: Study, cond: str) -> str:
    text = html_text(questions(study)[INTRO_QID[cond]]["QuestionText"])
    assert text.startswith(SHARED + " "), text
    return text


def arm_text(study: Study, cond: str) -> str:
    """The introduction after the shared opening, then the scheme's reminder."""
    return intro(study, cond)[len(SHARED) + 1 :] + "\n\n" + reminder(study, cond)


def item_text(q: dict[str, Any]) -> str:
    return html_text(q["QuestionText"])


def check_amount(study: Study, var: str, q: dict[str, Any]) -> None:
    """The box asked for the study's unit, in the range and places the scale declares."""
    v = _validation(q)
    hi = study.maximum(var)
    assert v["Min"] == "0" and v["Max"] == str(hi), (var, v)
    assert v.get("NumDecimals") == str(study.decimals), (var, v)
    text = item_text(q)
    assert f"Please type the amount in {study.unit} (between 0-{hi}" in text, text


def _choices(q: dict[str, Any]) -> tuple[str, ...]:
    return tuple(html_text(q["Choices"][str(k)]["Display"]) for k in q["ChoiceOrder"])


def outcomes(study: Study) -> list[dict[str, Any]]:
    sc = screens(study)
    out: list[dict[str, Any]] = []

    def amount(var: str, question: str) -> None:
        scale: dict[str, Any] = {"min": 0, "max": study.maximum(var)}
        if study.decimals:
            scale["decimals"] = study.decimals
        out.append({"var": var, "task_num": len(out), "question": question, "scale": scale})

    # Dictator game, public goods game: the screen, then the question.
    for game, var in (("DG", "DG"), ("PGG", "PGG")):
        s = sc[game]
        assert list(s.items) == [var] and len(s.texts) == 1, game
        check_amount(study, var, s.items[var])
        amount(var, s.texts[0] + "\n\n" + item_text(s.items[var]))

    # Prisoner's dilemma: options enumerated, nominal.
    s = sc["PD"]
    assert list(s.items) == ["PD"] and len(s.texts) == 1
    q = s.items["PD"]
    assert _choices(q) == PD_OPTIONS and q["ChoiceOrder"] == [1, 2], _choices(q)
    out.append(
        {
            "var": "PD",
            "task_num": len(out),
            "question": s.texts[0]
            + "\n\n"
            + item_text(q)
            + f' 1 means "{PD_OPTIONS[0]}"; 2 means "{PD_OPTIONS[1]}".',
            "scale": {"min": 1, "max": 2, "nominal": True},
        }
    )

    # Ultimatum game, proposer.
    s = sc["UGP"]
    assert list(s.items) == ["UG_proposer"] and len(s.texts) == 2
    assert s.texts[1].startswith("You have randomly been assigned the role of the proposer")
    check_amount(study, "UG_proposer", s.items["UG_proposer"])
    amount("UG_proposer", "\n\n".join(s.texts) + "\n\n" + item_text(s.items["UG_proposer"]))

    # Ultimatum game, responder: the whole screen, then which line this row reports.
    s = sc["UGR"]
    assert list(s.items) == UG_LINES and len(s.texts) == 3, list(s.items)
    assert s.texts[1].startswith("You have randomly been assigned the role of the responder")
    assert s.texts[2] == "For each of the following offers, please indicate your choice:"
    lines = [item_text(s.items[v]) for v in UG_LINES]
    for line in lines:
        assert re.fullmatch(r"The proposer offers [\d.-]+ (pence|pounds)\. Do you:", line), line
    body = "\n\n".join(s.texts) + "\n\n" + "\n".join(lines)
    for var, line in zip(UG_LINES, lines, strict=True):
        q = s.items[var]
        assert _choices(q) == UG_OPTIONS and q["ChoiceOrder"] == [1, 2], _choices(q)
        label = line.removesuffix(" Do you:")
        out.append(
            {
                "var": var,
                "task_num": len(out),
                "question": f'{body}\n\nReport only your choice for "{label}"',
                "scale": {
                    "min": 1,
                    "max": 2,
                    "min_label": UG_OPTIONS[0],
                    "max_label": UG_OPTIONS[1],
                },
            }
        )

    # Trust game, sender.
    s = sc["TGS"]
    assert list(s.items) == ["TG_sender"] and len(s.texts) == 2
    assert s.texts[1] == "You have been randomly assigned the role of the sender."
    check_amount(study, "TG_sender", s.items["TG_sender"])
    amount("TG_sender", "\n\n".join(s.texts) + "\n\n" + item_text(s.items["TG_sender"]))

    # Trust game, receiver: the whole screen, then which line this row reports.
    s = sc["TGR"]
    assert list(s.items) == TG_LINES and len(s.texts) == 2, list(s.items)
    assert s.texts[1].startswith("You have been randomly assigned the role of the receiver.")
    lines = [item_text(s.items[v]) for v in TG_LINES]
    body = "\n\n".join(s.texts) + "\n\n" + "\n\n".join(lines)
    for var, line in zip(TG_LINES, lines, strict=True):
        check_amount(study, var, s.items[var])
        m = re.match(r"(The sender transfers £[\d.]+ to you\.) ", line)
        assert m, line
        amount(var, f'{body}\n\nReport only the amount for "{m.group(1)}"')

    assert [o["var"] for o in out] == OUTCOME_VARS
    return out


# ---------------------------------------------------------------------------
# The coded data
# ---------------------------------------------------------------------------


def deposit(study: Study) -> pd.DataFrame:
    df = pd.read_csv(study.csv)
    assert len(df) == study.n, len(df)
    return df


def _label(value: Any, table: dict[str, str] | list[str], what: str) -> str | None:
    """A persona answer as written, or None for a refusal; anything unknown stops the prep."""
    if value in BLANK:
        return None
    assert value in table, (what, value)
    return value if isinstance(table, list) else table[value]


def prep(study: Study) -> pd.DataFrame:
    """One row per person: id, scheme code, every answer coded, the persona."""
    df = deposit(study)
    assert set(df["cond"]) == set(ARM_CODE), set(df["cond"])
    assert (df["consent"] == "I voluntarily participate in this study").all()
    out = pd.DataFrame(
        {
            "pid": [f"s{study.name[-1]}_{i}" for i in range(1, len(df) + 1)],
            "arm": df["cond"].map(ARM_CODE).astype(int).values,
        }
    )
    # Routing: everyone played DG, PGG and PD; one ultimatum role and one trust role, whole.
    ugp, ugr = df["UG_proposer"].notna(), df[UG_LINES].notna()
    tgs, tgr = df["TG_sender"].notna(), df[TG_LINES].notna()
    assert df[["DG", "PGG", "PD"]].notna().all().all()
    assert (ugr.all(axis=1) | ~ugr.any(axis=1)).all() and (ugp ^ ugr.all(axis=1)).all()
    assert (tgr.all(axis=1) | ~tgr.any(axis=1)).all() and (tgs ^ tgr.all(axis=1)).all()
    for var in AMOUNTS:
        v = df[var]
        given = v.dropna()
        assert given.between(0, study.maximum(var)).all(), var
        cents = (given * 10**study.decimals).round(6)
        assert (cents == cents.round()).all(), f"{var}: more places than the box allowed"
        if study.decimals:
            out[var] = v.round(study.decimals).values
        else:
            out[var] = v.astype("Int64").values
    assert set(df["PD"]) == set(PD_OPTIONS)
    out["PD"] = df["PD"].map({o: i + 1 for i, o in enumerate(PD_OPTIONS)}).astype(int).values
    for var in UG_LINES:
        assert set(df[var].dropna()) <= set(UG_OPTIONS), var
        out[var] = df[var].map({o: i + 1 for i, o in enumerate(UG_OPTIONS)}).astype("Int64").values
    age = df["age"]
    assert age.between(18, 100).all() and (age == age.round()).all()
    out["age"] = age.astype(int).values
    out["gender"] = [_label(v, GENDER, "gender") for v in df["gender"]]
    out["income"] = [_label(v, INCOME_BANDS, "income") for v in df["income"]]
    out["education"] = [_label(v, EDUCATION, "education") for v in df["education"]]
    out[PRIOR_FIELD] = [_label(v, PRIOR, PRIOR_FIELD) for v in df["previous_experience"]]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLES = {
    "study1": (
        "Dictator, public goods, prisoner's dilemma, ultimatum (both roles) and trust (both "
        "roles) games at £1 stakes, with decisions hypothetical, one task paid at random, or "
        "every task paid (Experiment 1, Prolific, April 2023)"
    ),
    "study2": (
        "Dictator, public goods, prisoner's dilemma, ultimatum (both roles) and trust (both "
        "roles) games at £10 stakes, with decisions hypothetical, one task paid at random, or "
        "every task paid (Experiment 2, Prolific, April 2024)"
    ),
}


def notes(study: Study) -> str:
    unit = (
        "Amounts in whole pence, as the boxes asked (wide_numeric, the box's range)."
        if study is S1
        else "Amounts in pounds with up to two decimals, as the boxes asked (decimal_amount)."
    )
    n_people = f"{study.n:,}"
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_pa54z.py; every judgement is in its "
        f"docstring. Experiment {study.name[-1]}, Prolific, {study.month}, {n_people} people, "
        "all kept (the deposit has the authors' pre-registered exclusions applied; the "
        "attention check is a robustness re-analysis only). Three arms, the payment scheme "
        "(cond: hyp, one_inc, all_inc): the scheme's introduction and its 'Remember:' line "
        "from the top of every game screen, word-for-word from the .qsf; its printout of the "
        f"fielded survey is data/raw/{STUDY_ID}/{study.pdf.name}. Every scheme read the same game text: the "
        "'Imagine that ...' game wordings in the .qsf's 'Trash / Unused Questions' block "
        "(Q188-Q201) are unfielded drafts, a block the survey flow never shows. Nineteen outcomes, every decision of the five games in their "
        "own words: dictator, public goods, prisoner's dilemma (nominal, Option A or B), "
        "ultimatum proposer, ultimatum responder (strategy method, eleven offer bands, each "
        "Accept 1 or Reject 2), trust sender, trust receiver (strategy method, three "
        f"transfers). {unit} Roles were randomised, so a person has five to 17 rows. Left "
        "out of each screen: the 'Task A'-'Task E' heading (game order was randomised, so "
        "the letter states a false sequence), decorative icons, and the prisoner's dilemma "
        "payoff table (a picture repeating the bullet list's payoffs) with its one "
        "introducing sentence. WORDS ADDED, the only ones: after each strategy-method "
        "screen, 'Report only your choice for \"<the offer line's opening>\"' (ultimatum "
        "responder) or 'Report only the amount for \"<the transfer line's opening>\"' "
        "(trust receiver), naming the line the row reports (CONVENTIONS, 'One stem, "
        "several labelled answer fields'). Typography normalised (curly quotes, en dashes, "
        "non-breaking spaces). Persona: age, gender, annual family income (16 bands in "
        "pounds), education, and whether they had taken part in studies like this before; "
        "refusals blank. Country of residence is not recorded anywhere in the deposit, the "
        "pre-registrations or the article."
    )


def recipe(study: Study) -> dict[str, Any]:
    arms = [
        {
            "raw_values": {"arm": ARM_CODE[cond]},
            "condition_num": ARM_CODE[cond],
            "factors": {"payment_scheme": level},
            "text": arm_text(study, cond),
        }
        for cond, level in ARMS
    ]
    recode: dict[int, int] = {k: k for k in range(0, 361)} if study is S1 else {1: 1, 2: 2}
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": study.name,
        "title": TITLES[study.name],
        "data_file": study.data_file,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(study),
        "condition": {
            "source_vars": ["arm"],
            "shared_context": SHARED,
            "factors": ["payment_scheme"],
            "on_screen_construction": {"randomly assigned": ON_SCREEN_RANDOM},
            "arms": arms,
        },
        "outcomes": outcomes(study),
        "response_recode": recode,
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "gender": "gender",
            "income": "income",
            "education": "education",
            PRIOR_FIELD: PRIOR_FIELD,
        },
    }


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
            path = RAW / study.data_file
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
