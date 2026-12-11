#!/usr/bin/env python3
"""Derive EBSUNP's candidate conjoint (controversies and counteractions) from the deposit.

Hobolt & Osnabrügge, "Countering Authoritarian Behavior in Democracies", Political
Behavior (2025), doi:10.1007/s11109-024-09971-5 (open access, Europe PMC PMC12052917).
Replication deposit Harvard Dataverse doi:10.7910/DVN/EBSUNP (version 1, released 10 Aug
2024), CC0 1.0 (the API's latestVersion.license).

FILES (data/raw/EBSUNP, gitignored)
  data_analysis.dta (datafile 10431850, ?format=original)  the authors' analysis file:
        one row per PROFILE, 40,120 = 4,012 respondents x 5 tasks x 2 candidates.
  1-regression_analysis.R, 2-marginal_means.R, 3-further_analysis.R, functions.R,
        themes.R, README.docx  the authors' code and README.
  esm.pdf / esm.txt  the Springer online appendix (ESM_1): I.2 prints the intro, an
        example table (Table A6) and both questions; Table A4 and H list the levels.
  article_pmc.xml  the article (Europe PMC full text): Table 1, the dimensions and
        features; footnote 7 on attribute order.
  prereg_manipulated_variables.pdf, prereg_measured_variables.pdf  the two files of
        the OSF preregistration zc7b2 (registered 28 Jan 2021, before fielding; sha256
        7aa3d525..., 7c3a68e0..., equal to the registration's own record). The first
        holds the intro, an example table and the per-task lead lines; the second the
        questions as programmed.

THE DESIGN (article, Methods; ESM I.2; preregistration)
Deltapoll, online, February 2021, adults in England, 4,012 respondents. Each sees five
tasks; each task is a table of two candidates "standing for re-election to Parliament"
described on six dimensions: controversy (8), the MPs who reacted (2), their reaction (5),
gender (2), party (2), experience as minister (2), every level drawn uniformly and
independently (paper fn 8). After each table: a forced choice between Candidate A and B,
and a 1-7 rating of each candidate. Checked in the data, not assumed: 20,060 pairs, each
exactly one 'left' and one 'right' profile of one respondent and one round, exactly one
chosen; every respondent has rounds 1-5; ratings are exact sevenths (rating2 = (r-1)/6).

WHERE THE WORDS COME FROM, AND THE SPELLING (the riskiest judgement)
No fielded questionnaire or screenshot is deposited. Four documents print the words:
  * The preregistration (written before fielding): British spelling throughout, and an
    example table whose Reaction cells read "Multiple MPs from the candidate's own party
    did not react to the candidate's behaviour" and "Multiple MPs from another party
    criticised the candidate's behaviour for damaging democracy".
  * ESM Table A6, an example table written AFTER fielding: British spelling again
    ("criticised the candidate's behaviour for damaging democracy", "... was damaging
    to democracy"), though every other page of the ESM is in US spelling.
  * Article Table 1 and ESM Table A4: every level, in US spelling ("Criticized the
    candidate's behavior ...", "Did not react to the candidate's behavior").
  * The deposit's own value labels: abbreviated ("criticized the behavior").
Where the preregistration and the published tables differ in WORDS, the data settle
which was fielded, and the published tables are right every time: the preregistration's
"condemned the candidate's behaviour" is "criticized" in the data label (and its own
example table already says "criticised"); its "should rule without consulting the
parliament" is "may rule without consulting Parliament" in the data label. So the WORDS
of every level are article Table 1's. The SPELLING is the screen's: both example tables,
the one written before fielding and the one written after, print the levels they show in
British spelling, and the intro (the same in both documents) has "criticised" and
"behaviour"; the published tables are US-spelled throughout, including the two levels
both examples show British. Settled therefore: "behaviour" in all five reactions and
"criticised", the only two words in the levels that the two spellings write differently.
Of the five reactions, "did not react" (preregistration example), "criticised" (both
examples) and "called for ... expelled" (ESM example) are SEEN on an example screen;
"defended" and "refused to work" carry "behaviour" by that inference, and in the
preregistration's own level list. Capitalisation: the controversy starts with a capital
(both examples); a reaction is one cell, the MPs followed by their action in lower case
(both examples), which is also why paper fn 7 says the actor "always appears above" the
action.
One level's words cannot be settled: "Argued that a politician FROM a different party
constitutes a threat to Britain" (article Table 1, ESM Table A4) against "OF a
different party" (preregistration level list, ESM H.1's heading, and the post-treatment
threat item). The data label omits the phrase. Table 1 is used, because it is the
published list of the fielded features and is right wherever the data can test it; the
other three are a pre-fielding list and two texts that are not the conjoint.

  Intro: the preregistration's Preamble and ESM I.2, word-for-word identical. Kept: its
    first paragraph, its third (with its own slip "have been both been criticised"), and,
    for task 1 only, "Please review the information in the table very carefully."
    DROPPED: "You will see information about a series of candidates. The table below
    gives you information about the first two candidates." (survey mechanics and a
    position: "first two" is true of one task in five; CONVENTIONS, "Sequence
    signposting").
  Lead lines (preregistration only; tasks 2-4: "And now, we are interested in your
    opinion on these two candidates, based on the information below:"; task 5:
    "Finally, we are interested in your opinions about these two candidates, based on
    the information below:"). Task 5's "Finally, " cites a position and is dropped, so
    "we" becomes "We" (the del_w4 precedent). "And now, " is kept: it cites no position
    and follows the intro inside the row.
  Every row carries the intro's two paragraphs: the respondent read them before the
    first table and they describe every table; the row then gives that task's own
    instruction line and its table. Earlier tables are not narrated (independent draws;
    the c38xe / 4gczb treatment).
  Questions: ESM I.2 and the preregistration agree on both stems. Choice: "If you had to
    say, which of the two candidates do you prefer?", answers "Candidate A" / "Candidate
    B" (ESM; the preregistration's "Candidate 1/2" was written before the table's own
    column headings, which both examples give as A and B). Rating: "On a scale from 1 to
    7, where 1 indicates that you would never support this candidate, and 7 indicates
    that you would always support this candidate, where would you place each of the
    candidates?", 1 "Never support" .. 7 "Always support", one field per candidate.

THE TABLE AND ITS ROW ORDER
Both example tables: an empty corner, columns "Candidate A" and "Candidate B", rows
"Gender", "Party", "Experience as Minister", "Controversy", "Reaction". The order of the
rows "varies randomly" (article; preregistration: "We also randomize the order of the
candidate dimensions") and is NOT recorded: the deposit's 44 columns hold no order,
position or table variable and the authors' code never reads one. So the rows cannot be
given as any respondent saw them (ledger 114). They are rendered in the example tables'
order, and the row says so with one clause of OURS after the table, the hjn6m precedent:
"(The rows of this table were shown in a random order that was not recorded.)"
Each candidate's column is the deposit's `panel`: 'left' is Candidate A and 'right' is
Candidate B, as both examples place them; the answer is coded to that.
RENDERING (ours): the table as a header line "| Candidate A | Candidate B" and one line
per row, cells joined by " | " (the 4gczb layout); blank lines between intro, lead,
table and clause.

RECOVERING EACH PROFILE'S LEVELS
From the dummy columns, as the authors' regressions use them: the controversy is the one
of seven dummies set, or the extramarital affair (the baseline) when none is; likewise
the reaction (four dummies, baseline "did not react"); actor_same_party, female,
conservative, minister are 0/1. Asserted for every profile: at most one dummy of a set
is set, and the recovered level equals the deposit's own labelled factor (Controversy,
ReactionxActor, ReactionxAction, Gender, Party, Minister) under the one-to-one map below.
Asserted for every level: the words of the deposit's label (US spelling mapped to the
screen's, "GBP " to "£") occur in order inside the screen text, so a swapped text fails.
Every one of the 40,120 profiles resolves; nothing is dropped.

FACTORS (structured metadata, per side A/B): controversy, actor, action, gender, party,
minister, each the deposit's own short label. The wide file codes each as the 1-based
position of the level in article Table 1's order (gender, party and minister: Female/Male,
Conservative/Labour, Yes/No as Table 1 lists them).

WIDE FILE. The deposit is long; the pipeline reads one row per respondent, so the
generator derives EBSUNP_conjoint_wide.dta (data_file): resp_id (the deposit's ID),
per task t and side s the six codes, choice_t (1 = A chosen, 2 = B), rateA_t / rateB_t
(1-7, from rating2), lead_t (1 task 1, 2 tasks 2-4, 3 task 5: which instruction line the
screen carried, a property of the task, not a draw), age, gender_respondent.

OUTCOMES. 15 per respondent: per task t, the choice (task_num 3(t-1)), the rating of A
(+1) and of B (+2). The rating stem asks for both candidates on one screen, so each
rating row adds ONE sentence, "Report only your answer for Candidate A." (or B), per
CONVENTIONS "One stem, several labelled answer fields" (Candidate A / B are the
instrument's own labels). The choice is nominal 1-2 with its two answers enumerated in
the question ('1 means "Candidate A"; 2 means "Candidate B".', our words, the 0EIQXL
convention). No missing answers occur (chosen and rating2 complete for all 40,120).

PERSONA
  age <- age (years, 18-91).
  gender <- gender_respondent, a 0/1 column with no value labels. 1 is "Female": ESM
    Table A1 is computed on this file (its age bands reproduce to the printed digit) and
    gives the female share as 0.51; code 1 holds 0.509, which rounds to 0.51, while code 0
    holds 0.489, which rounds to 0.49 and contradicts A1. Independently, code-1
    respondents choose female candidates 4.1 points more often (about 3.9 SE; checker,
    11 Dec 2026). 9 respondents blank (the questionnaire's "In another way" and
    non-answers), left empty. Labels written by persona_label_rewrite.
  LEFT OUT, each for a stated reason:
  * party_identity / think_conservative: the respondent's own party (Conservative or
    Labour, leaners included). The candidate's party is an attribute of the profile and
    the outcome is a vote between candidates for Parliament, so the respondent's party is
    in the outcome's own domain: the EFXNLX / 35M5CV / 0EIQXL ruling.
  * high_school, high_income: the authors' binary dummies (52% and 21% of respondents),
    cut points undocumented; no crosswalk scheme can read them, and the questionnaire's
    own education and income questions are not deposited.
  * pluralism, authoritarianism, democracy, Q32-Q39: attitude scales (median splits) and
    the post-treatment threat ratings, answered AFTER the conjoint about the same
    controversies; not persona, and not built as outcomes (their condition would be the
    five tables already answered).

Jev (`scripts/recipe_prep.py`) was not run: the brief allowed no paid API calls. The
assignment is the deposit's documented dummy set, persona has two variables, and no
value label is a non-answer, so every question it asks was answered by reading.

Usage:
    uv run python scripts/gen_EBSUNP.py --check
    uv run python scripts/gen_EBSUNP.py --write
"""

from __future__ import annotations

import argparse
import re
import tempfile
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "EBSUNP_conjoint.yaml"
RAW_DIR = REPO / "data" / "raw" / "EBSUNP"
DEPOSIT = RAW_DIR / "data_analysis.dta"
WIDE = RAW_DIR / "EBSUNP_conjoint_wide.dta"  # derived by this script; the recipe's data_file

N_RESPONDENTS = 4_012
TASKS = (1, 2, 3, 4, 5)
SIDES = ("A", "B")
PANEL = {"left": "A", "right": "B"}

# (dimension, on-screen row label, dummy columns or None, deposit factor column).
# Each dimension's levels: (key, screen text, the deposit factor's label), in article
# Table 1's order; the wide file's code is the 1-based position in this list.
CONTROVERSY = [
    (
        "threat_britain",
        "Argued that a politician from a different party constitutes a threat to Britain",
        "Argued that a politician constitutes a threat",
    ),
    (
        "court_crisis",
        "Argued that the government may ignore courts in times of crisis",
        "Argued that the government may ignore courts",
    ),
    (
        "no_parliament",
        "Argued that the government may rule without consulting Parliament in times of crisis",
        "Argued that the government may rule without consulting Parliament",
    ),
    (
        "exclude_journalists",
        "Argued that the government should exclude certain journalists from press briefings",
        "Argued that the government should exclude journalists",
    ),
    (
        "online_harrasment",
        "Encouraged online harassment of a politician from a different party",
        "Encouraged online harassment",
    ),
    (
        "expenses",
        "Claimed £20,000 as parliamentary expenses for private purposes",
        "Claimed GBP 20,000 as parliamentary expenses",
    ),
    (
        "affair",  # baseline: no dummy set
        "Had an extramarital affair with a parliamentary assistant",
        "Had an extramarital affair",
    ),
    (
        "ignored_messages",
        "Ignored multiple messages from constituents",
        "Ignored multiple messages",
    ),
]
ACTOR = [
    ("own", "Multiple MPs from the candidate's own party", "MPs from the candidate's own party"),
    ("another", "Multiple MPs from another party", "MPs from another party"),
]
ACTION = [
    ("none", "did not react to the candidate's behaviour", "did not react"),  # baseline
    (
        "expelled",
        "called for the candidate to be expelled from the parliamentary party on the grounds "
        "that the candidate's behaviour was damaging to democracy",
        "called for the candidate to be expelled",
    ),
    (
        "criticized",
        "criticised the candidate's behaviour for damaging democracy",
        "criticized the behavior",
    ),
    ("defended", "defended the candidate's behaviour", "defended the behavior"),
    (
        "refused_work",
        "refused to work with the candidate on the grounds that the candidate's behaviour "
        "was damaging to democracy",
        "refused to work with the candidate",
    ),
]
GENDER = [("female", "Female", "Female"), ("male", "Male", "Male")]
PARTY = [("conservative", "Conservative", "Conservative"), ("labour", "Labour", "Labour")]
MINISTER = [("yes", "Yes", "Yes"), ("no", "No", "No")]

DIMENSIONS: dict[str, list[tuple[str, str, str]]] = {
    "gender": GENDER,
    "party": PARTY,
    "minister": MINISTER,
    "controversy": CONTROVERSY,
    "actor": ACTOR,
    "action": ACTION,
}
DEPOSIT_FACTOR = {
    "gender": "Gender",
    "party": "Party",
    "minister": "Minister",
    "controversy": "Controversy",
    "actor": "ReactionxActor",
    "action": "ReactionxAction",
}
CONTROVERSY_DUMMIES = [k for k, _, _ in CONTROVERSY if k != "affair"]
ACTION_DUMMIES = [k for k, _, _ in ACTION if k != "none"]
# Binary dimensions: the dummy column and the level key its 1 and its 0 stand for.
BINARY = {
    "actor": ("actor_same_party", "own", "another"),
    "gender": ("female", "female", "male"),
    "party": ("conservative", "conservative", "labour"),
    "minister": ("minister", "yes", "no"),
}

# The table, in the example tables' row order (ESM Table A6; preregistration Table 2).
ROW_LABELS = [
    ("Gender", "gender"),
    ("Party", "party"),
    ("Experience as Minister", "minister"),
    ("Controversy", "controversy"),
]
HEADER = "| Candidate A | Candidate B"
ORDER_CLAUSE = "(The rows of this table were shown in a random order that was not recorded.)"

PREAMBLE = (
    "Now imagine an election where you face a choice between two political candidates "
    "standing for re-election to Parliament. We would like your opinion on these candidates."
    "\n\n"
    "Politicians are sometimes involved in minor or major controversies, and these "
    "candidates have been both been criticised for some aspect of their behaviour or views "
    "in the past. We also give you details about other aspects of their experiences and "
    "background."
)
LEADS = {
    1: "Please review the information in the table very carefully.",
    2: "And now, we are interested in your opinion on these two candidates, based on the "
    "information below:",
    3: "We are interested in your opinions about these two candidates, based on the "
    "information below:",
}
LEAD_OF_TASK = {1: 1, 2: 2, 3: 2, 4: 2, 5: 3}

CHOICE_Q = (
    "If you had to say, which of the two candidates do you prefer? "
    '1 means "Candidate A"; 2 means "Candidate B".'
)
RATING_STEM = (
    "On a scale from 1 to 7, where 1 indicates that you would never support this candidate, "
    "and 7 indicates that you would always support this candidate, where would you place "
    "each of the candidates?"
)

ATTRS = ["gender", "party", "minister", "controversy", "actor", "action"]


def attr_var(attr: str, side: str, t: int) -> str:
    return f"{attr}_{side}_t{t}"


def condition_vars(t: int) -> list[str]:
    return [f"lead_t{t}", *(attr_var(a, s, t) for s in SIDES for a in ATTRS)]


KEY_VARS = condition_vars(1)


# --- level texts -------------------------------------------------------------------

_SCREEN_SPELLING = {"criticized": "criticised", "behavior": "behaviour", "gbp": "£"}


def _words(text: str) -> list[str]:
    return re.findall(r"£|[\w']+", text.lower().replace("’", "'"))


def label_fits_text(label: str, text: str) -> bool:
    """The deposit label's words, in the screen's spelling, occur in order in the text."""
    want = [_SCREEN_SPELLING.get(w, w) for w in _words(label)]
    have = iter(_words(text))
    return all(any(w == h for h in have) for w in want)


def check_levels(dims: dict[str, list[tuple[str, str, str]]] = DIMENSIONS) -> None:
    for dim, levels in dims.items():
        keys = [k for k, _, _ in levels]
        if len(set(keys)) != len(keys) or len({t for _, t, _ in levels}) != len(levels):
            raise ValueError(f"{dim}: levels are not distinct")
        for key, text, label in levels:
            if not label_fits_text(label, text):
                raise ValueError(f"{dim}/{key}: deposit label {label!r} is not in {text!r}")
            if "|" in text:
                raise ValueError(f"{dim}/{key}: a '|' would break the table layout")


# --- reading the deposit -----------------------------------------------------------


def _key_of(row: pd.Series, dim: str) -> str:
    if dim in BINARY:
        col, one, zero = BINARY[dim]
        v = row[col]
        if v not in (0, 1):
            raise ValueError(f"{col} is {v!r}")
        return one if v == 1 else zero
    dummies, base = (
        (CONTROVERSY_DUMMIES, "affair") if dim == "controversy" else (ACTION_DUMMIES, "none")
    )
    on = [d for d in dummies if row[d] == 1]
    if any(row[d] not in (0, 1) for d in dummies) or len(on) > 1:
        raise ValueError(f"{dim}: dummies {on} on one profile")
    return on[0] if on else base


def read_deposit(path: Path = DEPOSIT) -> tuple[pd.DataFrame, dict[str, dict[float, str]]]:
    df, meta = pyreadstat.read_dta(str(path))
    return df, meta.variable_value_labels


def profiles(df: pd.DataFrame, value_labels: dict[str, dict[float, str]]) -> pd.DataFrame:
    """One row per profile: respondent, task, side, the six level keys, chosen, rating."""
    check_levels()
    if len(df) != N_RESPONDENTS * 10 or df["ID"].nunique() != N_RESPONDENTS:
        raise ValueError(f"{len(df)} profiles of {df['ID'].nunique()} respondents")
    label_to_key = {
        dim: {label: key for key, _, label in levels} for dim, levels in DIMENSIONS.items()
    }
    for dim, col in DEPOSIT_FACTOR.items():
        if set(value_labels[col].values()) != set(label_to_key[dim]):
            raise ValueError(f"{col}: value labels drifted: {value_labels[col]}")
    out = []
    for _, row in df.iterrows():
        rec: dict[str, Any] = {
            "resp_id": int(row["ID"]),
            "task": int(row["round"]),
            "side": PANEL[row["panel"]],
            "pair_id": row["pair_id"],
            "chosen": int(row["chosen"]),
        }
        for dim in ATTRS:
            key = _key_of(row, dim)
            deposit_label = value_labels[DEPOSIT_FACTOR[dim]][float(row[DEPOSIT_FACTOR[dim]])]
            if label_to_key[dim][deposit_label] != key:
                raise ValueError(f"{dim}: dummies say {key}, {DEPOSIT_FACTOR[dim]} says otherwise")
            rec[dim] = key
        rating = row["rating2"] * 6 + 1
        if abs(rating - round(rating)) > 1e-9 or not 1 <= round(rating) <= 7:
            raise ValueError(f"rating2 {row['rating2']!r} is not a seventh")
        rec["rating"] = round(rating)
        rec["age"] = row["age"]
        rec["gender_respondent"] = row["gender_respondent"]
        out.append(rec)
    p = pd.DataFrame(out)
    g = p.groupby("pair_id")
    if not (g.size() == 2).all() or not (g["chosen"].sum() == 1).all():
        raise ValueError("a pair is not two profiles with exactly one chosen")
    if not (g["side"].agg(lambda s: tuple(sorted(s))) == ("A", "B")).all():
        raise ValueError("a pair is not one left and one right profile")
    if (g["resp_id"].nunique() != 1).any() or (g["task"].nunique() != 1).any():
        raise ValueError("a pair spans respondents or tasks")
    tasks = p.groupby("resp_id")["task"].agg(lambda s: tuple(sorted(set(s))))
    if not (tasks == TASKS).all():
        raise ValueError("a respondent does not have tasks 1-5")
    for col in ("age", "gender_respondent"):
        if (p.groupby("resp_id")[col].nunique(dropna=False) > 1).any():
            raise ValueError(f"{col} varies within a respondent")
    return p


def code(dim: str, key: str) -> int:
    return [k for k, _, _ in DIMENSIONS[dim]].index(key) + 1


def widen(p: pd.DataFrame) -> pd.DataFrame:
    rows: dict[int, dict[str, Any]] = {}
    for rec in p.itertuples(index=False):
        w = rows.setdefault(
            rec.resp_id,
            {"resp_id": rec.resp_id, "age": rec.age, "gender_respondent": rec.gender_respondent},
        )
        t, s = rec.task, rec.side
        for dim in ATTRS:
            w[attr_var(dim, s, t)] = code(dim, getattr(rec, dim))
        w[f"rate{s}_t{t}"] = rec.rating
        if rec.chosen == 1:
            w[f"choice_t{t}"] = 1 if s == "A" else 2
        w[f"lead_t{t}"] = LEAD_OF_TASK[t]
    cols = ["resp_id"]
    for t in TASKS:
        cols += [*condition_vars(t), f"choice_t{t}", f"rateA_t{t}", f"rateB_t{t}"]
    cols += ["age", "gender_respondent"]
    wide = pd.DataFrame([rows[k] for k in sorted(rows)])[cols]
    if len(wide) != N_RESPONDENTS or wide[cols[:-1]].isna().any().any():
        raise ValueError("wide file has a gap")
    for c in cols[:-2]:
        wide[c] = wide[c].astype("int64")
    return wide


# --- rendering ---------------------------------------------------------------------


def text_of(dim: str, c: int) -> str:
    return DIMENSIONS[dim][c - 1][1]


def label_of(dim: str, c: int) -> str:
    return DIMENSIONS[dim][c - 1][2]


def table(codes: dict[str, dict[str, int]]) -> str:
    lines = [HEADER]
    for row_label, dim in ROW_LABELS:
        a, b = (text_of(dim, codes[s][dim]) for s in SIDES)
        lines.append(f"{row_label} | {a} | {b}")
    react = [
        f"{text_of('actor', codes[s]['actor'])} {text_of('action', codes[s]['action'])}"
        for s in SIDES
    ]
    lines.append(f"Reaction | {react[0]} | {react[1]}")
    return "\n".join(lines)


def render(lead: int, codes: dict[str, dict[str, int]]) -> str:
    return "\n\n".join([PREAMBLE, LEADS[lead], table(codes), ORDER_CLAUSE])


def _codes(vals: tuple[int, ...]) -> tuple[int, dict[str, dict[str, int]]]:
    lead, rest = vals[0], vals[1:]
    codes = {
        s: dict(zip(ATTRS, rest[i * 6 : (i + 1) * 6], strict=True)) for i, s in enumerate(SIDES)
    }
    return lead, codes


def build(wide: pd.DataFrame) -> tuple[list[dict[str, Any]], int]:
    """Every distinct screen drawn (task-major, then respondent order), and the number of
    later repeats of an identical screen within one respondent."""
    arms: list[dict[str, Any]] = []
    seen: set[tuple[int, ...]] = set()
    per_resp: dict[int, list[tuple[int, ...]]] = {}
    for t in TASKS:
        cv = condition_vars(t)
        for rec in wide[["resp_id", *cv]].itertuples(index=False):
            vals = tuple(int(v) for v in rec[1:])
            per_resp.setdefault(int(rec[0]), []).append(vals)
            if vals in seen:
                continue
            seen.add(vals)
            lead, codes = _codes(vals)
            factors = {f"{dim}_{s}": label_of(dim, codes[s][dim]) for s in SIDES for dim in ATTRS}
            arms.append(
                {
                    "raw_values": dict(zip(KEY_VARS, vals, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": render(lead, codes),
                }
            )
    repeats = sum(len(v) - len(set(v)) for v in per_resp.values())
    return arms, repeats


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for t in TASKS:
        base = 3 * (t - 1)
        cv = condition_vars(t)
        out.append(
            {
                "var": f"choice_t{t}",
                "task_num": base,
                "question": CHOICE_Q,
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
                "condition_vars": cv,
            }
        )
        for k, s in enumerate(SIDES, start=1):
            out.append(
                {
                    "var": f"rate{s}_t{t}",
                    "task_num": base + k,
                    "question": f"{RATING_STEM}\nReport only your answer for Candidate {s}.",
                    "scale": {
                        "min": 1,
                        "max": 7,
                        "min_label": "Never support",
                        "max_label": "Always support",
                    },
                    "response_recode": {i: i for i in range(1, 8)},
                    "condition_vars": cv,
                }
            )
    return out


FACTORS = [f"{dim}_{s}" for s in SIDES for dim in ATTRS]

NOTES = """\
Hobolt & Osnabrügge, "Countering Authoritarian Behavior in Democracies", Political Behavior
(2025), doi:10.1007/s11109-024-09971-5. Replication deposit Harvard Dataverse
doi:10.7910/DVN/EBSUNP (v1, 10 Aug 2024, CC0 1.0). Built from data_analysis.dta (one row per
profile; reshaped by scripts/gen_EBSUNP.py into EBSUNP_conjoint_wide.dta, a derived file),
with the words from the article (Table 1), its online appendix (ESM I.2, Table A6) and the
OSF preregistration zc7b2's two questionnaire files. scripts/gen_EBSUNP.py's module
docstring is the full account of every judgement; this is its summary.

SAMPLE. Deltapoll (Dynata panel), online, February 2021, 4,012 adults in England.

DESIGN. Five tasks per respondent. Each is a table of two candidates "standing for
re-election to Parliament" on six dimensions, every level drawn uniformly and independently:
controversy (8), the MPs reacting (own party / another party), their reaction (5), gender,
party (Conservative / Labour), experience as minister. After each table, a forced choice
and a 1-7 rating of each candidate. Arms are the distinct screens drawn.

CONDITION. The intro's first and third paragraphs (word-for-word, incl. its slip "have been
both been criticised"), then the task's own instruction line, then the table, then one
clause of OURS. Task 1: "Please review the information in the table very carefully."
Tasks 2-4: "And now, we are interested in your opinion on these two candidates, based on
the information below:". Task 5: "We are interested in your opinions about these two
candidates, based on the information below:" (the screen's "Finally, " dropped as a
position, so "we" is capitalised). DROPPED from the intro: "You will see information about
a series of candidates. The table below gives you information about the first two
candidates." (mechanics, and a position). The table: header "| Candidate A | Candidate B"
and rows Gender, Party, Experience as Minister, Controversy, Reaction, cells joined by
" | " (OURS: the separator and line layout only). The Reaction cell is the MPs followed by
their action, as both example tables print it. Candidate A is the deposit's 'left'
profile, B its 'right'.

WORDING AND SPELLING. No fielded questionnaire or screenshot exists in the deposit. Level
WORDS are article Table 1's: where the preregistration differs ("condemned"; "should rule
without consulting the parliament"), the deposit's own value labels agree with Table 1.
SPELLING is British ("behaviour" in all five reactions, "criticised"): both example tables,
written before and after fielding, print the levels they show that way, as does the intro,
while the published tables are US-spelled throughout. Unsettled: "a politician from a
different party" (Table 1, ESM Table A4) against "of a different party" (preregistration
list, ESM H.1, the post-treatment threat item); Table 1's "from" is used.

ROW ORDER. Randomised (article; preregistration) and NOT recorded in the deposit: rendered
in the example tables' order, followed by the clause, OURS: "(The rows of this table were
shown in a random order that was not recorded.)"

OUTCOMES. 15 per respondent, per task t: the choice (task_num 3(t-1)), "If you had to say,
which of the two candidates do you prefer?", nominal, answers enumerated as '1 means
"Candidate A"; 2 means "Candidate B".' (OUR words); then the rating of each candidate (+1,
+2), the stem word-for-word plus ONE ADDED sentence, "Report only your answer for Candidate
A." (or B) (CONVENTIONS, "One stem, several labelled answer fields"), 1 "Never support" ..
7 "Always support". The deposit stores the rating as (r-1)/6; recovered exactly. No missing
answers.

FACTORS. controversy, actor, action, gender, party, minister for A and B: the deposit's own
short labels. Recovered from the dummy columns, checked against the deposit's labelled
factors for all 40,120 profiles.

PERSONA. age (years); gender from gender_respondent (0/1, unlabelled): 1 = Female because
ESM Table A1 (computed on this file) gives 0.51 female: code 1 holds 0.509 (rounds to 0.51),
code 0 0.489 (rounds to 0.49) (persona_label_rewrite).
Left out: party_identity and think_conservative (the respondent's party, in the outcome's
domain: a vote between Conservative and Labour candidates; the EFXNLX / 35M5CV ruling);
high_school and high_income (binary dummies, cut points undocumented, no crosswalk scheme);
pluralism, authoritarianism, democracy (median-split scales) and Q32-Q39 (post-treatment
threat ratings, answered after the conjoint).

NOT BUILT. Q32-Q39, the post-treatment threat ratings of the eight controversies: answered
after the five tables, so a row's condition would be the whole conjoint already answered.

LICENCE. CC0 1.0, stated on the deposit.
"""


def build_recipe(arms: list[dict[str, Any]], repeats: int) -> dict[str, Any]:
    recipe: dict[str, Any] = {
        "study_id": "EBSUNP",
        "experiment": "conjoint",
        "source": "dataverse",
        "title": "Countering Authoritarian Behavior in Democracies "
        "(candidate controversy and counteraction conjoint)",
        "data_file": WIDE.name,
        "licence": "CC0 1.0 Universal, stated on the Harvard Dataverse deposit "
        "doi:10.7910/DVN/EBSUNP.",
        "comparable_to_socsci210": False,
        "participant_id_var": "resp_id",
        "notes": NOTES,
    }
    if repeats:
        recipe["repeated_prompts"] = {
            "keep": "first",
            "dropped": repeats,
            "reason": "Every level is redrawn independently on each task, so two of a "
            "respondent's tasks 2-4 (which share an instruction line) can by chance show "
            "the identical table.",
        }
    recipe |= {
        "condition": {
            "source_vars": KEY_VARS,
            "factors": FACTORS,
            "considered_and_rejected": {},
            "arms": arms,
        },
        "outcomes": build_outcomes(),
        "response_recode": {i: i for i in range(1, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender_respondent"},
        "persona_missing": {},
        "persona_label_rewrite": {"gender_respondent": {0: "Male", 1: "Female"}},
    }
    return recipe


def dump(recipe: dict[str, Any]) -> str:
    return yaml.safe_dump(recipe, sort_keys=False, allow_unicode=True, width=100)


def derive() -> tuple[pd.DataFrame, list[dict[str, Any]], int]:
    df, labels = read_deposit()
    wide = widen(profiles(df, labels))
    arms, repeats = build(wide)
    return wide, arms, repeats


def write_wide(wide: pd.DataFrame, path: Path) -> None:
    pyreadstat.write_dta(wide, str(path))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="compare against the recipe")
    ap.add_argument("--write", action="store_true", help="(re)write the recipe and wide file")
    args = ap.parse_args()

    wide, arms, repeats = derive()
    print(f"generated {len(arms):,} arms; {repeats} repeated screen(s)")
    text = dump(build_recipe(arms, repeats))

    if args.write:
        write_wide(wide, WIDE)
        RECIPE.write_text(text)
        print(f"wrote {RECIPE.relative_to(REPO)} and {WIDE.relative_to(REPO)}")
        return 0

    if not RECIPE.exists() or not WIDE.exists():
        print("recipe or wide file missing -- run with --write")
        return 1
    ok = RECIPE.read_text() == text
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "wide.dta"
        write_wide(wide, fresh)
        if not spss.read(fresh).df.equals(spss.read(WIDE).df):
            print("WIDE FILE DIFFERS from what this script derives")
            ok = False
    print("IDENTICAL" if ok else "RECIPE DIFFERS from what this script derives")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
