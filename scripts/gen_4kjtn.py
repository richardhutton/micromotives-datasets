#!/usr/bin/env python3
"""Write recipes/4kjtn.yaml (TESS2 092 Hopkins, framing spillover) from the deposit.

Each treated respondent read two of four Senator's arguments (terrorism, crime, health
care, stimulus), the pair and its order drawn at random, each with an open-ended
"convincing?" question below it; two of five federal-spending questions came between the
two arguments and three after the second. The five questions' order and the direction of
their answer list were randomised too. Every draw is RECORDED in the .sav
(Frame_Order_First/Second, Q1_Q7_Order_First..Fifth, Q1_Q7_SamePolarity). Control
respondents (25%) read no argument and answered the same five questions in a random order.

So one arm is one recorded (group, first argument, second argument, question order, option
order) and each of its five outcomes carries what had been shown up to that question
(CONVENTIONS, "Repeated measures within one block"). Every quoted word is the fielded
questionnaire's (data/raw/4kjtn/TESS2_092_Hopkins_FINAL.txt), checked by this script.

    uv run python scripts/gen_4kjtn.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_4kjtn.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "4kjtn.yaml"
DATA = REPO / "data" / "raw" / "4kjtn" / "TESS092_Hopkins_Client.sav"
QUEX = REPO / "data" / "raw" / "4kjtn" / "TESS2_092_Hopkins_FINAL.txt"

INTRO = (
    "The argument below was recently made by a U.S. Senator. Please take a moment to read "
    "the argument carefully and then tell us what you think."
)
# Frame code (Frame_Order_First/Second) -> (factor level, the argument word-for-word).
FRAMES: dict[int, tuple[str, str]] = {
    1: (
        "terrorism",
        "“The September 11th attacks and the news that al-Qaeda was planning new attacks on "
        "U.S. soil show how vulnerable America still is to terrorists. Innocent people can be "
        "killed while traveling to visit family or going to work. Across the country, we have "
        "to do everything we can to reduce the threat of terrorism. We have to stop terrorists "
        "before they act. This means conducting more frequent searches of suspicious people "
        "boarding planes, trains, subways, and buses.”",
    ),
    2: (
        "crime",
        "“America is very vulnerable to violent crime, with forty-two Americans murdered every "
        "single day on average. Innocent people can be killed in their front yards. Across the "
        "country, we have to do everything we can to reduce the threat of violent crime. We "
        "have to stop violent criminals before they act. This means cracking down on the "
        "smaller offenses that all too often lead to violent crime, and making sure that "
        "convicted criminals always serve out their full sentences.”",
    ),
    3: (
        "health care",
        "“Health care is one of the most complicated issues we face. It involves 1 of every 6 "
        "dollars spent here in the United States. The health care system includes millions of "
        "doctors and nurses and thousands of hospitals and clinics. Together, they regularly "
        "make decisions that can mean life or death. The government in Washington can’t even "
        "balance its own budget. How can we trust it to run something as complicated as the "
        "health care system?”",
    ),
    4: (
        "stimulus",
        "“With a recession as deep as this one, there are more than 10 million unemployed "
        "Americans, and it’s going to take years for our economy to recover. In February "
        "2009, the government in Washington made things worse by passing an $800 billion "
        "stimulus package, which is more than $2,500 for every person living in this country. "
        "Now, it looks like a lot of that money didn’t help the economy. Unemployment is "
        "still very high. The money went to pork-barrel projects and federal bureaucrats "
        "rather than creating jobs for unemployed Americans. The government in Washington "
        "can’t even balance its own budget. How can we trust it to spend so much taxpayer "
        "money?”",
    ),
}
NO_FRAME = 5  # "NOT ASSIGNED", the control group
CONVINCING = (
    "Do you think the Senator is making a convincing argument? Please tell us why or why not."
)
# Order code (Q1_Q7_Order_*) -> (.sav variable, task_num, factor word, question).
QUESTIONS: dict[int, tuple[str, int, str, str]] = {
    1: (
        "Q2",
        0,
        "crime",
        "Should federal spending on dealing with crime be increased, decreased, or kept the same?",
    ),
    2: (
        "Q3",
        1,
        "terrorism",
        "Should federal spending on the war on terrorism be increased, decreased, or kept the "
        "same?",
    ),
    3: (
        "Q5",
        2,
        "aid to the poor",
        "Should federal spending on aid to the poor be increased, decreased, or kept the same?",
    ),
    4: (
        "Q6",
        3,
        "health care",
        "Should federal spending on health care be increased, decreased, or kept the same?",
    ),
    5: (
        "Q7",
        4,
        "stimulus",
        "Should federal spending to stimulate the economy be increased, decreased, or kept the "
        "same?",
    ),
}
OPTIONS = [
    "Increased a great deal",
    "Increased a moderate amount",
    "Increased a little",
    "Kept about the same",
    "Decreased a little",
    "Decreased a moderate amount",
    "Decreased a lot",
]
ORDER_VARS = [f"Q1_Q7_Order_{w}" for w in ("First", "Second", "Third", "Fourth", "Fifth")]
SOURCE_VARS = [
    "XTESS092",
    "Frame_Order_First",
    "Frame_Order_Second",
    "Q1_Q7_SamePolarity",
    *ORDER_VARS,
]
SENTINEL = "No stimulus was shown; the question was asked of everyone."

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

NOTES = """\
TESS2 092 (Daniel J. Hopkins; Knowledge Networks KnowledgePanel), fielded November
2011 (questionnaire header). Deposit OSF 4kjtn, Hopkins145.zip; the loose files in
data/raw/4kjtn/ are the same: TESS092_Hopkins_Client.sav (3,318 rows, CaseID unique),
the fielded questionnaire TESS2_092_Hopkins_FINAL.doc (Q below, from textutil,
TESS2_092_Hopkins_FINAL.txt) and the response-rate report. Hopkins145.pdf is the
proposal; it is NOT used for any wording (its terrorism and crime frames differ from
Q's, see ANSWER KEY). No picture or video: Q's study details say "Multi-Media n".


DESIGN

XTESS092: 1 Control (861), 2 Treatment (2,457) ("Assign 25% ... XTESS092=1").
Treated respondents read two of four arguments attributed to "a U.S. Senator",
Frame_Order_First and Frame_Order_Second (1 terrorism, 2 crime, 3 health care, 4
stimulus; 5 NOT ASSIGNED for every control and no treated respondent; never the same
frame twice). Below each argument, on the same screen, the open-ended Q1 / Q4 "Do you
think the Senator is making a convincing argument?". Then the flow Q prints: first
argument, the first TWO of the five spending questions, the second argument, the
remaining THREE. The five spending questions (Q2 crime, Q3 terrorism, Q5 aid to the
poor, Q6 health care, Q7 stimulus) were put in a random order per respondent, recorded
in Q1_Q7_Order_First..Fifth (1 Q2, 2 Q3, 3 Q5, 4 Q6, 5 Q7; every row a permutation of
1-5, none blank). DOV_POLARITY in Q is Q1_Q7_SamePolarity in the .sav (1 options as
printed, Increased a great deal first, 1,664; 0 reversed, Decreased a lot first,
1,654; Q1_Q7_ReversePolarity is its exact complement).

ARMS. One arm per recorded combination of the nine source_vars (XTESS092, the two frame
variables, polarity, the five order positions) among the 3,302 people who answered at
least one spending question: 1,870 occur, and only those are declared (generator:
scripts/gen_4kjtn.py, which reads the .sav). The other 16 (14 treated, 2 control)
refused all five and contribute no row; five combinations were theirs alone.
condition_num is the arm's index in ascending order of that 9-code key. Factors:
group (control / two arguments), first_argument, second_argument (terrorism / crime
/ health care / stimulus / none), question_order (the five topics in the order
asked), option_order (increase first / decrease first).

RESPONSE CODES do not move with polarity: the value labels are one fixed list, and
each question's correlation with XPARTY7 has the same sign and size under both
orders (Q7 -0.446 / -0.456, Q5 -0.412 / -0.405, Q3 +0.166 / +0.123); a positional
coding would flip it. Reversed-order respondents sit slightly higher on every item
(towards "Decreased", the option they saw first). No recode.


CONDITION TEXT

Each outcome's condition is everything shown in the block up to and including its
own screen, in that respondent's recorded order (CONVENTIONS, "Repeated measures
within one block", rich 10 Oct 2026): for a question asked in position 1 or 2, the
first argument, its convincing question and the spending questions already asked;
for position 3-5, also the second argument, its convincing question and the later
questions already asked. Nothing later is named. The arm's own `text` is its last
question's condition, which is what QC rule 5 compares.

Word-for-word from Q: the Senator introduction (printed above each frame, so it
appears twice for treated rows), the four arguments with Q's curly quotation marks,
the convincing question, the five spending questions and the seven option labels.
Typography normalised: double spaces after full stops collapsed, the space after the
opening quote of the crime argument ("“ America") removed.

ADDED by us (CONVENTIONS, "Narrating what the respondent did"), and nothing else:
"Below the argument, you were asked:", "You were asked:", "You were then asked:",
"You were then shown:", the straight quotation marks round narrated questions, and
the closing clause "The answer options for each of these spending questions were
shown in this order:" before the seven labels in that respondent's order (the
option-order wording follows 5mt6r's precedent). "Asked", never "answered": a
respondent who refused an earlier question still contributes later rows. No numbers
and no positions. The open-ended answers (Q1, Q4) are free text and are never
quoted; only the fact that the question was asked is narrated.

Control rows begin with the sentinel "No stimulus was shown; the question was asked
of everyone." (true: every respondent was asked all five), then the questions
already asked and the option-order clause.

DROPPED as survey mechanics (CONVENTIONS, "Sequence signposting"): "Now, we would
like to ask your views on a few issues in the news." and "... a few more issues in
the news." Q prints them as [DISPLAY] lines under the heading "F5 / F5 Control
Condition", and the proposal's own instrument says they were the control group's
stand-in for an argument ("[IF APPEARING FIRST]" / "[IF APPEARING SECOND]"), so it is
not certain treated respondents saw them; they say nothing but where the respondent
was in the survey ("a few more"), which a row cannot express. Dropping them for every
row is true whichever group saw them.


OUTCOMES (5 tasks, by content, not position)

0 Q2 crime, 1 Q3 terrorism, 2 Q5 aid to the poor, 3 Q6 health care, 4 Q7 stimulus.
1 "Increased a great deal" .. 7 "Decreased a lot", 4 "Kept about the same", as
coded. Missing: -1 Refused (49 / 46 / 46 / 47 / 52), dropped.
QC WARNINGS, both expected: "group" is nested, not crossed (a control row has no
arguments, so no minimal pair varies the group alone; the arguments themselves are
tested by first_argument / second_argument); and two arms are "measured on far fewer
outcomes" (1 of 5): each is one person who refused four of the five questions (five
such people in all). Rows built 16,350 from 3,302 people; per task 3,269 / 3,272 /
3,272 / 3,271 / 3,266.
MAKER CHECK (26 Nov 2026, own script, not in the repository): all 16,350 built rows
re-read against the .sav by row position: response equals the .sav code; the condition
names exactly the questions recorded before this one, in recorded order, and none
after; the first argument always, the second only from slot 3 on and placed between
slot 2's and slot 3's questions; no other argument; control rows begin with the
sentinel and name no argument; the option clause's order matches Q1_Q7_SamePolarity.
0 failures; two deliberate mutations of the check (second argument from slot 4;
polarity inverted) failed 2,424 and 16,350 rows.
NOT BUILT: Q1 and Q4, the open-ended reactions (free text, no single in-range value);
Q1_Time / Q4_Time (screen timers).


PERSONA

KnowledgePanel profile (PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP, PPMARIT, PPWORK,
PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET) and the panel's public-affairs
items XPARTY7, XIDEO, XREL1, XREL2, as a693y. No profile variable carries a negative
code here; XIDEO is blank for 19 and XREL1 for 7 people (no -1, 8 "Dummy" or 9/14
"Missing" occurs), XREL2 blank for the 513 not asked it. So no persona_missing is
declared: none of those codes occurs, and a blank is already empty. The condition names
no persona category (the arguments name no party; "a U.S. Senator" is unnamed).


JEV (recipe_prep, 26 Nov 2026)

Accepted: XTESS092 as the assignment (conf 0.97; runner-up Q1_Q7_ReversePolarity
0.02). It is only the group: the frames, question order and polarity are four more
randomisations Jev's single-column question cannot name, read from Q's own
"CREATE A VARIABLE RECORDING THE RESULTS OF EACH RANDOMIZATION" and the .sav labels.
Persona columns at conf >= 0.96: PPAGE, PPGENDER, PPINCIMP, PPETHM, PPWORK, PPMARIT,
XREL1, PPHHSIZE. -1 Refused a non-answer on every outcome (1.00).
OVERRULED: education, PPEDUC (conf 0.96) over PPEDUCAT (0.04): PPEDUCAT used, as in
every other KnowledgePanel recipe here (47) and the crosswalk built for it; both are
the same measure, PPEDUCAT its four-band grouping. Region, a REVIEW (PPREG4 0.69 vs
ppreg9 0.30): PPREG4 used, as in every sibling. Not asked by Jev (capped at 40 of 45):
PPWORK, PPNET among others, mapped by hand from their labels as the siblings.


UK CHECK

Not applicable as a fit test: a Base-set study (stage 1, US SocSci210 rebuild). US
federal spending, September 11th, a U.S. Senator.


CHECKED (26 Nov 2026, independent Sonnet checker): 2,000 random rows rebuilt from each person's
recorded frames, question order and answer-list direction with independent code, 0 failures;
the answer codes are fixed under both list directions (correlations with party agree in sign
and size); SocSci210's distribution is ours mirrored (a reversed scale); the recipe matches
this generator.


ANSWER KEY

SocSci210 (crosscheck, 26 Nov 2026): 5 conditions x 5 tasks, 16,350 rows, exactly
ours, and rows per task equal. Their
conditions are control plus ONE argument each (they ignore the second argument and the
question order, so a row asked after two arguments is described as having read one),
and their terrorism and crime texts are the proposal's PILOT wordings ("invasive
searches of everyone boarding planes or trains"; "the recent killings in Tucson,
Arizona"), which occur 0 times in Q. They reverse the scale (their 1 = Decreased a lot)
and never mention the option order. Their response distribution is ours exactly mirrored
(their 1..7 = our 7..1: 1,541 / 1,335 / 1,731 / 5,325 / 2,759 / 2,222 / 1,437), so
the answer data agree once the scale is flipped. The run FAILS on n_conditions (1,870
vs 5), rows_per_condition and the mirrored distribution; built without --crosscheck.
"""


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("“ ", "“")).strip()


def check_against_questionnaire() -> None:
    q = norm(QUEX.read_text())
    for text in [INTRO, CONVINCING, *OPTIONS]:
        assert norm(text) in q, text
    for _, frame in FRAMES.values():
        assert norm(frame) in q, frame[:60]
    for _, _, _, question in QUESTIONS.values():
        assert norm(question) in q, question


def options_clause(same: int) -> str:
    labels = OPTIONS if same == 1 else list(reversed(OPTIONS))
    listed = "; ".join(f'"{x}"' for x in labels)
    return (
        "The answer options for each of these spending questions were shown in this "
        f"order: {listed}."
    )


def frame_block(code: int, lead: str) -> str:
    return (
        f'{lead}{INTRO}\n\n{FRAMES[code][1]}\n\nBelow the argument, you were asked: "{CONVINCING}"'
    )


def condition_at(key: tuple[int, ...], pos: int) -> str:
    """What respondent `key` had been shown when answering the question in slot `pos` (0-4)."""
    group, first, second, same, *order = key
    parts: list[str] = []
    asked_lead = "You were then asked: "
    if group == 1:
        parts.append(SENTINEL)
        asked_lead_first = "You were asked: "
    else:
        parts.append(frame_block(first, ""))
        asked_lead_first = asked_lead
    for k in range(pos):
        if group == 2 and k == 2:
            parts.append(frame_block(second, "You were then shown:\n\n"))
        lead = asked_lead_first if (k == 0) else asked_lead
        parts.append(f'{lead}"{QUESTIONS[order[k]][3]}"')
    if group == 2 and pos == 2:
        parts.append(frame_block(second, "You were then shown:\n\n"))
    parts.append(options_clause(same))
    return "\n\n".join(parts)


def keys() -> list[tuple[int, ...]]:
    df = spss.read(DATA).df
    # 16 people refused all five questions (-1 everywhere) and contribute no row; an arm
    # declared for them alone would be an arm with no rows.
    answered = (df[[QUESTIONS[c][0] for c in QUESTIONS]] > 0).any(axis=1)
    assert (~answered).sum() == 16
    combos = df.loc[answered, SOURCE_VARS].drop_duplicates()
    out = sorted(tuple(int(v) for v in row) for row in combos.itertuples(index=False))
    for group, first, second, same, *order in out:
        assert sorted(order) == [1, 2, 3, 4, 5]
        assert same in (0, 1)
        if group == 1:
            assert first == second == NO_FRAME
        else:
            assert group == 2 and first in FRAMES and second in FRAMES and first != second
    return out


def build_arms() -> list[dict[str, Any]]:
    arms = []
    for num, key in enumerate(keys()):
        group, first, second, same, *order = key
        items = {}
        for pos, code in enumerate(order):
            items[QUESTIONS[code][1]] = {"condition_text": condition_at(key, pos)}
        arms.append(
            {
                "raw_values": dict(zip(SOURCE_VARS, key, strict=True)),
                "condition_num": num,
                "factors": {
                    "group": "control" if group == 1 else "two arguments",
                    "first_argument": FRAMES[first][0] if group == 2 else "none",
                    "second_argument": FRAMES[second][0] if group == 2 else "none",
                    "question_order": ", ".join(QUESTIONS[c][2] for c in order),
                    "option_order": "increase first" if same == 1 else "decrease first",
                },
                "text": condition_at(key, 4),
                "items": dict(sorted(items.items())),
            }
        )
    return arms


def build_outcomes() -> list[dict[str, Any]]:
    out = []
    for var, task, _, question in sorted(QUESTIONS.values(), key=lambda t: t[1]):
        out.append(
            {
                "var": var,
                "task_num": task,
                "question": question,
                "scale": {
                    "min": 1,
                    "max": 7,
                    "min_label": OPTIONS[0],
                    "mid_label": OPTIONS[3],
                    "max_label": OPTIONS[6],
                },
            }
        )
    return out


def build() -> dict[str, Any]:
    check_against_questionnaire()
    return {
        "study_id": "4kjtn",
        "source": "tess",
        "title": "Framing spillover across policy issues (Hopkins, TESS2 092)",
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
            "source_vars": SOURCE_VARS,
            "factors": [
                "group",
                "first_argument",
                "second_argument",
                "question_order",
                "option_order",
            ],
            "considered_and_rejected": {
                "Q1_Q7_ReversePolarity": "the exact complement of Q1_Q7_SamePolarity, which is used",
            },
            "arms": build_arms(),
        },
        "outcomes": build_outcomes(),
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [-1],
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
        print("recipes/4kjtn.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/4kjtn.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
