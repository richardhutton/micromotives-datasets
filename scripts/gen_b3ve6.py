#!/usr/bin/env python3
"""Write recipes/b3ve6.yaml (TESS 116 Simonovits, an abortion-scenario conjoint) from the deposit.

Each respondent rated five profiles of a pregnant woman, one per page, each a table of seven
attributes drawn independently (the name without repeats). One arm is one profile as
actually drawn (DOV_ATTRIBUTE_*k for loop k), so the recipe lists only what someone saw.
Every cell's words are the deposit's own value labels; the row labels and the screen
sentences are the fielded questionnaire's (AmeriSpeak_TESS_116_Simonovits_vFINALprog.txt).

    uv run python scripts/gen_b3ve6.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_b3ve6.py --write   # rewrite the recipe

tests/test_gen_b3ve6.py holds the recipe byte-identical to this file's output.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "b3ve6.yaml"
DEPOSIT = REPO / "data" / "raw" / "b3ve6" / "TESS 116 Simonovits"
DATA = DEPOSIT / "9089.116_TESS Simonovits.dta"

# Q1's table (prog questionnaire, the Q1 block): the name alone in the top row, then the
# six attribute rows in the order the questionnaire lists them. That order was randomised
# once per respondent and NOT recorded (no order variable in the deposit; checked), so it
# is rendered in questionnaire order with no position words (ledger 155).
NAME = "NAME"
ROWS: list[tuple[str, str, str]] = [
    ("MARITAL", "Marital status", "marital"),
    ("INCOME", "Annual family income", "income"),
    ("WEEKS", "Weeks into pregnancy (full term = 40 weeks)", "weeks"),
    ("CHILDREN", "Number of children woman currently has", "children"),
    ("AGE", "Woman's age", "age"),
    ("REASON", "Reason for abortion", "reason"),
]
STEMS = [NAME] + [s for s, _, _ in ROWS]

INTRO = (
    "Please tell us whether or not you think it should be possible for the pregnant woman "
    "described in each of the following circumstances to obtain a legal abortion."
)


def loop_vars(k: int) -> list[str]:
    return [f"DOV_ATTRIBUTE_{s}{k}" for s in STEMS]


def labels_of(ds: spss.Dataset) -> dict[str, dict[int, str]]:
    return {
        s: {int(c): t for c, t in ds.value_labels[f"DOV_ATTRIBUTE_{s}1"].items()} for s in STEMS
    }


def profile_text(shown: tuple[str, ...]) -> str:
    lines = [shown[0]]
    for i, (_, row, _) in enumerate(ROWS, start=1):
        lines.append(f"{row} | {shown[i]}")
    return INTRO + "\n\n" + "\n".join(lines)


def build_arms() -> list[dict[str, Any]]:
    """One arm per profile as DISPLAYED. Several codes can show the same words (children
    codes 1-4 all read "0"), so an arm keys on the displayed values and lists every code
    that shows each one; QC would rightly fail two condition numbers with one text."""
    ds = spss.read(DATA)
    lab = labels_of(ds)
    codes_for: dict[str, dict[str, list[int]]] = {}
    for stem in STEMS:
        by_text: dict[str, list[int]] = {}
        for c, t in sorted(lab[stem].items()):
            by_text.setdefault(t, []).append(c)
        codes_for[stem] = by_text
    arms: list[dict[str, Any]] = []
    seen: set[tuple[str, ...]] = set()
    for k in range(1, 6):
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in loop_vars(k)]
            if any(v != v for v in vals):
                continue
            answer = row[f"Q1R{k}"]
            if not (answer == answer and answer in (1, 2)):
                continue  # no row: declaring the arm would leave it unexercised
            shown = tuple(lab[stem][int(v)] for stem, v in zip(STEMS, vals, strict=True))
            if shown in seen:
                continue
            seen.add(shown)
            raw: dict[str, Any] = {}
            for stem, var, text in zip(STEMS, loop_vars(1), shown, strict=True):
                codes = codes_for[stem][text]
                raw[var] = codes if len(codes) > 1 else codes[0]
            factors = {"name": shown[0]}
            for i, (_, _, short) in enumerate(ROWS, start=1):
                factors[short] = shown[i]
            arms.append(
                {
                    "raw_values": raw,
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": profile_text(shown),
                }
            )
    return arms


def build_outcomes() -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    names = labels_of(ds)[NAME]
    out: list[dict[str, Any]] = []
    for k in range(1, 6):
        fill = (
            "["
            + "; ".join(f"IF DOV_ATTRIBUTE_NAME{k}={c}, SHOW {n}" for c, n in sorted(names.items()))
            + "]"
        )
        out.append(
            {
                "var": f"Q1R{k}",
                "task_num": k - 1,
                "question": (
                    f"Do you think it should be possible for {fill} to obtain a legal abortion "
                    "in these circumstances?\n(1) Yes, should be possible; (2) No, should not "
                    "be possible"
                ),
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
                "condition_vars": loop_vars(k),
            }
        )
    return out


NOTES = """\
TESS 116 (Mate Simonovits), NORC AmeriSpeak project 9089.116, "Reproductive health 2023". The
.dta has 1,713 rows, CaseId unique. Deposit OSF b3ve6, simonovitsM17.zip: the .dta, codebook,
methods report, the programmed questionnaire AmeriSpeak_TESS_116_Simonovits_vFINALprog.docx
(Q below, from textutil) and a simple version; "M17.R1-Simonovits description" and
SimonovitsM17.pdf are the proposal; "M17.R1-Simonovits attributes.xlsx" the attribute lists.
This recipe is WRITTEN BY scripts/gen_b3ve6.py (do not edit by hand; tests/test_gen_b3ve6.py
holds it byte-identical to the generator).

DESIGN

DISPLAY1 then a loop of five profiles, one per page (Q, "LOOP Q1 5 TIMES"). Each profile is a
pregnant woman described by a name (62, "DO NOT REPEAT ATTRIBUTE NAMES THROUGHOUT 5 LOOPS")
and six attributes sampled independently with replacement: marital status (2), annual family
income (100 values, $6,000 to $325,000), weeks into pregnancy (4-36), number of children
(0-4; codes 1-4 all read "0", 5-6 "1", 7-8 "2", so 0 has probability 40% as Q says), age
(14-50) and reason (did not use birth control / used birth control, but it failed / no
specific reason provided). Recorded per loop k in DOV_ATTRIBUTE_<attr>k.

One arm per profile actually shown and answered, keyed on condition_vars of its loop (the
seven DOV_ATTRIBUTE_*k), first-encounter order loop-major, respondents in file order. An arm
is a DISPLAYED profile: where several codes show the same words (children 1-4 "0", 5-6 "1",
7-8 "2") its raw_values lists them all, so one text is one condition. Factors: name and the
six attributes, by their displayed text.

THE DRAWS WERE NOT INDEPENDENT, whatever Q asks for. Name, income, weeks and age share their
code far more often than chance: in loop 1, name = income for 1,068 of 1,713 respondents and
all four codes are equal for 559 (by chance name = income would hold for about 17, and all
four for about 1 in 122,000 respondents); the overlap falls with
each loop (187, 67, 20, 4 respondents in loops 2-5). So "Teresa Jaurez" (name 24) is very often
also the 24th income, the 24th week value and the 24th age. The build renders what each
respondent was actually shown, which is what the data record; an analysis that treats the
attributes as independently randomised (an AMCE) would be confounded across these four.


CONDITION TEXT

DISPLAY1 word-for-word, then the profile table as Q lays it out: the name alone in the top
row ("KEEP NAME ALWAYS FIRST IN TABLE"), then "<row label> | <value>" for the six attributes.
Row labels are Q's; values the .dta's value labels. The " | " layout is ours.
ROW ORDER: Q says the six rows were randomised once per respondent and kept for all five
loops. No variable records that order (the deposit and codebook checked), so the rows are in
Q's listed order with no position words; ledger 155's ruling for unrecorded orders, still
pending rich.
NOT NARRATED: the earlier profiles, as in c38xe and rj3aw (independent draws, every question
names its own woman).


OUTCOMES (5 tasks)

Q1R1-Q1R5: "Do you think it should be possible for <name> to obtain a legal abortion in
these circumstances?" (name filled per respondent and loop, respondent_vars), Yes, should be
possible / No, should not be possible, our "(1) ... (2)" numbering; nominal. 77/98/99 dropped.
NOT BUILT: Q2, the latest week the respondent would allow an abortion in their state (0-40).
It is asked once, after all five profiles, so no one profile is its condition, and five
drawn profiles cannot be narrated as one fixed preceding text without making every
respondent's Q2 its own arm; and it is not a reaction to a manipulation. Recorded here so the
choice can be revisited.


PERSONA

NORC AmeriSpeak, as qkhdg: AGE, GENDER, EDUC5, RACETHNICITY, INCOME, MARITAL, EMPLOY, REGION4,
HHSIZE, HOME_TYPE, HOUSING, METRO, INTERNET, PHONESERVICE, PartyID7, IDEO, RELIG, ATTEND. RELIG
code 1's label is truncated in the file; restored from Q's P_RELIG list. Missing codes
declared where they occur.


CHECKED (25 Nov 2026, independent Sonnet checker): all 8,560 rows recomputed from the .dta
(profile, name in the question, response): 0 mismatches; no order variable anywhere in the .dta;
the coinciding-code counts reproduced exactly on raw codes, so a fielding fault, not a labelling
one; one text per condition and one condition per text.


QC

Rule 5 (minimal pairs) WARNS "nested, not crossed" on every factor, as for every sparse
conjoint (EFXNLX, c38xe). Expected and reported, not suppressed.


UK CHECK

Not applicable as a fit test: an Eval study. US state abortion law context.


ANSWER KEY

{answer_key}

Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 133 respondents coded 6, 50 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6".
"""

ANSWER_KEY = """\
SocSci210 (crosscheck, 25 Nov 2026): the same 8,560 rows, but their 5 "conditions" are the five
LOOPS (1,710 / 1,712 / 1,712 / 1,713 / 1,713 rows, exactly our rows per task) under one pooled
task, so the profile a row's answer is about, the whole manipulation, is not in its condition.
The run FAILS on that structure only."""

PERSONA_MAP = {
    "age": "AGE",
    "gender": "GENDER",
    "education": "EDUC5",
    "ethnicity": "RACETHNICITY",
    "income": "INCOME",
    "marital_status": "MARITAL",
    "employment": "EMPLOY",
    "region": "REGION4",
    "household_size": "HHSIZE",
    "housing_type": "HOME_TYPE",
    "housing_ownership": "HOUSING",
    "urban_rural": "METRO",
    "internet_access": "INTERNET",
    "phone_service": "PHONESERVICE",
    "party_id": "PartyID7",
    "ideology": "IDEO",
    "religion": "RELIG",
    "religious_attendance": "ATTEND",
}

# Q's P_RELIG list, code 1, word-for-word (the file's label stops at 80 characters).
RELIG_1 = (
    "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, Pentecostal, "
    "Episcopalian, Reformed, Church of Christ, Jehovah’s Witness, etc.)"
)


def build() -> dict[str, Any]:
    ds = spss.read(DATA)
    missing: dict[str, list[int]] = {}
    for var in PERSONA_MAP.values():
        labels = ds.value_labels.get(var) or {}
        codes = [
            int(c)
            for c, t in labels.items()
            if (int(c) < 0 or int(c) in (77, 98, 99) or t == "Unknown") and (ds.df[var] == c).any()
        ]
        if codes:
            missing[var] = sorted(codes)
    return {
        "study_id": "b3ve6",
        "source": "tess",
        "title": "Public attitudes to abortion: a conjoint of pregnancy scenarios (Simonovits, TESS 116)",
        "data_file": str(DATA.relative_to(REPO / "data" / "raw" / "b3ve6")),
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES.format(answer_key=ANSWER_KEY),
        "condition": {
            "source_vars": loop_vars(1),
            "factors": ["name", *[s for _, _, s in ROWS]],
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "respondent_vars": [f"DOV_ATTRIBUTE_NAME{k}" for k in range(1, 6)],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [77, 98, 99],
        "persona_label_rewrite": {"RELIG": {1: RELIG_1}, "HHSIZE": {6: "6 or more"}},
        "persona_missing": missing,
        "persona_map": PERSONA_MAP,
    }


def render() -> str:
    def _str(dumper: yaml.SafeDumper, data: str) -> yaml.Node:
        style = "|" if "\n" in data else None
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)

    class D(yaml.SafeDumper):
        pass

    D.add_representer(str, _str)
    return yaml.dump(build(), Dumper=D, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    text = render()
    if args.write:
        RECIPE.write_text(text)
        print(f"wrote {RECIPE.relative_to(REPO)}")
        return 0
    if not RECIPE.exists() or RECIPE.read_text() != text:
        print("recipes/b3ve6.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/b3ve6.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
