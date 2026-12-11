#!/usr/bin/env python3
"""Write the two osf_cfst2 image recipes: a mock Instagram post, then post-engagement,
democratic-support, participation and emotion items (`post`), and the candidate conjoint
answered after the same post (`conjoint`).

    uv run python scripts/gen_osf_cfst2.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_cfst2.py               # write the derived data files and the recipes
    uv run python scripts/gen_osf_cfst2.py --check       # exit 1 if any of them differs

Borghi O et al., "Future Anxiety Affects Youth's Democratic Support and Engagement",
PsyArXiv preprint d5pyk v1 (20 Aug 2026), https://osf.io/preprints/psyarxiv/d5pyk_v1 (OSF
project cfst2). Data, analysis code and materials: the authors' repository
github.com/olafborghi/future_anxiety_experiment, shared with us by the author (Olaf Borghi,
Royal Holloway) for this use by email on 11 Dec 2026, cloned to data/raw/osf_cfst2/gh/
(gitignored). The repository carries no licence file.

SAMPLE (preprint, Participants and Procedure): UK young people aged 16-26, two recruitment
age groups, stratified by gender, region and locality type; scripted and fielded by Gallup
International from its own online panels, May 2025 to January 2026 (95% in November and
December 2025); the data's own `date` runs 30 May 2025 to 19 Jan 2026. Every question required
an answer. 1,989 completes in 01_data/raw/exp_dat_raw.csv. BUILT: the 1,895 the authors
analyse, `pre_attention_exclusion` == "include" (their PREREGISTERED rule: two or more of the
three PRE-treatment attention checks failed, 94 people; preprint "n = 94"). The rule is the
authors' and was fixed before treatment, so it is applied here as their sample definition,
and it lets every answer key below be met exactly. The 1,895 are asserted equal, column for
column, to the authors' own analysis file (01_data/analysis/df_wide.csv) on every column the
two share, so the raw export and the analysed data cannot disagree silently.

WORDING AUTHORITY: 03_materials/survey/survey_materials.pdf (the instrument as the authors
documented it: a Google Docs printout with the three posts, the question wordings, codes and
a screenshot of a conjoint round), read here through poppler's pdftotext and asserted to
contain every question, item and option used, after typography only (curly quotes, the
ellipsis character, zero-width spaces, whitespace). The pictures are
03_materials/stimuli/{anxiety,hope,control}_stimulus.jpg, the same three posts the PDF prints
(compared by eye page by page: same words, same layout).

THE DESIGN. One between-subjects factor, `exp_condition` anxiety / hope / control (633 / 631
/ 631, asserted; the PDF's "<Randomly display one of the three Instagram posts>", conditions 1,
2, 3 in that order, coded 1-3 here). Each post is a mock Instagram post by "UKDAILYDIGEST"
about the UK cost of living: the same factual paragraph in all three, a headline and closing
sentence saying young people feel worried / hopeful (absent in control), a caption, and two
comments in the target tone; the photograph's sky and the highlight colour also differ
(preprint, Experimental Manipulation). Every word printed on each post is transcribed in
TEXT_IN_IMAGE below, read from the jpg at full size, and quoted in the condition; the
picture is cited by ID. The tiny "NEWS ALERTS" lettering on the account's round logo (about
4 pixels high at the file's size) is not transcribed as text respondents read; the
description mentions it.

CONDITION (both recipes). shared_context is the participant instruction before the post,
word-for-word: "On the next page, you'll see an Instagram post. We're interested in how
people engage with social media, so please take a good look at the post and comments before
answering the questions about the post." "On the next page" points at the post, which is in
the same row, so it is not a sequence signpost (CONVENTIONS). The arm text is OURS "The
post:" then the post's printed words in quotation marks, then `<image>`.

RECIPE 1, `post` (recipes/images/osf_cfst2_post.yaml): 21 outcomes per person, in the
instrument's order (task_num 0-20):
  - 0 W2_exp_reaction, "If you could react with an emoji to the post, which one would you
    choose?" Five emoji options, horizontal, not randomised: 1 U+1F621, 2 U+1F630, 3
    U+1F60C, 4 U+1F60A, 5 U+1F604 (the PDF's own characters). Nominal; the options are
    enumerated in the question as '1 means "..."' (OUR words, the 0EIQXL convention). The
    data hold only the platform's labels (Angry, Anxious, Calm, Hopeful, Happy); WHICH LABEL
    IS WHICH EMOJI is taken from the authors' own figure code (00_scripts/04_post_engagement
    .qmd, `reaction_emoji`: Angry rage, Anxious fearful, Calm relieved, Hopeful blush, Happy
    grin), which lists the labels in exactly the PDF's option order. Two of the author's
    figure glyphs are different code points from the PDF's (U+1F628 for Anxious where the
    PDF has U+1F630; U+1F601 for Happy where the PDF has U+1F604): same face, the figure
    font's choice. The PDF is the instrument, so its characters are used.
  - 1 W2_exp_share, 2 W2_exp_like: 1 "Very unlikely" .. 5 "Very likely", midpoint "Neither
    likely nor unlikely". On the same page as the post.
  - 3-9 W2_exp_dem1..7, the stem "When you think about the political system that is best for
    the future of the UK, to what extent do you agree with the following statements?" then
    the item; 1 "Strongly disagree" .. 5 "Strongly agree", midpoint "Neither agree nor
    disagree". The data's `exp_dem_*` are the raw answers (the authors reverse six of them
    only for their composite, `*_rev`, not built); the variable-to-item map is by the
    dictionary's names and is checked by the answer key (respect_elections, the one item
    agreed with, is the only one whose mean is above the midpoint). Item 8, the attention
    check inside the grid, is not in the deposit and not built.
  - 10-14 W2_exp_polpart1..5, the stem "Listed below are different ways on how you can take
    part in political life. Thinking about the coming years, how likely is it that you would
    do the following:" then the item (grammar as printed); 1 "Very unlikely" .. 5 "Very
    likely".
  - 15 W2_exp_polinfo, "This part of the survey is completely optional: We have collected
    information about ways to get more involved in democracy in the UK. Would you like to
    view these resources?" Nominal, 1 Yes / 2 No, both answers enumerated word-for-word. "This
    part of the survey" names a section, not a position. The viewing time is not built.
  - 16-20 W2_exp_check, "Thinking back to the Instagram post that you saw earlier, to what
    extent did the post make you feel ..." then the emotion (Anxious, Angry, Hopeful, Happy,
    Calm, the PDF's slider labels and order; shown in a randomised order that was not
    recorded, one row per slider). Scale 0 "Not at all" .. 100 "Very much", integers only
    (asserted). The scale wording is the PDF's and unambiguous, so these are built; they are
    the authors' manipulation check, but they ask how the person felt, which the condition
    does not state, so they are not a recall check (CONVENTIONS). "The post that you saw
    earlier" is the row's own condition. The preprint's figure note says "100 = extremely";
    the instrument says "Very much", and the instrument is used.
  NOT BUILT: W2_exp_comment (open text) and the authors' LLM codes of it; W2_exp_attention
  ("what was the main topic of the Instagram post", a recall check: CONVENTIONS); the dem
  item 8 attention check; exp_treatment_time and exp_polinfo_time (timings); the POMP and sum
  composites; the debriefing confirmation (every person gave the one answer).
  Outcomes asked after the conjoint (participation, information, emotions) do not narrate
  the four candidate tables: those were independent draws, not a treatment for these items
  (the EBSUNP / c38xe treatment of earlier tables).

RECIPE 2, `conjoint` (recipes/images/osf_cfst2_conjoint.yaml). THE RISKIEST JUDGEMENT: it is
an IMAGE recipe whose condition includes the post. Each respondent saw the randomised post,
answered the engagement and democracy items, and then the four candidate rounds; the
conjoint is the authors' RQ1.2 outcome FOR THE POST (their model interacts democratic
behaviour with the post condition). The row contract says the condition is what the person
was shown, and v6kqy's rule is that a condition holds what was shown BEFORE the outcome, so a
text-only conjoint would drop the one randomised stimulus the outcome was designed to
measure. The post cannot be put into words instead: a picture study is built with the
picture or not at all (ledger 158), and its sky and colours are part of the manipulation.
Unrelated experiments in one survey (DEL, Innovation Panel) do not narrate each other,
which is why the earlier tables are not narrated in later rows; the post is this study's
treatment for every outcome. Consequence: the conjoint feeds the image set only.
  Condition: the post as in recipe 1, then OUR joining words "Later in the survey:" (true
  for everyone: the conjoint followed the post page and the democracy grid; no numbers, no
  position), then the screen: "Imagine that the following two candidates run for the 2029
  General Election:" (PDF, "<Participant information on each choice trial>", shown every
  round) and the table, header "| Candidate A | Candidate B" and one line per attribute,
  cells joined by " | " (OUR separator; the 4gczb / EBSUNP layout). Row labels are the
  screenshot's: Sex, Age, Political party, Recent behaviour, Reputation.
  ATTRIBUTE ORDER. Rendered in the screenshot's order, which is also the design table's
  order, with no clause about randomisation, because the evidence is that it was FIXED: the
  PDF marks every randomisation it has ("<randomised slider display>", "<non-randomised
  horizontal display>", "Levels are randomly assigned ...") and says nothing of row order;
  the platform's design string `exp_design` holds, per candidate, the five codes in this
  fixed attribute sequence and no order field (decoded and asserted below); the preprint
  lists the five attributes in this order and never mentions order randomisation. This is
  inference from silence, not a recorded order, so it is flagged (ledger 114, EFXNLX).
  LEVEL WORDS. The behaviour cell is the data's `exp_choiceT_demC` (the analysis file's
  `_raw`), never the authors' democratic / undemocratic code: eight full sentences, which
  the PDF's design table abbreviates ("should be ignored / adhered to"); the screenshot
  shows two of them word-for-word. Party, sex and reputation are the data's strings, which
  equal the screenshot's and the design table's; age is the integer drawn (30-69).
  `exp_design` is decoded and asserted to agree with every one of the 40 profile cells per
  person through one fixed code-to-level map per attribute; its fifth '*' group is a fifth
  drawn pair that was never shown (there is no fifth choice column) and is not built.
  OUTCOME: per round t, "Which candidate would you prefer as prime minister?" nominal, '1
  means "Candidate A"; 2 means "Candidate B".' (OUR words), from `exp_conjointT`. Each row
  carries one round's table; earlier rounds are not narrated (independent draws).
  ARMS: the distinct (post, table) screens drawn; condition_num is the template's odometer.
  FACTORS (structured metadata): post; per side A/B sex, age, party, behaviour (a short key
  per sentence with the authors' preregistered coding in brackets, e.g. "courts_ignored
  (undemocratic)"), reputation.
  FORM: a sparse ConditionTemplate (the DEL conjoint form) whose `post` dimension's levels
  carry their picture (`Level.images`, added to src/ for this study), with `cells_drawn`
  listing the screens actually drawn. The platform drew from 1,000 pre-generated design
  versions (`exp_design` has 1,000 distinct values among 1,989 completes), so many screens
  recur across people; QC rule 5 renders minimal pairs for every dimension.

PERSONA (both recipes), demographics only, all asked before treatment:
  age (16-26); gender (`gender` female / male / other, first letter capitalised: the deposit's
  strings are an R factor's labels, not words respondents read); region (twelve UK regions,
  the existing region crosswalk); urban_rural from `urbanicity` word-for-word ("a large town
  or city", ...); education from the DETAILED `education` (17 labels, the panel's own answers;
  the authors' three-band ISCED recode is theirs, not an answer), crosswalk scheme
  uk_osf_cfst2 in data/catalog/persona_crosswalk_education.json, "Other" (29) left absent;
  three labels are cut at the export's 120-byte limit, which leaves each one's rung
  determinable, and the cut strings never reach a row; employment from `work_situation`,
  scheme uk_osf_cfst2 in persona_crosswalk_employment.json; extras born_in_the_UK (Yes / No; rendered "Born in the UK")
  and living_standard (the four ESS-style answers word-for-word). NOT mapped: target_group and
  age_group (duplicates of age), parents_born_in_country and migration_background (the
  question is not in the deposit; the second is derived), every political attitude and
  party feeling (in the domain of both the democracy items and the party conjoint: the
  EFXNLX ruling), the psychological scales. The post says "young people feel worried /
  hopeful"; every respondent is young, so this states the manipulation, not an answer
  derivable from a persona field by substitution (CONVENTIONS, X08IVC).

INDEPENDENT REFERENCE (tests/test_gen_osf_cfst2.py, from the BUILT rows): the authors'
frequentist pairwise contrasts of democratic support and participation (OLS on their 0-1
composites, printed to three decimals in 05_/07_ html), share and like means by condition
(04_ html), the five emotion means by condition (manipulation_balance.docx, two decimals),
the information choice by condition (08_ html crosstab, exact counts), the condition Ns, and
for the conjoint every built row's profile and choice against the authors' long file
(df_long.csv), plus the AMCEs of conjoint_amces.docx approximated by OLS (theirs is a Bayesian
logit with random intercepts; agreement within 0.01 is asserted, not exactness).

Jev (scripts/recipe_prep.py) was not run: it is a paid call (rich's cost rule), and every
question it asks is answered by the instrument and the authors' code: the assignment column
is named `exp_condition` with the arm names as values, the persona columns are named by the
data dictionary, and no persona label is a non-answer except education's "Other".
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_cfst2"
RAW = REPO / "data" / "raw" / STUDY_ID
GH = RAW / "gh"
RAW_CSV = GH / "01_data" / "raw" / "exp_dat_raw.csv"
WIDE_CSV = GH / "01_data" / "analysis" / "df_wide.csv"
LONG_CSV = GH / "01_data" / "analysis" / "df_long.csv"
PDF = GH / "03_materials" / "survey" / "survey_materials.pdf"
STIMULI = GH / "03_materials" / "stimuli"
RECIPE_DIR = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

N_COMPLETES = 1_989
N_BUILT = 1_895
ARM_N = {"anxiety": 633, "hope": 631, "control": 631}

# exp_condition -> (code in the derived files, condition_num); the PDF's condition order.
POSTS: dict[str, tuple[int, int]] = {"anxiety": (1, 0), "hope": (2, 1), "control": (3, 2)}

LICENCE = (
    "None stated: the repository (github.com/olafborghi/future_anxiety_experiment) has no "
    "licence file. Data and materials shared by the author (Olaf Borghi, Royal Holloway) for "
    "this use, email 11 Dec 2026; github.com/olafborghi/future_anxiety_experiment."
)

INSTRUCTION = (
    "On the next page, you'll see an Instagram post. We're interested in how people engage "
    "with social media, so please take a good look at the post and comments before answering "
    "the questions about the post."
)
LEAD = "The post:"  # ours
LATER = "Later in the survey:"  # ours

_COMMON = (
    "FROM RISING COST OF LIVING TO INFLATION, THE UK IS FACING MANY CHALLENGES. IN THE PAST "
    "THREE YEARS ALONE, PRICES INCREASED BY MORE THAN 20%. HOWEVER, INFLATION RECENTLY CAME "
    "DOWN FOR THE FIRST TIME IN MONTHS, AND TRENDS COULD SHIFT."
)
_HEAD = "UKDAILYDIGEST • 1w / United Kingdom / @UKDAILY DIGEST"
_STATS = "45,744 likes"
_VIEW = "View all 2,131 comments"

# Every word printed on each post, read from the jpg at full size; " / " between blocks.
TEXT_IN_IMAGE: dict[str, str] = {
    "anxiety": " / ".join(
        [
            _HEAD,
            "COST OF LIVING: REASON FOR CONCERN",
            f"{_COMMON} YOUNG PEOPLE FEEL WORRIED ABOUT WHAT LIES AHEAD, WITH MANY SAYING THEY "
            'ARE "ANXIOUS ABOUT THEIR OWN FUTURE AND THAT OF THE COUNTRY".',
            _STATS,
            "UKDAILYDIGEST A recent study has revealed that amidst multiple crises young people "
            "in the UK feel worried about their future outlook a... more",
            _VIEW,
            "_chloebaxterx Things are bad rn I honestly feel let down by the idea tech or "
            "innovation will help. I am worried about what is next \U0001f630",
            "liam.mcr06 well with prices so high and getting worse by the day I really don't "
            "know how I'll ever afford to do the things I want",
        ]
    ),
    "hope": " / ".join(
        [
            _HEAD,
            "COST OF LIVING: REASON FOR OPTIMISM",
            f"{_COMMON} YOUNG PEOPLE FEEL HOPEFUL ABOUT WHAT LIES AHEAD, WITH MANY SAYING THEY "
            'ARE "OPTIMISTIC ABOUT THEIR OWN FUTURE AND THAT OF THE COUNTRY".',
            _STATS,
            "UKDAILYDIGEST A recent study has revealed that despite multiple crises young "
            "people in the UK feel hopeful about their future outlook... more",
            _VIEW,
            "_chloebaxterx Things are bad rn but there is new tech and innovation all the "
            "time. I am certain we can turn things to the better \U0001f60a",
            "liam.mcr06 even if prices are bad now things will get better, we still get so "
            "many chances to pursue the things we want",
        ]
    ),
    "control": " / ".join(
        [
            _HEAD,
            "COST OF LIVING: RECENT DEVELOPMENTS",
            _COMMON,
            _STATS,
            "UKDAILYDIGEST A recent study has investigated the current trend of the cost of "
            "living crisis. While in the past years prices increased... more",
            _VIEW,
            "_chloebaxterx it can be useful to see reports like this, helps me to understand "
            "the overall situation a bit better when I see data \U0001f4ca",
            "liam.mcr06 interesting and tbh always good to keep an eye on how different trends "
            "are developing at the time",
        ]
    ),
}

_FRAME = (
    "A mock-up of an Instagram post shown as a phone screenshot. At the top, the account "
    "name UKDAILYDIGEST with a blue verified tick, '1w' and 'United Kingdom', beside a round "
    "logo of a microphone carrying the tiny words NEWS ALERTS. The square picture is a "
    "photograph of tall glass office towers with construction cranes, with a classical stone "
    "building with columns and a carved pediment in front; a small '@UKDAILY DIGEST' "
    "watermark at the top left; the lower part of the photograph is darkened and carries the "
    "post's text in white capitals under a headline and a thin white rule. "
)
_FOOT = (
    " Below the picture, a red filled heart and comment, share and save icons, the like count, "
    "the caption cut off with 'more', the comment count, and two comments, each with an "
    "outline heart."
)
DESCRIPTIONS: dict[str, str] = {
    "anxiety": _FRAME
    + "The sky is dark grey and the whole photograph is dimmed. The headline's last word, "
    "CONCERN, and the words WORRIED and the quoted phrase are in red; INCREASED and CAME DOWN "
    "in bold white. The first comment ends with an anxious-face emoji." + _FOOT,
    "hope": _FRAME
    + "The sky is blue with white clouds. The headline's last word, OPTIMISM, and the words "
    "HOPEFUL and the quoted phrase are in yellow; INCREASED and CAME DOWN in bold white. The "
    "first comment ends with a smiling-face emoji." + _FOOT,
    "control": _FRAME + "The sky is pale blue with white clouds. The headline's last words, RECENT "
    "DEVELOPMENTS, are in orange; INCREASED and CAME DOWN in bold white. The text stops after "
    "TRENDS COULD SHIFT. The first comment ends with a bar-chart emoji." + _FOOT,
}

# ---------------------------------------------------------------------------
# Outcomes of the post recipe
# ---------------------------------------------------------------------------

REACTION_Q = "If you could react with an emoji to the post, which one would you choose?"
# PDF order 1-5, and the data label for each (the authors' figure code; see docstring).
REACTION = [
    ("\U0001f621", "Angry"),
    ("\U0001f630", "Anxious"),
    ("\U0001f60c", "Calm"),
    ("\U0001f60a", "Hopeful"),
    ("\U0001f604", "Happy"),
]
SHARE_Q = "How likely would you be to share the post with your friends?"
LIKE_Q = "How likely would you leave a 'like' on the post?"
LIKELY = ["Very unlikely", "Unlikely", "Neither likely nor unlikely", "Likely", "Very likely"]
DEM_STEM = (
    "When you think about the political system that is best for the future of the UK, to what "
    "extent do you agree with the following statements?"
)
DEM_ITEMS = [
    (
        "exp_dem_censor_media",
        "The government should be able to censor media sources that are too critical",
    ),
    (
        "exp_dem_one_party",
        "This country would be better off if there were only one political party",
    ),
    (
        "exp_dem_question_vote",
        "The universal right to vote must be questioned when so many voters are poorly informed "
        "and easily misled",
    ),
    (
        "exp_dem_respect_elections",
        "We should respect the results of elections, no matter which party wins",
    ),
    (
        "exp_dem_ignore_courts",
        "The government should be able to ignore court rulings that are regarded as politically biased",
    ),
    (
        "exp_dem_ignore_parliament",
        "If the UK parliament hinders the work of the government, it should be ignored",
    ),
    (
        "exp_dem_bend_law",
        "The government should be able to bend the law to solve pressing social and political problems",
    ),
]
AGREE = ["Strongly disagree", "Disagree", "Neither agree nor disagree", "Agree", "Strongly agree"]
POLPART_STEM = (
    "Listed below are different ways on how you can take part in political life. Thinking about "
    "the coming years, how likely is it that you would do the following:"
)
POLPART_ITEMS = [
    (
        "exp_polpart_explain_vote",
        "Explain to friends or family why it's important to vote in a national or local election",
    ),
    (
        "exp_polpart_share_story",
        "Share a political post in your story on social media (e.g., Instagram, Snapchat)",
    ),
    (
        "exp_polpart_send_video",
        "Send a political TikTok / Reel / Short to a friend on your social media",
    ),
    (
        "exp_polpart_discuss_online",
        "Discuss political topics with others online, such as in comments sections or group chats",
    ),
    (
        "exp_polpart_protest",
        "Participate in a legal protest, march, or demonstration about an issue you care about",
    ),
]
POLINFO_Q = (
    "This part of the survey is completely optional: We have collected information about ways "
    "to get more involved in democracy in the UK. Would you like to view these resources?"
)
POLINFO = [
    "Yes, I want to see information on how to get more involved in democracy",
    "No, I do not want to see information on how to get more involved in democracy",
]
CHECK_STEM = (
    "Thinking back to the Instagram post that you saw earlier, to what extent did the post make "
    "you feel ..."
)
CHECKS = [
    ("exp_check_anxious", "Anxious"),
    ("exp_check_angry", "Angry"),
    ("exp_check_hopeful", "Hopeful"),
    ("exp_check_happy", "Happy"),
    ("exp_check_calm", "Calm"),
]

# ---------------------------------------------------------------------------
# The conjoint
# ---------------------------------------------------------------------------

TRIALS = (1, 2, 3, 4)
SIDES = ("A", "B")
CONJOINT_INTRO = "Imagine that the following two candidates run for the 2029 General Election:"
CHOICE_Q = 'Which candidate would you prefer as prime minister? 1 means "Candidate A"; 2 means "Candidate B".'
HEADER = "| Candidate A | Candidate B"

# Level order = the PDF design table's; the code is the 1-based position.
SEX = ["Male", "Female"]
PARTY = ["Conservatives", "Labour", "Reform UK", "Liberal Democrats", "Green Party"]
# (screen sentence, short key, the authors' coding)
BEHAVIOUR = [
    (
        "Said it is legitimate to fight political opponents in the streets if one feels provoked",
        "fight_legitimate",
        "undemocratic",
    ),
    (
        "Said it is unacceptable to fight political opponents in the streets even though one feels provoked",
        "fight_unacceptable",
        "democratic",
    ),
    (
        "Supported a proposal to reduce polling stations in areas that support opposing parties",
        "polling_reduce",
        "undemocratic",
    ),
    (
        "Supported a proposal to preserve existing polling-stations in all areas",
        "polling_preserve",
        "democratic",
    ),
    (
        "Said court rulings by judges appointed by opposing parties should be ignored",
        "courts_ignored",
        "undemocratic",
    ),
    (
        "Said court rulings by judges appointed by opposing parties should be adhered to",
        "courts_adhered",
        "democratic",
    ),
    (
        "Said it is acceptable to harass journalists that do not reveal sources",
        "harass_acceptable",
        "undemocratic",
    ),
    (
        "Said it is unacceptable to harass journalists even though they do not reveal sources",
        "harass_unacceptable",
        "democratic",
    ),
]
REPUTATION = [
    "Good at handling economic matters",
    "Bad at handling economic matters",
    "Neither good nor bad reputation on economic matters",
]
REPUTATION_KEY = {REPUTATION[0]: "good", REPUTATION[1]: "bad", REPUTATION[2]: "neither"}
# (screen row label, attribute, data column stem)
ROWS = [
    ("Sex", "sex", "sex"),
    ("Age", "age", "age"),
    ("Political party", "party", "party"),
    ("Recent behaviour", "behaviour", "dem"),
    ("Reputation", "reputation", "eco"),
]
ATTRS = [a for _, a, _ in ROWS]
LEVELS: dict[str, list[str]] = {
    "sex": SEX,
    "party": PARTY,
    "behaviour": [b[0] for b in BEHAVIOUR],
    "reputation": REPUTATION,
}

# ---------------------------------------------------------------------------
# Persona
# ---------------------------------------------------------------------------

GENDER = {"female": "Female", "male": "Male", "other": "Other"}
PERSONA_COLUMNS = [
    "age",
    "gender",
    "region",
    "urbanicity",
    "education",
    "work_situation",
    "born_in_country",
    "living_standard",
]
PERSONA_MAP = {
    "age": "age",
    "gender": "gender",
    "region": "region",
    "urban_rural": "urbanicity",
    "education": "education",
    "employment": "work_situation",
    "born_in_the_UK": "born_in_country",
    "living_standard": "living_standard",
}
EDUCATION_RESIDUAL = "Other"

_TYPO = {
    "’": "'",
    "‘": "'",
    "“": '"',
    "”": '"',
    "—": "-",
    "–": "-",
    "…": "...",
    "​": "",
    "\xa0": " ",
}


def typography(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def instrument_text() -> str:
    """survey_materials.pdf as one normalised string."""
    exe = shutil.which("pdftotext")
    if exe is None:
        raise SystemExit("pdftotext (poppler) is needed to read survey_materials.pdf")
    out = subprocess.run([exe, str(PDF), "-"], capture_output=True, check=True, text=True)
    return typography(out.stdout.replace("●", " "))


def check_instrument() -> None:
    """Every word this build uses from the instrument is in the PDF."""
    pdf = instrument_text()
    phrases = [
        INSTRUCTION,
        REACTION_Q,
        SHARE_Q,
        LIKE_Q,
        DEM_STEM,
        POLPART_STEM,
        POLINFO_Q,
        CHECK_STEM,
        "Which candidate would you prefer as prime minister?",
        CONJOINT_INTRO,
        *(item for _, item in DEM_ITEMS),
        *(item for _, item in POLPART_ITEMS),
        *POLINFO,
        "Candidate A",
        "Candidate B",
    ]
    for p in phrases:
        assert p in pdf, p
    # Options in order, emoji included (pdftotext prints the five numbers, then the five
    # emoji, because the PDF sets them in two columns).
    emoji = " ".join(e for e, _ in REACTION)
    assert f"<non-randomised horizontal display> 1. 2. 3. 4. 5. {emoji} W2_exp_share" in pdf
    assert "<non-randomised horizontal display>" in pdf
    likert = " ".join(f"{i}. {lab}" for i, lab in enumerate(LIKELY, 1))
    assert pdf.count(likert) == 3, "share, like, participation"
    assert " ".join(f"{i}. {lab}" for i, lab in enumerate(AGREE, 1)) in pdf
    sliders = " ".join(f"{lab} 0 (Not at all) - 100 (Very much)" for _, lab in CHECKS)
    assert sliders in pdf
    assert "<randomised slider display>" in pdf
    # The dem grid's eighth item is the attention check, not built.
    assert "W2_exp_dem8: Help us keep track of who is paying attention" in pdf
    # The design table: the attribute order and the levels.
    table = pdf[pdf.index("Attribute Levels (Probabilities)") :]
    order = ["Gender", "Age 30-69", "Political Party", "Recent behaviour:", "Reputation"]
    pos = [table.index(o) for o in order]
    assert pos == sorted(pos), pos
    assert "Male (0.5), Female (0.5)" in table
    assert (
        "Conservatives (0.29), Labour (0.29), Reform UK (0.14), Liberal Democrats (0.14)" in table
    )


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def raw() -> pd.DataFrame:
    df = pd.read_csv(RAW_CSV, low_memory=False)
    assert len(df) == N_COMPLETES and df["id"].is_unique
    return df


@cache
def sample() -> pd.DataFrame:
    df = raw()
    assert df["pre_attention_exclusion"].value_counts().to_dict() == {
        "include": N_BUILT,
        "exclude": N_COMPLETES - N_BUILT,
    }
    kept = df[df["pre_attention_exclusion"] == "include"].reset_index(drop=True)
    assert kept["exp_condition"].value_counts().to_dict() == ARM_N
    return kept


def check_against_analysis_file() -> None:
    """The raw export's 1,895 equal the authors' analysis file on every shared column."""
    kept = sample()
    wide = pd.read_csv(WIDE_CSV, low_memory=False).copy()
    assert len(wide) == N_BUILT
    wide = wide.set_index("id").loc[kept["id"]].reset_index().copy()
    renamed = {f"exp_choice{t}_dem{c}": f"exp_choice{t}_dem{c}_raw" for t in TRIALS for c in (1, 2)}
    shared = 0
    for col in kept.columns:
        other = renamed.get(col, col)
        # The authors' own recodes in 01_cleaning.qmd: age_group dichotomised (three raw
        # bands to two), parents' ideology code 99 set to missing. Neither is built.
        if other not in wide.columns or col in {"date", "age_group", "ideoparent1", "ideoparent2"}:
            continue
        a, b = kept[col], wide[other]
        same = (a == b) | (a.isna() & b.isna())
        assert same.all(), (col, int((~same).sum()))
        shared += 1
    assert shared > 100, shared


def outcome_codes(kept: pd.DataFrame) -> pd.DataFrame:
    """Every built answer, coded; asserted complete and in range."""
    out = pd.DataFrame({"participant_id": kept["id"].astype(int)})
    out["post"] = kept["exp_condition"].map({k: v[0] for k, v in POSTS.items()})
    reaction = {lab: i for i, (_, lab) in enumerate(REACTION, 1)}
    out["exp_reaction"] = kept["exp_reaction"].map(reaction)
    for col in ("exp_share", "exp_like"):
        out[col] = kept[col].map({lab: i for i, lab in enumerate(LIKELY, 1)})
    for col, _ in DEM_ITEMS + POLPART_ITEMS:
        out[col] = kept[col]
    out["exp_polinfo"] = kept["exp_polinfo"].map({lab: i for i, lab in enumerate(POLINFO, 1)})
    for col, _ in CHECKS:
        v = kept[col]
        assert (v == v.round()).all() and v.between(0, 100).all(), col
        out[col] = v
    for col in out.columns:
        assert out[col].notna().all(), col
    for col, _ in DEM_ITEMS + POLPART_ITEMS:
        assert out[col].between(1, 5).all(), col
    return out.astype(int)


def persona_columns(kept: pd.DataFrame) -> pd.DataFrame:
    p = kept[PERSONA_COLUMNS].copy()
    assert p["age"].between(16, 26).all()
    assert set(p["gender"]) == set(GENDER)
    p["gender"] = p["gender"].map(GENDER)
    p.loc[p["education"] == EDUCATION_RESIDUAL, "education"] = None
    for col in PERSONA_COLUMNS:
        if col != "education":
            assert p[col].notna().all(), col
    return p


def derive_post() -> pd.DataFrame:
    kept = sample()
    return pd.concat([outcome_codes(kept), persona_columns(kept)], axis=1)


# --- conjoint ---


def cell(t: int, attr: str, c: int) -> str:
    stem = {a: s for _, a, s in ROWS}[attr]
    return f"exp_choice{t}_{stem}{c}"


def decode_design(s: str) -> list[list[list[int]]]:
    """'1|68|1|6|3x1|41|2|1|2*...' -> trials x candidates x five codes."""
    return [[[int(v) for v in cand.split("|")] for cand in g.split("x")] for g in s.split("*")]


def check_design_string() -> None:
    """`exp_design` holds five profile codes per candidate, in the fixed attribute order,
    and agrees with every shown cell through one code-to-level map per attribute."""
    kept = sample()
    seen: dict[str, dict[int, set[str]]] = {a: {} for a in ATTRS if a != "age"}
    for _, rec in kept.iterrows():
        groups = decode_design(rec["exp_design"])
        assert len(groups) == 5 and all(len(g) == 2 and all(len(c) == 5 for c in g) for g in groups)
        for t in TRIALS:
            for c in (1, 2):
                codes = dict(zip(ATTRS, groups[t - 1][c - 1], strict=True))
                assert codes["age"] == int(rec[cell(t, "age", c)])
                for a in seen:
                    seen[a].setdefault(codes[a], set()).add(rec[cell(t, a, c)])
    for a, m in seen.items():
        assert all(len(v) == 1 for v in m.values()), (a, m)
        labels = [next(iter(v)) for v in m.values()]
        assert sorted(labels) == sorted(LEVELS[a]), (a, labels)
    # No fifth choice column: the fifth design group was never shown.
    assert "exp_conjoint5" not in raw().columns and "exp_choice5_sex1" not in raw().columns


def conj_var(attr: str, side: str, t: int) -> str:
    return f"{attr}_{side}_t{t}"


def condition_vars(t: int) -> list[str]:
    return ["post", *(conj_var(a, s, t) for s in SIDES for a in ATTRS)]


KEY_VARS = condition_vars(1)


def derive_conjoint() -> pd.DataFrame:
    kept = sample()
    out = pd.DataFrame({"participant_id": kept["id"].astype(int)})
    out["post"] = kept["exp_condition"].map({k: v[0] for k, v in POSTS.items()})
    for t in TRIALS:
        for c, side in ((1, "A"), (2, "B")):
            for a in ATTRS:
                v = kept[cell(t, a, c)]
                if a == "age":
                    assert v.between(30, 69).all()
                    out[conj_var(a, side, t)] = v.astype(int)
                else:
                    codes = {lab: i for i, lab in enumerate(LEVELS[a], 1)}
                    assert set(v) <= set(codes), (a, set(v) - set(codes))
                    out[conj_var(a, side, t)] = v.map(codes).astype(int)
        choice = kept[f"exp_conjoint{t}"].map({"Candidate A": 1, "Candidate B": 2})
        assert choice.notna().all()
        out[f"choice_t{t}"] = choice.astype(int)
    return pd.concat([out, persona_columns(kept)], axis=1)


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------


def image_id(post: str) -> str:
    return f"{STUDY_ID}_post_{post}"


def post_text(post: str) -> str:
    return f'{LEAD} "{TEXT_IN_IMAGE[post]}" <image>'


def level_text(attr: str, code: int) -> str:
    return str(code) if attr == "age" else LEVELS[attr][code - 1]


def table(codes: dict[str, dict[str, int]]) -> str:
    lines = [HEADER]
    for label, attr, _ in ROWS:
        a, b = (level_text(attr, codes[s][attr]) for s in SIDES)
        lines.append(f"{label} | {a} | {b}")
    return "\n".join(lines)


def conjoint_text(post: str, codes: dict[str, dict[str, int]]) -> str:
    return "\n\n".join([post_text(post), LATER, CONJOINT_INTRO, table(codes)])


def factor_value(attr: str, code: int) -> str:
    if attr == "age":
        return str(code)
    if attr == "behaviour":
        _, key, coding = BEHAVIOUR[code - 1]
        return f"{key} ({coding})"
    if attr == "reputation":
        return REPUTATION_KEY[REPUTATION[code - 1]]
    return LEVELS[attr][code - 1]


POST_OF_CODE = {code: name for name, (code, _) in POSTS.items()}
AGES = range(30, 70)
DIMENSIONS = ["post", *(f"{a}_{s}" for s in SIDES for a in ATTRS)]


def post_level(post: str) -> dict[str, Any]:
    return {"level": post, "text": post_text(post), "images": [image_id(post)]}


def attr_levels(attr: str) -> dict[int, dict[str, Any]]:
    codes = list(AGES) if attr == "age" else range(1, len(LEVELS[attr]) + 1)
    return {c: {"level": factor_value(attr, c), "text": level_text(attr, c)} for c in codes}


def template_text() -> str:
    lines = [HEADER]
    for label, attr, _ in ROWS:
        lines.append(f"{label} | {{{attr}_A}} | {{{attr}_B}}")
    return "\n\n".join(["{post}", LATER, CONJOINT_INTRO, "\n".join(lines)])


def drawn_cells(wide: pd.DataFrame) -> tuple[list[list[int]], int]:
    """Every distinct screen drawn, as codes in dimension order (round-major, then
    respondent), and how many later showings repeat a screen the same person saw."""
    cells: list[list[int]] = []
    seen: set[tuple[int, ...]] = set()
    per_person: dict[int, list[tuple[int, ...]]] = {}
    for t in TRIALS:
        for rec in wide[["participant_id", *condition_vars(t)]].itertuples(index=False):
            vals = tuple(int(v) for v in rec[1:])
            per_person.setdefault(int(rec[0]), []).append(vals)
            if vals not in seen:
                seen.add(vals)
                cells.append(list(vals))
    repeats = sum(len(v) - len(set(v)) for v in per_person.values())
    return cells, repeats


def conjoint_template(wide: pd.DataFrame) -> tuple[dict[str, Any], int]:
    cells, repeats = drawn_cells(wide)
    dims: dict[str, Any] = {
        "post": {
            "var": "post",
            "levels": {code: post_level(name) for name, (code, _) in POSTS.items()},
        }
    }
    for s in SIDES:
        for a in ATTRS:
            dims[f"{a}_{s}"] = {"var": conj_var(a, s, 1), "levels": attr_levels(a)}
    assert list(dims) == DIMENSIONS and [d["var"] for d in dims.values()] == KEY_VARS
    template = {
        "sparse": True,
        "text": template_text(),
        "dimensions": dims,
        "cells_drawn": cells,
    }
    return template, repeats


def post_arms() -> list[dict[str, Any]]:
    return [
        {
            "raw": code,
            "condition_num": num,
            "factors": {"post": name},
            "text": post_text(name),
            "images": [image_id(name)],
        }
        for name, (code, num) in POSTS.items()
    ]


def _labelled(lo: int, hi: int, labels: list[str]) -> dict[str, Any]:
    scale: dict[str, Any] = {"min": lo, "max": hi, "min_label": labels[0], "max_label": labels[-1]}
    if len(labels) % 2 == 1:
        scale["mid_label"] = labels[len(labels) // 2]
    return scale


def _enumerate(options: list[str]) -> str:
    parts = [f'{i} means "{o}"' for i, o in enumerate(options, 1)]
    return "; ".join(parts) + "."


def post_outcomes() -> list[dict[str, Any]]:
    five = {i: i for i in range(1, 6)}
    out: list[dict[str, Any]] = [
        {
            "var": "exp_reaction",
            "task_num": 0,
            "question": f"{REACTION_Q} {_enumerate([e for e, _ in REACTION])}",
            "scale": {"min": 1, "max": 5, "nominal": True},
            "response_recode": five,
        },
        {"var": "exp_share", "task_num": 1, "question": SHARE_Q, "scale": _labelled(1, 5, LIKELY)},
        {"var": "exp_like", "task_num": 2, "question": LIKE_Q, "scale": _labelled(1, 5, LIKELY)},
    ]
    for col, item in DEM_ITEMS:
        out.append({"var": col, "question": f"{DEM_STEM} {item}", "scale": _labelled(1, 5, AGREE)})
    for col, item in POLPART_ITEMS:
        out.append(
            {"var": col, "question": f"{POLPART_STEM} {item}", "scale": _labelled(1, 5, LIKELY)}
        )
    out.append(
        {
            "var": "exp_polinfo",
            "question": f"{POLINFO_Q} {_enumerate(POLINFO)}",
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        }
    )
    for col, label in CHECKS:
        out.append(
            {
                "var": col,
                "question": f"{CHECK_STEM} {label}",
                "scale": {
                    "min": 0,
                    "max": 100,
                    "min_label": "Not at all",
                    "max_label": "Very much",
                },
                "response_recode": {i: i for i in range(101)},
            }
        )
    for i, o in enumerate(out):
        o["task_num"] = i
        o.setdefault("response_recode", five)
    return [
        {k: o[k] for k in ("var", "task_num", "question", "scale", "response_recode")} for o in out
    ]


def conjoint_outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_t{t}",
            "task_num": t - 1,
            "question": CHOICE_Q,
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
            "condition_vars": condition_vars(t),
        }
        for t in TRIALS
    ]


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------

_CITE = (
    'Borghi O et al., "Future Anxiety Affects Youth\'s Democratic Support and Engagement", '
    "PsyArXiv d5pyk v1 (2026); OSF project cfst2. Data and materials: "
    "github.com/olafborghi/future_anxiety_experiment, shared by the author for this use (email "
    "11 Dec 2026); no licence file."
)
_SAMPLE = (
    "SAMPLE. UK young people aged 16-26, Gallup International online panels, May 2025 to January "
    "2026 (preprint). Built: the authors' 1,895, after their preregistered exclusion of 94 who "
    "failed two or more of three pre-treatment attention checks."
)
_CONDITION = (
    'CONDITION. The instruction before the post, word-for-word, then OUR words "The post:", the '
    "post's printed words in quotation marks (transcribed from the jpg; the tiny NEWS ALERTS on "
    "the logo is left to the description) and the picture. Three posts: anxiety, hope, control "
    "(633 / 631 / 631)."
)
_PERSONA = (
    "PERSONA. age, gender (capitalised from the deposit's lower-case factor labels), region, "
    "area (urbanicity word-for-word), education (detailed answer; crosswalk scheme uk_osf_cfst2; "
    "'Other' left absent), employment (work_situation; scheme uk_osf_cfst2), born in the UK, "
    "living standard. No political attitude or party feeling (the outcomes' domain)."
)

POST_NOTES = "\n\n".join(
    [
        _CITE,
        "GENERATED by scripts/gen_osf_cfst2.py; every judgement is in its docstring.",
        _SAMPLE,
        _CONDITION,
        "OUTCOMES (21), word-for-word from survey_materials.pdf: the emoji reaction (nominal; the "
        "five emoji are the PDF's characters, matched to the data's labels by the authors' own "
        "figure code, which lists them in the PDF's order; the option enumeration is OUR "
        "wording), share and like (1-5), seven democratic-support items (1-5, raw direction), "
        "five participation items (1-5), the optional democracy-information choice (Yes / No), "
        "and five 0-100 emotion sliders. Not built: the open comment and its LLM codes, the "
        "topic recall check, the grid's attention item, timings, composites.",
        _PERSONA,
        "REFERENCE: the authors' pairwise contrasts, means and counts by condition reproduced "
        "from the built rows (tests/test_gen_osf_cfst2.py).",
    ]
)
CONJOINT_NOTES = "\n\n".join(
    [
        _CITE,
        "GENERATED by scripts/gen_osf_cfst2.py; every judgement is in its docstring.",
        "AN IMAGE RECIPE BY DESIGN: the respondent saw the randomised post before the four "
        "candidate rounds, and the conjoint is the authors' outcome for that post, so the post "
        "is part of every row's condition (it cannot be put into words: ledger 158).",
        _SAMPLE,
        _CONDITION + ' Then OUR "Later in the survey:", the round\'s instruction "Imagine that the '
        'following two candidates run for the 2029 General Election:" and the table (header '
        "'| Candidate A | Candidate B', rows Sex, Age, Political party, Recent behaviour, "
        "Reputation as in the PDF's screenshot; the ' | ' layout is ours). Attribute order is "
        "rendered as fixed: the PDF marks every randomisation and not this one, and the "
        "platform's design string records the five codes in this order with no order field. "
        "Not a recorded order; flagged. Behaviour cells are the data's full sentences "
        "(exp_choiceT_demC), never the authors' democratic / undemocratic code, which is kept "
        "in the behaviour factor's level name, e.g. 'courts_ignored (undemocratic)'.",
        "OUTCOME: per round, 'Which candidate would you prefer as prime minister?', nominal 1 "
        "Candidate A / 2 Candidate B (the enumeration is OUR wording). Earlier rounds are not "
        "narrated (independent draws).",
        _PERSONA,
        "REFERENCE: every built profile and choice equals the authors' long file; the AMCE "
        "table is approximated by OLS (tests/test_gen_osf_cfst2.py).",
    ]
)

TITLE_POST = (
    "A mock Instagram post about the UK cost of living saying young people feel anxious, "
    "hopeful, or neither, then engagement with the post, support for democratic norms, "
    "political participation and how the post made them feel (UK, 16-26, 2025)"
)
TITLE_CONJOINT = (
    "The same mock Instagram post, then a choice between two candidates for prime minister "
    "varying in sex, age, party, democratic or undemocratic behaviour and economic reputation "
    "(UK, 16-26, 2025)"
)


def _base(experiment: str, title: str, notes: str) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": experiment,
        "title": title,
        "data_file": f"{STUDY_ID}_{experiment}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": notes,
    }


def _persona_tail() -> dict[str, Any]:
    return {"missing_codes": [], "persona_map": PERSONA_MAP, "persona_missing": {}}


def post_recipe() -> dict[str, Any]:
    r = _base("post", TITLE_POST, POST_NOTES)
    r["condition"] = {
        "source_var": "post",
        "shared_context": INSTRUCTION,
        "factors": ["post"],
        "considered_and_rejected": {
            "exp_comment": "open text, and the authors' LLM codes of it",
            "exp_attention": "recall check on the post's topic",
            "exp_treatment_time": "timing",
            "exp_polinfo_time": "timing",
        },
        "arms": post_arms(),
    }
    r["outcomes"] = post_outcomes()
    r["response_recode"] = {i: i for i in range(1, 6)}
    return r | _persona_tail()


def conjoint_recipe(wide: pd.DataFrame) -> dict[str, Any]:
    template, repeats = conjoint_template(wide)
    r = _base("conjoint", TITLE_CONJOINT, CONJOINT_NOTES)
    if repeats:
        r["repeated_prompts"] = {
            "keep": "first",
            "dropped": repeats,
            "reason": "Every round draws both profiles anew, so two of a respondent's rounds "
            "can by chance show the identical table.",
        }
    r["condition"] = {
        "shared_context": INSTRUCTION,
        "considered_and_rejected": {},
        "template": template,
    }
    r["outcomes"] = conjoint_outcomes()
    r["response_recode"] = {1: 1, 2: 2}
    return r | _persona_tail()


class _Dumper(yaml.SafeDumper):
    """Block style, except a list of integers (a drawn cell) goes on one line."""


def _list(dumper: yaml.SafeDumper, data: list[Any]) -> yaml.Node:
    flow = bool(data) and all(isinstance(x, int) for x in data)
    return dumper.represent_sequence("tag:yaml.org,2002:seq", data, flow_style=flow)


_Dumper.add_representer(list, _list)


def dump(recipe: dict[str, Any]) -> str:
    return yaml.dump(recipe, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, str]]:
    from micromotives_datasets.images import sha256_of

    out = {}
    for post in POSTS:
        f = STIMULI / f"{post}_stimulus.jpg"
        out[image_id(post)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": sha256_of(f),
            "source": (
                "github.com/olafborghi/future_anxiety_experiment, "
                f"03_materials/stimuli/{post}_stimulus.jpg, shared by the author (Olaf Borghi) "
                "by email on 11 Dec 2026; the same post is printed in the repository's "
                "03_materials/survey/survey_materials.pdf under the instrument's condition "
                "heading for this arm."
            ),
            "licence": LICENCE,
            "text_in_image": TEXT_IN_IMAGE[post],
            "description": DESCRIPTIONS[post],
        }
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
    check_instrument()
    check_against_analysis_file()
    check_design_string()
    post = derive_post()
    conj = derive_conjoint()
    return {
        RAW / f"{STUDY_ID}_post.csv": post.to_csv(index=False),
        RAW / f"{STUDY_ID}_conjoint.csv": conj.to_csv(index=False),
        RECIPE_DIR / f"{STUDY_ID}_post.yaml": dump(post_recipe()),
        RECIPE_DIR / f"{STUDY_ID}_conjoint.yaml": dump(conjoint_recipe(conj)),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument(
        "--catalogue", action="store_true", help="write this study's images.json entries"
    )
    args = ap.parse_args()
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(POSTS)} {STUDY_ID} entries)")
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
