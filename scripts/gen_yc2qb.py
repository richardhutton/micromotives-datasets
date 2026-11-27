#!/usr/bin/env python3
"""Write recipes/yc2qb.yaml (TESS 068 Chu, paired college profiles) from the deposit.

Each teenage respondent saw two pairs of college profiles side by side (A/B, then C/D),
each college described by six attributes drawn per respondent and held in the .sav as
preloads (P_RANK68A .. P_TEACH68D). The six rows are in one fixed order (the
questionnaire's table), so one arm is one (left college, right college) attribute draw.
The same draw can occur in either pair, so arms are keyed on the twelve codes and each
pair's outcomes name their own variables (condition_vars), as rj3aw / b87sm do; the
pair-2 wording (College C / College D, no worked-example sentence) is an item-level
condition_text on tasks 5-9.

Every word of the table is the deposit's own: row labels are the questionnaire's, cell
text the .sav's value labels (which match the questionnaire's preload table); the screen
sentences are the fielded questionnaire's, quoted in NOTES.

    uv run python scripts/gen_yc2qb.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_yc2qb.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "yc2qb.yaml"
DATA = REPO / "data" / "raw" / "yc2qb" / "8041.068_TESS 068 CHU.sav"

# (stem in the .sav, row label on screen (Q 493-512), short factor name), in screen order.
ATTRS: list[tuple[str, str, str]] = [
    ("P_RANK68", "US News College Ranking", "ranking"),
    ("P_OWN68", "College Type", "type"),
    ("P_SIZE68", "Number of Students Enrolled", "size"),
    ("P_GRAD68", "4-Year Graduation Rate", "graduation_rate"),
    ("P_LOC68", "Location", "location"),
    ("P_TEACH68", "Student to Faculty Ratio", "student_faculty_ratio"),
]
PAIRS = {1: ("A", "B"), 2: ("C", "D")}

# Q 491, tags stripped.
INTRO = (
    "The following are four-year, bachelor-degree granting colleges based in the United "
    "States. After reading the college profiles, please give your best estimate for the "
    "questions below. You might feel like you do not have enough information to answer all "
    "the questions, but please answer with your best guess."
)
# Q 521-532 (trailing spaces normalised).
RANKINSERT = {
    1: "unranked (not in top 100)",
    2: "ranked between 76th-100th",
    3: "ranked between 51st-75th",
    4: "ranked between 26th-50th",
    5: "ranked in the top 25",
}


def compare(a: int, b: int) -> str:
    """Q 534-538: DOV_COMPARE from the two rank codes (5 = Top 25 is the best)."""
    return "better" if a > b else "equally" if a == b else "worse"


def cvars(p: int) -> list[str]:
    left, right = PAIRS[p]
    return [f"{s}{left}" for s, _, _ in ATTRS] + [f"{s}{right}" for s, _, _ in ATTRS]


def table(p: int, codes: list[int], labels: dict[str, dict[int, str]]) -> str:
    left, right = PAIRS[p]
    rows = [f"| College {left} | College {right}"]
    for i, (stem, name, _) in enumerate(ATTRS):
        va = labels[f"{stem}A"][codes[i]]
        vb = labels[f"{stem}A"][codes[6 + i]]
        rows.append(f"{name} | {va} | {vb}")
    return "\n".join(rows)


def text_for(p: int, codes: list[int], labels: dict[str, dict[int, str]]) -> str:
    out = INTRO + "\n\n" + table(p, codes, labels)
    if p == 1:
        ra, rb = codes[0], codes[6]
        out += (
            "\n\nThe table allows you to compare colleges. For instance, College A is "
            f"{RANKINSERT[ra]} and College B is {RANKINSERT[rb]}. This means College A is "
            f"{compare(ra, rb)} ranked when compared to College B."
        )
    return out


def outcome_vars(p: int) -> list[str]:
    return (
        ["T68_2A", "T68_4A", "T68_3A", "T68_5A", "T68_6A"]
        if p == 1
        else [
            "T68_2C",
            "T68_4C",
            "T68_3C",
            "T68_5C",
            "T68_6C",
        ]
    )


def build_arms() -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    labels = {
        k: {int(c): v for c, v in d.items()}
        for k, d in ds.value_labels.items()
        if k.startswith("P_")
    }
    keys: list[tuple[int, ...]] = []
    seen: set[tuple[int, ...]] = set()
    for p in (1, 2):
        ovars = outcome_vars(p)
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars(p)]
            if any(v != v for v in vals):
                raise ValueError(f"blank preload in pair {p}")
            # A pair with no valid answer makes no row; an arm declared for it could
            # never be exercised.
            sliders = [row[v] for v in ovars[:4]]
            pref = row[ovars[4]]
            if not (any(0 <= s <= 100000 for s in sliders) or 1 <= pref <= 6):
                continue
            key = tuple(int(v) for v in vals)
            if key not in seen:
                seen.add(key)
                keys.append(key)
    arms: list[dict[str, Any]] = []
    for n, key in enumerate(keys):
        codes = list(key)
        factors: dict[str, str] = {}
        for side, off in (("1", 0), ("2", 6)):
            for i, (stem, _, short) in enumerate(ATTRS):
                factors[f"{short}_{side}"] = labels[f"{stem}A"][codes[off + i]]
        arms.append(
            {
                "raw_values": dict(zip(cvars(1), key, strict=True)),
                "condition_num": n,
                "factors": factors,
                "text": text_for(1, codes, labels),
                "items": {t: {"condition_text": text_for(2, codes, labels)} for t in range(5, 10)},
            }
        )
    return arms


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    dollars = {v: v for v in range(0, 100001, 5000)}
    for p in (1, 2):
        left, right = PAIRS[p]
        base = (p - 1) * 5
        cv = cvars(p)
        t_left, t_right, a_left, a_right, pref = outcome_vars(p)
        for k, (var, q, lo) in enumerate(
            [
                (
                    t_left,
                    f"How much do you think College {left} charges in tuition and fees each year?",
                    "Free",
                ),
                (
                    t_right,
                    f"How much do you think College {right} charges in tuition and fees each year?",
                    "Free",
                ),
                (
                    a_left,
                    f"If you were to attend College {left}, how much financial aid do you think you "
                    "would receive each year?",
                    "No aid",
                ),
                (
                    a_right,
                    f"If you were to attend College {right}, how much financial aid do you think you "
                    "would receive each year?",
                    "No aid",
                ),
            ]
        ):
            out.append(
                {
                    "var": var,
                    "task_num": base + k,
                    "question": q,
                    "scale": {
                        "min": 0,
                        "max": 100000,
                        "min_label": lo,
                        "max_label": "$100,000 and more",
                    },
                    "response_recode": dollars,
                    "condition_vars": cv,
                }
            )
        out.append(
            {
                "var": pref,
                "task_num": base + 4,
                "question": (
                    f"If you were admitted to both College {left} and College {right}, which one "
                    "would you prefer to attend, based on the info given to you?"
                ),
                "scale": {
                    "min": 1,
                    "max": 6,
                    "min_label": f"Much Prefer College {left}",
                    "max_label": f"Much Prefer College {right}",
                },
                "response_recode": {i: i for i in range(1, 7)},
                "condition_vars": cv,
            }
        )
    return out


NOTES = """\
TESS 068 (James Chu), "Educational Rankings and Adolescent Perceptions of College Cost",
NORC AmeriSpeak Teen panel (ages 13-17), project 8041.068, fielded in one omnibus with TESS
060 (Ostfeld) and 071 (Vraga) in 2020. The .sav has 800 rows, CaseId unique. Deposit OSF
yc2qb, Chu1236.zip: the .sav, codebook, project report and the programmed questionnaire
"8041.0068_TESS Teen 1_v7clean - FINAL.docx"; Chu1236.pdf and "TESS-1236.R1 description"
are the proposal. This recipe is WRITTEN BY scripts/gen_yc2qb.py (do not edit by hand).

Line citations are 1-based line numbers in
  Q = "8041.0068_TESS Teen 1_v7clean - FINAL.txt" (textutil from the .docx).
Only "START OF CHU QUESTIONS" .. "END OF CHU QUESTIONS" (Q 456-728) is used.


DESIGN: TWO PAIRS OF COLLEGE PROFILES PER PERSON, WITHIN SUBJECT

Every respondent saw two side-by-side pairs of college profiles, A/B (T68_DISPLAY1, Q 490)
and then C/D (T68_DISPLAY2, Q 630), and answered the same five questions after each. Each
college is described by six attributes in a fixed row order (Q 493-512, 633-653): US News
College Ranking, College Type, Number of Students Enrolled, 4-Year Graduation Rate,
Location, Student to Faculty Ratio. The levels were drawn per respondent and are held as
"Custom survey-specific preloads" (Q 195-373): P_RANK68A .. P_TEACH68D, 24 variables, no
blanks. The proposal says ranking was drawn uniformly and the other five from the joint
real-world distribution; either way the drawn codes are in the file.
One arm per (left college, right college) draw actually shown and answered, keyed on the
twelve codes (source_vars = the A/B variables; pair 2's outcomes name C/D as their
condition_vars). The same draw can fall in either pair (23 draws do), so one arm serves
both pairs, exactly as rj3aw's profiles serve all three rounds; its pair-2 wording is the
item-level condition_text on tasks 5-9. condition_num is first-encounter order, pair 1 then
pair 2, respondents in file order. Factors: each college's six attribute levels
(<attribute>_1 = left, <attribute>_2 = right).


CONDITION TEXT

Pair 1 (tasks 0-4): T68_DISPLAY1's instruction (Q 491, underline tags dropped)
word-for-word, then the table: a header line "| College A | College B", then one line per
attribute in Q's order, "<row label> | <College A> | <College B>". Row labels are Q's; every
cell is the .sav's own value label, which match Q's preload table (Q 195-373) word for word.
The " | " layout is ours. Then T68_1's opening sentences (Q 543), which sat on the screen
with the table before any outcome: "The table allows you to compare colleges. For instance,
College A is [RANKINSERTA] and College B is [RANKINSERTB]. This means College A is
[DOV_COMPARE] ranked when compared to College B.", fills resolved from P_RANK68A/B per Q
521-538 (rank code 5 = Top 25 is the highest, so A > B gives "better"; trailing spaces in
the fills normalised). Q's own wording differs between table ("75-100") and sentence
("ranked between 76th-100th"); both are kept as printed.
Pair 2 (tasks 5-9): the same instruction and the C/D table. T68_DISPLAY2's own sentence (Q
631, "Now we'd like to have you review a second set of college profiles and answer the same
questions about them.") is NOT rendered: it only says where the screen sat and refers to
the first pair (CONVENTIONS, "Sequence signposting"); the instruction it replaces was read
by everyone before pair 1 and is true for pair 2, which is c38xe's treatment of repeated
pairs. The worked-example sentence was shown only with A/B and is not in pair 2.
NOT RENDERED: "Switching topics." (Q 461, shown only when this block was not first in the
omnibus: survey mechanics); the slider headings ("Your Prediction of Annual Tuition and Fees
for College A", which restate the question); the earlier pair (not narrated, as b87sm /
rj3aw / c38xe).


OUTCOMES (10 tasks: five per pair)

Tasks 0-3 / 5-8, in screen order (Q 554-598, 661-704): tuition and fees for the left
college (T68_2A / T68_2C), for the right (T68_4A / T68_4C), financial aid at the left (T68_3A
/ T68_3C), at the right (T68_5A / T68_5C). Q's wording, tags dropped. Vertical sliders, $0
to $100,000+, stopping every $5,000 (Q 561); stored in dollars, 0 .. 100000 in steps of
5,000. Scale 0-100000, 0 "Free" (tuition) / "No aid" (aid), 100000 "$100,000 and more"
(Q 560-561, the slider's own anchors); recode the identity on the 21 slider stops.
Tasks 4 / 9: T68_6A / T68_6C, preference "If you were admitted to both ..., which one would
you prefer to attend, based on the info given to you?", 1 Much Prefer College A (C) .. 6
Much Prefer College B (D). RND_01 reversed the on-screen order of the six options (Q
605-606, recorded); the codes are label-anchored (one column and one label set for both
orders; the preference against the rank difference correlates -0.20 / -0.20 in pair 1 and
-0.26 / -0.19 in pair 2 under RND_01 = 0 / 1, same sign, where a positional coding would
flip it), and the instruction names the two ends, not a screen order: wmsah's treatment.
Missing: 77 DON'T KNOW, 98 SKIPPED ON WEB, 99 REFUSED on the preference; 777777, 999998,
999999 on the sliders. None is in a recode, so all are dropped.
NOT BUILT: T68_1 ("According to the table, which college enrolls more students?"), the
proposal's own "attention check" whose answer is read off the table (CONVENTIONS, "Attention
and recall checks are not outcomes"; 797 rows). T68_7A / T68_7C, open text.


PERSONA

AmeriSpeak Teen profile: AGE, GENDER, RACETHNICITY, INCOME (household), REGION4, HHSIZE,
HOME_TYPE, HOUSING, METRO, INTERNET, PHONESERVICE, and PEDU as `parent_education` (an extra
field: it is the PARENT's highest education, "Parent's 5-level highest eduction", not the
respondent's, so it is not mapped to `education`). No EDUC, MARITAL, EMPLOY, party, ideology
or religion in this teen file. No persona variable carries a missing code in this file
(every label checked; HOME_TYPE 5 "Boat, RV, van, etc" is a real answer and does not
occur).
HHSIZE has no value labels here (2: 19, 3: 79, 4: 158, 5: 141, 6: 403) and is not in the
codebook, but 6 is the panel's TOP CODE, "Six or more persons" (its label in xweq8, 8972k
and bvkfc): against the sum of HH01+HH25+HH612+HH1317+HH18OV, every code 2-5 sums to at
most its own value, while code 6 sums to 7-12+ for 201 of its 403. Rendering "Household
size: 6" would claim exactly six, so code 6 is rewritten to read "6 or more"
(persona_label_rewrite), as rich ruled on 27 Nov 2026 for every AmeriSpeak HHSIZE top code
(CONVENTIONS, "Household size top codes").
AGE holds real ages (no value labels; 13: 100, 14: 144, 15: 160, 16: 229, 17: 167). The
sample is AmeriSpeak Teen, ages 13-17, and rich ruled on 27 Nov 2026 that the SocSci210
rebuild keeps the AmeriSpeak Teen studies with their real ages, so min_respondent_age is 13
(QC rule 20's floor for this recipe only).


JEV (scripts/recipe_prep.py yc2qb --source tess, 2026-11-26)

Accepted: AGE, GENDER, INCOME, RACETHNICITY, HHSIZE (all conf 1.00); every 77/98/99 and
777777/999998/999999 slider code as a non-answer (conf 0.98-1.00).
OVERRULED:
- assignment: Jev answered NONE_OF_THESE (0.58, REVIEW), runner-up RND_01 (0.28). The
  assignment is the 24 preload attribute variables together, which a one-column question
  cannot name; RND_01 is only the preference item's option order (above).
- region: Jev chose REGION4 at 0.37 with REGION9 at 0.46 as runner-up (REVIEW, close call).
  Used REGION4, as every AmeriSpeak recipe here does and the region crosswalk expects.
- "Unranked" on P_RANK68A-D: Jev called it a non-answer (0.30-0.53, REVIEW, disagreeing with
  the regex). It is a real attribute level of the profile (Q 205: "Unranked", described in
  the fill as "unranked (not in top 100)"), not a persona label; kept.
- directive "TESS_68 NOT SHOWN IN FIRST BLOCK" (REVIEW, routing_only 0.21 vs stimulus_text
  0.26): it gates only "Switching topics.", which is survey mechanics and not rendered.
Not judged by Jev (its label cap, 30 of 70 columns): T68_3C .. T68_7C and every persona
column. Read by hand: the C/D outcomes carry the same codes as A/B; no persona label is a
missing code. PEDU was not offered as education by Jev; mapped by hand as above.


UK CHECK

Not a UK-fit study: US colleges, US News rankings, dollar tuition and financial aid, a US
teen sample. Built for the SocSci210 Base set (stage 1), not the UK set.


QC

Held on 26 Nov 2026 because QC rule 20 then failed every age under 16. Released by rich's
ruling of 27 Nov 2026 (teen panels keep their real ages; min_respondent_age: 13 above).
Rebuilt 27 Nov 2026: QC PASS with no warnings (rule 10 skipped as a per-item design),
7,887 rows, 798 participants, 1,543 arms, 10 tasks. Every row re-derived from the .sav by a
separate script: 0 condition mismatches (table cells, header, worked-example sentence and
its absence in pair 2) and 0 response mismatches. Ages 13-17; household size "6 or more"
for 403 respondents.


CHECKED (27 Nov 2026, independent Sonnet checker): teen panel with real ages (min_respondent_age 13, rich 27 Nov 2026); 100 rows rebuilt from the .sav, 0 differences; the worked-example sentence is right on every pair-1 row and absent elsewhere; slider counts equal SocSci210's.


ANSWER KEY

SocSci210 (ss_stim, 26 Nov 2026): 2 "conditions" (the pair) and 2 tasks: tuition and aid,
each pooling both colleges (about 3,150 rows per condition per task), responses in
thousands (0 .. 100). Every row of a condition carries ONE fixed profile pair ("College A
had U.S. News ranking Unranked, ownership Public ...") whatever that respondent was
actually shown, so the manipulation (the drawn profiles) is wrong in almost every row, and
the preference item is not built. Their 6,308 slider rows match our 6,308 (7,887 less the
1,579 preference rows) value for value once their thousands are read as dollars, so the
responses survived; the crosscheck fails only on that structure, and the parquet is
written without it.
"""

PERSONA_MAP = {
    "age": "AGE",
    "gender": "GENDER",
    "ethnicity": "RACETHNICITY",
    "income": "INCOME",
    "region": "REGION4",
    "household_size": "HHSIZE",
    "housing_type": "HOME_TYPE",
    "housing_ownership": "HOUSING",
    "urban_rural": "METRO",
    "internet_access": "INTERNET",
    "phone_service": "PHONESERVICE",
    "parent_education": "PEDU",
}


def build() -> dict[str, Any]:
    return {
        "study_id": "yc2qb",
        "source": "tess",
        "title": "Educational Rankings and Adolescent Perceptions of College Cost (Chu, TESS 068)",
        "data_file": DATA.name,
        "min_respondent_age": 13,
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES,
        "condition": {
            "source_vars": cvars(1),
            "factors": [f"{s}_{side}" for side in "12" for _, _, s in ATTRS],
            "considered_and_rejected": {
                "RND_01": (
                    "reverses the on-screen order of the six preference options (T68_6A/C, "
                    "recorded); codes are label-anchored and the instruction names the ends, "
                    "not an order (see notes)"
                ),
            },
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "response_recode": {1: 1},
        "missing_codes": [77, 98, 99, 777777, 999998, 999999],
        # 6 is the AmeriSpeak top code, six or more (rich, 27 Nov 2026).
        "persona_label_rewrite": {"HHSIZE": {6: "6 or more"}},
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
        print("recipes/yc2qb.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/yc2qb.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
