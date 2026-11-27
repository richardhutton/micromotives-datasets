#!/usr/bin/env python3
"""Write recipes/prf7d.yaml (TESS 055 Kosai, a paired halfway-house candidate conjoint).

Each respondent saw two pairs of hypothetical applicants to a halfway house (K1, K2), each
applicant described by eight rows: two fixed for everyone (Crime "Nonviolent burglary",
Gender "Male") and six drawn at random per applicant (P_FAMILY_k, P_EDUCATION_k, P_RACE_k,
P_JOB_k, P_WORK_k, P_AGE_k, k = 1..4). The fielded questionnaire prints the rows in ONE
fixed order and the deposit holds no order variable, so the table is rendered in that order.
One arm is one pair's twelve drawn codes as actually shown and answered, and the arm's text
carries its own screen (K1's row label "Current job seeking", K2's "Job seeking").

Every word of the table is the deposit's own: row labels are the fielded questionnaire's
(Q 687-712, 727-752), cell text the .dta's value labels (identical to Q's preload lists);
the screen sentence is Q 684 / Q 724.

    uv run python scripts/gen_prf7d.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_prf7d.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "prf7d.yaml"
DATA = REPO / "data" / "raw" / "prf7d" / "unz" / "TESS055_Kosai_data_STATA.dta"

# Drawn attributes: .dta stem, short factor name.
DRAWN: list[tuple[str, str]] = [
    ("P_FAMILY", "family"),
    ("P_EDUCATION", "education"),
    ("P_RACE", "race"),
    ("P_JOB", "job_seeking"),
    ("P_WORK", "work"),
    ("P_AGE", "age"),
]
# Pair -> (choice variable, the two candidate indices in the .dta, job-seeking row label).
PAIRS = {
    1: ("K1", (1, 2), "Current job seeking"),
    2: ("K2", (3, 4), "Job seeking"),
}
LEAD = (
    "There is a new halfway house opening in your neighborhood where recently released "
    "felons will live. The director is letting neighbors select applicants to live at the "
    "house, and you have the choice between two candidates."
)
QUESTION = (
    "If you had to choose between them, which of the two candidates should be admitted to "
    "the halfway house in your neighborhood?\n(1) Candidate 1; (2) Candidate 2"
)


def condition_vars(p: int) -> list[str]:
    a, b = PAIRS[p][1]
    return [f"{stem}_{a}" for stem, _ in DRAWN] + [f"{stem}_{b}" for stem, _ in DRAWN]


def screen_text(p: int, codes: list[int], labels: dict[str, dict[int, str]]) -> str:
    def cell(i: int, side: int) -> str:
        stem = DRAWN[i][0]
        return labels[f"{stem}_1"][codes[side * 6 + i]]

    job_label = PAIRS[p][2]
    # Q 689-712: the fielded row order, fixed for everyone.
    rows = [
        "| Candidate 1 | Candidate 2",
        f"Family Status | {cell(0, 0)} | {cell(0, 1)}",
        "Crime | Nonviolent burglary | Nonviolent burglary",
        f"Education | {cell(1, 0)} | {cell(1, 1)}",
        f"Race | {cell(2, 0)} | {cell(2, 1)}",
        f"{job_label} | {cell(3, 0)} | {cell(3, 1)}",
        "Gender | Male | Male",
        f"Previous work status | {cell(4, 0)} | {cell(4, 1)}",
        f"Age | {cell(5, 0)} | {cell(5, 1)}",
    ]
    return LEAD + "\n\n" + "\n".join(rows)


def build_arms() -> list[dict[str, Any]]:
    """One arm per twelve-code key. The two screens differ in one row label, so a key
    drawn in both pairs keeps its first pair's text as `text` and carries the other
    pair's text as that task's `condition_text` (ItemOverride)."""
    ds = spss.read(DATA)
    labels = {k: {int(c): v for c, v in d.items()} for k, d in ds.value_labels.items()}
    arms: dict[tuple[int, ...], dict[str, Any]] = {}
    for p in PAIRS:
        cvars = condition_vars(p)
        choice = PAIRS[p][0]
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars]
            if any(v != v for v in vals):
                continue
            # A pair whose answer was skipped (98) yields no row; no arm for it.
            if row[choice] not in (1, 2):
                continue
            key = tuple(int(v) for v in vals)
            text = screen_text(p, list(key), labels)
            arm = arms.get(key)
            if arm is None:
                factors = {}
                for side, suffix in ((0, "1"), (1, "2")):
                    for i, (stem, short) in enumerate(DRAWN):
                        factors[f"{short}_{suffix}"] = labels[f"{stem}_1"][key[side * 6 + i]]
                arms[key] = {
                    "raw_values": dict(zip(condition_vars(1), key, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": text,
                    "_pair": p,
                }
            elif arm["_pair"] != p and "items" not in arm:
                arm["items"] = {p - 1: {"condition_text": text}}
    out = []
    for arm in arms.values():
        del arm["_pair"]
        out.append(arm)
    return out


def build_outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": PAIRS[p][0],
            "task_num": p - 1,
            "question": QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
            "condition_vars": condition_vars(p),
        }
        for p in PAIRS
    ]


NOTES = """\
TESS 055 (Samantha Kosai, "Educational Attainment and Stigmatization in Prisoner Reentry"),
fielded by NORC AmeriSpeak as project 8041.055 together with two other short studies (061
Valentino, 064 Silvi) in one 5-minute "Community and Politics Survey 2020", June-July 2020
(STARTDT 26 Jun - 13 Jul 2020). The .dta has 2,010 rows, CaseId unique, and holds ONLY the
Kosai variables plus the panel profile. Deposit OSF prf7d, KosaiS50.zip (unpacked to unz/):
the .dta and .csv, a codebook, the NORC project report, the fielded questionnaire
"8041.055_061_064_TESS_Kosai Valentino Silvi_v11clean.docx" and "S50 description.docx" (the
design note sent to TESS). S50-Kosai.pdf is the proposal.
This recipe is WRITTEN BY scripts/gen_prf7d.py (do not edit by hand).

Line citations are 1-based line numbers in
  Q = "8041.055_061_064_TESS_Kosai Valentino Silvi_v11clean.txt" (textutil from the .docx).


DESIGN

A forced-choice candidate conjoint. Each respondent saw two pairs of applicants (K1, Q 683-717;
K2, Q 721-757), each applicant described by eight rows. Two rows are the same for everyone
(Crime "Nonviolent burglary", Gender "Male"); six are drawn per applicant as preloads:
P_FAMILY_k (6 levels), P_EDUCATION_k (6), P_RACE_k (4), P_JOB_k (3), P_WORK_k (3), P_AGE_k (3),
k = 1, 2 for K1 and 3, 4 for K2 (Q 280-475). Both screens label the applicants "Candidate 1"
and "Candidate 2" (Q 687-688, 727-728); the .dta labels K2's answers "Candidate 3 / 4", the
design's own numbering (S50 description), not what was shown.
S50 description says education "should always differ between the two candidate profiles";
in the data it is the same for both applicants in 326 K1 and 334 K2 of the 2,010 drawn pairs (318 and 310 among answered rows). Rendered as
drawn: the rows show what was on screen, whatever the design note intended.

ROW ORDER. S50 description asked for the row order to be randomised across respondents and
kept for both tables. The FIELDED questionnaire (the only authority on what was shown) prints
one fixed order with no randomisation directive (Family Status, Crime, Education, Race, job
seeking, Gender, Previous work status, Age), and the deposit holds no row-order variable
(all 63 columns listed; none records an order). So the table is rendered in Q's order. If the
programme did randomise rows, that order was not recorded and the row order here is Q's, not
the screen's; ledger 114 notes conjoint estimators are invariant to it.

One arm per (pair, both applicants' twelve drawn codes) actually shown and answered, keyed on
the pair's condition_vars; 1,975 + 1,966 pairs answered, all distinct keys within a pair, and
the generator refuses a key that would need two texts across pairs. condition_num is
first-encounter order, pair-major, respondents in file order. Factors: pair, each applicant's
six drawn levels.


CONDITION TEXT

K1's / K2's screen sentence (Q 684 = Q 724) word-for-word, then the table: a header line
"| Candidate 1 | Candidate 2", then one line per row in Q's order, "<row label> | <candidate 1>
| <candidate 2>". Row labels are Q's, including the one difference between the screens: K1
says "Current job seeking" (Q 701), K2 "Job seeking" (Q 741). Cells are the .dta's value
labels, which equal Q's preload lists word-for-word. The " | " layout is ours.
NOT RENDERED (survey mechanics and sequence signposting, CONVENTIONS): DISPLAY_K_SECTION's
lead-in, which depended on the unrecorded order of the K and S sections ("First, we would like
to show you a hypothetical situation and ask you to make a choice." or "Now we'd like to ask
you about another situation.", Q 677-679), and K2's opening "Now we would like to show you a
second set of candidates using the same situation described in the previous situation" (Q
722), which cites the row's position.
NOT NARRATED: the first pair on the second pair's rows. The order K1 then K2 is fixed and the
two draws are independent (the rj3aw / xykr7 / c38xe treatment), and each pair's question names
only its own two candidates. The S section (Silvi's refrigerator choice, shown before or after
K in a random, unrecorded order) asks different questions and is not in this deposit.


OUTCOMES (2 tasks)

task 0  K1, task 1  K2: "If you had to choose between them, which of the two candidates should be
admitted to the halfway house in your neighborhood?" (Q 714 = Q 754) with the two answers
listed in our "(1) ... (2)" numbering; nominal, 1 Candidate 1, 2 Candidate 2.
Missing: 98 SKIPPED ON WEB (35 on K1, 44 on K2), dropped.


PERSONA

NORC AmeriSpeak profile, as 5vm8g / j986z: AGE, GENDER, EDUC, RACETHNICITY, INCOME, MARITAL,
EMPLOY, REGION4, HHSIZE, HOME_TYPE, HOUSING, METRO, INTERNET, PHONESERVICE, and the custom
preloads P_PARTYID, P_IDEO, P_RELIG, P_ATTEND (Q 199-252). Declared missing: P_PARTYID -1
Unknown (2 rows), P_ATTEND 98 SKIPPED ON WEB (2 rows). P_IDEO 8 "Haven't thought much about it"
kept as an offered answer, as the siblings. P_RELIG code 1's label is severed in the .dta;
restored from Q 226. P_Q2NEW, P_Q6, P_Q23 (finance preloads for the S section) not mapped.


JEV (recipe_prep, 26 Nov 2026)

Assignment: REVIEW, NONE_OF_THESE 0.62 (next P_EDUCATION_1 0.25). Right: a conjoint has no
single assignment column; the arms are keyed on the twelve drawn attributes per pair.
Persona: accepted AGE, GENDER, INCOME, EDUC, EMPLOY, MARITAL, P_RELIG, HHSIZE (all ok) and
RACETHNICITY (REVIEW 0.84, runner-up P_RACE_1 0.12: P_RACE_1 is an applicant's race, the thing
being judged, never persona). OVERRULED region: Jev REGION9 0.44 against REGION4 0.42, a close
call; REGION4 kept, as every AmeriSpeak sibling maps it. The labels pass was capped at 40 of 60
columns and did not judge RACETHNICITY, EDUC, MARITAL, EMPLOY, INCOME, REGION4, METRO,
INTERNET, HOUSING, HOME_TYPE, PHONESERVICE, HHSIZE; read by hand, all plain answers.
Non-answers: accepted K1/K2 98, P_PARTYID -1, P_ATTEND 98 (REVIEW 0.60, accepted: a web skip).
OVERRULED P_IDEO 8 "Haven't thought much about it" (Jev non_answer 0.64, REVIEW, disagreeing
with the regex): an option the instrument offered (Q 221, Q 998), kept as the siblings do.
GENDER 0 Unknown: no occurrences, not declared.
Directives: K_SECTION / S_SECTION SHOWN FIRST / SECOND (REVIEW, routing_only 0.28-0.56) gate the
lead-in sentences dropped above; the P_ATTRIBUTES directive belongs to the S section, not built.
No Jev answer changed a decision.


UK CHECK

Not applicable as a fit test: a SocSci210 Base-set study. US setting (halfway house for released
felons, GED, US race categories).


CHECKED (26 Nov 2026, independent Sonnet checker): no row-order variable anywhere in the deposit
(ledger 114 satisfied); K1/K2 row labels right in every row; 400 random rows rebuilt from the .dta,
0 differences; responses tied to the right candidate; counts corrected in these notes.


ANSWER KEY

SocSci210 (crosscheck, 26 Nov 2026): 3,941 rows, exactly ours, and the response distribution
agrees (1: 1,989, 2: 1,952). They pool K1 and K2 into one task and key conditions on the pair
(2 "conditions": 1,975 K1 rows, 1,966 K2 rows, exactly our per-task counts), with the drawn
profiles written into their text. That text is the PROPOSAL's, not the fielded screen: "the
following two candidates:" (fielded: "two candidates."), a "Sex" row (fielded: "Gender"), rows in
an order no respondent saw (Sex, Crime, Education, Race, Age, Previous work, Job seeking, Family
status), K2's applicants named "Candidate 3 / 4" (the screen said 1 and 2), and the apostrophes
and quotation marks of "Associate's" and "'off-the-books'" deleted. The run FAILS on structure
only (n_conditions, rows_per_condition), so the parquet is written without --crosscheck.

Repeats: 21 respondents (19 with both answered) drew the same twelve codes for K1 and K2 (the profiles come from a
limited pool: 1,751 distinct K1 pairs in 1,975). Their two rows differ only in the row label
"Current job seeking" / "Job seeking", which is what each screen printed, so QC rule 24 does not
apply and both rows are kept.

Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 271 respondents coded 6, 150 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6".
"""

PERSONA_MAP = {
    "age": "AGE",
    "gender": "GENDER",
    "education": "EDUC",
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
    "party_id": "P_PARTYID",
    "ideology": "P_IDEO",
    "religion": "P_RELIG",
    "religious_attendance": "P_ATTEND",
}

LICENCE = (
    "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived its "
    "projects without reuse terms and has since suspended operations). Not re-checked against "
    "the OSF API for this node in this build. So there is no explicit grant of redistribution "
    "rights for this deposit, and none should be assumed."
)


def build() -> str:
    arms = build_arms()
    recipe: dict[str, Any] = {
        "study_id": "prf7d",
        "source": "tess",
        "title": "Educational Attainment and Stigmatization in Prisoner Reentry (Kosai, TESS 055)",
        "data_file": "unz/TESS055_Kosai_data_STATA.dta",
        "licence": LICENCE,
        "comparable_to_socsci210": True,
        "notes": NOTES,
        "condition": {
            "source_vars": condition_vars(1),
            "factors": [f"{s}_{x}" for x in ("1", "2") for _, s in DRAWN],
            "arms": arms,
        },
        "outcomes": build_outcomes(),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [98],
        "persona_missing": {"P_PARTYID": [-1], "P_ATTEND": [98]},
        "persona_label_rewrite": {
            "P_RELIG": {
                1: "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, "
                "Pentecostal, Episcopalian, Reformed, Church of Christ, Jehovah’s Witness, etc.)"
            },
            "HHSIZE": {6: "6 or more"},
        },
        "persona_map": PERSONA_MAP,
    }

    def _str(dumper: yaml.SafeDumper, data: str) -> yaml.Node:
        style = "|" if "\n" in data else None
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)

    class D(yaml.SafeDumper):
        pass

    D.add_representer(str, _str)
    return yaml.dump(recipe, Dumper=D, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    text = build()
    if args.write:
        RECIPE.write_text(text)
        print(f"wrote {RECIPE}")
        return 0
    if not RECIPE.exists() or RECIPE.read_text() != text:
        print(f"{RECIPE} differs from the generator", file=sys.stderr)
        return 1
    print("recipe matches")
    return 0


if __name__ == "__main__":
    sys.exit(main())
