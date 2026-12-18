#!/usr/bin/env python3
"""Write recipes/osf_wn8kv.yaml: a self-care message about mindfulness, framed as a gain or a
non-loss, about physical or mental health; UK adults rate the message and say whether they will
listen to a mindfulness recording now.

    uv run python -I scripts/gen_osf_wn8kv.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_wn8kv.py              # write the recipe
    uv run python scripts/gen_osf_wn8kv.py --check      # exit 1 if the recipe differs

Yeung SK, Mak WWS et al. (Chinese University of Hong Kong), "A Cross-Cultural Study on
Goal/Message Framing with Physical and/or Emotional Health Themes for Self-Care, Uptake and
Engagement Intentions of Digital Mental Health Platform". OSF wn8kv (registration 9huag,
preregistration updated 20 Nov 2024). No paper or preprint has been found (searched 18 Dec 2026);
the authors' knitted analysis (Cross-Cultural-Message-Framing-Study.html, dated 18 Jan 2026) is
the answer key. Run --prep with -I: it reads the untrusted deposit.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_wn8kv/, gitignored; every file of the OSF node, fetched 18 Dec 2026)
  Cross Cultural Message Framing Study Filtered.xlsx  the authors' analysed file: 465 people (HK
        234, UK 231), 265 columns, numeric codes, plus their derived Framing and Theme columns.
        No id column; a person is their sheet row.
  SBREC_UK_Sample_..._PhysicalMental_Health_V6.qsf  the UK Qualtrics survey (uploaded with the
        data, 17 Feb 2026). THE AUTHORITY ON EVERY WORD BELOW.
  SBREC_HK_Sample_..._V6.qsf  the Hong Kong survey (Chinese; not built).
  Cross Cultural Message Framing Study.Rmd / -Study.html  the authors' analysis and its knitted
        output (the answer key).
  Cross Cultural Measure Invariance Test.*  a measurement-invariance analysis (not used).
  the two preregistration .docx (Oct 2023, Nov 2024; prereg_nov2024.txt is our textutil copy).

LICENCE. The OSF node states none (node_license empty; OSF API, read 18 Dec 2026). A missing
licence does not block a build (rich, 9 Nov 2026). The consent form says the de-identified data
"will be stored permanently in Open Science Framework, a public data repository".

THE DESIGN (the qsf's survey flow; asserted in check_assignment)
  Consent, Prolific ID and gender, "Personal Information" (UK residence, prior digital-health use
  and self-care, mindfulness experience), the Lockwood regulatory-focus scale, seven
  individual-difference blocks in a random order (regulatory focus, mindfulness knowledge,
  optimism, trait reactance, perceived importance of physical and mental health, mind-body
  beliefs), a second Lockwood block, one screen of signposting ("Readinginfo"), then the MESSAGE:
  a block randomiser (FL_15, one of six, evenly) over gain or non-loss framing x physical,
  mental, or combined physical and mental content. Then "Post Framing Questions", a 5-minute
  mindfulness AUDIO for those who chose it, dialecticism, demographics, debrief.
  Nothing is matched to the person: the qsf name says "Personalized", but the flow has no branch
  on any trait before the randomiser, and the preregistration says "We will randomize
  participants to one of the 6 conditions". The traits are moderators in the analysis only.

  ASSIGNMENT. The UK file holds two exports (asserted):
    A, 166 people (consent column `agreement` = 1): FL_15_DO, the randomiser's own record, names
       the block; it agrees with the authors' Framing and Theme for all 166.
    B, 65 people (`agreement` blank; all 18-20 years old, most answering the student questions):
       their display-order columns sit one place to the right (FL_15_DO holds FL_36's block
       order, LockwoodRegulatoryFocus_DO the combined block's question order), and no column
       holds the randomiser. Their arm is the authors' Framing and Theme, which we accept on
       three pieces of evidence: B's display-order strings use this qsf's own block names and
       question tags, so B ran a copy of this instrument; the 11 people B's shifted column shows
       inside the gain-combined block are exactly the 11 the authors coded Gain/Combined; and
       each person's own manipulation-check answers agree with their coded theme as often in B
       as in A, where the randomiser confirms it (only-physical vs only-mental item pointing the
       coded way: A 58 right, 8 wrong of 124; B 21 right, 3 wrong of 43).

  THE COMBINED ARMS ARE NOT BUILT (64 UK people). Each combined block holds two versions of the
  message, physical-first ("Boost Physical and Mental Health") and mental-first ("Boost Mental
  and Physical Health"), one drawn at random per person (the block's Randomization subset 1).
  They differ in words, not only order (the title, every "physical and mental", and e.g.
  "regulate" vs "activate the parasympathetic nervous system"). The version is recorded for 11
  of the 64 (B's gain-combined people); for the other 53 no column says which text they read.
  A row must carry what the person read, so all 64 are out; keeping the 11 would put a combined
  level under gain only, and every declared factor must be fully crossed (ledger 151).

  So the experiment is 2 (frame: gain, non-loss) x 2 (theme: physical, mental) between people,
  167 people: 41 / 37 / 43 / 46 (gain-physical, gain-mental, nonloss-physical, nonloss-mental).

WHAT EACH ROW SAYS (the condition): the message, word-for-word from the qsf (HTML stripped,
  typography normalised; the screen's bold and colour are lost), as one text per arm; the arms
  differ from their first word, so there is no shared_context. Kept as shown: each message's
  heading lines, its "Reference" list (printed on the same screen, below the text), and the
  source's own slips (the non-loss physical text ends its first paragraph "the effects of
  practising mindfulness for mental health"; the gain physical text drops the "a" before "leading
  expert"; "Li et al., 2018" beside a reference dated 2015). DROPPED as survey mechanics: the
  screen's line '"After reading, please press Next to continue filling out the questionnaire."'
  and the "Readinginfo" screen before it ("The following section will present you with an
  article. After reading it, you will answer several questions related to the article.").

OUTCOMES: the "Post Framing Questions" that come after the message and BEFORE the audio, in the
  qsf's order, each 1-7 except the last. Matrix rows are not randomised (no Randomization in the
  qsf for any of them). The matrices' export columns are numbered 1..n in choice order.
    0-1   msg_evaluation_1, _2: "Please evaluate the information you read with the following
          scale." Realistic? / Personally relevant for you? ("1 = Not at all" to "7 = Very"; the
          stem's bracketed legend "[1=Not at all; 7=Very]" is the scale, carried there).
    2-13  message_elaboration_1.._12: "Please select the extent to which you agree or disagree
          with the following statements. While reading the message were you..." and the twelve
          rows ("1 = Completely Disagree" to "7 = Completely Agree").
    14    feelright: "Please indicate how much you 'feel right' about the goal of self-care for
          health, after reading the passage." ("1 = Not at all" to "7 = Extremely").
    15    Mindful_YesNo: "Are you going to listen to a mindfulness practice recording now that will
          last approximately 5 minutes?" Yes 1, No 0 (the qsf recodes No's choice 3 to 0).
  NOT BUILT (each in considered_and_rejected):
    - selfcare_intent_1-3 (the authors' main outcome) and reactance_freedom / _counterarg: asked
      AFTER the mindfulness audio, which 199 of the 231 chose to hear. An audio stimulus cannot
      be rendered (no-video ruling, 16 Dec 2026, extended to audio), and keeping only those who
      declined would select on an outcome of the message.
    - content: free text. manipu_check_1-5: a check on what the message said, recoverable from
      the condition (CONVENTIONS, "Attention and recall checks are not outcomes").
    - the Hong Kong sample: a Chinese-language instrument.
  No answer is missing in any built column for the UK sample (asserted).

PERSONA (all asked BEFORE the message unless marked; labels word-for-word from the qsf)
  age (Age, end of survey; the qsf recodes each choice to the age itself; the authors' UK mean
  29.1, SD 9.04, N 231 reproduce); gender ("Gender:", first page; 1 Male, 2 Female, 3 Others
  (Please indicate) -> "Other", 5 Prefer not to say -> blank; the authors' table: 94/134/2/1);
  ethnic_group (end; "Please Specify", the catch-all with a text box, -> "Other"; the authors'
  table 155/14/26/3/25/7); education_level, employment_status, marriage_status (end; "Others,
  please indicate" -> "Other"; spellings kept, "Seperated/Divorced", "DIploma");
  birthplace ("Are you born in the United Kingdom?" Yes/No, as "United Kingdom" / "Outside the
  United Kingdom"); tried_mindfulness_practice; self-care_in_the_past_two_weeks and
  digital_health_platform_use_in_the_past_two_weeks (1-7, rendered with the source's three
  anchors); physical_or_mental_health_more_important ("Do you consider your physical health
  and/or mental health to be more important?", in the random block before the message).
  The field names are the study's own (as osf_k39th), so they travel as persona extras and no
  shared crosswalk changes; age and gender are canonical fields.
  NOT persona: the regulatory-focus, optimism, mindfulness, reactance and mind-body scales
  (multi-item scale scores, not attributes as recorded); sexual orientation, salary, subject,
  grade, industry and position (asked of subsets or with write-in options); dialecticism (after
  the message). The study holds no wellbeing or distress measure.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved for this
build. Its four questions are answered from the files: the assignment is FL_15_DO / the authors'
coding (above); the persona is the list above; the non-answers are gender's "Prefer not to say"
and blanks; the message texts hold no questionnaire directives beyond the dropped "press Next".

ANSWER KEY (tests/test_gen_osf_wn8kv.py). The authors' knitted output prints, for the UK sample,
the logistic model glm(Mindful_YesNo ~ Framing + Theme + scale(prior_selfcare) +
scale(lockwood_reg_focus) + Framing:scale(lockwood_reg_focus)) on all 231. The test refits it
from the BUILT rows (frame, theme and the listening answer of the 167) plus the deposit's 64
combined-arm people, and matches all seven coefficients and standard errors to the printed five
decimals and both deviances. The deposit's UK gender, ethnicity and age tables are checked in
--prep.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_wn8kv"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "Cross Cultural Message Framing Study Filtered.xlsx"
QSF = "SBREC_UK_Sample_Personalized_Framing_with_Regulatory_Fit_and_PhysicalMental_Health_V6.qsf"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N_UK, N_A, N_B, N_COMBINED, N_BUILT = 231, 166, 65, 64, 167

LICENCE = (
    "None stated: the OSF project wn8kv has no licence (node_license empty; OSF API, read 18 "
    "Dec 2026). The consent form tells participants the de-identified data will be stored "
    "permanently in the Open Science Framework, a public repository. A missing licence does "
    "not block a build (rich, 9 Nov 2026)."
)
SOURCE = (
    "Yeung SK, Mak WWS et al. (Chinese University of Hong Kong), 'A Cross-Cultural Study on "
    "Goal/Message Framing with Physical and/or Emotional Health Themes for Self-Care, Uptake and "
    "Engagement Intentions of Digital Mental Health Platform', OSF wn8kv (preregistration 9huag, "
    "updated 20 Nov 2024). No paper or preprint found (18 Dec 2026)."
)

# --- the texts (the qsf, word-for-word; typography normalised; checked in check_texts) --------
GAIN_PHYSICAL = """\
Taking Care of Yourself Can Boost Physical Health

Self-care refers to the lifestyle habits individuals use to promote their physical health. \
These habits can include listening to favourite songs, connecting with friends, or engaging \
with nature. We can integrate self-care into various aspects of our daily lives. In different \
situations, we can respond to our immediate needs by using appropriate methods to care for \
ourselves. Additionally, different people may adopt different approaches to self-care when \
facing the same circumstances. Therefore, finding methods that suit you and your current needs \
is important. Practising mindfulness is one effective way to boost physical health. Let's \
explore what mindfulness is and the effects of practising mindfulness for physical health.

Mindfulness Can Boost Physical Health

According to Dr Jon Kabat-Zinn, leading expert in mindfulness-based interventions, mindfulness \
is defined as "awareness that arises through paying attention, on purpose, in the present \
moment, nonjudgmentally." In our busy lives, we often respond to emotions automatically, \
without being aware of our state in each moment.

Through mindfulness, we can strengthen our awareness of our breathing, heartbeat, and muscle \
tension, which helps us better understand our physiological states. This awareness can assist \
us in recognising our body's current states (five senses, including touch, sight, hearing, \
smell, and taste), allowing us to respond more consciously and appropriately, by choosing \
healthy eating, exercising, or resting. Furthermore, practising mindfulness can regulate the \
parasympathetic nervous system (the part of our autonomic nervous system responsible for \
regulating bodily rest), facilitating smooth breathing, promoting intestinal movement, helping \
our bodies to relax. Numerous studies (Gross et al., 2011; Li et al., 2018; Wang et al., 2020) \
have also found that practising mindfulness can effectively enhance sleep quality, enabling \
our bodies to strengthen cells and bodily functions through sleep, such as enhancing bodily \
flexibility, strengthening cardiovascular function, and regulating endocrine activity.

Exploring and Cultivating Your Self-Care Habits - Boosting Physical Health

In addition to mindfulness practice, you can also try other methods to care for yourself, such \
as exercising, reading, creative work, or communicating with friends and family. The key is to \
patiently explore and find methods that suit you and your current needs, which can effectively \
promote your physical health.

Reference

Gross, C. R., Kreitzer, M. J., Reilly-Spong, M., Wall, M., Winbush, N. Y., Patterson, R., ... \
& Cramer-Bornemann, M. (2011). Mindfulness-based stress reduction versus pharmacotherapy for \
chronic primary insomnia: a randomized controlled clinical trial. Explore, 7(2), 76-87. Li, \
L., & Cui, M. (2015). Effect of mindfulness and decompression therapy on anxiety and \
depression in insomnia patient. World J. Sleep Med., 7(5), 813-815. Wang, Y. Y., Wang, F., \
Zheng, W., Zhang L., Ng, C. H., Ungvari, G. S., & Xiang, Y. T. (2018). Mindfulness-based \
interventions for insomnia: a meta-analysis of randomized controlled trials. Behav. Sleep \
Med., 18(1)."""

GAIN_MENTAL = """\
Taking Care of Yourself Can Boost Mental Health

Self-care refers to the lifestyle habits individuals use to promote their mental health. These \
habits can include listening to favourite songs, connecting with friends, or engaging with \
nature. We can integrate self-care into various aspects of our daily lives. In different \
situations, we can respond to our immediate needs by using appropriate methods to care for \
ourselves. Additionally, different people may adopt different approaches to self-care when \
facing the same circumstances. Therefore, finding methods that suit you and your current needs \
is important. Practising mindfulness is one effective way to boost mental health. Let's \
explore what mindfulness is and the effects of practising mindfulness for mental health.

Mindfulness Can Boost Mental Health

According to Dr Jon Kabat-Zinn, a leading expert in mindfulness-based interventions, \
mindfulness is defined as "awareness that arises through paying attention, on purpose, in the \
present moment, nonjudgmentally." In our busy lives, we often respond to emotions \
automatically, without being aware of our state in each moment.

Through mindfulness, we can strengthen our awareness of our emotions and thoughts, allowing us \
to face and observe these feelings as they are. This awareness helps us recognise habitual \
thought and behaviour patterns in our lives (unconscious, automatic thoughts and actions), \
enabling us to choose more suitable ways to respond to our internal states and external \
circumstances. Furthermore, by practising mindfulness, we can better understand our current \
inner state and needs, deepening our self-awareness and allowing us to make more conscious \
choices and changes. Numerous studies (Wheeler et al., 2017; Creswell et al., 2019; Kral et \
al., 2019) have also found that practising mindfulness can lead to changes in brain structure \
and neural activity (for example, in the hippocampus, insula, and posterior cingulate cortex), \
which increases our emotional regulation capabilities. This gives us the space to interpret \
life events and emotional changes from different and more open-minded perspectives, increasing \
our awareness of well-being and thus boosting mental health.

Exploring and Cultivating Your Self-Care Habits - Boosting Mental Health

In addition to mindfulness practice, you can also try other methods to care for yourself, such \
as exercising, reading, creative work, or communicating with friends and family. The key is to \
patiently explore and find methods that suit you and your current needs, which can effectively \
promote your mental health.

Reference

Creswell, J. D., Lindsay, E. K., Villalba, D. K., & Chin, B. (2019). Mindfulness training and \
physical health: mechanisms and outcomes. Psychosomatic Medicine, 81(3), 224-232. Kral, T. R., \
Imhoff-Smith, T., Dean III, D. C., Grupe, D., Adluru, N., Patsenko, E., ... & Davidson, R. J. \
(2019). Mindfulness-based stress reduction-related changes in posterior cingulate resting \
brain connectivity. Social Cognitive and Affective Neuroscience, 14(7), 777-787. Wheeler, M. \
S., Arnkoff, D. B., & Glass, C. R. (2017). The neuroscience of mindfulness: How mindfulness \
alters the brain and facilitates emotion regulation. Mindfulness, 8, 1471-1487."""

NONLOSS_PHYSICAL = """\
Taking Care of Yourself Can Prevent Physical Ailments

Self-care refers to the lifestyle habits individuals use to prevent physical ailments. These \
habits can include listening to favourite songs, connecting with friends, or engaging with \
nature. We can integrate self-care into various aspects of our daily lives. In different \
situations, we can respond to our immediate needs by using appropriate methods to care for \
ourselves. Additionally, different people may adopt different approaches to self-care when \
facing the same circumstances. Therefore, finding methods that suit you and your current needs \
is important. Practising mindfulness is one effective way to prevent physical ailments. Let's \
explore what mindfulness is and the effects of practising mindfulness for mental health.

Mindfulness Can Prevent Physical Ailments

According to Dr Jon Kabat-Zinn, a leading expert in mindfulness-based interventions, \
mindfulness is defined as "awareness that arises through paying attention, on purpose, in the \
present moment, nonjudgmentally." In our busy lives, we often respond to emotions \
automatically, without being aware of our state in each moment.

Through mindfulness, we can avoid a lack of awareness regarding our breathing, heartbeat, and \
muscle tension, which helps us avoid neglecting or failing to fully perceive our physiological \
state. This awareness can help us prevent neglecting our body's current needs (such as hunger, \
fatigue, or rapid breathing and heartbeat), thus preventing us from unconsciously responding \
with habitual behaviours, such as poor eating habits, smoking, or lack of rest. Furthermore, \
practising mindfulness can suppress the overactive sympathetic nervous system, thereby \
reducing the chances of elevated heart rate, rapid breathing, and digestive issues. Numerous \
studies (Gross et al., 2011; Li et al., 2018; Wang et al., 2020) have also found that \
practising mindfulness can prevent insomnia, helping us avoid the negative impacts on our \
bodies caused by insufficient sleep, such as preventing deterioration in coordination, \
cardiovascular function decline, and endocrine disorders.

Exploring and Cultivating Your Self-Care Habits - Preventing Physical Ailments

In addition to mindfulness practice, you can also try other ways to care for yourself, such as \
exercising, reading, creative work, or connecting with friends and family. The key is to \
patiently explore and find methods that suit you and your current needs, which can effectively \
reduce the likelihood of physical ailments.

Reference

Gross, C. R., Kreitzer, M. J., Reilly-Spong, M., Wall, M., Winbush, N. Y., Patterson, R., ... \
& Cramer-Bornemann, M. (2011). Mindfulness-based stress reduction versus pharmacotherapy for \
chronic primary insomnia: a randomized controlled clinical trial. Explore, 7(2), 76-87.

Li, L., & Cui, M. (2015). Effect of mindfulness and decompression therapy on anxiety and \
depression in insomnia patient. World J. Sleep Med., 7(5), 813-815.

Wang, Y. Y., Wang, F., Zheng, W., Zhang L., Ng, C. H., Ungvari, G. S., & Xiang, Y. T. (2018). \
Mindfulness-based interventions for insomnia: a meta-analysis of randomized controlled trials. \
Behav. Sleep Med., 18(1)."""

NONLOSS_MENTAL = """\
Taking Care of Yourself Can Prevent Psychological Distress

Self-care refers to the lifestyle habits individuals use to prevent psychological distress. \
These habits can include listening to favourite songs, connecting with friends, or engaging \
with nature. We can integrate self-care into various aspects of our daily lives. In different \
situations, we can respond to our immediate needs by using appropriate methods to care for \
ourselves. Additionally, different people may adopt different approaches to self-care when \
facing the same circumstances. Therefore, finding methods that suit you and your current needs \
is important. Practising mindfulness is one effective way to prevent psychological distress. \
Let's explore what mindfulness is and the effects of practising mindfulness for mental health.

Mindfulness Can Prevent Psychological Distress

According to Dr Jon Kabat-Zinn, a leading expert in mindfulness-based interventions, \
mindfulness is defined as "awareness that arises through paying attention, on purpose, in the \
present moment, nonjudgmentally." In our busy lives, we often respond to emotions \
automatically, without being aware of our state in each moment.

Through mindfulness, we can avoid a lack of awareness regarding our emotions and thoughts, \
enabling us to respond to these feelings without resistance. This awareness helps us to \
prevent being driven by habitual emotional reactions and behaviours, leading to responses that \
are unprocessed and unconsidered (unconscious, automatic thoughts and actions), thus avoiding \
a cycle of self-criticism and overthinking. Furthermore, by practising mindfulness, we can \
prevent ourselves from becoming immersed in worries about the past or the future, instead of \
being unable to acknowledge our feelings and needs in the present moment. Numerous studies \
(Wheeler et al., 2017; Creswell et al., 2019; Kral et al., 2019) have also found that \
practising mindfulness can lead to changes in brain structure and neural activity (for \
example, in the prefrontal cortex, amygdala, and hippocampus), which helps reduce our \
emotional reactivity and diminishes the likelihood of our mental health being adversely \
affected by excessive stress, thereby preventing symptoms of anxiety and depression.

Exploring and Cultivating Your Self-Care Habits - Preventing Psychological Distress

In addition to mindfulness practice, you can also try other ways to care for yourself, such as \
exercising, reading, creative work, or engaging with friends and family. The key is to \
patiently explore and find methods that suit you and your current needs, which can effectively \
reduce the likelihood of psychological distress.

Reference

Creswell, J. D., Lindsay, E. K., Villalba, D. K., & Chin, B. (2019). Mindfulness training and \
physical health: mechanisms and outcomes. Psychosomatic Medicine, 81(3), 224-232.

Kral, T. R., Imhoff-Smith, T., Dean III, D. C., Grupe, D., Adluru, N., Patsenko, E., ... & \
Davidson, R. J. (2019). Mindfulness-based stress reduction-related changes in posterior \
cingulate resting brain connectivity. Social Cognitive and Affective Neuroscience, 14(7), \
777-787.

Wheeler, M. S., Arnkoff, D. B., & Glass, C. R. (2017). The neuroscience of mindfulness: How \
mindfulness alters the brain and facilitates emotion regulation. Mindfulness, 8, 1471-1487."""

# code -> (factor level, qsf QID, the block's description in the qsf, text)
FRAMES = {1: "gain", 2: "nonloss"}
THEMES = {1: "physical health", 2: "mental health"}
AUTHORS = {"Framing": {"Gain": 1, "Nonloss": 2}, "Theme": {"Physical": 1, "Mental": 2}}
ARMS: dict[tuple[int, int], tuple[str, str, str]] = {
    (1, 1): ("QID77", "Gain Framing Physical Health Contents Condition", GAIN_PHYSICAL),
    (1, 2): ("QID103", "Gain Framing Mental Health Contents Condition", GAIN_MENTAL),
    (2, 1): ("QID105", "Nonloss Framing Physical Health Contents Condition", NONLOSS_PHYSICAL),
    (2, 2): ("QID106", "Nonloss Framing Mental Health Contents Condition", NONLOSS_MENTAL),
}
# The two combined blocks (not built): description -> the two question tags it draws from.
COMBINED = {
    "Gain Framing Physical and Mental Health Contents Condition": ("gain_phymen", "gain_menphy"),
    "Nonloss Framing Physical and Emotional Health Contents Condition": (
        "nonloss_phymen",
        "nonloss_menphy",
    ),
}
CELLS = {(1, 1): 41, (1, 2): 37, (2, 1): 43, (2, 2): 46}
NEXT = '"After reading, please press Next to continue filling out the questionnaire."'

# --- outcomes ----------------------------------------------------------------------------------
EVAL_STEM = "Please evaluate the information you read with the following scale."
ELAB_STEM = (
    "Please select the extent to which you agree or disagree with the following statements. "
    "While reading the message were you..."
)
ELAB_ITEMS = [
    ("analyze", "Attempting to analyze the issues in the message"),
    ("not_attentive", "Not very attentive to the ideas"),
    ("deep_in_thought", "Deep in thought about the message"),
    ("unconcerned", "Unconcerned with the ideas"),
    ("effort", "Extending a good deal of cognitive effort"),
    ("distracted", "Distracted by other thoughts not related to the message"),
    ("not_exerting", "Not really exerting your mind"),
    ("doing_best", "Doing your best to think about what was written"),
    ("reflecting", "Reflecting on the implications of the arguments"),
    ("resting", "Resting your mind"),
    ("searching", "Searching your mind in response to the ideas"),
    ("taking_it_easy", "Taking it easy"),
]
OUTCOMES: list[dict[str, Any]] = [
    {"var": "realistic", "src": "msg_evaluation_1", "question": f"{EVAL_STEM} Realistic?",
     "scale": (1, 7, "Not at all", "Very")},
    {"var": "relevant", "src": "msg_evaluation_2",
     "question": f"{EVAL_STEM} Personally relevant for you?",
     "scale": (1, 7, "Not at all", "Very")},
    *[
        {"var": f"elab_{name}", "src": f"message_elaboration_{i}",
         "question": f"{ELAB_STEM} {item}",
         "scale": (1, 7, "Completely Disagree", "Completely Agree")}
        for i, (name, item) in enumerate(ELAB_ITEMS, start=1)
    ],
    {"var": "feel_right", "src": "feelright",
     "question": "Please indicate how much you 'feel right' about the goal of self-care for "
     "health, after reading the passage.",
     "scale": (1, 7, "Not at all", "Extremely")},
    {"var": "listen", "src": "Mindful_YesNo",
     "question": "Are you going to listen to a mindfulness practice recording now that will "
     "last approximately 5 minutes?",
     "scale": (0, 1, "No", "Yes")},
]  # fmt: skip
# (qsf QID, its matrix rows in export order, or None for a single question) per outcome block.
OUTCOME_QIDS = {"QID83": ["Realistic?", "Personally relevant for you?"],
                "QID165": [item for _, item in ELAB_ITEMS], "QID84": None, "QID68": None}  # fmt: skip

# --- persona -------------------------------------------------------------------------------------
Labels = dict[int, str | None]
GENDER: Labels = {1: "Male", 2: "Female", 3: "Other", 5: None}
ETHNIC: Labels = {
    1: "White / Caucasian British",
    2: "Mixed / Multiple Ethnic Groups",
    3: "Non-Chinese Asian British",
    4: "Chinese British",
    8: "African / Caribbean British",
    9: "Other",
}
EDUCATION: Labels = {
    2: "No formal qualification",
    3: "GCSEs (grades A*-C)",
    4: "Diploma of Higher Education (DipHE), Higher National Diploma (HND)",
    5: "Bachelor's Degree (e.g. BA, BSc)",
    6: "Master's Degree (e.g. MA, MSc)",
    7: "Doctorate Degree (e.g. PhD)",
    8: "Other",
    9: "A-levels, Access to Higher Education DIploma",
    10: "Certificate of Higher Education (CertHE), Higher National Certificate (HNC)",
}
EMPLOYMENT: Labels = {
    1: "Full time or Part time student",
    2: "Full time employee",
    3: "Unemployed or retired",
    4: "Family Caregiver",
    5: "Other",
    6: "Part time employee",
}
MARRIAGE: Labels = {1: "Single", 4: "Married", 6: "Seperated/Divorced", 7: "Widowed"}
YES_NO: Labels = {1: "Yes", 2: "No"}
# "Are you born in the United Kingdom?" Yes / No, restated as a place (checked against the qsf).
BIRTHPLACE: Labels = {1: "United Kingdom", 2: "Outside the United Kingdom"}
IMPORTANCE: Labels = {1: "Physical health", 2: "Mental health", 3: "Both are equally Important"}


def anchored(word: str) -> Labels:
    """A 1-7 frequency item, rendered with the three anchors the screen printed."""
    tail = f"(1 = Never, 4 = Occasionally {word}, 7 = Frequently {word})"
    return {v: f"{v} {tail}" for v in range(1, 8)}


# field -> (column, labels, qsf QID whose choices the labels are read from, or None)
PERSONA: dict[str, tuple[str, Labels, str | None]] = {
    "gender": ("for t", GENDER, "QID43"),
    "ethnic_group": ("Ethnicity", ETHNIC, "QID164"),
    "education_level": ("Education", EDUCATION, "QID60"),
    "employment_status": ("Employment", EMPLOYMENT, "QID61"),
    "marriage_status": ("Marriage", MARRIAGE, "QID65"),
    "birthplace": ("birth", BIRTHPLACE, "QID133"),
    "tried_mindfulness_practice": ("prior_mindful_yn", YES_NO, "QID193"),
    "self-care_in_the_past_two_weeks": ("prior_selfcare", anchored("practice"), "QID161"),
    "digital_health_platform_use_in_the_past_two_weeks": (
        "prior_digital_exp",
        anchored("use"),
        "QID217",
    ),
    "physical_or_mental_health_more_important": ("perceivedimportance", IMPORTANCE, "QID111"),
}
# The authors' knitted output, UK rows: gender ('for t') and ethnicity counts, age mean/SD/N.
AUTHORS_TABLES = {
    "for t": {1: 94, 2: 134, 3: 2, 5: 1},
    "Ethnicity": {1: 155, 2: 14, 3: 26, 4: 3, 8: 25, 9: 7},
}
AUTHORS_AGE = (29.1, 9.04, 231)


# --- the instrument ------------------------------------------------------------------------------
_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-",
         "…": "...", "\xa0": " "}  # fmt: skip


def plain(fragment: str) -> str:
    """Qualtrics HTML -> text: line breaks kept, runs of blank lines one, typography ASCII."""
    s = re.sub(r"<br\s*/?>|</p>", "\n", fragment)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    out: list[str] = []
    blank = False
    for line in (re.sub(r"[ \t]+", " ", x).strip() for x in s.split("\n")):
        if not line:
            blank = bool(out)
            continue
        if blank:
            out.append("")
        out.append(line)
        blank = False
    return "\n".join(out)


@cache
def qsf() -> dict[str, Any]:
    data: dict[str, Any] = json.loads((RAW / QSF).read_text(encoding="utf-8"))
    return data


def questions() -> dict[str, dict[str, Any]]:
    return {e["PrimaryAttribute"]: e["Payload"] for e in qsf()["SurveyElements"]
            if e["Element"] == "SQ"}  # fmt: skip


def blocks() -> dict[str, dict[str, Any]]:
    bl = next(e for e in qsf()["SurveyElements"] if e["Element"] == "BL")["Payload"]
    return {b["Description"]: b for b in (bl if isinstance(bl, list) else bl.values())}


def check_texts() -> None:
    """Each arm's text is its qsf question, less the 'press Next' paragraph; the randomiser
    draws one of the six blocks evenly; each combined block draws one of two texts."""
    qs, bs = questions(), blocks()
    for qid, block, text in ARMS.values():
        paras = plain(qs[qid]["QuestionText"]).split("\n\n")
        assert paras.count(NEXT) == 1, qid
        assert "\n\n".join(p for p in paras if p != NEXT) == text, qid
        assert [x["QuestionID"] for x in bs[block]["BlockElements"]] == [qid], block
    for block, tags in COMBINED.items():
        b = bs[block]
        assert b["Options"]["Randomization"]["Advanced"]["TotalRandSubset"] == "1", block
        got = [qs[x["QuestionID"]]["DataExportTag"] for x in b["BlockElements"]]
        assert got == list(tags), block
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]
    rnd = next(f for f in flow["Flow"] if f.get("FlowID") == "FL_15")
    assert rnd["Type"] == "BlockRandomizer" and rnd["SubSet"] == 1 and rnd["EvenPresentation"]
    names = {bl["ID"]: d for d, bl in bs.items()}
    assert sorted(names[f["ID"]] for f in rnd["Flow"]) == sorted(
        [b for _, b, _ in ARMS.values()] + list(COMBINED)
    )


def check_outcomes() -> None:
    """Question wordings, row orders and legends against the qsf; no matrix row randomised."""
    qs = questions()
    for qid, rows in OUTCOME_QIDS.items():
        q = qs[qid]
        assert not q.get("Randomization"), qid
        if rows is not None:
            got = [plain(q["Choices"][c]["Display"]) for c in q["ChoiceOrder"]]
            assert got == rows, qid
    assert plain(qs["QID83"]["QuestionText"]) == f"{EVAL_STEM} [1=Not at all; 7=Very]"
    assert plain(qs["QID165"]["QuestionText"]).replace("\n\n", " ") == ELAB_STEM
    assert plain(qs["QID84"]["QuestionText"]) == OUTCOMES[14]["question"]
    assert plain(qs["QID68"]["QuestionText"]) == OUTCOMES[15]["question"]
    assert qs["QID68"]["RecodeValues"] == {"1": "1", "3": "0"}
    for qid, (lo, hi) in {
        "QID83": ("1 = Not at all", "7 = Very"),
        "QID165": ("1 = Completely Disagree", "7 = Completely Agree"),
    }.items():
        answers = qs[qid]["Answers"]
        assert (plain(answers["1"]["Display"]), plain(answers["7"]["Display"])) == (lo, hi)
    feel = qs["QID84"]["Choices"]
    assert (plain(feel["1"]["Display"]), plain(feel["7"]["Display"])) == (
        "1 = Not at all", "7 = Extremely")  # fmt: skip


def check_persona_labels() -> None:
    """Every persona label is the qsf's own option, except the write-in options read as 'Other'."""
    qs = questions()
    renamed = {"Others (Please indicate):", "Please Specify", "Others, please indicate"}
    for field, (_col, labels, qid) in PERSONA.items():
        if qid is None or field.endswith("two_weeks"):
            continue
        if field == "birthplace":
            assert plain(qs[qid]["QuestionText"]) == "Are you born in the United Kingdom?"
            labels = YES_NO
        choices = {int(k): plain(v["Display"]) for k, v in qs[qid]["Choices"].items()}
        for code, label in labels.items():
            if label is None:
                assert choices[code] == "Prefer not to say", field
            elif label == "Other" and choices[code] in renamed:
                continue
            else:
                assert choices[code] == label, (field, code, choices[code])
    for qid, word in (("QID161", "practice"), ("QID217", "use")):
        ch = {int(k): plain(v["Display"]) for k, v in qs[qid]["Choices"].items()}
        assert (ch[1], ch[4], ch[7]) == ("1 = Never", f"4 = Occasionally {word}",
                                         f"7 = Frequently {word}")  # fmt: skip


# --- the data ------------------------------------------------------------------------------------
@cache
def uk() -> pd.DataFrame:
    d = pd.read_excel(RAW / DATA)
    assert len(d) == 465 and d["Region"].value_counts().to_dict() == {"HK": 234, "UK": N_UK}
    u = d[d["Region"] == "UK"].copy()
    u["pid"] = [f"uk{i:03d}" for i in u.index]
    u["batch"] = u["agreement"].isna().map({False: "A", True: "B"})
    assert u["batch"].value_counts().to_dict() == {"A": N_A, "B": N_B}
    u["frame"] = u["Framing"].map(AUTHORS["Framing"])
    u["theme"] = u["Theme"].map(AUTHORS["Theme"])
    assert u["frame"].notna().all()
    assert (u["theme"].isna() == (u["Theme"] == "Combined")).all()
    return u


def check_assignment() -> pd.DataFrame:
    """The built people, their arm, and the evidence for it (see the docstring)."""
    u = uk()
    squash = {b.replace(" ", ""): k for k, (_, b, _) in ARMS.items()}
    squash |= {b.replace(" ", ""): None for b in COMBINED}
    a, b = u[u["batch"] == "A"], u[u["batch"] == "B"]
    # A: the randomiser's record names a framing block for everyone, and agrees with the authors.
    assert a["FL_15_DO"].isin(squash).all()
    rec = a["FL_15_DO"].map(squash)
    coded = [
        None if pd.isna(t) else (int(f), int(t))
        for f, t in zip(a["frame"], a["theme"], strict=True)
    ]
    assert rec.tolist() == coded
    # B: no randomiser column; the shifted columns carry this qsf's block names and tags.
    assert (b["FL_36_DO"].astype(str) == "2").all()
    assert b["FL_15_DO"].str.count(r"\|").eq(6).all()
    order = b["LockwoodRegulatoryFocus_DO"]
    gain_combined = (b["Framing"] == "Gain") & (b["Theme"] == "Combined")
    assert (order.notna() == gain_combined).all() and gain_combined.sum() == 11
    assert set(order.dropna()) == set(COMBINED["Gain Framing Physical and Mental Health Contents "
                                               "Condition"])  # fmt: skip
    # Each person's manipulation check points the coded way as often in B as in A.
    # manipu_check_3 / _4 are the rows "only about physical / mental health" (choices 4 and 5).
    single = u[u["theme"].notna()]
    phys, ment = single["manipu_check_3"], single["manipu_check_4"]
    right = ((single["theme"] == 1) & (phys > ment)) | ((single["theme"] == 2) & (ment > phys))
    wrong = ((single["theme"] == 1) & (phys < ment)) | ((single["theme"] == 2) & (ment < phys))
    tally = {k: (int(right[g.index].sum()), int(wrong[g.index].sum()), len(g))
             for k, g in single.groupby("batch")}  # fmt: skip
    assert tally == {"A": (58, 8, 124), "B": (21, 3, 43)}, tally
    built = u[u["theme"].notna()]
    assert len(built) == N_BUILT and (u["theme"].isna().sum()) == N_COMBINED
    cells = built.groupby(["frame", "theme"]).size().to_dict()
    assert {(int(f), int(t)): n for (f, t), n in cells.items()} == CELLS, cells
    return built


def check_persona_tables() -> None:
    u = uk()
    for col, want in AUTHORS_TABLES.items():
        got = u[col].dropna().astype(int).value_counts().to_dict()
        assert got == want, col
    m, sd, n = AUTHORS_AGE
    assert (round(u["Age"].mean(), 1), round(u["Age"].std(), 2), u["Age"].notna().sum()) == (
        m, sd, n)  # fmt: skip


def prep() -> pd.DataFrame:
    check_texts()
    check_outcomes()
    check_persona_labels()
    check_persona_tables()
    built = check_assignment()
    out = pd.DataFrame({"pid": built["pid"], "frame": built["frame"].astype(int),
                        "theme": built["theme"].astype(int)})  # fmt: skip
    for o in OUTCOMES:
        v = built[o["src"]]
        lo, hi = o["scale"][0], o["scale"][1]
        assert v.notna().all() and v.between(lo, hi).all() and (v % 1 == 0).all(), o["var"]
        out[o["var"]] = v.astype(int)
    a = built["Age"]
    assert a.notna().all() and a.between(18, 120).all()
    out["age"] = a.astype(int)
    for field, (col, labels, _qid) in PERSONA.items():
        v = built[col].dropna().astype(int)
        assert set(v) <= set(labels), field
        out[field] = built[col].map(lambda x, lab=labels: None if pd.isna(x) else lab[int(x)])
    return out.reset_index(drop=True)


# --- the recipe ----------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = []
    for i, ((frame, theme), (_qid, _block, text)) in enumerate(ARMS.items()):
        arms.append(
            {
                "raw_values": {"frame": frame, "theme": theme},
                "condition_num": i,
                "factors": {"frame": FRAMES[frame], "theme": THEMES[theme]},
                "text": text,
            }
        )
    rejected = {
        "combined arms": "64 UK people saw a combined physical-and-mental message, one of two "
        "texts that differ in words (physical-first or mental-first) drawn at random; which "
        "one is recorded for 11 of them only, so their condition cannot be written",
        "selfcare_intent_1-3": "the authors' main outcome, asked after the 5-minute mindfulness "
        "audio that 199 of the 231 chose to hear; an audio stimulus cannot be rendered, and "
        "keeping only those who declined would select on an outcome of the message",
        "reactance_freedom_1-5, reactance_counterarg_1-3": "asked after the mindfulness audio, "
        "as selfcare_intent",
        "manipu_check_1-5": "a check on what the message said, recoverable from the condition",
        "content": "free text",
        "FL_36_DO": "the random order of seven trait blocks asked before the message, not part "
        "of the message",
        "LockwoodRegulatoryFocus_DO": "which form (long or short) of a trait scale asked before "
        "the message",
        "Hong Kong sample": "234 people, a Chinese-language instrument",
    }
    notes = f"""\
{SOURCE}

GENERATED by scripts/gen_osf_wn8kv.py; every judgement is in its docstring.

Chinese University of Hong Kong (Department of Psychology). UK adults recruited on Prolific,
plus a second UK export of 65 people aged 18-20; Hong Kong sample not built. Fielding dates are
not in the deposit (the preregistration planned 22 Nov 2024 to 1 May 2025).

THE EXPERIMENT. After a set of trait questionnaires, one article about self-care and
mindfulness, drawn at random: gain framing ("Boost") or non-loss framing ("Prevent"), about
physical health, mental health or both. Then ratings of the article and a choice whether to
listen to a 5-minute mindfulness recording now. Nothing is matched to the person; the traits are
moderators in the analysis only. Built: 2 (frame) x 2 (theme), 167 people.

NOT BUILT. The combined physical-and-mental arms (64 people): each drew one of two texts that
differ in words, and the version is recorded for only 11. The self-care intention and reactance
items: asked after the mindfulness audio, which most people chose to hear. The manipulation
checks and the free-text summary.

WORDS. The UK qsf, word-for-word (typography normalised; bold and colour lost), each message
with its headings and the reference list printed below it. Dropped as survey mechanics: the
line '{NEXT}' and the signposting screen before the article. Kept: the source's own slips.

ASSIGNMENT. The authors' Framing and Theme. For 166 people (export A) the Qualtrics randomiser's
record agrees with it for everyone. For 65 people (export B) the randomiser column is missing
and the coding is the authors' alone, corroborated by B's shifted display-order columns (this
qsf's own block names and tags; the 11 gain-combined people match exactly) and by the
manipulation checks agreeing with the coded theme as often as in A.

OUTCOMES. Realistic and personally relevant (1-7), the twelve message-elaboration items (1-7),
'feel right' about self-care (1-7), and the Yes/No choice to listen to the recording now.

PERSONA. Age, gender, ethnic group, education, employment, marriage status (end of survey);
born in the UK, ever tried mindfulness, self-care and digital-health-platform use in the past
two weeks, and whether physical or mental health matters more (all before the article).

Checked against the authors' knitted analysis (tests/test_gen_osf_wn8kv.py): the UK logistic
model of the listening choice, refitted from the built rows plus the 64 combined-arm people,
matches every printed coefficient, standard error and deviance."""
    outcomes = []
    for i, o in enumerate(OUTCOMES):
        lo, hi, lo_lab, hi_lab = o["scale"]
        outcomes.append(
            {
                "var": o["var"],
                "task_num": i,
                "question": o["question"],
                "scale": {"min": lo, "max": hi, "min_label": lo_lab, "max_label": hi_lab},
                "response_recode": {k: k for k in range(lo, hi + 1)},
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "A self-care message about mindfulness, framed as a gain or a non-loss, about "
            "physical or mental health: ratings of the message and whether to listen to a "
            "mindfulness recording now (UK)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["frame", "theme"],
            "factors": ["frame", "theme"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age", **{f: f for f in PERSONA}},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(RAW / DATA_FILE, index=False)
        print(f"wrote {(RAW / DATA_FILE).relative_to(REPO)}")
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
