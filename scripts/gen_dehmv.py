#!/usr/bin/env python3
"""Write recipes/dehmv_words_pair{1..6}.yaml (TESS3 223 Abrajano, WORDS version) from the deposit.

TESS3 223 randomised respondents to a "pictures" or a "words" version (XTESS223) of a six-pair
city-council candidate choice. In the pictures version each candidate's race is carried by a
photograph; that half goes to the image list and is NOT built here. In the words version the
table states race in a "Race / Ethnicity" row, so every word on screen is recoverable: names,
attribute levels and race are recorded per candidate, the race row's position per respondent,
each pair's left/right placement, and the order of the six pairs.

The pair order was randomised and recorded (Q1_Q6_ORDER_Qk), but whether Qk's value is pair k's
position or the pair shown at position k cannot be settled from the deposit, so the order is
treated as unrecorded (ledger 155): each row is the intro and its own pair's table only, with no
position words and no earlier pairs. One recipe per pair (task Qk). An arm is one own-pair draw:
the race row, which candidate sits left, which is White, and the two names.

    uv run python scripts/gen_dehmv.py           # compare with the recipes, exit 1 on a diff
    uv run python scripts/gen_dehmv.py --write   # rewrite the recipes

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
DATA = REPO / "data" / "raw" / "dehmv" / "unz" / "TESS223_Abrajano_Client.sav"
WORDS = 2
PAIRS = range(1, 7)
# Q 86-100: the attribute rows after "Candidate", in order, with Race / Ethnicity inserted at
# the recorded row (CANDIDATE_ETHNICITY_ROW_INSERT, rows 2-5 counting "Candidate" as row 1).
ATTRS = [
    ("Military Service", "MILITARYSERVICE"),
    ("Education", "EDUCATION"),
    ("Political Party", "POLITICALPARTY"),
    ("Other Information", "OTHERINFO"),
]
INTRO = (
    "Most elections in the United States are contested by a Democratic candidate and a "
    "Republican candidate. However, in some elections, particularly for local government "
    "offices, the two leading candidates sometimes belong to the same political party. You will "
    "be asked on the next screens to compare two candidates of the same political party who are "
    "running for seats on a city council (the local legislature that governs the city). We want "
    "to know which candidate you think you would prefer, if you were voting in this election."
)
LEAD = "The following candidates are running for City Council:"
QUESTION = (
    "If you were voting in this election for city council, which candidate do you think you'd "
    "vote for?"
)


def labels_of(ds: spss.Dataset) -> dict[str, dict[int, str]]:
    return {k: {int(c): v for c, v in d.items()} for k, d in ds.value_labels.items()}


def pair_state(row: Any, k: int) -> dict[str, Any]:
    p = f"Q{k}_CANDIDATE"
    a_pos, b_pos = int(row[f"{p}A_POSITION"]), int(row[f"{p}B_POSITION"])
    a_eth, b_eth = int(row[f"{p}A_ETHNICITY"]), int(row[f"{p}B_ETHNICITY"])
    if {a_pos, b_pos} != {1, 2} or {a_eth, b_eth} != {1, 2}:
        raise ValueError(f"pair {k}: positions {a_pos},{b_pos} ethnicities {a_eth},{b_eth}")
    return {
        "a_left": a_pos == 1,
        "eth": {"A": a_eth, "B": b_eth},
        "name": {"A": int(row[f"{p}A_NAME"]), "B": int(row[f"{p}B_NAME"])},
        "attr": {s: {col: int(row[f"{p}{s}_{col}"]) for _, col in ATTRS} for s in "AB"},
    }


def table(k: int, st: dict[str, Any], race_row: int, lab: dict[str, dict[int, str]]) -> str:
    sides = ["A", "B"] if st["a_left"] else ["B", "A"]

    def cells(fn: Any) -> str:
        return " | ".join(fn(s) for s in sides)

    rows = [
        f"Candidate | {cells(lambda s: lab['Q1_CANDIDATEA_NAME'][st['name'][s]])}",
    ]
    for label, col in ATTRS:
        rows.append(
            f"{label} | {cells(lambda s, c=col: lab[f'Q1_CANDIDATEA_{c}'][st['attr'][s][c]])}"
        )
    race = f"Race / Ethnicity | {cells(lambda s: lab['Q1_CANDIDATEA_ETHNICITY'][st['eth'][s]])}"
    rows.insert(race_row - 1, race)
    return LEAD + "\n" + "\n".join(rows)


def source_vars(own: int) -> list[str]:
    p = f"Q{own}_CANDIDATE"
    return [
        "XTESS223",
        "CANDIDATE_ETHNICITY_ROW_INSERT",
        f"{p}A_POSITION",
        f"{p}A_ETHNICITY",
        f"{p}A_NAME",
        f"{p}B_NAME",
    ]


def build_arms(own: int) -> list[dict[str, Any]]:
    ds = spss.read(DATA)
    lab = labels_of(ds)
    race_rows = {c: int(v) for c, v in lab["CANDIDATE_ETHNICITY_ROW_INSERT"].items()}
    svars = source_vars(own)
    by_key: dict[tuple[int, ...], dict[str, Any]] = {}
    for _, row in ds.df.iterrows():
        if int(row["XTESS223"]) != WORDS:
            continue
        if int(row[f"Q{own}"]) not in (1, 2):
            continue  # Refused (-1): no row, so no arm
        key = tuple(int(row[v]) for v in svars)
        st = pair_state(row, own)
        race_row = race_rows[int(row["CANDIDATE_ETHNICITY_ROW_INSERT"])]
        text = table(own, st, race_row, lab)
        question = (
            f"{QUESTION}\n(1) {lab['Q1_CANDIDATEA_NAME'][st['name']['A']]}; "
            f"(2) {lab['Q1_CANDIDATEA_NAME'][st['name']['B']]}"
        )
        factors = {
            "race_row": str(race_row),
            "candidate_a_side": "left" if st["a_left"] else "right",
            "candidate_a_race": lab["Q1_CANDIDATEA_ETHNICITY"][st["eth"]["A"]],
            "candidate_a_name": lab["Q1_CANDIDATEA_NAME"][st["name"]["A"]],
            "candidate_b_name": lab["Q1_CANDIDATEA_NAME"][st["name"]["B"]],
        }
        hit = by_key.get(key)
        if hit is None:
            by_key[key] = {"text": text, "factors": factors, "question": question}
        elif hit["text"] != text or hit["question"] != question:
            raise ValueError(f"one key, two texts (pair {own}): {key}")
    texts = [a["text"] for a in by_key.values()]
    if len(set(texts)) != len(texts):
        raise ValueError(f"pair {own}: two keys render one text")
    arms = sorted(by_key.items(), key=lambda kv: kv[0])
    return [
        {
            "raw_values": dict(zip(svars, key, strict=True)),
            "condition_num": i,
            "factors": a["factors"],
            "text": a["text"],
            "items": {0: {"outcome_question": a["question"]}},
        }
        for i, (key, a) in enumerate(arms)
    ]


NOTES_FULL = """\
TESS3 223 (Marisa Abrajano, with Christopher Elmendorf as the consent form's contact), GfK
KnowledgePanel, fielded 16-22 August 2016 (Q 6-7). The .sav has 1,617 rows, CaseID unique; every
respondent is White, non-Hispanic (PPETHM = 1 for all 1,617). Deposit OSF dehmv, Abrajano713.zip
(unpacked to unz/): the .sav, the fielded questionnaire "TESS3 - 223
Abrajano_Questionnaire_v3final.docx", the response-rate report and GfK's methodology note.
Abrajano713.pdf is the proposal.
These recipes are WRITTEN BY scripts/gen_dehmv.py (do not edit by hand; run it without --write
to compare). The words version is six recipes, dehmv_words_pair1 .. pair6, one per candidate
pair (Q1 .. Q6); these notes are the full account and the other five point here.

Line citations are 1-based line numbers in
  Q = "TESS3 - 223 Abrajano_Questionnaire_v3final.txt" (textutil from the .docx).


DESIGN

XTESS223 (Q 31-35): 1 pictures version (818), 2 words version (799). Everyone then saw six pairs
of hypothetical candidates of the same party for city council (Q 56-100), and after each answered
"which candidate do you think you'd vote for?" (Q1-Q6, Q 300-358). The six pairs' attributes are
FIXED by the design (Q 216-226: military service, education, party, other information), the same
for every respondent; what was randomised per pair, and recorded, is which candidate is White
and which Latino/Hispanic (Qk_CANDIDATEA/B_ETHNICITY, always one of each), a name for each
candidate drawn without repetition from six White and six Latino names (Qk_CANDIDATEA/B_NAME;
every name belongs to one ethnicity in the data, and each respondent saw twelve different names),
which candidate is on the left (Qk_CANDIDATEA/B_POSITION), and the order of the six pairs
(Q1_Q6_ORDER_Qk). In the words version only, the row at which "Race / Ethnicity" appears
(CANDIDATE_ETHNICITY_ROW_INSERT: row 2, 3, 4 or 5, "Candidate" being row 1; Q 68) was drawn once
per respondent. The fixed attributes in the .sav (one value per variable) equal Q's pair list.

PICTURES VERSION NOT BUILT (818 respondents, 4,712 answered pairs): there the race row is
omitted and each candidate's photograph carries race (Q 79-80, Qk_CANDIDATEA/B_PHOTO record which
of 12 photos). A picture that carries the manipulation is never described in words (ledger 158);
it belongs on the image list, built with the photographs. The photos are not in the deposit
(image1.jpeg in the .docx is a logo-sized 8 KB file). SocSci210's rows print "Photo ID: 18359"
and the race in words for that half.

ORDER: TREATED AS UNRECORDED (ledger 155). Q1_Q6_ORDER_Qk records the order of the six pairs
(labels FIRST .. SIXTH; Q 229 asks only to "randomize and record order of Q1 - Q6"), but the
deposit cannot say whether Qk's value is the position at which pair k was shown or the pair shown
at position k: both readings are permutations of 1-6 for all 799, there are no per-screen
timings, and neither refusals by position nor adjacent-pair answer correlation separates them.
The wrong reading would narrate the wrong earlier pairs in about five rows in six, so earlier
pairs are NOT narrated (a first draft did; the checker failed it, 26 Nov 2026). Each row is the
intro and its own pair's table only, with no position words.

KEYING. One recipe per pair; an arm is one own-pair draw, keyed on XTESS223 (= 2, the words
version), CANDIDATE_ETHNICITY_ROW_INSERT, Qk_CANDIDATEA_POSITION, Qk_CANDIDATEA_ETHNICITY,
Qk_CANDIDATEA_NAME and Qk_CANDIDATEB_NAME (B's side and race are the complements of A's, checked
for all 799). Only draws actually shown and answered are declared; the generator refuses a key
needing two texts and two keys rendering one text. condition_num follows the key order. Factors:
race_row (2-5), candidate_a_side, candidate_a_race, candidate_a_name, candidate_b_name.

CONDITION TEXT

shared_context: the display screen before the pairs (Q 56), word-for-word.
Each pair: "The following candidates are running for City Council:" (Q 73, the sentence centred
above the table), then the table, one line per row, "<row label> | <left cell> | <right cell>":
"Candidate" with the two names (Q 78-80; the header row "Attributes / Candidate A / Candidate B"
was not shown, Q 70), then Military Service, Education, Political Party, Other Information (Q
86-100), with "Race / Ethnicity" inserted at the respondent's recorded row. Cells are the .sav's
value labels, which equal Q's level lists (Q 104-128). The " | " layout is ours; the larger font
for names (Q 81) is not rendered.
No words are added: the condition is the intro and the own pair's screen.


OUTCOME (one task per recipe)

Qk: "If you were voting in this election for city council, which candidate do you think you'd
vote for?" with the two names as options, "(1) <candidate A>; (2) <candidate B>" (Q 305-306: A
listed first, whichever side A sat on); per arm (items.0.outcome_question), nominal, 1 A,
2 B.
Missing: -1 Refused (27-34 per pair), dropped.
NOT BUILT: Q7_1-Q8_5, ten motivation-to-respond-without-prejudice items (Q 369-429), asked of
both versions after all six pairs: their contrast is pictures versus words, and the pictures half
is not built, and in the words half alone they follow all six pairs in an order that cannot be
read (see ORDER). 7,990 answers (799 x 10, before refusals) left
for the image build, where both halves can be put side by side.


PERSONA

GfK KnowledgePanel profile, as c38xe / jmtyn: PPAGE, PPGENDER, PPEDUCAT, PPETHM (constant: the
sample is White non-Hispanic), PPINCIMP, PPMARIT, PPWORK, PPREG4, PPHHSIZE, PPHOUSE, PPRENT,
PPMSACAT, PPNET, and the panel's xparty7, xideo, xRel1, xRel2. Declared missing where they occur
in the words half: xideo 9 Refused (4), xRel1 14 Refused (6), xRel2 7 Refused (3). xRel1 code 2's
label is severed in the .sav; restored from Q 550. No PP variable carries -1 or -2 here.


JEV (recipe_prep, 26 Nov 2026)

Assignment: XTESS223 (REVIEW, 0.81; next CANDIDATE_ETHNICITY_ROW_INSERT 0.08). Accepted as the
version split; it selects the words half. The within-version randomisation (names, race, sides,
pair order, race row) is not a single column and Jev was not asked about it.
Persona: accepted PPAGE, PPGENDER, PPINCIMP, PPETHM, PPWORK, PPMARIT, xRel1, PPHHSIZE (all ok).
OVERRULED education: Jev PPEDUC 0.99 against PPEDUCAT 0.01; PPEDUCAT kept, as 64 KnowledgePanel
recipes map it (2 map PPEDUC), so the crosswalk treats this panel one way. OVERRULED region: Jev
ppreg9 0.46 against PPREG4 0.45, a close call; PPREG4 kept, as every KnowledgePanel sibling.
Non-answers: Jev flagged the photo label '123123' as a non-answer (REVIEW 0.42-0.53, disagreeing
with the regex): it is a photo file number, not an answer, and the photos are not used here. The
labels pass was capped at 40 of 158 columns and never saw Q1-Q6 or any persona variable; read by
hand (-1 Refused on Q1-Q6; the x-variables' Refused codes above). Directives: quex found none.
No Jev answer changed a decision.


UK CHECK

Not applicable as a fit test: a SocSci210 Base-set study. US city-council election, US parties,
Ivy League.


CHECKED (26 Nov 2026, independent Sonnet checker): a first build narrated earlier pairs and FAILED,
because Q1_Q6_ORDER_Qk cannot be read reliably (position of pair vs pair at position); rebuilt with
each row showing only its own pair, arms keyed on own-pair draws. Re-check: all 4,611 rows rebuilt
independently, 0 differences; no position words; one key per text.


ANSWER KEY

SocSci210 (crosscheck, 26 Nov 2026, run on pair 1): 9,334 rows in one task, keyed on the pair (6
"conditions": 1,552 / 1,562 / 1,550 / 1,558 / 1,555 / 1,557), which are exactly both versions'
answered rows per pair (words 765 / 772 / 767 / 772 / 767 / 768, built here, 4,611 in all;
pictures 787 / 790 / 783 / 786 / 788 / 789, 4,723, not built). So their counts and ours agree
cell by cell on the words half. Their text pools the two versions and so states race in words to
the 818 who saw only a photograph, prints "Photo ID: <number>" (a file number no respondent saw),
labels the candidates "Candidate A / B" in A-B order rather than the screen's left-right order,
leaves out the race row's recorded position and the intro, and says "the office shown" for city
council; nothing of the earlier pairs. The run FAILS on scope (one version, one pair per recipe)
and structure only; the parquets are written without --crosscheck. Pair 1's response
distribution (1: 351, 2: 414) is our own .sav count for the words half.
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
    "party_id": "xparty7",
    "ideology": "xideo",
    "religion": "xRel1",
    "religious_attendance": "xRel2",
}


def rejected(own: int) -> dict[str, str]:
    other = 2 if own == 1 else 1
    return {
        "Q1_Q6_ORDER_Q1": "pair order (Q1_Q6_ORDER_Q1-Q6): randomised and recorded, but whether "
        "a value is the pair's position or the pair at that position cannot be settled from the "
        "deposit, so it is treated as unrecorded (ledger 155) and not rendered (see notes, ORDER)",
        f"Q{other}_CANDIDATEA_NAME": "another pair's draws (Qj_CANDIDATEA/B_*, j other than "
        f"{own}): built in that pair's own recipe, and not narrated here",
        f"Q{own}_CANDIDATEA_PHOTO": "photo shown in the pictures version only; not built "
        "(image list)",
        "Q7_Q8_ORDER_1": "order of the ten Q7/Q8 items, which are not built",
    }


LICENCE = (
    "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived its "
    "projects without reuse terms and has since suspended operations). Not re-checked against "
    "the OSF API for this node in this build. So there is no explicit grant of redistribution "
    "rights for this deposit, and none should be assumed."
)

PER_RECIPE_KEY: dict[int, str] = {}


def build(own: int) -> dict[str, Any]:
    arms = build_arms(own)
    if own == 1:
        notes = NOTES_FULL
    else:
        notes = (
            f"TESS3 223 (Abrajano), words version, candidate pair {own} (Q{own}). One of six "
            "recipes written by scripts/gen_dehmv.py; the full account (design, order, "
            "keying, condition text, persona, JEV, answer key) is in "
            "recipes/dehmv_words_pair1.yaml's notes and applies here unchanged, with this pair's "
            f"answer in Q{own} and its attributes from Q{own}_CANDIDATEA/B_* (Q 216-226).\n"
        )
    notes += PER_RECIPE_KEY.get(own, "")
    return {
        "study_id": "dehmv",
        "source": "tess",
        "experiment": f"words_pair{own}",
        "title": (
            "Race and candidate choice in same-party city council elections, words version "
            f"(Abrajano, TESS3 223), pair {own}"
        ),
        "data_file": "unz/TESS223_Abrajano_Client.sav",
        "licence": LICENCE,
        "comparable_to_socsci210": True,
        "notes": notes,
        "condition": {
            "source_vars": source_vars(own),
            "factors": [
                "race_row",
                "candidate_a_side",
                "candidate_a_race",
                "candidate_a_name",
                "candidate_b_name",
            ],
            "shared_context": INTRO,
            "considered_and_rejected": rejected(own),
            "arms": arms,
        },
        "outcomes": [
            {
                "var": f"Q{own}",
                "task_num": 0,
                "question": QUESTION,
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
            }
        ],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [-1],
        "persona_missing": {"xideo": [9], "xRel1": [14], "xRel2": [7]},
        "persona_label_rewrite": {
            "xRel1": {
                2: "Evangelical or Protestant Christian (Baptist, Lutheran, Methodist, "
                "Presbyterian, Episcopalian, Pentecostal, Church of Christ, etc.)"
            }
        },
        "persona_map": PERSONA_MAP,
    }


def render(own: int) -> str:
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
    bad = 0
    for own in PAIRS:
        path = REPO / "recipes" / f"dehmv_words_pair{own}.yaml"
        text = render(own)
        if args.write:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
        elif not path.exists() or path.read_text() != text:
            print(f"{path.relative_to(REPO)} differs from the generator", file=sys.stderr)
            bad += 1
    if not args.write and not bad:
        print("all six recipes match the generator")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
