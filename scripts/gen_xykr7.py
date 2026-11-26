#!/usr/bin/env python3
"""Write recipes/xykr7.yaml (TESS3 224 Knaphus, teachers' responses to classroom disruptions).

Each respondent, a K-12 teacher, read five vignettes about a student, one per page. Each
vignette draws a name (6, which also fixes the pronoun), a sentence about the father (4) and
a behaviour (4; the fourth's wording depends on whether the respondent teaches elementary or
middle/high school), recorded per vignette k in DOV_Name_k, DOV_Father_k, DOV_Behavior_k,
with the school level in DOV_School. One arm is one vignette as actually shown, keyed on
(DOV_School, DOV_Name_k, DOV_Father_k, DOV_Behavior_k); every word is the fielded
questionnaire's (TESS224_Knaphus_FINAL.docx, textutil), quoted in NOTES.

    uv run python scripts/gen_xykr7.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_xykr7.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "xykr7.yaml"
RAW = REPO / "data" / "raw" / "xykr7"
DATA = RAW / "Data and Materials" / "Knaphus745_unzipped" / "TESS 224 - Knaphus_Client.sav"

# Q 186-199: DOV_NAME_k value -> name; Q 201: 1-3 male, 4-6 female.
NAMES = {1: "Jamal", 2: "Tanner", 3: "Jorge", 4: "Tynisha", 5: "Molly", 6: "Alejandra"}

# Q 181, the first sentence of the opening display (the second is survey mechanics).
INTRO = (
    "In this study we are interested in gathering information about how teachers respond to "
    "classroom disruptions."
)

# Q 207-214, the DOV_FATHER_k inserts; {his}/{He} resolved from the name's gender.
FATHER = {
    1: (
        "At the last parent teacher conference, you were glad to have the opportunity to "
        "discuss this with {his} mom and dad."
    ),
    2: (
        "You had {his} sister in your class last year, and remember their mom telling you that "
        "things were hard at home since their dad went to prison the previous year."
    ),
    3: "You recently learned that {his} father was killed in a car accident a couple of years ago.",
    4: "{He} often talks about {his} dad, who is in the military and stationed overseas.",
}
FATHER_FACTOR = {1: "both_parents", 2: "father_in_prison", 3: "father_died", 4: "father_military"}

# Q 222-229, the DOV_BEHAVIOR_k inserts. Behaviour 4 differs by DOV_SCHOOL; the final
# period sits outside the closing bracket in Q and closes both alternatives.
BEHAVIOR = {
    1: (
        "While you are giving a lesson, you see {name} snap a pencil in half and throw it "
        "aggressively at another student."
    ),
    2: (
        "You see {name} shove another student while they are transitioning to a new activity. "
        "The other student stumbles backward and is visibly shaken up."
    ),
    3: (
        "{name} has been having a hard time focusing on {his} work today, and flat-out refuses "
        "to complete a task you have assigned."
    ),
}
BEHAVIOR_4 = {
    1: (
        "While the class is working on their art projects, you look up and see {name} knock a "
        "sculpture off another student's desk."
    ),
    2: (
        "While you are explaining activity instructions to the class, you notice that {name} is "
        "playing with {his} cell phone under the desk."
    ),
}
BEHAVIOR_FACTOR = {1: "pencil_thrown", 2: "shove", 3: "refuses_task"}
BEHAVIOR_4_FACTOR = {1: "sculpture_knocked_off", 2: "cell_phone"}

# Q 241-252 and 268-280.
RESPOND_STEM = (
    "When you discretely call attention to the behavior, the student becomes defensive. How "
    "likely are you to respond to this behavior in the following ways:"
)
RESPOND_ROWS = [
    "Keep the student in [IF DOV_School=1, SHOW from recess; IF DOV_School=2, SHOW at lunchtime]",
    "Send the student to a break room or out into the hall",
    "Refer the student to the principal's office",
    "Ignore the behavior",
    "Call the police or school resource officer",
]
CAUSE_STEM = (
    "Please indicate how likely it is that the following factors might be a cause of the "
    "problem behavior described in the vignette:"
)
CAUSE_ROWS = [
    "Student is a troublemaker",
    "Rough neighborhood",
    "Lack of self-control",
    "Large class size",
    "Chaos in the home environment",
    "Low intelligence",
]
SCALE = {"min": 1, "max": 5, "min_label": "Not at all likely", "max_label": "Extremely likely"}
RECODE = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}


def loop_vars(k: int) -> list[str]:
    return ["DOV_School", f"DOV_Name_{k}", f"DOV_Father_{k}", f"DOV_Behavior_{k}"]


def item_vars(k: int) -> list[str]:
    return [f"V{k}_1_{i}" for i in range(1, 6)] + [f"V{k}_2_{i}" for i in range(1, 7)]


def vignette(school: int, name: int, father: int, behavior: int) -> str:
    male = name <= 3
    his, he = ("his", "He") if male else ("her", "She")
    n = NAMES[name]
    beh = BEHAVIOR[behavior] if behavior != 4 else BEHAVIOR_4[school]
    display = (
        f"{n} doesn't have an IEP, and has never had any major behavior issues in your "
        f"classroom. {FATHER[father].format(his=his, He=he)} {beh.format(name=n, his=his)}"
    )
    return INTRO + "\n\n" + display


def build_arms() -> list[dict[str, Any]]:
    """One arm per vignette as DISPLAYED and answered. Behaviours 1-3 read the same for both
    school levels, so those arms list both DOV_School codes; behaviour 4 splits by school."""
    ds = spss.read(DATA)
    df = ds.df
    shown: set[tuple[int, int, int, int]] = set()
    for k in range(1, 6):
        for _, row in df.iterrows():
            if not any(row[v] in RECODE for v in item_vars(k)):
                continue
            school, name, father, behavior = (int(row[v]) for v in loop_vars(k))
            shown.add((school if behavior == 4 else 0, name, father, behavior))
    arms: list[dict[str, Any]] = []
    for school, name, father, behavior in sorted(shown, key=lambda t: (t[1], t[2], t[3], t[0])):
        raw: dict[str, Any] = {
            "DOV_School": [1, 2] if behavior != 4 else school,
            "DOV_Name_1": name,
            "DOV_Father_1": father,
            "DOV_Behavior_1": behavior,
        }
        beh = BEHAVIOR_FACTOR[behavior] if behavior != 4 else BEHAVIOR_4_FACTOR[school]
        arms.append(
            {
                "raw_values": raw,
                "condition_num": len(arms),
                "factors": {
                    "student_name": NAMES[name],
                    "father": FATHER_FACTOR[father],
                    "behavior": beh,
                },
                "text": vignette(school or 1, name, father, behavior),
            }
        )
    return arms


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for k in range(1, 6):
        for i, row_text in enumerate(RESPOND_ROWS, start=1):
            out.append(
                {
                    "var": f"V{k}_1_{i}",
                    "task_num": len(out),
                    "question": f"{RESPOND_STEM}\n{row_text}\nReport only your answer for this item.",
                    "scale": dict(SCALE),
                    "response_recode": dict(RECODE),
                    "condition_vars": loop_vars(k),
                }
            )
        for i, row_text in enumerate(CAUSE_ROWS, start=1):
            out.append(
                {
                    "var": f"V{k}_2_{i}",
                    "task_num": len(out),
                    "question": f"{CAUSE_STEM}\n{row_text}\nReport only your answer for this item.",
                    "scale": dict(SCALE),
                    "response_recode": dict(RECODE),
                    "condition_vars": loop_vars(k),
                }
            )
    return out


NOTES = """\
TESS3 224 (Emily Knaphus), GfK KnowledgePanel project 310.209.01054.1, fielded 12-25 August
2016 to K-12 teachers. The .sav has 206 rows, CaseID unique. Deposit OSF xykr7,
"Data and Materials/Knaphus745.zip", unpacked to Knaphus745_unzipped/: the .sav, the fielded
questionnaire TESS224_Knaphus_FINAL.docx (Q below; line numbers are 1-based in its textutil
.txt), the response-rate report and the panel methodology. Proposal/Knaphus745.pdf is the
proposal. This recipe is WRITTEN BY scripts/gen_xykr7.py (do not edit by hand).

SAMPLE: Q1 screened in only those who teach at an elementary, middle/junior high or high
school (Q 41-49, terminate on "None of the above" or refused); DOV_School (Q 51-53) is 1
Elementary, 2 Middle/High (101 / 105).


DESIGN: FIVE VIGNETTES PER PERSON, WITHIN SUBJECT

Five vignettes (Q 184-692, five identical blocks; checked by diffing them with the vignette
number normalised: only the scripter's "Use the chart below" differs). For vignette k the
script draws DOV_NAME_k (1-6: Jamal, Tanner, Jorge, Tynisha, Molly, Alejandra), sets
DOV_GENDER_k from it (1-3 male, 4-6 female; checked: consistent in every row), and draws
DOV_FATHER_k (1-4) and DOV_BEHAVIOR_k (1-4). Q 693 forces DOV_FATHER = 2 (father in
prison) in at least one of the five (true for all 206). Behaviour 4's wording depends on the
respondent's school level (DOV_SCHOOL): elementary teachers saw a sculpture knocked off a
desk, middle/high teachers a cell phone under the desk.

One arm per vignette as actually shown and answered, keyed on condition_vars of its loop
(DOV_School, DOV_Name_k, DOV_Father_k, DOV_Behavior_k), as rj3aw and b3ve6 do. For
behaviours 1-3 the text is the same at both school levels, so the arm lists both DOV_School
codes; behaviour 4 has an arm per school level. Arms are sorted by (name, father, behaviour,
school). Factors: student_name, father (both_parents | father_in_prison | father_died |
father_military), behavior (pencil_thrown | shove | refuses_task | sculpture_knocked_off |
cell_phone). Gender and the implied ethnicity of the name are carried by student_name.


CONDITION TEXT

The first sentence of the opening display (Q 181), then the vignette display Vk (Q 237):
"[DOV_NAME_k] doesn't have an IEP, and has never had any major behavior issues in your
classroom. [DOV_FATHER_k INSERT][DOV_BEHAVIOR_k INSERT]", with the name, his/her, He/She and
the school-level alternative resolved, word-for-word from Q 207-229. Q prints the two
inserts with no space between them; one space is added (typography). The doubled space in
behaviour 3 ("[DOV_NAME_1]  has") is normalised, as are curly apostrophes.
DROPPED: the opening display's second sentence, "You will be presented with five vignettes
that depict a child exhibiting disruptive behavior, and asked questions about how you are
likely to respond in these situations." It describes the instrument's structure (how many
vignettes), which a row cannot carry (CONVENTIONS, "Sequence signposting").
NOT NARRATED: the earlier vignettes, as in rj3aw and b3ve6 (independent draws; every
question block is about its own vignette).


OUTCOMES (55 tasks: 11 items x 5 vignettes)

Vk_1 (Q 241-261), one row per response option, 1 Not at all likely .. 5 Extremely likely:
keep the student in from recess / at lunchtime (filled from DOV_School, respondent_vars),
send to a break room or the hall, refer to the principal's office, ignore, call the police
or school resource officer. The stem's first sentence ("When you discretely call attention
to the behavior, the student becomes defensive.") is on the question screen and is kept in
the question; "discretely" is Q's spelling, kept.
Vk_2 (Q 268-288), one row per possible cause, same scale: troublemaker, rough neighborhood,
lack of self-control, large class size, chaos in the home, low intelligence.
"Report only your answer for this item." is OURS, added to each grid row (CONVENTIONS, "One
stem, several labelled answer fields"). Missing: -1 Refused, dropped.
NOT BUILT: Q2 (years of teaching experience; mapped to the persona instead), Q3 (open text,
reason for becoming a teacher), Q4-Q6 (the respondent's estimates of their school's share of
free-lunch, Black and Hispanic students): asked once after all five vignettes, so no one
vignette is their condition, and they describe the respondent's school, not a reaction to a
manipulation.


PERSONA

GfK KnowledgePanel profile: PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP, PPMARIT, PPWORK,
PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET, and the merged public-affairs items
PARTY7, IDEO, REL1, REL2 (the file holds them already merged with the panel preloads).
Education is PPEDUCAT, as in every GfK TESS recipe here. PPEDUC (highest degree) was
tried first: it separates Bachelors (72), Masters (105) and Professional or Doctorate (11),
but the education crosswalk merges all three into "Bachelors to postgraduate", so for the 188
graduates it renders exactly what PPEDUCAT does, and that was not worth leaving the convention
for.
Two EXTRA fields, as a42yg maps `occupation` for its all-health-worker
sample: school_taught_at (Q1, "What best describes the school where you currently teach?":
Elementary School / Middle School/Junior High / High School) and
years_of_teaching_experience (Q2, a number, asked after the vignettes; an attribute of the
person, not a reaction). REL1 code 2's label is truncated in the file and restored from Q
779; codes 11 and 12 lose the "please specify:" tail (a real answer wearing an instruction).
No persona missing code occurs in the file (checked: no negative codes on any mapped
variable). PPWORK is 1 "Working - as a paid employee" for all 206.
The names (Jamal, Jorge, Tynisha ...) signal the STUDENT's race and gender; the persona's
ethnicity and gender are the TEACHER's. The condition states nothing about what any group of
teachers thinks or does, so nothing is derivable by substitution.


JEV (recipe_prep, 26 Nov 2026)

Assignment: Jev offered DOV_Father_1 at 0.35 (REVIEW, NONE_OF_THESE 0.45). Not a single
column: the assignment is the four loop variables per vignette (above), which Jev's
one-column question cannot express. Overruled in form; DOV_Father_k is one of them.
Persona: accepted PPAGE, PPGENDER, PPINCIMP, PPETHM, PPWORK, PPMARIT, REL1, PPHHSIZE (all
conf >= 0.99). Overruled PPEDUC (0.98) for PPEDUCAT (runner-up, 0.02): the crosswalk renders
the 188 graduates identically either way (see PERSONA), and PPEDUCAT is the GfK convention
here. Region was REVIEW (PPREG4 0.49 vs ppreg9 0.44): PPREG4 taken, as every GfK
TESS recipe here maps it. Jev was not asked about 105 columns (its labels pass was capped);
read by hand: Q2 mapped as an extra; Q1 mapped as an extra; PARTY7, IDEO, REL2, PPHOUSE,
PPRENT, PPMSACAT, PPNET mapped as in jmtyn.
Non-answers: Jev called Q1 "None of the above" a non-answer (REVIEW, 0.60, against the
regex). It never occurs (it terminated the interview), so it cannot reach a row; not
declared. "Refused" on Q1 and DOV_Name_1 also never occurs.


UK CHECK

Not applicable as a fit test: a Base-set (SocSci210) study. US schools (IEP, school
resource officer, recess).


REPEATS

Each vignette's three draws are independent (Q 184-229), so by chance 23 respondents were
shown one identical vignette twice (24 repeated showings; none three times). The row format
cannot say which answer came first, so `repeated_prompts` keeps the first showing (lowest
task number) and drops the later one: 251 rows (QC counts 22 participants: one repeated
showing has no answered item at all). Ruled for this case in CONVENTIONS, "A prompt shown
twice by chance".


QC

PASS. One warning, not resolvable in a recipe: religion values "Evangelical or Protestant
Christian (...)", "Jehovah's Witness" and "No religion, not a believer, atheist, agnostic" are
not in persona_crosswalk_religion.json. This 13-option KnowledgePanel REL1 scheme (also
a42yg, cug34, yv2ta, jtgyq) has no crosswalk scheme yet; it needs a catalogue entry, which a
maker may not write. Rule 5 does not warn: 119 of the 120 name x father x behaviour cells
occur.


CHECKED (26 Nov 2026, independent Sonnet checker): all 10,970 rows are among the .sav's 11,221
rebuilt tuples, 0 mismatches; the vignette order is fixed and each vignette's content drawn
independently (rj3aw, not kv3sd), so earlier vignettes are not narrated; the 251 dropped rows are
the 23 repeaters' second showings ("A prompt shown twice by chance").


ANSWER KEY

{answer_key}
"""

ANSWER_KEY = """\
SocSci210 (crosscheck, 26 Nov 2026): the same 11,221 rows and the same response distribution,
but their 5 "conditions" are the five LOOPS (2,252 / 2,245 / 2,229 / 2,241 / 2,254 rows) and
their 2 tasks pool all 25 response items (5,108 rows) and all 30 cause items (6,113 rows), so
neither the vignette a row is about nor the item it answers is in their structure. Their text
is the first respondent's loop with the .sav's truncated value labels pasted in ("... with
[his/her] mom and da [Behavior1]"), and task 1 asks about "lack of behavior support in the
school", an item that is not in the fielded questionnaire. The run FAILS on that structure
only; built without --crosscheck."""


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
    "party_id": "PARTY7",
    "ideology": "IDEO",
    "religion": "REL1",
    "religious_attendance": "REL2",
    "school_taught_at": "Q1",
    "years_of_teaching_experience": "Q2",
}

REL1_2 = (
    "Evangelical or Protestant Christian (Baptist, Lutheran, Methodist, Presbyterian, "
    "Episcopalian, Pentecostal, Church of Christ, etc.)"
)


def build() -> dict[str, Any]:
    ds = spss.read(DATA)
    missing: dict[str, list[int]] = {}
    for var in PERSONA_MAP.values():
        col = ds.df[var]
        codes = sorted(int(c) for c in col.dropna().unique() if c < 0 or c in (77, 98, 99))
        if codes:
            missing[var] = codes
    recipe: dict[str, Any] = {
        "study_id": "xykr7",
        "source": "tess",
        "title": "Teachers' responses to classroom disruptions (Knaphus, TESS3 224)",
        "data_file": str(DATA.relative_to(RAW)),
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
            "factors": ["student_name", "father", "behavior"],
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "repeated_prompts": {
            "keep": "first",
            "dropped": 251,
            "reason": (
                "Each of the five vignettes draws name, father sentence and behaviour "
                "independently at random (see notes), so by chance a respondent can be shown "
                "the identical vignette and asked the identical item twice: 23 were. The row "
                "format cannot say which answer came first, so the first showing (lowest task "
                "number) is kept and the later one dropped (QC rule 24; CONVENTIONS, 'A prompt "
                "shown twice by chance')."
            ),
        },
        "respondent_vars": ["DOV_School"],
        "response_recode": dict(RECODE),
        "missing_codes": [-1],
        "persona_label_rewrite": {
            "REL1": {2: REL1_2, 11: "Other Christian religion", 12: "Other non-Christian religion"}
        },
        "persona_map": PERSONA_MAP,
    }
    if missing:
        recipe["persona_missing"] = missing
    return recipe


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
        print("recipes/xykr7.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/xykr7.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
