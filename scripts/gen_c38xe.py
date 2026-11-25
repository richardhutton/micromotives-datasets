#!/usr/bin/env python3
"""Write recipes/c38xe.yaml (TESS3 145 Hopkins, a paired candidate conjoint) from the deposit.

Each respondent saw seven pairs of hypothetical candidates for one office (President,
Governor or Mayor, XTESS145), each candidate described by seven attributes in a row order
drawn once per respondent and RECORDED (TableRow_Order_A1-A7 give each attribute's row
position). Ledger 114 (EFXNLX) settles that a recorded order is rendered as each respondent
saw it, so one arm is one (office, attribute codes of both candidates, row order) as
actually shown, and the arm's own text carries its pair's candidate numbers (1/2 .. 13/14).

Every word of the table is the deposit's own: row labels are the .sav's variable labels'
attribute names, cell text its value labels; the screen sentences are the fielded
questionnaire's (TESS3_145_Hopkins_Survey.txt), quoted in NOTES.

    uv run python scripts/gen_c38xe.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_c38xe.py --write   # rewrite the recipe

tests/test_gen_c38xe.py holds the recipe byte-identical to this file's output.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "c38xe.yaml"
DATA = REPO / "data" / "raw" / "c38xe" / "Tess3_145_Hopkins_Client.sav"

# Row label on screen (Q 66-88), attribute stem in the .sav, short factor name.
ATTRS: list[tuple[int, str, str]] = [
    (1, "Party Affiliation", "party"),
    (2, "Issue Position", "issue_1"),
    (3, "Issue Position", "issue_2"),
    (4, "Religion", "religion"),
    (5, "Annual Income", "income"),
    (6, "Race / Ethnicity", "race_ethnicity"),
    (7, "Gender", "gender"),
]
ORDER_VARS = [f"TableRow_Order_A{k}" for k, _, _ in ATTRS]
OFFICE = {1: "President", 2: "Governor", 3: "Mayor"}
# Q 94 etc.: the office as the choice question names it.
OFFICE_LONG = {
    1: "President of the United States",
    2: "Governor of your state",
    3: "Mayor of your city or town",
}
# Choice / first rating / second rating variables per pair (the .sav's names; pair 6
# jumps to Q17, Q24, Q25 as the file has it).
PAIR_VARS = {
    1: ("Q1", "Q2", "Q3"),
    2: ("Q5", "Q6", "Q7"),
    3: ("Q8", "Q9", "Q10"),
    4: ("Q11", "Q12", "Q13"),
    5: ("Q14", "Q15", "Q16"),
    6: ("Q17", "Q24", "Q25"),
    7: ("Q26", "Q27", "Q28"),
}


def table_vars(p: int) -> list[str]:
    a, b = 2 * p - 1, 2 * p
    return [f"A{k}_Can{a}_Table{p}" for k, _, _ in ATTRS] + [
        f"A{k}_Can{b}_Table{p}" for k, _, _ in ATTRS
    ]


def condition_vars(p: int) -> list[str]:
    return ["XTESS145", *table_vars(p), *ORDER_VARS]


def screen_text(office: int, p: int, codes: list[int], order: list[int], labels: dict) -> str:
    a, b = 2 * p - 1, 2 * p
    lead = (
        f"Please carefully review the two candidates for {OFFICE[office]}. "
        "aThen answer the questions below."
    )
    # Row at screen position pos is the attribute whose recorded position is pos.
    by_pos = sorted(range(7), key=lambda i: order[i])
    rows = [f"| Candidate {a} | Candidate {b}"]
    for i in by_pos:
        k, name, _ = ATTRS[i]
        va = labels[f"A{k}_Can1_Table1"][codes[i]]
        vb = labels[f"A{k}_Can1_Table1"][codes[7 + i]]
        rows.append(f"{name} | {va} | {vb}")
    return lead + "\n\n" + "\n".join(rows)


INTRO = {
    o: (
        f"This study is about voting and about your views on potential candidates for {OFFICE[o]}. "
        f"We are going to present seven pairs of hypothetical "
        f"{ {1: 'presidential', 2: 'gubernatorial', 3: 'mayoral'}[o] } candidates in "
        f"{ {1: 'the United States', 2: 'your state', 3: 'your city or town'}[o] }. For each pair, "
        f"please indicate which of the two candidates you would prefer to see as {OFFICE[o]}."
        + (
            " If your local government does not have an elected Mayor, please imagine that it "
            "does when making your choices."
            if o == 3
            else ""
        )
    )
    for o in OFFICE
}


def build_arms() -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    labels = {k: {int(c): v for c, v in d.items()} for k, d in ds.value_labels.items()}
    arms: list[dict[str, Any]] = []
    seen: dict[tuple[int, ...], str] = {}
    for p in range(1, 8):
        cvars = condition_vars(p)
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars]
            if any(v != v for v in vals):
                continue
            # A pair whose three answers were all Refused yields no row; declaring
            # its arm anyway would be an arm nothing can exercise (QC rule 3).
            answers = [row[q] for q in PAIR_VARS[p]]
            if not any(a == a and a >= 1 for a in answers):
                continue
            key = tuple(int(v) for v in vals)
            office, codes, order = key[0], list(key[1:15]), list(key[15:22])
            if sorted(order) != list(range(1, 8)):
                raise ValueError(f"row order is not a permutation of 1..7: {order}")
            text = INTRO[office] + "\n\n" + screen_text(office, p, codes, order, labels)
            if key in seen:
                if seen[key] != text:
                    raise ValueError(f"one key, two texts (pair {p}): {key}")
                continue
            seen[key] = text
            factors = {"office": OFFICE[office].lower(), "pair": str(p)}
            for side, off in (("1", 0), ("2", 7)):
                for i, (k, _, short) in enumerate(ATTRS):
                    factors[f"{short}_{side}"] = labels[f"A{k}_Can1_Table1"][codes[off + i]]
            factors["row_order"] = "-".join(
                ATTRS[i][2] for i in sorted(range(7), key=lambda i: order[i])
            )
            arms.append(
                {
                    "raw_values": dict(zip(condition_vars(1), key, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": text,
                }
            )
    return arms


OFFICE_FILL = (
    "[IF XTESS145=1, SHOW President of the United States; "
    "IF XTESS145=2, SHOW Governor of your state; IF XTESS145=3, SHOW Mayor of your city or town]"
)


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for p in range(1, 8):
        a, b = 2 * p - 1, 2 * p
        qc, qa, qb = PAIR_VARS[p]
        base = (p - 1) * 3
        cv = condition_vars(p)
        out.append(
            {
                "var": qc,
                "task_num": base,
                "question": (
                    f"Which of these two candidates would you prefer to see as {OFFICE_FILL}?\n"
                    f"(1) Candidate {a}; (2) Candidate {b}"
                ),
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
                "condition_vars": cv,
            }
        )
        out.append(
            {
                "var": qa,
                "task_num": base + 1,
                "question": (
                    "On a scale from 1 to 7, where 1 indicates that you would never support "
                    "this candidate, and 7 indicates that you would always support this "
                    f"candidate, where would you place Candidate {a}?"
                ),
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
        out.append(
            {
                "var": qb,
                "task_num": base + 2,
                "question": f"On a scale from 1 to 7, where would you place Candidate {b}?",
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


NOTES = """\
TESS3 145 (Daniel Hopkins; GfK KnowledgePanel), "Do Voting Criteria Differ across Levels? A
Conjoint Experiment", questionnaire dated December 2013 / January 2014. The .sav has 551
rows, CaseID unique. Deposit OSF c38xe, Hopkins365.zip; Hopkins365.pdf is the proposal.
This recipe is WRITTEN BY scripts/gen_c38xe.py (do not edit by hand; tests/test_gen_c38xe.py
holds it byte-identical to the generator).

Line citations are 1-based line numbers in
  Q = "TESS3_145_Hopkins_Survey.txt" (textutil from the .docx).


DESIGN

XTESS145 (Q 22): the office, 1 President (adults' national choice), 2 Governor, 3 Mayor;
between subjects. Each respondent then saw SEVEN pairs of hypothetical candidates (Q 40-45,
61-88, 149-205), each candidate described by seven attributes drawn at random (Appendix A):
party affiliation, two issue positions, religion, annual income, race / ethnicity, gender.
The ORDER of the seven rows was drawn once per respondent, kept for all seven tables ("keep
order of the features consistent"), and RECORDED: TableRow_Order_Ak is attribute k's row
position (checked: a permutation of 1..7 for all 551; the two issue rows always adjacent,
"keep the two issue positions together", Q 47). Per ledger 114 (EFXNLX), the rows are
rendered in each respondent's recorded order.

One arm per (office, both candidates' attribute codes, row order) actually shown and answered:
3,774 of the 3,857 pairs (551 x 7) drawn, keyed on condition_vars of its pair (XTESS145, the pair's 14 attribute variables,
the 7 order variables). The generator refuses a key that would need two texts. condition_num
is first-encounter order, pair-major, respondents in file order. Factors: office, pair, each
candidate's seven attribute levels, row_order.


CONDITION TEXT

The intro screen (Q 41), with its office fills resolved, word-for-word; its timing sentence
(Q 43, a 30-second delay and window-size advice) is survey mechanics and not rendered. Then
the table screen's lead line (Q 64, "Please carefully review the two candidates for <office>.
aThen answer the questions below.", kept as printed, including its stray "a") and the table:
a header line "| Candidate n | Candidate n+1", then one line per attribute in the
respondent's order, "<row label> | <candidate n> | <candidate n+1>". Row labels are Q's
(Q 68-87, "Issue Position" twice); every cell is the .sav's own value label. The " | " layout
is ours.
NOT NARRATED: the earlier pairs. The seven draws are independent and every pair's questions
name their own candidates; this is the b87sm / rj3aw treatment of within-subject draws, not
the cumulative treatment of a recorded screen order.


OUTCOMES (21 tasks: three per pair, all on the table's own page)

Choice (Q1, Q5, Q8, Q11, Q14, Q17, Q26): "Which of these two candidates would you prefer to
see as <office>?" (the office filled per respondent from XTESS145, respondent_vars), with the
two candidates listed and our "(1) ... (2)" numbering; nominal.
Ratings (Q2/Q3 .. Q27/Q28): Q's own two wordings, the first defining the 1-7 scale and the
second short ("On a scale from 1 to 7, where would you place Candidate n?"), 1 Never
support .. 7 Always support. DOV_ORDER21 randomised whether the choice or the ratings came
first ON THE SAME PAGE (Q 51-62); not narrated.
Missing: -1 Refused.
NOT BUILT: Q4 (open text, first pair only); Q18-Q23 (party identification in local, state and
national politics, asked after the tables: profile items, not reactions to the candidates).


PERSONA

GfK KnowledgePanel profile, as 4zscf: PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP, PPMARIT,
PPWORK, PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET, plus the panel's XPARTY7, XIDEO,
XREL1, XREL2. -1 Refused declared where it occurs.


UK CHECK

Not applicable as a fit test: an Eval study. US offices and US party labels.


CHECKED (25 Nov 2026, independent Sonnet checker): every one of the 11,074 rows recomputed from
the .sav (office, both candidates, the respondent's row order): 0 condition differences, 0
outcome mismatches, responses equal. TableRow_Order_Ak read as attribute k's row position,
confirmed by the .sav's own labels ("[Party Affiliation] Row Order Shown in Table") and by the
issue rows: adjacent for 551 of 551 under this reading, apart for 333 under the other.


QC

Rule 5 (minimal pairs) WARNS "nested, not crossed" on every factor, as it does for EFXNLX
(ledger 114) and every sparse conjoint: 14 attributes plus the row order give a cell space far
larger than the pairs drawn, so no two arms differ in one factor alone. Expected and reported,
not suppressed. Pairs whose three answers were all Refused declare no arm (they make no row).


ANSWER KEY

SocSci210 (crosscheck, 25 Nov 2026): 3 "conditions" (the office) and 3 tasks: choice, first
rating, second rating, each pooled over the seven pairs (3,588 / 3,744 / 3,742 rows, exactly
our totals per kind, so the responses agree). The candidate profiles, the actual manipulation,
are not in their conditions at all, so their rows ask "which candidate" without showing
either. The run FAILS on that structure only.
"""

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
    "party_id": "XPARTY7",
    "ideology": "XIDEO",
    "religion": "XREL1",
    "religious_attendance": "XREL2",
}


def build() -> dict[str, Any]:
    ds = spss.read(DATA)
    missing = {}
    for v in ("XPARTY7", "XIDEO", "XREL1", "XREL2"):
        codes = [c for c in (-1, 9, 14) if (ds.df[v] == c).any() and c in (-1,)]
        if codes:
            missing[v] = codes
    return {
        "study_id": "c38xe",
        "source": "tess",
        "title": "Do Voting Criteria Differ across Levels? A Conjoint Experiment (Hopkins, TESS3 145)",
        "data_file": DATA.name,
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES,
        "condition": {
            "source_vars": condition_vars(1),
            "factors": [
                "office",
                "pair",
                *[f"{s}_{side}" for side in "12" for _, _, s in ATTRS],
                "row_order",
            ],
            "considered_and_rejected": {
                "DOV_ORDER21": "whether the choice or the two ratings came first on the table's own page; one page, not a screen order",
                "DOV_ORDER22": "order of the local / state / national party questions (Q18-Q23), not built",
                "DOV_ORDER23": "order of Republican and Democrat in Q18-Q23, not built",
            },
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "respondent_vars": ["XTESS145"],
        "response_recode": {1: 1},
        "missing_codes": [-1],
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
        print("recipes/c38xe.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/c38xe.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
