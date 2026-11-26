#!/usr/bin/env python3
"""Write recipes/ams2u_framing.yaml and recipes/ams2u_conjoint.yaml (TESS3 210 Peterson & Kuru).

XTESS210 (1-8) crosses a trade-policy frame (pro/con), a Common Core frame (pro/con) and a
news article (trade/education). Respondents then ranked five priorities for Congress and
chose between four pairs of congressional candidates (a conjoint, attributes recorded per
pair). Every word is the fielded questionnaire's (310.111.00678.1_TESS310_PetersonKuru_FINAL,
textutil) or the .sav's value labels; the narration joining screens is ours and listed in
NOTES.

    uv run python scripts/gen_ams2u.py           # compare with the recipes, exit 1 on a diff
    uv run python scripts/gen_ams2u.py --write   # rewrite them
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "ams2u"
DATA = RAW / "Data and Materials" / "TessPeterson_Client_06302016.sav"
RECIPES = {
    "framing": REPO / "recipes" / "ams2u_framing.yaml",
    "conjoint": REPO / "recipes" / "ams2u_conjoint.yaml",
}

# Q 114, Display1's first sentence (its second, "On the next two pages ...", is navigation).
OPENING = "We are interested in what people think about political issues."

# Q 118 / 128.
TRADE_FRAME = {
    "pro": (
        "Many people believe that increasing trade with other nations creates jobs and allows "
        "Americans to buy more types of goods at lower prices."
    ),
    "con": (
        "Many people believe that increasing trade with other nations leads to job losses and "
        "exposes American producers to unfair competition."
    ),
}
Q1_TEXT = "What do you think - do you support or oppose increased trade with other nations?"

# Q 140 / 152.
_CC = (
    "Recently many states have adopted new national standards for teaching in grades K-12 known "
    "as the Common Core Standards. The objective of the Common Core is to provide consistent, "
    "clear teaching standards across all states. States that adopt these standards gain an "
    "advantage when applying for some education grants from the federal government. "
)
EDU_FRAME = {
    "pro": _CC
    + (
        "The main argument for those in favor of the Common Core is that the standards will "
        "raise the bar for student achievement across the country and better prepare students "
        "for a competitive economy."
    ),
    "con": _CC
    + (
        "The main argument for those opposed to the Common Core is that the standards did not "
        "receive enough input from parents and teachers. This forces states to adopt a "
        "curriculum that may not work for some communities."
    ),
}
Q2_TEXT = "What do you think - do you support or oppose the Common Core standards initiative?"

# Q 164, Display2.
DISPLAY2 = (
    "In the next part of the survey we will ask you questions about candidates who are running "
    "for Congress. Before you read about those candidates, please read this short article and "
    "answer a question about the issues the next Congress will face."
)

# Q 169-181 (Display3a) and 187-199 (Display3b), paragraph by paragraph.
ARTICLE = {
    "trade": "\n\n".join(
        [
            "Next Congress faces tall task on Trade Policy",
            "After years of negotiations with partner countries, the United States Congress "
            "must soon take action on major trade agreements with partners in Europe and the "
            "Pacific.",
            "Although the terms of these agreements are finalized, there is still a great deal "
            "of work ahead. These policies will not come into effect until a requisite number "
            "of signatories ratify the agreement. For the United States, this will trigger a "
            "process for drafting and considering bills in Congress to implement these "
            "international trade deals.",
            "Two bi-partisan coalitions of legislators in Congress have already begun to square "
            "off over the details of the bills. Supporters emphasize the need to quickly pass "
            'these measures, "After years of negotiation, signing these agreements will set '
            "high-standard rules of the road for international trade and benefit American "
            'workers, farmers and businesses," noted U.S. Trade Representative Michael Froman.',
            "They have encountered resistance from a group that includes both Republican and "
            "Democratic legislators. Opponents argue that without substantial changes the "
            "current deals will negatively impact American jobs and wages.",
            "With Congress currently in gridlock and election season approaching, the "
            "conventional wisdom inside the Beltway is that the soonest further action will "
            "occur is following the November elections. Both sides anticipate that trade will "
            "be a major theme of the coming campaign and that election outcomes in November "
            "will have far-reaching consequences for trade policy in the United States.",
            "Jason Schneider, a lawyer and former Deputy Trade Representative, stated recently "
            'that it is "very questionable" whether these agreements could get through the '
            "congressional process without support from leadership in both the Senate and the "
            'House. "In the end, any vote on these trade agreements is likely to be extremely '
            'close and local issues will be determinative in how members vote," he said.',
        ]
    ),
    "education": "\n\n".join(
        [
            "Next Congress faces tall task on Education Policy",
            "Even after passing a major bill, reformers want the United States Congress to once "
            "again take action on education policy.",
            "The December 2015 passage of the Every Student Succeeds (ESSA) Act maintained the "
            "standardized testing in reading and math established in previous laws, but now "
            "allows local officials to set their own performance goals and determine how to fix "
            "schools that fail to meet objectives. It also removes a requirement that all "
            "children become proficient in reading and math by a certain date.",
            "Randi Weingarten, the president of the American Federation of Teachers, said the "
            'law marked "a new day in public education" that would bring about "the most '
            "sweeping, positive changes to public education we've seen in two decades.\"",
            "For some, the pendulum has swung too far from previous standards. Margaret "
            "Spellings, who served as President Bush's education secretary, expressed concern "
            "that removing the consequences for failing to meet federal educational standards "
            "will take pressure off states and districts to perform.",
            "With Congress currently in gridlock and election season approaching, the "
            "conventional wisdom inside the Beltway is that the soonest further action will "
            "occur is following the November elections. Observers anticipate that education "
            "will be a major theme of the coming campaign and that the election results in "
            "November will have far-reaching consequences for education policy in the United "
            "States.",
            "Jason Schneider, a lawyer and former Department of Education staffer, stated "
            'recently that it is "very questionable" whether any reforms could get through the '
            "congressional process without support from leadership in both the Senate and the "
            'House. "In the end, any vote on the next round of education reform is likely to be '
            'extremely close and local issues will be determinative in how members vote," he '
            "said.",
        ]
    ),
}

# Q 205-213: the Q3 stem, its fill, and the five priorities in Q's order.
Q3_STEM = (
    "As you read, many think that Congress should prioritize {fill} next year. What do you "
    "think the most important issues are for the next Congress?"
)
Q3_FILL = {"trade": "trade policy", "education": "education policy"}
PRIORITIES = [
    "Dealing with global trade issues",
    "Improving the educational system",
    "Reducing health care costs",
    "Reducing crime",
    "Reforming the nation's tax system",
]

# Q 279, Display4.
DISPLAY4 = (
    "On the next couple of pages you will read information about candidates running for "
    "Congress. For each pair, please indicate which of the two candidates you would prefer to "
    "see in Congress."
)
# Q 393.
CHOICE = "Which of these two candidates would you prefer to see in the United States Congress?"

# XTESS210 (Q 16): trade frame, education frame, article.
ARMS = {
    1: ("pro", "pro", "trade"),
    2: ("pro", "con", "trade"),
    3: ("con", "pro", "trade"),
    4: ("con", "con", "trade"),
    5: ("pro", "pro", "education"),
    6: ("pro", "con", "education"),
    7: ("con", "pro", "education"),
    8: ("con", "con", "education"),
}

# Q 328-358: row label, .sav stem, factor stem; the order is fixed ("always present in the
# same order").
TRAITS = [
    ("Party Affiliation", "Party", "party"),
    ("Trade Policy", "TradePolicy", "trade_policy"),
    ("Education Policy", "EducationPolicy", "education_policy"),
    ("Gender", "Gender", "gender"),
    ("Profession", "Profession", "profession"),
]
PAIRS = {1: "Q4", 2: "Q5", 3: "Q6", 4: "Q7"}

OPTIONS_CLAUSE = "(the options were shown in a random order)"


def _asked(text: str) -> str:
    return f'You were asked: "{text}"'


def screen_q1(t: str) -> str:
    return OPENING + "\n\n" + TRADE_FRAME[t]


def screen_q2(t: str, e: str) -> str:
    return screen_q1(t) + "\n\n" + _asked(Q1_TEXT) + "\n\n" + EDU_FRAME[e]


def screen_q3(t: str, e: str, a: str) -> str:
    return screen_q2(t, e) + "\n\n" + _asked(Q2_TEXT) + "\n\n" + DISPLAY2 + "\n\n" + ARTICLE[a]


def preamble_conjoint(t: str, e: str, a: str) -> str:
    ranked = ", ".join(f'"{p}"' for p in PRIORITIES)
    q3 = (
        f'You were asked: "{Q3_STEM.format(fill=Q3_FILL[a])}" and to put five potential '
        f"priorities for Congress in order of importance: {ranked}."
    )
    return screen_q3(t, e, a) + "\n\n" + q3 + "\n\n" + DISPLAY4


def level_name(t: str, e: str, a: str) -> str:
    return f"trade_{t}__education_{e}__article_{a}"


def licence() -> str:
    return (
        "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
        "its projects without reuse terms and has since suspended operations). Not "
        "re-checked against the OSF API for this node in this build. So there is no explicit "
        "grant of redistribution rights for this deposit, and none should be assumed."
    )


PERSONA_MAP = {
    "age": "PPAGE",
    "gender": "PPGENDER",
    "education": "PPEDUCAT",
    "ethnicity": "PPETHM",
    "income": "PPINCIMP",
    "marital_status": "PPMARIT",
    "employment": "PPWORK",
    "region": "PPREG4",
    "household_size": "PPHHSIZE",
    "housing_type": "PPHOUSE",
    "housing_ownership": "PPRENT",
    "urban_rural": "PPMSACAT",
    "internet_access": "PPNET",
    "party_id": "DOV_XPARTY7",
    "ideology": "DOV_IDEO",
    "religion": "DOV_REL1",
    "religious_attendance": "DOV_REL2",
}
PERSONA_MISSING = {"DOV_IDEO": [-1], "DOV_REL1": [14], "DOV_REL2": [7]}
REL1_2 = (
    "Evangelical or Protestant Christian (Baptist, Lutheran, Methodist, Presbyterian, "
    "Episcopalian, Pentecostal, Church of Christ, etc.)"
)


def _common() -> dict[str, Any]:
    return {
        "missing_codes": [-1],
        "persona_label_rewrite": {"DOV_REL1": {2: REL1_2, 3: "Jehovah's Witness"}},
        "persona_missing": PERSONA_MISSING,
        "persona_map": PERSONA_MAP,
    }


def build_framing() -> dict[str, Any]:
    arms: list[dict[str, Any]] = []
    for code, (t, e, a) in ARMS.items():
        arms.append(
            {
                "raw": code,
                "condition_num": code - 1,
                "factors": {"trade_frame": t, "education_frame": e, "article": a},
                "text": screen_q3(t, e, a),
                "items": {
                    0: {
                        "outcome_var": "Q1a" if t == "pro" else "Q1b",
                        "condition_text": screen_q1(t),
                    },
                    1: {
                        "outcome_var": "Q2a" if e == "pro" else "Q2b",
                        "condition_text": screen_q2(t, e),
                    },
                },
            }
        )
    options = "; ".join(f"({i}) {p}" for i, p in enumerate(PRIORITIES, start=1))
    fill = "[IF policy=1, SHOW trade policy; IF policy=2, SHOW education policy]"
    outcomes = [
        {
            "var": "Q1a",
            "task_num": 0,
            "question": f"{Q1_TEXT}\n(1) Support; (2) Oppose\n{OPTIONS_CLAUSE}",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        },
        {
            "var": "Q2a",
            "task_num": 1,
            "question": f"{Q2_TEXT}\n(1) Support; (2) Oppose\n{OPTIONS_CLAUSE}",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        },
        {
            "var": "Q3_1",
            "task_num": 2,
            "question": (
                Q3_STEM.format(fill=fill)
                + "\n\nBelow is a list of potential priorities for Congress to take action on. "
                "Please tell us which option is the most important one.\n"
                f"{options}\n{OPTIONS_CLAUSE}"
            ),
            "scale": {"min": 1, "max": 5, "nominal": True},
            "response_recode": {i: i for i in range(1, 6)},
        },
    ]
    return {
        "study_id": "ams2u",
        "source": "tess",
        "title": "Issue frames, issue priming and candidate choice (Peterson & Kuru, TESS3 210): "
        "framing and priorities",
        "data_file": str(DATA.relative_to(RAW)),
        "licence": licence(),
        "comparable_to_socsci210": True,
        "experiment": "framing",
        "notes": NOTES.format(this="framing", answer_key=ANSWER_KEY),
        "condition": {
            "source_var": "XTESS210",
            "factors": ["trade_frame", "education_frame", "article"],
            "considered_and_rejected": {
                "policy": "the article (1 trade, 2 education), a recode of XTESS210 (checked: "
                "1-4 -> 1, 5-8 -> 2 in every row); used only to fill Q3's stem",
                "Q1_Order": "records Q1's Support/Oppose order; rendered in Q's order with the "
                "random-order clause (see notes)",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "respondent_vars": ["policy"],
        "response_recode": {1: 1, 2: 2},
        **_common(),
    }


def build_conjoint() -> dict[str, Any]:
    ds = spss.read(DATA)
    df = ds.df
    labels = {k: {int(c): v for c, v in d.items()} for k, d in ds.value_labels.items()}

    def pair_vars(q: str) -> list[str]:
        return ["XTESS210"] + [
            f"{q}_Candidate{side}_{stem}" for side in ("A", "B") for _, stem, _ in TRAITS
        ]

    dims: dict[str, Any] = {
        "design": {
            "var": "XTESS210",
            "levels": {
                code: {"level": level_name(*tea), "text": preamble_conjoint(*tea)}
                for code, tea in ARMS.items()
            },
        }
    }
    for side in ("A", "B"):
        for _, stem, short in TRAITS:
            var = f"Q4_Candidate{side}_{stem}"
            dims[f"{short}_{side}"] = {
                "var": var,
                "levels": {
                    c: {"level": t, "text": t.replace("’", "'")}
                    for c, t in sorted(labels[var].items())
                },
            }
    rows = ["| Candidate A | Candidate B"] + [
        f"{label} | {{{short}_A}} | {{{short}_B}}" for label, _, short in TRAITS
    ]
    text = "{design}\n\n" + "\n".join(rows)

    drawn: set[tuple[int, ...]] = set()
    for q in PAIRS.values():
        sub = df[df[q].isin([1, 2])]
        for codes in sub[pair_vars(q)].itertuples(index=False):
            drawn.add(tuple(int(c) for c in codes))

    outcomes: list[dict[str, Any]] = []
    for p, q in PAIRS.items():
        out: dict[str, Any] = {
            "var": q,
            "task_num": p - 1,
            "question": f"{CHOICE}\n(1) Candidate A; (2) Candidate B",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        }
        if p > 1:
            out["condition_vars"] = pair_vars(q)
        outcomes.append(out)

    return {
        "study_id": "ams2u",
        "source": "tess",
        "title": "Issue frames, issue priming and candidate choice (Peterson & Kuru, TESS3 210): "
        "candidate conjoint",
        "data_file": str(DATA.relative_to(RAW)),
        "licence": licence(),
        "comparable_to_socsci210": True,
        "experiment": "conjoint",
        "notes": NOTES.format(this="conjoint", answer_key=ANSWER_KEY),
        "condition": {
            "considered_and_rejected": {
                "policy": "the article (1 trade, 2 education), a recode of XTESS210; XTESS210 "
                "is the design dimension",
            },
            "template": {
                "sparse": True,
                "text": text,
                "dimensions": dims,
                "cells_drawn": [_Flow(c) for c in sorted(drawn)],
            },
        },
        "outcomes": outcomes,
        "response_recode": {1: 1, 2: 2},
        **_common(),
    }


NOTES = """\
TESS3 210 (Erik Peterson; fielded with Ozan Kuru's TESS3 207 in one GfK KnowledgePanel
instrument, project 310.111.00678.1), 5-20 June 2016. The .sav has 3,120 rows, CaseID
unique; it holds Peterson's study only (no Kuru variables). Deposit OSF ams2u, "Data and
Materials": the .sav, the fielded questionnaire 310.111.00678.1_TESS310_PetersonKuru_FINAL.docx
(Q below; 1-based line numbers in its textutil .txt), the response-rate report and the panel
methodology. Proposal/Peterson757.pdf is the proposal. This study has TWO recipes, both
WRITTEN BY scripts/gen_ams2u.py (do not edit by hand): ams2u_framing (Q1, Q2, Q3_1) and
ams2u_conjoint (Q4-Q7). This is ams2u_{this}.


DESIGN

XTESS210 (1-8, Q 16) crosses three factors, each shown on its own screen in this order:
the trade frame (1,2,5,6 pro; 3,4,7,8 con; Q1a/Q1b, Q 115-133), the Common Core frame
(1,3,5,7 pro; 2,4,6,8 con; Q2a/Q2b, Q 136-157) and the news article (1-4 trade, 5-8
education; Display3a/3b, Q 166-199, after Display2). Checked in the .sav: Q1a is answered only
in 1,2,5,6 and Q1b only in 3,4,7,8, Q2a only in 1,3,5,7 and Q2b only in 2,4,6,8, and
`policy` (the article) is 1 exactly for 1-4. Then Q3_1-Q3_5 rank five priorities for
Congress, Display4 introduces the candidates, and Q4-Q7 are four paired-candidate choices
(a conjoint: party, trade policy, education policy, gender, profession for each of
candidates A and B, from a design table, recorded per pair in Q<k>_Candidate<A|B>_<trait>).
Factors: trade_frame (pro | con), education_frame (pro | con), article (trade | education);
in the conjoint recipe these three are the one `design` dimension (XTESS210's eight codes)
and the ten candidate attributes are the others.

The Kuru part of the instrument (TESS3 207: XKURU, XTESS207, poll screenshots, Qkuru1-2,
pin1) is not in this deposit and is not built. It came AFTER Q7, so nothing here follows it.


CONDITION TEXT

Each row's condition is everything shown up to its own screen, in Q's order (CONVENTIONS,
"Narrating what the respondent did"; the frames and the article are fixed by XTESS210, so
the order is known):
  Q1 rows: Display1's first sentence, then the trade frame sentence.
  Q2 rows: that, the Q1 question narrated, then the Common Core frame paragraph.
  Q3_1 rows (the arm's text): that, the Q2 question narrated, Display2, then the article
  word-for-word (headline, then its paragraphs).
  Conjoint rows: that, the Q3 ranking narrated, Display4, then the pair's table.
On the framing recipe, items 0 (Q1) and 1 (Q2) declare `condition_text` on every arm: at
Q1 the education frame and the article have not been shown yet, so arms sharing a trade
frame read the same there, and likewise at Q2 for arms sharing both frames (QC rule 1's
declared exemption, as sh4px).
ADDED (ours, the only words not on screen): 'You were asked: "' and '"' around the Q1 and Q2
question sentences; and 'You were asked: "<Q3 stem>" and to put five potential priorities for
Congress in order of importance: "...", "...".' listing Q3's five options in Q's order.
"Asked", never "answered": a respondent who refused still saw the screen.
DROPPED: Display1's second sentence, "On the next two pages please carefully read the
materials and answer the questions that follow." (navigation; CONVENTIONS, "Sequence
signposting").
The conjoint table is laid out as "<trait> | <Candidate A> | <Candidate B>" under a header
row, traits in Q's fixed order (Q 328, "always present in the same order"); the cell words are
the .sav's value labels, which equal Q's trait values (Q 334-358). The " | " layout is ours.
NOT NARRATED in the conjoint: the earlier pairs (independent draws from the design table;
each choice is about its own pair), as in c38xe and rj3aw.
Typography normalised: curly quotes and apostrophes, the en dash in "What do you think -".


OUTCOMES

ams2u_framing (3 tasks):
  0: Q1a/Q1b (by arm), support or oppose increased trade; (1) Support (2) Oppose, nominal.
  1: Q2a/Q2b (by arm), support or oppose the Common Core initiative; same options.
  2: Q3_1, the most important of five priorities, nominal 1-5; the stem's fill (trade policy
     / education policy) from `policy` (respondent_vars).
  Q says each option list was randomised. Q1_Order and Q3_Order record the order; Q2_Order is
  empty for all 3,120 although Q asks for it to be recorded. No recipe mechanism renders a
  recorded option order, so the options are listed in Q's order with "(the options were shown
  in a random order)" (CONVENTIONS, "Choice sets", as jmtyn); the numbering "(1) ...; (2)
  ..." is ours.
  NOT BUILT: Q3_2-Q3_5. Each later rank was asked over only the options not yet chosen
  (Q 216-261), so its option list is set by the respondent's own earlier answers, which no
  condition or fill here can express; Q3_5 was auto-punched (one option left), not chosen.
ams2u_conjoint (4 tasks): Q4-Q7, "Which of these two candidates would you prefer to see in
  the United States Congress?" (1) Candidate A (2) Candidate B, nominal; one task per pair.
Missing: -1 Refused, dropped everywhere.


PERSONA

GfK KnowledgePanel profile (PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP, PPMARIT, PPWORK,
PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET) and the merged public-affairs items
DOV_XPARTY7, DOV_IDEO, DOV_REL1, DOV_REL2, as jmtyn. Declared missing, each occurring:
DOV_IDEO -1, DOV_REL1 14, DOV_REL2 7 (all "Refused"); DOV_XPARTY7 8 "Refused" never occurs.
DOV_REL1 code 2's label is truncated in the file, restored from Q 617; code 3's curly
apostrophe straightened (typography).
The candidates' party sits beside the respondent's party_id; the table states nothing about
what any party's voters think, so nothing is derivable by substitution (as c38xe).


JEV (recipe_prep, 26 Nov 2026)

Assignment: XTESS210 (0.88), accepted. Persona: accepted PPAGE, PPGENDER, PPINCIMP, PPETHM,
PPWORK, PPMARIT, DOV_REL1, PPHHSIZE (all >= 0.99). Overruled PPEDUC (0.99) for PPEDUCAT (the
GfK convention here; the education crosswalk merges PPEDUC's degree levels anyway). Region
REVIEW (ppreg9 0.40 vs PPREG4 0.45): PPREG4, as every GfK TESS recipe. Jev did not judge 47
columns (capped); read by hand: DOV_XPARTY7, DOV_IDEO, DOV_REL2, PPHOUSE, PPRENT, PPMSACAT,
PPNET mapped as jmtyn; their non-answer codes found by reading the labels (above).
Non-answers: "Refused" on Q1a-Q3_5, as declared (-1). No disagreement with the regex.
Directives quex refuses: the two Q3 fills "[if Xtess210=1,2,3,4, please insert: trade policy/
if Xtess210=5,6,7,8, please insert: education policy]" (REVIEW, Jev unsure whether they gate
stimulus text). They do: resolved by hand, in the conjoint preamble per XTESS210 and in Q3_1's
question through `policy`.


UK CHECK

Not applicable as a fit test: a Base-set (SocSci210) study. US Congress, Common Core.


CHECKED (26 Nov 2026, independent Sonnet checker): all 9,154 framing and 11,738 conjoint rows
rebuilt from the .sav, 0 mismatches; frames, articles and questions match the fielded docx XML
(textutil drops the Common Core frames' last sentence); the conjoint narration is required because
the frames and article are the manipulation and the pair choice its outcome; conjoint row order is
fixed (Q 328). Q1_Order / Q3_Order are recorded but listed in Q's order with the clause (a debt).


ANSWER KEY

{answer_key}
"""

ANSWER_KEY = """\
SocSci210 (crosscheck, 26 Nov 2026), checked against both recipes together: 17,844 rows =
our 3,060 (Q1) + 3,046 (Q2) + 11,738 (Q4-Q7), and their Q1 and Q2 tasks have exactly our
counts. Their 6 conditions are trade frame (2) on Q1, education frame (2) on Q2, and article
(2) on the conjoint, which they pool into one task. Their stimulus text is not the fielded
questionnaire's: their trade frames name the TTIP and ask about "reducing trade barriers",
and their article arms are a short TTIP / Common Core paragraph appended to Display4 (the
TTIP paragraph is the proposal's, Proposal/Peterson757.pdf), words no respondent saw. They also leave out Q3_1 (3,048 rows, which we build).
The run FAILS on that structure; both recipes built without --crosscheck. QC PASS on both,
with one warning not resolvable in a recipe: religion values "Evangelical or Protestant
Christian (...)", "Islam/Muslim" and "Jehovah's Witness" are not in
persona_crosswalk_religion.json (the 13-option KnowledgePanel REL1 scheme, as jtgyq, a42yg,
cug34, yv2ta; a catalogue entry a maker may not write). Our own check: every row of both
recipes recomputed from the .sav (condition text from XTESS210 and the pair's codes,
response from the item): 0 mismatches."""


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


def _str(dumper: yaml.SafeDumper, data: str) -> yaml.Node:
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_Dumper.add_representer(_Flow, _flow)
_Dumper.add_representer(str, _str)


def render(which: str) -> str:
    data = build_framing() if which == "framing" else build_conjoint()
    return yaml.dump(data, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    ok = True
    for which, path in RECIPES.items():
        text = render(which)
        if args.write:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
        elif not path.exists() or path.read_text() != text:
            ok = False
            print(f"DIFFERS: {path.relative_to(REPO)}", file=sys.stderr)
        else:
            print(f"identical: {path.relative_to(REPO)}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
