#!/usr/bin/env python3
"""Write recipes/hjn6m.yaml (TESS 085 Busby, a single-profile conjoint, three profiles each) from the deposit.

Each respondent rated three hypothetical people ("Person #1" .. "#3"), each described by ten
traits drawn independently per profile (P_EXPVk_*). The traits sit in four blocks whose ORDER
was drawn once per respondent and RECORDED (T085_BLOCK_ORDER_1..4: the block at each
position) and kept for all three tables. The ORDER OF THE TRAITS WITHIN blocks 1-3 was also
randomised once per respondent and kept, but NOT recorded. So one arm is one (ten trait codes,
block order) as shown; the blocks are rendered in the recorded order (ledger 114) and the
traits within each block in the questionnaire's order, with a clause of ours saying so.

Every word is the fielded questionnaire's (8041.085_TESS_085_Busby_vFINALsimple.txt), its
inserts resolved; the layout and the one clause are ours, quoted in NOTES.

    uv run python scripts/gen_hjn6m.py           # compare with the recipe, exit 1 on a diff
    uv run python scripts/gen_hjn6m.py --write   # rewrite the recipe
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

from micromotives_datasets.sources import spss

REPO = Path(__file__).resolve().parents[1]
RECIPE = REPO / "recipes" / "hjn6m.yaml"
DATA = REPO / "data" / "raw" / "hjn6m" / "PN8041.085_TESS085_Busby_Final_20210720.sav"

# Trait stem in the .sav, short factor name, block (Q 130-176, 262-310).
TRAITS: list[tuple[str, str, int]] = [
    ("GENDER", "gender", 1),
    ("RACEETH", "race_ethnicity", 1),
    ("DESCSLF", "describes_self", 2),
    ("DEMCON", "democrats_consider", 2),
    ("REPCON", "republicans_consider", 2),
    ("CALLOPP", "calls_opponents", 3),
    ("VIEWS", "views", 3),
    ("TALK", "talks_politics", 3),
    ("BELIEF1", "belief_1", 4),
    ("BELIEF2", "belief_2", 4),
]
BLOCK_VARS = [f"T085_BLOCK_ORDER_{i}" for i in range(1, 5)]

# The DOV_INS_EXPVk_* insert texts (Q 181-246 and the V2/V3 copies), word-for-word.
INSERT: dict[str, dict[int, str]] = {
    "GENDER": {1: "Male", 2: "Female"},
    "RACEETH": {
        1: "White American",
        2: "African American",
        3: "Hispanic American",
        4: "Asian American",
    },
    "DESCSLF": {
        1: "Far-left Democrat",
        2: "Democrat",
        3: "Moderate Democrat",
        4: "Independent",
        5: "Moderate Republican",
        6: "Republican",
        7: "Far-right Republican",
    },
    "DEMCON": {1: "Extreme", 2: "Moderate", 3: "Typical for", 4: "Unusual for"},
    "REPCON": {1: "Extreme", 2: "Moderate", 3: "Typical for", 4: "Unusual for"},
    "CALLOPP": {1: "Liars, morons", 2: "Decent, honest"},
    "VIEWS": {
        1: "Anti-American",
        2: "Sexist",
        3: "Racist",
        4: "Anti-Christian",
        5: "Pro-Democracy",
    },
    "TALK": {1: "Almost always", 2: "Sometimes", 3: "Almost never"},
    "BELIEF1": {
        1: "Violent actions are often necessary in politics",
        2: "Nonviolence is always the best political strategy",
    },
    "BELIEF2": {
        1: "It is more important to do what most Americans want than to follow the rules",
        2: "Obeying the law is part of what makes America a democracy",
    },
}
# DOV_INS_EXPVk_POLCON: from DESCSLF (Q 247-254).
POLCON = {
    1: "Democrat",
    2: "Democrat",
    3: "Democrat",
    4: "Independent",
    5: "Republican",
    6: "Republican",
    7: "Republican",
}

INTRO = (
    "In the next set of questions, you will see descriptions of different people along with "
    "some of their beliefs. For each, you will be asked to indicate how extreme you think that "
    "person is, how willing you would be to vote for that person in a local election, and how "
    "much you think this person should be allowed to do a few things."
)
CLAUSE = (
    "(The groups of rows are in the order shown on screen. Within each group except the two "
    "beliefs, the rows were shown in a random order that was not recorded; here they are in "
    "the questionnaire's order.)"
)


def slot_vars(k: int) -> list[str]:
    return [f"P_EXPV{k}_{t}" for t, _, _ in TRAITS]


def condition_vars(k: int) -> list[str]:
    return [*slot_vars(k), *BLOCK_VARS]


def rows_for(codes: dict[str, int]) -> dict[int, list[str]]:
    """The table's rows, "<trait> | <value>", grouped by block in Q's order within each."""
    male = codes["GENDER"] == 1
    him, his, self_ = ("him", "his", "himself") if male else ("her", "her", "herself")
    d = codes["DESCSLF"]
    art = "an" if d == 4 else "a"

    def con(stem: str) -> str:
        c = codes[stem]
        text = INSERT[stem][c]
        return f"{text} {art} {POLCON[d]}" if c in (3, 4) else text

    return {
        1: [
            f"Gender | {INSERT['GENDER'][codes['GENDER']]}",
            f"Race/ethnic identity | {INSERT['RACEETH'][codes['RACEETH']]}",
        ],
        2: [
            f"Describes {self_} as {art} | {INSERT['DESCSLF'][d]}",
            f"Democrats consider {him} to be | {con('DEMCON')}",
            f"Most Republicans consider {him} to be | {con('REPCON')}",
        ],
        3: [
            f"Calls {his} political opponents | {INSERT['CALLOPP'][codes['CALLOPP']]}",
            f"Has views that are | {INSERT['VIEWS'][codes['VIEWS']]}",
            f"Talks about politics | {INSERT['TALK'][codes['TALK']]}",
        ],
        4: [
            f"Belief #1 | {INSERT['BELIEF1'][codes['BELIEF1']]}",
            f"Belief #2 | {INSERT['BELIEF2'][codes['BELIEF2']]}",
        ],
    }


def screen_text(k: int, codes: dict[str, int], order: list[int]) -> str:
    blocks = rows_for(codes)
    table = "\n\n".join("\n".join(blocks[b]) for b in order)
    return f"{INTRO}\n\nConsider the following person:\n\nPerson #{k}:\n\n{table}\n{CLAUSE}"


def answered(row: Any, k: int) -> bool:
    return any(1 <= row[v] <= 7 for v in outcome_vars(k))


def outcome_vars(k: int) -> list[str]:
    return [f"V{k}_Q1", f"V{k}_Q2", f"V{k}_Q3A", f"V{k}_Q3B"]


def task_nums(k: int) -> list[int]:
    return [(k - 1) * 4 + i for i in range(4)]


def build_arms() -> tuple[list[dict[str, Any]], int, int]:
    ds = spss.read(DATA)
    labels = {
        k: {int(c): v for c, v in d.items()}
        for k, d in ds.value_labels.items()
        if k.startswith("P_EXPV")
    }
    # The inserts must name the same level as the .sav's own value labels (DEMCON/REPCON
    # 3-4 carry Q's "for", which the .sav labels drop).
    for k in (1, 2, 3):
        for stem, _, _ in TRAITS:
            for c, text in INSERT[stem].items():
                lab = labels[f"P_EXPV{k}_{stem}"][c]
                if lab != text and lab + " for" != text:
                    raise ValueError(f"P_EXPV{k}_{stem}={c}: Q {text!r} vs .sav {lab!r}")
    arms: list[dict[str, Any]] = []
    index: dict[tuple[int, ...], dict[str, Any]] = {}
    shared = 0
    for k in (1, 2, 3):
        cvars = condition_vars(k)
        for _, row in ds.df.iterrows():
            if not answered(row, k):
                continue
            key = tuple(int(row[c]) for c in cvars)
            codes = dict(zip([t for t, _, _ in TRAITS], key[:10], strict=True))
            order = list(key[10:])
            if sorted(order) != [1, 2, 3, 4]:
                raise ValueError(f"block order is not a permutation of 1..4: {order}")
            text = screen_text(k, codes, order)
            arm = index.get(key)
            if arm is None:
                factors = {short: INSERT[stem][codes[stem]] for stem, short, _ in TRAITS}
                factors["block_order"] = "-".join(str(b) for b in order)
                arm = {
                    "raw_values": dict(zip(condition_vars(1), key, strict=True)),
                    "condition_num": len(arms),
                    "factors": factors,
                    "text": text,
                }
                arm["_slots"] = {k}
                index[key] = arm
                arms.append(arm)
                continue
            if k in arm["_slots"]:
                if (
                    arm["text"] != text
                    and arm.get("items", {}).get(task_nums(k)[0], {}).get("condition_text") != text
                ):
                    raise ValueError(f"one key, two texts in slot {k}: {key}")
                continue
            # The same profile and block order drawn for another person's slot: only the
            # "Person #k" header differs, so that slot's four tasks carry their own text.
            arm["_slots"].add(k)
            shared += 1
            items = arm.setdefault("items", {})
            for t in task_nums(k):
                items[t] = {"condition_text": text}
    for arm in arms:
        del arm["_slots"]
    n_override = sum(1 for a in arms if "items" in a)
    return arms, shared, n_override


GENDER_FILL = "[IF P_EXPV{k}_GENDER=1, SHOW he; IF P_EXPV{k}_GENDER=2, SHOW she]"


def build_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for k in (1, 2, 3):
        q1, q2, q3a, q3b = outcome_vars(k)
        t = task_nums(k)
        cv = condition_vars(k)
        out.append(
            {
                "var": q1,
                "task_num": t[0],
                "question": "On a scale from “Not at all extreme” to “Very extreme”, how would you rate the person described above?",
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": "Not at all extreme",
                    "mid_label": "Moderately extreme",
                    "max_label": "Very extreme",
                },
                "response_recode": {i: i for i in range(1, 6)},
                "condition_vars": cv,
            }
        )
        out.append(
            {
                "var": q2,
                "task_num": t[1],
                "question": (
                    "On a scale from “Definitely would NOT vote” to “Definitely would vote”, how "
                    f"willing would you be to vote for Person #{k} if {GENDER_FILL.format(k=k)} "
                    "were in a local election?"
                ),
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": "Definitely would NOT vote",
                    "mid_label": "Unsure",
                    "max_label": "Definitely would vote",
                },
                "response_recode": {i: i for i in range(1, 6)},
                "condition_vars": cv,
            }
        )
        for var, task, item in (
            (q3a, t[2], "Make a speech in your community"),
            (q3b, t[3], "Teach in your local public schools"),
        ):
            out.append(
                {
                    "var": var,
                    "task_num": task,
                    "question": (
                        f"Still thinking of Person #{k}, how much do you agree or disagree that this "
                        f"person should be allowed to…?\n{item}\nReport only your answer for this item."
                    ),
                    "scale": {
                        "min": 1,
                        "max": 7,
                        "min_label": "Strongly disagree",
                        "mid_label": "Neither agree nor disagree",
                        "max_label": "Strongly agree",
                    },
                    "response_recode": {i: i for i in range(1, 8)},
                    "condition_vars": cv,
                }
            )
    return out


NOTES = """\
TESS 085 (Ethan Busby, Northwestern University; NORC AmeriSpeak, project 8041.085), fielded
21 June - 15 July 2021, web only, English. The .sav has 4,061 rows, CaseId unique. Deposit OSF
hjn6m, Busby1344.zip (its files also sit unpacked at the top of data/raw/hjn6m): the .sav and
.dta (same data; the .sav is read), codebook, project report, NORC card, two questionnaire
versions, the proposal (busby1344.pdf, "TESS-1344.R2 description"), IRB letter and approval
e-mail. This recipe is WRITTEN BY scripts/gen_hjn6m.py (do not edit by hand).
Pictures: the .docx embeds two images, the NORC and AmeriSpeak logos (word/media,
opened); no stimulus picture.

Line citations are 1-based line numbers in
  Q = "8041.085_TESS_085_Busby_vFINALsimple.txt" (textutil from the .docx; the "Survey
      Questions" version NORC delivered with the data). The v6clean version holds the same
      wording plus the programming header.


DESIGN: THREE PROFILES PER PERSON, WITHIN SUBJECT

A single-profile conjoint. Each respondent rated three hypothetical people, "Person #1" to
"Person #3" (V1_Q1 Q 258-318, V2_Q1 Q 430-492, V3_Q1 Q 604-666), each described by ten traits
drawn independently per profile (P_EXPVk_GENDER .. _BELIEF2; inserts Q 181-254 and the V2/V3
copies): gender (2), race/ethnic identity (4), how the person describes themselves (7, from
Far-left Democrat to Far-right Republican), how Democrats and how most Republicans consider
them (4 each: Extreme, Moderate, Typical for / Unusual for a <their own party>), what they call
their political opponents (2), their views (5), how often they talk about politics (3) and two
beliefs (2 each). Checked against the .sav: every insert text names the same level as the
variable's own value label. P_EXPV3_VIEWS never takes 5 "Pro-Democracy" (0 of 4,061; 1,056 /
1,025 / 1,000 / 980 for 1-4), though Q lists it; the data say what was fielded (ledger 148),
so no Person #3 is pro-democracy.

ORDER. Q 123-124: "[RANDOMIZE ORDER OF THE BLOCKS IN TABLE] [RANDOMIZE ORDER OF TRAITS IN
BLOCKS 1, 2, AND 3]", drawn on the example table and kept for all three people ("[DISPLAY
TABLE BLOCKS AND ROWS IN SAME ORDER AS T085_DISPLAY1]", Q 256; V3's directive, Q 603, says
"ROWS" only). The BLOCK order is RECORDED: T085_BLOCK_ORDER_p is the block at position p
(.sav label "[First Position] Trait-Block Order ..."; a permutation of 1-4 for all 4,061), so
it is rendered as each respondent saw it (ledger 114, EFXNLX). The order of the traits WITHIN
blocks 1-3 is NOT recorded (all 95 columns read: no row-order variable), so within a block the
rows are listed in Q's order, and one clause of ours says so (below). Block 4's two beliefs
were not shuffled. This is the riskiest judgement in the recipe: CONVENTIONS' ruling on
unrecorded orders covers choice sets and explicitly not attribute rows in a conjoint profile;
the nearest precedents are del_panel_w4_aid_conjoint_8attr (unrecorded attribute order, listed
in the questionnaire's order) and ledger 155. Nothing here is laid out as if every row's
position were known.

One arm per (ten trait codes, block order) actually shown and answered, keyed on condition_vars
of its slot (P_EXPVk_* and T085_BLOCK_ORDER_1-4), as c38xe and rj3aw do. condition_num is
first-encounter order, slot-major, respondents in file order. A profile that drew no real
answer at all declares no arm. {shared} times the same codes and block order were drawn for
another slot (another respondent's Person #j); the screens then differ only in the "Person #k"
header, so those {n_override} arms carry an item-level condition_text for the other slot's four
tasks (the g59sr mechanism), and the generator refuses a key that would need two texts within
one slot. Factors: the ten traits (Q's insert text as the level) and block_order.


CONDITION TEXT

1. The first paragraph of the opening display T085_DISPLAY1 (Q 125-126), word-for-word.
   DROPPED from that display: "Below is an example of the descriptions you will be asked to
   evaluate:", the example table (its own independent draw, P_EXPE_*), and "Please proceed
   to review the information in the first description." (Q 128-178). The example is an
   earlier screen's draw, not this person, and is not narrated, as earlier people are not
   (rj3aw, xykr7: independent draws in a fixed order); the last sentence cites a position.
2. The person screen (Q 259-310 for Person #1): "Consider the following person:", "Person
   #k:" and the table. The header is kept: Q2 and Q3 name the person by it ("vote for Person
   #2", "Still thinking of Person #2"), as c38xe keeps its candidate numbers.
3. The table: one line per trait, "<trait> | <value>", the trait column with its pronoun and
   article fills resolved (himself/herself, him/her, his/her from the profile's gender; "a" or
   "an" from DESCSLF = 4), the value Q's insert, with "Typical for" / "Unusual for" followed by
   the article and DOV_INS_EXPVk_POLCON (Democrat for DESCSLF 1-3, Independent 4, Republican
   5-7; Q 247-254), e.g. "Unusual for an Independent". Q's own asymmetry kept: "Democrats
   consider" but "Most Republicans consider" (both questionnaire versions; the proposal says
   "Most Democrats"). The Block and # columns of Q's table are programmer columns and are not
   rendered.
   OURS (added): the " | " layout, a blank line between blocks, and the closing clause
   "(The groups of rows are in the order shown on screen. Within each group except the two
   beliefs, the rows were shown in a random order that was not recorded; here they are in the
   questionnaire's order.)"
   "Belief #1" / "Belief #2" are Q's trait labels, not positions in a sequence.
4. The extreme question (Q1) shares the table's page, so it is the outcome, not the condition.
NOT NARRATED: the earlier people (independent draws, fixed order; the ruling for rj3aw and
xykr7). Q2 and Q3 sit on later pages that offer the table in a pop-up ("If you would like to
review the profile of this person, please click here.", survey mechanics, not rendered); the
condition is the table they refer to.


OUTCOMES (12 tasks: four per person)

task 4(k-1)    Vk_Q1, "On a scale from “Not at all extreme” to “Very extreme”, how would you
               rate the person described above?", 1 Not at all extreme .. 5 Very extreme.
task 4(k-1)+1  Vk_Q2, willingness to vote for Person #k "if [he/she] were in a local
               election", the pronoun filled per row from P_EXPVk_GENDER (respondent_vars);
               1 Definitely would NOT vote .. 3 Unsure .. 5 Definitely would vote.
task 4(k-1)+2  Vk_Q3A, should be allowed to "Make a speech in your community";
task 4(k-1)+3  Vk_Q3B, "Teach in your local public schools"; a grid, item order randomised
               and not recorded, one item per row; 1 Strongly disagree .. 7 Strongly agree.
               "Report only your answer for this item." is OURS, added to each grid row
               (CONVENTIONS, "One stem, several labelled answer fields").
Q's "…" kept. Missing: 77 DON'T KNOW, 98 SKIPPED ON WEB, 99 REFUSED (only 98 occurs, 9-30 per
item).
NOT BUILT: PID1-PID4, D3-D5, RELIG, ATTEND (Q 704-806): panel profile re-asks for those
missing them, used as persona.


PERSONA

NORC AmeriSpeak, as 52ymc: AGE, GENDER, EDUC5, RACETHNICITY, INCOME, MARITAL, EMPLOY,
REGION4, HHSIZE, HOME_TYPE, HOUSING, METRO, INTERNET, PHONESERVICE, PartyID7, IDEO, RELIG,
ATTEND. Declared missing, each occurs: PartyID7 -1 Unknown (6), IDEO -1 Unknown (61), RELIG 98
SKIPPED ON WEB (1), ATTEND 98 (3). HHSIZE has no value labels and tops out at 6, which holds
households of 1 to 13 by the HH01..HH18OV counts (344 people): a top code, rendered "6 or
more" rather than as an exact size. RELIG code 1's label is cut by the .sav limit;
restored from Q 776 (apostrophe straightened), as 52ymc.


JEV (recipe_prep, 26 Nov 2026; --file on the .sav, the deposit also has a .dta)

Assignment: Jev answered NONE_OF_THESE (0.37, REVIEW; runner-up P_EXPE_GENDER 0.47). Right in
substance: there is no single assignment column; the manipulation is the 30 trait draws plus
the block order, read from Q. P_EXPE_* is the example table, not a rated profile: OVERRULED.
Persona accepted: AGE, GENDER (1.00), EDUC5 (1.00), RACETHNICITY (0.90, runner-up
P_EXPE_RACEETH 0.07, a profile trait), INCOME (0.90, runner-up INCOME9), EMPLOY, MARITAL,
HHSIZE (1.00), RELIG (0.98). REVIEW, accepted: region REGION4 (0.64, runner-up REGION9 0.29),
the AmeriSpeak convention. Not asked by Jev (capped at 40 of 92 columns): PartyID7, IDEO,
ATTEND, METRO, INTERNET, HOUSING, HOME_TYPE, PHONESERVICE and every outcome; checked by hand.
Labels: 140 asked, 0 disagreements with the regex. Section 4: Jev found no questionnaire
(NONE FOUND, scanned nothing); Q's directives were read by hand: the two RANDOMIZE lines, the
three DISPLAY-IN-SAME-ORDER lines, the gender/article inserts, the grid's RANDOMIZE and the
pop-up lines are the only ones that touch what a respondent saw.
Jev changed no decision.


UK CHECK

Not applicable as a fit test: a Base-set (stage 1) study. US parties and US identities
("Anti-American", "what makes America a democracy").


CHECKED (26 Nov 2026, independent Sonnet checker): no within-block order variable exists (the
clause is honest); block order rendered from T085_BLOCK_ORDER_1-4; persons in fixed order with
independent draws (rj3aw), not narrated; 200 random rows rebuilt, 0 differences; Person #k headers
right in all 48,550 rows.


ANSWER KEY

SocSci210 (ss_stim, 26 Nov 2026): 3 "conditions", which are the three SLOTS (Person #1-#3), and
3 tasks, the extreme rating, the vote, and the two "allowed to" items pooled into one task
(8,088 / 8,097 / 8,093 rows, twice the others). Each condition prints ONE profile for every
respondent in it, so the rows show a profile most of those respondents never saw; their text
also says "Most Democrats" (Q: "Democrats"), "Describes themselves", "consider them" (Q: the
gendered pronoun), "Typical" without "for a <party>", and asks the grid only about making a
speech.
Crosscheck (26 Nov 2026): the same 48,550 rows and the same response distribution; their
conditions 0 / 1 / 2 hold 16,163 / 16,197 / 16,190 rows, exactly our Person #1 / #2 / #3
totals, and their task 2 (24,278) is exactly our Q3A + Q3B. So assignment and responses
agree; the run FAILS on structure only (3 slot "conditions" against our 12,151 profiles, 3
pooled tasks against our 12). Built without --crosscheck.

Ruled 27 Nov 2026 (rich): HHSIZE code 6 is the AmeriSpeak top code, six or more (of the 344 respondents coded 6, 133 have more than six members by HH01..HH18OV), so it is rewritten to read "6 or more", never "6".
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


def build() -> dict[str, Any]:
    arms, shared, n_override = build_arms()
    return {
        "study_id": "hjn6m",
        "source": "tess",
        "title": "Extremism, Incivility and Political Tolerance: A Conjoint (Busby, TESS 085)",
        "data_file": DATA.name,
        "licence": (
            "none stated on the OSF deposit, as for every TESS deposit built here (TESS archived "
            "its projects without reuse terms and has since suspended operations). Not "
            "re-checked against the OSF API for this node in this build. So there is no explicit "
            "grant of redistribution rights for this deposit, and none should be assumed."
        ),
        "comparable_to_socsci210": True,
        "notes": NOTES.replace("{shared}", f"{shared:,}").replace(
            "{n_override}", f"{n_override:,}"
        ),
        "condition": {
            "source_vars": condition_vars(1),
            "factors": [*[s for _, s, _ in TRAITS], "block_order"],
            "considered_and_rejected": {
                "P_EXPE_GENDER": (
                    "P_EXPE_* (ten traits) fill the example table on the opening display; not a "
                    "rated profile, not rendered (see notes)"
                ),
                "T085_DISPLAY1": "the opening display's CONTINUE button, 1 for everyone",
            },
            "arms": arms,
        },
        "outcomes": build_outcomes(),
        "respondent_vars": ["P_EXPV1_GENDER", "P_EXPV2_GENDER", "P_EXPV3_GENDER"],
        "missing_codes": [77, 98, 99],
        "response_recode": {1: 1},
        "persona_label_rewrite": {
            "RELIG": {
                1: (
                    "Protestant (Baptist, Methodist, Non-denominational, Lutheran, Presbyterian, "
                    "Pentecostal, Episcopalian, Reformed, Church of Christ, Jehovah's Witness, etc.)"
                )
            },
            "HHSIZE": {6: "6 or more"},
        },
        "persona_missing": {
            "PartyID7": [-1],
            "IDEO": [-1],
            "RELIG": [98],
            "ATTEND": [98],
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
        print("recipes/hjn6m.yaml differs from the generator: run with --write", file=sys.stderr)
        return 1
    print("recipes/hjn6m.yaml matches the generator")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
