#!/usr/bin/env python3
"""Write recipes/leeds_1421.yaml: which of two Leeds-London trains UK adults choose when the
seat availability, the service quality and the CO2 difference are described in a gain or a loss
frame.

    uv run python scripts/gen_leeds_1421.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_leeds_1421.py           # write the recipe
    uv run python scripts/gen_leeds_1421.py --check   # exit 1 if the recipe differs

Research Data Leeds 1421, "Valence Framing in Multi-attribute Decision-making", Olivia Barnes,
Stephane Hess and Thomas Hancock (Institute for Transport Studies, University of Leeds), 2025,
doi:10.5518/1709. CC BY 4.0. Related publication "Revisiting framing effects: integrating
multiple valence frames in choice modelling" is in preparation (README): no paper, no estimates.
Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/leeds_1421/, gitignored; every file of the record, fetched 28 Dec 2026)
  README_Barnes_2025.txt   the design (below), the eight versions' frames, the sample.
  valence_frame_survey_v1.xlsx .. _v8.xlsx   one per framing version: sheet `data` (one row
        per answered task: RID, DESIGN_ROW, SCENARIO, SEQ, pref1, a1_x1..a1_x7, a2_x1..a2_x7)
        and sheet `dictionary`, SurveyEngine's data dictionary: the question ("Which would you
        choose?"), every attribute's name and every level's label as the survey rendered it,
        HTML included. The README: "For exact question wording for each treatment condition,
        see data dictionary in relevant excel file." THE AUTHORITY ON EVERY WORD BELOW.
  valence_frame_survey_covariates.xlsx   one row per person (410): age band, gender, personal
        income, the version order (treatment_choice), the block per version (block_choice,
        design_k_offset), task timings, risk preference, speeder flag; and its dictionary.
  --prep also writes data/raw/leeds_1421/dictionaries.txt, the nine dictionary sheets and the
        README as plain text, so the reviewers read the instrument (they do not read .xlsx).
  NOT IN THE DEPOSIT: screenshots, the survey's introduction or scenario page, the column
        headings, and the tree icon pictures (3kg1.5.png, 6kg3.png, named in the HTML).

THE DESIGN (README; asserted in check_deposit)
  Each choice task is two trains described by travel cost (£30-£50), travel time (2 hours to
  2 hours 40 mins), seat availability, service quality and CO2 emissions. Three frames:
    risky-choice (seat availability): one train's seats are certain ("160 of the 200 seats will
      be taken" / "40 of the 200 seats will be free") and the other's risky ("80% chance of not
      getting a seat" / "20% chance of getting a seat"); loss or gain;
    attribute (service quality): "80% of customers are dissatisfied" / "20% ... satisfied";
      negative or positive;
    goal (CO2): one message comparing the trains, "By choosing Train 1, you will miss out on
      saving 6kg of CO2 emissions compared to Train 2" / "By choosing Train 2, you will save 6kg
      ...", with a tree icon diagram and the caption "worth 3 trees a month"; loss or gain.
  2x2x2 = 8 versions, V1 (loss, negative, loss) .. V8 (gain, positive, gain) as the README
  lists them. ONE Ngene design of 60 tasks in 15 blocks of 4 serves all eight versions: every
  DESIGN_ROW carries the same codes in all eight files (asserted), and a code means the same
  quantity in every frame (40 free = 160 taken; 20% satisfied = 80% dissatisfied; asserted
  level by level from the labels). WITHIN-SUBJECT: each person met FOUR of the eight versions
  (treatment_choice, a random four of 1-8, in that order) and, for each, one block
  (block_choice, four distinct letters a-o): 16 tasks. DESIGN_ROW = design_k_offset + SEQ and
  SCENARIO = 4 x (k - 1) + SEQ, where k is the version's place in treatment_choice (asserted
  for every row), so SCENARIO is the task's place in the person's sequence.

  Seat availability: each train shows x3 (certain) or x4 (risky) and the other is blank (code 6,
  no label); exactly one train is certain (asserted). CO2: the message is one cell, a1_x6 or
  a2_x6, the other blank (code 6); the trees picture and caption (x7) sit with it and are fixed
  by it: 3kg -> "worth 1.5 trees a month" (3kg1.5.png), 6kg -> "worth 3 trees a month"
  (6kg3.png), equal -> nothing (asserted). a1 is Train 1 and a2 Train 2: a1's codes describe
  Train 1's own emissions (a1 code 1 = Train 1 emits 6kg more, in both frames' wording, and a2
  code 1 = Train 2 emits 6kg more), and pref1's options are opt1 and opt2.

WHO IS BUILT. The 410 people of the covariates file (the README's final sample, "after
excluding those under 18"; no one in it is under 18), all 16 tasks each, no answer missing:
6,560 rows. The data files also hold seven task rows of four other RIDs (257, 245, 167, 215:
two, one, three and one rows, three of them unanswered) who are not in the covariates file;
not built (no persona, not in the sample, incomplete). Six people carry the Speeder flag
("response time below a third of the survey median"); kept, as the deposit keeps them in the
sample. Participant ids "leeds1421_<RID>". Fielded 14-22 November 2024 (START).

ARMS. One arm per distinct table: a design row rendered in a version's words. The eight files
print some labels slightly differently (the service row is "Service Quality On These Routes" in
V1-V2, "Service Quality On This Route" in V3-V7 and "Service Quality" in V8; V8 writes "minutes"
for "mins"; V4 writes "130 seats of the 200 seats" for V3's "130 of the 200 seats"; and so on),
and each version keeps its own words. Two versions share an arm only when they render the same
text, which happens when they differ only in the goal frame and the trains' emissions are equal
("Equal CO2 emissions for both trains" reads the same in both): V1-V2, V3-V4 and V5-V6 on such
rows (not V7-V8, whose words differ). 446 arms (asserted in the tests): 60 design rows x 8
versions, less the 34 shared. Every arm's text is distinct (asserted). condition_num runs over
design rows, then versions in order. --prep writes cs_1..cs_16 (the arm number + 1 for the
person's k-th task) and answer_1..answer_16 (pref1); outcome k reads answer_k under cs_k,
task_num k - 1 (the order on screen, which the deposit records).

FACTORS (structured metadata): risky_frame (loss / gain), attribute_frame (negative /
positive), goal_frame (loss / gain / "not shown (equal emissions)"), versions (the version
files whose words the arm renders, "V3" or "V1, V2"), and each train's levels in frame-free
words of ours (t1_cost, t1_time, t1_seat, t1_service, t2_..., co2_difference, co2_shown_with):
"certain: 160 of 200 seats taken (40 free)", "risky: 20% chance of getting a seat", "20%
satisfied (80% dissatisfied)", "Train 2 emits 6kg less". These never reach the text; they let
held-out splits and analysis read the design. Because `versions` separates every pair of
versions, no factor has a minimal pair and QC rule 5 reports all as nested (as for every
choice design here); tests/test_gen_leeds_1421.py checks instead that each frame changes the
framed lines, and only those, between versions on the same design row.

WHAT EACH ROW SAYS (the condition), word-for-word from that version's dictionary except OURS:
  "Train 1", then one line per attribute shown for it, "<attribute name>: <level label>", in
  the dictionary's order (Travel Cost, Travel Time, Seat Availability, Service Quality On These
  Routes, CO2 Emissions); a blank line; the same for "Train 2".
  - HTML is removed (<b> bold, <div>, <img>) and spaces collapsed: typography. Bold marked the
    framed words ("taken", "not", "dissatisfied", "miss out on saving", "Train 1"); it is lost
    as the corpus drops bold everywhere (gen_0EIQXL). The labels' own wording is kept, including
    "160 seats of the 200 seats" beside "130 of the 200 seats" where a version prints it so.
  - "Seat Availability2" is SurveyEngine's second attribute name for the risky seat level (each
    train shows one of the two); rendered "Seat Availability", the name both seat rows describe.
    A judgement: the screen's row label is not in the deposit.
  - The CO2 message goes under the train whose cell holds it (a1 or a2); the train whose cell is
    blank has no CO2 line. Under the message, where a picture was shown, one clause of ours,
    "(here the screen showed a tree icon diagram, which is not in the deposit)", the README's
    own name for it, then its caption word-for-word ("worth 3 trees a month"). The picture is
    not described: we have not seen it. The caption carries the number of trees; the CO2 frame
    itself is text, so all eight versions are built and nothing goes to the image list.
  - "Train 1" / "Train 2" as the column names: the deposit names the alternatives opt1 / opt2,
    and the instrument's own CO2 messages call them "Train 1" and "Train 2" ("By choosing
    Train 1 ... compared to Train 2"), which only reads if the screen named them so. THE
    RISKIEST JUDGEMENT IN THIS BUILD, with the seat label above.
  NOT RENDERED, because the deposit does not hold it: the introduction (the README describes it
  as a choice between "two unlabelled one-way, advance train journeys for leisure purposes,
  with the ticket valid only for the selected journey", Leeds-London durations; that is a
  summary, not the screen's words, so it is not transcribed). Omitted and documented, the
  "Never invent stimulus text" ruling. No shared_context.

OUTCOME. "Which would you choose?" (the dictionary's pref1, word-for-word) then OURS '1 means
"Train 1"; 2 means "Train 2".' Nominal 1-2, the data's codes.

PERSONA (covariates file; when they were asked is not recorded). Labels word-for-word.
  - age_band <- Age: 18-24 .. 65+ ("Under 18" never occurs).
  - gender <- Gender: Male / Female (code 3 "Other", with its text box, never occurs).
  - income_personal <- Income (coded as personal_income, the name tests/test_income_fields.py
    knows), "What is your personal annual income?": the ten printed bands
    (£0 .. £80000+). Crosswalk scheme uk_leeds_1421, arithmetic, merges only: £0 to "under
    £5,000 per year"; £1 - £9999 to "under £10,000 per year"; £10000 - £19999 to "under £20,000
    per year" (as uk_5vji8x maps the same band); £20,000 - £29,999, £30000 - £39999, £40000 -
    £49999, £50000 - £59999 and £60000 - £69999 to their own existing bands; £70000 - £79999
    to "£70,000 to £99,999 per year"; £80000+ to "£71,152 or more" (as uk_5vji8x maps "More
    than £80,000"). No canonical value added.
  - willingness_to_take_risks <- risk_preference, "In general, how willing are you to take
    risks?" (SOEP general risk item, 0-10): rendered "<n> on a scale from 0 (not willing to take
    risks) to 10 (very willing to take risks)", the scale's printed end labels in our sentence.
    A general trait, not the outcome: the outcome is a train, and the risky seat is one of five
    attributes; kept as the README lists it among the person's measures.
  Not used: START, DURATION, the task timings (Response*), respondent_state, Speeder Flag.

JEV. scripts/recipe_prep.py cannot read this deposit (xlsx with the labels in a separate
dictionary sheet). Its four questions are answered from the files: the assignment is
treatment_choice and block_choice, with each row's version file and DESIGN_ROW; the persona is
the four covariates above; the non-answers are none (no "prefer not" codes exist; "Under 18"
and "Other" have no respondents); the condition carries no directives.

ANSWER KEY. None exists: the paper is in preparation and the deposit holds no model output or
choice shares. tests/test_gen_leeds_1421.py re-derives every row's table and answer from the
version files and the covariates without the generator, and fits a conditional logit on the
built rows as a sanity check only (cost and travel time lower the chance a train is chosen),
not as a reference.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "leeds_1421"
RAW = REPO / "data" / "raw" / STUDY_ID
README = RAW / "README_Barnes_2025.txt"
COVARIATES = RAW / "valence_frame_survey_covariates.xlsx"
VERSION_FILE = {v: RAW / f"valence_frame_survey_v{v}.xlsx" for v in range(1, 9)}
DICTIONARIES = RAW / "dictionaries.txt"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

VERSIONS = tuple(range(1, 9))
TASKS = tuple(range(1, 17))
N_PEOPLE = 410
DROPPED_RIDS = {257: 2, 245: 1, 167: 3, 215: 1}  # rows in the version files, not in the sample
# README: V1 = loss risky-choice, negative attribute, loss goal framing ... V8 = gain, positive, gain.
FRAMES: dict[int, tuple[str, str, str]] = {
    1: ("loss", "negative", "loss"),
    2: ("loss", "negative", "gain"),
    3: ("loss", "positive", "loss"),
    4: ("loss", "positive", "gain"),
    5: ("gain", "negative", "loss"),
    6: ("gain", "negative", "gain"),
    7: ("gain", "positive", "loss"),
    8: ("gain", "positive", "gain"),
}
NOT_SHOWN = "not shown (equal emissions)"
TRAINS = ("Train 1", "Train 2")
SIDES = ("a1", "a2")
DICT_NAME = {
    "x1": "Travel Cost",
    "x2": "Travel Time",
    "x3": "Seat Availability",
    "x4": "Seat Availability2",
    "x5": "Service Quality On These Routes",
    "x6": "CO2 Emissions",
    "x7": "CO2 Trees",
}
# The service attribute's name differs by version, as each file's dictionary prints it.
SERVICE_NAME = {1: "Service Quality On These Routes", 2: "Service Quality On These Routes"}
SERVICE_NAME |= dict.fromkeys((3, 4, 5, 6, 7), "Service Quality On This Route")
SERVICE_NAME[8] = "Service Quality"
BLANK = 6
PICTURE = "(here the screen showed a tree icon diagram, which is not in the deposit)"
QUESTION = "Which would you choose?"
OUTCOME = f'{QUESTION} 1 means "Train 1"; 2 means "Train 2".'

# The design's quantities, code -> number, identical in every frame (asserted from labels).
COST = {1: 30, 2: 35, 3: 40, 4: 45, 5: 50}
TIME = {1: "2 hours", 2: "2 hours 10 mins", 3: "2 hours 20 mins", 4: "2 hours 30 mins"}
TIME[5] = "2 hours 40 mins"
TAKEN = {1: 160, 2: 130, 3: 100, 4: 70, 5: 40}  # x3: seats taken of 200
NO_SEAT = {1: 80, 2: 65, 3: 50, 4: 35, 5: 20}  # x4: % chance of NOT getting a seat
DISSATISFIED = {1: 80, 2: 65, 3: 50, 4: 35, 5: 20}  # x5
# x6 code -> (kg more emitted by THIS side's train), 0 = equal.
CO2_MORE = {1: 6, 2: 3, 3: 0, 4: -3, 5: -6}
TREES = {
    0: None,
    3: ("3kg1.5.png", "worth 1.5 trees a month"),
    6: ("6kg3.png", "worth 3 trees a month"),
}

AGE = {2: "18-24", 3: "25-34", 4: "35-44", 5: "45-54", 6: "55-64", 7: "65+"}
GENDER = {1: "Male", 2: "Female"}
INCOME = {
    1: "£0",
    2: "£1 - £9999",
    3: "£10000 - £19999",
    4: "£20,000 - £29,999",
    5: "£30000 - £39999",
    6: "£40000 - £49999",
    7: "£50000 - £59999",
    8: "£60000 - £69999",
    9: "£70000 - £79999",
    10: "£80000+",
}
PERSONA_FIELDS = ("age_band", "gender", "income_personal", "willingness_to_take_risks")
# persona field -> the coded file's column (tests/test_income_fields.py reads the column name).
COLUMN = {"income_personal": "personal_income"}

TITLE = (
    "Valence framing on the train: UK adults choose between two Leeds-London trains (fares £30 "
    "to £50, 2 hours to 2 hours 40 mins) whose seat availability, service quality and CO2 "
    "difference are described as gains or losses, four of eight randomised framing versions "
    "per person, 16 choices each (SurveyEngine, November 2024)"
)
LICENCE = (
    "CC BY 4.0 (Research Data Leeds record 1421, doi:10.5518/1709; README: 'licensed under a "
    "Creative Commons Attribution 4.0 International Licence'). Cite as: Olivia Barnes (2025): "
    "Valence Framing in Multi-attribute Decision-making. [Dataset]."
)


# --- the instrument ------------------------------------------------------------------------
def clean(label: str) -> str:
    """HTML out, whitespace collapsed: typography only."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", label)).strip()


@cache
def dictionary(source: Path) -> dict[str, tuple[str, dict[int, str | None]]]:
    """variable -> (description, {code: raw label}) from a `dictionary` sheet."""
    import openpyxl

    ws = openpyxl.load_workbook(source, read_only=True)["dictionary"]
    out: dict[str, tuple[str, dict[int, str | None]]] = {}
    cur: str | None = None
    for row in ws.iter_rows(min_row=4, values_only=True):
        name, second, third = (list(row) + [None] * 4)[1:4]
        if name is not None:  # a variable: (name, description)
            cur = str(name)
            assert cur not in out, cur
            out[cur] = (str(second), {})
        elif second is not None:  # a value label: (code, label)
            code, lab = second, third
            assert cur is not None
            out[cur][1][int(code)] = None if lab is None else str(lab)
    return out


def label(v: int, side: str, x: str, code: int) -> str:
    lab = dictionary(VERSION_FILE[v])[f"{side}_{x}"][1][code]
    assert lab is not None, (v, side, x, code)
    return clean(lab)


def check_instrument() -> None:
    readme = README.read_text()
    for v, (r, a, g) in FRAMES.items():
        risky = {"loss": "loss risky-choice", "gain": "gain risky-choice"}[r]
        line = f"V{v} = {risky}, {a} attribute, {g} goal framing"
        assert line in readme, line
    assert "Final sample: 410 participants" in readme
    for v in VERSIONS:
        d = dictionary(VERSION_FILE[v])
        assert d["pref1"] == (QUESTION, {1: "opt1", 2: "opt2"}), v
        r, a, g = FRAMES[v]
        for side in SIDES:
            for x, name in DICT_NAME.items():
                want_name = SERVICE_NAME[v] if x == "x5" else name
                assert d[f"{side}_{x}"][0] == want_name, (v, side, x)
            for c in range(1, 6):
                assert label(v, side, "x1", c) == f"£{COST[c]}"
                # V8's dictionary spells "minutes" where the others print "mins".
                assert label(v, side, "x2", c) in (TIME[c], TIME[c].replace("mins", "minutes"))
                seat = label(v, side, "x3", c)
                risky = label(v, side, "x4", c)
                serv = label(v, side, "x5", c)
                if r == "loss":
                    assert re.fullmatch(
                        rf"{TAKEN[c]} (seats )?of the 200 seats will be taken", seat
                    )
                    assert risky == f"{NO_SEAT[c]}% chance of not getting a seat"
                else:
                    assert re.fullmatch(
                        rf"{200 - TAKEN[c]} (seats )?of the 200 seats will be free", seat
                    )
                    assert risky == f"{100 - NO_SEAT[c]}% chance of getting a seat"
                if a == "negative":
                    assert serv == f"{DISSATISFIED[c]}% of customers are dissatisfied"
                else:
                    assert serv == f"{100 - DISSATISFIED[c]}% of customers are satisfied"
                # x6: this side's train emits CO2_MORE[c] kg more than the other.
                msg = label(v, side, "x6", c)
                me, other = TRAINS if side == "a1" else TRAINS[::-1]
                kg = CO2_MORE[c]
                if kg == 0:
                    assert msg == "Equal CO2 emissions for both trains"
                elif g == "loss":  # the dirtier train misses out on saving
                    dirty, clean_ = (me, other) if kg > 0 else (other, me)
                    want = f"By choosing {dirty}, you will miss out on saving {abs(kg)}kg of CO2 emissions compared to {clean_}"
                    assert msg == want, (v, side, c, msg)
                else:  # the cleaner train saves
                    dirty, clean_ = (me, other) if kg > 0 else (other, me)
                    want = f"By choosing {clean_}, you will save {abs(kg)}kg of CO2 emissions compared to {dirty}"
                    assert msg == want, (v, side, c, msg)
            for x in ("x3", "x4", "x6"):
                assert d[f"{side}_{x}"][1][BLANK] is None, (v, side, x)
            trees = d[f"{side}_x7"][1]
            assert trees[1] is None
            for code, kg in ((2, 3), (3, 6)):
                raw = trees[code]
                assert raw is not None
                pic, cap = TREES[kg]  # type: ignore[misc]
                assert f'src="{pic}"' in raw and clean(raw) == cap, (v, side, code)


def dictionaries_text() -> str:
    """The nine dictionary sheets and the README as plain text, for the reviewers."""
    parts = [f"README ({README.name})\n\n{README.read_text()}"]
    for path in [*VERSION_FILE.values(), COVARIATES]:
        lines = [f"DATA DICTIONARY: {path.name}"]
        for var, (desc, codes) in dictionary(path).items():
            if desc.startswith("derived_value:"):
                desc = (
                    "(a value the survey derived: "
                    + desc.split(":", 1)[1].splitlines()[0][:60]
                    + " ...)"
                )
            lines.append(f"{var}: {desc}")
            lines += [f"    {c} = {lab}" for c, lab in codes.items()]
        parts.append("\n".join(lines))
    return "\n\n\n".join(parts) + "\n"


# --- the deposit ---------------------------------------------------------------------------
X = [f"{s}_x{i}" for s in SIDES for i in range(1, 8)]


@cache
def tasks() -> pd.DataFrame:
    frames = []
    for v in VERSIONS:
        d = pd.read_excel(VERSION_FILE[v], sheet_name="data")
        d["version"] = v
        frames.append(d)
    return pd.concat(frames, ignore_index=True)


@cache
def covariates() -> pd.DataFrame:
    return pd.read_excel(COVARIATES, sheet_name="covariates_data")


@cache
def design() -> dict[int, dict[str, int]]:
    """DESIGN_ROW -> codes, the same in every version (asserted)."""
    t = tasks()
    out: dict[int, dict[str, int]] = {}
    for v in VERSIONS:
        d = t[t["version"] == v].drop_duplicates("DESIGN_ROW").set_index("DESIGN_ROW")[X]
        assert sorted(d.index) == list(range(1, 61)), v
        assert (t[t["version"] == v].groupby("DESIGN_ROW")[X].nunique() == 1).all().all(), v
        for row, codes in d.iterrows():
            c = {k: int(val) for k, val in codes.items()}
            assert out.setdefault(int(row), c) == c, (v, row)
    return out


def version_order(c: pd.Series) -> list[int]:
    order = [
        int(c[k]) for k in ("first_element", "second_element", "third_element", "fourth_element")
    ]
    assert ",".join(map(str, order)) == c["treatment_choice"]
    return order


def offsets(c: pd.Series) -> list[int]:
    out = [int(c[f"design_{k}_offset"]) for k in range(1, 5)]
    letters = c["block_choice"].split(",")
    assert [4 * (ord(b) - ord("a")) for b in letters] == out and len(set(letters)) == 4
    return out


def check_deposit() -> None:
    cov, t = covariates(), tasks()
    assert len(cov) == N_PEOPLE and cov["RID"].is_unique
    assert set(cov["Age"]) <= set(AGE) and set(cov["Gender"]) <= set(GENDER)
    assert cov["Gender_other"].isna().all()
    assert set(cov["Income"]) <= set(INCOME) and set(cov["risk_preference"]) <= set(range(1, 12))
    extra = t[~t["RID"].isin(cov["RID"])]
    assert extra.groupby("RID").size().to_dict() == DROPPED_RIDS
    mine = t[t["RID"].isin(cov["RID"])]
    assert (mine.groupby("RID").size() == 16).all() and mine["RID"].nunique() == N_PEOPLE
    assert set(mine["pref1"]) == {1, 2} and mine["pref1"].notna().all()
    cv = cov.set_index("RID")
    for rid, rows in mine.groupby("RID"):
        c = cv.loc[rid]
        order, offs = version_order(c), offsets(c)
        assert sorted(rows["version"]) == sorted(v for v in order for _ in range(4))
        for _, r in rows.iterrows():
            k = order.index(int(r["version"]))
            assert int(r["SCENARIO"]) == 4 * k + int(r["SEQ"]), rid
            assert int(r["DESIGN_ROW"]) == offs[k] + int(r["SEQ"]), rid
        assert sorted(rows["SCENARIO"]) == list(TASKS)
    for row, c in design().items():
        seats = [(c[f"{s}_x3"] != BLANK, c[f"{s}_x4"] != BLANK) for s in SIDES]
        assert sorted(seats) == [(False, True), (True, False)], row  # one certain, one risky
        co2 = [c[f"{s}_x6"] != BLANK for s in SIDES]
        assert sorted(co2) == [False, True], row
        for s in SIDES:
            kg = abs(CO2_MORE[c[f"{s}_x6"]]) if c[f"{s}_x6"] != BLANK else 0
            assert c[f"{s}_x7"] == {0: 1, 3: 2, 6: 3}[kg], row


# --- rendering -----------------------------------------------------------------------------
def attr_name(v: int, x: str) -> str:
    """The dictionary's attribute name; the risky seat level (x4) under the seat name."""
    return dictionary(VERSION_FILE[v])[f"a1_{'x3' if x == 'x4' else x}"][0]


def train_lines(v: int, codes: dict[str, int], side: str) -> list[str]:
    lines = [TRAINS[SIDES.index(side)]]
    for x in ("x1", "x2", "x3", "x4", "x5", "x6"):
        code = codes[f"{side}_{x}"]
        if code == BLANK:
            continue
        lines.append(f"{attr_name(v, x)}: {label(v, side, x, code)}")
        if x == "x6" and codes[f"{side}_x7"] != 1:
            cap = clean(dictionary(VERSION_FILE[v])[f"{side}_x7"][1][codes[f"{side}_x7"]] or "")
            lines.append(f"{PICTURE} {cap}")
    return lines


def render(v: int, row: int) -> str:
    codes = design()[row]
    return "\n\n".join("\n".join(train_lines(v, codes, s)) for s in SIDES)


def co2_side(codes: dict[str, int]) -> str:
    return next(s for s in SIDES if codes[f"{s}_x6"] != BLANK)


def frames_shown(v: int, row: int) -> tuple[str, str, str]:
    """The version's three frames; the goal frame is not shown when emissions are equal."""
    r, a, g = FRAMES[v]
    codes = design()[row]
    shown = CO2_MORE[codes[f"{co2_side(codes)}_x6"]] != 0
    return (r, a, g if shown else NOT_SHOWN)


def factors(row: int, versions: list[int]) -> dict[str, str]:
    (r, a, g), *rest = [frames_shown(v, row) for v in versions]
    assert all(f == (r, a, g) for f in rest), (row, versions)
    c = design()[row]
    out = {
        "risky_frame": r,
        "attribute_frame": a,
        "goal_frame": g,
        "versions": ", ".join(f"V{v}" for v in versions),
    }
    for i, s in enumerate(SIDES, start=1):
        out[f"t{i}_cost"] = f"£{COST[c[f'{s}_x1']]}"
        out[f"t{i}_time"] = TIME[c[f"{s}_x2"]]
        if c[f"{s}_x3"] != BLANK:
            n = TAKEN[c[f"{s}_x3"]]
            out[f"t{i}_seat"] = f"certain: {n} of 200 seats taken ({200 - n} free)"
        else:
            out[f"t{i}_seat"] = f"risky: {100 - NO_SEAT[c[f'{s}_x4']]}% chance of getting a seat"
        d = DISSATISFIED[c[f"{s}_x5"]]
        out[f"t{i}_service"] = f"{100 - d}% satisfied ({d}% dissatisfied)"
    side = co2_side(c)
    kg = CO2_MORE[c[f"{side}_x6"]]
    me, other = TRAINS if side == "a1" else TRAINS[::-1]
    out["co2_difference"] = (
        "equal" if kg == 0 else f"{other if kg > 0 else me} emits {abs(kg)}kg less"
    )
    out["co2_shown_with"] = TRAINS[SIDES.index(side)]
    return out


FACTORS = [
    "risky_frame",
    "attribute_frame",
    "goal_frame",
    "versions",
    *[f"t{i}_{a}" for i in (1, 2) for a in ("cost", "time", "seat", "service")],
    "co2_difference",
    "co2_shown_with",
]


@cache
def arms() -> tuple[list[tuple[int, list[int]]], dict[tuple[int, int], int], list[str]]:
    """(each arm's design row and versions, (version, row) -> condition_num, texts)."""
    members: list[tuple[int, list[int]]] = []
    of: dict[tuple[int, int], int] = {}
    texts: list[str] = []
    for row in range(1, 61):
        seen: dict[str, int] = {}
        for v in VERSIONS:
            text = render(v, row)
            if text not in seen:
                seen[text] = len(texts)
                texts.append(text)
                members.append((row, []))
            members[seen[text]][1].append(v)
            of[(v, row)] = seen[text]
    assert len(set(texts)) == len(texts)  # no two design rows render alike
    return members, of, texts


def arm_list() -> list[dict[str, Any]]:
    members, _, texts = arms()
    return [
        {"raw": n + 1, "condition_num": n, "factors": factors(row, vs), "text": texts[n]}
        for n, (row, vs) in enumerate(members)
    ]


# --- coding --------------------------------------------------------------------------------
def risk_text(code: int) -> str:
    n = code - 1
    return f"{n} on a scale from 0 (not willing to take risks) to 10 (very willing to take risks)"


def prep() -> pd.DataFrame:
    check_instrument()
    check_deposit()
    DICTIONARIES.write_text(dictionaries_text())
    cov, t = covariates(), tasks()
    _, of, _ = arms()
    t = t[t["RID"].isin(cov["RID"])]
    rows = []
    for _, c in cov.sort_values("RID").iterrows():
        rid = int(c["RID"])
        mine = t[t["RID"] == rid].set_index("SCENARIO")
        rec: dict[str, Any] = {"id": f"leeds1421_{rid}"}
        for k in TASKS:
            r = mine.loc[k]
            rec[f"cs_{k}"] = of[(int(r["version"]), int(r["DESIGN_ROW"]))] + 1
            rec[f"answer_{k}"] = int(r["pref1"])
        rec["age_band"] = AGE[int(c["Age"])]
        rec["gender"] = GENDER[int(c["Gender"])]
        rec["personal_income"] = INCOME[int(c["Income"])]
        rec["willingness_to_take_risks"] = risk_text(int(c["risk_preference"]))
        rows.append(rec)
    out = pd.DataFrame(rows)
    assert out["id"].is_unique and len(out) == N_PEOPLE
    return out


# --- the recipe ----------------------------------------------------------------------------
NOTES = """\
Research Data Leeds 1421 (doi:10.5518/1709), "Valence Framing in Multi-attribute
Decision-making", Barnes, Hess & Hancock, Institute for Transport Studies, University of Leeds;
ERC grant 101020940-SYNERGY; SurveyEngine. Paper in preparation.

GENERATED by scripts/gen_leeds_1421.py; every judgement is in its docstring. Instrument: the
eight version files' SurveyEngine data dictionaries, transcribed with the README to
data/raw/leeds_1421/dictionaries.txt.

410 UK adults (age and gender quotas on the 2021 Census, November 2024) choose between two
trains 16 times. Three frames, 2x2x2 = 8 versions: seat availability (one train certain, the
other risky) as seats taken / chance of not getting a seat (loss) or seats free / chance of
getting a seat (gain); service quality as % dissatisfied (negative) or % satisfied (positive);
the CO2 difference as missing out on saving (loss) or saving (gain) kg of CO2. One 60-task
design in 15 blocks of 4 serves every version; each person met four random versions, one
random block in each (within-subject). Arms are keyed by design row and the frames the text
shows (the goal frame is invisible when emissions are equal): N_ARMS arms. Outcome k is the
person's k-th task in screen order.

WORDING. Each row: "Train 1" and its attributes as "<attribute>: <level>", then "Train 2",
word-for-word from that version's dictionary with the HTML (bold) removed. OURS: the layout,
the colons, the column names "Train 1"/"Train 2" (the dictionary's opt1/opt2; the instrument's
CO2 messages name the trains so), the row name "Seat Availability" for the risky seat level
(dictionary: "Seat Availability2"), and the clause "(here the screen showed a tree icon
diagram, which is not in the deposit)" before the picture's caption ("worth 3 trees a month").
NOT IN THE DEPOSIT and not rendered: the introduction (the README summarises it: one-way,
advance, leisure, Leeds-London), screenshots and the tree pictures.

OUTCOME. "Which would you choose?" word-for-word, then OURS '1 means "Train 1"; 2 means
"Train 2".' Nominal 1-2.

PERSONA (covariates file): age band, gender, personal income (crosswalk scheme uk_leeds_1421),
willingness to take risks (SOEP item, 0-10). Not used: timings, speeder flag (6 people, kept).

No answer key exists (no paper, no model output in the deposit). Every row's table and answer
are re-derived from the deposit in tests/test_gen_leeds_1421.py."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == N_PEOPLE
    texts = arms()[2]
    used = {int(v) for k in TASKS for v in coded[f"cs_{k}"]}
    assert used <= {n + 1 for n in range(len(texts))}
    return {
        "study_id": STUDY_ID,
        "source": "leeds",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES.replace("N_ARMS", str(len(texts))),
        "condition": {
            "source_var": "cs_1",
            "factors": FACTORS,
            "considered_and_rejected": {
                "treatment_choice block_choice": "the version order and the blocks, held per task "
                "as cs_1..cs_16 (the arm number + 1)",
                "DESIGN_ROW SCENARIO SEQ": "the design row and the task's place, read into cs_k",
                "risk_preference": "a persona trait (willingness_to_take_risks)",
                "Response1_1-Response4_4 DURATION START": "timings",
                "Speeder Flag": "kept in the sample, as the deposit keeps it",
            },
            "arms": arm_list(),
        },
        "outcomes": [
            {
                "var": f"answer_{k}",
                "task_num": k - 1,
                "question": OUTCOME,
                "scale": {"min": 1, "max": 2, "nominal": True},
                "condition_var": f"cs_{k}",
            }
            for k in TASKS
        ],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {f: COLUMN.get(f, f) for f in PERSONA_FIELDS},
    }


def dump() -> str:
    return yaml.dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)} and {DICTIONARIES.relative_to(REPO)}")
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
