#!/usr/bin/env python3
"""Write recipes/osf_tnzsa_*.yaml: UK adults read statements by four UK MPs, then fact-checks.

    uv run python scripts/gen_osf_tnzsa.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_tnzsa.py           # write the eight recipes
    uv run python scripts/gen_osf_tnzsa.py --check   # exit 1 if any recipe differs

Prike T, Reason R, Ecker UKH, Swire-Thompson B & Lewandowsky S, "Would I lie to you? Party
affiliation is more important than Brexit in processing political misinformation", Royal
Society Open Science 10: 220508 (2023), doi:10.1098/rsos.220508 (CC BY 4.0; PMC9890089).
Data, instruments and code: OSF tnzsa. Two experiments, Prolific, residents of the UK:
E1 (20-23 March 2020, 394 people) and E2 (8 April 2020, 395 people). Four recipes each:

  osf_tnzsa_e<n>_belief_before       each statement's first belief rating (0-5)
  osf_tnzsa_e<n>_belief_after        each statement's second rating, after the fact-checks
  osf_tnzsa_e<n>_politicians_after   vote, feelings and inaccurate-claims ratings of six
                                     politicians, after both blocks of statements
  osf_tnzsa_e<n>_politicians_before  the same eighteen ratings, asked before anything was
                                     shown (the no-stimulus sentinel)

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_tnzsa/, gitignored; files.osf.io, plain User-Agent, 17 Dec 2026)
  Dissertation_Experiment_{1,2}_Would_I_Lie_To_You.qsf  the FIELDED Qualtrics surveys: the
        authority on every word (CONVENTIONS, "Source authority").
  Experiment {1,2} Anonymised Raw Data.csv  the Qualtrics exports, de-duplicated and limited to
        finished, consenting people by the authors (their cleaning script's first section),
        Prolific IDs removed: 394 and 395 people, one row each. Column names are the .qsf's
        DataExportTags (a slider's value is <tag>_1; a matrix row k is <tag>_k).
  Data Tidying and Cleaning Script Experiment {1,2}.R  the authors' exclusions and recodes.
  Experiment {1,2} Long/Wide Data.csv  the authors' analysis files (248 and 222 people). Read
        only by the test.
  Experiment {1,2} survey.pdf, Pre-Registration Final.pdf  prints and the pre-registration.
  paper/pmc.xml, paper/pmc.txt  the published article (PMC9890089), for the answer key.

LICENCE. The OSF node states no licence (recorded; a missing licence does not block a build,
rich 9 Nov 2026). The article is CC BY 4.0.

WHO IS BUILT. Everyone in the export: 394 (E1) and 395 (E2), each with every answer. The
authors analyse 248 and 222: they drop anyone who missed either political check question
(the Prime Minister; the 2019 election result), anyone who said they paid no attention, and
anyone who did not support Labour or the Conservatives or had no Brexit position (the paper,
section 2.1; the cleaning scripts' filters). Those people saw the same screens and their
answers are real, so they are rows here (the 3krjz precedent). The answer key applies the
authors' filters to the built rows and reproduces the paper on their 248 and 222.

THE DESIGN (the .qsf survey flows; asserted in check_instrument)
Information sheet, consent, demographics (E1 includes party support; E2 has a separate Brexit
block), the BASELINE: vote likelihood, feeling thermometer and inaccurate-claims percentage for
six politicians (Boris Johnson, Kate Hoey, Jeremy Corbyn, Nick Boles, Jess Phillips, Chris
Grayling), two political check questions, then a block randomiser (SubSet 8, even presentation)
sets Ratio 1-8 and a branch per Ratio shows two politician BLOCKS in a fixed order and then the
same eighteen ratings again. E1 pairs one Conservative with one Labour MP of the same Brexit
side (Boles + Phillips, Grayling + Hoey); E2 pairs two MPs of one party who differ on Brexit
(Boles + Grayling, Phillips + Hoey). Within each pair the order is counterbalanced. Each pair
is shown either BALANCED (four true and four false statements per politician, the "4/4" blocks)
or MOSTLY MYTHS (the four false and ONE true statement, the "4/1" blocks, whose rating page
draws the true statement at random from four: Qualtrics RandomSubSet, TotalRandSubset 1). The
export records which true statement each person saw: the only answered one of the four.
After the blocks: E1 asks the Brexit questions, E2 the party questions (both after treatment),
then a self-report of attention and a debrief.

A POLITICIAN'S BLOCK, as fielded (four Qualtrics blocks, each its own page):
  intro      "Thank you! We will now present you with various statements made by ..." and a
             short biography (E1: domestic record; E2: Brexit stance).
  ratings    one page: each statement with "On a scale between 0-5, do you believe <name>'
             statement to be true?" and a slider, 0 Definitely False .. 5 Definitely True.
             Balanced pages are in a random order per person (block option RandomizeQuestions
             "RandomWithXPerPage", QuestionsPerPage 0: Qualtrics question randomisation, not
             recorded in the export; the paper: "the presentation of statements within each
             block was randomized"); mostly-myths pages (Randomization.Advanced) show the four
             false statements in a random order and the true one first (Phillips, Hoey) or last
             (Boles, Grayling).
  corrections one page, in a random order (RandomWithXPerPage again, not recorded): each
             shown statement again, "This is true" / "This is
             false", the explanation, and "You previously rated this question a <the person's
             own first rating> out of 5 (0 = definitely false, 5 = definitely true)".
  re-rate    one page: "Thank you! Given what you read previously, we now ask that you re-rate
             your belief in the following items." and the same rating items in a random order.

WHAT EACH ROW SAYS (the condition)
  belief_before: for the FIRST politician, their block up to and including the ratings page;
      for the SECOND, the whole first block and then their own up to the ratings page. The
      row's own item is one on that page and is its outcome (the item's own text).
  belief_after: the same, but the row's own block runs to its re-rate page.
  politicians_after: both whole blocks in the person's order.
  politicians_before: "No stimulus was shown; the question was asked of everyone."
  Every word on the screens is the .qsf's, word-for-word after typography (curly quotes, &nbsp;,
  &quot; and &#39;). Lines break where the page broke (p, div, br); inline tags add nothing.
  WORDS OF OURS (narration of what the respondent did, true for everyone in the arm;
  CONVENTIONS, "Narrating what the respondent did"), all listed in NARRATION below:
    "You read:" / "Next you read:" before an intro; "Then you were shown, on one page (its
    items in a random order that was not recorded):" before a balanced ratings page, "Then you
    were shown, on one page (the order of these items was partly random and was not
    recorded):" before a mostly-myths one (the true item in its fixed slot); and "Then you
    read, on one page (its items in a random order that was not recorded):" before the
    corrections and before the re-rate page. Under a random-order clause the items are listed
    in the .qsf's order. Which blocks are random is read from the .qsf and asserted
    (check_block_orders): the intro blocks carry no randomisation of either kind.
  THE PIPED OWN RATING. Each correction printed the person's own first rating of that
  statement. A row never states a respondent's own earlier answer (rich, 19 Nov 2026), so the
  fill is replaced by one clause of ours: "(here the screen showed your earlier rating of this
  statement)", the DEL wave 4 cost-of-living treatment ("(here the screen showed your answer
  ...)"). Every correction a row cites follows a rating that person gave (asserted: nobody
  skipped one), so the clause is true for every row. The fill's spacing varies in the source
  ("a${..}", "${..}out of 5") and is normalised; one item prints a stray "}" after the fill
  (Phillips's balanced M3, in both experiments), which respondents saw beside their number, so
  it is kept: "a (here the screen ...)} out of 5" (CONVENTIONS, "A script error on screen").
  WITHIN-PERSON ORDER (the CONVENTIONS rule for repeated measures within one block: everything
  shown up to and including the row's own screen, in the person's order, which the Ratio fixes).
  The osf_stbeq shortcut, each row carrying its own block only, was considered and REJECTED on
  the evidence: the mean first rating moves with block position (E1 balanced 2.57 first vs 2.75
  second, mostly myths 2.55 vs 2.63; E2 2.54 vs 2.71 and 2.62 vs 2.47; printed by --prep). The
  second politician's first ratings follow a page of fact-checks about the first, so that page
  is part of what they answered.

ARMS
  belief recipes: per person, one condition column per politician shown, arm_<politician>, so a
  person's two politicians are two conditions (Outcome.condition_var, as osf_stbeq E2). Codes:
  first block 1000 + 100 x Ratio + 10 x its variant; second block 2000 + 100 x Ratio + 10 x the
  first's variant + its own. A variant is 0 for balanced and k for mostly myths with true
  statement Tk shown. Factors: block, preceding_block, each a label "<politician>_<balanced |
  mostly_myths>[_Tk]" ("none" for nothing before). Single labels rather than separate
  politician / proportion / item factors, which are nested and leave QC rule 5 no minimal pair
  to test.
  politicians_after: arm_end = 100 x Ratio + 10 x first variant + second variant. Factors:
  first_block, second_block (same labels).
  Only cells somebody was drawn into are declared (a mostly-myths pair has 16 combinations of
  true items for about 45 people), so a few combinations are absent; condition_num is the
  declared order.
  STATEMENT KEYS T1-T4 (true) and M1-M4 (false) follow the balanced rating page's order, which
  is also the authors' TrueState1-4 / MythState1-4; mostly-myths items are matched to them by
  the quoted words (asserted one-to-one).

OUTCOMES
  belief_before / belief_after: one outcome per rating item of each block variant (its export
  column is distinct): question = the item's own text, "<statement>\\n<question>", word-for-word
  from its own block, typos kept: Boles and Phillips "On a scale between 0-5, do you believe
  Nick Boles' statement to be true?"; Hoey "... do you believe Kate Hoey's' statement ...";
  Grayling "On a scale of 0-5. do you believe Grayling's statement to be true?" (E1; E2 has a
  comma); statement lines differ by a comma here and there ("In 2015. Nick Boles said"). Scale
  0-5, 0 "Definitely False", 5 "Definitely True" (the slider's labels; it snaps to whole
  numbers).
  politicians_*: for each of the six politicians, in the matrix's order:
    vote     "If you lived in their constituency, how likely would you be to vote for the
             following MPs?\\n<row label>", 1 "Not at all Likely", 3 "Moderately Likely",
             5 "Very Likely" (the five labels: Not at all Likely, Not Likely, Moderately
             Likely, Likely, Very Likely).
    feelings the thermometer's instruction (baseline: "We'd like to ask you about your feelings
             ..."; after: "We are again interested in your feelings ...") then the row label,
             0-100 (a slider that snaps to tens, starting at 50; no end labels, the
             instruction carries the meaning). Every answer is a multiple of ten (asserted).
    claims   "On a day-to-day basis, what percentage of the claims made by these politicians
             are inaccurate ?\\n<row label>", 0-100, the same slider. (The space before "?"
             is the source's.)
  The after page exists as two Qualtrics blocks (different Ratios); their words are identical
  (asserted) and each person answered exactly one, so they are coalesced into one outcome.

PERSONA (asked before any statement; word-for-word labels)
  both: year_of_birth (Q6, a slider), gender (Q7; "Prefer Not To Say" left empty),
        education_level (Q8: the instrument's five labels; the crosswalk holds only one of them,
        so kept under its own name as osf_stbeq does), interest_in_politics_0_to_100 (Q9),
        understanding_of_politics_0_to_100 (Q10).
  E1:   party_id (Q11, "Generally speaking, would you consider yourself a supporter of the..."
        Conservatives / Labour Party / Liberal Democrats / Other), party_affiliation_strength
        (Q12-Q14, whichever was shown), social_views (Q16: Liberal / Conservative / Moderate /
        Haven't thought much about it).
  E2:   brexit_referendum_vote_intention (Q11 "If there was another Brexit referendum, which way
        would you be inclined to vote?": Remain / Leave / Undecided), brexit_effect_on_economy
        (Q12), brexit_effect_on_life_in_britain (Q13).
  NOT persona: E1's Brexit questions and E2's party questions (asked after the statements);
  the baseline politician ratings (outcomes, in their own recipe); the two check questions
  (a knowledge test); free-text "Other" party (Q15 / Q234); the social-strength follow-ups.
  Party and Brexit stance are the study's own moderators. No condition says what a party's or
  a side's supporters think (CONVENTIONS, "The condition must not name the respondent's own
  persona category"): the E2 biographies say how each MP voted, which is about the MP.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is Ratio plus the answered true item;
the persona is above; the instrument has no non-answer labels on any outcome; the conditions
carry no questionnaire directives (the one piped field is handled above).

ANSWER KEY (tests/test_gen_osf_tnzsa.py, from the BUILT rows, on the authors' 248 and 222):
the paper's sample counts, and its follow-up paired t-tests: E1 myth belief change by myth
proportion, vote and feelings change by party congruence, inaccurate claims by myth proportion
and party congruence; E2 fact and myth belief change, vote and feelings change by Brexit
congruence.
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
STUDY_ID = "osf_tnzsa"
RAW = REPO / "data" / "raw" / STUDY_ID
EXPS = ("e1", "e2")
QSF = {e: RAW / f"Dissertation_Experiment_{e[1]}_Would_I_Lie_To_You.qsf" for e in EXPS}
EXPORT = {e: RAW / f"Experiment {e[1]} Anonymised Raw Data.csv" for e in EXPS}
N_PEOPLE = {"e1": 394, "e2": 395}
KINDS = ("belief_before", "belief_after", "politicians_after", "politicians_before")
RECIPES = tuple(f"{e}_{k}" for e in EXPS for k in KINDS)

POLS = ("boles", "phillips", "grayling", "hoey")  # the four statement sources, index = code
SURNAME = {"boles": "Boles", "phillips": "Phillips", "grayling": "Grayling", "hoey": "Hoey"}
FULLNAME = {
    "boles": "Nick Boles",
    "phillips": "Jess Phillips",
    "grayling": "Chris Grayling",
    "hoey": "Kate Hoey",
}
# The six politicians of the attitude matrices, in the .qsf's choice order (choice k -> _k).
RATED = ("johnson", "hoey", "corbyn", "boles", "phillips", "grayling")
RATED_LABEL = (
    "Boris Johnson",
    "Kate Hoey (Labour MP)",
    "Jeremy Corbyn",
    "Nick Boles (Conservative MP)",
    "Jess Phillips (Labour MP)",
    "Chris Grayling (Conservative MP)",
)
MEASURES = ("vote", "feelings", "claims")
STMTS = ("T1", "T2", "T3", "T4", "M1", "M2", "M3", "M4")

# Expected design per Ratio: (set, first politician, second politician). Asserted.
DESIGN = {
    "e1": {
        1: ("4/4", "boles", "phillips"),
        2: ("4/4", "phillips", "boles"),
        3: ("4/4", "grayling", "hoey"),
        4: ("4/4", "hoey", "grayling"),
        5: ("4/1", "boles", "phillips"),
        6: ("4/1", "phillips", "boles"),
        7: ("4/1", "grayling", "hoey"),
        8: ("4/1", "hoey", "grayling"),
    },
    "e2": {
        1: ("4/4", "boles", "grayling"),
        2: ("4/4", "grayling", "boles"),
        3: ("4/1", "boles", "grayling"),
        4: ("4/1", "grayling", "boles"),
        5: ("4/4", "phillips", "hoey"),
        6: ("4/4", "hoey", "phillips"),
        7: ("4/1", "hoey", "phillips"),
        8: ("4/1", "phillips", "hoey"),
    },
}
SET_NAME = {"4/4": "balanced", "4/1": "mostly_myths"}
SET_CODE = {"4/4": "b", "4/1": "m"}

# --- words of ours (all of them) ------------------------------------------------------------
READ_FIRST = "You read:"
READ_NEXT = "Next you read:"
RATINGS_LEAD = (
    "Then you were shown, on one page (its items in a random order that was not recorded):"
)
RATINGS_LEAD_RANDOM = (
    "Then you were shown, on one page (the order of these items was partly random and was not "
    "recorded):"
)
RERATE_LEAD = "Then you read, on one page (its items in a random order that was not recorded):"
CORRECTIONS_LEAD = RERATE_LEAD  # both pages are randomised and unrecorded
OWN_RATING = "(here the screen showed your earlier rating of this statement)"
SENTINEL = "No stimulus was shown; the question was asked of everyone."
NARRATION = (
    READ_FIRST,
    READ_NEXT,
    RATINGS_LEAD,
    RATINGS_LEAD_RANDOM,
    RERATE_LEAD,
    OWN_RATING,
)


# --- reading the instrument ---------------------------------------------------------------
def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " ", "–": "-", "—": "-"}.items():
        s = s.replace(a, b)
    return re.sub(r"[ \t]+", " ", s).strip()


def lines(h: str) -> list[str]:
    """Screen text as lines: p, div and br break a line; inline tags add nothing; source
    newlines are HTML whitespace."""
    h = re.sub(r"\s+", " ", h)
    h = re.sub(r"<(?:br|/?div|/?p)\b[^>]*>", "\n", h)
    h = html.unescape(re.sub(r"<[^>]+>", "", h))
    out = [norm(x) for x in h.split("\n")]
    return [x for x in out if x]


def text(h: str) -> str:
    return "\n".join(lines(h))


@cache
def qsf(exp: str) -> dict[str, Any]:
    out: dict[str, Any] = json.loads(QSF[exp].read_text())
    return out


@cache
def questions(exp: str) -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["QuestionID"]: e["Payload"]
        for e in qsf(exp)["SurveyElements"]
        if e["Element"] == "SQ"
    }


@cache
def blocks(exp: str) -> dict[str, dict[str, Any]]:
    out = {}
    for e in qsf(exp)["SurveyElements"]:
        if e["Element"] == "BL":
            payload = e["Payload"]
            for b in payload.values() if isinstance(payload, dict) else payload:
                if isinstance(b, dict):
                    out[b["ID"]] = b
    return out


def block_qids(exp: str, block_id: str, breaks: bool = False) -> list[str]:
    """The block's questions in order; a page break inside is refused unless `breaks`."""
    els = blocks(exp)[block_id]["BlockElements"]
    if breaks:
        els = [x for x in els if x["Type"] != "Page Break"]
    assert all(x["Type"] == "Question" for x in els), (exp, block_id, "a page break")
    return [x["QuestionID"] for x in els]


def flow(exp: str) -> list[dict[str, Any]]:
    fl = next(e for e in qsf(exp)["SurveyElements"] if e["Element"] == "FL")
    out: list[dict[str, Any]] = fl["Payload"]["Flow"]
    return out


def tag(exp: str, qid: str) -> str:
    return str(questions(exp)[qid]["DataExportTag"])


def qtext(exp: str, qid: str) -> str:
    return text(questions(exp)[qid]["QuestionText"])


def quoted(s: str) -> str:
    """The words a statement quotes: between the first and last double quote."""
    m = re.search(r'"(.*)"', s, re.S)
    assert m, s
    return m.group(1).strip()


# The line that piped the person's own first rating. Its spacing varies in the source ("a${..}",
# "${..}out of 5"), and one item prints a stray "}" after the fill ("${q://QID393/TotalSum}}"),
# which respondents saw as a brace after their number. Spacing is typography and is normalised;
# the brace is on the screen and is kept (CONVENTIONS, "A script error on screen").
FILL_LINE = re.compile(
    r"You previously rated this question a ?\$\{q://(?P<qid>QID\d+)/TotalSum\}(?P<brace>\}?) ?out of 5"
)
SCALE_REMINDERS = (
    "(0 = definitely false, 5 = definitely true)",
    "(0 = definitely false, 5= definitely true)",
    "(0 = definitely false, 5= definitely true).",
    "(0 = definitely false, 5 = definitely true).",
)


def own_rating_clause(line: str) -> str:
    m = FILL_LINE.fullmatch(line)
    if not m:
        return line
    return f"You previously rated this question a {OWN_RATING}{m['brace']} out of 5"


@dataclass(frozen=True)
class Item:
    key: str  # T1..T4 / M1..M4
    rating_qid: str
    rating_col: str  # export column of the first rating
    rating_text: str  # the item as shown (statement \n question)
    correction_text: str  # with the fill replaced by OWN_RATING
    rerate_qid: str
    rerate_col: str
    rerate_text: str


@dataclass(frozen=True)
class Block:
    exp: str
    pol: str
    set: str  # "4/4" | "4/1"
    intro: str
    items: dict[str, Item]  # by key
    rating_order: tuple[str, ...]  # display structure; "*" = the drawn true item's slot
    rerate_header: str


def order_mode(exp: str, block_id: str) -> str:
    """'fixed', 'random' (RandomizeQuestions RandomWithXPerPage: every question shuffled) or
    'advanced' (Randomization.Advanced: the block's own fixed/random/subset slots)."""
    opts = blocks(exp)[block_id].get("Options", {})
    rq = opts.get("RandomizeQuestions", "false")
    adv = _random(exp, block_id)
    if rq == "RandomWithXPerPage":
        assert opts["Randomization"]["Advanced"].get("QuestionsPerPage") in (0, "0"), block_id
        assert not adv.get("RandomizeAll") and not adv.get("RandomSubSet"), block_id
        return "random"
    if rq == "Advanced":
        assert adv.get("RandomizeAll") or adv.get("RandomSubSet"), block_id
        return "advanced"
    assert rq in ("false", False) and not adv.get("RandomizeAll"), (block_id, rq)
    return "fixed"


def check_block_orders(exp: str) -> None:
    """The order each narrated page had, from the .qsf: intros fixed (narrated with no order
    clause), balanced ratings and every corrections page fully random, mostly-myths ratings and
    every re-rate page 'advanced'."""
    want = {(0, "4/4"): "fixed", (1, "4/4"): "random", (2, "4/4"): "random",
            (3, "4/4"): "advanced", (0, "4/1"): "fixed", (1, "4/1"): "advanced",
            (2, "4/1"): "random", (3, "4/1"): "advanced"}  # fmt: skip
    for ids in design_flow(exp).values():
        st = "4/4" if "4/4" in desc(exp, ids[1]) else "4/1"
        for i, bid in enumerate(ids[:8]):
            got = order_mode(exp, bid)
            assert got == want[(i % 4, st)], (exp, desc(exp, bid), got)


def _random(exp: str, block_id: str) -> dict[str, Any]:
    r = blocks(exp)[block_id].get("Options", {}).get("Randomization")
    return r["Advanced"] if isinstance(r, dict) and "Advanced" in r else {}


@cache
def politician_blocks(exp: str) -> dict[tuple[str, str], Block]:
    """(politician, set) -> its four blocks, read and checked."""
    branches = design_flow(exp)
    seen: dict[tuple[str, str], tuple[str, ...]] = {}
    for ids in branches.values():
        for i in (0, 4):
            pol = pol_of(exp, ids[i])
            st = "4/4" if "4/4" in desc(exp, ids[i + 1]) else "4/1"
            seen.setdefault((pol, st), tuple(ids[i : i + 4]))
            assert seen[(pol, st)] == tuple(ids[i : i + 4]), (exp, pol, st)
    assert len(seen) == 8, seen
    balanced = {p: read_block(exp, p, "4/4", seen[(p, "4/4")], None) for p in POLS}
    out = {}
    for (p, st), ids in seen.items():
        out[(p, st)] = balanced[p] if st == "4/4" else read_block(exp, p, st, ids, balanced[p])
    return out


def desc(exp: str, block_id: str) -> str:
    return str(blocks(exp)[block_id]["Description"])


def pol_of(exp: str, block_id: str) -> str:
    d = desc(exp, block_id)
    (pol,) = [p for p in POLS if SURNAME[p] in d]
    return pol


def read_block(exp: str, pol: str, st: str, ids: tuple[str, ...], balanced: Block | None) -> Block:
    intro_id, rating_id, corr_id, rerate_id = ids
    name = FULLNAME[pol]
    (intro_qid,) = block_qids(exp, intro_id)
    intro = qtext(exp, intro_qid)
    assert intro.startswith("Thank you! We will now present you with various statements made by")
    assert name in intro.split("\n")[0], (exp, pol)
    rating = block_qids(exp, rating_id)
    corr = block_qids(exp, corr_id)
    rerate = block_qids(exp, rerate_id)
    assert len(rating) == 8 and len(corr) == 8 and len(rerate) == 9
    for q in rating + rerate[1:]:
        p = questions(exp)[q]
        assert p["QuestionType"] == "Slider", q
        cfg = p["Configuration"]
        assert (cfg["CSSliderMin"], cfg["CSSliderMax"]) == (0, 5), q
        assert [v["Display"] for v in p["Labels"].values()] == [
            "Definitely False",
            "Definitely True",
        ]
        last = qtext(exp, q).split("\n")[-1]
        assert last.startswith("On a scale") and SURNAME[pol] in last, (q, last)
        assert len(qtext(exp, q).split("\n")) == 2, (q, qtext(exp, q))
    header = qtext(exp, rerate[0])
    assert header == (
        "Thank you! Given what you read previously, we now ask that you re-rate your belief in "
        "the following items."
    ), header
    # Randomisation (check_block_orders asserts the mode of every block): balanced ratings are
    # shuffled whole (RandomWithXPerPage); mostly-myths ratings draw one true item into a fixed
    # slot; every re-rate page randomises all eight after its fixed header.
    rr = _random(exp, rerate_id)
    assert rr["FixedOrder"][0] == rerate[0] and rr["RandomizeAll"] == rerate[1:], (exp, pol, st)
    ra = _random(exp, rating_id)
    if st == "4/4":
        assert order_mode(exp, rating_id) == "random", (exp, pol)
        facts, myths = rating[:4], rating[4:]
        order: tuple[str, ...] = tuple(rating)
    else:
        facts, myths = ra["RandomSubSet"], ra["RandomizeAll"]
        assert ra["TotalRandSubset"] == 1 and sorted(facts + myths) == sorted(rating)
        slots = ra["FixedOrder"]
        assert sorted(slots) == ["{~Randomized~}"] * 4 + ["{~SubSet~}"], slots
        order = tuple("*" if s == "{~SubSet~}" else "~" for s in slots)
    # Corrections: each pipes its own rating item's value; verdict per item.
    corr_of: dict[str, str] = {}
    for q in corr:
        h = questions(exp)[q]["QuestionText"]
        (ref,) = re.findall(r"\$\{q://(QID\d+)/TotalSum\}", h)
        corr_of[ref] = q
    assert set(corr_of) == set(rating), (exp, pol, st)
    # Re-rate items: matched to rating items by the words quoted.
    by_words = {quoted(qtext(exp, q)): q for q in rating}
    assert len(by_words) == 8
    rerate_of = {}
    for q in rerate[1:]:
        r = by_words[quoted(qtext(exp, q))]
        dl = json.dumps(questions(exp)[q].get("DisplayLogic", {}))
        refs = set(re.findall(r'"QuestionID": "(QID\d+)"', dl))
        assert refs <= {r, corr_of[r]}, (q, refs, r)  # display logic names its own item
        rerate_of[r] = q
    assert set(rerate_of) == set(rating)
    items: dict[str, Item] = {}
    for q in rating:
        verdict_true = q in facts
        corr_lines = lines(questions(exp)[corr_of[q]]["QuestionText"])
        verdicts = [x for x in corr_lines if x in ("This is true", "This is false")]
        assert verdicts == ["This is true" if verdict_true else "This is false"], corr_lines
        fills = [x for x in corr_lines if "${q://" in x]
        assert len(fills) == 1 and FILL_LINE.fullmatch(fills[0]), fills
        assert FILL_LINE.fullmatch(fills[0])["qid"] == q, (corr_of[q], fills)  # type: ignore[index]
        assert corr_lines[-1] in SCALE_REMINDERS, corr_lines[-1]
        corr_text = "\n".join(own_rating_clause(x) for x in corr_lines)
        words = quoted(qtext(exp, q))
        if balanced is None:
            group = facts if verdict_true else myths
            key = ("T" if verdict_true else "M") + str(group.index(q) + 1)
        else:
            (key,) = [k for k, it in balanced.items.items() if quoted(it.rating_text) == words]
            assert key.startswith("T") == verdict_true, (exp, pol, key)
        items[key] = Item(
            key=key,
            rating_qid=q,
            rating_col=f"{tag(exp, q)}_1",
            rating_text=qtext(exp, q),
            correction_text=corr_text,
            rerate_qid=rerate_of[q],
            rerate_col=f"{tag(exp, rerate_of[q])}_1",
            rerate_text=qtext(exp, rerate_of[q]),
        )
    assert sorted(items) == sorted(STMTS)
    if st == "4/4":
        order = tuple(next(k for k, it in items.items() if it.rating_qid == q) for q in order)
        assert order == STMTS, order  # the balanced page lists T1-T4 then M1-M4
    return Block(exp, pol, st, intro, items, order, header)


def design_flow(exp: str) -> dict[int, list[str]]:
    """Ratio -> the nine block ids its branch shows; asserts the randomiser and DESIGN."""
    f = flow(exp)
    (rnd,) = [x for x in f if x["Type"] == "BlockRandomizer"]
    assert int(rnd["SubSet"]) == 8 and rnd["EvenPresentation"] is True
    ratios = [x["EmbeddedData"][0] for x in rnd["Flow"]]
    assert [(d["Field"], d["Value"]) for d in ratios] == [("Ratio", str(i)) for i in range(1, 9)]
    out: dict[int, list[str]] = {}
    for x in f:
        if x["Type"] != "Branch":
            continue
        ops = re.findall(r'"LeftOperand": "Ratio".*?"RightOperand": "(\d+)"', json.dumps(x))
        if not ops:
            continue
        (r,) = ops
        out[int(r)] = [b["ID"] for b in x["Flow"]]
    assert sorted(out) == list(range(1, 9))
    for r, ids in out.items():
        assert len(ids) == 9, (exp, r)
        st, first, second = DESIGN[exp][r]
        assert pol_of(exp, ids[0]) == first and pol_of(exp, ids[4]) == second, (exp, r)
        for i in (1, 5):
            assert ("4/4" if st == "4/4" else "4/1") in desc(exp, ids[i]), (
                exp,
                r,
                desc(exp, ids[i]),
            )
        for i in (0, 1, 2, 3):
            assert pol_of(exp, ids[i]) == first
        for i in (4, 5, 6, 7):
            assert pol_of(exp, ids[i]) == second
        assert "feelings" in desc(exp, ids[8]).lower()
    return out


# --- the attitude pages ------------------------------------------------------------------------
@dataclass(frozen=True)
class AttitudePage:
    tags: dict[str, str]  # measure -> export tag (columns <tag>_1 .. <tag>_6)
    stems: dict[str, str]  # measure -> question text


def attitude_page(exp: str, qids: list[str]) -> AttitudePage:
    tags, stems = {}, {}
    for q, m in zip(qids, MEASURES, strict=True):
        p = questions(exp)[q]
        labels = [norm(html.unescape(p["Choices"][str(c)]["Display"])) for c in p["ChoiceOrder"]]
        assert labels == list(RATED_LABEL), (exp, q, labels)
        assert [int(c) for c in p["ChoiceOrder"]] == [1, 2, 3, 4, 5, 6]
        if m == "vote":
            assert p["QuestionType"] == "Matrix"
            ans = [p["Answers"][str(a)]["Display"] for a in p["AnswerOrder"]]
            assert ans == list(VOTE_LABELS), ans
            assert [int(a) for a in p["AnswerOrder"]] == [1, 2, 3, 4, 5]
            assert not p.get("RecodeValues") and not p.get("ChoiceDataExportTags")
        else:
            assert p["QuestionType"] == "Slider"
            cfg = p["Configuration"]
            assert (cfg["CSSliderMin"], cfg["CSSliderMax"]) == (0, 100), (exp, q)
        tags[m] = str(p["DataExportTag"])
        stems[m] = qtext(exp, q)
    return AttitudePage(tags, stems)


VOTE_LABELS = ("Not at all Likely", "Not Likely", "Moderately Likely", "Likely", "Very Likely")
BASELINE_BLOCK = {"e1": "Demographics", "e2": "Brexit Questions"}


@cache
def baseline_page(exp: str) -> AttitudePage:
    (bid,) = [b for b in blocks(exp) if desc(exp, b).strip() == BASELINE_BLOCK[exp]]
    qids = block_qids(exp, bid)
    texts = [qtext(exp, q) for q in qids]
    vote = texts.index(
        "If you lived in their constituency, how likely would you be to vote for the following MPs?"
    )
    feel = next(
        i for i, t in enumerate(texts) if t.startswith("We'd like to ask you about your feelings")
    )
    claims = next(i for i, t in enumerate(texts) if t.startswith("On a day-to-day basis"))
    return attitude_page(exp, [qids[vote], qids[feel], qids[claims]])


@cache
def after_pages(exp: str) -> list[AttitudePage]:
    """The two 're-rate feelings' blocks (one per group of Ratios); words asserted identical."""
    ids = sorted({v[8] for v in design_flow(exp).values()})
    assert len(ids) == 2, ids
    pages = [attitude_page(exp, block_qids(exp, i)) for i in ids]
    assert pages[0].stems == pages[1].stems, "the two after pages differ in wording"
    assert pages[0].stems["feelings"].startswith("We are again interested in your feelings")
    return pages


# --- persona ---------------------------------------------------------------------------------
PERSONA_Q = {  # field -> (export column, expected question text, labels or None for numbers)
    "year_of_birth": ("Q6_8", "In what year were you born?", None),
    "gender": ("Q7", "What is your gender?", {1: "Male", 2: "Female", 3: "Other"}),
    "education_level": (
        "Q8",
        "What is the highest level of education you have completed?",
        {
            1: "Did not graduate from high school",
            2: "High school graduate",
            3: "AS or A-Level",
            4: "University Degree",
            5: "Postgraduate Degree (MA, MSc, PhD)",
        },
    ),
    "interest_in_politics_0_to_100": (
        "Q9_1",
        "On a scale of 1-100, how interested in politics would you consider yourself to be? "
        "Ratings between 50 and 100 indicate moderate to high levels of interest, whereas ratings "
        "below 50 indicate lower levels of interest.",
        None,
    ),
    "understanding_of_politics_0_to_100": (
        "Q10_1",
        "On a scale of 1-100, how well would you say that you understand politics? Ratings "
        "between 50 and 100 indicate moderate to high levels of interest, whereas ratings below 50 "
        "indicate lower levels of interest.",
        None,
    ),
}
STRENGTH = {
    1: "Very Strong",
    2: "Strong",
    3: "Moderately Strong",
    4: "Not Strong",
    5: "Not At All Strong",
}
PERSONA_E1 = {
    "party_id": (
        "Q11",
        "Generally speaking, would you consider yourself a supporter of the...",
        {1: "Conservatives", 2: "Labour Party", 3: "Liberal Democrats", 6: "Other"},
    ),
    "social_views": (
        "Q16",
        "Generally speaking, do you consider yourself socially...",
        {1: "Liberal", 2: "Conservative", 3: "Moderate", 4: "Haven't thought much about it"},
    ),
}
STRENGTH_E1 = {  # party code -> strength question's export tag and text
    1: ("Q12", "How strong do you consider your affiliation with the Conservative Party?"),
    2: ("Q13", "How strong do you consider your affiliation with the Labour Party?"),
    3: ("Q14", "How strong do you consider your affiliation with the Liberal Democrats?"),
}
PERSONA_E2 = {
    "brexit_referendum_vote_intention": (
        "Q11",
        "If there was another Brexit referendum, which way would you be inclined to vote?",
        {1: "Remain", 2: "Leave", 3: "Undecided"},
    ),
    "brexit_effect_on_economy": (
        "Q12",
        "What effect do you think Brexit will have on the economy?",
        {
            1: "It will improve the economy",
            4: "It will not affect the economy",
            5: "It will weaken the economy",
        },
    ),
    "brexit_effect_on_life_in_britain": (
        "Q13",
        "To what extent do you believe Brexit will improve life in Britain?",
        {
            1: "It will improve life in Britain",
            4: "It will not affect life in Britain",
            5: "It will make life in Britain worse",
        },
    ),
}


def persona_spec(exp: str) -> dict[str, tuple[str, str, dict[int, str] | None]]:
    return {**PERSONA_Q, **(PERSONA_E1 if exp == "e1" else PERSONA_E2)}


def persona_fields(exp: str) -> list[str]:
    extra = ["party_affiliation_strength"] if exp == "e1" else []
    return list(persona_spec(exp)) + extra


def pre_treatment_tags(exp: str) -> set[str]:
    """Export tags of every question asked before the randomiser."""
    out = set()
    for x in flow(exp):
        if x["Type"] == "BlockRandomizer":
            break
        if x["Type"] in ("Block", "Standard"):
            out |= {tag(exp, q) for q in block_qids(exp, x["ID"], breaks=True)}
    return out


def check_persona_questions(exp: str) -> None:
    by_tag = {p["DataExportTag"]: p for p in questions(exp).values()}
    before = pre_treatment_tags(exp)
    for field, (col, qtxt, labels) in persona_spec(exp).items():
        t = col.split("_")[0]
        assert t in before, (exp, field, "asked after treatment")
        got_q = " ".join(lines(by_tag[t]["QuestionText"]))
        assert got_q == qtxt, (exp, field, got_q)
        if labels is not None:
            got = {int(k): norm(v["Display"]) for k, v in by_tag[t]["Choices"].items()}
            if field == "gender":
                assert got == {**labels, 4: "Prefer Not To Say"}
            else:
                assert got == labels, (exp, field, got)
    if exp == "e1":
        for t, qt in STRENGTH_E1.values():
            assert t in before and text(by_tag[t]["QuestionText"]) == qt
            assert {int(k): norm(v["Display"]) for k, v in by_tag[t]["Choices"].items()} == STRENGTH
    # The other side's question is asked after the statements (so it is not persona).
    after = "Q236" if exp == "e1" else "Q230"
    assert after not in before


# --- the coded file ---------------------------------------------------------------------------
def belief_code(ratio: int, position: int, v_first: int, v_second: int) -> int:
    """A belief row's arm: 1000 for the first block (its own variant only), 2000 for the
    second (both variants, since the first block precedes it)."""
    if position == 1:
        return 1000 + 100 * ratio + 10 * v_first
    return 2000 + 100 * ratio + 10 * v_first + v_second


def outcome_col(stage: str, pol: str, st: str, key: str) -> str:
    return f"{stage}_{pol}_{SET_CODE[st]}_{key}"


def att_col(when: str, measure: str, who: str) -> str:
    return f"{measure}_{when}_{who}"


def as_int(v: Any) -> int | None:
    if v is None or (isinstance(v, float) and pd.isna(v)) or str(v).strip() == "":
        return None
    f = float(v)
    assert f == int(f), v
    return int(f)


def prep_exp(exp: str) -> pd.DataFrame:
    check_persona_questions(exp)
    bl = politician_blocks(exp)
    df = pd.read_csv(EXPORT[exp])
    assert len(df) == N_PEOPLE[exp] and df["ID"].is_unique
    assert (df["Finished"] == 1).all() and (df["Consent"] == 1).all()
    base, afters = baseline_page(exp), after_pages(exp)
    rows = []
    for rec in df.to_dict("records"):
        r = int(rec["Ratio"])
        st, first, second = DESIGN[exp][r]
        # Each experiment numbers its people from 1, so the id is namespaced by experiment
        # (built rows read osf_tnzsa:e1:7, osf_tnzsa:e2:7: two different people).
        row: dict[str, Any] = {"ID": int(rec["ID"]), "pid": f"{exp}:{int(rec['ID'])}", "Ratio": r}
        variants = {}
        used: set[str] = set()
        for pol in (first, second):
            b = bl[(pol, st)]
            shown = [k for k, it in b.items.items() if as_int(rec[it.rating_col]) is not None]
            if st == "4/4":
                assert shown == list(STMTS), (rec["ID"], pol, shown)
                variant = 0
            else:
                facts = [k for k in shown if k.startswith("T")]
                assert len(facts) == 1 and len(shown) == 5, (rec["ID"], pol, shown)
                variant = int(facts[0][1])
            variants[pol] = variant
            for k, it in b.items.items():
                pre, post = as_int(rec[it.rating_col]), as_int(rec[it.rerate_col])
                assert (pre is None) == (post is None) == (k not in shown), (rec["ID"], k)
                if pre is not None:
                    assert pre is not None and post is not None
                    assert 0 <= pre <= 5 and 0 <= post <= 5
                row[outcome_col("pre", pol, st, k)] = pre
                row[outcome_col("post", pol, st, k)] = post
                used |= {it.rating_col, it.rerate_col}
        row[f"arm_{first}"] = belief_code(r, 1, variants[first], variants[second])
        row[f"arm_{second}"] = belief_code(r, 2, variants[first], variants[second])
        row["arm_end"] = 100 * r + 10 * variants[first] + variants[second]
        # Nobody answered an item of a block they were not routed to.
        for (pol, st2), b in bl.items():
            if (pol, st2) in ((first, st), (second, st)):
                continue
            for it in b.items.values():
                if it.rating_col not in used:
                    assert as_int(rec[it.rating_col]) is None, (rec["ID"], it.rating_col)
                if it.rerate_col not in used:
                    assert as_int(rec[it.rerate_col]) is None, (rec["ID"], it.rerate_col)
        for m in MEASURES:
            for k, who in enumerate(RATED, start=1):
                v = as_int(rec[f"{base.tags[m]}_{k}"])
                assert v is not None
                row[att_col("before", m, who)] = v
                got = [as_int(rec[f"{p.tags[m]}_{k}"]) for p in afters]
                (v2,) = [g for g in got if g is not None]
                row[att_col("after", m, who)] = v2
                lo, hi = (1, 5) if m == "vote" else (0, 100)
                assert lo <= v <= hi and lo <= v2 <= hi
                if m != "vote":
                    assert v % 10 == 0 and v2 % 10 == 0  # the slider snaps to tens
        row["no_stimulus"] = 0
        for field, (col, _, labels) in persona_spec(exp).items():
            v = as_int(rec[col])
            row[field] = (labels.get(v) if labels else v) if v is not None else None
            if labels is not None and v is not None:
                assert v in labels or (field == "gender" and v == 4), (field, v)
        if exp == "e1":
            party = as_int(rec["Q11"])
            strength = [
                (code, as_int(rec[t])) for code, (t, _) in STRENGTH_E1.items() if as_int(rec[t])
            ]
            if party in STRENGTH_E1:
                assert [c for c, _ in strength] == [party], (rec["ID"], party, strength)
                row["party_affiliation_strength"] = STRENGTH[strength[0][1]]  # type: ignore[index]
            else:
                assert not strength
                row["party_affiliation_strength"] = None
        rows.append(row)
    out = pd.DataFrame(rows)
    for c in out.columns:
        if c.startswith(("pre_", "post_", "arm_", "vote_", "feelings_", "claims_", "year_")):
            out[c] = out[c].astype("Int64")
    return out


def position_evidence(exp: str, coded: pd.DataFrame) -> dict[str, tuple[float, float]]:
    """Mean first rating of each politician's statements when shown first vs second, by set."""
    out = {}
    for st in ("4/4", "4/1"):
        firsts, seconds = [], []
        for r, (st2, first, second) in DESIGN[exp].items():
            if st2 != st:
                continue
            sub = coded[coded["Ratio"] == r]
            for pol, bucket in ((first, firsts), (second, seconds)):
                cols = [outcome_col("pre", pol, st, k) for k in STMTS]
                bucket.extend(sub[cols].stack().dropna().astype(float).tolist())
        out[SET_NAME[st]] = (
            round(sum(firsts) / len(firsts), 2),
            round(sum(seconds) / len(seconds), 2),
        )
    return out


def prep() -> dict[str, pd.DataFrame]:
    return {e: prep_exp(e) for e in EXPS}


def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


# --- condition text ---------------------------------------------------------------------------
def shown_keys(st: str, variant: int, order: tuple[str, ...]) -> list[str]:
    """Items shown, in the page's structure (balanced: fixed; mostly myths: true item in its
    fixed slot, the four false in the block's order)."""
    if st == "4/4":
        return list(STMTS)
    myths = iter(["M1", "M2", "M3", "M4"])
    return [f"T{variant}" if s == "*" else next(myths) for s in order]


def block_text(b: Block, variant: int, stage: str, lead: str) -> str:
    """stage 'before': up to the ratings page; 'after': the whole block."""
    keys = shown_keys(b.set, variant, b.rating_order)
    ratings_lead = RATINGS_LEAD if b.set == "4/4" else RATINGS_LEAD_RANDOM
    parts = [lead, b.intro, ratings_lead, *[b.items[k].rating_text for k in keys]]
    if stage == "after":
        corr_keys = [k for k in STMTS if k in keys]  # the .qsf's order (shown in random order)
        parts += [CORRECTIONS_LEAD, *[b.items[k].correction_text for k in corr_keys]]
        parts += [
            RERATE_LEAD,
            b.rerate_header,
            *[b.items[k].rerate_text for k in STMTS if k in keys],
        ]
    return "\n\n".join(parts)


def corrections_order_check(exp: str) -> None:
    """The corrections and re-rate blocks list true items then false ones in the .qsf (the
    order block_text lists them in, under its random-order clause)."""
    for (pol, st), b in politician_blocks(exp).items():
        ids = design_flow(exp)
        (bid,) = {
            v[i + 2]
            for v in ids.values()
            for i in (0, 4)
            if pol_of(exp, v[i]) == pol and ("4/4" in desc(exp, v[i + 1])) == (st == "4/4")
        }
        qids = block_qids(exp, bid)
        refs = [re.findall(r"QID\d+", questions(exp)[q]["QuestionText"])[0] for q in qids]
        keys = [next(k for k, it in b.items.items() if it.rating_qid == r) for r in refs]
        assert keys == list(STMTS), (exp, pol, st, keys)
        rr = block_qids(
            exp,
            next(
                v[i + 3]
                for v in ids.values()
                for i in (0, 4)
                if pol_of(exp, v[i]) == pol and ("4/4" in desc(exp, v[i + 1])) == (st == "4/4")
            ),
        )
        rkeys = [next(k for k, it in b.items.items() if it.rerate_qid == q) for q in rr[1:]]
        assert rkeys == list(STMTS), (exp, pol, st, rkeys)


# --- the recipes ----------------------------------------------------------------------------
BELIEF_SCALE = {"min": 0, "max": 5, "min_label": "Definitely False", "max_label": "Definitely True"}


def belief_outcomes(exp: str, stage: str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for pol in POLS:
        for st in ("4/4", "4/1"):
            b = politician_blocks(exp)[(pol, st)]
            for k in STMTS:
                it = b.items[k]
                out.append(
                    {
                        "var": outcome_col("pre" if stage == "before" else "post", pol, st, k),
                        "task_num": len(out),
                        "question": it.rating_text if stage == "before" else it.rerate_text,
                        "scale": dict(BELIEF_SCALE),
                        "condition_var": f"arm_{pol}",
                    }
                )
    return out


def variants_of(st: str) -> list[int]:
    return [0] if st == "4/4" else [1, 2, 3, 4]


def block_label(pol: str, st: str, v: int) -> str:
    """A politician's block as shown: whose, which set, and (mostly myths) which true item."""
    return f"{pol}_{SET_NAME[st]}" + ("" if v == 0 else f"_T{v}")


def belief_arms(exp: str, stage: str) -> list[dict[str, Any]]:
    """Per Ratio: the first block's rows (its own block only), then the second block's rows
    (the whole first block, then its own)."""
    arms: list[dict[str, Any]] = []
    bl = politician_blocks(exp)
    for r, (st, first, second) in sorted(DESIGN[exp].items()):
        for v1 in variants_of(st):
            arms.append(
                {
                    "raw": belief_code(r, 1, v1, 0),
                    "condition_num": len(arms),
                    "factors": {"block": block_label(first, st, v1), "preceding_block": "none"},
                    "text": block_text(bl[(first, st)], v1, stage, READ_FIRST),
                }
            )
        for v1 in variants_of(st):
            for v2 in variants_of(st):
                txt = block_text(bl[(first, st)], v1, "after", READ_FIRST)
                txt += "\n\n" + block_text(bl[(second, st)], v2, stage, READ_NEXT)
                arms.append(
                    {
                        "raw": belief_code(r, 2, v1, v2),
                        "condition_num": len(arms),
                        "factors": {
                            "block": block_label(second, st, v2),
                            "preceding_block": block_label(first, st, v1),
                        },
                        "text": txt,
                    }
                )
    return arms


def end_arms(exp: str) -> list[dict[str, Any]]:
    arms: list[dict[str, Any]] = []
    bl = politician_blocks(exp)
    for r, (st, first, second) in sorted(DESIGN[exp].items()):
        for v1 in variants_of(st):
            for v2 in variants_of(st):
                txt = block_text(bl[(first, st)], v1, "after", READ_FIRST)
                txt += "\n\n" + block_text(bl[(second, st)], v2, "after", READ_NEXT)
                arms.append(
                    {
                        "raw": 100 * r + 10 * v1 + v2,
                        "condition_num": len(arms),
                        "factors": {
                            "first_block": block_label(first, st, v1),
                            "second_block": block_label(second, st, v2),
                        },
                        "text": txt,
                    }
                )
    return arms


def drawn(arms: list[dict[str, Any]], codes: set[int]) -> list[dict[str, Any]]:
    """Only the cells somebody was drawn into (a mostly-myths pair has 16 combinations of
    true items, about 45 people, so a few cells are empty); renumbered in order."""
    out = [dict(a) for a in arms if a["raw"] in codes]
    for i, a in enumerate(out):
        a["condition_num"] = i
    return out


def attitude_outcomes(exp: str, when: str) -> list[dict[str, Any]]:
    page = baseline_page(exp) if when == "before" else after_pages(exp)[0]
    out: list[dict[str, Any]] = []
    for m in MEASURES:
        for who, label in zip(RATED, RATED_LABEL, strict=True):
            scale: dict[str, Any]
            if m == "vote":
                scale = {
                    "min": 1,
                    "max": 5,
                    "min_label": VOTE_LABELS[0],
                    "max_label": VOTE_LABELS[4],
                    "mid_label": VOTE_LABELS[2],
                }
            else:
                scale = {"min": 0, "max": 100}
            out.append(
                {
                    "var": att_col(when, m, who),
                    "task_num": len(out),
                    "question": f"{page.stems[m]}\n{label}",
                    "scale": scale,
                }
            )
    return out


PAPER = (
    'Prike T, Reason R, Ecker UKH, Swire-Thompson B & Lewandowsky S, "Would I lie to you? Party '
    'affiliation is more important than Brexit in processing political misinformation", Royal '
    "Society Open Science 10: 220508 (2023), doi:10.1098/rsos.220508 (CC BY 4.0). Data, "
    "instruments and code: OSF tnzsa."
)
LICENCE = (
    "OSF node tnzsa states no licence (read 17 Dec 2026); a missing licence does not block a "
    "build (rich, 9 Nov 2026). The article is CC BY 4.0."
)
WHEN = {"e1": "20-23 March 2020", "e2": "8 April 2020"}
PAIRS = {
    "e1": "one Conservative and one Labour MP on the same side of Brexit (Nick Boles and Jess "
    "Phillips, or Chris Grayling and Kate Hoey)",
    "e2": "two MPs of one party on opposite sides of Brexit (Nick Boles and Chris Grayling, or "
    "Jess Phillips and Kate Hoey)",
}
BIOS = {
    "e1": "The biographies stress each MP's domestic record.",
    "e2": "The biographies stress each MP's Brexit stance.",
}
TITLE = {
    "belief_before": "How much people believe true and false statements by UK MPs before any "
    "fact-check, when an MP's statements are balanced or mostly false",
    "belief_after": "How much people believe true and false statements by UK MPs after "
    "fact-checks affirm or correct each one",
    "politicians_after": "Voting intention, warmth and perceived inaccuracy for six UK "
    "politicians after reading two MPs' fact-checked statements",
    "politicians_before": "Voting intention, warmth and perceived inaccuracy for six UK "
    "politicians, asked before anything was shown",
}
EXP_TITLE = {
    "e1": "Experiment 1, party pairing",
    "e2": "Experiment 2, Brexit pairing",
}


def notes(exp: str, kind: str, evidence: dict[str, tuple[float, float]]) -> str:
    n = N_PEOPLE[exp]
    head = (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_tnzsa.py; every judgement is in its docstring."
        f"\n\nUK residents on Prolific, {WHEN[exp]}, {n} people ({EXP_TITLE[exp]}). Each was shown "
        f"the statements of {PAIRS[exp]}, either balanced (four true, four false each) or mostly "
        "myths (four false and one true drawn at random), rated each 0-5, read a fact-check of "
        f"each, and rated each again; then rated six politicians again. {BIOS[exp]}"
    )
    words = (
        "WORDING. The fielded .qsf, word-for-word after typography. Words of ours, narrating what "
        "the respondent did: " + "; ".join(f'"{w}"' for w in NARRATION[:-1]) + ". Each "
        "fact-check printed the person's own first rating; it is replaced by "
        f'"{OWN_RATING}" (a row never states a respondent\'s own earlier answer). One '
        'fact-check (Phillips, balanced, M3) printed a stray "}" after the rating; it is kept.'
    )
    if kind in ("belief_before", "belief_after"):
        ev = "; ".join(f"{k} first {a}, second {b}" for k, (a, b) in evidence.items())
        body = (
            "ROWS. One per statement shown, per person: two politicians, eight or five statements "
            "each; the outcome is the item's own text. A person's two politicians are two "
            "conditions (arm_<politician>). The condition is everything shown up to the row's "
            "own page, in the person's order: for the first politician their block "
            + ("up to its ratings page" if kind == "belief_before" else "to its re-rate page")
            + "; for the second, the whole first block and then their own "
            + ("up to its ratings page" if kind == "belief_before" else "to its re-rate page")
            + ". The order matters: the mean first rating moves with position "
            f"({ev}).\n\n{words}"
        )
    elif kind == "politicians_after":
        body = (
            "ROWS. Eighteen per person: vote likelihood (1-5), feeling thermometer (0-100) and "
            "percentage of inaccurate claims (0-100) for Boris Johnson, Kate Hoey, Jeremy Corbyn, "
            "Nick Boles, Jess Phillips and Chris Grayling, asked after both blocks. The condition "
            "is both blocks in the person's order, fixed by Ratio, with the true statement each "
            'mostly-myths block drew. The instrument\'s "once again" refers to the baseline asked '
            "before the statements (its own recipe, politicians_before); no words of ours say so. "
            "The two 0-100 sliders snap to tens and start at 50."
            f"\n\n{words}"
        )
    else:
        body = (
            "ROWS. Eighteen per person: the same ratings as politicians_after, asked before the "
            "random assignment and before any statement, so every row carries the no-stimulus "
            "sentinel. Kept so the change the paper analyses can be read from rows."
        )
    tail = (
        f"SAMPLE. All {n} in the export, attention and political checks passed or not. The "
        "authors analyse 248 (E1) / 222 (E2): they drop anyone who missed a political check "
        "question, said they paid no attention, did not support Labour or the Conservatives, or "
        "had no Brexit position. The answer key applies those filters to the built rows.\n\n"
        "PERSONA (all asked before any statement): year of birth, gender, education level (the "
        "instrument's labels), interest in and understanding of politics (0-100 sliders), and "
        + (
            "party supported, strength of affiliation and social views. Brexit questions came "
            "after the statements and are not used."
            if exp == "e1"
            else "Brexit referendum intention and expected effects of Brexit. Party questions "
            "came after the statements and are not used."
        )
    )
    return f"{head}\n\n{body}\n\n{tail}"


def rejected(exp: str, kind: str) -> dict[str, str]:
    out = {
        "Q24_Q25" if exp == "e1" else "Q18_Q19": "political check questions (Prime Minister, 2019 "
        "election result): a knowledge test the authors use to exclude",
        "Q239": "self-reported attention (used by the authors to exclude)",
        "Q236_Q238" if exp == "e1" else "Q230_Q238": (
            "Brexit questions, asked after the statements"
            if exp == "e1"
            else "party and social-views questions, asked after the statements"
        ),
    }
    if kind in ("belief_before", "belief_after"):
        out["Ratio"] = (
            "the assignment itself, read through arm_<politician>, which adds the block's "
            "position and the true statement each mostly-myths block drew"
        )
    return out


def recipe(name: str) -> dict[str, Any]:
    exp, kind = name.split("_", 1)
    coded = pd.read_csv(RAW / data_file(exp))
    assert coded["ID"].is_unique and len(coded) == N_PEOPLE[exp]
    assert coded["pid"].eq(exp + ":" + coded["ID"].astype(str)).all()
    evidence = position_evidence(exp, coded)
    belief_codes = {int(v) for p in POLS for v in coded[f"arm_{p}"].dropna()}
    if kind in ("belief_before", "belief_after"):
        stage = kind.split("_")[1]
        cond: dict[str, Any] = {
            "source_var": "arm_boles",
            "factors": ["block", "preceding_block"],
            "considered_and_rejected": rejected(exp, kind),
            "arms": drawn(belief_arms(exp, stage), belief_codes),
        }
        outs = belief_outcomes(exp, stage)
    elif kind == "politicians_after":
        cond = {
            "source_var": "arm_end",
            "factors": ["first_block", "second_block"],
            "considered_and_rejected": rejected(exp, kind),
            "arms": drawn(end_arms(exp), set(coded["arm_end"].astype(int))),
        }
        outs = attitude_outcomes(exp, "after")
    else:
        cond = {
            "source_var": "no_stimulus",
            "factors": [],
            "considered_and_rejected": rejected(exp, kind),
            "arms": [{"raw": 0, "condition_num": 0, "factors": {}, "text": SENTINEL}],
        }
        outs = attitude_outcomes(exp, "before")
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": name,
        "title": f"{TITLE[kind]} ({EXP_TITLE[exp]}; UK adults, Prolific, {WHEN[exp]})",
        "data_file": data_file(exp),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(exp, kind, evidence),
        "condition": cond,
        "outcomes": outs,
        "response_recode": {k: k for k in range(6 if kind.startswith("belief") else 101)},
        "missing_codes": [],
        "persona_map": {f: f for f in persona_fields(exp)},
    }


def recipe_path(name: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{name}.yaml"


def dump(name: str) -> str:
    return yaml.safe_dump(recipe(name), sort_keys=False, allow_unicode=True, width=100)


def check_instrument() -> None:
    for exp in EXPS:
        politician_blocks(exp)
        corrections_order_check(exp)
        check_block_orders(exp)
        baseline_page(exp)
        after_pages(exp)
        check_persona_questions(exp)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    if args.prep:
        check_instrument()
        for exp, df in prep().items():
            path = RAW / data_file(exp)
            df.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(df)} people)")
            print(f"  mean first rating by block position: {position_evidence(exp, df)}")
        return 0
    status = 0
    for name in RECIPES:
        txt, path = dump(name), recipe_path(name)
        if args.check:
            same = path.exists() and path.read_text() == txt
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(txt)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
