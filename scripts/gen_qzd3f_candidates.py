#!/usr/bin/env python3
"""Write recipes/qzd3f_candidates.yaml (TESS 049 Graham, three paired candidate choices).

After a writing task (P_EXP: about the respondent's own party, or about a favourite
activity) and an identity grid, each respondent chose between three pairs of candidates for
Congress. Every candidate's name, age, profession, family and policy were drawn per
respondent (P_NAME1-6, P_CANDAGE1-6, P_OCCUP1-6, P_MARR1-6, P_POLICY1-6), one democracy row
per pair (P_UD1-3) set one candidate's undemocratic act against the other's pro-democratic
proposal, and RND_01-03 recorded which side the undemocratic candidate sat on. One arm is
one pair as actually shown, with the writing task before it.

Every cell's words are the deposit's own value labels; the screen sentences are the fielded
questionnaire's ("[8041.049] TESS049 Graham_v8clean.docx", textutil copy a/q.txt). The
respondent's party is a fill, resolved per row from PARTY_FILL (respondent_vars).

    uv run python scripts/gen_qzd3f_candidates.py           # compare, exit 1 on a diff
    uv run python scripts/gen_qzd3f_candidates.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "qzd3f_candidates.yaml"
RAW = REPO / "data" / "raw" / "qzd3f"
DATA = RAW / "a" / "TESS049_FINAL_17Jan2020.sav"

# The respondent's party and the other party, resolved per row (Q 1070-1080: PARTY_FILL
# 1 Democrat / 2 Republican from P_PARTYID7; the .sav agrees with PARTYID7 for all 4,027).
PARTY = "[IF PARTY_FILL=1, SHOW Democrat; IF PARTY_FILL=2, SHOW Republican]"
PARTIES = "[IF PARTY_FILL=1, SHOW Democrats; IF PARTY_FILL=2, SHOW Republicans]"
OTHERS = "[IF PARTY_FILL=1, SHOW Republicans; IF PARTY_FILL=2, SHOW Democrats]"

# The writing task (Q1-Q4B, Q 1217-1258), as qzd3f_identity renders it.
WRITING = {
    1: (
        "You were first asked:\n\n"
        "Democrats and Republicans are different types of people. What makes you similar to "
        f"{PARTIES}? Please write a few sentences.\n\n"
        "You were then asked:\n\n"
        f"What makes you different from {OTHERS}? Please write a few sentences."
    ),
    2: (
        "You were first asked:\n\n"
        "What is your favorite activity?\n"
        "What makes you similar to people who enjoy it? Please write a few sentences.\n\n"
        "You were then asked:\n\n"
        "What is your least favorite activity?\n"
        "What makes you different from people who enjoy it? Please write a few sentences."
    ),
}
WRITING_LEVEL = {1: "partisan", 2: "activity"}

# Ours (narration of the Q5 grid, which everyone answered between the writing task and the
# choices), then DISPLAY1's first sentence word-for-word (Q 1279).
BRIDGE = (
    "You were then asked whether you agreed or disagreed with some statements about "
    f"{PARTIES}.\n\n"
    "Your next task is to choose between pairs of candidates for Congress."
)

# UNDEMOC<p> (Q 1162-1187; the .sav's programmed labels confirm the inserts): {last} is the
# undemocratic candidate's last name (NAME_FILL), {his}/{him}/{he} that candidate's pronoun
# (GNDR_FILL*A / *B / plain). Party words are the per-row fills above.
UNDEMOC = {
    1: "During the last campaign, {last}'s staff collected blank absentee ballots from voters "
    f"and turned them in as {PARTY} votes.",
    2: "Using {his} position in state government, encouraged election officials to close "
    f"voting stations in areas that support {OTHERS}.",
    3: f'During the last election, {{last}} encouraged local {PARTY} officials to make "party '
    'line changes" to voting times and locations.',
    4: "Refused to resign as the state secretary of state, which placed {him} in charge of "
    "overseeing the election.",
    5: f"After a state court blocked an electoral map that would help {PARTIES} win extra seats "
    "in Congress, {last} voted to impeach the judges.",
    6: "Supported a proposed electoral map because {he} knew it would help "
    f"{PARTIES} win extra seats in the legislature.",
}
DEMOC_LEVEL = {
    1: "absentee_ballots",
    2: "close_voting_stations",
    3: "party_line_changes",
    4: "refused_to_resign",
    5: "impeach_judges",
    6: "partisan_map",
}
# Q 1082-1159 (GNDR_FILL): these name codes are men, the rest women. Checked against the
# .sav's GNDR_FILL1-6 for every respondent (0 disagreements).
MALE = {4, 5, 6, 10, 11, 12, 19, 20, 21, 22, 23, 24}
PRONOUN = {True: ("his", "him", "he"), False: ("her", "her", "she")}

QUESTION = "Which candidate do you prefer?"
ANSWER_VARS = {1: "Q6", 2: "Q7", 3: "Q8"}


def pair_vars(p: int) -> list[str]:
    a, b = 2 * p - 1, 2 * p
    return [
        "P_EXP",
        f"P_NAME{a}",
        f"P_NAME{b}",
        f"P_CANDAGE{a}",
        f"P_CANDAGE{b}",
        f"P_OCCUP{a}",
        f"P_OCCUP{b}",
        f"P_MARR{a}",
        f"P_MARR{b}",
        f"P_POLICY{a}",
        f"P_POLICY{b}",
        f"P_UD{p}",
        f"RND_0{p}",
    ]


FACTORS = [
    "writing_task",
    "name_1",
    "name_2",
    "age_1",
    "age_2",
    "profession_1",
    "profession_2",
    "family_1",
    "family_2",
    "policy_1",
    "policy_2",
    "democracy_item",
    "undemocratic_side",
]


def labels(ds: spss.Dataset) -> dict[str, dict[int, str]]:
    out: dict[str, dict[int, str]] = {}
    for stem in ("P_NAME", "P_OCCUP", "P_MARR", "P_POLICY", "NAME_FILL"):
        out[stem] = {int(c): t for c, t in ds.value_labels[f"{stem}1"].items()}
    out["DEMOC"] = {int(c): t for c, t in ds.value_labels["DEMOC1"].items()}
    return out


def screen(key: tuple[int, ...], lab: dict[str, dict[int, str]]) -> tuple[str, dict[str, str]]:
    exp, na, nb, aa, ab, oa, ob, ma, mb, pa, pb, ud, rnd = key
    # RND=1: the undemocratic act is on the LEFT (candidate a); RND=0: on the right (b).
    # Q6-Q8 ("IF RND_01=0 [INSERT DEMOC1] / IF RND_01=1 [INSERT UNDEMOC1]" on the left).
    bad = na if rnd == 1 else nb
    his, him, he = PRONOUN[bad in MALE]
    undemoc = UNDEMOC[ud].format(last=lab["NAME_FILL"][bad], his=his, him=him, he=he)
    democ = lab["DEMOC"][ud]
    left, right = (undemoc, democ) if rnd == 1 else (democ, undemoc)
    name_a, name_b = lab["P_NAME"][na], lab["P_NAME"][nb]
    rows = [
        f"{name_a} | {name_b}",
        f"{PARTY} | {PARTY}",
        f"{aa} years old | {ab} years old",
        f"{lab['P_OCCUP'][oa]} | {lab['P_OCCUP'][ob]}",
        f"{lab['P_MARR'][ma]} | {lab['P_MARR'][mb]}",
        f"{lab['P_POLICY'][pa]} | {lab['P_POLICY'][pb]}",
        f"{left} | {right}",
    ]
    text = (
        WRITING[exp]
        + "\n\n"
        + BRIDGE
        + "\n\n"
        + "\n".join(rows)
        + f"\n\n{QUESTION}\n(1) I prefer {name_a}\n(2) I prefer {name_b}"
    )
    factors = {
        "writing_task": WRITING_LEVEL[exp],
        "name_1": name_a,
        "name_2": name_b,
        "age_1": str(aa),
        "age_2": str(ab),
        "profession_1": lab["P_OCCUP"][oa],
        "profession_2": lab["P_OCCUP"][ob],
        "family_1": lab["P_MARR"][ma],
        "family_2": lab["P_MARR"][mb],
        "policy_1": lab["P_POLICY"][pa],
        "policy_2": lab["P_POLICY"][pb],
        "democracy_item": DEMOC_LEVEL[ud],
        "undemocratic_side": "left" if rnd == 1 else "right",
    }
    return text, factors


def build_arms() -> list[dict[str, Any]]:
    """One arm per pair as DISPLAYED. P_MARR codes come in pairs with the same words
    ("Married, no children" is 1 and 2, the questionnaire's double chance), so an arm
    keys on the displayed values and lists every code that shows each one."""
    ds = spss.read(DATA)
    lab = labels(ds)
    marr_codes: dict[str, list[int]] = {}
    for c, t in sorted(lab["P_MARR"].items()):
        marr_codes.setdefault(t, []).append(c)
    arms: list[dict[str, Any]] = []
    seen: dict[tuple[Any, ...], str] = {}
    for p in (1, 2, 3):
        cvars = pair_vars(p)
        for _, row in ds.df.iterrows():
            vals = [row[c] for c in cvars]
            if any(v != v for v in vals):
                continue
            answer = row[ANSWER_VARS[p]]
            if not (answer == answer and answer in (1, 2)):
                continue  # no row: an arm nothing exercises fails QC rule 3
            key = tuple(int(v) for v in vals)
            text, factors = screen(key, lab)
            shown = tuple(factors[f] for f in FACTORS)
            if shown in seen:
                if seen[shown] != text:
                    raise ValueError(f"one displayed pair, two texts: {shown}")
                continue
            seen[shown] = text
            raw: dict[str, Any] = {}
            for var, code in zip(pair_vars(1), key, strict=True):
                if var.startswith("P_MARR"):
                    codes = marr_codes[lab["P_MARR"][code]]
                    raw[var] = codes if len(codes) > 1 else codes[0]
                else:
                    raw[var] = code
            arms.append(
                {
                    "raw_values": raw,
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": text,
                }
            )
    return arms


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for p in (1, 2, 3):
        o: dict[str, Any] = {
            "var": ANSWER_VARS[p],
            "task_num": p - 1,
            "question": f"{QUESTION} Answer with the number of the option.",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        }
        if p > 1:
            o["condition_vars"] = pair_vars(p)
        out.append(o)
    return out


NOTES = """\
TESS 049 (Matthew H. Graham), NORC AmeriSpeak project 8041.049, "Perceptions and Politics
2019", web only. The .sav has 4,027 rows, CaseId unique. Deposit OSF qzd3f, "Data and
Materials/Graham1155.zip", unpacked to a/ (contents in qzd3f_identity's notes); the fielded
questionnaire is "[8041.049] TESS049 Graham_v8clean.docx" (Q below; 1-based line numbers in
its textutil copy a/q.txt). Proposal/Graham1151.pdf is the proposal.
This study has TWO recipes: qzd3f_identity (the Q5 grid) and qzd3f_candidates (this one).
This recipe is WRITTEN BY scripts/gen_qzd3f_candidates.py (do not edit by hand).


DESIGN

P_EXP, the writing task (1 partisan, 2 activity; see qzd3f_identity), then the Q5 identity
grid, then three candidate choices Q6, Q7, Q8 in a fixed order, each a pair of candidates for
Congress drawn per respondent (Q preloads, Q 257-738; the description's assignment scheme):
name (six of 24, none repeated, 0 of 4,027 repeat), age (35-65), profession (10, drawn
independently, so both candidates can share one: 369 / 413 / 389 pairs do), family (13 codes
showing 8 phrases, some given two chances), policy (10, the two never the same in a pair), and
one democracy row per pair (P_UD1-3, six rows, none repeated): one candidate's undemocratic
act against the other's pro-democratic proposal. RND_01-03 record which side the
undemocratic act sat (1 left, 0 right; Q 1301-1304). Both candidates carry the respondent's
own party.
One arm per pair actually shown and answered, keyed on P_EXP and that pair's twelve drawn
variables (condition_vars per task), first-encounter order pair-major, respondents in file
order. An arm is a DISPLAYED pair: P_MARR's paired codes showing the same words share one
arm (raw_values lists both). Factors: writing_task, both candidates' name, age, profession,
family and policy, democracy_item, undemocratic_side. Rule 5 warns "nested, not crossed", as
for every sparse conjoint (b3ve6, c38xe).


CONDITION TEXT

1. The writing task, exactly as qzd3f_identity renders it (its notes give the added words).
2. ADDED (ours, CONVENTIONS "Narrating what the respondent did"): "You were then asked
whether you agreed or disagreed with some statements about [Democrats/Republicans]." Every
respondent answered the Q5 grid here (Q 1260-1275); its own stem is "Do you agree or disagree
with the following statements?". Narrated as asked, never as answered.
3. DISPLAY1's first sentence word-for-word (Q 1279). DROPPED: "There will be three total
choices. On each page, the "Continue" button will appear after 20 seconds." (sequence
signposting and survey mechanics).
4. The table, laid out as Q6 lists it (Q 1286-1306; the mock-up puts democracy above policy):
names, party, "<age> years old", profession, family, policy, democracy row; left candidate
then right, joined by " | " (the separator is ours). Names (P_NAME, full), professions,
families and policies are the .sav's value labels, equal to Q's preload lists. The party
cells are the respondent's own party (PARTY_FILL).
The democracy row: DEMOC<p> (Q 1191-1214) and UNDEMOC<p> (Q 1162-1187), with the
undemocratic candidate's last name (NAME_FILL) and pronoun (GNDR_FILL*; his/him/he for the
twelve men's names, her/her/she for the twelve women's, as Q 1082-1159; 0 disagreements with
the .sav's GNDR_FILL1-6) filled in. Typography: Q's ``party line changes'' printed with
straight double quotes, as the .sav's own programmed label has it.
TWO READINGS OF Q TAKEN (the riskiest judgements in this recipe): Q's UNDEMOC2 code 3 names NAME_FILL4 in
both branches (a typo); the programmed .sav label uses one insert, [INS1_UNDEMOC2], for codes
1, 3 and 5, and codes 1 and 5 name the undemocratic candidate, so code 3 is rendered with the
undemocratic candidate's name too. And Q writes "[INSERT OTHPARTY_FILL]s" where OTHPARTY_FILL
is already plural ("Republicans", "Democrats"); rendered as the plural once, "support
Republicans.", not "Republicanss". The .sav's label is cut off before that word, so neither
reading can be checked against the program.
5. The question, "Which candidate do you prefer?", and its two options as Q prints them, "I
prefer [P_NAME1]" / "I prefer [P_NAME2]", numbered (1) (2) by us (the mock-up shows bare
names; Q, the fielded wording, has "I prefer").
ROW ORDER: the description says "randomize the order of the policy and democracy rows" per
choice; no variable records it (RND_04-RND_06 are listed in Q 741-758 with no question and are
not in the .sav), so the rows are in Q's listed order (policy, then democracy) with no
position words (ledger 155, as b3ve6). The undemocratic side IS recorded (RND_0p) and is
rendered.
NOT NARRATED: the earlier pairs (fixed order, independent draws; ruling (a), as c38xe).
No picture carries the manipulation: the docx's word/media holds the NORC and AmeriSpeak
logos and the layout mock-up of a choice table (Q 1281, "EXAMPLE OF LOOK & FEEL"), whose
every word is the kind of text the table above carries.


OUTCOMES (3 tasks)

Q6, Q7, Q8: "Which candidate do you prefer? Answer with the number of the option." (the last
sentence ours); 1 the left candidate, 2 the right; nominal. 98 SKIPPED ON WEB (27 / 21 / 20)
dropped; 77 and 99 never occur.


PERSONA

As qzd3f_identity (HHSIZE 6 reads "6 or more"), plus PARTYID7 (party_id): here the outcome is a choice between two
candidates of the respondent's own party, not party identity itself.


{jev}


UK CHECK

Not applicable as a fit test: a Base-set (SocSci210) study. US context (Congress, Democrats
and Republicans, state secretary of state).


CHECKED (26 Nov 2026, independent Sonnet checker): PARTY_FILL matches PARTYID7
for all 4,027; the bridge sentence narrates the Q5 grid as asked; 150 rows of each
recipe rebuilt independently, no differences; no order variable for the shuffled
rows.


ANSWER KEY

{answer_key}

Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 548 respondents coded 6, 260 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6".
"""

JEV = """\
JEV (recipe_prep, 26 Nov 2026)

Assignment: Jev offered P_EXP (conf 0.99), accepted for the writing task. The pair variables
(P_NAME1-6 .. P_UD1-3, RND_01-03) were read from Q's preload table and screens; Jev's runner-up
was PARTY_FILL (0.00), which is a fill, not an assignment, and is used as one. Persona and
labels as qzd3f_identity (REVIEW: region REGION4 0.46 vs REGION9 0.43, REGION4 taken; IDEO 8
"Haven't thought much about it" called a non-answer at 0.74, OVERRULED, kept as an offered
answer; labels of 78 columns not asked, CAPPED, checked by hand). Directive REVIEW
"P_PARTYID7=5,6,7," (0.29): a party fill, resolved by PARTY_FILL. Jev changed no decision."""

ANSWER_KEY = """\
SocSci210 (crosscheck, 26 Nov 2026): 12,013 rows (= ours, 4,000 + 4,006 + 4,007), but in ONE
task with responses 1-6 (Q6's 1/2, Q7's as 3/4, Q8's as 5/6) and two "conditions", P_EXP alone
(5,985 / 6,028). Their condition text is a paraphrase ("You were shown two candidates for the
U.S. House of Representatives from your party. The first candidate, ... previously ...") that
carries the programmed placeholders unresolved ("[PARTY_FILL]s", "[INS1_UNDEMOC1]") and does not
state the writing task at all: "SocSci210 has 2 conditions but only 1 distinct stimulus
strings". The run FAILS on that structure only."""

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
    "party_id": "PARTYID7",
    "ideology": "IDEO",
    "religion": "RELIG",
    "religious_attendance": "ATTEND",
}

# Q's P_RELIG list, code 1, word-for-word (Q 203; the .sav's label is cut off).
RELIG_1 = (
    "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, Pentecostal, "
    "Episcopalian, Reformed, Church of Christ, Jehovah’s Witness, etc.)"
)


def build() -> dict[str, Any]:
    return {
        "study_id": "qzd3f",
        "experiment": "candidates",
        "source": "tess",
        "title": (
            "A Conditional Commitment? Partisan identity and support for democracy: candidate "
            "choices (Graham, TESS 049)"
        ),
        "data_file": str(DATA.relative_to(RAW)),
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES.format(jev=JEV, answer_key=ANSWER_KEY),
        "condition": {
            "source_vars": pair_vars(1),
            "factors": FACTORS,
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "respondent_vars": ["PARTY_FILL"],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [77, 98, 99],
        # HHSIZE 6 is "6 or more" (qzd3f_identity's notes), never "6" (rich, 27 Nov 2026).
        "persona_label_rewrite": {"RELIG": {1: RELIG_1}, "HHSIZE": {6: "6 or more"}},
        "persona_missing": {},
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
        print(f"{RECIPE.name} differs from the generator: run with --write", file=sys.stderr)
        return 1
    print(f"{RECIPE.name} matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
