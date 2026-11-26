#!/usr/bin/env python3
"""Write recipes/4gczb.yaml (TESS3 173 Kalla, a paired candidate-resume conjoint) from the deposit.

Each respondent was assigned one office (DOV_COND: city council, Congress, governor) and saw
three pairs of hypothetical primary candidates, each described by six attributes drawn at
random (Appendix A of the questionnaire), in a row order drawn afresh for every pair and
RECORDED (PairP_RowPosition_k gives attribute k's row position in pair P). Ledger 114
(EFXNLX) settles that a recorded order is rendered as each respondent saw it, so one arm is
one (office, both candidates' attribute codes, row order) as actually shown.

Every word of the table is the deposit's own: row labels are the fielded questionnaire's
(TESS3 173 175 176- Kalla Nayak Saperstein_Quex_FINAL.txt), cell text the .sav's value
labels; the screen sentences are the questionnaire's, quoted in NOTES.

    uv run python scripts/gen_4gczb.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_4gczb.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "4gczb.yaml"
DATA_REL = "unz_KallaBRIEF42/TESS3_173 Kalla_Client.sav"
DATA = REPO / "data" / "raw" / "4gczb" / DATA_REL

# Attribute k (Appendix A, A1-A6): row label as Q prints it (Q 104-119), short factor name.
ATTRS: list[tuple[int, str, str]] = [
    (1, "Current Occupation", "occupation"),
    (2, "Gender", "gender"),
    (3, "Number of Years in Politics", "years_in_politics"),
    (4, "Age", "age"),
    (5, "Number of Children", "children"),
    (6, "Spouse’s Occupation", "spouse_occupation"),
]
SIDES = ("A", "B")
OFFICE_SCREEN = {1: "city council", 2: "Congress", 3: "governor"}  # Q 98 fill
OFFICE_FACTOR = {1: "city council", 2: "Congress", 3: "governor"}
# Choice and the two favourability fields per pair (the .sav's names).
PAIR_VARS = {
    1: ("Q1", "Q2_CandidateA", "Q2_CandidateB"),
    2: ("Q3", "Q4_CandidateA", "Q4_CandidateB"),
    3: ("Q5", "Q6_CandidateA", "Q6_CandidateB"),
}


def attr_vars(p: int) -> list[str]:
    return [f"Pair{p}_Candidate{s}_A{k}" for s in SIDES for k, _, _ in ATTRS]


def order_vars(p: int) -> list[str]:
    return [f"Pair{p}_RowPosition_{k}" for k, _, _ in ATTRS]


def condition_vars(p: int) -> list[str]:
    return ["DOV_COND", *attr_vars(p), *order_vars(p)]


def screen_text(office: int, codes: list[int], order: list[int], labels: dict) -> str:
    lead = (
        f"Suppose there is a primary for an open seat for {OFFICE_SCREEN[office]} and the two "
        "individuals below are considering running. We’d like you to consider the following "
        "two potential candidates for this office."
        "\n\nPlease review the following two resumes."
    )
    # The row at screen position pos is the attribute whose recorded position is pos.
    by_pos = sorted(range(6), key=lambda i: order[i])
    rows = ["| Candidate A | Candidate B"]
    for i in by_pos:
        k, name, _ = ATTRS[i]
        va = labels[f"Pair1_CandidateA_A{k}"][codes[i]]
        vb = labels[f"Pair1_CandidateA_A{k}"][codes[6 + i]]
        rows.append(f"{name} | {va} | {vb}")
    return lead + "\n\n" + "\n".join(rows)


def _labels(ds: spss.Dataset) -> dict[str, dict[int, str]]:
    out = {k: {int(c): v for c, v in d.items()} for k, d in ds.value_labels.items()}
    # Every pair and side shares one coding; assert it rather than assume it.
    for p in (1, 2, 3):
        for s in SIDES:
            for k, _, _ in ATTRS:
                if out[f"Pair{p}_Candidate{s}_A{k}"] != out[f"Pair1_CandidateA_A{k}"]:
                    raise ValueError(f"Pair{p}_Candidate{s}_A{k} is coded differently")
    return out


def build_arms() -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    labels = _labels(ds)
    arms: list[dict[str, Any]] = []
    seen: dict[tuple[int, ...], str] = {}
    for p in (1, 2, 3):
        cvars = condition_vars(p)
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars]
            if any(v != v for v in vals):
                continue
            # A pair whose three answers were all Refused yields no row; declaring its
            # arm anyway would be an arm nothing can exercise (QC rule 3).
            answers = [row[q] for q in PAIR_VARS[p]]
            if not any(a == a and a >= 1 for a in answers):
                continue
            key = tuple(int(v) for v in vals)
            office, codes, order = key[0], list(key[1:13]), list(key[13:19])
            if sorted(order) != list(range(1, 7)):
                raise ValueError(f"row order is not a permutation of 1..6: {order}")
            text = screen_text(office, codes, order, labels)
            if key in seen:
                if seen[key] != text:
                    raise ValueError(f"one key, two texts (pair {p}): {key}")
                continue
            seen[key] = text
            factors = {"office": OFFICE_FACTOR[office], "pair": str(p)}
            for si, side in enumerate(SIDES):
                for i, (k, _, short) in enumerate(ATTRS):
                    factors[f"{short}_{side}"] = labels[f"Pair1_CandidateA_A{k}"][codes[6 * si + i]]
            factors["row_order"] = "-".join(
                ATTRS[i][2] for i in sorted(range(6), key=lambda i: order[i])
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


PRIMARY_FILL = (
    "[IF DOV_COND=1, SHOW city council; IF DOV_COND=2, SHOW congressional; "
    "IF DOV_COND=3, SHOW gubernatorial]"
)
FAV_STEM = (
    "We are also interested in your feelings towards these two candidates.\n\n"
    "Please indicate the extent to which you feel favorable or unfavorable toward each of "
    "the two candidates."
)
FAV_SCALE = {
    "min": 1,
    "max": 7,
    "min_label": "Very Unfavorable",
    "max_label": "Very Favorable",
    "mid_label": "Neither Unfavorable nor Favorable",
}


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for p in (1, 2, 3):
        qc, qa, qb = PAIR_VARS[p]
        base = (p - 1) * 3
        cv = condition_vars(p)
        out.append(
            {
                "var": qc,
                "task_num": base,
                "question": (
                    "Based on the limited information above, which of the two candidates would "
                    f"you be more likely to support in the {PRIMARY_FILL} primary?\n"
                    "(1) Candidate A; (2) Candidate B"
                ),
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
                "condition_vars": cv,
            }
        )
        for task, var, side in ((base + 1, qa, "A"), (base + 2, qb, "B")):
            out.append(
                {
                    "var": var,
                    "task_num": task,
                    "question": f"{FAV_STEM}\nReport only your answer for Candidate {side}.",
                    "scale": FAV_SCALE,
                    "response_recode": {i: i for i in range(1, 8)},
                    "condition_vars": cv,
                }
            )
    return out


NOTES = """\
TESS3 173 (Joshua Kalla), GfK KnowledgePanel, fielded 12-29 December 2014 (response rate
report). The .sav has 2,144 rows, CaseID unique, every row assigned. Deposit OSF 4gczb,
"Data and Materials/KallaBRIEF42.zip", unpacked to unz_KallaBRIEF42/: the .sav, the fielded
questionnaire shared with TESS3 175 (Nayak) and 176 (Saperstein), the response rate report
and GfK's methodology. Proposal/B42-Kalla.pdf is the proposal and is not used for wording.
This recipe is WRITTEN BY scripts/gen_4gczb.py (do not edit by hand).

Line citations are 1-based line numbers in
  Q = "unz_KallaBRIEF42/TESS3 173 175 176- Kalla Nayak Saperstein_Quex_FINAL.txt" (textutil
      from the .docx, the only wording authority).
PICTURES: word/media/ holds one image1.png, the GfK logo (letterhead); no word/charts/.
No picture carries a manipulation. The "chart comparing the two candidates" (Q 96) is the
Word table of resumes, transcribed.


DESIGN

DOV_COND (Q 72-91): the office, 1 city council (716), 2 Congress (709), 3 governor (719);
between subjects, assigned in rotation within respondent gender. Each respondent then saw
THREE pairs of hypothetical candidates (Pair1-Pair3, Q 96-269), each candidate described by
six attributes drawn at random from Appendix A (Q 272-311): current occupation, gender,
years in politics, age, number of children, spouse's occupation. Q 93: "record order of
traits and attributes presented". The row ORDER was drawn afresh for every pair (pair 1 and
pair 2 share an order for 1 respondent in 2,144) and RECORDED: PairP_RowPosition_k, labelled
"[<attribute>] DOV: Pair P Row Position", is read as attribute k's row position (a
permutation of 1..6 for every respondent and pair, checked; the same reading as c38xe's
GfK "[Party Affiliation] Row Order Shown in Table", which its checker confirmed by the
adjacent issue rows). Per ledger 114 (EFXNLX), rows are rendered in each pair's recorded
order.

One arm per (office, both candidates' attribute codes, row order) actually shown and
answered, keyed on its pair's condition_vars (DOV_COND, the pair's 12 attribute variables,
its 6 row-position variables). The generator refuses a key that would need two texts.
condition_num is first-encounter order, pair-major, respondents in file order. Factors:
office, pair, each candidate's six attribute levels, row_order.


CONDITION TEXT

The pair screen word-for-word (Q 98-100): "Suppose there is a primary for an open seat for
<office> and the two individuals below are considering running. We'd like you to consider
the following two potential candidates for this office." (office fill resolved from
DOV_COND), "Please review the following two resumes.", then the table: a header line "|
Candidate A | Candidate B", one line per attribute in the pair's recorded order, "<row
label> | <candidate A> | <candidate B>". Row labels are Q's (Q 104-119); every cell is the
.sav's own value label (identical to Appendix A; "None" years in politics is a shown level).
The " | " layout is ours. The "Pair1." prefix is the item's name in Q, not screen text.
NOT NARRATED: the earlier pairs. The three draws are independent and every pair's questions
name their own candidates; the c38xe / rj3aw treatment of within-subject draws.
NOT RENDERED: the between-study screen "Now we have some questions for you on a different
topic." (Q 63; the order of the three TESS studies, dov_order, is not in this .sav).


OUTCOMES (9 tasks: three per pair, all on the pair's own page, Q 96)

Choice (Q1, Q3, Q5): Q's question word-for-word, "Based on the limited information above,
which of the two candidates would you be more likely to support in the <city council /
congressional / gubernatorial> primary?" (fill per respondent from DOV_COND,
respondent_vars), with its two options in our "(1) ... (2)" numbering; nominal.
Favourability (Q2/Q4/Q6 _CandidateA and _CandidateB): Q's grid stem word-for-word, then ONE
ADDED sentence naming the grid row, "Report only your answer for Candidate A." (or B),
per CONVENTIONS "One stem, several labelled answer fields" (the row labels are Q's own,
Q 151-152). 1 Very Unfavorable .. 7 Very Favorable, 4 Neither Unfavorable nor Favorable.
Missing: -1 Refused (54-77 per variable).
Tasks: 0-2 pair 1 (choice, A, B), 3-5 pair 2, 6-8 pair 3.


PERSONA

GfK KnowledgePanel profile, as c38xe: PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP, PPMARIT,
PPWORK, PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET, plus the panel's XPARTY7, XIDEO,
XREL1, XREL2. Declared missing, each occurs: XIDEO -1 (16), XREL1 -1 (12), XREL2 -1 (8).
No PP* variable and not XPARTY7 holds a negative code in this file.


JEV (recipe_prep, 26 Nov 2026; first run found no data because the deposit was still
zipped, re-run after unpacking)

Accepted: DOV_COND as the assignment (0.97); persona PPAGE, PPGENDER, PPINCIMP, PPETHM,
PPWORK, PPMARIT, XREL1, PPHHSIZE (1.00). Jev was not asked about the attribute or
row-position columns as assignments (one column per question); read from Q.
OVERRULED or REVIEW:
- education: Jev PPEDUC (0.98) over PPEDUCAT (0.02). PPEDUCAT kept, as c38xe and every
  KnowledgePanel recipe and the crosswalk built for them.
- region: PPREG4 (0.55, REVIEW, runner-up ppreg9 0.36). Accepted, as every KnowledgePanel
  recipe.
- Pair1_CandidateA_A3 'None' (years in politics): Jev non_answer 0.48 (REVIEW, disagreeing
  with the regex). Overruled: it is a level shown on screen ("Number of Years in Politics |
  None"), Appendix A's first value, not a missing answer; kept as condition text.
- CAPPED: 52 columns not asked in the labels pass (most attribute columns and every PP*
  variable); read by hand: the attribute columns all share pair 1's coding (the generator
  asserts it), and the PP* variables carry no code that occurs below 0.
- Directives: all 64 parse; the DOV_COND fills and the Appendix A draws were read by hand.
Jev changed no decision.


UK CHECK

Not applicable as a fit test: a Base-set (SocSci210) study. US offices (city council,
Congress, governor) and US primaries.


QC

Rule 5 (minimal pairs) WARNS "nested, not crossed" on every factor, as for c38xe and every
sparse conjoint: 12 attributes plus the row order give a cell space far larger than the
pairs drawn. Expected and reported, not suppressed.


CHECKED (26 Nov 2026, independent Sonnet checker): PairP_RowPosition_k is labelled per attribute ("[Gender] DOV:
Pair 1 Row Position"), so it is that attribute's screen position (c38xe convention); every pair a
permutation of 1-6; 100 random rows rebuilt, 0 differences; the "Report only your answer" sentence
is needed (both ratings shared one grid).


ANSWER KEY

SocSci210 (ss_stim, 26 Nov 2026): 18,713 rows as 3 "conditions" (the office) x 3 tasks
(one per PAIR), each task pooling the pair's choice (1-2) with BOTH favourability ratings
(1-7) under one prompt that asks only for the choice ("Only return 1 for Candidate 1 or 2
for Candidate 2, nothing else."): 11,802 of their rows carry a response of 3-7 under that
1-2 instruction. Their profiles are each respondent's own draw, but as a prose paraphrase
in one fixed attribute order ("a 29-year-old Male Mayor with None years in politics ... a
partner whose occupation is Unmarried"), so the recorded row order is lost, and Candidate
A/B are relabelled 1/2. The crosscheck FAILS on that structure; built without --crosscheck.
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
    missing: dict[str, list[int]] = {}
    for v in PERSONA_MAP.values():
        codes = [c for c in (-2, -1) if (ds.df[v] == c).any()]
        if codes:
            missing[v] = codes
    return {
        "study_id": "4gczb",
        "source": "tess",
        "title": "Candidate Resumes and Support in Primaries for Three Offices (Kalla, TESS3 173)",
        "data_file": DATA_REL,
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
                *[f"{s}_{side}" for side in SIDES for _, _, s in ATTRS],
                "row_order",
            ],
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "respondent_vars": ["DOV_COND"],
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
        print("recipes/4gczb.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/4gczb.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
