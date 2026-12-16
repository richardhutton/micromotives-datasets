#!/usr/bin/env python3
"""Write recipes/osf_yu4cg.yaml: which climate groups would people in the UK give £25 to?

    uv run python scripts/gen_osf_yu4cg.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_yu4cg.py           # write the recipe
    uv run python scripts/gen_osf_yu4cg.py --check   # exit 1 if the recipe differs

Foxe J, Dolšak N & Prakash A, "Varieties of climate activism: public support for mainstream
and unorthodox climate action", Environmental Research Communications (January 2024). Data and
code: OSF yu4cg. The fielded instrument was sent by Jana Foxe (author) on 14 Dec 2026 for this
use.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_yu4cg/, gitignored)
  VOC_data_long.csv  the authors' analysis file, one row per PROFILE: 10,230 = 1,023
        respondents x 5 tasks x 2 profiles. ID (the Qualtrics response id), Task 1-5, Profile
        1-2, Outcome (1 = this profile was chosen), the seven attributes as level text, then
        the survey answers (Q6-Q26) and the authors' derived variables.
  VOC_analytic_code.R  the authors' code: cregg marginal means and AMCEs (the answer key).
  fielded/Varieties_of_Climate_Advocacy_UK_Survey.qsf  the FIELDED Qualtrics survey (from the
        author). The authority on every word below.
  fielded/Varieties_of_Climate_Advocacy_UK_Survey.docx  a print of the same survey; it agrees.
  fielded/Climate_Activism_Conjoint.sdt  the conjoint design file (a Python pickle, NEVER
        unpickled here: it is read only as bytes, for the attribute and level strings it holds).

LICENCE. OSF states no licence. The author sent the instrument for this use (14 Dec 2026) and
rich approved building on that basis (16 Dec 2026), as for 0EIQXL.

THE DESIGN (the .qsf's survey flow, read here and asserted in check_instrument)
Consent; an introduction page (Q2); an attention check (Q3; failing it ends the survey); then
the conjoint block (F1-F5, one page each), and only then every other question: the climate and
behaviour items (Q6-Q14), the demographics (Q15-Q24), left-right self-placement (Q25) and vote
intention (Q26). Each task page shows a table of two organisations, "Group A" and "Group B",
on seven attributes, and asks which the respondent would be willing to donate £25 to.

The levels are drawn by the JavaScript on Q1 (the consent page): `featurearray` lists the seven
attributes and their levels; each level is drawn uniformly (weighted = 0) and independently for
every profile of every task, with no restrictions and duplicate profiles allowed
(noDuplicateProfiles = false). The ORDER of the seven attributes is shuffled ONCE per respondent
(`featureArrayKeys = shuffleArray(featureArrayKeys)`, before the task loop), so a person saw the
same row order in all five tables. The one order constraint, [["Primary Advocacy Tactic"]], has
a single element and so constrains nothing. The shuffled order lives only in the embedded fields
F-t-a, which are NOT in the deposit (no column of VOC_data_long.csv holds an order, a position
or an F- field; asserted), so no respondent's row order can be given (ledger 114, 155).

WHAT EACH ROW SAYS (the condition)
  1. The introduction (Q2), its first two sentences word-for-word: "There are many ways ...
     descriptions of their climate work." DROPPED: "In total, we will show you five tables with
     different organizational traits." (survey mechanics and a count of tasks: CONVENTIONS,
     "Sequence signposting"), and its bold closing line, "For each pair, compare the two
     options, and tell us which organization you would be willing to donate £25 to.", because
     the task page repeats that sentence word-for-word and the row carries it there.
     "in the next pages" is kept: it cites no position or count (the sdq2z precedent).
  2. The task page's text, identical on all five pages once the following are dropped: "Task N
     of 5" (a position) and "You will complete this task 5 times in total." (mechanics). The
     rest is word-for-word: "Now, we ask you to compare two climate groups. For each pair,
     compare the two options, and tell us which organization you would be willing to donate
     £25 to. Please read the descriptions of the two groups carefully."
  3. The table: the header "| Group A | Group B" and one line per attribute, "<attribute> |
     <level for A> | <level for B>". Attribute names and levels are the `featurearray`
     strings, which are exactly the deposit's level texts (asserted). The rows are in the
     script's own order, `featurearray`'s.
  4. One clause of OURS after the table, the EBSUNP_conjoint precedent: "(The rows of this
     table were shown in a random order that was not recorded.)"
  OURS, beyond the clause: the " | " separators and line layout of the table, and the blank
  lines between the parts. Every other word is the instrument's.
Group A is the deposit's Profile 1 and Group B its Profile 2: the task page puts F-t-1-a under
"Group A" and F-t-2-a under "Group B" (asserted on all five pages), and the deposit's profile
number is the script's profile index i in F-t-i-a. The answer is coded to that: 1 = Group A.
Earlier tables are not narrated: every table is an independent draw (the EBSUNP / c38xe
treatment).

ARMS. The condition is a sparse template (the DEL wave 4 aid conjoint pattern): the text with
one placeholder per attribute and group, fourteen dimensions whose levels are the
`featurearray` strings (code = 1-based position), and `cells_drawn`, the distinct tables the
deposit holds, since the full product (about 6e8 cells) cannot be expanded. condition_num is
the cell's odometer index. QC rule 5 renders a minimal pair for every factor from the template;
written out as arms, the 5,115 drawn tables held a minimal pair for only three of the fourteen
factors, and QC warned on the other eleven. The text does not depend on the task, so one table
shown in two tasks is one arm. A
respondent who by chance drew the identical table twice is a repeated prompt: the first showing
is kept and the number dropped is declared (CONVENTIONS, "A prompt shown twice by chance").

OUTCOME. One per task (task_num t-1): "Which of the organizations described above would you be
willing to donate £25 to?" (word-for-word; on every page), answers "Group A" / "Group B",
nominal 1-2 (binary_unordered), enumerated as '1 means "Group A"; 2 means "Group B".' (OUR
words, the 0EIQXL convention). Coded from Outcome: exactly one profile of each task is chosen
(asserted for all 5,115 tasks), so nothing is dropped.

PERSONA. Everything below was asked AFTER the conjoint; that is the only order there was.
  KEPT as stable facts (the demographics block, Q15-Q24):
  - gender <- Q15 (Male, Female, Non-binary, Other).
  - ethnicity <- Q16, in the deposit's short labels, with two written in the crosswalk's form
    of the SAME ONS group: "Black/African/Caribbean/Black British" -> "Black, Black British,
    Caribbean or African" and "Mixed/multiple ethnic groups" -> "Mixed or Multiple ethnic
    groups". "Arab" and "Other ethnic group" are left for the crosswalk (both -> Other ethnic
    group, a merge).
  - urban_rural <- Q18 (Urban, Semi-urban, Rural; the deposit's labels, which shorten the
    questionnaire's "Rural (countryside area, outside of a town or city)" etc.).
  - Under their own names, because no crosswalk scheme holds these UK lists and a field
    the crosswalk cannot place would warn (QC rule 14): marital_status_detail <- Q19 (nine
    options, civil partnership separate), employment_status <- Q22 ("What is your current
    occupation?", answered with an employment status), education_level <- Q24 (the
    deposit's short labels: "GCSE" for "GCSE (or equivalent, e.g. National 5)" and so on),
    personal_income_per_year_before_tax <- Q17 ("Please indicate your approximate income per
    annum (before tax)"; the bands as fielded, including the source's overlapping
    "£10,000-15,000"), number_of_children <- Q20 (0, 1, 2, "3 or more").
  - year_of_birth <- Q23, as answered. NOT the authors' `age`, which is 2024 minus the birth
    year for every respondent (asserted): the survey ran in 2023 (the .qsf was created on 5
    Oct 2023 and the article appeared in January 2024), so that age is one or two years too
    high, and the true age cannot be recovered from a birth year alone. The birth year is what
    the person said.
  - "Prefer not to say" is blank everywhere (and Q26's "Don't know").
  KEPT, ruled by rich (16 Dec 2026: "thats not a problem"):
  - left_right_self_placement <- Q25 (1 Left .. 11 Right), rendered "6 on a scale from 1
    (Left) to 11 (Right)" (the osf_m8zhk form);
  - general_election_vote_intention <- Q26 ("If there were a general election held tomorrow,
    which party would you vote for?"), the deposit's labels ("Labour Party", "Would not vote",
    ...). Under its own name, not party_id: it is a vote intention, not an identification.
    Both were asked after the conjoint. They are kept because (a) the conjoint is five
    donation choices between hypothetical climate groups, which names no party, no politician
    and no ideology, so neither answer is in the outcome's domain (unlike EBSUNP, a vote
    between party candidates) and neither can be read off the condition; (b) a left-right
    position and a vote intention are standing dispositions unlikely to move with five
    donation choices; (c) the authors treat both as fixed moderators (cj(..., by = ~party),
    by = ~ideology_simplecat). The case against: they ARE post-treatment, and the tables show
    protest tactics that are politically charged in the UK. Removing them is two lines here.
  LEFT OUT:
  - Q21 religion: NOT IN THE DEPOSIT. The deposit's Q21 column is a copy of Q18 (identical
    for all 1,023 respondents; asserted) and holds area labels, not religions.
  - Q6 (climate attitudes), Q7-Q13 (museum, sport, pride, protest attendance, donating,
    volunteering), Q14 (issue priorities) and the authors' recodes of them: attitudes and
    behaviours in the outcome's own domain (climate, donating, protest), answered after the
    conjoint. Not persona, and not built as outcomes (their condition would be the five
    tables already answered).
  - age, generation, age_cat, retired, party, ideology_*: the authors' recodes of the above.

NOT BUILT. Q3 (attention check), Q6-Q14 (see above).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the drawn levels themselves (columns
of the deposit); the persona is the demographics above; the non-answers are "Prefer not to say"
and "Don't know"; the condition has no questionnaire directives.

ANSWER KEY (tests/test_gen_osf_yu4cg.py, from the BUILT rows): the authors' cregg marginal
means and AMCEs (VOC_analytic_code.R, formula f2), run once in R on the deposit and pinned.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_yu4cg"
RAW = REPO / "data" / "raw" / STUDY_ID
DEPOSIT = RAW / "VOC_data_long.csv"
QSF = RAW / "fielded" / "Varieties_of_Climate_Advocacy_UK_Survey.qsf"
SDT = RAW / "fielded" / "Climate_Activism_Conjoint.sdt"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

N_RESPONDENTS = 1_023
TASKS = (1, 2, 3, 4, 5)
SIDES = ("A", "B")
PROFILE_SIDE = {1: "A", 2: "B"}  # the task page: F-t-1-a under Group A, F-t-2-a under B

# `featurearray` in the .qsf's Q1 JavaScript, in its order: (key, attribute, levels).
# A level's code in the coded file is its 1-based position here.
FEATURES: list[tuple[str, str, list[str]]] = [
    (
        "tactic",
        "Primary Advocacy Tactic",
        [
            "Museum and Art Gallery Protests",
            "Sporting Event Disruptions",
            "Traffic Stoppages",
            "Research and Education of the Public",
            "Lobbying policymakers on specific policies",
            "Litigation to stop fossil fuel projects",
        ],
    ),
    (
        "size",
        "Organization Size (No. of Employees)",
        ["10 Employees", "50 Employees", "100 Employees", "1000 Employees"],
    ),
    ("org_age", "Age of Organization", ["0-5 Years", "5-10 Years", "10-15 Years", "15+ Years"]),
    (
        "volunteers",
        "No. of Weekly Volunteers",
        ["5 Volunteers", "10 Volunteers", "50 Volunteers", "100 Volunteers"],
    ),
    (
        "programme_funds",
        "Percentage of Funds Going Directly to Programs",
        ["95% of funds", "75% of funds", "50% of funds", "25% of funds"],
    ),
    (
        "donation_revenue",
        "Share of Revenue from Citizen Donations",
        ["10% from donations", "20% from donations", "50% from donations", "80% from donations"],
    ),
    (
        "women_on_board",
        "Percentage of Women on Organization's Board of Directors",
        ["0% Women", "20% Women", "50% Women", "80% Women"],
    ),
]
KEYS = [k for k, _, _ in FEATURES]

# --- the words (the .qsf, word for word; asserted in check_instrument) -----------------------
INTRO = (
    "There are many ways in which environmental groups advocate for their cause, and in the "
    "next pages, we will display two hypothetical environmental organizations that we ask you "
    "to compare. In each comparison, you will see characteristics of these organizations and "
    "descriptions of their climate work."
)
INTRO_DROPPED_COUNT = "In total, we will show you five tables with different organizational traits."
INSTRUCTION = (
    "For each pair, compare the two options, and tell us which organization you would be "
    "willing to donate £25 to."
)
TASK_LEAD = "Now, we ask you to compare two climate groups."
TASK_DROPPED_MECHANICS = "You will complete this task 5 times in total."
TASK_CLOSE = "Please read the descriptions of the two groups carefully."
TASK_TEXT = f"{TASK_LEAD} {INSTRUCTION} {TASK_CLOSE}"
QUESTION = "Which of the organizations described above would you be willing to donate £25 to?"
ANSWERS = ["Group A", "Group B"]
HEADER = "| Group A | Group B"
ORDER_CLAUSE = "(The rows of this table were shown in a random order that was not recorded.)"
OUTCOME_QUESTION = f'{QUESTION} 1 means "Group A"; 2 means "Group B".'

# --- persona -------------------------------------------------------------------------------
BLANK = {"Prefer not to say", "Don’t know", "Don't know"}
# field -> (deposit column, {deposit label: text written to the coded file}). Labels not
# listed are written unchanged; a label outside `allowed` stops --prep.
ETHNICITY_REWRITE = {
    "Black/African/Caribbean/Black British": "Black, Black British, Caribbean or African",
    "Mixed/multiple ethnic groups": "Mixed or Multiple ethnic groups",
}
PERSONA_LABELS: dict[str, tuple[str, list[str]]] = {
    "gender": ("Q15", ["Male", "Female", "Non-binary", "Other"]),
    "ethnicity": (
        "Q16",
        [
            "White",
            "Mixed/multiple ethnic groups",
            "Asian/Asian British",
            "Black/African/Caribbean/Black British",
            "Arab",
            "Other ethnic group",
        ],
    ),
    "urban_rural": ("Q18", ["Rural", "Semi-urban", "Urban"]),
    "marital_status_detail": (
        "Q19",
        [
            "Single",
            "Married",
            "Separated, but still legally married",
            "Divorced",
            "Widowed",
            "In a registered civil partnership",
            "Separated, but still legally in a civil partnership",
            "Formerly in a civil partnership which is now legally dissolved",
        ],
    ),
    "employment_status": (
        "Q22",
        [
            "Full-time employed",
            "Part-time employed",
            "Self-employed",
            "Homemaker",
            "Looking after/caring for a family member or loved one",
            "Student",
            "Retired",
            "Unemployed",
        ],
    ),
    "education_level": (
        "Q24",
        [
            "Did not complete any formal schooling",
            "Primary education",
            "GCSE",
            "A Level",
            "Bachelor's Degree",
            "Master's Degree",
            "PhD or other doctoral degree",
            "Other",
        ],
    ),
    "personal_income_per_year_before_tax": (
        "Q17",
        [
            "£9,999 or less",
            "£10,000-15,000",
            "£15,000-19,999",
            "£20,000-24,999",
            "£25,000-29,999",
            "£30,000-39,999",
            "£40,000-49,999",
            "£50,000 or more",
        ],
    ),
    "number_of_children": ("Q20", ["0", "1", "2", "3 or more"]),
    "general_election_vote_intention": (
        "Q26",
        [
            "Conservative Party",
            "Green Party",
            "Labour Party",
            "Liberal Democrats",
            "Plaid Cymru",
            "Scottish National Party",
            "Reform UK",
            "Some other party",
            "Would not vote",
        ],
    ),
}
PERSONA_FIELDS = [*PERSONA_LABELS, "year_of_birth", "left_right_self_placement"]
# The questionnaire's long labels that the deposit shortens (asserted: each short label is the
# start of its questionnaire label, so the deposit chose no different words).
QSF_TAG = {"Q15", "Q16", "Q17", "Q18", "Q19", "Q20", "Q22", "Q24", "Q26"}


# --- reading the instrument ----------------------------------------------------------------
def plain(s: str) -> str:
    s = re.sub(r"<(?:br|/?div|/?td|/?tr|/?p|/?table)\b[^>]*>", " ", s)  # breaks: a space
    s = re.sub(r"<[^>]+>", "", s)  # inline tags (bold, span): nothing
    s = html.unescape(s).replace("\xa0", " ")
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def qsf() -> dict[str, Any]:
    out: dict[str, Any] = json.loads(QSF.read_text())
    return out


def questions() -> dict[str, dict[str, Any]]:
    return {
        e["Payload"]["DataExportTag"]: e["Payload"]
        for e in qsf()["SurveyElements"]
        if e["Element"] == "SQ"
    }


def featurearray() -> list[tuple[str, list[str]]]:
    js = questions()["Q1"]["QuestionJS"]
    m = re.search(r"var featurearray = (\{.*?\});", js)
    assert m, "featurearray not found in Q1's JavaScript"
    return list(json.loads(m.group(1)).items())


def check_instrument() -> None:
    """Every word the rows carry, and every design fact the docstring states, from the .qsf."""
    q = questions()
    # The levels: featurearray, in order, equals FEATURES; the design file holds the same.
    assert featurearray() == [(name, levels) for _, name, levels in FEATURES]
    sdt = SDT.read_bytes()  # bytes only: a pickle is never loaded
    pos = 0
    for _, name, levels in FEATURES:
        for s in [name, *levels]:
            at = sdt.find(s.encode(), pos if s != name else 0)
            assert at >= 0, s
            if s != name:
                pos = at
    # The randomisation: uniform, unrestricted, order shuffled once, before the task loop.
    js = q["Q1"]["QuestionJS"]
    for line in (
        "var weighted = 0;",
        "var restrictionarray = [];",
        "var K = 5;",
        "var N = 2;",
        "var noDuplicateProfiles = false;",
        'var attrconstraintarray = [["Primary Advocacy Tactic"]];',
    ):
        assert line in js, line
    assert js.count("shuffleArray(featureArrayKeys)") == 1
    assert js.index("shuffleArray(featureArrayKeys)") < js.index("for(var p = 1; p <= K; p++)")
    # The flow: intro, attention check, the conjoint, then everything else.
    blocks = {
        b["ID"]: b
        for e in qsf()["SurveyElements"]
        if e["Element"] == "BL"
        for b in e["Payload"].values()
    }
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    order = [blocks[f["ID"]]["Description"] for f in flow if f.get("ID") in blocks]
    assert order[:4] == [
        "Welcome and Consent",
        "Survey Introduction",
        "Attention Check",
        "Conjoint Group Attributes",
    ], order
    assert order.index("Political opinion") > order.index("Conjoint Group Attributes")
    # The introduction page.
    assert plain(q["Q2"]["QuestionText"]) == f"{INTRO} {INTRO_DROPPED_COUNT} {INSTRUCTION}"
    # The five task pages.
    for t in TASKS:
        page = q[f"F{t}"]
        text = plain(page["QuestionText"])
        lead, rest = text.split(" Group A Group B ", 1)
        assert lead == f"Task {t} of 5 {TASK_LEAD} {INSTRUCTION} {TASK_DROPPED_MECHANICS} " + (
            TASK_CLOSE
        ), (t, lead)
        assert rest.endswith(QUESTION), t
        assert [c["Display"] for c in page["Choices"].values()] == ANSWERS
        cells = re.findall(r"\$\{e://Field/(F-\d+(?:-\d+)+)\}", page["QuestionText"])
        want = [x for a in range(1, 8) for x in (f"F-{t}-{a}", f"F-{t}-1-{a}", f"F-{t}-2-{a}")]
        assert cells == want, t  # row label, then Group A = profile 1, Group B = profile 2
    # The persona questions: the deposit's labels start their questionnaire labels.
    for field, (tag, labels) in PERSONA_LABELS.items():
        fielded = [plain(c["Display"]) for c in q[tag]["Choices"].values()]
        for label in labels:
            assert any(f.startswith(plain(label)) for f in fielded), (field, label)


# --- reading the deposit -------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    df = pd.read_csv(DEPOSIT, dtype={"ID": str})
    return df.drop(columns=["Unnamed: 0"])


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_RESPONDENTS * 10 and df["ID"].nunique() == N_RESPONDENTS
    assert not [
        c
        for c in df.columns
        if re.match(r"F-\d", c) or any(w in c.lower() for w in ("order", "position", "rank"))
    ], "an order column exists: render it (ledger 114)"
    cells = df.groupby(["ID", "Task", "Profile"]).size()
    assert (cells == 1).all() and len(cells) == N_RESPONDENTS * 10
    assert set(df["Task"]) == set(TASKS) and set(df["Profile"]) == set(PROFILE_SIDE)
    chosen = df.groupby(["ID", "Task"])["Outcome"].agg(["sum", "size"])
    assert (chosen["sum"] == 1).all() and (chosen["size"] == 2).all()
    for _, name, levels in FEATURES:
        assert set(df[name]) <= set(levels) and df[name].notna().all(), name
    people = df.drop_duplicates("ID")
    per_person = list(df.columns[df.columns.get_loc("Q6_1") :])
    assert (df.groupby("ID")[per_person].nunique(dropna=False) <= 1).all().all()
    assert (people["Q21"] == people["Q18"]).all(), "Q21 is no longer a copy of Q18: map religion"
    assert ((people["age"] + people["Q23"]) == 2024).all()
    for field, (col, labels) in PERSONA_LABELS.items():
        extra = set(people[col].dropna()) - set(labels) - BLANK
        assert not extra, (field, extra)
    assert set(people["Q25_1"]) <= set(range(1, 12))


def code(key: str, level: str) -> int:
    return next(levels for k, _, levels in FEATURES if k == key).index(level) + 1


def level_of(key: str, c: int) -> str:
    return next(levels for k, _, levels in FEATURES if k == key)[c - 1]


def attr_var(key: str, side: str, t: int) -> str:
    return f"{key}_{side}_t{t}"


def condition_vars(t: int) -> list[str]:
    return [attr_var(k, s, t) for s in SIDES for k in KEYS]


KEY_VARS = condition_vars(1)


def persona_text(field: str, value: Any) -> str | None:
    if pd.isna(value) or value in BLANK:
        return None
    if field == "ethnicity":
        return ETHNICITY_REWRITE.get(value, value)
    return str(value)


def prep() -> pd.DataFrame:
    """One row per respondent: the fourteen level codes and the choice per task, and persona."""
    check_instrument()
    df = deposit()
    check_deposit(df)
    rows: dict[str, dict[str, Any]] = {}
    for rec in df.to_dict("records"):
        w = rows.setdefault(rec["ID"], {"ID": rec["ID"]})
        t, side = int(rec["Task"]), PROFILE_SIDE[int(rec["Profile"])]
        for key, name, _ in FEATURES:
            w[attr_var(key, side, t)] = code(key, rec[name])
        if rec["Outcome"] == 1:
            w[f"choice_t{t}"] = 1 if side == "A" else 2
        if t == 1 and side == "A":
            for field, (col, _) in PERSONA_LABELS.items():
                w[field] = persona_text(field, rec[col])
            w["year_of_birth"] = str(int(rec["Q23"]))
            w["left_right_self_placement"] = (
                f"{int(rec['Q25_1'])} on a scale from 1 (Left) to 11 (Right)"
            )
    cols = ["ID"]
    for t in TASKS:
        cols += [*condition_vars(t), f"choice_t{t}"]
    cols += PERSONA_FIELDS
    out = pd.DataFrame([rows[k] for k in sorted(rows)])[cols]
    assert len(out) == N_RESPONDENTS
    assert out[cols[: -len(PERSONA_FIELDS)]].notna().all().all()
    return out


# --- rendering -----------------------------------------------------------------------------
def table(codes: dict[str, dict[str, int]]) -> str:
    lines = [HEADER]
    for key, name, _ in FEATURES:
        a, b = (level_of(key, codes[s][key]) for s in SIDES)
        lines.append(f"{name} | {a} | {b}")
    return "\n".join(lines)


def render(codes: dict[str, dict[str, int]]) -> str:
    return "\n\n".join([INTRO, TASK_TEXT, table(codes), ORDER_CLAUSE])


def _codes(vals: tuple[int, ...]) -> dict[str, dict[str, int]]:
    n = len(KEYS)
    return {s: dict(zip(KEYS, vals[i * n : (i + 1) * n], strict=True)) for i, s in enumerate(SIDES)}


DIM_NAMES = [f"{k}_{s}" for s in SIDES for k in KEYS]  # in KEY_VARS order


def template_text() -> str:
    """The row with one placeholder per (attribute, group); the table in the script's order."""
    lines = [HEADER] + [f"{name} | {{{key}_A}} | {{{key}_B}}" for key, name, _ in FEATURES]
    return "\n\n".join([INTRO, TASK_TEXT, "\n".join(lines), ORDER_CLAUSE])


def dimensions() -> dict[str, dict[str, Any]]:
    return {
        f"{key}_{s}": {
            "var": attr_var(key, s, 1),
            "levels": {i: {"level": lv, "text": lv} for i, lv in enumerate(levels, 1)},
        }
        for s in SIDES
        for key, _, levels in FEATURES
    }


def build(wide: pd.DataFrame) -> tuple[list[tuple[int, ...]], int]:
    """The tables actually drawn (each a cell of fourteen codes, in KEY_VARS order), and the
    number of later repeats of an identical table within one respondent.

    The full product is (6 x 4^6)^2, about 6e8 cells, too many to expand, so the template is
    sparse and lists the drawn cells (ConditionTemplate.cells_drawn). Each is checked to
    render, through the template, exactly what `render` writes for it."""
    drawn: set[tuple[int, ...]] = set()
    per_resp: dict[str, list[tuple[int, ...]]] = {}
    for t in TASKS:
        for rec in wide[["ID", *condition_vars(t)]].itertuples(index=False):
            vals = tuple(int(v) for v in rec[1:])
            per_resp.setdefault(str(rec[0]), []).append(vals)
            drawn.add(vals)
    tpl = template_text()
    for vals in drawn:
        filled = tpl
        for name, c in zip(DIM_NAMES, vals, strict=True):
            filled = filled.replace(f"{{{name}}}", level_of(name.rsplit("_", 1)[0], c))
        assert filled == render(_codes(vals)), vals
    repeats = sum(len(v) - len(set(v)) for v in per_resp.values())
    return sorted(drawn), repeats


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_t{t}",
            "task_num": t - 1,
            "question": OUTCOME_QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            **({"condition_vars": condition_vars(t)} if t > 1 else {}),
        }
        for t in TASKS
    ]


TITLE = (
    "Varieties of climate activism: which of two hypothetical climate groups people would "
    "donate £25 to, by tactic (museum, sport and traffic protests, research, lobbying, "
    "litigation), size, age, volunteers, spending, donations and women on the board (UK adults, "
    "online, 2023)"
)
LICENCE = (
    "OSF yu4cg states no licence. Jana Foxe (author) sent the deposit's fielded instrument "
    "(.qsf, its .docx print and the conjoint design file) on 14 Dec 2026 for this use, and rich "
    "approved building on that basis on 16 Dec 2026, as for 0EIQXL."
)
PAPER = (
    'Foxe J, Dolšak N & Prakash A, "Varieties of climate activism: public support for '
    'mainstream and unorthodox climate action", Environmental Research Communications '
    "(January 2024). Data and code: OSF yu4cg."
)


def notes(repeats: int) -> str:
    return f"""\
{PAPER}

GENERATED by scripts/gen_osf_yu4cg.py; every judgement is in its docstring.

UK adults, online, 2023 (the .qsf was created 5 Oct 2023), 1,023 respondents. Before any other
question, each saw five tables, each of two hypothetical climate groups (Group A, Group B)
described on seven attributes drawn uniformly and independently: primary advocacy tactic (6),
size, age, weekly volunteers, share of funds going to programmes, share of revenue from
donations, share of women on the board (4 each). After each table: which group would you be
willing to donate £25 to? The condition is a sparse template; its cells are the tables drawn.

WORDING. The fielded Qualtrics survey (.qsf), sent by the author. Condition: the introduction
page's first two sentences, the task page's text, the table, and one clause of OURS. DROPPED:
"In total, we will show you five tables with different organizational traits." and "You will
complete this task 5 times in total." (mechanics and counts), "Task N of 5" (a position), and
the introduction's closing line, which the task page repeats word-for-word and the row carries
there. The table: header "| Group A | Group B" and one line per attribute, cells joined by
" | " (OURS: separators and layout only); names and levels are the script's `featurearray`
strings, equal to the deposit's. Group A is the deposit's Profile 1.

ROW ORDER. The seven attribute rows were shuffled once per respondent (the same order in all
five tables) and the order is NOT in the deposit: rendered in the script's order, followed by
the clause, OURS: "(The rows of this table were shown in a random order that was not
recorded.)"

OUTCOME. One per task: "Which of the organizations described above would you be willing to
donate £25 to?", nominal 1-2 with '1 means "Group A"; 2 means "Group B".' (OUR words). Exactly
one group chosen in every task; nothing dropped. {repeats} later showing(s) of a table a person
had already answered dropped as repeated prompts.

PERSONA (all asked after the conjoint, the only order there was): gender, ethnicity (two
deposit labels written in the crosswalk's form of the same ONS group), urban/rural; under their
own names: marital status (nine options), employment status, education level, personal income
per year before tax, number of children, year of birth (NOT the authors' age, which is 2024
minus birth year and so one or two years high for a 2023 survey); and, ruled by rich (16 Dec
2026), left-right self-placement (1-11) and general election vote intention: political, asked after
the conjoint, kept because the tables name no party or ideology and the authors treat both as
fixed moderators. "Prefer not to say" and "Don't know" blank. Religion is not in the deposit
(its Q21 column is a copy of Q18). Not persona and not built: the climate attitudes, cultural
and protest attendance, donating, volunteering and issue priorities (Q6-Q14), all in the
outcome's domain and answered after the conjoint.

Reproduced from the built rows: the authors' cregg marginal means (all 30 levels) and AMCEs
(all 23 non-reference levels), run in R on the deposit and pinned."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    cells, repeats = build(pd.read_csv(RAW / DATA_FILE, dtype={"ID": str}))
    out: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "ID",
        "notes": notes(repeats),
    }
    if repeats:
        out["repeated_prompts"] = {
            "keep": "first",
            "dropped": repeats,
            "reason": "Every level is redrawn independently for each task, and every task "
            "page carries the same words, so two of one respondent's tasks can by chance show "
            "the identical table.",
        }
    out |= {
        "condition": {
            "considered_and_rejected": {
                "Q6_Q14": "climate attitudes, attendance, donating, volunteering and issue "
                "priorities, asked after the conjoint and in the outcome's domain",
                "Q21": "religion: the deposit's Q21 column is a copy of Q18 (area)",
                "age": "the authors' age is 2024 minus birth year; year of birth is mapped",
            },
            "template": {
                "sparse": True,
                "text": template_text(),
                "dimensions": dimensions(),
                "cells_drawn": [_Flow(c) for c in cells],
            },
        },
        "outcomes": outcomes(),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }
    return out


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump() -> str:
    return yaml.dump(recipe(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
