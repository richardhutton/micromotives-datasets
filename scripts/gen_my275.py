#!/usr/bin/env python3
"""Write recipes/my275_conjoint.yaml (TESS 093 Nair, a paired agreement conjoint) from the deposit.

Each respondent saw two pairs of hypothetical international COVID-19 agreements (Agreement A
and Agreement B), each agreement described by five attributes. The order of the five rows was
drawn once per respondent on the explanation screen Q2_2_1, RECORDED (Q2_2A_ORDERr: the
attribute in row r), and mirrored on both pair screens (checked: Q2_3*/Q2_4* order variables
equal Q2_2A's for all 4,412). Ledger 114 (EFXNLX) settles that a recorded order is rendered as
each respondent saw it, so one arm is one (both agreements' attribute codes, row order).

Every word is the fielded questionnaire's (8041.093_TESS_093_Nair_vFINALprog.txt): the screen
sentence, the row labels and descriptions, and the cell text (the INSERT lists; the .dta's
value labels truncate one FUND level at 80 characters, so they are not used for text).

    uv run python scripts/gen_my275.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_my275.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "my275_conjoint.yaml"
DATA = (
    REPO / "data" / "raw" / "my275" / "Data and Materials" / "unz" / "s2107_final data_20211022.dta"
)

# (code in the order variables, .dta stem, short factor name,
#  row label on the explanation screen Q2_2_1 (Q 793-802), its description,
#  row label on the pair screens Q2_3_1 / Q2_4_1 (Q 816-829))
ATTRS: list[tuple[int, str, str, str, str, str]] = [
    (
        1,
        "OVER",
        "overall_cost",
        "Overall cost of agreement",
        "How much implementing each agreement will cost the world",
        "Overall cost of agreement",
    ),
    (
        2,
        "PROP",
        "us_share",
        "Proportion of cost paid by the US",
        "Percentage of the total cost that will be paid by the United States",
        "Proportion of total cost paid by the US",
    ),
    (
        3,
        "FUND",
        "funding_use",
        "Funding will be used to",
        "How the funding in each agreement will be used",
        "Funding will be used to",
    ),
    (
        4,
        "BENE",
        "beneficiaries",
        "Benefits will be directed to",
        "How the benefits of each agreement will be distributed between countries",
        "Benefits will be directed to",
    ),
    (
        5,
        "DURA",
        "duration",
        "Duration of agreement",
        "How long each agreement will be in place",
        "Duration of agreement",
    ),
]
# Cell text, Q 277-319 (the INSERT lists, identical for every V/A/B slot), code order.
LEVELS: dict[str, dict[int, str]] = {
    "OVER": {1: "$100 billion", 2: "$75 billion", 3: "$50 billion", 4: "$25 billion"},
    "PROP": {1: "100%", 2: "75%", 3: "50%", 4: "25%", 5: "0%"},
    "FUND": {
        1: "Purchase vaccines made by companies in the US.",
        2: "Purchase vaccines made by companies outside the US.",
        3: "Purchase patents from vaccine companies to make production technology freely "
        "available to the world.",
        4: "Finance health infrastructure and health campaigns in poor countries.",
        5: "Provide economic aid and debt forgiveness to COVID-affected countries.",
    },
    "BENE": {
        1: "US allies and US-aligned countries",
        2: "Countries most at risk of COVID-19 outbreaks",
        3: "Poor and low-income countries",
    },
    "DURA": {1: "1 year", 2: "3 years", 3: "5 years", 4: "7 years", 5: "9 years"},
}
ORDER_VARS = [f"Q2_2A_ORDER{r}" for r in range(1, 6)]
# Pair -> (attribute-variable infix, choice var, rating A var, rating B var).
PAIRS = {
    1: ("V2", "Q2_3_3", "Q2_3_2A", "Q2_3_2B"),
    2: ("V3", "Q2_4_3", "Q2_4_2A", "Q2_4_2B"),
}

# Q 789, the <u>...</u> markup removed (layout).
INTRO = (
    "Countries are attempting to reach an agreement on how to combat the COVID-19 global "
    "pandemic. In the next section, we will provide you with several examples of what "
    "agreements between countries could look like. For each pair of agreements, please "
    "indicate which of the two you think the US should support. The information you will be "
    "provided about each international agreement is shown below."
)


def table_vars(p: int) -> list[str]:
    v = PAIRS[p][0]
    return [f"{stem}_{v}_{side}" for side in "AB" for _, stem, *_ in ATTRS]


def condition_vars(p: int) -> list[str]:
    return [*table_vars(p), *ORDER_VARS]


def screen_text(codes: list[int], order: list[int]) -> str:
    """`order[r]` is the attribute code shown in row r+1."""
    by_code = {a[0]: a for a in ATTRS}
    info = ["Information that will be provided"]
    rows = ["| Agreement A | Agreement B"]
    for code in order:
        i = code - 1
        _, stem, _, lab, desc, plab = by_code[code]
        info.append(f"{lab} | {desc}")
        rows.append(f"{plab} | {LEVELS[stem][codes[i]]} | {LEVELS[stem][codes[5 + i]]}")
    return "\n".join(info) + "\n\n" + "\n".join(rows)


def build_arms() -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    arms: list[dict[str, Any]] = []
    seen: dict[tuple[int, ...], str] = {}
    for p in PAIRS:
        cvars = condition_vars(p)
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars]
            if any(v != v for v in vals):
                continue
            # A pair whose three answers were all non-answers yields no row; declaring
            # its arm anyway would be an arm nothing can exercise (QC rule 3).
            answers = [row[q] for q in PAIRS[p][1:]]
            if not any(a == a and 1 <= a <= 5 for a in answers):
                continue
            key = tuple(int(v) for v in vals)
            codes, order = list(key[:10]), list(key[10:])
            if sorted(order) != [1, 2, 3, 4, 5]:
                raise ValueError(f"row order is not a permutation of 1..5: {order}")
            text = screen_text(codes, order)
            if key in seen:
                if seen[key] != text:
                    raise ValueError(f"one key, two texts (pair {p}): {key}")
                continue
            seen[key] = text
            factors: dict[str, str] = {}
            for side, off in (("a", 0), ("b", 5)):
                for i, (_, stem, short, *_rest) in enumerate(ATTRS):
                    factors[f"{short}_{side}"] = LEVELS[stem][codes[off + i]]
            factors["row_order"] = "-".join(ATTRS[c - 1][2] for c in order)
            arms.append(
                {
                    "raw_values": dict(zip(condition_vars(1), key, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": text,
                }
            )
    return arms


RATING = (
    "If you could vote on each of these agreements, how likely is it that you would vote in "
    "favor or against each of the agreements?"
)


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for p, (_, qc, qa, qb) in PAIRS.items():
        base = (p - 1) * 3
        cv = condition_vars(p)
        out.append(
            {
                "var": qc,
                "task_num": base,
                "question": (
                    "If you had to choose, which agreement do you favor?\n"
                    "(1) Agreement A; (2) Agreement B"
                ),
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
                "condition_vars": cv,
            }
        )
        for k, (var, name) in enumerate(((qa, "Agreement A"), (qb, "Agreement B")), 1):
            out.append(
                {
                    "var": var,
                    "task_num": base + k,
                    "question": f"{RATING}\n{name}\nReport only your answer for this agreement.",
                    "scale": {
                        "min": 1,
                        "max": 5,
                        "min_label": "Definitely against",
                        "max_label": "Definitely in favor",
                    },
                    "response_recode": {i: i for i in range(1, 6)},
                    "condition_vars": cv,
                }
            )
    return out


NOTES = """\
TESS 093 (Gautam Nair), NORC AmeriSpeak project 8041.093, "Supporting International
Cooperation 2021", fielded September-October 2021. The .dta has 4,412 rows, CaseId unique
(QUAL 1 4,214, QUAL 9 "Invalid Complete" 198, both kept as in my275_frame). Deposit OSF my275,
nair1414.zip unpacked to "Data and Materials/unz/". This recipe is WRITTEN BY
scripts/gen_my275.py (do not edit by hand).

Line citations are 1-based line numbers in
  Q = "8041.093_TESS_093_Nair_vFINALprog.txt" (textutil from the .docx).

The deposit holds two experiments; the other is my275_frame (P_EXP, six framing screens).


DESIGN

Q2_2_1 (Q 786-806) explains the five attributes in a table whose row order is randomised and
RECORDED ("RANDOMIZE AND RECORD ORDER OF TABLE BLOCK", Q 786, 806); both pair screens mirror it
("TABLE BLOCK ORDER TO MIRROR ORDER AT Q2_2_1", Q 809, 857). Q2_2A_ORDERr holds the attribute
shown in row r (labels: "Order of Q2_2_1 table block, left column, row r"); a permutation of
1..5 for all 4,412, 120 orders occur, and every Q2_2B/Q2_3A-C/Q2_4A-C order variable equals
Q2_2A's in every row (checked), so Q2_2A_ORDER1-5 key the order for both pairs.
Two pairs per respondent: pair 1 (Q2_3_1, attributes *_V2_A / *_V2_B) and pair 2 (Q2_4_1,
*_V3_A / *_V3_B); each attribute drawn at random from its levels (preloads, Q 362-530). The
questionnaire also declares *_V1_* preloads (Q 277-361) but no screen shows them and the .dta
has no V1 columns: the explanation screen is the first table, so there are two pairs, not
three.
One arm per (both agreements' codes, row order) actually shown and answered, keyed on its
pair's condition_vars (the pair's 10 attribute variables, then Q2_2A_ORDER1-5). The two pairs
share one arm universe because their screens are worded identically. The generator refuses a
key that would need two texts. condition_num is first-encounter order, pair-major,
respondents in file order. Factors: each agreement's five levels (suffix _a / _b), row_order.
One respondent's pair-1 agreements are identical in every attribute; kept, as shown.


CONDITION TEXT

The explanation screen Q2_2_1 word-for-word (Q 789, the <u> markup removed; identical for
every arm, so it is the shared_context, joined to the arm text by a space), its table
"Information that will be provided" as "<row label> | <description>" lines in the respondent's
recorded order (Q 792-802), then the pair screen's table: a header "| Agreement A | Agreement
B" and one line per attribute in the same order, "<row label> | <A> | <B>". Row labels are Q's
(the explanation screen says "Proportion of cost paid by the US", the pair screens "Proportion
of total cost paid by the US", kept as each prints it). Cell text is Q's INSERT lists; the
.dta's FUND label 3 is truncated at 80 characters and is not used. The " | " layout is ours.
NOT NARRATED: the other pair. The two draws are independent and each pair's questions name
only that pair's agreements (c38xe / rj3aw treatment of within-subject draws).


OUTCOMES (6 tasks: three per pair, after the pair's table)

Choice (Q2_3_3, Q2_4_3; Q 833-838): "If you had to choose, which agreement do you favor?" with
"(1) Agreement A; (2) Agreement B" (our numbering); nominal.
Ratings (Q2_3_2A/B, Q2_4_2A/B; Q 841-853): the grid stem, the agreement named, then "Report
only your answer for this agreement." (ours, as jmtyn's grid rows), 1 Definitely against ..
5 Definitely in favor.
Missing: 98 (skipped on web); 77 and 99 do not occur.


PERSONA

As my275_frame: AmeriSpeak preloads, PartyID7, D3_4_5, RELIG (label 1 restored from Q 244),
ATTEND; missing PartyID7 -1, D3_4_5 / RELIG / ATTEND 98.


JEV (recipe_prep, 26 Nov 2026)

Jev's assignment answer is P_EXP (conf 1.00), the OTHER experiment; it was never offered
the conjoint's attribute variables as a design (the attributes are drawn per slot, not one
assignment column), and its labels pass was capped at 40 of 133 columns, so it saw none of
the V2/V3 or Q2_3/Q2_4 variables. The conjoint design here is from Q and the .dta by hand.
REVIEW on the label 'How long each agreement will be in place' (Q2_2B_ORDER1), called a
non-answer at 0.24 against answer 0.48: OVERRULED, it is the description row of the
explanation table (Q 802) and is rendered. Persona decisions as my275_frame (REGION4 over
REGION9 at REVIEW 0.52; ATTEND 98 declared missing against Jev's 0.34 'answer').


UK CHECK

US-centred (the US share of cost, US allies); Base set (stage 1), not a UK-fit study.


QC

Rule 5 (minimal pairs) is expected to WARN "nested, not crossed": ten attributes plus the row
order give a cell space far larger than the pairs drawn (c38xe, EFXNLX).


CHECKED (26 Nov 2026, independent Sonnet checker): 300 random rows rebuilt from the .dta codes,
the questionnaire's INSERT lists and Q2_2A_ORDER1-5 with 0 diffs; the order variables of both pair
screens are equal in all 4,412 rows; responses equal the .dta in every row; the recipe matches this
generator.


ANSWER KEY

SocSci210 (crosscheck, 26 Nov 2026) contains only the framing experiment (P_EXP: Q4_1 and
Q4_3A); the conjoint is not in it at all (see my275_frame). No independent reference exists
for these rows; the run is reported, not compared.

Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 430 respondents coded 6, 193 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6".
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
    "ideology": "D3_4_5",
    "religion": "RELIG",
    "religious_attendance": "ATTEND",
}


def considered() -> dict[str, str]:
    out = {
        "P_EXP": "the other experiment in this deposit (framing screens), built in my275_frame",
        "P_BONUS": "bonus wording of Q4_3 in the other experiment, built in my275_frame",
        "ORDERA": "order of Q4_1-Q4_3 in the other experiment",
        "ORDERB": "order of Q4_1-Q4_3 in the other experiment",
        "ORDERC": "order of Q4_1-Q4_3 in the other experiment",
    }
    for blk in ("2_2B", "2_3A", "2_3B", "2_3C", "2_4A", "2_4B", "2_4C"):
        for r in range(1, 6):
            out[f"Q{blk}_ORDER{r}"] = (
                "equals Q2_2A_ORDER in every row (the order is mirrored); keyed on Q2_2A"
            )
    return out


def build() -> dict[str, Any]:
    return {
        "study_id": "my275",
        "experiment": "conjoint",
        "source": "tess",
        "title": "Supporting International Cooperation 2021: agreement conjoint (Nair, TESS 093)",
        "data_file": DATA.name,
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": False,
        "notes": NOTES,
        "condition": {
            "source_vars": condition_vars(1),
            "shared_context": INTRO,
            "factors": [
                *[f"{a[2]}_{side}" for side in "ab" for a in ATTRS],
                "row_order",
            ],
            "considered_and_rejected": considered(),
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "response_recode": {1: 1},
        "missing_codes": [77, 98, 99],
        "persona_missing": {"PartyID7": [-1], "D3_4_5": [98], "RELIG": [98], "ATTEND": [98]},
        "persona_label_rewrite": {
            "RELIG": {
                1: "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, "
                "Pentecostal, Episcopalian, Reformed, Church of Christ, Jehovah’s Witness, etc.)"
            },
            "HHSIZE": {6: "6 or more"},
        },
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
        print(
            "recipes/my275_conjoint.yaml differs from the generator: run with --write",
            file=sys.stderr,
        )
        return 1
    print("recipes/my275_conjoint.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
