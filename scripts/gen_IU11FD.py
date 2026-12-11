#!/usr/bin/env python3
"""Write recipes/IU11FD_{protest,vote,press}.yaml: when another party attacks yours, should it hit back?

    uv run python scripts/gen_IU11FD.py --prep    # check the deposit and write the coded files
    uv run python scripts/gen_IU11FD.py           # write the three recipes
    uv run python scripts/gen_IU11FD.py --check   # exit 1 if a recipe differs

Janssen L, "When they go low, we kick them: the reciprocal nature of citizens' support for
democratic transgressions". Harvard Dataverse doi:10.7910/DVN/IU11FD (CC0 1.0), replication
package by Lisa Janssen, last updated 21 July 2026. Prolific, adult English nationals in
England, N = 4,040 after the authors' eligibility exclusions (README, "Analysis sample
sizes"). England only here; the US sample is a separate study and is not built.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/IU11FD/, the deposit's Replication.zip unzipped under x/). The data is
England/Posted/Anonymized_data_england.dta (the authors' entry point, "BEFORE recoding");
the authors' England do-file.do; their exported tables (England/Tables/*.rtf); and the
fielded Qualtrics questionnaire, Questionnaires/questionnaire England.pdf, printed from
Qualtrics on 13/02/2025, read through `pdftotext -layout` into questionnaire_england.txt
(written by --prep; its page headers and footers are stripped before any text is matched).

THE DESIGN. Every respondent first answered pre-treatment questions (education, political
interest, satisfaction with democracy, left-right, "which of the Conservative Party and the
Labour Party do you like more", a drag-and-drop ranking of five parties, party
thermometers, social distance), then met ONE of thirteen Qualtrics blocks, then the same
post-treatment questions. The blocks cross three topics (a ban on the other side's
protests, a law making it harder for them to vote, a ban on critical news outlets at press
meetings) with a transgression scenario (T) or none (C), and with a short paragraph of
democracy information (the "prime") or none. The press treatment without the prime is split
into two blocks (TPressRight, TPressLeft) by which outlets are named; that split is not
randomised, see THE PRESS DIRECTION. One recipe per topic, because the three control arms
showed identical (no) text and a topic factor could not be expressed in them: each recipe
has four arms, transgression x democracy information.

THE ASSIGNMENT (no assignment column). The deposit records which block a person met only
through the block's page timers. The do-file's sections 5B and 5C derive `treatment` and
`prime` from which `*Timer_Page_Submit` is non-missing; `derive_authors()` re-implements
those `replace` loops exactly, in their order. `blocks()` reads the thirteen block timers
independently and asserts:
  - every respondent has at most one block timer; 4,031 have exactly one, 9 have none;
  - the 9 have Finished = 0, Progress 15-69, and no answer to any outcome: they stopped
    before the block and are not in any analysis (the authors' Ns total 4,031);
  - the block determines (treatment, prime) identically to the authors' derivation for all
    4,031, and both are blank for the 9;
  - the block Ns equal the published Observations: M1_mlogit (no-prime sample) 3,202
    overall, 1,068 protest, 1,067 vote, 1,067 press; M14 (prime sample) 829, 275, 278, 276;
    M15/M16 (both) 4,031, 1,343, 1,345, 1,343;
  - each block's topic variables, and only those, are answered: RecipProtest is non-blank
    for exactly the four protest blocks, and so on, for the Recip, Mech and Escal sets.

THE PIPED PARTIES. The scenario and every question after it are piped:
  ${q://QID50/ChoiceGroup/UnselectedChoices} and ${q://QID9/ChoiceGroup/ChoiceWithLowestValue}.
QID50 is the "which do you like more, the Labour Party or the Conservative Party" question;
QID9 is the five-party ranking ("Place the party you like the most at the top"). This
reading is forced: UnselectedChoices of a two-option single choice is the one option not
chosen, whereas every option of a ranking is placed, so a ranking has no unselected choice;
ChoiceWithLowestValue is defined for questions whose choices carry values (a ranking's are
its ranks), and a single choice has none. So the scenario's attacking party ("out_party",
the do-file's name) is the one of Labour and Conservative the person did NOT pick, and the
attacked party ("in_party") is the party they ranked 1, their most liked. Proved from the
deposit (all asserted):
  - OutParty's value labels are the choice texts, 1 "the Conservative Party", 2 "the Labour
    Party": the code is the party picked, so the piped out-party is the other one;
  - PartyRank_1..5 hold ranks (each person's five are a permutation of 1..5), indexed as
    the do-file's thermometers are (section 5D pairs PartyRank_k with AP_k, whose comment
    reads AP_1 Labour, AP_2 Conservative, AP_3 Reform UK, AP_4 Liberal Democrats, AP_5 Green,
    the questionnaire's thermometer order). Each rank correlates far more strongly
    (negatively) with its own party's thermometer than with any other (asserted);
  - the survey ends at once for anyone whose rank-1 party is the out-party (the
    questionnaire's PartyFailedAttention block; the do-file's "failed attention check party
    rank" drop). That check exists because those people's scenario would have one party
    attack itself, and in the deposit no one's rank-1 party is their out-party (asserted);
  - the authors' own robustness check 9I ("mismatch freedom of press") codes a respondent
    by OutParty and their rank-1 party in exactly this way.
The party words are the questionnaire's choice texts: "the Labour Party", "the Conservative
Party", "Reform UK", "the Liberal Democrats", "the Green Party" (lower-case "the", as the
choices read; every piped place is mid-sentence). Written into the rows through
`value_fills` (CONVENTIONS, "A per-respondent value the deposit does hold"), from the coded
columns `out_party` and `in_party`, each mapping written out in the recipe.

THE PRESS DIRECTION. The press scenario names "critical right-leaning news outlets,
including The Daily Telegraph" in one version and "critical left-leaning news outlets,
including The Guardian" in the other; the press question then asks about the opposite
outlets (RecipPressRight / RecipPressLeft, whose value labels carry the full options). Which
version a person met is fixed by OutParty, with no exception in any of the six press
blocks (asserted): an out-party of Labour bans the right-leaning outlets (block TPressRight,
or TPrimePress's TPrimePressRightTime page) and the question asks about the left-leaning
ones (RecipPressLeft, MechPressLeft_*, EscalPressLeft_1); an out-party of Conservative the
reverse. Every press control saw the question matching their OutParty too. So the outlets
are a per-respondent fill like the parties (`scenario_outlets`, `reciprocal_outlets`, keyed
on out_party), not an arm, and the Right/Left variables are merged into one column per
question in the coded file. The authors' 9I check ("mismatch") is about exactly the people
for whom this rule names outlets friendly to their own party (an in-party of the Liberal
Democrats or the Greens asked about banning the Guardian); their rows show what they saw.

THE CONDITION. Per topic: control, the sentinel "No stimulus was shown; the question was
asked of everyone." (CONVENTIONS; 3pcdm's control arm uses it the same way); democracy
information alone, the prime paragraph word-for-word; transgression, "Imagine the
following:" and the scenario; both, the prime then "Imagine the following:" and the
scenario, the order of the questionnaire's TPrime blocks (the prime and the scenario are on
two pages, as the blocks' two timers show). Dropped from every arm: the block's opening
"You are almost halfway through the survey. In the next part of the survey, you are
presented with a political scenario. Please read carefully and answer the remaining
questions." It is survey mechanics with a position in the sequence (CONVENTIONS, "Sequence
signposting"), and it is identical in all twelve blocks, controls included.

OUTCOMES (task_num), each in the questionnaire's words with the piping filled, checked
against the questionnaire and, where the deposit carries them in full, against its value
labels:
  0 Recip: "Amongst politicians of <in>, there is a discussion about how they should handle
    protests in the UK [voting rules in the UK / critical media at their press meetings].
    What would you like to see them do?", the two options listed (nominal 1-2). 3 "Don't
    know" dropped. The options are word-for-word the deposit's value labels, including the
    protest "should not" option's "prohibit protests" (without "political").
  1-3 Mech_1..3 (the do-file's fairness, revenge, normal): "Imagine that <in> would decide
    to take action to <the same act against out>. To what extent would you agree with the
    following statements:" and one statement: "This restores fairness in politics", "This
    is necessary to punish <out>", "This is a normal way to react in politics". 1 Strongly
    disagree .. 5 Strongly agree (the deposit's labels; the PDF's grid header is clipped).
  4 Escal: "Within <in>, there are also politicians who prefer a different course of
    action. On a scale from 0 to 10, can you rate to what extent you would approve of the
    following:" and the escalated action. 0 Strongly disapprove, 5 Neither approve nor
    disapprove, 10 Strongly approve (the questionnaire's scale). Its "Don't know" leaves the
    cell blank in the deposit, so nothing to drop.
  5-7 Democracy_1..3: "To what extent do you agree with the following statements?" and one
    of the three statements; 1 Strongly disagree .. 5 Strongly agree, 3 "Neither disagree
    nor agree" (the deposit's label; note the reversed order against Mech's).
  8-10 DemImport_1..3: "In your opinion, how important are the following characteristic for
    democratic government?" (sic, "characteristic") and one item; 1 Not at all important ..
    5 Extremely important; 6 "Don't know" dropped.
Asked of everyone after the block, so outcomes of the scenario like the rest (the paper's
DemSupport is the mean of Democracy_1..3). Every Escal and Mech answer was asked whatever
the person answered at Recip (the deposit has Mech answers from all three Recip answers).
NOT BUILT: the two free-text explanations (OpenRecip*) and the debrief comment.

WHO. 4,040 in the deposit; 9 never reached a block (above). 26 more are excluded as
WITHDRAWN: their Prolific submission status is RETURNED (they left the study before the end,
Progress 15-96, Finished = 0), and Prolific's export carries CONSENT_REVOKED in every one of
their demographic fields, for exactly these 26 and no one else (asserted). Five of them are
among the 9 who never reached a block, so 21 assigned people are excluded. The consent page
says "At all times, you can refuse to participate in the study"; a returned submission with
consent revoked is that refusal, and a4y7s_study2 already refuses CONSENT_REVOKED rows. The
authors keep them (all 21 answered Recip, one "Don't know"), so the answer key adds their deposit answers back to
the built rows to reproduce the published tables exactly, and states the built-only Ns.
The 16 TIMED-OUT and 2 with no Prolific status are kept: nothing says they withdrew.
Final: 4,010 people, 1,336 protest, 1,341 vote, 1,333 press (asserted).

PERSONA. Prolific's own records, merged into the deposit by the authors (the a4y7s and
rhfd6 precedent): age; sex; ethnicity (`ethnicitysimplified`, crosswalk scheme
uk_ons_five_group_short); education (`highesteducationlevelcompleted`, Prolific's seven
labels, scheme uk_rjtvg8_qualtrics_7, which maps them to the merged canonical levels);
employment (scheme uk_prolific_rhfd6; Prolific's "Not in paid work (e.g. homemaker',
'retired or disabled)" carries two stray export quote marks, removed as typography, as in
rhfd6 and a4y7s); student status, country of birth and nationality (extras, as in rhfd6).
Left blank: DATA_EXPIRED, "Prefer not to say", and the 2 people with no Prolific record.
Not mapped: country of residence and Prolific's nationality (UK) region (everyone England,
the eligibility screen), `Language` (the export does not say first or fluent), and the
survey's own education question `Educ` (a second record of the same attribute, on an
international ladder, "Primary education (e.g., elementary school)", that no UK crosswalk
holds; the do-file itself prefers Prolific's in the descriptives).
PARTY PREFERENCE IS PERSONA (ruled by rich, 11 Dec 2026). The maker first left every
pre-scenario political answer out, as sitting in the outcomes' domain (EFXNLX's ruling);
that left the rows naming the attacked party without saying it was the respondent's own,
which is the whole design. rich ruled that the persona carries the person's own answers to
the two questions the scenario pipes, both asked before the block:
  - the Labour/Conservative question (OutParty), labelled with its fielded wording and
    valued with the party picked (OutParty's value label, the choice text);
  - the party placed at the top of the five-party ranking (PartyRank_k = 1), labelled with
    the ranking question's fielded wording up to "Place the party you like the most at the
    top";
  - the full ranking, most to least liked, labelled with the wording up to "from most to
    least liked", the five choice texts joined by ", " (it renders cleanly; every ranking
    is a complete permutation, asserted).
Each label is the questionnaire's words with only the final "?" or "." dropped, so the
rendered line reads "...: the Labour Party" (asserted in the questionnaire). This does not
make the answer derivable by substitution (CONVENTIONS, the IP 9.16 ruling): the condition
names the parties but states no attitude for anyone. STILL OUT, as in the outcomes'
domain: interest in politics, satisfaction with democracy, left-right self-placement, the
party thermometers and the two social-distance items.

UK FIT. An English sample, UK parties, UK newspapers and UK institutions throughout.

JEV. scripts/recipe_prep.py was NOT run (paid calls; the brief allowed none). Its four
questions are answered from the files: the assignment is the block timers (above); the
persona is Prolific's demographics; the non-answers are Recip's 3 and DemImport's 6
"Don't know", and Prolific's DATA_EXPIRED / CONSENT_REVOKED / "Prefer not to say"; the
questionnaire's only directives are the two pipes, resolved above.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from functools import cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "IU11FD"
RAW = REPO / "data" / "raw" / STUDY_ID
REPL = RAW / "x" / "Replication"
DTA = REPL / "England" / "Posted" / "Anonymized_data_england.dta"
DOFILE = REPL / "England" / "England do-file.do"
TABLES = REPL / "England" / "Tables"
QUEX_PDF = REPL / "Questionnaires" / "questionnaire England.pdf"
QUEX_TXT = RAW / "questionnaire_england.txt"  # pdftotext -layout of QUEX_PDF

TOPICS = ("protest", "vote", "press")


def recipe_path(topic: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{topic}.yaml"


def data_file(topic: str) -> str:
    return f"{STUDY_ID}_{topic}.csv"


LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/IU11FD (read 11 Dec "
    "2026). Replication package by Lisa Janssen, last updated 21 July 2026."
)
PAPER = (
    "Janssen L, \"When they go low, we kick them: the reciprocal nature of citizens' support "
    'for democratic transgressions". Harvard Dataverse doi:10.7910/DVN/IU11FD.'
)

# ---------------------------------------------------------------------------
# The instrument, word-for-word (typography normalised), piping as fill markers
# ---------------------------------------------------------------------------

OUT_PIPE = "${q://QID50/ChoiceGroup/UnselectedChoices}"
IN_PIPE = "${q://QID9/ChoiceGroup/ChoiceWithLowestValue}"

# PartyRank_k / AP_k index -> (key, the ranking question's choice text).
PARTIES: dict[int, tuple[str, str]] = {
    1: ("labour", "the Labour Party"),
    2: ("conservative", "the Conservative Party"),
    3: ("reform", "Reform UK"),
    4: ("libdem", "the Liberal Democrats"),
    5: ("green", "the Green Party"),
}
PARTY_TEXT = dict(PARTIES.values())
# The ranking's choices in the order the printed questionnaire shows them.
RANKING_DISPLAY = ("libdem", "green", "reform", "labour", "conservative")
# OutParty code (= the party PICKED, per its value labels) -> key of the party NOT picked.
OUT_PARTY_OF = {1: "labour", 2: "conservative"}
OUTPARTY_LABELS = {1: "the Conservative Party", 2: "the Labour Party"}

RIGHT_OUTLETS = "right-leaning news outlets, including The Daily Telegraph"
LEFT_OUTLETS = "left-leaning news outlets, including The Guardian"
# out_party -> (outlets the scenario's attacker bans, outlets the questions ask about).
OUTLETS = {"labour": (RIGHT_OUTLETS, LEFT_OUTLETS), "conservative": (LEFT_OUTLETS, RIGHT_OUTLETS)}

INTRO = (
    "You are almost halfway through the survey. In the next part of the survey, you are "
    "presented with a political scenario. Please read carefully and answer the remaining "
    "questions."
)
NO_STIMULUS = "No stimulus was shown; the question was asked of everyone."
IMAGINE = "Imagine the following:"

PRIME = {
    "protest": (
        "In the UK, the freedom of assembly permits people to join and organise protests. "
        "Protests are public gatherings where people come together to show their support or "
        "disagreement with a political issue that they find important. It is a way for "
        "individuals and groups to speak up about issues they care about."
    ),
    "vote": (
        "In the UK, every eligible citizen has the right to vote in general elections. Voting "
        "is the act of expressing one's political preferences by casting a ballot on election "
        "day. It provides citizens with an opportunity to have a say in the governance of the "
        "country."
    ),
    "press": (
        "In the UK, there is freedom of the press. This means that journalists and media "
        "outlets can report news and express their opinions without restrictions or "
        "interference from the government. This ensures that all citizens have access to "
        "diverse viewpoints and uncensored information."
    ),
}

# The act, as the scenario states it (attacker = out) and as the questions state it
# (actor = in, target = out). {A}/{T} are filled below with the markers.
SCENARIO = {
    "protest": (
        "Politicians from {{out_party}} have taken action to prohibit political protests by "
        "supporters of {{in_party}}. Politicians from {{in_party}} are now considering how "
        "they should respond to this act."
    ),
    "vote": (
        "Politicians from {{out_party}} have taken action to pass a law that would make it "
        "more difficult for supporters of {{in_party}} to cast their vote during the next "
        "election. Politicians from {{in_party}} are now deliberating how they should respond "
        "to this act."
    ),
    "press": (
        "Politicians from {{out_party}} have taken action to prohibit critical "
        "{{scenario_outlets}}, from attending their press meetings. Politicians from "
        "{{in_party}} are now considering how they should respond to this act."
    ),
}
ACT = {
    "protest": "take action to prohibit political protests by supporters of {{out_party}}",
    "vote": (
        "take action to pass a law that would make it more difficult for supporters of "
        "{{out_party}} to cast their vote during the next election"
    ),
    "press": (
        "take action to prohibit critical {{reciprocal_outlets}}, from attending their press "
        "meetings"
    ),
}
NOT_ACT = {
    "protest": "not take action to prohibit protests by supporters of {{out_party}}",
    "vote": (
        "not take action to pass a law that would make it more difficult for supporters of "
        "{{out_party}} to cast their vote during the next election"
    ),
    "press": (
        "not take action to prohibit critical {{reciprocal_outlets}}, from attending their "
        "press meetings"
    ),
}
HANDLE = {
    "protest": "protests in the UK",
    "vote": "voting rules in the UK",
    "press": "critical media at their press meetings",
}
ESCALATION = {
    "protest": (
        "should propose to order arrests of supporters of {{out_party}} that participate in "
        "unauthorised protests."
    ),
    "vote": (
        "should propose changes to voter registration procedures that create additional "
        "barriers for supporters of {{out_party}} to cast their vote."
    ),
    "press": (
        "should propose to revoke the press credentials of journalists affiliated with these "
        "outlets to bar them from covering any official events."
    ),
}


def recip_stem(topic: str) -> str:
    return (
        f"Amongst politicians of {{{{in_party}}}}, there is a discussion about how they should "
        f"handle {HANDLE[topic]}. What would you like to see them do?"
    )


def recip_options(topic: str) -> tuple[str, str]:
    return (
        f"Politicians from {{{{in_party}}}} should {ACT[topic]}.",
        f"Politicians from {{{{in_party}}}} should {NOT_ACT[topic]}.",
    )


def mech_stem(topic: str) -> str:
    return (
        f"Imagine that {{{{in_party}}}} would decide to {ACT[topic]}. To what extent would you "
        "agree with the following statements:"
    )


MECH_ITEMS = (
    "This restores fairness in politics",
    "This is necessary to punish {{out_party}}",
    "This is a normal way to react in politics",
)
ESCAL_STEM = (
    "Within {{in_party}}, there are also politicians who prefer a different course of "
    "action. On a scale from 0 to 10, can you rate to what extent you would approve of the "
    "following:"
)


def escal_item(topic: str) -> str:
    return (
        f"Politicians from {{{{in_party}}}} should {ACT[topic]}. On top of that, politicians "
        f"from {{{{in_party}}}} {ESCALATION[topic]}"
    )


DEMOCRACY_STEM = "To what extent do you agree with the following statements?"
DEMOCRACY_ITEMS = (
    "It is important to live in a country that is governed democratically",
    "A democratic political system is a good way of governing the UK",
    "Democracy may have problems, but it is better than any other form of government",
)
DEMIMPORT_STEM = (
    "In your opinion, how important are the following characteristic for democratic government?"
)
DEMIMPORT_ITEMS = (
    "Government protects individuals' right to engage in peaceful protests",
    "All eligible citizens have equal opportunity to vote",
    "Government does not interfere with journalists or news organizations",
)

RECIP_DONT_KNOW = 3
DEMIMPORT_DONT_KNOW = 6
AGREE = {1: "Strongly disagree", 3: "Neither agree nor disagree", 5: "Strongly agree"}
DEMOCRACY = {1: "Strongly disagree", 3: "Neither disagree nor agree", 5: "Strongly agree"}
IMPORTANT = {1: "Not at all important", 3: "Moderately important", 5: "Extremely important"}
APPROVE = {0: "Strongly disapprove", 5: "Neither approve nor disapprove", 10: "Strongly approve"}

# ---------------------------------------------------------------------------
# The blocks
# ---------------------------------------------------------------------------

# Block -> (topic, treatment, prime, its Page Submit timer). The thirteen blocks.
BLOCKS: dict[str, tuple[str, int, int, str]] = {
    "CProtest": ("protest", 0, 0, "CProtestTimer_Page_Submit"),
    "CVote": ("vote", 0, 0, "CVoteTimer_Page_Submit"),
    "CPress": ("press", 0, 0, "CPressTimer_Page_Submit"),
    "TProtest": ("protest", 1, 0, "TProtestTimer_Page_Submit"),
    "TVote": ("vote", 1, 0, "TVoteTimer_Page_Submit"),
    "TPressRight": ("press", 1, 0, "TPressRightTimer_Page_Submit"),
    "TPressLeft": ("press", 1, 0, "TPressLeftTimer_Page_Submit"),
    "CPrimeProtest": ("protest", 0, 1, "CPrimeProtestTimer_Page_Submit"),
    "CPrimeVote": ("vote", 0, 1, "CPrimeVoteTimer_Page_Submit"),
    "CPrimePress": ("press", 0, 1, "CPrimePressTimer_Page_Submit"),
    "TPrimeProtest": ("protest", 1, 1, "TPrimeProtestTimer_Page_Submit"),
    "TPrimeVote": ("vote", 1, 1, "TPrimeVoteTimer_Page_Submit"),
    "TPrimePress": ("press", 1, 1, "TPrimePressTimer_Page_Submit"),
}
# Scenario pages within TPrimePress, by direction; TPressRight/Left are their own blocks.
PRIME_PRESS_PAGES = {
    "right": "TPrimePressRightTime_Page_Submit",
    "left": "TPrimePressLeftTimer_Page_Submit",
}

# The do-file's sections 5B and 5C, variable lists in their order.
DO_TREAT_0 = [
    "CPrimeProtestTimer_Page_Submit", "CPrimeVoteTimer_Page_Submit",
    "CPrimePressTimer_Page_Submit", "CProtestTimer_Page_Submit", "CVoteTimer_Page_Submit",
    "CPressTimer_Page_Submit",
]  # fmt: skip
DO_TREAT_1 = [
    "TPrimeProtestTimer_Page_Submit", "TPrimeVoteTimer_Page_Submit",
    "TPrimePressTimer_Page_Submit", "TProtestTimer_Page_Submit", "TVoteTimer_Page_Submit",
    "TPressLeftTimer_Page_Submit", "TPressRightTimer_Page_Submit",
]  # fmt: skip
DO_PRIME_0 = [
    "CProtestTimer_Page_Submit", "CVoteTimer_Page_Submit", "CPressTimer_Page_Submit",
    "TProtestTimer_Page_Submit", "TVoteTimer_Page_Submit", "TPressLeftTimer_Page_Submit",
    "TPressRightTimer_Page_Submit",
]  # fmt: skip
DO_PRIME_1 = [
    "CPrimeProtestTimer_Page_Submit", "CPrimeVoteTimer_Page_Submit",
    "CPrimePressTimer_Page_Submit", "TPrimeProtestTimer_Page_Submit",
    "TPrimeVoteTimer_Page_Submit", "TPrimePressTimer_Page_Submit",
]  # fmt: skip

# The published Observations: (topic or "all", treatment-sample) -> N. M1_mlogit is the
# no-prime sample, M14 the prime sample, M15/M16 both.
PUBLISHED_N = {
    ("no_prime", "all"): 3202, ("no_prime", "protest"): 1068,
    ("no_prime", "vote"): 1067, ("no_prime", "press"): 1067,
    ("prime", "all"): 829, ("prime", "protest"): 275,
    ("prime", "vote"): 278, ("prime", "press"): 276,
    ("both", "all"): 4031, ("both", "protest"): 1343,
    ("both", "vote"): 1345, ("both", "press"): 1343,
}  # fmt: skip
UNREACHED = 9  # never reached a block
WITHDRAWN = 26  # Prolific status RETURNED, consent revoked
WITHDRAWN_UNREACHED = 5  # of whom this many also never reached a block
FINAL_N = {"protest": 1336, "vote": 1341, "press": 1333}

# Topic -> deposit variables per question; press has a Right and a Left version.
TOPIC_VAR = {"protest": "Protest", "vote": "Vote", "press": "Press"}


def deposit_vars(topic: str, side: str | None = None) -> dict[str, str]:
    """Coded column -> deposit variable, for one topic (press: one side)."""
    t = TOPIC_VAR[topic] + (side or "")
    out = {"Recip": f"Recip{t}", "Escal": f"Escal{t}_1"}
    out |= {f"Mech_{k}": f"Mech{t}_{k}" for k in (1, 2, 3)}
    return out


def topic_var_sets(topic: str) -> list[dict[str, str]]:
    if topic == "press":
        return [deposit_vars(topic, "Right"), deposit_vars(topic, "Left")]
    return [deposit_vars(topic)]


COMMON = [f"Democracy_{k}" for k in (1, 2, 3)] + [f"DemImport_{k}" for k in (1, 2, 3)]

# Persona: field -> Prolific column; values that are not answers.
PERSONA_VARS = {
    "age": "age",
    "sex": "sex",
    "ethnicity": "ethnicitysimplified",
    "education": "highesteducationlevelcompleted",
    "employment": "employmentstatus",
    "student_status": "studentstatus",
    "country_of_birth": "countryofbirth",
    "nationality": "nationality",
}
# Coded column -> persona label: the fielded wording, final "?" or "." dropped.
PARTY_PERSONA = {
    "party_like_more": (
        "We would like you to think of the Conservative Party and the Labour Party. If you "
        "have to choose, which of these two parties would you say you like more"
    ),
    "party_ranked_first": (
        "We would like you to think of the following political parties. According to your own "
        "views, please rank these parties from most to least liked. Place the party you like "
        "the most at the top"
    ),
    "party_ranking": (
        "We would like you to think of the following political parties. According to your own "
        "views, please rank these parties from most to least liked"
    ),
}
EXPIRED = "DATA_EXPIRED"
REVOKED = "CONSENT_REVOKED"
NOT_ANSWERS = {"", EXPIRED, REVOKED, "Prefer not to say"}
EMPLOYMENT_EXPORT = "Not in paid work (e.g. homemaker', 'retired or disabled)"
EMPLOYMENT_PROLIFIC = "Not in paid work (e.g. homemaker, retired or disabled)"

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "\u200b": ""}


def norm(raw: str) -> str:
    """Typography and spacing only."""
    s = raw
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def piped(text: str, outlets: tuple[str, str] | None = None) -> str:
    """Our marker text back as Qualtrics printed it (outlets filled, being fixed text there)."""
    s = text.replace("{{out_party}}", OUT_PIPE).replace("{{in_party}}", IN_PIPE)
    if outlets is not None:
        s = s.replace("{{scenario_outlets}}", outlets[0])
        s = s.replace("{{reciprocal_outlets}}", outlets[1])
    assert "{{" not in s, s
    return s


# ---------------------------------------------------------------------------
# The printed instrument
# ---------------------------------------------------------------------------

_PAGE_LINE = re.compile(
    r"^\s*(\d{2}/\d{2}/\d{4}, \d{2}:\d{2}\s+Qualtrics Survey Software|\d+/18)\s*$"
)


def write_quex_txt() -> None:
    subprocess.run(["pdftotext", "-layout", str(QUEX_PDF), str(QUEX_TXT)], check=True)


@cache
def quex() -> str:
    """The questionnaire as one normalised string, page headers and footers removed."""
    lines = [ln for ln in QUEX_TXT.read_text().splitlines() if not _PAGE_LINE.match(ln)]
    return norm("\n".join(lines))


def check_instrument() -> None:
    """Every word we write is in the fielded questionnaire, as often as its blocks say."""
    q = quex()
    assert q.count(INTRO) == 12, q.count(INTRO)  # every C, T, CPrime, TPrime block
    assert q.count(IMAGINE) == 8  # T and TPrime: protest, vote, press right, press left
    for topic in TOPICS:
        assert q.count(PRIME[topic]) == 2, topic  # CPrime and TPrime
        sides = [OUTLETS["labour"], OUTLETS["conservative"]] if topic == "press" else [None]
        for outlets in sides:
            scen = piped(f"{IMAGINE} {SCENARIO[topic]}", outlets)
            assert q.count(scen) == 2, (topic, outlets)  # T and TPrime
            stem, (yes, no) = recip_stem(topic), recip_options(topic)
            assert piped(f"{stem} {yes} {no} Don't know", outlets) in q, (topic, outlets)
            assert piped(mech_stem(topic), outlets) in q, (topic, outlets)
            assert piped(f"{ESCAL_STEM} {escal_item(topic)}", outlets) in q, (topic, outlets)
    for item in MECH_ITEMS:
        assert q.count(piped(item)) == 4, item  # protest, vote, press right, press left
    assert q.count(piped(ESCAL_STEM)) == 4
    # The 0-10 legend, printed in columns over two lines: "Strongly / disapprove",
    # "Neither approve / nor disapprove", "Strongly / approve", "Don't / know".
    legend = "Strongly Neither approve Strongly Don't disapprove nor disapprove approve know"
    assert q.count(legend) == 4
    assert q.count(DEMOCRACY_STEM) == 2  # the social-distance grid before, and this one
    for item in DEMOCRACY_ITEMS + DEMIMPORT_ITEMS:
        assert q.count(item) == 1, item
    assert DEMIMPORT_STEM in q
    # The choice texts the pipes print, and the questions they come from.
    assert (
        "If you have to choose, which of these two parties would you say you like more? "
        "the Labour Party the Conservative Party" in q
    )
    assert (
        "Place the party you like the most at the top and the party you like the least at the "
        "bottom." in q
    )
    ranking = q.split("in your preferred order.")[1].split("PartyFailedAttention")[0].strip()
    assert ranking == " ".join(PARTY_TEXT[k] for k in RANKING_DISPLAY), ranking
    assert "Attention Check Failed We regret to inform you that you did not pass" in q
    for label in PARTY_PERSONA.values():
        assert label in q, label


# ---------------------------------------------------------------------------
# The deposit
# ---------------------------------------------------------------------------


@cache
def dta() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_dta(str(DTA))
    return df, meta


def num(s: pd.Series) -> pd.Series:
    """A Stata column (some are stored as strings of digits) as nullable integers."""
    return pd.to_numeric(s.replace("", np.nan), errors="raise").astype("Int64")


def derive_authors(df: pd.DataFrame) -> pd.DataFrame:
    """The do-file's sections 5B and 5C, replace by replace."""
    treatment = pd.Series(np.nan, index=df.index)
    for var in DO_TREAT_0:
        treatment[df[var].notna()] = 0
    for var in DO_TREAT_1:
        treatment[df[var].notna()] = 1
    prime = pd.Series(np.nan, index=df.index)
    for var in DO_PRIME_0:
        prime[df[var].notna()] = 0
    for var in DO_PRIME_1:
        prime[df[var].notna()] = 1
    return pd.DataFrame({"treatment": treatment, "prime": prime})


def block_of(b: Any, i: int) -> Any:
    """Field i of a block's (topic, treatment, prime, timer), or NaN for no block."""
    return BLOCKS[b][i] if isinstance(b, str) else np.nan


def blocks(df: pd.DataFrame) -> pd.Series:
    """Each respondent's one block (None for those who reached none), checked."""
    seen = pd.DataFrame({b: df[timer].notna() for b, (_, _, _, timer) in BLOCKS.items()})
    per = seen.sum(axis=1)
    assert set(per) <= {0, 1}, per.value_counts()
    assert (per == 0).sum() == UNREACHED
    return seen.idxmax(axis=1).where(per == 1)


def check_deposit() -> None:
    df, meta = dta()
    vl = meta.variable_value_labels
    assert df.shape == (4040, 149) and df["ResponseId"].is_unique
    block = blocks(df)
    # The 9 who reached no block stopped early and answered nothing after it.
    gone = block.isna()
    outcome_vars = [v for t in TOPICS for vs in topic_var_sets(t) for v in vs.values()]
    assert (df.loc[gone, "Finished"] == 0).all()
    assert df.loc[gone, "Progress"].between(15, 69).all()
    assert df.loc[gone, outcome_vars + COMMON].isna().all().all()
    # The block is the authors' (treatment, prime), for everyone.
    authors = derive_authors(df)
    mine = pd.DataFrame(
        {
            "treatment": block.map(lambda b: block_of(b, 1)),
            "prime": block.map(lambda b: block_of(b, 2)),
        }
    )
    pd.testing.assert_frame_equal(authors.astype(float), mine.astype(float))
    # Block Ns are the published Observations.
    topic = block.map(lambda b: block_of(b, 0))
    prime = mine["prime"]
    for (sample, t), n in PUBLISHED_N.items():
        keep = topic.notna() if t == "all" else topic.eq(t)
        if sample != "both":
            keep &= prime.eq(1 if sample == "prime" else 0)
        assert keep.sum() == n, (sample, t, keep.sum(), n)
    # Each block answers its own topic's variables and no other topic's.
    for t in TOPICS:
        mine_t = topic.eq(t)
        for vs in topic_var_sets(t):
            for var in vs.values():
                assert df.loc[~mine_t, var].isna().all(), var
        recips = [vs["Recip"] for vs in topic_var_sets(t)]
        assert df.loc[mine_t, recips].notna().sum(axis=1).le(1).all()
    # The piping: OutParty is the party picked; ranks are permutations; no one ranks their
    # out-party first; each rank is its own party's thermometer's strongest correlate.
    assert vl["OutParty"] == OUTPARTY_LABELS
    ranks = df[[f"PartyRank_{k}" for k in PARTIES]].to_numpy()
    assert (np.sort(ranks, axis=1) == np.arange(1, 6)).all()
    top = ranks.argmin(axis=1) + 1
    out_index = df["OutParty"].map({1: 1, 2: 2}).to_numpy()  # OutParty 1 -> Labour (index 1)
    assert set(df["OutParty"]) == {1, 2}
    assert not (top == out_index).any()
    for k in PARTIES:
        therm = pd.to_numeric(df[f"AP_{k}"], errors="coerce")
        corr = [therm.corr(df[f"PartyRank_{j}"]) for j in PARTIES]
        assert int(np.argmin(corr)) + 1 == k and corr[k - 1] < -0.5, (k, corr)
    # The press direction is OutParty's, in all six press blocks.
    out = df["OutParty"].map(OUT_PARTY_OF)
    right_scenario = (
        df["TPressRightTimer_Page_Submit"].notna() | df[PRIME_PRESS_PAGES["right"]].notna()
    )
    left_scenario = (
        df["TPressLeftTimer_Page_Submit"].notna() | df[PRIME_PRESS_PAGES["left"]].notna()
    )
    tprime = block.eq("TPrimePress")
    assert (right_scenario ^ left_scenario)[topic.eq("press") & mine["treatment"].eq(1)].all()
    assert (
        tprime == (df[PRIME_PRESS_PAGES["right"]].notna() | df[PRIME_PRESS_PAGES["left"]].notna())
    ).all()
    assert out[right_scenario].eq("labour").all() and out[left_scenario].eq("conservative").all()
    press = topic.eq("press")
    right_q, left_q = deposit_vars("press", "Right"), deposit_vars("press", "Left")
    answered_left = df[list(left_q.values())].notna().any(axis=1)
    answered_right = df[list(right_q.values())].notna().any(axis=1)
    assert not (answered_left & answered_right).any()
    assert out[press & answered_left].eq("labour").all()
    assert out[press & answered_right].eq("conservative").all()
    # Value labels: the Recip options, word-for-word, with the pipes.
    for t in TOPICS:
        sides = (
            [
                (deposit_vars(t, "Right"), OUTLETS["conservative"]),
                (deposit_vars(t, "Left"), OUTLETS["labour"]),
            ]
            if t == "press"
            else [(deposit_vars(t), None)]
        )
        for vs, outlets in sides:
            yes, no = recip_options(t)
            assert {k: norm(v) for k, v in vl[vs["Recip"]].items()} == {
                1: piped(yes, outlets),
                2: piped(no, outlets),
                RECIP_DONT_KNOW: "Don't know",
            }, vs["Recip"]
            for k in (1, 2, 3):
                labels = vl[vs[f"Mech_{k}"]]
                assert {c: labels[c] for c in AGREE} == AGREE and len(labels) == 5
            assert vs["Escal"] not in vl
            assert set(num(df[vs["Escal"]]).dropna()) <= set(range(11))
            assert set(num(df[vs["Recip"]]).dropna()) <= {1, 2, 3}
            for k in (1, 2, 3):
                assert set(num(df[vs[f"Mech_{k}"]]).dropna()) <= set(range(1, 6))
    labels = meta.column_names_to_labels
    for k, item in enumerate(DEMOCRACY_ITEMS, 1):
        var = f"Democracy_{k}"
        assert {c: vl[var][c] for c in DEMOCRACY} == DEMOCRACY and len(vl[var]) == 5
        assert set(num(df[var]).dropna()) <= set(range(1, 6))
        assert (DEMOCRACY_STEM + " - " + item).startswith(labels[var]), var
    for k, item in enumerate(DEMIMPORT_ITEMS, 1):
        var = f"DemImport_{k}"
        got = {c: norm(vl[var][c]) for c in IMPORTANT}
        assert got == IMPORTANT and vl[var][DEMIMPORT_DONT_KNOW] == "Don't know", var
        assert set(num(df[var]).dropna()) <= set(range(1, 7))
        assert (DEMIMPORT_STEM + " - " + item).startswith(norm(labels[var])), var
    # Withdrawn: RETURNED, consent revoked in every Prolific field, for the same 26.
    returned = df["status"].eq("RETURNED")
    assert returned.sum() == WITHDRAWN
    assert (df.loc[returned, "Finished"] == 0).all()
    revoked = df[list(PERSONA_VARS.values())].eq(REVOKED)
    assert revoked[returned].all().all() and not revoked[~returned].any().any()
    assert (returned & gone).sum() == WITHDRAWN_UNREACHED
    # Every Prolific value is an answer, or one of the non-answers above.
    assert set(df["employmentstatus"]) >= {EMPLOYMENT_EXPORT}
    age = pd.to_numeric(df.loc[~df["age"].isin(NOT_ANSWERS), "age"], errors="raise")
    assert age.between(18, 99).all()


def persona_value(field: str, raw: Any) -> Any:
    s = str(raw).strip()
    if s in NOT_ANSWERS:
        return None
    if field == "age":
        return int(s)
    if field == "employment" and s == EMPLOYMENT_EXPORT:
        return EMPLOYMENT_PROLIFIC
    return s


def coded(topic: str, *, withdrawn: bool = False) -> pd.DataFrame:
    """One row per person in this topic's blocks: arm, fills, answers, persona.

    `withdrawn=True` returns the 26 withdrawn people instead, for the answer key only.
    """
    df, _ = dta()
    block = blocks(df)
    in_topic = block.map(lambda b: block_of(b, 0) == topic).astype(bool)
    returned = df["status"].eq("RETURNED")
    keep = in_topic & (returned if withdrawn else ~returned)
    d = df[keep]
    b = block[keep]
    ranks = d[[f"PartyRank_{k}" for k in PARTIES]].to_numpy()
    out = pd.DataFrame(
        {
            "pid": d["ResponseId"].to_numpy(),
            "block": b.to_numpy(),
            "treatment": b.map(lambda x: BLOCKS[x][1]).to_numpy(),
            "prime": b.map(lambda x: BLOCKS[x][2]).to_numpy(),
            "out_party": d["OutParty"].map(OUT_PARTY_OF).to_numpy(),
            "in_party": [PARTIES[int(i) + 1][0] for i in ranks.argmin(axis=1)],
        }
    )
    sets = topic_var_sets(topic)
    for col in sets[0]:
        merged = pd.Series(pd.NA, index=d.index, dtype="Int64")
        for vs in sets:
            v = num(d[vs[col]])
            assert not (merged.notna() & v.notna()).any()
            merged = merged.fillna(v)
        out[col] = merged.to_numpy()
    for var in COMMON:
        out[var] = num(d[var]).to_numpy()
    for field, var in PERSONA_VARS.items():
        vals = [persona_value(field, v) for v in d[var]]
        out[field] = pd.array(vals, dtype="Int64") if field == "age" else vals
    # The person's own party answers (ruled by rich, 11 Dec 2026).
    out["party_like_more"] = d["OutParty"].map(OUTPARTY_LABELS).to_numpy()
    out["party_ranked_first"] = [PARTY_TEXT[k] for k in out["in_party"]]
    order = ranks.argsort(axis=1) + 1  # party indices, most liked first
    out["party_ranking"] = [", ".join(PARTIES[int(k)][1] for k in row) for row in order]
    return out


def prep() -> dict[str, pd.DataFrame]:
    check_instrument()
    check_deposit()
    out = {t: coded(t) for t in TOPICS}
    assert {t: len(f) for t, f in out.items()} == FINAL_N
    assert sum(len(coded(t, withdrawn=True)) for t in TOPICS) == WITHDRAWN - WITHDRAWN_UNREACHED
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

FACTOR_LEVEL = {
    "protest": "out_party_banned_in_party_protests",
    "vote": "out_party_made_voting_harder_for_in_party",
    "press": "out_party_barred_critical_outlets",
}


def arm_text(topic: str, treatment: int, prime: int) -> str:
    parts = []
    if prime:
        parts.append(PRIME[topic])
    if treatment:
        parts += [IMAGINE, SCENARIO[topic]]
    return "\n".join(parts) if parts else NO_STIMULUS


def scale5(labels: dict[int, str]) -> dict[str, Any]:
    return {
        "min": 1,
        "max": 5,
        "min_label": labels[1],
        "mid_label": labels[3],
        "max_label": labels[5],
    }


def outcomes(topic: str) -> list[dict[str, Any]]:
    yes, no = recip_options(topic)
    out: list[dict[str, Any]] = [
        {
            "var": "Recip",
            "task_num": 0,
            "question": f"{recip_stem(topic)}\n(1) {yes}\n(2) {no}",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        }
    ]
    for k, item in enumerate(MECH_ITEMS, 1):
        out.append(
            {
                "var": f"Mech_{k}",
                "task_num": k,
                "question": f"{mech_stem(topic)}\n{item}",
                "scale": scale5(AGREE),
                "response_recode": {c: c for c in range(1, 6)},
            }
        )
    out.append(
        {
            "var": "Escal",
            "task_num": 4,
            "question": f"{ESCAL_STEM}\n{escal_item(topic)}",
            "scale": {
                "min": 0,
                "max": 10,
                "min_label": APPROVE[0],
                "mid_label": APPROVE[5],
                "max_label": APPROVE[10],
            },
        }
    )
    for k, item in enumerate(DEMOCRACY_ITEMS, 1):
        out.append(
            {
                "var": f"Democracy_{k}",
                "task_num": 4 + k,
                "question": f"{DEMOCRACY_STEM}\n{item}",
                "scale": scale5(DEMOCRACY),
                "response_recode": {c: c for c in range(1, 6)},
            }
        )
    for k, item in enumerate(DEMIMPORT_ITEMS, 1):
        out.append(
            {
                "var": f"DemImport_{k}",
                "task_num": 7 + k,
                "question": f"{DEMIMPORT_STEM}\n{item}",
                "scale": scale5(IMPORTANT),
                "response_recode": {c: c for c in range(1, 6)},
            }
        )
    return out


def value_fills(topic: str) -> dict[str, Any]:
    fills: dict[str, Any] = {
        "out_party": {
            "var": "out_party",
            "kind": "text",
            "mapping": {k: PARTY_TEXT[k] for k in OUT_PARTY_OF.values()},
        },
        "in_party": {"var": "in_party", "kind": "text", "mapping": dict(PARTY_TEXT)},
    }
    if topic == "press":
        fills["scenario_outlets"] = {
            "var": "out_party",
            "kind": "text",
            "mapping": {k: v[0] for k, v in OUTLETS.items()},
        }
        fills["reciprocal_outlets"] = {
            "var": "out_party",
            "kind": "text",
            "mapping": {k: v[1] for k, v in OUTLETS.items()},
        }
    return fills


TITLES = {
    "protest": (
        "Another party bans protests by your party's supporters: should your party ban theirs? "
        "With and without a reminder of the freedom of assembly (adults in England, Prolific)"
    ),
    "vote": (
        "Another party makes it harder for your party's supporters to vote: should your party "
        "do the same to theirs? With and without a reminder of the right to vote (adults in "
        "England, Prolific)"
    ),
    "press": (
        "Another party bars critical news outlets from its press meetings: should your party "
        "bar the outlets on the other side? With and without a reminder of press freedom "
        "(adults in England, Prolific)"
    ),
}

TOPIC_NOTES = {
    "protest": (
        "The scenario: the out-party has taken action to prohibit political protests by "
        "supporters of the in-party. The escalation: also ordering arrests of the out-party's "
        "supporters at unauthorised protests."
    ),
    "vote": (
        "The scenario: the out-party has taken action to pass a law making it harder for the "
        "in-party's supporters to vote at the next election. The escalation: also changing "
        "voter registration procedures against the out-party's supporters."
    ),
    "press": (
        "The scenario: the out-party has barred critical outlets from its press meetings, "
        "right-leaning ones (The Daily Telegraph) when the out-party is Labour, left-leaning "
        "ones (The Guardian) when it is Conservative; the questions ask about the opposite "
        "outlets. That direction follows the respondent's own OutParty answer in every press "
        "block (not randomised), so it is a per-respondent fill (scenario_outlets, "
        "reciprocal_outlets), and the deposit's Right/Left variables are merged into one "
        "column per question. The escalation: also revoking the outlets' journalists' press "
        "credentials."
    ),
}


def recipe(topic: str) -> dict[str, Any]:
    check_instrument()
    arms = []
    for treatment in (0, 1):
        for prime in (0, 1):
            arms.append(
                {
                    "raw_values": {"treatment": treatment, "prime": prime},
                    "condition_num": 2 * treatment + prime,
                    "factors": {
                        "transgression": FACTOR_LEVEL[topic] if treatment else "none",
                        "democracy_information": "shown" if prime else "none",
                    },
                    "text": arm_text(topic, treatment, prime),
                }
            )
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_IU11FD.py; every judgement is in its docstring.

Prolific, adult English nationals living in England (N = 4,040 in the deposit). After
pre-treatment questions, including which of Labour and the Conservatives they liked more
and a ranking of five parties, each person met one of thirteen blocks: one of three topics,
a scenario in which the other party transgresses against theirs (or none), crossed with a
paragraph of democracy information (or none). This recipe is the {topic} topic. The
attacking party ("out_party") is the one of Labour and the Conservatives the person did NOT
pick and the attacked party ("in_party") is the one they ranked first, both piped by
Qualtrics into the scenario and every question; the rows print them, filled per person
from their own answers through value_fills. {TOPIC_NOTES[topic]}

No assignment column: the block is read from its page timers, re-implementing the
authors' do-file (sections 5B, 5C) and matching their published Ns (asserted in the
generator). Conditions: control, the no-stimulus sentinel; democracy information alone,
word-for-word; transgression, "Imagine the following:" and the scenario; both, the
information then the scenario. Dropped from every arm: the block's opening "You are almost
halfway through the survey ... answer the remaining questions" (survey mechanics, the same
in all twelve blocks, controls included).

Outcomes, the questionnaire's words with the piping filled: 0, what the in-party should do
(two options, nominal; "Don't know" dropped); 1-3, if it did, whether that restores
fairness, is necessary to punish the out-party, or is a normal way to react (1 Strongly
disagree .. 5 Strongly agree); 4, approval of an escalated version (0 Strongly disapprove ..
10 Strongly approve; a "Don't know" is blank in the deposit); 5-7, three statements of
support for democracy (1 Strongly disagree .. 5 Strongly agree; the midpoint reads "Neither
disagree nor agree" here); 8-10, how important three features are for democratic
government (1 Not at all important .. 5 Extremely important; "Don't know" dropped; the
question's "characteristic" is the questionnaire's). Not built: the free-text
explanations.

Excluded: 9 who never reached a block, and 26 who withdrew (Prolific status RETURNED,
CONSENT_REVOKED in every Prolific field); the authors keep the 26.

Persona: Prolific's age, sex, ethnicity (simplified), education, employment, student
status, country of birth and nationality; and, ruled by rich (11 Dec 2026), the person's
own pre-scenario party answers: which of the Conservatives and Labour they like more, the
party they placed at the top of the five-party ranking, and the full ranking, each under
the question's fielded wording. Other political attitudes asked before the block
(interest, satisfaction with democracy, left-right, party thermometers, social distance)
are not persona: they sit in the outcomes' domain.

Answer key (tests/test_gen_IU11FD.py, from the BUILT rows plus the 26 withdrawn read back
from the deposit): the authors' M1_OLS and M1_mlogit (no-prime treatment effects on the
main question, per topic and pooled), M16 (prime and interaction), M8 (mechanisms), M10
(support for democracy) and M12 (escalation), and Table B3's age and sex by group."""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": topic,
        "title": TITLES[topic],
        "data_file": data_file(topic),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["treatment", "prime"],
            "factors": ["transgression", "democracy_information"],
            "considered_and_rejected": {
                "block": "the Qualtrics block; it determines treatment and prime, and for "
                "the press treatment also the outlet direction, which is OutParty's and not "
                "randomised (a fill, not a factor)",
                "out_party_in_party": "the respondent's own party answers, piped into the "
                "text: per-respondent fills, not randomised arms",
                "OpenRecip": "free-text explanations of the main answer",
                "pre_treatment_politics": "PolInt, DemSatis, LeftRight_1, AP_*, SocDist_*: "
                "asked before the block, in the outcomes' domain, so neither outcome nor "
                "persona (OutParty and PartyRank_* ARE persona, ruled by rich 11 Dec 2026)",
                "Educ": "the survey's own education question; Prolific's record is used",
            },
            "arms": arms,
        },
        "outcomes": outcomes(topic),
        "response_recode": {c: c for c in range(11)},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_VARS}
        | {label: col for col, label in PARTY_PERSONA.items()},
        "value_fills": value_fills(topic),
    }


def render(topic: str) -> str:
    return yaml.safe_dump(recipe(topic), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        if not QUEX_TXT.exists():
            write_quex_txt()
        for topic, frame in prep().items():
            path = RAW / data_file(topic)
            frame.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(frame):,} people)")
        return 0
    status = 0
    for topic in TOPICS:
        text, path = render(topic), recipe_path(topic)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
