#!/usr/bin/env python3
"""Write recipes/reshare_858409.yaml: do jokes about lefties or Tories, or the same criticisms
said seriously, change how people feel about the left and the right?

    uv run python scripts/gen_reshare_858409.py --prep    # check the files, write the coded CSV
    uv run python scripts/gen_reshare_858409.py           # write the recipe
    uv run python scripts/gen_reshare_858409.py --check   # exit 1 if the recipe differs

Sleiman, Grasso, Pattie et al., "Polarising punchlines: the influence of intergroup humour on
affective political polarisation", Political Studies (2026), doi:10.1177/00323217261496123
(open access, CC BY 4.0; White Rose eprint 245829). Data and documentation: UK Data Service
ReShare record 858409, "Polarising Punchlines: The Influence of Inter-group Humour on Partisan
Affective Polarisation, 2024", doi:10.5255/UKDA-SN-858409, SAFEGUARDED (End User Licence),
downloaded by rich with his UKDS login, 16 Dec 2026. Deltapoll, GB adults, 22-28 February 2024;
2,037 in the file, 2,011 in the article.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

DATA HANDLING. UKDS safeguarded data. This script reads respondent rows locally and writes the
coded CSV beside the deposit (gitignored); it prints nothing but counts. Nothing from it goes
to Jev or any other service.

FILES (data/raw/reshare_858409/, gitignored)
  data/858409_data/Polarising_punchlines_dataset.dta   the data (Deltapoll's export, 52 columns).
  documentation/858409_documentation/
    Polarising_punchlines_questionnaire.pdf  -> questionnaire.txt (`pdftotext -layout`)
    Polarising_punchlines_stimuli.pdf        -> stimuli.txt (`pdftotext -layout`)
    README.pdf, Polarising_punchlines_informed_consent.pdf -> consent.txt
  paper/paper.pdf -> paper/paper.txt   the article (eprints.whiterose.ac.uk/id/eprint/245829,
                                       publisher's version, fetched 16 Dec 2026).

THE DESIGN (questionnaire; stimuli file; article, "Experimental conditions"). Demographics and
political background first, then a pledge to answer thoughtfully (`attcheck`), then ONE of six
stimulus screens, randomised evenly (`StimAllocation`: 1 jokes1, 2 jokes2, 3 jokes3, 4 text1,
5 text2, 6 text3, the deposit's value labels): eight jokes about lefties (jokes1), the same
eight criticisms said seriously (text1), eight jokes about Tories (jokes2) and their serious
versions (text2), eight jokes about the British weather (jokes3), or a newspaper excerpt about
the British and the weather (text3). The stimulus is the SAME for everyone in an arm: whether it
hit the respondent's own side (the article's in-group / out-group) is worked out afterwards
from their left-right self-placement, asked before it. So the arm is the screen, two factors:
tone (humorous / non-humorous) and target (left / right / none). Then the content questions
(funny; six discounting items; seven emotions), then three randomised blocks: thermometers
towards left-wing and right-wing people, six social-distance items, sixteen trait ratings of
Labour and Conservative supporters.

WORDING AUTHORITY. The stimuli file is the instrument for the six screens; the questionnaire
for every question. The DEPOSIT, not the questionnaire, is the authority on CODES: the fielded
Deltapoll export relabels several questions (gender 1 Male / 2 Female where the questionnaire
prints 1 Female / 2 Male; a 21-level education ladder where it prints seven; "Chinese" added
to ethnicity; Don't know 99 on political attention; a "Don't know" 5 on the social-distance
items). The gender labels are borne out by the weights: code 2's share rises from 50.5% to
51.5% when Deltapoll's weights are applied, toward the GB adult female share (computed, not
asserted). Typography to ASCII (CONVENTIONS); words as printed, "to gets votes" included.

THE SCREENS (stimuli.txt). Arms 1-5: the screen's own opening ("In this section, you will be
presented with some political jokes / political statements / jokes. You will then be asked to
reflect on your thoughts and feelings about the content you just read."), then, on the four
political screens, the disclaimer "Please note that these statements do not reflect the views
of the research team or the institution conducting this study.", then the eight items, one per
line, WITHOUT the file's numbering: the file directs "[randomize order of jokes]" (or
"statements"), so the numbers were not the respondent's order. Then a clause of OURS, "(the
jokes were shown in a random order)" or "(the statements were shown in a random order)", the
2fuqc / mkgvp precedent: the order was randomised per person and not recorded. jokes2's third
item is printed as two lines, the second under a sub-bullet "-"; it is one item here, joined
with a space, the bullet dropped as layout. Arm 6: its opening line, then the excerpt, which
the stimuli file holds only as a SCREENSHOT of a newspaper page (pdfimages: one 718x449 image,
page 3). Its words are all legible and are transcribed here word-for-word: the headline, then
two paragraphs (the drop cap "O" read as the first letter of "Oscar"). The picture adds nothing
but layout, so arm 6 is built as text, not as an image condition; this is the build's riskiest
judgement and is recorded in the notes. The screen's own words call it "the excerpt below".

OUTCOMES (questionnaire, word for word; 38 per person):
   0       funny, 0-10, "Not funny at all" .. "Extremely funny"; 98/99 dropped.
   1-6     cont_att1-6 (deposit discounting_1-6): the stem, then the statement; 1-5,
           "Strongly disagree" .. "Strongly agree", midpoint "Neither agree nor disagree";
           99 dropped.
   7-13    emotions (deposit emotions_1-7): the stem, "While reading the content I felt:", the
           word; same scale.
   14-15   therm_lib / therm_cons (deposit Thermometer_1 / _2): the block's paragraph, then the
           question; 0-100, every value a real answer (the slider has no non-answer).
   16-18   dist_friends / neighb / marriage "on the right of politics" (deposit Con_dist_*);
   19-21   the same "on the left of politics" (Left_dist_*): the questionnaire's own
           directive, "Ask same questions again, replacing 'on the right of politics' with 'on
           the left of politics'", applied word for word. 1-4, "Not at all comfortable" ..
           "Extremely comfortable"; 5 "Don't know" dropped.
   22-29   traits of Labour supporters (Trait_left_1-8), 30-37 of Conservative supporters
           (Trait_con_1-8): the block's sentence, then the word; 1-5, "Not at all well" ..
           "Extremely well", midpoint "Somewhat well".
Directions checked on the data (asserted, aggregates): left-wing respondents rate left-wing
people warmer than right-wing ones on Thermometer_1, and are more comfortable with
Left_dist_* than right-wing respondents, so Thermometer_1 / Left_* are the left items.
Dropped as survey mechanics: "Now we will ask you some questions on your thoughts and feelings
about the content you just read. There are no right or wrong answers, ..." (the block's
transition) and the slider directive.

EXCLUDED RESPONDENTS. 26 who did not give the pledge "Yes, I will provide thoughtful answers"
(attcheck: 14 "I can't promise either way", 9 "No, I will not provide thoughtful answers", 3
Don't know). The article's sample is the other 2,011 exactly (its n, and its Table 1 cells
add up to 2,011 - 518 centrists, reproduced from the built rows), and a respondent who said
they would not answer thoughtfully is not a row we want to teach from. 2,011 people built.

PERSONA (all asked BEFORE the stimulus, questionnaire sections 1-2; the deposit's labels):
  - age <- QDP2; gender <- QDP1 ("Prefer not to answer" blank); region <- QDP3 (twelve names,
    already the crosswalk's canonical names, Northern Ireland kept: a real region);
  - ethnic_group <- QDP17, Deltapoll's six labels ("Prefer not to answer" blank), under its own
    name: "Black or Black British" and "Mixed race" have no crosswalk scheme and none may be
    added here;
  - education_level <- QDP4, Deltapoll's 21-level ladder (Don't know / Prefer not blank), own
    name for the same reason;
  - left_right_self_placement <- leftright, "<n> on a scale from 0 (Left) to 10 (Right)" (the
    osf_drvsa / VXJPN5 rendering; "on a scale from ... to" is ours); Don't know / Prefer not
    blank;
  - left_or_right_if_had_to_pick <- leftright2, "Left wing" / "Right wing" / "Neither", asked
    only of those at 5, Don't know or Prefer not (asserted). These two are the variables the
    article's in-group / out-group classification is built from, so they are what makes the
    design visible in a row (the IU11FD ruling, rich 11 Dec 2026: the respondent's own side is
    persona when it was asked before);
  - voted_2019 <- QDP9a ("I don't remember" blank); vote_2019 <- QDP9b, asked of those who
    voted (Don't remember / Prefer not blank);
  - political_attention <- QDP11, "<n> on a scale from 0 (No attention at all) to 10 (A great
    deal of attention)" (Don't know blank). A covariate in the article's own models.
  The conditions name lefties, Labour, Tories and the Conservatives and say what they do; they
  state no attitude for any persona group that an outcome then asks about, so no answer
  follows by substitution (CONVENTIONS, the IP 9.16 ruling). Nothing political asked after
  the stimulus is persona.

JEV. scripts/recipe_prep.py was NOT run (paid calls; none approved). Its four questions are
answered from the files: the assignment is `StimAllocation` (value labels name the six
screens; the article's Table 1 cells are reproduced from it); the persona is above; the
non-answers are the labelled Don't know / Prefer not / don't remember codes listed above; the
only directives are the randomisation notes, the routing of leftright2 and QDP9b, and the
social-distance substitution, all handled above.

ANSWER KEY (tests/test_gen_reshare_858409.py, from the BUILT rows): the article's Table 1 cell
Ns (side from the built persona, arm from the built condition); its Table 2 thermometer and
trait-rating columns, all 22 contrasts and standard errors to the printed three decimals (WLS
with Deltapoll's weight, the saturated tone x target model, controls ethnicity, political
attention and ideology side, n = 1,488). The social-distance column is NOT reproduced: its
construction is in a supplement we do not have, and no coding of the "Don't know" tried
matched it.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_858409"
RAW = REPO / "data" / "raw" / STUDY_ID
DTA = RAW / "data" / "858409_data" / "Polarising_punchlines_dataset.dta"
Q_TXT = RAW / "questionnaire.txt"
STIM_TXT = RAW / "stimuli.txt"
PAPER_TXT = RAW / "paper" / "paper.txt"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

LICENCE = (
    "UK Data Service ReShare, safeguarded (End User Licence); data downloaded by rich with his "
    "UKDS login, 16 Dec 2026"
)
PAPER = (
    'Sleiman, Grasso, Pattie et al., "Polarising punchlines: the influence of intergroup humour '
    'on affective political polarisation", Political Studies (2026), '
    "doi:10.1177/00323217261496123. Data: UK Data Service ReShare 858409, "
    "doi:10.5255/UKDA-SN-858409."
)
TITLE = (
    "Polarising punchlines: whether eight jokes about lefties or Tories, the same criticisms "
    "said seriously, or jokes or a news excerpt about the British weather change how people "
    "feel about the left and the right (GB adults, Deltapoll, February 2024)"
)

# --- the screens (stimuli file, typography normalised) ---------------------------------------
INTRO_POL_JOKES = (
    "In this section, you will be presented with some political jokes. You will then be asked "
    "to reflect on your thoughts and feelings about the content you just read."
)
INTRO_POL_STATEMENTS = (
    "In this section, you will be presented with some political statements. You will then be "
    "asked to reflect on your thoughts and feelings about the content you just read."
)
INTRO_JOKES = (
    "In this section, you will be presented with some jokes. You will then be asked to reflect "
    "on your thoughts and feelings about the content you just read."
)
INTRO_EXCERPT = (
    "Please read the excerpt below carefully. You will then be asked to reflect on your thoughts "
    "and feelings about the content you just read."
)
DISCLAIMER = (
    "Please note that these statements do not reflect the views of the research team or the "
    "institution conducting this study."
)
JOKES_LEFT = [
    "Like most lefties, I will do anything for the working classes, anything - apart from mix "
    "with them.",
    "What's the difference between Rudolph the red-nosed reindeer and a leftie? Rudolph can "
    "overcome adversity without any government assistance.",
    "Labour was winning the UK election on Thursday... until work finished at 5 and everyone "
    "voted Conservative.",
    "Why do lefties work seven days a week? So you don't have to retrain them on Monday.",
    "How do you turn a leftie into a Tory? Move them out of their parents' basement.",
    "How many lefties does it take to change a light bulb? None, they're too busy changing their "
    "gender.",
    "Lefties are very broadminded: they are always willing to give careful consideration to "
    "both sides of the same side.",
    "If the British people won't vote Labour, the Labour party will import people in who will!",
]
TEXT_LEFT = [
    "Lefties say they are dedicated to the working classes but do not actually mix with them.",
    "Lefties cannot overcome adversity without government assistance.",
    "Lefties can't get jobs.",
    "Lefties are not efficient or skilled in their work.",
    "Lefties still rely on their parents for money.",
    "Lefties are too preoccupied with trivial things like gender identity.",
    "Lefties are closed-minded.",
    "The left relies on immigrants to gets votes.",
]
JOKES_RIGHT = [
    "Tories feel they deserve everything they've stolen.",
    "What do you call a criminal Tory? - Lord or Sir.",
    "What do you call a Tory with an IQ of 75? Minister. What do you call a Tory with an IQ of "
    "50? Prime Minister.",
    "What sort of exercise does a Tory do? They run this country into the ground.",
    "The only way you can ever accuse a Tory of hypocrisy is if they walk past a homeless person "
    "without kicking him in the face.",
    "Tory MPs have provided excellent examples of how hard-working people just need to roll up "
    "their sleeves and be born into a billionaire's family.",
    "Why do transplant patients prefer Tory hearts to others? Because they've been used so little!",
    "The Conservatives are the party that says government doesn't work and then gets elected "
    "and proves it.",
]
TEXT_RIGHT = [
    "Tories unjustly claim ownership of wealth that has not been rightfully earned.",
    'Tories with titles like "Lord" or "Sir" are criminals.',
    "Tory ministers are incompetent.",
    "Tories are running this country into the ground.",
    "Tories lack empathy and concern for those who are less fortunate.",
    "Tories are disconnected from the struggles of hard-working people and underestimate the "
    "barriers to success faced by the average person.",
    "Tories are heartless.",
    "The Conservative party accomplishes nothing during its time in government.",
]
JOKES_WEATHER = [
    "What's the best thing about British weather? It keeps the tourist crowds away!",
    'I asked my British friend how he handles the weather. He said "Quite simple, really. I just '
    'carry an umbrella, sunglasses, a snow shovel, and sunscreen at all times."',
    "British weather is the perfect employer: it offers a minimum of four seasons of work every "
    "day, and the job description always changes without notice.",
    "What do you call a day in the UK with clear skies and sunshine? A photoshopped postcard!",
    "Why don't British people need to travel? Because if you wait long enough, the British "
    "weather brings every part of the globe to your doorstep - typically in the wrong order.",
    "What do you call a month's worth of rain? England",
    "What do you call it when the sun comes out in Scotland? A solar eclipse!",
    "UK weather is so passive aggressive! Oh you want summer? I suppose you expect sunshine too?!",
]
# Transcribed from the screenshot on page 3 of the stimuli file (no text layer exists).
EXCERPT = [
    "More than nine in 10 Brits have talked about the weather in the last six hours. But is "
    "this unusual - and if so, is it their culture or the climate that makes them so obsessed?",
    "Oscar Wilde said conversation about it was the last refuge of the unimaginative, while Bill "
    "Bryson noted that its most striking characteristic is that there isn't much of it. The "
    "weather - and the British obsession with talking about it - has been puzzling outsiders "
    "for decades.",
    "According to recent research, 94% of British respondents admit to having conversed about "
    "the weather in the past six hours, while 38% say they have in the past 60 minutes. "
    '"This means at almost any moment in this country, at least a third of the population is '
    'either talking about the weather, has already done so or is about to do so," says social '
    "anthropologist Kate Fox, who performed the studies in 2010 for an update of her book "
    "Watching the English.",
]
JOKES_CLAUSE = "(the jokes were shown in a random order)"  # ours
STATEMENTS_CLAUSE = "(the statements were shown in a random order)"  # ours


def _list_screen(intro: str, disclaimer: bool, items: list[str], clause: str) -> str:
    head = f"{intro}\n{DISCLAIMER}" if disclaimer else intro
    return head + "\n\n" + "\n".join(items) + "\n" + clause


# StimAllocation -> (deposit label, tone, target, screen text)
ARMS: dict[int, tuple[str, str, str, str]] = {
    1: (
        "jokes1",
        "humorous",
        "left",
        _list_screen(INTRO_POL_JOKES, True, JOKES_LEFT, JOKES_CLAUSE),
    ),
    2: (
        "jokes2",
        "humorous",
        "right",
        _list_screen(INTRO_POL_JOKES, True, JOKES_RIGHT, JOKES_CLAUSE),
    ),
    3: (
        "jokes3",
        "humorous",
        "none",
        _list_screen(INTRO_JOKES, False, JOKES_WEATHER, JOKES_CLAUSE),
    ),
    4: (
        "text1",
        "non-humorous",
        "left",
        _list_screen(INTRO_POL_STATEMENTS, True, TEXT_LEFT, STATEMENTS_CLAUSE),
    ),
    5: (
        "text2",
        "non-humorous",
        "right",
        _list_screen(INTRO_POL_STATEMENTS, True, TEXT_RIGHT, STATEMENTS_CLAUSE),
    ),
    6: ("text3", "non-humorous", "none", INTRO_EXCERPT + "\n\n" + "\n\n".join(EXCERPT)),
}
ARM_N = {1: 339, 2: 334, 3: 340, 4: 346, 5: 337, 6: 341}  # the whole file
PLEDGE = 2  # attcheck: "Yes, I will provide thoughtful answers"
N_KEPT = 2011

# --- the outcomes (questionnaire) -------------------------------------------------------------
AGREE_STEM = (
    "Thinking of the content you just read, to what extent do you agree with the following "
    "statements on a scale of 1 (strongly disagree) to 5 (strongly agree):"
)
CONT_ATT = [
    "The authors of the messages were just joking",
    "The messages were intended more to entertain than to persuade",
    "The authors were serious about advancing their views in the messages",
    "It would be easy to dismiss these messages as simply a joke.",
    "The content presents an accurate description of its subject matter.",
    "My overall feeling toward the content is positive.",
]
FELT = "While reading the content I felt:"
EMOTIONS = ["Happy", "Hopeful", "Angry", "Sad", "Frustrated", "Anxious", "Indifferent"]
THERM_INTRO = (
    "We'd like you to rate how you feel towards people who identify as left-wing/Labour and "
    'right-wing/Conservative on a scale of 0 to 100, which we call a "feeling thermometer". On '
    "this feeling thermometer scale, ratings between 0 to 49 degrees mean that you feel "
    "unfavourable and cold (with 0 being the most unfavourable). Ratings between 51 and 100 "
    "degrees mean that you feel favourable and warm (with 100 being the most favourable). A "
    "rating of 50 means you have no feelings one way or the other."
)
THERM = {
    "Thermometer_1": "How would you rate your feelings towards people who identify as left-wing?",
    "Thermometer_2": "How would you rate your feelings towards people who identify as right-wing?",
}
DIST = {
    "friends": "How comfortable are you having close personal friends who are on the right of "
    "politics?",
    "neighb": "How comfortable are you having neighbours on your street who are on the right of "
    "politics?",
    "marriage": "Suppose you had a son or daughter who was getting married. How would you feel "
    "if he or she married a person who is on the right of politics?",
}
RIGHT, LEFT = "on the right of politics", "on the left of politics"
TRAIT_STEM = (
    "Now we'd like to know more about what you think about {g} supporters. Below, we've given a "
    "list of words that some people might use to describe them. For each item, please indicate "
    "how well you think it applies to {g} supporters:"
)
TRAITS = [
    "Patriotic",
    "Intelligent",
    "Honest",
    "Open-minded",
    "Generous",
    "Hypocritical",
    "Selfish",
    "Mean",
]


def outcomes() -> list[dict[str, Any]]:
    """(var, question, scale, valid codes), in the questionnaire's order."""
    agree = {
        "min": 1,
        "max": 5,
        "min_label": "Strongly disagree",
        "max_label": "Strongly agree",
        "mid_label": "Neither agree nor disagree",
    }
    out: list[dict[str, Any]] = [
        {
            "var": "funny",
            "question": "How funny did you find the content you just read on a scale of 0 (not "
            "funny at all) to 10 (extremely funny)?",
            "scale": {
                "min": 0,
                "max": 10,
                "min_label": "Not funny at all",
                "max_label": "Extremely funny",
            },
        }
    ]
    for k, item in enumerate(CONT_ATT, 1):
        out.append({"var": f"discounting_{k}", "question": f"{AGREE_STEM}\n{item}", "scale": agree})
    for k, word in enumerate(EMOTIONS, 1):
        out.append(
            {"var": f"emotions_{k}", "question": f"{AGREE_STEM}\n{FELT} {word}", "scale": agree}
        )
    for var, q in THERM.items():
        out.append(
            {"var": var, "question": f"{THERM_INTRO}\n\n{q}", "scale": {"min": 0, "max": 100}}
        )
    comfort = {
        "min": 1,
        "max": 4,
        "min_label": "Not at all comfortable",
        "max_label": "Extremely comfortable",
    }
    for prefix, swap in (("Con", False), ("Left", True)):
        for key, q in DIST.items():
            text = q.replace(RIGHT, LEFT) if swap else q
            out.append({"var": f"{prefix}_dist_{key}", "question": text, "scale": comfort})
    well = {
        "min": 1,
        "max": 5,
        "min_label": "Not at all well",
        "max_label": "Extremely well",
        "mid_label": "Somewhat well",
    }
    for prefix, group in (("left", "Labour"), ("con", "Conservative")):
        for k, word in enumerate(TRAITS, 1):
            out.append(
                {
                    "var": f"Trait_{prefix}_{k}",
                    "question": f"{TRAIT_STEM.format(g=group)}\n{word}",
                    "scale": well,
                }
            )
    return out


# --- persona ----------------------------------------------------------------------------------
# persona field -> (deposit column, codes left blank as non-answers)
PERSONA: dict[str, tuple[str, set[int]]] = {
    "age": ("QDP2", set()),
    "gender": ("QDP1", {4}),
    "region": ("QDP3", set()),
    "ethnic_group": ("QDP17", {7}),
    "education_level": ("QDP4", {20, 21}),
    "left_right_self_placement": ("leftright", {98, 99}),
    "left_or_right_if_had_to_pick": ("leftright2", set()),
    "voted_2019": ("QDP9a", {6}),
    "vote_2019": ("QDP9b", {10, 12}),
    "political_attention": ("QDP11", {99}),
}
SCALES = {
    "left_right_self_placement": "0 (Left) to 10 (Right)",
    "political_attention": "0 (No attention at all) to 10 (A great deal of attention)",
}
NON_ANSWER = re.compile(r"don.t know|prefer not|don.t remember", re.I)


def norm(s: str) -> str:
    for a, b in {
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "–": "-",
        "—": "-",
        "…": "...",
        "\xa0": " ",
    }.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def read() -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_dta(DTA)


def labels(meta: Any, col: str) -> dict[int, str]:
    return {int(k): norm(v) for k, v in meta.variable_value_labels[col].items()}


def _flat(path: Path) -> str:
    """The text file as one normalised string, list numbers and bullets removed."""
    text = path.read_text()
    text = re.sub(r"(?m)^\s*(?:\d\.|•)\s+", " ", text)
    return norm(text)


def check_texts() -> None:
    """Every word we take is in the stimuli file or the questionnaire."""
    s = _flat(STIM_TXT)
    for intro in (INTRO_POL_JOKES, INTRO_POL_STATEMENTS, INTRO_JOKES, INTRO_EXCERPT, DISCLAIMER):
        assert intro in s, intro
    assert s.count(DISCLAIMER) == 4
    for items in (JOKES_LEFT, TEXT_LEFT, JOKES_RIGHT, TEXT_RIGHT, JOKES_WEATHER):
        for item in items:
            if item.startswith("What do you call a Tory with an IQ of 75"):
                first, second = item.split(" What do you call a Tory with an IQ of 50")
                assert f"{first} - What do you call a Tory with an IQ of 50{second}" in s
                continue
            assert item in s, item
    # The six screens appear in the file in StimAllocation's label order of conditions.
    for label in ("[jokes1]", "[text1]", "[jokes2]", "[text2]", "[jokes3]", "[text3]"):
        assert label in s, label
    # The excerpt has no text layer: nothing of it is in the extracted file.
    assert "Oscar Wilde" not in s and "Kate Fox" not in s
    q = _flat(Q_TXT)
    assert AGREE_STEM in q and FELT in q
    for item in CONT_ATT:
        assert item in q, item
    assert THERM_INTRO in q.replace("right- wing", "right-wing")
    for text in THERM.values():
        assert text in q, text
    for text in DIST.values():
        assert text in q, text
    assert f'replacing "{RIGHT}" with "{LEFT}"' in q
    for group in ("Labour", "Conservative"):
        assert TRAIT_STEM.format(g=group) in q, group
    assert (
        "How funny did you find the content you just read on a scale of 0 (not funny at all)" in q
    )
    # The article's design facts the build rests on.
    paper = norm(PAPER_TXT.read_text())
    assert "nationally representative sample of 2011 British adults through Deltapoll" in paper
    assert "Those selecting '5' (centrist) or 'Don't know' received a fol- low-up" in paper


def side(lr: Any, lr2: Any) -> str | None:
    """The article's classification: 0-4 left, 6-10 right, else the follow-up's answer."""
    if pd.notna(lr) and int(lr) <= 4:
        return "left"
    if pd.notna(lr) and 6 <= int(lr) <= 10:
        return "right"
    return {1: "left", 2: "right", 3: "centre"}.get(int(lr2)) if pd.notna(lr2) else None


def check_deposit() -> None:
    df, meta = read()
    assert len(df) == 2037 and df["ID"].is_unique
    assert df["StimAllocation"].value_counts().to_dict() == ARM_N
    assert {k: v for k, (v, *_) in ARMS.items()} == labels(meta, "StimAllocation")
    assert df["attcheck"].value_counts().to_dict() == {2: 2011, 1: 14, 3: 9, 99: 3}
    assert labels(meta, "attcheck")[PLEDGE] == "Yes, I will provide thoughtful answers"
    # Routing: leftright2 asked exactly of 5 / Don't know / Prefer not; the party of voters.
    assert (df["leftright2"].notna() == df["leftright"].isin([5, 98, 99])).all()
    assert (df["QDP9b"].notna() == df["QDP9a"].eq(5)).all()
    # Every outcome answered, in its declared range or a declared non-answer.
    for o in outcomes():
        col, sc = df[o["var"]], o["scale"]
        assert col.notna().all(), o["var"]
        valid = col.between(sc["min"], sc["max"])
        if o["var"].startswith("Thermometer"):
            assert valid.all() and o["var"] not in meta.variable_value_labels
            continue
        labs = labels(meta, o["var"])
        for code in set(col[~valid].astype(int)):
            assert NON_ANSWER.search(labs[code]), (o["var"], code)
        # The deposit's labels agree with the scale's endpoint labels.
        assert labs[sc["min"]].endswith(sc["min_label"]), o["var"]
        assert labs[sc["max"]].endswith(sc["max_label"]), o["var"]
    # Directions: the left items are the left ones (aggregates over the whole file).
    s = pd.Series([side(a, b) for a, b in zip(df["leftright"], df["leftright2"], strict=True)])
    left, right = s.eq("left").to_numpy(), s.eq("right").to_numpy()
    t1, t2 = df["Thermometer_1"].to_numpy(), df["Thermometer_2"].to_numpy()
    assert t1[left].mean() > t2[left].mean() and t2[right].mean() > t1[right].mean()
    for key in DIST:
        lf = df[f"Left_dist_{key}"].where(df[f"Left_dist_{key}"] <= 4).to_numpy()
        cf = df[f"Con_dist_{key}"].where(df[f"Con_dist_{key}"] <= 4).to_numpy()
        assert np.nanmean(lf[left]) > np.nanmean(lf[right]), key
        assert np.nanmean(cf[right]) > np.nanmean(cf[left]), key
    # Persona: declared blanks are non-answers, and nothing else stored is.
    for name, (col, blank) in PERSONA.items():
        if name == "age":
            assert df[col].between(18, 99).all()
            continue
        labs = labels(meta, col)
        stored = set(df[col].dropna().astype(int))
        assert stored <= set(labs), col
        for code in stored - blank:
            assert not NON_ANSWER.search(labs[code]), (col, code, labs[code])
        for code in blank:
            assert NON_ANSWER.search(labs[code]), (col, code)
    assert (
        labels(meta, "leftright")[0] == "0 - Left" and labels(meta, "leftright")[10] == "10 - Right"
    )
    assert labels(meta, "QDP11")[0] == "0 - No attention at all"
    assert labels(meta, "QDP11")[10] == "10 - A great deal of attention"


def persona_value(meta: Any, name: str, col: str, blank: set[int], v: Any) -> Any:
    if pd.isna(v):
        return None
    if name == "age":
        return int(v)
    code = int(v)
    if code in blank:
        return None
    if name in SCALES:
        return f"{code} on a scale from {SCALES[name]}"
    return labels(meta, col)[code]


def prep() -> pd.DataFrame:
    check_texts()
    check_deposit()
    df, meta = read()
    df = df[df["attcheck"].eq(PLEDGE)]
    assert len(df) == N_KEPT
    out = pd.DataFrame({"id": df["ID"].astype(int), "arm": df["StimAllocation"].astype(int)})
    for o in outcomes():
        out[o["var"]] = df[o["var"]].astype(int)
    for name, (col, blank) in PERSONA.items():
        vals = [persona_value(meta, name, col, blank, v) for v in df[col]]
        out[name] = pd.array(vals, dtype="Int64") if name == "age" else vals
    return out.sort_values("id").reset_index(drop=True)


# --- the recipe -------------------------------------------------------------------------------
NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_reshare_858409.py; every judgement is in its docstring.

UK Data Service SAFEGUARDED data (End User Licence). Deltapoll, GB adults, 22-28 February 2024.
After demographics and political background, each person saw one of six screens, at random
(`StimAllocation`): eight jokes about lefties, the same eight criticisms said seriously, eight
jokes about Tories, their serious versions, eight jokes about the British weather, or a
newspaper excerpt about the British and the weather. Factors: tone (humorous / non-humorous)
and target (left / right / none). The article's in-group / out-group is the target read
against the person's own left-right placement, which is in the persona. Then 38 questions:
how funny, six on how the content came across, seven feelings, thermometers towards left-wing
and right-wing people, comfort with friends, neighbours and an in-law on the right and on the
left, and eight traits each of Labour and Conservative supporters.

WORDING. The stimuli file and questionnaire, word for word (typography to ASCII). Codes from
the deposit's own labels, which differ from the questionnaire's (gender 1 Male, 2 Female).
The stimulus items are listed without the file's numbers, since their order was randomised
and not recorded; ADDED WORDS, ours: "(the jokes were shown in a random order)" and "(the
statements were shown in a random order)". One joke printed over two lines (the IQ joke) is one
line here. The non-humorous non-political screen's excerpt exists in the deposit only as a
SCREENSHOT of a newspaper page; its words are transcribed from the picture word for word and
the arm is built as text (the picture carries no content but layout). Dropped as survey
mechanics: the transition before the content questions and the slider directive. The
left-hand social-distance questions apply the questionnaire's own directive, replacing "on the
right of politics" with "on the left of politics".

EXCLUDED: 26 people who did not pledge to answer thoughtfully (attcheck); the article's sample
is the other 2,011.

PERSONA (all asked before the stimulus): age, gender, region, ethnic group (Deltapoll's six
labels), education (Deltapoll's 21-level ladder), left-right self-placement and, for those at
5 or unsure, the follow-up lean (the variables the article's in-group / out-group rests on),
2019 turnout and party, and attention to politics. Nothing asked after the stimulus.

Reproduced from the built rows: the article's Table 1 cell Ns and the thermometer and trait
columns of its Table 2 (tests/test_gen_reshare_858409.py)."""


def recipe() -> dict[str, Any]:
    coded = pd.read_csv(RAW / DATA_FILE)  # consume --prep's output, not the deposit
    assert len(coded) == N_KEPT
    arms = [
        {
            "raw_values": {"arm": code},
            "condition_num": code,
            "factors": {"tone": tone, "target": target},
            "text": text,
        }
        for code, (_, tone, target, text) in ARMS.items()
    ]
    outs = []
    for task, o in enumerate(outcomes()):
        sc = o["scale"]
        outs.append(
            {
                "var": o["var"],
                "task_num": task,
                "question": o["question"],
                "scale": sc,
                "response_recode": {k: k for k in range(sc["min"], sc["max"] + 1)},
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "ukds_reshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES,
        "condition": {
            "source_vars": ["arm"],
            "factors": ["tone", "target"],
            "considered_and_rejected": {
                "attcheck": "a pledge to answer thoughtfully, asked before the stimulus: not an "
                "outcome; the 26 who did not give it are excluded",
                "w8": "Deltapoll's survey weight: not an answer",
            },
            "arms": arms,
        },
        "outcomes": outs,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {name: name for name in PERSONA},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        prep().to_csv(path, index=False)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    text = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
