#!/usr/bin/env python3
"""Write recipes/osf_z637m.yaml: an AI program or a public servant to decide Universal Credit
claims, seen from a claimant's or a taxpayer's side, with or without an appeal to a person;
UK adults rate 20 speed-accuracy trade-offs for preference and for trust in the government.

    uv run python -I scripts/gen_osf_z637m.py --prep    # check the files and write the coded CSV
    uv run python -I scripts/gen_osf_z637m.py           # write the recipe
    uv run python -I scripts/gen_osf_z637m.py --check   # exit 1 if the recipe differs

Dong M, Bonnefon J-F & Rahwan I, "Heterogeneous preferences and asymmetric insights for AI use
among welfare claimants and non-claimants", Nature Communications 16: 6973 (2025),
doi:10.1038/s41467-025-62440-3 (CC BY 4.0; PMC12307907). Data: OSF z637m. Max Planck Institute
for Human Development (Center for Humans and Machines), Berlin; UK adults on Prolific,
September 2022 (the paper's "UK balanced-sample study"; preregistered OSF 54px2, 27 Sep 2022).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_z637m/, gitignored)
  StudyB_UK.csv   the UK study, one row per person, 1,462 people, 179 columns: persona, the
                  four-cell assignment `condition`, the manipulation check, the authors' latent
                  profile columns, and 160 answer columns {self,other}_{M,H}_{s}W_{r}_{P,T}_1.
                  No participant id column; a person is their file row.
  codebook.xlsx   sheet StudyB_UK: every column's label and codes.
  cards_from_author/  the four accuracy cards of the 5% trial (3A claimant, no redress; 3B
                  taxpayer, no redress; 3C claimant, redress; 3D taxpayer, redress), SENT BY
                  MENGCHEN DONG on 31 Dec 2026 as the cards participants saw (3B is an .ai file,
                  which is a PDF). accuracy_cards_5pct.txt is their pdftotext extraction, the
                  form the reviewers read.
  Supplementary_Information_WelfareAI.docx  the paper's Supplementary Information, SENT BY THE
                  FIRST AUTHOR, Mengchen Dong, on 19 Dec 2026, who wrote that it "includes main
                  survey materials as participants read". Her Qualtrics account closed when she
                  left MPIB and no .qsf exists, so THE SI IS THE INSTRUMENT: section A.2 (the UK
                  study's texts and questions) and Supplementary Fig. 2 (word/media/image2.png,
                  the UK cards as pictures).
  paper/article.xml, article.txt  the article (Europe PMC full text), for the design, the
                  fielding month and the answer key.

THE DESIGN (paper, Methods; SI A.2; asserted in check_assignment)
2 (perspective: Universal Credit claimant / taxpayer) x 2 (human redress: no / yes) between
people; within each person all 20 cells of speed (0, 1, 2, 3 weeks faster than a public
servant's 4) x false rejection (0, 5, 10, 15, 20 % more), "shown in random order" (paper); the
order was not recorded. After each trial two 0-100 sliders: preference and trust.
  `condition` (codebook): 1 = self as claimant & AI autonomous; 2 = other as claimant & AI
  autonomous; 3 = self as claimant & human correction; 4 = other as claimant & human
  correction. "self as claimant" is the claimant perspective, "other as claimant" the taxpayer
  perspective (the codebook's preference label reads "YOUR/THE PERSON'S", the SI's claimant
  version "YOUR"). Each code's answers sit in exactly one block of 40 columns, self_M, other_M,
  self_H, other_H, and every other block is blank for that person (asserted).
  Redress is codes 3-4. The manipulation check fixes it: belief that one can appeal, M = 78.1
  (SD 24.6) in codes 3-4 and 63.2 (SD 27.5) in codes 1-2, exactly the SI's (B.2) human redress
  and no redress means. The SI prints the group sizes the other way round (redress n = 732, no
  redress n = 730); the file has 730 in codes 3-4 and 732 in 1-2, and the means, the codebook
  and the column blocks all agree with the file, so the SI's two n are transposed. Recorded,
  not acted on.
  The paper's own-perspective sample (claimants in the claimant perspective, non-claimants in
  the taxpayer perspective) is N = 739, 369 of them without redress: the file gives 739 and 369
  (claimant_status 1 = Yes, 2 = No), which also fixes the perspective codes.

WHO IS BUILT: ALL FOUR GROUPS (31 Dec 2026)
  claimant, no redress (code 1, 362 people); taxpayer, no redress (code 2, 370); claimant,
  with redress (code 3, 357); taxpayer, with redress (code 4, 373). 1,462 people, 29,240
  trials, 58,480 rows.
  Built 22 Dec 2026 with three groups: code 3 was left out because the SI shows the appeal
  paragraph only in the taxpayer's words. The author's card 3C (31 Dec 2026) gives the
  claimant's paragraph word-for-word, so code 3 is now built from it. Code 3 is appended
  after code 4 in condition numbering (conditions 60-79), so the 60 conditions built on
  22 Dec keep their numbers.

WHAT EACH ROW SAYS (the condition)
  shared_context: the study introduction's first two sentences (SI A.2.3), word-for-word
    ("Commision" kept). Its third sentence ("You will be asked to put yourself in a particular
    social role, and then evaluate 20 different descriptions ...") is survey mechanics with a
    count, dropped as CONVENTIONS "Sequence signposting" requires.
  each arm: the perspective page (SI A.2.3), word-for-word, without its comprehension check
    ("After reading the above information, please answer: You should put yourself in the
    shoes of ......"); then OURS, "You then read three cards:"; then the three cards of
    Supplementary Fig. 2, transcribed from the picture (illustrations not described,
    ledger 153):
    1 perspective card: claimant "You are applying for Universal Credit ..."; taxpayer "You are
      a regular taxpayer and currently are not applying for ...". Both say "04 weeks".
    2 speed card, the same for both perspectives (both rows of the figure): "... makes a
      decision about a claimant within NN weeks, that is, MM weeks faster than a public
      servant." The figure prints the numbers as two digits (04, 00; 01, 03), kept so.
    3 accuracy card: "The AI program also helps improve the detection of welfare fraud.
      <Moreover|However>, the AI program features a R% higher chance of false rejection.
      False rejection means that <you are actually eligible for Universal Credit payment but
      are declined | the person is actually eligible for Universal Credit payment but is
      declined> because of imperfect calculations or predictions of the AI program." The
      perspective wording is the figure's and the author's cards' (claimant, taxpayer). Rates
      print as the cards print them: "0%" and "20%" (Fig. 2), "05%" (the author's four 5%
      cards, two digits like "04 weeks"), "10%" and "15%".
      A redress arm adds the appeal paragraph, each perspective's from its own card:
      taxpayer (Fig. 2 and card 3D) "The person may appeal the welfare decision made by the AI
      program. If so, a public servant will look into the case and provide a response within
      the next 28 days."; claimant (card 3C) "You may appeal the welfare decision made by the
      AI program. If so, a public servant will look into your case and provide a response
      within the next 28 days." The cards' "28 days" graphic caption under the paragraph
      repeats the paragraph's own words and is not rendered, like the illustrations.
  THE CONNECTIVE: "Moreover" at 0% and "However" at 5-20%, for both perspectives. Built on
    22 Dec 2026 as an inference (rich) from Fig. 2 ("Moreover" on a claimant card at 0%,
    "However" on a taxpayer card at 20%). CONFIRMED for non-zero rates by the author: all
    four of her 5% cards (3A-3D) read "However", and she replied on 31 Dec 2026, "You are
    right for both points ('You may appeal' and 'However')". "Moreover" at 0% stays as
    Fig. 2 shows it; no taxpayer card at 0% is shown anywhere.
  NOT in the row, for every arm alike:
    - the two exercise trials and their comprehension checks (SI A.2.4);
    - the official-trial instructions (SI A.2.5). Only the claimant version is printed, and it
      cannot be the same for everyone: the bonus for matching "the group who are currently
      applying for or receiving Universal Credit" was paid only to people predicting the
      OTHER group (paper, Methods), so its words depended on the person's own claimant status
      as well as the perspective. No other version is shown.
    - the sliders' own sub-labels ("As a welfare claimant, you prefer:", "As a welfare
      claimant, your trust would:"): only the claimant's are printed.

OUTCOMES (SI A.2.5; codebook)
  0 preference  "To what extent do you prefer a public servant or the AI program to handle
                YOUR welfare application?" (claimant arms); taxpayer arms "THE PERSON'S"
                (codebook "YOUR/THE PERSON'S"; the US taxpayer version, SI A.1.4-A.1.5; paper
                "your/the person's"). 0 "Definitely a public servant", 50 "No preference", 100
                "Definitely the AI program" (codebook gives all three codes).
  1 trust       "If the UK government decided to replace some public servants with the AI
                program in handling welfare applications, would your trust in the government
                decrease or increase?" 0 "Decrease a lot", 50 "Neither decrease nor
                increase", 100 "Increase a lot".
  Every answer is a whole number 0-100; none is blank (asserted).
  NOT built: the manipulation check human_belief_self/other (asked once, at the end, about
  appeal), the exercise answers (not in the file), the authors' CPROB1-3 and profile columns.

PERSONA (SI A.1.2 and A.2.2, asked before the perspective was assigned)
  - age <- age (typed).
  - gender <- gender: 0 Male, 1 Female (codebook). Codes 2 (18 people) and 99 (2) carry no
    label in any document (the paper reports 1.4% "other") and are left absent.
  - ethnicity <- ethnicity: White, Black, Asian, Mixed, Other (crosswalk scheme
    uk_ons_five_group_short, already present).
  - education <- education: the seven labels of the Qualtrics scheme, identical to crosswalk
    scheme uk_rjtvg8_qualtrics_7, already present.
  - income <- income, household after tax: the codebook's 13 bands, typography only (en dash
    to hyphen). NEW crosswalk scheme uk_osf_z637m in persona_crosswalk_income.json, every band
    a merge into an existing canonical band (70-79k, 80-89k, 90-99k into "£70,000 to £99,999
    per year"); nothing new in the canonical list.
  - left_right_self_placement <- political, rendered "N on a scale from 1 (extremely liberal
    (left)) to 7 (extremely conservative (right))". The SI calls it "a 7-point scale" and the
    file holds exactly 1-7; the codebook's "0 = Extremely liberal" is not followed (no one is
    coded 0, 104 are coded 1).
  - universal_credit_recipient <- claimant_status: "Are you a recipient of Universal Credit?"
    (SI; the Prolific screener), 1 Yes, 2 No. The study's main moderator; it is the person's own
    situation, asked before the role-play perspective was assigned at random. The condition
    names a perspective, never what claimants think, so nothing in it can be matched to this
    field (CONVENTIONS, "The condition must not name ...").
  - close_family_or_friends_on_universal_credit <- claimant_witness, ever_claimed_other_benefits
    <- claimant_experience (1 Yes, 0 No), likelihood_of_applying_for_universal_credit <-
    clainmant_likelihood ("N on a scale from 0 (Very unlikely) to 100 (Very likely)"): asked
    only of non-recipients (display logic), absent for recipients.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, none approved for this build.
Its four questions are answered from the files: the assignment is `condition` (above, checked
against the SI's means and the paper's counts); the persona is above; the file has no
non-answer codes on any built column; the texts hold no questionnaire directives.

REFERENCE (tests/test_gen_osf_z637m.py). The paper's numbers are reproduced from this
script's long frame over all four groups, and the built rows are then shown to equal that
frame, cell for cell:
  - preference at 0 weeks / 0% from own perspective (N = 739): M = 45.4, SD = 28.7;
  - claimants' mean aversion over the 20 trade-offs, own perspective: 5.7 points, the largest
    8.7 (the paper's smallest, 0.1, is -0.05 in the file, not asserted);
  - preference-trust correlation over all own-perspective answers: r = 0.77 claimants, 0.84
    non-claimants;
  - SI Table 4's own-perspective average: age 37.5 (11.2), income code 4.9 (2.6), 47.1%
    claimants; SI B.2's manipulation-check means and SDs.
"""

from __future__ import annotations

import argparse
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_z637m"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "StudyB_UK.csv"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N = 1462

LICENCE = (
    "None stated on the OSF node z637m (read 22 Dec 2026). The article (Nature Communications "
    "16: 6973) is CC BY 4.0; that covers the paper, not the data. A missing licence does not "
    "block a build (rich, 9 Nov 2026). The Supplementary Information was sent by the first "
    "author, Mengchen Dong, on 19 Dec 2026 for this use."
)
PAPER = (
    'Dong M, Bonnefon J-F & Rahwan I, "Heterogeneous preferences and asymmetric insights for '
    'AI use among welfare claimants and non-claimants", Nature Communications 16: 6973 (2025), '
    "doi:10.1038/s41467-025-62440-3. Data: OSF z637m (the UK balanced-sample study, "
    "StudyB_UK.csv)."
)

# --- design ----------------------------------------------------------------------------------
# condition code -> (perspective, redress, column block).
GROUPS: dict[int, tuple[str, str, str]] = {
    1: ("claimant", "no", "self_M"),
    2: ("taxpayer", "no", "other_M"),
    3: ("claimant", "yes", "self_H"),
    4: ("taxpayer", "yes", "other_H"),
}
# Code 3 last: built on 31 Dec 2026, after the other three, so their condition numbers stay.
BUILT_GROUPS = (1, 2, 4, 3)
SPEEDS = (0, 1, 2, 3)
RATES = (0, 5, 10, 15, 20)
RATE_COL = {0: "0", 5: "05", 10: "10", 15: "15", 20: "20"}
MEASURES = {"preference": "P", "trust": "T"}


def column(group: int, speed: int, rate: int, measure: str) -> str:
    return f"{GROUPS[group][2]}_{speed}W_{RATE_COL[rate]}_{MEASURES[measure]}_1"


# --- the texts -------------------------------------------------------------------------------
# SI A.2.3, the introduction's first two sentences (its third is survey mechanics).
INTRO = (
    "This study aims to investigate how people feel about Artificial Intelligence (AI) systems "
    "making social welfare decisions. Artificial intelligence (AI) refers to systems that "
    "display intelligent behaviour by analysing their environment and taking actions - with "
    "some degree of autonomy - to achieve specific goals (The European Commision, 2018)."
)
# SI A.2.3, the perspective pages, without the comprehension check that ends each.
PERSPECTIVE_PAGE = {
    "claimant": (
        "Please put yourself in the shoes of a CLAIMANT of Universal Credit. Universal Credit "
        "is a welfare payment provided by the UK government (for more information about "
        "Universal Credit, see https://www.gov.uk/universal-credit). As a claimant of Universal "
        "Credit, you are usually unemployed (or earning a low income). You rely on the benefit "
        "to meet basic living expenses. The allowance is provided by the UK government and "
        "potentially funded by other taxpayers who pay a standard rate of their income to the "
        "government on a regular basis."
    ),
    "taxpayer": (
        "Please put yourself in the shoes of a TAXPAYER in the UK. As a taxpayer in the UK, you "
        "pay a standard rate of your income to the UK government on a regular basis. The "
        "government uses a portion of your and other taxpayers' money to support other citizens "
        "in need. For example, Universal Credit provides a welfare payment to people who are "
        "either unemployed or earning a low income (for more information about Universal "
        "Credit, see https://www.gov.uk/universal-credit)."
    ),
}
CARDS_INTRO = "You then read three cards:"  # OURS
# Supplementary Fig. 2, transcribed from the picture.
PERSPECTIVE_CARD = {
    "claimant": (
        "You are applying for Universal Credit to cover basic living costs. To receive a "
        "decision from a public servant, the average waiting time is 04 weeks."
    ),
    "taxpayer": (
        "You are a regular taxpayer and currently are not applying for or receiving any social "
        "benefit. But someone else in your city is applying for Universal Credit to cover basic "
        "living costs. To receive a decision from a public servant, the average waiting time is "
        "04 weeks."
    ),
}
WAIT = 4


def speed_card(speed: int) -> str:
    return (
        "In the meantime, the UK government has developed an AI program to automatically "
        "process Universal Credit applications. On average, the AI program makes a decision "
        f"about a claimant within {WAIT - speed:02d} weeks, that is, {speed:02d} weeks faster "
        "than a public servant."
    )


FALSE_REJECTION = {
    "claimant": "you are actually eligible for Universal Credit payment but are declined",
    "taxpayer": "the person is actually eligible for Universal Credit payment but is declined",
}
# The appeal paragraph: taxpayer from Fig. 2 and card 3D, claimant from card 3C.
REDRESS = {
    "claimant": (
        "You may appeal the welfare decision made by the AI program. If so, a public servant "
        "will look into your case and provide a response within the next 28 days."
    ),
    "taxpayer": (
        "The person may appeal the welfare decision made by the AI program. If so, a public "
        "servant will look into the case and provide a response within the next 28 days."
    ),
}


def connective(rate: int) -> str:
    """Fig. 2: "Moreover" at 0%; the author's 5% cards and reply (31 Dec 2026): "However"."""
    return "Moreover" if rate == 0 else "However"


def rate_text(rate: int) -> str:
    """As the cards print it: "0%" and "20%" (Fig. 2), "05%" (the author's 5% cards)."""
    return "0%" if rate == 0 else f"{rate:02d}%"


def accuracy_card(perspective: str, rate: int, redress: str) -> str:
    text = (
        "The AI program also helps improve the detection of welfare fraud. "
        f"{connective(rate)}, the AI program features a {rate_text(rate)} higher chance of "
        f"false rejection. False rejection means that {FALSE_REJECTION[perspective]} because "
        "of imperfect calculations or predictions of the AI program."
    )
    if redress == "yes":
        text += "\n\n" + REDRESS[perspective]
    return text


def arm_text(group: int, speed: int, rate: int) -> str:
    perspective, redress, _ = GROUPS[group]
    return "\n\n".join(
        [
            PERSPECTIVE_PAGE[perspective],
            CARDS_INTRO,
            PERSPECTIVE_CARD[perspective],
            speed_card(speed),
            accuracy_card(perspective, rate, redress),
        ]
    )


# --- outcomes --------------------------------------------------------------------------------
PREFERENCE = {
    "claimant": "To what extent do you prefer a public servant or the AI program to handle YOUR "
    "welfare application?",
    "taxpayer": "To what extent do you prefer a public servant or the AI program to handle THE "
    "PERSON'S welfare application?",
}
TRUST = (
    "If the UK government decided to replace some public servants with the AI program in "
    "handling welfare applications, would your trust in the government decrease or increase?"
)
SCALES = {
    "preference": ("Definitely a public servant", "No preference", "Definitely the AI program"),
    "trust": ("Decrease a lot", "Neither decrease nor increase", "Increase a lot"),
}

# --- persona ---------------------------------------------------------------------------------
GENDER = {0: "Male", 1: "Female"}
ETHNICITY = {1: "White", 2: "Black", 3: "Asian", 4: "Mixed", 5: "Other"}
EDUCATION = {
    1: "No formal qualifications",
    2: "Secondary education (e.g. GED/GCSE)",
    3: "High school diploma/A-levels",
    4: "Technical/community college",
    5: "Undergraduate degree (BA/BSc/other)",
    6: "Graduate degree (MA/MSc/MPhil/other)",
    7: "Doctorate degree (PhD/other)",
}
INCOME = {
    1: "Less than £10000",
    2: "£10000-£15999",
    3: "£16000-£19999",
    4: "£20000-£29999",
    5: "£30000-£39999",
    6: "£40000-£49999",
    7: "£50000-£59999",
    8: "£60000-£69999",
    9: "£70000-£79999",
    10: "£80000-£89999",
    11: "£90000-£99999",
    12: "£100000-£149999",
    13: "More than £150000",
}
YES_NO_12 = {1: "Yes", 2: "No"}
YES_NO_10 = {1: "Yes", 0: "No"}
PERSONA_FIELDS = [
    "age",
    "gender",
    "ethnicity",
    "education",
    "income",
    "left_right_self_placement",
    "universal_credit_recipient",
    "close_family_or_friends_on_universal_credit",
    "ever_claimed_other_benefits",
    "likelihood_of_applying_for_universal_credit",
]


def left_right(v: float) -> str:
    return (
        f"{int(v)} on a scale from 1 (extremely liberal (left)) to 7 (extremely conservative "
        "(right))"
    )


def likelihood(v: float) -> str:
    return f"{int(v)} on a scale from 0 (Very unlikely) to 100 (Very likely)"


# --- the data --------------------------------------------------------------------------------
@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW / DATA).copy()
    assert len(d) == N
    return d


def check_assignment() -> None:
    d = raw()
    assert set(d["condition"]) == set(GROUPS)
    for g, (_, _, block) in GROUPS.items():
        cols = [c for c in d.columns if c.startswith(block + "_")]
        assert len(cols) == 40, block
        here = d["condition"].eq(g)
        assert d.loc[here, cols].notna().all().all(), block
        assert d.loc[~here, cols].isna().all().all(), block
    # The manipulation check: SI B.2, redress M = 78.1 (SD 24.6), no redress 63.2 (27.5).
    belief = d["human_belief_self"].fillna(d["human_belief_other"])
    assert belief.notna().all()
    redress = d["condition"].isin([3, 4])
    for mask, m, sd in ((redress, 78.1, 24.6), (~redress, 63.2, 27.5)):
        assert round(belief[mask].mean(), 1) == m and round(belief[mask].std(), 1) == sd
    # The self-blocks answer human_belief_self, the other-blocks human_belief_other.
    self_side = d["condition"].isin([1, 3])
    assert d.loc[self_side, "human_belief_self"].notna().all()
    assert d.loc[~self_side, "human_belief_other"].notna().all()
    # Own perspective (paper): N = 739, 369 of them without redress.
    claimant = d["claimant_status"].eq(1)
    own = (self_side & claimant) | (~self_side & ~claimant)
    assert own.sum() == 739 and (own & ~redress).sum() == 369


def persona() -> pd.DataFrame:
    d = raw()
    assert d["age"].between(18, 100).all()
    assert set(d["gender"]) == {0, 1, 2, 99}
    out = pd.DataFrame(
        {
            "age": d["age"].astype(int),
            "gender": d["gender"].map(GENDER),
            "ethnicity": d["ethnicity"].map(ETHNICITY),
            "education": d["education"].map(EDUCATION),
            "income": d["income"].map(INCOME),
            "left_right_self_placement": d["political"].map(left_right),
            "universal_credit_recipient": d["claimant_status"].map(YES_NO_12),
            "close_family_or_friends_on_universal_credit": d["claimant_witness"].map(YES_NO_10),
            "ever_claimed_other_benefits": d["claimant_experience"].map(YES_NO_10),
            "likelihood_of_applying_for_universal_credit": d["clainmant_likelihood"].map(
                likelihood, na_action="ignore"
            ),
        }
    )
    assert set(d["political"]) == set(range(1, 8))
    for src, labels in (("ethnicity", ETHNICITY), ("education", EDUCATION), ("income", INCOME)):
        assert set(d[src]) <= set(labels), src
    assert out[["ethnicity", "education", "income"]].notna().all().all()
    # Asked of non-recipients only, and of all of them.
    recipient = d["claimant_status"].eq(1)
    for c in ("claimant_witness", "claimant_experience", "clainmant_likelihood"):
        assert d.loc[recipient, c].isna().all() and d.loc[~recipient, c].notna().all(), c
    return out


def long_frame() -> pd.DataFrame:
    """One row per person per trial, ALL FOUR groups (the reference needs group 3)."""
    check_assignment()
    d = raw()
    p = persona()
    parts = []
    for g in GROUPS:
        here = d["condition"].eq(g)
        for s in SPEEDS:
            for r in RATES:
                part = pd.DataFrame(
                    {
                        "pid": "r" + (d.index[here] + 1).astype(str),
                        "group": g,
                        "speed": s,
                        "rate": r,
                        "preference": d.loc[here, column(g, s, r, "preference")].to_numpy(),
                        "trust": d.loc[here, column(g, s, r, "trust")].to_numpy(),
                    }
                )
                parts.append(pd.concat([part, p.loc[here].reset_index(drop=True)], axis=1))
    out = pd.concat(parts, ignore_index=True)
    for m in MEASURES:
        v = out[m]
        assert v.notna().all() and v.between(0, 100).all() and (v % 1 == 0).all(), m
        out[m] = v.astype(int)
    assert len(out) == N * 20
    return out.sort_values(["group", "pid", "speed", "rate"], kind="stable").reset_index(drop=True)


def prep() -> pd.DataFrame:
    out = long_frame()
    return out[out["group"].isin(BUILT_GROUPS)].reset_index(drop=True)


# --- the recipe ------------------------------------------------------------------------------
def condition_num(group: int, speed: int, rate: int) -> int:
    return 20 * BUILT_GROUPS.index(group) + 5 * speed + RATES.index(rate)


def recipe() -> dict[str, Any]:
    arms = []
    for g in BUILT_GROUPS:
        perspective, redress, _ = GROUPS[g]
        for s in SPEEDS:
            for r in RATES:
                arm: dict[str, Any] = {
                    "raw_values": {"group": g, "speed": s, "rate": r},
                    "condition_num": condition_num(g, s, r),
                    "factors": {
                        "perspective": perspective,
                        "redress": redress,
                        "weeks_faster": str(s),
                        "more_false_rejection": f"{r}%",
                    },
                    "text": arm_text(g, s, r),
                }
                if perspective == "taxpayer":
                    arm["items"] = {0: {"outcome_question": PREFERENCE["taxpayer"]}}
                arms.append(arm)
    rejected = {
        "human_belief_self_other": "manipulation check, asked once at the end about whether one "
        "can appeal: not an outcome of a trial",
        "exercise_trials": "two practice trials with comprehension checks (SI A.2.4); their "
        "answers are not in the file",
        "trial_instructions": "the official-trial instructions (SI A.2.5): printed only for the "
        "claimant perspective, and their bonus wording depended on the person's own claimant "
        "status (paper, Methods), so no row can carry them truthfully",
        "CPROB1_CPROB3_profile": "the authors' latent profile analysis (derived)",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_z637m.py; every judgement is in its docstring.

Max Planck Institute for Human Development (Center for Humans and Machines), Berlin. UK adults
on Prolific, September 2022, balanced between Universal Credit recipients and non-recipients;
1,462 people, all in the file (people whose answer to the recipient question differed from the
Prolific screener were removed by the authors before deposit).

THE INSTRUMENT. No questionnaire is deposited and no .qsf exists (the first author's Qualtrics
account closed when she left MPIB). Mengchen Dong sent the paper's Supplementary Information on
19 Dec 2026, writing that it "includes main survey materials as participants read"; it is
treated as the instrument. Texts: SI A.2.3 and A.2.5, word-for-word after typography ("Commision"
kept). The three cards of each trial were pictures; their words are transcribed from
Supplementary Fig. 2 (the illustrations are not described). On 31 Dec 2026 she also sent the
four accuracy cards of the 5% trial, one per group (3A-3D), the only source for the claimant's
appeal paragraph. Files: data/raw/osf_z637m/Supplementary_Information_WelfareAI.docx and
data/raw/osf_z637m/cards_from_author/accuracy_cards_5pct.txt (the cards' text, pdftotext). The cards' two-digit numbers (04 weeks, 00 weeks, 05%) are kept. OURS: "You
then read three cards:".

THE EXPERIMENT. Perspective (a Universal Credit claimant, or a UK taxpayer whose fellow citizen
is applying) and human redress (no mention, or the accuracy card adds that the decision may be
appealed to a public servant who responds within 28 days) between people; within each person
all 20 trade-offs of speed (0-3 weeks faster than a public servant's 4) and accuracy (0-20% more
false rejections), in a random order that was not recorded. Each row is one trial: the
introduction, the perspective page, and that trial's three cards.

BUILT: ALL FOUR GROUPS. Claimant without redress (362 people), taxpayer without redress (370),
taxpayer with redress (373), claimant with redress (357): 1,462 people, 80 conditions, 58,480
rows. The first build (22 Dec 2026) left out claimants with redress because the SI shows the
appeal paragraph only in the taxpayer's words; the author's card 3C gives the claimant's ("You
may appeal ... look into your case ..."), and that group was added on 31 Dec 2026 as
conditions 60-79.

THE ACCURACY CARD'S CONNECTIVE. Its second sentence opens "Moreover" at 0% (Fig. 2, a claimant
card) and "However" at 5-20%, for both perspectives. First built as an inference from Fig. 2
(rich, 22 Dec 2026); confirmed for non-zero rates by the author, whose four 5% cards all read
"However" and who replied on 31 Dec 2026, "You are right for both points ('You may appeal' and
'However')". No taxpayer card at 0% is shown. Rates print as the cards print them: "0%", "05%",
"10%", "15%", "20%".

LEFT OUT OF EVERY ROW ALIKE: the introduction's third sentence (survey mechanics: "... evaluate
20 different descriptions ..."); the perspective page's comprehension check; the two exercise
trials; the official-trial instructions, printed only for claimants and worded by the person's
own claimant status (the bonus went only to people predicting the other group); the sliders'
sub-labels ("As a welfare claimant, you prefer:"), printed only for claimants.

ASSIGNMENT. `condition` (codebook: 1 self as claimant & AI autonomous, 2 other as claimant & AI
autonomous, 3 self as claimant & human correction, 4 other as claimant & human correction). Each
code's answers sit in its own block of 40 columns and nowhere else. The manipulation check
reproduces the SI's redress and no-redress means and SDs exactly (the SI's two group sizes are
transposed: the file has 730 with redress, 732 without). The paper's own-perspective counts (739;
369 without redress) are reproduced.

OUTCOMES. Preference (0 Definitely a public servant, 50 No preference, 100 Definitely the AI
program; "YOUR welfare application" for claimants, "THE PERSON'S" for taxpayers) and trust in
the government if it replaced some public servants with the AI program (0 Decrease a lot, 50
Neither decrease nor increase, 100 Increase a lot). Every answer present, whole, 0-100.

PERSONA (asked before the perspective was assigned): age, gender (codes 2 and 99, 20 people,
have no label and are left absent), ethnicity, education, household income after tax (13
bands; new crosswalk scheme uk_osf_z637m, merges only), left-right self-placement (1-7),
Universal Credit recipient (yes/no, the study's main moderator), and, for non-recipients only,
close family or friends on Universal Credit, ever claimed other benefits, and likelihood of
applying (0-100).

Checked against the paper (tests/test_gen_osf_z637m.py): preference at 0 weeks/0% from own
perspective M = 45.4, SD = 28.7; claimants' mean aversion 5.7 points (largest 8.7);
preference-trust r = 0.77 and 0.84; SI Table 4's own-perspective age, income and share of
claimants. They are computed over all four groups from the generator's long frame, and the
built rows are shown to equal that frame, answer for answer."""
    outcomes = []
    for i, (name, question) in enumerate(
        (("preference", PREFERENCE["claimant"]), ("trust", TRUST))
    ):
        lo_lab, mid_lab, hi_lab = SCALES[name]
        outcomes.append(
            {
                "var": name,
                "task_num": i,
                "question": question,
                "scale": {
                    "min": 0,
                    "max": 100,
                    "min_label": lo_lab,
                    "max_label": hi_lab,
                    "mid_label": mid_lab,
                },
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "An AI program or a public servant to decide Universal Credit claims, from a "
            "claimant's or a taxpayer's side, with or without an appeal to a public servant: "
            "preference and trust in the government over 20 speed-accuracy trade-offs "
            "(Prolific, UK, September 2022)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["group", "speed", "rate"],
            "shared_context": INTRO,
            "factors": ["perspective", "redress", "weeks_faster", "more_false_rejection"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 101)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(RAW / DATA_FILE, index=False)
        print(f"wrote {(RAW / DATA_FILE).relative_to(REPO)}")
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
