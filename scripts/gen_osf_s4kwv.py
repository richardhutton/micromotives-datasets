#!/usr/bin/env python3
"""Write the osf_s4kwv image recipes: three adverts for a made-up bottled water (Aquaviva),
enjoyment-focused ("simulation-enhancing"), health-focused or control (insurance, or in the
third experiment plain product shots), then ratings of the water, and in the first experiment
a choice between it and a Coca-Cola. One recipe per experiment, plus the choice.

    uv run python -I scripts/gen_osf_s4kwv.py --catalogue   # (re)write this study's images.json entries
    uv run python -I scripts/gen_osf_s4kwv.py               # write the derived data files and recipes
    uv run python -I scripts/gen_osf_s4kwv.py --check       # exit 1 if any of them differs

Claassen MA, Papies EK, "Representational shifts: increasing motivation for bottled water
through simulation-enhancing advertisements", BMC Public Health 23:2209 (2023),
https://doi.org/10.1186/s12889-023-17109-1 (CC BY 4.0; the Glasgow eprints copy 309005 is saved
to data/raw/osf_s4kwv/paper/). The paper's Exp. 1, 2 and 3 are the deposit's exp4, exp5 and
exp6 (the third paper of the team's "psychology of sugary drinks" project): recipes are named by
the deposit's numbers, the paper's are given beside them.

FILES. Every file of OSF node s4kwv ("paper_2", a component of d82h6, "The psychology of sugary
drinks - Project 3 - The impact of labels and advertisements") was fetched through the OSF API
into data/raw/osf_s4kwv/ (gitignored), each checked against OSF's own sha256: per experiment the
Qualtrics export (`Raw_qualtrics_data_exp<k>_an.csv`), the .qsf, the authors' analysis R
Markdown and their analysed data (`p3_exp<k>.Rdata`). The Rdata files were written out once to
authors_rdata_csv/p3_exp<k>.csv with R (`load()`, matrix columns dropped, factors as text,
`write.csv`), so that this script and its test can read the authors' analysed sample without
an R dependency; those csvs are pinned below. LICENCE: OSF states none (s4kwv and d82h6 both
have no node licence, read from the API on 11 Dec 2026); the ReShare record 856178
("Effects of Labels and Advertisements on Sugary Drinks Representations, 2020-2022", Papies and
Claassen, Glasgow) lists its ReadMe under CC BY-SA 4.0; the paper is CC BY 4.0.

THE PICTURES. Each .qsf shows the adverts through a loop-and-merge block whose static fields
hold `<img src=".../Graphic.php?IM=...">` (field 1) and, in exp4 and exp5, the arm's immersion
prompt (field 2). Every Qualtrics graphic any of the three .qsf files references (34 files, the
two university logos of the consent pages included) was fetched on 11 Dec 2026 from
singuser402mjma4.eu.qualtrics.com (the two logos from survey.eu.qualtrics.com, which redirected)
into data/raw/osf_s4kwv/qualtrics_graphics/, with SHA256SUMS beside them. The pictures are not
in the OSF deposit at all ("The actual advertisements used can be requested from the authors",
paper Fig. 1), so these fielded files are the only copy; every one used is pinned below.

THE DESIGN AND THE MAPPING, FROM THE INSTRUMENT, NOT INFERRED. In every .qsf the flow is:
inclusion and consent, welcome, the thirst rating, the instructions page (QID367), then
BlockRandomizer FL_1259 (SubSet 1, EvenPresentation) over three blocks: Sim_Enhanced,
Health_Focused, Control_Insurance (exp6: Control). The data's `FL_1259_DO` is that randomiser's
record of which block ran (asserted to be exactly one block name per analysed respondent, in
counts equal to the authors' analysed `cond`). Each block loops over its static list with
"Randomization": "All", so the order of the adverts was randomised per person; the export holds
no loop-order field (its timer columns are named by loop item, not by position), so the order
was NOT recorded. The row therefore lists the advert pages in the loop's own order after the
clause "(shown one per page, in a random order; the order was not recorded)" (CONVENTIONS,
feedback sequences, researchbox482). Each block's loop items and their graphics are asserted
below, so the arm-to-picture map is read from the instrument. In exp6 the first three loop
items of every block are the same three insurance adverts (shown in all arms: the authors'
filler), and only items 4-6 differ by arm.

CONDITION. shared_context is QID367 word-for-word ("Click >> to start" dropped, survey
mechanics). The arm text: the order clause, then one line per advert page: the page's words
(exp4 and exp5: the immersion instruction, the arm's loop prompt, then "Keep looking at the
image ... after 30 seconds."; exp6: "Please take a close look at this advertisement. The
advertisement will disappear automatically after 10 seconds."), then OUR "The advertisement:"
and every word printed on that picture in quotation marks (TEXT_IN_IMAGE, transcribed from the
fielded graphics at full size: the slogan, then the logo or bottle label, " / " between them),
then `<image>`. Then, word-for-word, the pages that led to the questions: QID370 ("You have
finished viewing all the advertisements ..."), QID1647 (the description task's introduction),
the description task's page (QID1625 / QID1658: "How would you describe this drink right now?"
with the bottle picture between its two sentences, quoted with OUR "The drink:"), and QID1632
("We would like to ask you a few more questions about the drink."); every "Click >> to ..." is
dropped. The description task's own answers (five free-text boxes) are not built and are not
narrated. Every rating page shows the same bottle picture again above its slider; the outcome
cannot carry a picture, and the bottle is already the condition's last picture, so the rating
reads "this drink" against it. Factor `advert`: simulation_enhancing (condition_num 0, code 1),
health_focused (1, code 2), control (2, code 3), the .qsf's block order.
  The choice (exp4 only, recipe osf_s4kwv_exp4_choice): the same arm text, then OUR "The
drinks:" with the words printed on the choice picture and the picture (IM_d6HC..., the
Aquaviva bottle beside a Coca-Cola bottle), which sat on the choice page between the question's
two sentences and the options. A separate recipe because a condition's pictures are per arm,
and the pair was shown only for this last question.

OUTCOMES (every slider 0-100 from the .qsf, whole numbers except where noted, labels from the
slider's own `Labels`; three labels sit at 0, 50 and 100, two at the ends).
  - "To what extent do you agree with the following statements?" then the item (the stem then
    the statement, the cfst2 layout): water_reward 1, 2, 4, 5 ("This drink would taste very
    nice", "... be very refreshing", "... make me feel energised", "I would really enjoy
    drinking this drink") and water_health 1-3 ("This drink is healthy", "... would help me
    reach my health goals", "... would be good for my body in the long-term"); Not at all /
    Somewhat / Completely.
  - water_attr (exp4): "How attractive do you find this drink?"; Not attractive / Somewhat
    attractive / Very attractive.
  - water_des: "How much would you like to drink this drink right now?"; Not at all / Very much.
  - water_sens (exp5, exp6): "When I see this drink..." then "I imagine drinking it", "I imagine
    its taste", "I Imagine what it will feel like in my mouth" (capital as printed); Not at all
    / Definitely; ONE decimal place (the slider's NumDecimals is 1, and about 70% of answers
    carry one), so the scale declares decimals: 1 (CONVENTIONS, amounts answered in decimals).
  - choice (exp4, own recipe): "Please imagine that you are offered a choice between these two
    drinks right now. Which one would you choose to drink right now?"; nominal, the two options
    enumerated as '1 means "Aquaviva water"; 2 means "Coca Cola"' (OUR words, the cfst2 form;
    the options are the .qsf's, horizontal, in that order).
  Task numbers follow each experiment's page order.
  NOT BUILT, with reasons: water_WTP ("How much would you be willing to pay for this drink?", a
  slider from 0 to 1.5 pounds in hundredths): THE SCALE CANNOT BE STATED, because a recipe's
  scale bounds are whole numbers and this slider ends at 1.5; stating 0 to 2 would tell the
  model a range no respondent had, and rescaling to pence would change the question's unit.
  It waits on a ruling (984 + 785 + 907 rows). The description task (free text), the attention
  checks (QID958, and frequency item 28), the closing hypothesis guess and comment boxes.

SAMPLE: the authors' analysed respondents, exactly (their pre-registered rules, applied in
their Rmd and re-derived here as a check). exp4 (paper Exp. 1): finished, confirmed ready,
aged 18-70 or age not a number, not living outside the UK, duration 106.5-1,704 s: 984 (paper
984). exp5 (Exp. 2): confirmed ready, less the one respondent the Rmd removes by id for a
timed-out session (R_1r7kMo0kSTvU8Sy): 785 (the paper prints 786; its Table 1 is reproduced
from the 785 to the printed digit). exp6 (Exp. 3): confirmed ready, duration at least 86.375
s, and at least one description box filled (the Rmd: "9 participants were missing FL data so
they were excluded automatically"), and finished (not written in the Rmd but observed: the one
unfinished respondent with filled boxes, R_1hFhsY8fGcWIxHu, is not in their file): 907 (paper
907). Each re-derivation is asserted equal to the
authors' file's response ids. participant_id is the Qualtrics ResponseId (no Prolific id is in
the export).

PERSONA: age (one exp4 answer, "6-", is not a number and is left absent, as the authors' file
has it); gender, the .qsf's labels word-for-word, except "Other/Prefer not to say", one option that
merges a non-answer with an answer, which is left absent (8 people across the three samples:
it cannot be stated as a gender, and QC rightly refuses a non-answer label); country_of_residence ("Where do you currently live?": England, Scotland, Wales,
Northern Ireland; "Other" chosen by nobody in the samples); thirst before the adverts ("How
thirsty do you feel right now?", asked before randomisation) and how often they usually consume
bottled water, tap water and sugary drinks (asked after the outcomes; behavioural history, the
rpynh precedent for a domain-adjacent habit), each rendered as the slider value followed by its
labelled points, e.g. "63 (0 = Not at all thirsty, 50 = Somewhat, 100 = Very thirsty)": the
number is the answer and the bracket is the slider's own legend, so the value is not read
without its scale. Height and weight are not mapped (answered in three unit systems; the
authors derive BMI).

INDEPENDENT REFERENCE (tests/test_gen_osf_s4kwv.py, from the BUILT rows): the paper's Table 1
for every built measure in all three experiments, means and SDs by arm (attractiveness, desire,
the anticipated reward and health composites as the means of their items, self-reported
drinking simulations), its Welch t statistics, the Exp. 1 choice counts, and the arm Ns, plus
every built answer equal to the export and the authors' composites equal per person.

Jev (scripts/recipe_prep.py) was not run: it is a paid call, and the instrument answers every
question it asks (the assignment is the flow's randomiser record, the persona questions carry
their own wording, and the only non-answer label is the merged "Other/Prefer not to say").
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_s4kwv"
RAW = REPO / "data" / "raw" / STUDY_ID
GRAPHICS = RAW / "qualtrics_graphics"
AUTHORS = RAW / "authors_rdata_csv"
CATALOG = REPO / "data" / "catalog" / "images.json"
RECIPES = REPO / "recipes" / "images"

LICENCE = (
    "No licence stated on OSF (node s4kwv and its parent d82h6 carry none, read from the OSF API "
    "on 11 Dec 2026); the UK Data Service ReShare record 856178 (Papies and Claassen, University "
    "of Glasgow) lists its ReadMe under CC BY-SA 4.0; the paper (BMC Public Health 2023) is CC BY "
    "4.0. https://osf.io/s4kwv/, https://reshare.ukdataservice.ac.uk/856178."
)

ORDER_CLAUSE = "(shown one per page, in a random order; the order was not recorded)"
AD_LEAD = "The advertisement:"  # ours
DRINK_LEAD = "The drink:"  # ours
PAIR_LEAD = "The drinks:"  # ours
MARKER = "<image>"

# --- what the pictures say, transcribed from the fielded graphics at full size ---------------
BOTTLE_WORDS = "AQUAVIVA / Mineral Water"
INSURANCE_LOGO = "HOME, CAR, LIFE."

SLOGAN = {
    "pool_sim": "INVIGORATE YOUR BODY WITH A COOL SPLASH OF AQUAVIVA",
    "beach_sim": "FEEL AND SHARE THE FRESH ENERGY OF SUMMER",
    "drinkers_sim": "REFRESH ALL YOUR SENSES WITH THIS SMOOTH, COOL WATER",
    "pool_health": "AQUAVIVA TAKES CARE OF YOUR HEALTH",
    "beach_health": "THE PUREST GIFT FOR HEALTHY BODIES",
    "drinkers_health": "STAY YOUNG WITH THIS PURIFYING WATER",
    "hikers_health": "AQUAVIVA TAKES CARE OF YOUR HEALTH",
    "stretch_health": "STAY YOUNG WITH THIS NOURISHING WATER",
    "hill_health": "THE HEALTHIEST GIFT FOR ALL-ROUND VITALITY",
    "piggy": "WITH US YOU SAVE EASILY AND HAPPILY",
    "boxes": "KEEP YOUR BELONGINGS IN SAFE HANDS",
    "convertible": "100% HASSLE-FREE: WE DO THE WORK, YOU ENJOY",
}

_BAND_TOP = "The slogan runs across the top in dark blue italic capitals on a pale band."
_BAND_LOW = "The slogan runs across the lower part in dark blue italic capitals on a pale band."
_BOTTLE_IN_AD = (
    "At the lower right stands a clear plastic bottle of water with a blue cap and a white "
    "label reading 'AQUAVIVA' in dark blue capitals over 'Mineral Water' in blue script (its "
    "last letters faint against a printed water splash)."
)
_LOGO = (
    "At the lower right is a logo: a blue house outline holding a yellow car, with two green "
    "leaves below the car and 'HOME, CAR, LIFE.' in blue capitals underneath. The photograph is "
    "softly blurred; no company name appears."
)
PHOTO = {
    "pool": "A landscape advert. A family plays with water in a sunny garden: a man in red "
    "shorts fires a water pistol, children stand in and around a blue inflatable paddling pool, "
    "and a woman in a bikini sprays a hose; water sprays through the air.",
    "beach": "A landscape advert. A group of young adults in swimwear run and leap into the sea "
    "at sunset with their arms raised, splashing through the shallow water, seen from behind "
    "against the low sun.",
    "drinkers": "A landscape advert. A young woman and a young man stand back to back under a "
    "blue sky, heads tipped back, each drinking from an upturned Aquaviva bottle.",
    "hikers": "A landscape advert. A smiling man and woman with rucksacks stand in a grassy hill "
    "landscape in evening light, touching their bottles of water together.",
    "stretch": "A landscape advert. A woman and a man sit on the grass in a park, smiling at "
    "each other as they stretch, each holding their trainers, the sun low behind trees.",
    "hill": "A landscape advert. Three young people with rucksacks walk up a dry grassy hillside "
    "towards a low sun, seen from behind.",
    "piggy": "A landscape advert. A hand drops a coin into a white piggy bank on a wooden table; "
    "a person in a mustard jumper sits behind it.",
    "boxes": "A landscape advert, seen from above: a young man and woman sit on a wooden floor "
    "against a white wall among cardboard moving boxes, looking at a tablet.",
    "convertible": "A landscape advert. Bare feet rest crossed on the windscreen frame of an open "
    "convertible car parked beside a field of ripe wheat under a pale blue sky.",
}

DESCRIPTION: dict[str, str] = {
    **{
        f"{scene}_{kind}": f"{PHOTO[scene]} {_BAND_TOP} {_BOTTLE_IN_AD}"
        for scene, kind in (
            ("pool", "sim"),
            ("beach", "sim"),
            ("drinkers", "sim"),
            ("pool", "health"),
            ("beach", "health"),
            ("drinkers", "health"),
            ("hikers", "health"),
        )
    },
    "stretch_health": f"{PHOTO['stretch']} {_BAND_LOW} {_BOTTLE_IN_AD}",
    "hill_health": f"{PHOTO['hill']} {_BAND_LOW} {_BOTTLE_IN_AD}",
    "piggy": f"{PHOTO['piggy']} {_BAND_TOP} {_LOGO}",
    "boxes": f"{PHOTO['boxes']} {_BAND_LOW} {_LOGO}",
    "convertible": f"{PHOTO['convertible']} {_BAND_TOP} {_LOGO}",
    "table_garden": "A product photograph with no slogan: a clear plastic bottle of water with a "
    "blue cap and a white label reading 'AQUAVIVA' and 'Mineral Water' stands on a white wooden "
    "table in front of a blurred green garden.",
    "table_sky": "A product photograph with no slogan: the same Aquaviva mineral water bottle "
    "stands on a brown wooden table, with blurred trees, grass and a cloudy blue sky behind.",
    "table_leaves": "A product photograph with no slogan: the same Aquaviva mineral water bottle "
    "stands on reddish wooden decking, with green leaves hanging in from the top and a blurred "
    "light green background.",
    "bottle": "A clear plastic bottle of water with a blue screw cap, alone on a white "
    "background, upright and seen from the front. Its white label carries a printed water "
    "splash, 'AQUAVIVA' in dark blue capitals and 'Mineral Water' in blue script beneath.",
    "choice": "Two bottles side by side on a white background: on the left the Aquaviva mineral "
    "water bottle (blue cap, white label reading 'AQUAVIVA' and 'Mineral Water'); on the right "
    "a plastic bottle of Coca-Cola with a red cap and a red label carrying the white Coca-Cola "
    "script logo. The small print on the cola label is too small to read.",
}


def ad_words(scene: str) -> str:
    """Every word printed on an advert picture, ' / ' between blocks."""
    if scene in ("piggy", "boxes", "convertible"):
        return f"{SLOGAN[scene]} / {INSURANCE_LOGO}"
    if scene.startswith("table_"):
        return BOTTLE_WORDS
    return f"{SLOGAN[scene]} / {BOTTLE_WORDS}"


TEXT_IN_IMAGE: dict[str, str] = {
    **{s: ad_words(s) for s in DESCRIPTION if s not in ("bottle", "choice")},
    "bottle": BOTTLE_WORDS,
    "choice": f"{BOTTLE_WORDS} / Coca-Cola",
}

# --- the pages, word-for-word from the .qsf (typography only) ---------------------------------
IMMERSE = (
    "Please take a close look at this advertisement. Try to immerse yourself in the situation "
    "shown in the ad, really imagine being there. Then, imagine interacting with the product in "
    "the situation shown as best as you can, and with as much detail as possible."
)
KEEP = (
    "Keep looking at the image, and imagine this for 30 seconds. The image will disappear "
    "automatically after 30 seconds."
)
PROMPT = {
    "sim": "Imagine that you are in this situation, and you are holding this drink in your hand. "
    "What would it feel like to drink it? How would the drink taste and feel in your mouth? How "
    "would your body feel after drinking it?",
    "health": "Imagine how your life would be affected if you had this drink. How would drinking "
    "this drink affect your health? How would the drink affect your body in the long-term? How "
    "would consuming this drink influence your health goals?",
    "control": "Imagine that you are in this situation, and you own a product of this insurance "
    "company. What would it feel like to own this insurance? What sensations would you feel if "
    "you owned this insurance? How would having this insurance feel in your day-to-day life?",
}
GLANCE = (
    "Please take a close look at this advertisement. The advertisement will disappear "
    "automatically after 10 seconds."
)
INTRO_3 = (
    "Welcome to this survey! In the first part of this survey, we will ask you to take a look at "
    "3 advertisements. Please carefully follow the instructions that you will receive while "
    "viewing the advertisements. In the second part of the survey, we will ask you to rate some "
    "products."
)
INTRO_6 = (
    "We will now ask you to take a look at 6 advertisements. After viewing the advertisements, "
    "we will ask you questions about the products and the advertisements."
)
FINISHED_3 = (
    "You have finished viewing all the advertisements. Now, we would like to ask you some "
    "questions about some products."
)
FINISHED_6 = (
    "You have finished viewing all the advertisements. Now, we would like to ask you some "
    "questions about the products and the advertisements."
)
DESCRIBE_3 = (
    "We will now show you an image of a drink. We would like to ask you to describe this drink "
    "spontaneously. Don't think too much about your answers, just list what comes to mind "
    "easily. There are no right or wrong answers. Just indicate how YOU would describe this "
    "drink at this moment. Simply type your answers as words or short phrases into the text "
    "boxes provided."
)
DESCRIBE_6 = (
    "We will now show you an image of a drink. Please describe this drink spontaneously. Don't "
    "think too much about your answer, just list what comes to mind easily. There are no right "
    "or wrong answers. Just indicate how YOU would describe this drink at this moment. Simply "
    "type your answers as words or short phrases into the text boxes provided."
)
FL_Q = "How would you describe this drink right now?"
FL_AFTER = "Please try to use all 5 boxes. Type in what comes to mind spontaneously."
MORE = "We would like to ask you a few more questions about the drink."
CLICK = re.compile(r"\s*Click >> to (?:start|continue)$")

AGREE = "To what extent do you agree with the following statements?"
SEE = "When I see this drink..."
CHOICE_Q = (
    "Please imagine that you are offered a choice between these two drinks right now. Which one "
    "would you choose to drink right now?"
)
CHOICES = ["Aquaviva water", "Coca Cola"]

ARM_NAMES = {1: "simulation_enhancing", 2: "health_focused", 3: "control"}
KIND = {1: "sim", 2: "health", 3: "control"}

# --- the bottle and the pair: one file each, used by every experiment -------------------------
BOTTLE_IM = "IM_5d6UKMHGTW176n4"
CHOICE_IM = "IM_d6HCQmJKM23n4bk"


@dataclass(frozen=True)
class Outcome:
    var: str  # column in the export
    qid: str
    choice: str  # the slider row's choice id within the question
    question: str
    labels: tuple[str, ...]  # slider labels, in order
    decimals: int = 0


def _agree(var: str, qid: str, choice: str, item: str) -> Outcome:
    return Outcome(var, qid, choice, f"{AGREE} {item}", ("Not at all", "Somewhat", "Completely"))


REWARD = [
    _agree("water_reward_1", "QID1633", "1", "This drink would taste very nice"),
    _agree("water_reward_2", "QID1633", "2", "This drink would be very refreshing"),
    _agree("water_reward_4", "QID1633", "4", "This drink would make me feel energised"),
    _agree("water_reward_5", "QID1633", "5", "I would really enjoy drinking this drink"),
]
HEALTH = [
    _agree("water_health_1", "QID1637", "1", "This drink is healthy"),
    _agree("water_health_2", "QID1637", "2", "This drink would help me reach my health goals"),
    _agree(
        "water_health_3", "QID1637", "3", "This drink would be good for my body in the long-term"
    ),
]
ATTR = Outcome(
    "water_attr_1",
    "QID1634",
    "1",
    "How attractive do you find this drink?",
    ("Not attractive", "Somewhat attractive", "Very attractive"),
)
DESIRE = Outcome(
    "water_des_1",
    "QID1635",
    "1",
    "How much would you like to drink this drink right now?",
    ("Not at all", "Very much"),
)
SENS = [
    Outcome(f"water_sens _{c}", "QID1657", c, f"{SEE} {item}", ("Not at all", "Definitely"), 1)
    for c, item in (
        ("1", "I imagine drinking it"),
        ("5", "I imagine its taste"),
        ("6", "I Imagine what it will feel like in my mouth"),
    )
]


@dataclass(frozen=True)
class Experiment:
    name: str  # exp4 / exp5 / exp6
    paper: str  # the paper's numbering
    csv: str
    qsf: str
    n: int
    arm_n: dict[int, int]
    intro: str
    finished: str
    describe: str
    fl_qid: str
    blocks: dict[int, str]  # code -> block name (FL_1259_DO value)
    ad_qid: dict[int, str]  # code -> the display question carrying the loop fields
    # code -> loop items in order: (graphic, scene)
    loops: dict[int, list[tuple[str, str]]]
    outcomes: list[Outcome]
    water_block: list[str]  # question ids of the `water` block in page order
    pins: dict[str, str] = field(default_factory=dict)

    @property
    def dir(self) -> Path:
        return RAW / f"Experiment {self.paper}"


EXP4 = Experiment(
    name="exp4",
    paper="1",
    csv="Raw_qualtrics_data_exp4_an.csv",
    qsf="Sugary_drinks_Project_3_Exp4.qsf",
    n=984,
    arm_n={1: 328, 2: 328, 3: 328},
    intro=INTRO_3,
    finished=FINISHED_3,
    describe=DESCRIBE_3,
    fl_qid="QID1625",
    blocks={1: "Sim_Enhanced", 2: "Health_Focused", 3: "Control_Insurance"},
    ad_qid={1: "QID1612", 2: "QID1618", 3: "QID1655"},
    loops={
        1: [
            ("IM_4Vf0vC2NTVRmkNo", "pool_sim"),
            ("IM_9LC8wxBep0A6e22", "beach_sim"),
            ("IM_bEDyyor6sugftQO", "drinkers_sim"),
        ],
        2: [
            ("IM_6S6Ye4WGVYSq42G", "pool_health"),
            ("IM_5ojZshWZ80nTwyi", "beach_health"),
            ("IM_839DekPbZnnxMZU", "drinkers_health"),
        ],
        3: [
            ("IM_8ravplMLedVVhj0", "piggy"),
            ("IM_09d327szxRgLyMS", "boxes"),
            ("IM_1ZGxRn2w2thaUzc", "convertible"),
        ],
    },
    outcomes=[*REWARD, ATTR, DESIRE, *HEALTH],
    water_block=["QID1632", "QID1633", "QID1634", "QID1635", "QID1636", "QID1637", "QID1649"],
)
EXP5 = Experiment(
    name="exp5",
    paper="2",
    csv="Raw_qualtrics_data_exp5_an.csv",
    qsf="Sugary_drinks_Project_3_Exp5.qsf",
    n=785,
    arm_n={1: 265, 2: 259, 3: 261},
    intro=INTRO_3,
    finished=FINISHED_3,
    describe=DESCRIBE_3,
    fl_qid="QID1658",
    blocks={1: "Sim_Enhanced", 2: "Health_Focused", 3: "Control_Insurance"},
    ad_qid={1: "QID1612", 2: "QID1618", 3: "QID1655"},
    loops={
        1: [
            ("IM_246h0gVdxhYJgR8", "pool_sim"),
            ("IM_07AePjfmeTs4kXY", "beach_sim"),
            ("IM_aaefncchFybYe2i", "drinkers_sim"),
        ],
        2: [
            ("IM_cYZ8g5MAyy2wqlU", "hikers_health"),
            ("IM_8rijPUgG04fhpEq", "stretch_health"),
            ("IM_0jjmeZcqkcj4nOe", "hill_health"),
        ],
        3: [
            ("IM_23lmO78mxe24U2W", "piggy"),
            ("IM_abfu347EunFMxIW", "boxes"),
            ("IM_6yteyrJbrvSlM10", "convertible"),
        ],
    },
    outcomes=[DESIRE, *SENS, *REWARD, *HEALTH],
    water_block=[
        "QID1632",
        "QID1635",
        "QID1636",
        "QID1657",
        "QID958",
        "QID1633",
        "QID1637",
    ],
)
_FILLER = [
    ("IM_8dmbHVxhBqa64K2", "piggy"),
    ("IM_5hDGJTEh5ITm3tk", "boxes"),
    ("IM_bEIecQyUpIGPPLM", "convertible"),
]
EXP6 = Experiment(
    name="exp6",
    paper="3",
    csv="Raw_qualtrics_data_exp6_an.csv",
    qsf="Sugary_drinks_Project_3_Exp6.qsf",
    n=907,
    arm_n={1: 302, 2: 303, 3: 302},
    intro=INTRO_6,
    finished=FINISHED_6,
    describe=DESCRIBE_6,
    fl_qid="QID1658",
    blocks={1: "Sim_Enhanced", 2: "Health_Focused", 3: "Control"},
    ad_qid={1: "QID1612", 2: "QID1661", 3: "QID1663"},
    loops={
        1: [
            *_FILLER,
            ("IM_50YUPDIaoErhkfc", "pool_sim"),
            ("IM_56zjaTjXEB3XZoG", "beach_sim"),
            ("IM_0vnBCExT4Hduu2O", "drinkers_sim"),
        ],
        2: [
            *_FILLER,
            ("IM_0dGeewzf5ZchvOS", "hikers_health"),
            ("IM_cGcercWxKywyrBk", "stretch_health"),
            ("IM_8evNmwhUneT4gDA", "hill_health"),
        ],
        3: [
            *_FILLER,
            ("IM_elXiHOhVg6uWB38", "table_garden"),
            ("IM_bIRrDWghx2uShBY", "table_sky"),
            ("IM_a9SX9SNDN6A7n38", "table_leaves"),
        ],
    },
    outcomes=[*SENS, DESIRE, *REWARD, *HEALTH],
    water_block=[
        "QID1632",
        "QID1657",
        "QID1635",
        "QID1636",
        "QID958",
        "QID1633",
        "QID1637",
    ],
)
EXPERIMENTS = [EXP4, EXP5, EXP6]

# sha256 of every input used, as fetched on 11 Dec 2026 (OSF's own hashes for the OSF files).
PINNED: dict[Path, str] = {
    RAW / "Experiment 1/Data and results/Raw_qualtrics_data_exp4_an.csv": (
        "2f91b831f596f703b1cba7c8149abfcca67f326c210e0eea41097846eddab025"
    ),
    RAW / "Experiment 1/Materials/Sugary_drinks_Project_3_Exp4.qsf": (
        "8c19bd37a42f0e24d0ee30c78d50689e3fe704dca1725b667eb56d493fd219bb"
    ),
    RAW / "Experiment 2/Data and results/Raw_qualtrics_data_exp5_an.csv": (
        "61d430b1d995c530d4206a8db8e78335d604f09e956e0650fbbaa7d09429c9e6"
    ),
    RAW / "Experiment 2/Materials/Sugary_drinks_Project_3_Exp5.qsf": (
        "9348acc212a56824fa7f9292e49e6e0648d058afa5da1dafa23d3305cbeaecfa"
    ),
    RAW / "Experiment 3/Data and results/Raw_qualtrics_data_exp6_an.csv": (
        "3103b872b3fb1c92b7783d7e3e0752e919099bfaaba46a94b4dd4169f751741e"
    ),
    RAW / "Experiment 3/Materials/Sugary_drinks_Project_3_Exp6.qsf": (
        "2e6ee6fc047eaef15d548efb4a36a32c8a1abc97fe09a408e103ccb767c5b583"
    ),
    # The authors' analysed files (p3_exp<k>.Rdata), written out with R as described above.
    AUTHORS / "p3_exp4.csv": "8bb903f13d942152e2e31c585c24198684530a56a29b0d1db79e9b1edaf07b7e",
    AUTHORS / "p3_exp5.csv": "84476691f34a7ee739f04d4c6d365899ed94a2e27be96f1da4f9d095fba699b8",
    AUTHORS / "p3_exp6.csv": "ad610a0f8b387618d49e35ef92f070f45be8db251fc6ff7688966255c138e675",
}

# The fielded Qualtrics graphics used, as fetched on 11 Dec 2026 (qualtrics_graphics/SHA256SUMS).
GRAPHIC_SHA256: dict[str, str] = {
    "IM_07AePjfmeTs4kXY": "c636bbb8242c22233f889fb6d174308a3e772911fa583ffb90056c1836da9244",
    "IM_09d327szxRgLyMS": "20db6df7fbedbe6450b0a50fcba472a54988f0877053f1371404bd4c8bec84ed",
    "IM_0dGeewzf5ZchvOS": "2063bef2e87be3d687386134bb4e0231aae24029be30761693006227a54757f9",
    "IM_0jjmeZcqkcj4nOe": "197111c3b4bb0a6b117e4f21955dfd245411d2d8be6ef79f5836f55d953bb656",
    "IM_0vnBCExT4Hduu2O": "a7e62439da92a3568e206eb1d31349e948c3a1723bbec641c319c0c22902ba0f",
    "IM_1ZGxRn2w2thaUzc": "80500f7e4b6eb84a1ea107d23d50d88ec7bc6c98a99af1c39c184fa587382240",
    "IM_23lmO78mxe24U2W": "14c47186a46caa55b119c4438f334362ef13749fff50c5bf3dc5f15fa394e760",
    "IM_246h0gVdxhYJgR8": "5e7649da9131baad2d47aa0a9a1846eca0a363281481cc716ae651d33357da5e",
    "IM_4Vf0vC2NTVRmkNo": "5e7649da9131baad2d47aa0a9a1846eca0a363281481cc716ae651d33357da5e",
    "IM_50YUPDIaoErhkfc": "ab986eeb6284dc8fa7f90a39a87dfe7263559dd7799d648b217da76b6211f302",
    "IM_56zjaTjXEB3XZoG": "51c4eb2ed1a6aa30b01da81753aa8fe1049218048a01b2c1a6a0d6d45593b55c",
    "IM_5d6UKMHGTW176n4": "d3d9088aff89083f1fc2abd7a689d13af6d51e419b01017f36fadc7b6df64e32",
    "IM_5hDGJTEh5ITm3tk": "0a97fda540bccdb74ab231bdd0dc2e8554984014fded9a3fc562e2c25723ebdb",
    "IM_5ojZshWZ80nTwyi": "175507f158659254722046e6ec181c5a39c3edb9ef223838605dd43c9b245cb3",
    "IM_6S6Ye4WGVYSq42G": "2adc329d9c8307f4d436950712552ef31da99fe403f59b8f76d3c2883aa95bca",
    "IM_6yteyrJbrvSlM10": "0274cec5d8a40d92b5f0be8e56d7f0f9d87bfbb3195bc7c26cecc4d75df5b536",
    "IM_839DekPbZnnxMZU": "10207f044be8eb54d174146802f3674fd7b2a81b0564f69b7556eb70d126c92a",
    "IM_8dmbHVxhBqa64K2": "2e4d48628428d118f37905df64f40abb36e874284a936e6d38ee0ae9e45492c3",
    "IM_8evNmwhUneT4gDA": "1b4710a937473ef57aa1a70df06f0fb35258e45dbcbbc78c5c9af560fe1cde56",
    "IM_8ravplMLedVVhj0": "4e649b43e024d3022fce366cb33d4142ffc84dd9786536a995715fd44ef43abc",
    "IM_8rijPUgG04fhpEq": "dcd62e5f9e893113fd14946f6fb48c19495438c2c10e10c55445854d213b1864",
    "IM_9LC8wxBep0A6e22": "c636bbb8242c22233f889fb6d174308a3e772911fa583ffb90056c1836da9244",
    "IM_a9SX9SNDN6A7n38": "9e26e14eb0d199929fe6f67472ce414c242a42d513e03a197596ac266625574d",
    "IM_aaefncchFybYe2i": "f1c7b5052f1a4dbc0a2776f9a372949196d900119929d0cba541f74155fa51d4",
    "IM_abfu347EunFMxIW": "75bffe2b95fdab3e47bd0f8183a755c4ba3cd166cfebd4c43839f045d1457c4a",
    "IM_bEDyyor6sugftQO": "f1c7b5052f1a4dbc0a2776f9a372949196d900119929d0cba541f74155fa51d4",
    "IM_bEIecQyUpIGPPLM": "e15a9207606432f0e248cca106e453bde43ccf07333fc22e339f00ef38ce7858",
    "IM_bIRrDWghx2uShBY": "7321b67f35946cfdd95ff4bb843749861603ef8dcff37ff75b66644ccd9ca064",
    "IM_cGcercWxKywyrBk": "d185d2849cc62d7593df3b6b6087e48f7e5db7748acdf5d4425cfe6af4aa37cc",
    "IM_cYZ8g5MAyy2wqlU": "b107e5d7c2953eb98a5caa702b58771d919db02a7a3fba190a5c0f31b0aec948",
    "IM_d6HCQmJKM23n4bk": "0f59d6db567130f601a6cbf73ba32e84028268c414a4c2a57bd35a3ae1c31042",
    "IM_elXiHOhVg6uWB38": "858e3620bb22ceea220f830f0b340410d01b5f9897b2ef91060bc3bc67e9a711",
}


def plain(s: str) -> str:
    """HTML to text, typography normalised (CONVENTIONS): words never change.

    Block tags become a space; inline tags (bold) vanish, so "<strong> there</strong>." keeps
    its full stop against the word.
    """
    s = re.sub(r"<(?:br|/?p|/?div|/?li|/?ul)\b[^>]*>", " ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def page(s: str) -> str:
    """A page's words without its "Click >> to ..." line."""
    return CLICK.sub("", plain(s))


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------


def sha256(path: Path) -> str:
    from micromotives_datasets.images import sha256_of

    return sha256_of(path)


def graphic(im: str) -> Path:
    (path,) = [p for p in GRAPHICS.glob(f"{im}.*") if p.suffix in (".jpg", ".png")]
    return path


def check_pins() -> None:
    for path, want in PINNED.items():
        assert sha256(path) == want, path
    assert sorted(GRAPHIC_SHA256) == used_graphics()
    for im, want in GRAPHIC_SHA256.items():
        assert sha256(graphic(im)) == want, im


def used_graphics() -> list[str]:
    ims = [im for e in EXPERIMENTS for loop in e.loops.values() for im, _ in loop]
    return sorted({*ims, BOTTLE_IM, CHOICE_IM})


@cache
def qsf(exp: str) -> dict[str, Any]:
    e = next(x for x in EXPERIMENTS if x.name == exp)
    data: dict[str, Any] = json.loads((e.dir / "Materials" / e.qsf).read_text())
    return data


def questions(exp: str) -> dict[str, dict[str, Any]]:
    return {
        el["Payload"]["QuestionID"]: el["Payload"]
        for el in qsf(exp)["SurveyElements"]
        if el["Element"] == "SQ"
    }


def blocks(exp: str) -> dict[str, dict[str, Any]]:
    out = {}
    for el in qsf(exp)["SurveyElements"]:
        if el["Element"] == "BL":
            p = el["Payload"]
            for b in p.values() if isinstance(p, dict) else p:
                if isinstance(b, dict):
                    out[b["Description"]] = b
    return out


def check_instrument(e: Experiment) -> None:
    """The flow, every arm's loop of pictures and prompts, and every word used, from the .qsf."""
    flow = next(x for x in qsf(e.name)["SurveyElements"] if x["Element"] == "FL")["Payload"]
    by_id = {b["ID"]: name for name, b in blocks(e.name).items()}
    top = [by_id.get(f.get("ID", ""), f["Type"]) for f in flow["Flow"]]
    i = top.index("BlockRandomizer")
    assert top[i - 2 : i] == ["Thirst", "Instructions_conditions"], top
    # exp4 puts its attention-check slider (QID958, not narrated) on a page of its own before
    # the questions; exp5 and exp6 put it inside the `water` block.
    attention = ["Attention"] if e.name == "exp4" else []
    assert top[i + 1 :] == [
        "end_advertisements",
        "Feature_listing",
        *attention,
        "water",
        "demographics",
        "end",
        "debriefing",
        "EndSurvey",
    ], top
    rnd = flow["Flow"][i]
    assert rnd["FlowID"] == "FL_1259" and rnd["SubSet"] == 1 and rnd["EvenPresentation"] is True
    assert [by_id[g["ID"]] for g in rnd["Flow"]] == list(e.blocks.values())
    q = questions(e.name)
    for code, name in e.blocks.items():
        b = blocks(e.name)[name]
        loop = b["Options"]["LoopingOptions"]
        assert b["Options"]["Looping"] == "Static" and loop["Randomization"] == "All"
        items = loop["Static"]
        assert list(items) == [str(k) for k in range(1, len(e.loops[code]) + 1)]
        for (im, _), item in zip(e.loops[code], items.values(), strict=True):
            assert re.findall(r"IM=(IM_\w+)", item["1"]) == [im], (name, item)
            if e.name != "exp6":
                assert plain(item["2"]) == PROMPT[KIND[code]], (name, item["2"])
        qids = [x.get("QuestionID") for x in b["BlockElements"]]
        assert (
            len(qids) == 2 and qids[1] == e.ad_qid[code] and q[qids[0]]["QuestionType"] == "Timing"
        )
        shown = plain(q[e.ad_qid[code]]["QuestionText"])
        if e.name == "exp6":
            assert shown == f"{GLANCE} ${{lm://Field/1}}", shown
        else:
            assert shown == f"{IMMERSE} ${{lm://Field/2}} {KEEP} ${{lm://Field/1}}", shown
    # The pages around the adverts.
    (intro,) = [x["QuestionID"] for x in blocks(e.name)["Instructions_conditions"]["BlockElements"]]
    assert page(q[intro]["QuestionText"]) == e.intro
    end = [x.get("QuestionID") for x in blocks(e.name)["end_advertisements"]["BlockElements"]]
    assert end == ["QID370", None, "QID1647"]
    assert page(q["QID370"]["QuestionText"]) == e.finished
    assert page(q["QID1647"]["QuestionText"]) == e.describe
    fl = [x.get("QuestionID") for x in blocks(e.name)["Feature_listing"]["BlockElements"]]
    assert fl == [e.fl_qid]
    raw_fl = q[e.fl_qid]["QuestionText"]
    assert re.findall(r"IM=(IM_\w+)", raw_fl) == [BOTTLE_IM]
    before, after = raw_fl.split("<img", 1)
    assert plain(before) == FL_Q and plain(after.split(">", 1)[1]) == FL_AFTER
    # The questions' block, page by page, and every outcome's words and labels.
    water = [x.get("QuestionID") for x in blocks(e.name)["water"]["BlockElements"]]
    assert [x for x in water if x] == e.water_block, water
    assert all(water[k] is None for k in range(1, len(water), 2)), "one question per page"
    assert page(q["QID1632"]["QuestionText"]) == MORE
    for o in e.outcomes:
        p = q[o.qid]
        assert p["QuestionType"] == "Slider"
        stem = plain(p["QuestionText"])
        disp = plain(p["Choices"][o.choice]["Display"])
        assert (f"{stem} {disp}" if disp else stem) == o.question, (stem, disp)
        labels = p["Labels"]
        assert [plain(labels[k]["Display"]) for k in sorted(labels, key=int)] == list(o.labels)
        cfg = p["Configuration"]
        assert (cfg["CSSliderMin"], cfg["CSSliderMax"]) == (0, 100)
        assert int(cfg["NumDecimals"]) == o.decimals, (o.var, cfg["NumDecimals"])
    # Not built: willingness to pay ends at 1.5 (see the docstring).
    wtp = q["QID1636"]["Configuration"]
    assert (wtp["CSSliderMin"], wtp["CSSliderMax"], int(wtp["NumDecimals"])) == (0, 1.5, 2)
    if e.name == "exp4":
        p = q["QID1649"]
        before, after = p["QuestionText"].split("<img", 1)
        assert plain(before) == CHOICE_Q
        assert re.findall(r"IM=(IM_\w+)", p["QuestionText"]) == [CHOICE_IM]
        assert [plain(p["Choices"][k]["Display"]) for k in map(str, p["ChoiceOrder"])] == CHOICES


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


def export(e: Experiment) -> pd.DataFrame:
    df = pd.read_csv(e.dir / "Data and results" / e.csv, skiprows=[1, 2], dtype=str)
    assert df["ResponseId"].is_unique
    return df


def authors_ids(e: Experiment) -> list[str]:
    a = pd.read_csv(AUTHORS / f"p3_{e.name}.csv", dtype=str)
    assert len(a) == e.n and a["response_id"].is_unique
    return list(a["response_id"])


def rule_sample(e: Experiment, df: pd.DataFrame) -> set[str]:
    """The authors' exclusion rules, as their Rmd applies them."""
    ok = df["study_instructions"] == "I confirm that I am ready to begin"
    dur = pd.to_numeric(df["Duration (in seconds)"])
    if e.name == "exp4":
        age = pd.to_numeric(df["age"], errors="coerce")
        ok &= df["Finished"] == "TRUE"
        ok &= age.isna() | age.between(18, 70)
        ok &= df["currently_living"] != "Other"
        ok &= dur.between(106.5, 1704)
    elif e.name == "exp5":
        ok &= df["ResponseId"] != "R_1r7kMo0kSTvU8Sy"
    else:
        boxes = [c for c in df.columns if c.startswith("feature_listing")]
        assert len(boxes) == 5
        ok &= dur >= 86.375
        ok &= df[boxes].notna().any(axis=1)
        # Not written in the Rmd, observed: the one unfinished respondent who filled the
        # description boxes (R_1hFhsY8fGcWIxHu, Progress 63, no persona answers) is absent
        # from the authors' file; every one of their 907 finished.
        ok &= df["Finished"] == "TRUE"
    return set(df.loc[ok, "ResponseId"])


FREQ_LABELS = "(0 = Never, 50 = Sometimes, 100 = Very often)"
THIRST_LABELS = "(0 = Not at all thirsty, 50 = Somewhat, 100 = Very thirsty)"
FREQ = {
    "frequency_1": "usual_consumption_of_bottled_water",
    "frequency_2": "usual_consumption_of_tap_water",
    "frequency_27": "usual_consumption_of_sugary_drinks",
}
GENDER = ["Male", "Female", "Non-binary", "Other/Prefer not to say"]
GENDER_MERGED = "Other/Prefer not to say"  # an answer and a non-answer in one option: absent
NATIONS = ["England", "Scotland", "Wales", "Northern Ireland"]


def _whole(v: pd.Series) -> pd.Series:
    x = pd.to_numeric(v)
    assert x.notna().all() and (x == x.round()).all() and x.between(0, 100).all()
    return x.astype(int)


def derive(e: Experiment) -> pd.DataFrame:
    df = export(e)
    ids = authors_ids(e)
    assert rule_sample(e, df) == set(ids), e.name
    df = df.set_index("ResponseId").loc[ids].reset_index()
    code = {name: c for c, name in e.blocks.items()}
    assert df["FL_1259_DO"].isin(list(code)).all()
    out = pd.DataFrame({"participant_id": df["ResponseId"]})
    out["arm"] = df["FL_1259_DO"].map(code)
    assert out["arm"].value_counts().to_dict() == e.arm_n
    for o in e.outcomes:
        if o.decimals:
            x = pd.to_numeric(df[o.var])
            assert x.notna().all() and x.between(0, 100).all()
            assert (x * 10 == (x * 10).round()).all()
            out[o.var] = x
        else:
            out[o.var] = _whole(df[o.var])
    if e.name == "exp4":
        assert df["choice"].isin(CHOICES).all()
        out["choice"] = df["choice"].map({c: i for i, c in enumerate(CHOICES, 1)})
    # Persona.
    age = pd.to_numeric(df["age"], errors="coerce")
    assert (age.dropna() == age.dropna().round()).all()
    assert age.isna().sum() == (1 if e.name == "exp4" else 0)
    out["age"] = age.astype("Int64")
    assert df["gender"].isin(GENDER).all()
    out["gender"] = df["gender"].where(df["gender"] != GENDER_MERGED)
    assert df["currently_living"].isin(NATIONS).all()
    out["country_of_residence"] = df["currently_living"]
    out["thirst_before_the_adverts"] = [f"{v} {THIRST_LABELS}" for v in _whole(df["thirst_2"])]
    for col, key in FREQ.items():
        out[key] = [f"{v} {FREQ_LABELS}" for v in _whole(df[col])]
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def image_id(e: Experiment, code: int, k: int) -> str:
    if e.name == "exp6" and k < 3:
        return f"{STUDY_ID}_exp6_filler{k + 1}"
    return f"{STUDY_ID}_{e.name}_{KIND[code]}{k + 1 - (3 if e.name == 'exp6' else 0)}"


BOTTLE_ID = f"{STUDY_ID}_bottle"
CHOICE_ID = f"{STUDY_ID}_exp4_choice"


def ad_page(e: Experiment, code: int, scene: str) -> str:
    words = f'{AD_LEAD} "{ad_words(scene)}" {MARKER}'
    if e.name == "exp6":
        return f"{GLANCE} {words}"
    return f"{IMMERSE} {PROMPT[KIND[code]]} {KEEP} {words}"


def arm_text(e: Experiment, code: int, choice: bool = False) -> str:
    pages = [f"- {ad_page(e, code, scene)}" for _, scene in e.loops[code]]
    parts = [
        ORDER_CLAUSE + "\n\n" + "\n\n".join(pages),
        e.finished,
        e.describe,
        f'{FL_Q} {DRINK_LEAD} "{BOTTLE_WORDS}" {MARKER} {FL_AFTER}',
        MORE,
    ]
    if choice:
        parts.append(f'{PAIR_LEAD} "{TEXT_IN_IMAGE["choice"]}" {MARKER}')
    return "\n\n".join(parts)


def arms(e: Experiment, choice: bool = False) -> list[dict[str, Any]]:
    out = []
    for code in e.blocks:
        images = [image_id(e, code, k) for k in range(len(e.loops[code]))] + [BOTTLE_ID]
        if choice:
            images.append(CHOICE_ID)
        out.append(
            {
                "raw": code,
                "condition_num": code - 1,
                "factors": {"advert": ARM_NAMES[code]},
                "text": arm_text(e, code, choice),
                "images": images,
            }
        )
    return out


def outcome_entry(o: Outcome, task: int) -> dict[str, Any]:
    scale: dict[str, Any] = {"min": 0, "max": 100, "min_label": o.labels[0]}
    scale["max_label"] = o.labels[-1]
    if len(o.labels) == 3:
        scale["mid_label"] = o.labels[1]
    entry: dict[str, Any] = {"var": o.var, "task_num": task, "question": o.question}
    if o.decimals:
        scale["decimals"] = o.decimals
        entry["scale"] = scale
    else:
        entry["scale"] = scale
        entry["response_recode"] = {i: i for i in range(101)}
    return entry


TITLE = {
    "exp4": "Three adverts for a made-up bottled water (enjoyment-focused or health-focused, with "
    "instructions to imagine the scene) or three insurance adverts, then ratings of the water "
    "(UK adults, 2021; Claassen and Papies Exp. 1)",
    "exp4_choice": "Three adverts for a made-up bottled water (enjoyment-focused or "
    "health-focused) or three insurance adverts, then a choice between that water and a "
    "Coca-Cola (UK adults, 2021; Claassen and Papies Exp. 1)",
    "exp5": "Three adverts for a made-up bottled water (enjoyment-focused or health-focused, with "
    "instructions to imagine the scene) or three insurance adverts, then desire for the water, "
    "imagined drinking and ratings (UK adults, 2021; Claassen and Papies Exp. 2)",
    "exp6": "Six adverts viewed briefly: three insurance adverts plus three for a made-up bottled "
    "water (enjoyment-focused, health-focused or plain product shots), then imagined drinking, "
    "desire and ratings of the water (UK adults, 2021-22; Claassen and Papies Exp. 3)",
}


def notes(e: Experiment, choice: bool) -> str:
    sample = {
        "exp4": "984 UK adults on Prolific (paper Exp. 1: 984), the authors' analysed file.",
        "exp5": "785 UK adults on Prolific, the authors' analysed file (the paper prints 786 for "
        "Exp. 2; its Table 1 is reproduced from these 785).",
        "exp6": "907 UK adults on Prolific (paper Exp. 3: 907), the authors' analysed file.",
    }[e.name]
    design = (
        "CONDITION. The instructions page (QID367) word-for-word, then the arm's adverts in the "
        "loop's own order after OUR clause '(shown one per page, in a random order; the order "
        "was not recorded)': each page's words word-for-word, then OUR 'The advertisement:', "
        "the words printed on the picture in quotation marks (transcribed from the fielded "
        "Qualtrics graphic) and the picture. Then the pages before the questions word-for-word "
        "(QID370, QID1647, the description page with the bottle picture after OUR 'The "
        "drink:', QID1632). Every 'Click >> to ...' dropped. The description task's answers "
        "are not built or narrated."
    )
    if e.name == "exp6":
        design += (
            " Every arm's loop starts with the same three insurance adverts (the authors' "
            "filler); only the other three differ by arm. Control's three are plain product "
            "shots of the bottle with no slogan."
        )
    if choice:
        outs = (
            "OUTCOME. The last page: 'Please imagine ... Which one would you choose to drink right "
            'now?\', nominal, \'1 means "Aquaviva water"; 2 means "Coca Cola"\' (OUR words; the '
            ".qsf's options in order). Its picture of the two bottles closes the condition, "
            "after OUR 'The drinks:'. Own recipe because the pair was shown only here."
        )
    else:
        outs = (
            "OUTCOMES. Every built slider, 0-100, word-for-word with the slider's own labels "
            "(three labels at 0, 50, 100; two at the ends); the bottle picture is shown again "
            "above each slider and is the condition's last picture. Not built: willingness to "
            "pay (0 to 1.5 pounds: a scale bound that is not a whole number cannot be stated; "
            "waits on a ruling), the description task (free text), the attention checks, the "
            "closing open questions."
        )
        if e.name != "exp4":
            outs += " 'When I see this drink...' was answered to one decimal (decimals: 1)."
    return "\n\n".join(
        [
            'Claassen MA, Papies EK, "Representational shifts: increasing motivation for bottled '
            'water through simulation-enhancing advertisements", BMC Public Health 23:2209 '
            f"(2023), doi 10.1186/s12889-023-17109-1; Exp. {e.paper} (the deposit's {e.name}). "
            "OSF s4kwv (data, .qsf, analysis); the pictures fetched from the fielded Qualtrics "
            "survey.",
            "GENERATED by scripts/gen_osf_s4kwv.py; every judgement is in its docstring.",
            f"SAMPLE. {sample} participant_id is the Qualtrics ResponseId.",
            design,
            outs,
            "PERSONA. Age ('6-' left absent), gender (the .qsf's labels; 'Other/Prefer not to "
            "say', a non-answer merged with an answer, left absent), country of residence (UK nation), thirst before the "
            "adverts and usual consumption of bottled water, tap water and sugary drinks, each "
            "as the slider value then its labelled points.",
            "REFERENCE: the paper's Table 1 (means, SDs, Welch t; Exp. 1 choice counts) "
            "reproduced from the built rows (tests/test_gen_osf_s4kwv.py).",
        ]
    )


PERSONA_MAP: dict[str, str] = {
    "age": "age",
    "gender": "gender",
    "country_of_residence": "country_of_residence",
    "thirst_before_the_adverts": "thirst_before_the_adverts",
    **{key: key for key in FREQ.values()},
}


def data_file(e: Experiment) -> Path:
    return RAW / f"{STUDY_ID}_{e.name}.csv"


def recipe_path(experiment: str) -> Path:
    return RECIPES / f"{STUDY_ID}_{experiment}.yaml"


def recipe(e: Experiment, choice: bool = False) -> dict[str, Any]:
    experiment = f"{e.name}_choice" if choice else e.name
    if choice:
        outcomes: list[dict[str, Any]] = [
            {
                "var": "choice",
                "task_num": 0,
                "question": f'{CHOICE_Q} 1 means "{CHOICES[0]}"; 2 means "{CHOICES[1]}".',
                "scale": {"min": 1, "max": 2, "nominal": True},
                "response_recode": {1: 1, 2: 2},
            }
        ]
    else:
        outcomes = [outcome_entry(o, t) for t, o in enumerate(e.outcomes)]
    rejected = {
        "water_WTP_1": "willingness to pay, a slider from 0 to 1.5 pounds: not a whole-number "
        "bound, so the scale cannot be stated; waits on a ruling",
        "attention_1": "attention check",
        "frequency_28": "attention check inside the consumption-frequency grid",
    }
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": experiment,
        "title": TITLE[experiment],
        "data_file": data_file(e).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": notes(e, choice),
        "condition": {
            "source_var": "arm",
            "shared_context": e.intro,
            "factors": ["advert"],
            "considered_and_rejected": rejected,
            "arms": arms(e, choice),
        },
        "outcomes": outcomes,
        "response_recode": {1: 1, 2: 2} if choice else {i: i for i in range(101)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def dump(obj: dict[str, Any]) -> str:
    return yaml.dump(obj, Dumper=yaml.SafeDumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}

    def add(key: str, im: str, scene: str, where: str) -> None:
        f = graphic(im)
        entry = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": sha256(f),
            "source": (
                f"Qualtrics library graphic {im}, {where} (OSF https://osf.io/s4kwv/); fetched "
                "11 Dec 2026 from https://singuser402mjma4.eu.qualtrics.com/ControlPanel/"
                f"Graphic.php?IM={im}. Not in the OSF deposit."
            ),
            "licence": LICENCE,
            "text_in_image": TEXT_IN_IMAGE[scene],
            "description": DESCRIPTION[scene],
        }
        if key in out:
            assert out[key]["sha256"] == entry["sha256"]
            return
        out[key] = entry

    for e in EXPERIMENTS:
        for code, loop in e.loops.items():
            for k, (im, scene) in enumerate(loop):
                where = (
                    f"loop item {k + 1} of block {e.blocks[code]!r} (display question "
                    f"{e.ad_qid[code]}) in {e.qsf}"
                )
                if e.name == "exp6" and k < 3:
                    where = (
                        f"loop item {k + 1} of all three arm blocks (Sim_Enhanced, "
                        f"Health_Focused, Control) in {e.qsf}"
                    )
                add(image_id(e, code, k), im, scene, where)
    add(
        BOTTLE_ID,
        BOTTLE_IM,
        "bottle",
        "the bottle shown on the description page and on every rating page (Feature_listing "
        "and water blocks) of all three experiments' .qsf files",
    )
    add(
        CHOICE_ID,
        CHOICE_IM,
        "choice",
        "the picture on the choice page (QID1649, block 'water') of "
        "Sugary_drinks_Project_3_Exp4.qsf",
    )
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_pins()
    files: dict[Path, str] = {}
    for e in EXPERIMENTS:
        check_instrument(e)
        data = derive(e)
        files[data_file(e)] = data.to_csv(index=False)
        files[recipe_path(e.name)] = dump(recipe(e))
        if e.name == "exp4":
            files[recipe_path("exp4_choice")] = dump(recipe(e, choice=True))
    return files


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument(
        "--catalogue", action="store_true", help="write this study's images.json entries"
    )
    args = ap.parse_args()
    if args.catalogue:
        check_pins()
        for e in EXPERIMENTS:
            check_instrument(e)
        write_catalogue()
        print(
            f"updated {CATALOG.relative_to(REPO)} ({len(catalogue_entries())} {STUDY_ID} entries)"
        )
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
