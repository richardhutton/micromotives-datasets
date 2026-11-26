#!/usr/bin/env python3
"""Write recipes/kv3sd_{tax,employ,estate}.yaml (TESS 129 Taylor Poppe) from the deposit.

Every respondent read three vignettes (tax, employment, estate) in a randomised order that was
RECORDED (ORDERA/ORDERB/ORDERC: the vignette in positions 1-3), and answered the same three
questions after each. Each vignette drew its own fault x direction x amount (2 x 2 x 16).
CONVENTIONS, "Repeated measures within one block": each row's condition is everything shown up
to and including its own vignette, in that person's order; earlier vignettes are narrated with
the questions as asked, never as answered; later vignettes are never named.

One recipe per vignette. An arm is (the row's own position, its own draws, and the draws and
order of the vignettes before it). Variables that cannot change the text (the draws of later
vignettes, and the order of the two later vignettes) are declared as LISTS of every code, so
that one text never sits under two condition numbers. Arms are declared only for keys actually
drawn and answered.

    uv run python scripts/gen_kv3sd.py           # compare with the recipes, exit 1 on a diff
    uv run python scripts/gen_kv3sd.py --write   # rewrite the recipes

No test holds the recipes to this file yet (makers may not add tests); the check mode does.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "data" / "raw" / "kv3sd" / "unzipped" / "9089.129 TESS Poppe.dta"

# ORDERA/B/C code -> vignette.
DOMAINS = {1: "tax", 2: "employ", 3: "estate"}
PREFIX = {"tax": "TAX", "employ": "EMPLOY", "estate": "ESTATE"}
ORDER_VARS = ["ORDERA", "ORDERB", "ORDERC"]
MISSING = (77, 98, 99)

AMOUNTS = {
    1: "$500",
    2: "$1,000",
    3: "$2,000",
    4: "$3,000",
    5: "$4,000",
    6: "$5,000",
    7: "$6,000",
    8: "$7,000",
    9: "$8,000",
    10: "$9,000",
    11: "$10,000",
    12: "$15,000",
    13: "$20,000",
    14: "$30,000",
    15: "$40,000",
    16: "$50,000",
}
FAULT = {1: "Due to your previous error,", 2: "Due to their previous error,"}
FAULT_LEVEL = {1: "your_error", 2: "their_error"}
DIRECTION_LEVEL = {1: "you_owe", 2: "you_are_owed"}
# Q 631-632, 680-681, 729-730: (direction 1 lead, direction 2 close).
DIRECTION = {
    "tax": (
        "the tax authorities believe you owe them",
        " by the tax authorities. They disagree.",
    ),
    "employ": ("your employer believes you owe them", " by your employer. They disagree."),
    "estate": (
        "a relative handling the estate of someone who has died believes you owe the estate",
        " by the estate of someone who has died. The relative who is handling the estate"
        " disagrees.",
    ),
}

# INTRO1, Q 489-494, word-for-word; bullets as "- ".
INTRO = (
    "Problems often arise in everyday life. We are interested in understanding how people "
    "understand and respond to problems when they occur. We will describe three situations. "
    "For each situation, we will ask about how you might feel or respond if the situation "
    "happened to you. These situations involve problems caused by administrative errors. These "
    "could be things like you or someone else:\n"
    "- entering information incorrectly on a timesheet,\n"
    "- miscalculating taxes or pay, or\n"
    "- making mistakes when dividing the estate of someone who has died.\n"
    "You may feel that you would be unlikely to be in these situations, but please do your best "
    "to answer."
)

# The three questions as asked (Q 637/646/660 and their twins), without the answer lists.
Q1 = "Would you describe this as a legal problem?"
Q2 = (
    "If you faced this problem, which of the following best describes what you would do? I would..."
)
Q3 = (
    "To what extent do you agree or disagree with the following statement about the problem: "
    "If I faced a problem like this, I am confident I could achieve a fair outcome."
)


def draw_vars(d: str) -> list[str]:
    p = PREFIX[d]
    return [f"DOV_EXP_{p}_FAULT", f"DOV_EXP_{p}RELIEF", f"DOV_EXP_AMOUNT_{p}RELIEF"]


ALL_DRAW_VARS = [v for d in DOMAINS.values() for v in draw_vars(d)]
SOURCE_VARS = ORDER_VARS + ALL_DRAW_VARS
ALL_CODES = {"FAULT": [1, 2], "RELIEF": [1, 2], "AMOUNT": list(range(1, 17))}


def codes_of(var: str) -> list[int]:
    if "AMOUNT" in var:
        return ALL_CODES["AMOUNT"]
    return ALL_CODES["FAULT"] if var.endswith("FAULT") else ALL_CODES["RELIEF"]


def vignette(d: str, f: int, r: int, a: int) -> str:
    lead, close = DIRECTION[d]
    if r == 1:
        return f"{FAULT[f]} {lead} {AMOUNTS[a]}. You disagree."
    return f"{FAULT[f]} you believe that you are owed {AMOUNTS[a]}{close}"


def asked() -> str:
    return f'"{Q1}" "{Q2}" "{Q3}"'


def describe(d: str, f: int, r: int, a: int) -> str:
    return f"{d}/{FAULT_LEVEL[f]}/{DIRECTION_LEVEL[r]}/{AMOUNTS[a]}"


def arm_text(seq: list[tuple[str, int, int, int]]) -> str:
    """seq: the vignettes shown up to and including the row's own, in order."""
    parts = []
    for i, v in enumerate(seq[:-1]):
        lead = "You read" if i == 0 else "You then read"
        parts.append(f'{lead} "{vignette(*v)}" and were asked: {asked()}')
    own = vignette(*seq[-1])
    parts.append(f"You then read: {own}" if len(seq) > 1 else own)
    return "\n\n".join(parts)


def build_arms(own: str) -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    df = ds.df
    labels = ds.value_labels
    for d in DOMAINS.values():
        got = {int(k): v for k, v in labels[draw_vars(d)[2]].items()}
        if got != AMOUNTS:
            raise ValueError(f"{d}: amount labels differ from Q's list: {got}")
    outs = [f"{PREFIX[own]}{k}" for k in (1, 2, 3)]
    seen: dict[tuple, dict[str, Any]] = {}
    for _, row in df.iterrows():
        if not any(int(row[o]) not in MISSING for o in outs):
            continue  # no answer to this vignette: no row, so no arm
        order = [DOMAINS[int(row[v])] for v in ORDER_VARS]
        if sorted(order) != sorted(DOMAINS.values()):
            raise ValueError(f"order is not a permutation: {order}")
        pos = order.index(own)
        shown = order[: pos + 1]
        seq = [(d, *(int(row[v]) for v in draw_vars(d))) for d in shown]
        raw: dict[str, Any] = {}
        for i, v in enumerate(ORDER_VARS):
            if i <= pos:
                raw[v] = int(row[v])
            else:  # a later position: which later vignette sat there changes nothing
                later = [k for k, d in DOMAINS.items() if d not in shown]
                raw[v] = later if len(later) > 1 else later[0]
        for d in DOMAINS.values():
            for v in draw_vars(d):
                raw[v] = int(row[v]) if d in shown else codes_of(v)
        key = tuple((k, tuple(v) if isinstance(v, list) else v) for k, v in raw.items())
        text = arm_text(seq)
        if key in seen:
            if seen[key]["text"] != text:
                raise ValueError(f"one key, two texts: {key}")
            continue
        o = seq[-1]
        factors = {
            "position": str(pos + 1),
            "fault": FAULT_LEVEL[o[1]],
            "direction": DIRECTION_LEVEL[o[2]],
            "amount": "usd_" + AMOUNTS[o[3]].strip("$").replace(",", ""),
            "earlier_1": describe(*seq[0]) if pos >= 1 else "none",
            "earlier_2": describe(*seq[1]) if pos >= 2 else "none",
        }
        seen[key] = {"raw_values": raw, "factors": factors, "text": text}
    arms = sorted(seen.values(), key=lambda a: (a["factors"]["position"], a["text"]))
    # Two keys rendering one text would be one condition under two numbers.
    texts = [a["text"] for a in arms]
    if len(set(texts)) != len(texts):
        raise ValueError(f"{own}: two arms render the same text")
    return [
        {
            "raw_values": a["raw_values"],
            "condition_num": i,
            "factors": a["factors"],
            "text": a["text"],
        }
        for i, a in enumerate(arms)
    ]


def build_outcomes(own: str) -> list[dict[str, Any]]:
    p = PREFIX[own]
    return [
        {
            "var": f"{p}1",
            "task_num": 0,
            "question": f"{Q1}\n(1) Yes; (2) No",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        },
        {
            "var": f"{p}2",
            "task_num": 1,
            "question": (
                f"{Q2}\n(1) Do nothing; (2) Resolve it on my own; (3) Get help from family or "
                "friends; (4) Get help from a lawyer; (5) Get help from another kind of advisor; "
                "(6) Get help from somewhere else"
            ),
            "scale": {"min": 1, "max": 6, "nominal": True},
            "response_recode": {i: i for i in range(1, 7)},
        },
        {
            "var": f"{p}3",
            "task_num": 2,
            "question": (
                "To what extent do you agree or disagree with the following statement about the "
                "problem:\nIf I faced a problem like this, I am confident I could achieve a fair "
                "outcome.\n(1) Strongly agree; (2) Agree; (3) Disagree; (4) Strongly disagree"
            ),
            "scale": {
                "min": 1,
                "max": 4,
                "min_label": "Strongly agree",
                "max_label": "Strongly disagree",
            },
            "response_recode": {i: i for i in range(1, 5)},
        },
    ]


TITLE = {"tax": "tax", "employ": "employment", "estate": "estate"}

NOTES_FULL = """\
TESS 129 (Emily Taylor Poppe, proposal 1574), NORC AmeriSpeak project 9089.129, web only,
fielded 20 July - 2 August 2023 (methods report). The .dta has 1,803 rows, CaseId unique.
Deposit OSF kv3sd, taylorpoppe1574.zip (unpacked into data/raw/kv3sd/unzipped/): the .dta, a
frequency codebook, the methods report, the programmed questionnaire
"9089.129.TESS Poppe_vFINALprog.docx" and its "simp" twin (same wording), the IRB letter and
"Poppe-1574.R1 description" (the proposal).
This recipe is WRITTEN BY scripts/gen_kv3sd.py (do not edit by hand; run it without --write to
compare). The study is three recipes, kv3sd_tax, kv3sd_employ and kv3sd_estate, one per
vignette; these notes are the full account and the other two point here.

Line citations are 1-based line numbers in
  Q = "9089.129.TESS Poppe_vFINALprog.txt" (textutil from the .docx).


DESIGN: THREE VIGNETTES PER PERSON, IN A RECORDED ORDER

Every respondent read all three vignettes (tax, employment, estate) in a randomised order
RECORDED in ORDERA/ORDERB/ORDERC (Q 496-503, "PROTECT AND RECORD BLOCK ORDER"; six orders,
278-311 people each), and answered the same three questions after each. Within each vignette
three things were randomised independently, each in its own data-only variable (Q 505-625):
  fault      DOV_EXP_<D>_FAULT        1 Due to your previous error, 2 Due to their previous error,
  direction  DOV_EXP_<D>RELIEF        1 the other side believes you owe them
                                      2 you believe that you are owed
  amount     DOV_EXP_AMOUNT_<D>RELIEF 1-16: $500 .. $50,000
with <D> = TAX, EMPLOY, ESTATE.

The order is recorded and the same three questions repeat, so this is CONVENTIONS "Repeated
measures within one block", as zsekp: each row's condition is everything shown up to and
including its own vignette, in that person's order, with that person's own draws for each
earlier vignette; later vignettes are never named. (First draft built each vignette alone, as
rj3aw does for independent draws; the checker, 26 Nov 2026, failed it on the recorded order.)

An arm is (the row's position, its own three draws, and the vignettes before it with their
draws). The source variables are all twelve (ORDERA-C and the nine draws); those that cannot
change the text (later vignettes' draws, and which of two later vignettes came second) are
declared as LISTS of every code, so one text never sits under two condition numbers, and the
generator refuses a key needing two texts and two keys rendering one text. Arms are only those
drawn and answered (sparse: position 1 has 64 possible cells, position 3 has 2 x 64^3).
condition_num: arms sorted by position, then text. Factors: position (1-3), fault, direction,
amount (the row's own vignette), earlier_1 and earlier_2 ("<vignette>/<fault>/<direction>/
<amount>" or "none"): the order and earlier draws as structured metadata.


CONDITION TEXT

shared_context is INTRO1 (Q 489-494) word-for-word, the bullets rendered with "- ". It names
"three situations" and how they were asked about; true for every respondent, no position cited,
so kept. WINTRO_1 (Q 481-486: thanks, rewards, "This survey is about problems people face in
everyday life.", navigation) is survey welcome and not rendered.

Each vignette screen (tax Q 631-632, employment 680-681, estate 729-730):
  [fault] [direction-1 lead | "you believe that you are owed"][amount][". You disagree" |
  direction-2 close]. The ":" after an IF-condition is the programmer's separator (as in
  "IF ...=2: Due to their"), not screen text; spaces before "." are typography. E.g.
  "Due to your previous error, the tax authorities believe you owe them $500. You disagree."
  "Due to their previous error, you believe that you are owed $500 by the tax authorities.
   They disagree."
  The proposal's twelve listed vignettes agree (corroboration only). Amounts are the .dta value
  labels, asserted equal to Q's list by the generator. The estate SET VALUE list in Q prints the
  first level as "500" (Q 608); the label, the other two lists and the proposal say "$500",
  which is rendered.

ADDED WORDS, ours, true for everyone in the cell: for the first earlier vignette
  'You read "<its text>" and were asked: "<Q1>" "<Q2>" "<Q3>"'
for a second earlier one 'You then read "<its text>" and were asked: ...', then
  'You then read: <own vignette>'.
The questions are quoted as asked, without the answer lists and never as answered:
  "Would you describe this as a legal problem?"
  "If you faced this problem, which of the following best describes what you would do? I
   would..."
  "To what extent do you agree or disagree with the following statement about the problem: If I
   faced a problem like this, I am confident I could achieve a fair outcome."
A row at position 1 is INTRO1 and its own vignette only.


OUTCOMES (3 tasks per recipe)

<D>1 (tax Q 637) legal problem? 1 Yes, 2 No (nominal). <D>2 (Q 646) what would you do, six
options (nominal 1-6); its seventh option "Don't know" (77) is a non-answer and dropped. <D>3
(Q 660) agreement 1 Strongly agree .. 4 Strongly disagree. Response options listed in the
question. Missing: 77, 98 (SKIPPED ON WEB), 99.


PERSONA

NORC AmeriSpeak: AGE, GENDER, EDUC5 (no finer EDUC in this file), RACETHNICITY, INCOME,
MARITAL, EMPLOY, REGION4, HHSIZE, HOME_TYPE, HOUSING, METRO, INTERNET, PHONESERVICE, PartyID7,
IDEO, RELIG, ATTEND; as 3pcdm. Missing codes that occur: PartyID7 -1, IDEO -1 ("Unknown"),
RELIG 98 (2 people), ATTEND 98 (1). GENDER's "Unknown" (0) never occurs; not declared. RELIG 1
was cut by the .dta label limit and is restored word-for-word from Q's P_RELIG list. EMPLOY
(employment status) is persona; EMPLOY1-3 are outcomes: names checked, no collision.


JEV (recipe_prep, 26 Nov 2026)

Accepted: AGE, GENDER, INCOME, EDUC5, RACETHNICITY, EMPLOY, MARITAL, RELIG, HHSIZE (all conf >=
0.95); every 77/98/99 label on outcomes and persona, and -1 "Unknown" on PartyID7 and IDEO, as
non-answers. OVERRULED: (1) assignment: Jev answered NONE_OF_THESE (0.73; runner-up ORDERA
0.18). The assignment is the nine DOV_EXP_* variables, set by "RANDOMIZATION WITHOUT
REPLACEMENT" (Q 505-625), with ORDERA-C as the recorded order. (2) region: REVIEW, REGION9 0.40
against REGION4 0.45; REGION4 taken, as in every other AmeriSpeak recipe. (3) ATTEND "SKIPPED ON
WEB": REVIEW, Jev said answer (0.55); it is the panel's web-skip code, declared missing. Jev's
persona pass was CAPPED and did not judge 23 columns (EDUC5 and the rest of the standard panel
set); checked by hand against their labels.


UK CHECK

Base set (stage 1), not a UK fit test. Tax authorities, employers and estates exist in the UK;
amounts are in dollars.


CHECKED (26 Nov 2026, independent Sonnet checker): a first build carried each vignette alone and
FAILED (recorded order, same three questions: CONVENTIONS "Repeated measures within one block", as
zsekp); rebuilt with the earlier vignettes narrated in each person's order. Re-check: every row of
all three recipes rebuilt independently from ORDERA-C and the nine draws, 0 mismatches; responses
equal the .dta; the four one-person arms flagged by rule 10 are genuine skips (98/77).


ANSWER KEY

SocSci210 has 3 "conditions" for kv3sd, one per vignette TYPE, and 3 tasks pooled across types.
Each condition's stimulus is one respondent's cell standing for all of them (condition 0 "Due to
their previous error, The tax authorities believe you owe them $6,000. You disagree."), and
condition 2's ("You believe that you are owed (by the estate of someone who has died) $3,000.
You disagree.") is the truncated data label, not the screen, and contradicts itself. Fault,
direction, amount and order are in none of their conditions. Crosscheck (26 Nov 2026): their
conditions 0/1/2 have 5,312 / 5,299 / 5,304 rows, exactly our tax / employ / estate recipes,
and their pooled per-task response distribution equals ours summed. The run FAILS on that
structure only, so the parquets are written without --crosscheck.
"""


def notes_short(own: str) -> str:
    return f"""\
TESS 129 (Emily Taylor Poppe), NORC AmeriSpeak 9089.129, July-August 2023: the {TITLE[own]}
vignette. WRITTEN BY scripts/gen_kv3sd.py (do not edit by hand). One of three recipes for this
study (kv3sd_tax, kv3sd_employ, kv3sd_estate); kv3sd_tax's notes hold the full account of the
deposit, design, order narration, condition text, outcomes, persona, Jev review and answer key.
This recipe is the same construction with the {TITLE[own]} vignette as the row's own: its
draws are {", ".join(draw_vars(own))}, its outcomes {PREFIX[own]}1-3, and each row narrates the
vignettes before it in that person's recorded order (ORDERA-C).
SocSci210's condition for this vignette is one respondent's cell standing for all of them; see
kv3sd_tax, ANSWER KEY.
"""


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


def build(own: str) -> dict[str, Any]:
    return {
        "study_id": "kv3sd",
        "experiment": own,
        "source": "tess",
        "title": f"Civil justice problems: {TITLE[own]} vignette (Taylor Poppe, TESS 129)",
        "data_file": DATA.name,
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES_FULL if own == "tax" else notes_short(own),
        "condition": {
            "source_vars": SOURCE_VARS,
            "factors": ["position", "fault", "direction", "amount", "earlier_1", "earlier_2"],
            "shared_context": INTRO,
            "arms": build_arms(own),
        },
        "outcomes": build_outcomes(own),
        "missing_codes": list(MISSING),
        "response_recode": {1: 1},
        "persona_label_rewrite": {
            "RELIG": {
                1: "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, "
                "Pentecostal, Episcopalian, Reformed, Church of Christ, Jehovah's Witness, etc.)"
            }
        },
        "persona_missing": {"PartyID7": [-1], "IDEO": [-1], "RELIG": [98], "ATTEND": [98]},
        "persona_map": PERSONA_MAP,
    }


def render(own: str) -> str:
    def _str(dumper: yaml.SafeDumper, data: str) -> yaml.Node:
        style = "|" if "\n" in data else None
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)

    class D(yaml.SafeDumper):
        pass

    D.add_representer(str, _str)
    return yaml.dump(build(own), Dumper=D, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    rc = 0
    for own in DOMAINS.values():
        path = REPO / "recipes" / f"kv3sd_{own}.yaml"
        text = render(own)
        if args.write:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
        elif not path.exists() or path.read_text() != text:
            print(f"{path.relative_to(REPO)} differs from the generator", file=sys.stderr)
            rc = 1
        else:
            print(f"{path.relative_to(REPO)} matches the generator")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
