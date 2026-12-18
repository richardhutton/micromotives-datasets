#!/usr/bin/env python3
"""Write recipes/osf_pvhba.yaml: how the UK public reads a COVID-19 test result, with or
without one of four official explanations of what a result means.

    uv run python scripts/gen_osf_pvhba.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_pvhba.py           # write the recipe
    uv run python scripts/gen_osf_pvhba.py --check   # exit 1 if the recipe differs

Recchia G, Schneider CR & Freeman ALJ, "How do the UK public interpret COVID-19 test results?
Comparing the impact of official information about results and reliability used in the UK,
USA and New Zealand: a randomised controlled trial", BMJ Open 11: e047731 (2021),
doi:10.1136/bmjopen-2020-047731 (CC BY; PMC8141379). Data and code: OSF pvhba. Winton Centre
for Risk and Evidence Communication, University of Cambridge; Respondi panel, UK adults,
29 October to 2 November 2020; preregistered at OSF 7rcj4.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_pvhba/, gitignored; files.osf.io and Europe PMC, 18 Dec 2026)
  Publication_PCR_cleaned_GR_Public.csv  the authors' public file for the paper (folder
        "Publication experiment data and code"; byte-identical to the preprint folder's copy).
        One row per person, 1,744 people, 189 columns: a Qualtrics export with numeric codes,
        plus the authors' derived columns (Test_result, Test_wording, predictive_value_estimate
        and others).
  Publication_Analysis_23Apr2021_CS_GR.R  the authors' analysis script.
  Pilot_PCR_cleaned_GR_Public.csv, Pilot_PCR_Analyses_Final_GR_CRS.R  the pilot (not built).
  bmjopen-2020-047731supp001.pdf, supp001.txt  the BMJ Open supplement: the main study's
        measures table and the full text of the four explanations ("Stimulus 1" to "4").
  article.html, article.txt  the published article (PMC8141379), for the scenario sentence and
        the answer key.
  supp/  the rest of Europe PMC's supplementary bundle (figures, review history).
  winton/uk2_questionnaire.pdf, uk2.txt  the same team's April 2020 UK questionnaire (OSF
        bt2eu, under the parent project jnu74 that 7rcj4 was registered from); read only to
        confirm the persona codes, below.

LICENCE. The OSF node pvhba states none (node_license empty; OSF API, read 18 Dec 2026). A
missing licence does not block a build (rich, 9 Nov 2026). The article and its supplement are
CC BY.

THE AUTHORITY ON THE WORDS. No fielded Qualtrics file is deposited, for this study or under
the parent project (jnu74's Questionnaires component holds only the spring 2020 waves). The
article states (Methods): "All information that could be used by participants to identify the
original source/country of the text was removed. The full texts given to participants are
shown in the online supplemental information." So the supplement's four texts are the authors'
own record of what was shown, and are transcribed word-for-word. The scenario sentence is not
in the supplement; it is quoted in the article's Methods:
  "John has been feeling ill. Based on his symptoms alone, a knowledgeable doctor believes that
  John has a 50-50 chance of having COVID-19. John takes the COVID-19 (swab) test to see
  whether he currently has the virus, and it is ..." with the final word positive or negative,
  in bold.
The article typesets 50-50 with an en dash; the supplement's pilot methods and the preregistration write
"50-50" (typography). OURS: the full stop after "positive"/"negative" (the article's quote ends
in an ellipsis where the bold word goes), and the blank lines between paragraphs.

What the supplement's texts still carry, kept as printed: the CDC text's "6 feet" and "state
health department" (the authors removed names, not every local detail), and each text's own
heading ("COVID-19 Testing Overview", "Your coronavirus test result", "COVID-19 test results
and their accuracy"). The supplement's own captions ("Stimulus 1 (United States CDC)") are not
text that was shown. Word counts against the supplement's reading-time table (which lists 225,
443, 548 and 613 words for the US, UK, NZ and experimental texts) are asserted exactly, not
counting bullets or a dash standing alone (check_texts): every transcription has the word count
the authors printed.

THE DESIGN (asserted in check_assignment)
2 (result: positive, negative) x 5 (explanation: none, CDC, NHS, New Zealand Ministry of
Health, the authors' "experimental" rewrite of the NHS text) between people, ten arms.
  result: FL_108_DO, the Qualtrics randomiser's record (FL_111 or FL_112). Which is positive
    is fixed by the article's Table 4, whose cell counts are unequal: control-positive is
    156 and control-negative 200, and only FL_111 x control has 156 people. The authors'
    Test_result column agrees for every person.
  explanation: FL_109_DO (FL_136, FL_116, FL_115, FL_117, FL_211). Each explanation sat in its
    own block, whose question columns carry the block's name (Chance_COVIDcontrol,
    Chance_COVIDUS, Chance_COVIDUK, Chance_COVIDNZ, Chance_COVIDExp): each person's answers
    sit in exactly one block, the block the randomiser names. The authors' Test_wording
    column agrees for every person.
Every one of the ten cell counts equals Table 4.

WHAT EACH ROW SAYS (the condition)
  shared_context: the scenario sentence up to "and it is".
  each arm: "positive." or "negative.", then, for the four explanation arms, a blank line and
  the explanation, word-for-word. The control arm ends at the result.

WHO IS BUILT. All 1,744 people in the public file: the paper's analytic sample (Table 3;
Table 4 sums to 1,744). The article reports 2,049 sampled and 297 excluded for failing the
attention check (AttCheck is 5 for everyone in the file); that leaves 1,752, so 8 more were
removed without a stated reason. No raw export is deposited, so the 305 people outside the
file cannot be built; recorded, not recoverable.

OUTCOMES (the supplement's main-study measures table, in its order; asked of every arm)
  0 chance       predictive_value_estimate (the authors' merge of the five blocks'
                 Chance_COVID* columns, asserted equal): "What is your best guess as to the
                 percent chance that John actually had COVID-19 at the time of his test, given
                 his test result?" slider 0-100, ends "0% = John definitely didn't have
                 COVID-19" and "100% = John definitely did have COVID-19".
  1 quality      QoE_result_1: "How high or low do you think the quality of the evidence behind
                 John's test result is?" 0-100, "very low" to "very high".
  2 certainty    certainty_result_1: "To what extent do you think that the result from John's
                 test was certain or uncertain?" 0-100, "very uncertain" to "very certain".
  3-5 accurate, reliable, trustworthy  trustworth_result_1..3: "To what extent do you think
                 that John's test result was…" Accurate? / Reliable? / Trustworthy?, 1-7, "Not
                 at all" to "Very much". Column order from the authors' pilot script
                 (a = _1, r = _2, t = _3) and the order the supplement and preregistration list
                 them.
  6 isolate      Behaviour_1: 'Given John's test result, how much do you agree or disagree with
                 the statement that "John should now isolate himself from other people"?' 0-100,
                 "completely disagree" to "completely agree".
  7 communicators  producers_trustworth: "To what extent do you think the people who are
                 responsible for communicating the results of the COVID-19 swab tests are
                 trustworthy?" 1-7 (2 blank).
  8 policy       PCR_policy: "To what extent do you think policies and restrictions, such as
                 rules for being allowed to enter a country, should be based on the results of
                 a swab test?" 1-7 (3 blank).
  The supplement capitalises the 0-100 sliders' end labels in lower case; they are kept so.
  The three trust items (3-5) were shown in a random order, recorded in trustworth_result_DO
  (all six orders, 284-309 people each). Each item is its own row and no row cites another, so
  the order is not carried. No other order in this block is randomised in the file.

NOT BUILT (each recorded in considered_and_rejected)
  - Understanding_1/2/3 (ease, completeness, effort): asked in the four explanation arms only,
    about "the information above"; and their answer labels are not known: the supplement
    gives "None" to "A lot" for all three, the preregistration gives three different pairs.
  - Confidence_answer: "How sure or unsure are you about your answer above ...": about the
    person's own previous answer, which the row does not carry.
  - Reasons_behav: free text.
  - Everything else in the file belongs to the wider survey (trust in groups, risk, vaccine
    and government items, numeracy) and was asked of everyone before or after this block,
    unmanipulated.
  - The pilot (OSF folder "Pilot study data and code"): a separate sample (Prolific and
    Respondi, September 2020) with a different instrument: four explanation arms, a typed
    percentage instead of the slider, and other questions.

PERSONA (no question names the manipulation)
  - gender <- DemGen, asked first ("What is your gender?"): 1 Female, 2 Male. Codes fixed by
    Table 3 (Female 910, Male 834, matching DemGen 1 and 2 exactly) and by the team's April
    2020 questionnaire (Female (1), Male (2)).
  - age_band <- quota_age, asked first (the quota question): 1-6 = 18-24, 25-34, 35-44, 45-54,
    55-64, 65+. Fixed by Table 3's six counts, each equal to one code's count (194, 283, 319,
    362, 312, 274). The April questionnaire coded the same bands 1, 4-8, so its codes are not
    used. The typed DemAge (end of survey) is not used: 15 blank, one 757, and 26 that
    disagree with the person's own band.
  - education_level <- DemEdu, end of survey: Table 3's six labels, which match the April
    questionnaire's codes 1-5 and 9 and Table 3's counts (225, 325, 460, 528, 185, 19). Kept
    under its own name, as other recipes from this team's labels are not in the education
    crosswalk. Two blank.
  NOT persona (the codes cannot be read for this wave): ResidencyUK (codes 4-7, no label in
  any deposited document), Ethnicity (20 codes), Ethnic min, Politics, Social_status,
  DemHealthcare and stem. The April questionnaire labels some of these, but it is a different
  wave whose age codes already differ, so its labels are not carried over.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, and none were approved for this
build. Its four questions are answered from the files: the assignment is the two randomiser
columns (above, checked against Table 4 and the blocks); the persona is the three above; the
non-answers are blanks only (no code in any built column is a non-answer); and the texts hold
no questionnaire directives.

REFERENCE (tests/test_gen_osf_pvhba.py, from the BUILT rows): Table 4's ten cell counts;
Table 7's ten means of the isolation item (two decimals); Table 9's counts of answers of 0,
100 and 48-52 on the chance item in all ten cells; Table 5's means by result (chance, the
quality item rescaled to 1-7, the trustworthiness index, isolation); Table 6's trustworthiness
index and isolation means by explanation. The index is the authors' (the certainty slider
rescaled to 1-7, averaged with the three 1-7 items).
"""

from __future__ import annotations

import argparse
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_pvhba"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "Publication_PCR_cleaned_GR_Public.csv"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N = 1744

LICENCE = (
    "None stated: the OSF project pvhba has no licence (node_license empty; OSF API, read 18 "
    "Dec 2026). The article (BMJ Open 2021;11:e047731) and its supplement are CC BY; that "
    "covers the paper, not the data. A missing licence does not block a build (rich, 9 Nov 2026)."
)
PAPER = (
    'Recchia G, Schneider CR & Freeman ALJ, "How do the UK public interpret COVID-19 test '
    "results? Comparing the impact of official information about results and reliability used "
    'in the UK, USA and New Zealand: a randomised controlled trial", BMJ Open 11: e047731 '
    "(2021), doi:10.1136/bmjopen-2020-047731. Data and code: OSF pvhba."
)

# --- the texts -------------------------------------------------------------------------------
# The article's Methods quote the scenario; the full stop after the result word is ours.
SCENARIO = (
    "John has been feeling ill. Based on his symptoms alone, a knowledgeable doctor believes "
    "that John has a 50-50 chance of having COVID-19. John takes the COVID-19 (swab) test to "
    "see whether he currently has the virus, and it is"
)
RESULTS = {1: "positive", 0: "negative"}

# The supplement's four texts, word for word (straight apostrophes; bullets kept).
CDC = """\
COVID-19 Testing Overview

Two kinds of tests are available for COVID-19: viral tests and antibody tests.

• A viral test tells you if you have a current infection.
• An antibody test might tell you if you had a past infection.

Considerations for who should get tested

• People who have symptoms of COVID-19
• People who have had close contact (within 6 feet of an infected person for at least 15 \
minutes) with someone with confirmed COVID-19
• People who have been asked or referred to get testing by their healthcare provider, local \
or state health department

Not everyone needs to be tested. If you do get tested, you should self-quarantine/isolate at \
home pending test results and follow the advice of your health care provider or a public \
health professional.

How to get tested for current COVID-19 infection

• You can visit your state or local health department's website to look for the latest local \
information on testing.
• If you have symptoms of COVID-19 and want to get tested, call your healthcare provider first.

Results

• If you test positive, know what protective steps to take to prevent others from getting sick.
• If you test negative, you probably were not infected at the time your sample was collected. \
The test result only means that you did not have COVID-19 at the time of testing. Continue to \
take steps to protect yourself."""

_NHS_HEAD = """\
Your coronavirus test result

This information is about the swab test to check if you have coronavirus (COVID-19).

Getting your test result

You'll get a text or email when your result is ready.

Most people get their test results the day after taking the test. Some results might take \
longer, but you should get them in 72 hours.

There are 3 types of result you can get:"""

_NHS_STAY = """\
Stay at home

If you had a test because you had symptoms, you and anyone you live with must stay at home \
(self-isolate) until you get your result.

Anyone in your support bubble must also self-isolate until you get your result.

Negative test result

A negative result means the test did not find coronavirus."""

_NHS_POSITIVE_TAIL = """\
If your test is positive, you must self-isolate immediately.

• If you had a test because you had symptoms, keep self-isolating for at least 10 days from \
when your symptoms started.
• If you had a test but have not had symptoms, self-isolate for 10 days from when you had the \
test.

Anyone you live with, and anyone in your support bubble, must self-isolate for 14 days from \
when you start self-isolating.

Unclear, void, borderline or inconclusive test result

An unclear, void, borderline or inconclusive result means it's not possible to say if you had \
coronavirus when the test was done.

Get another coronavirus test as soon as possible if this happens.

If you had a test because you had symptoms, you must keep self-isolating and have another \
test within 5 days of your symptoms starting.

If you're not able to have another test in time, you must self-isolate for at least 10 days \
from when your symptoms started. Anyone you live with, and anyone in your support bubble, must \
self-isolate for 14 days.

If you had a test but have not had any symptoms, you do not need to self-isolate while you \
wait to get another test. People you live with, and anyone in your support bubble, do not \
need to self-isolate."""

NHS = f"""\
{_NHS_HEAD}
• negative
• positive
• unclear, void, borderline or inconclusive

{_NHS_STAY}

You do not need to self-isolate if your test is negative, as long as:
• everyone you live with who has symptoms tests negative
• everyone in your support bubble who has symptoms tests negative
• you were not told to self-isolate for 14 days
• you feel well – if you feel unwell, stay at home until you're feeling better
• If you have diarrhoea or you're being sick, stay at home until 48 hours after they've \
stopped.

If you're a health or care worker, check with your employer before going back to work.

Positive test result

A positive result means you had coronavirus when the test was done.

{_NHS_POSITIVE_TAIL}"""

NZ = """\
COVID-19 test results and their accuracy

Information about how COVID-19 test results are reported, why they are sometimes uncertain, \
and what they can and cannot tell us

How the results are reported

COVID-19 test results are reported as positive or negative. If the test result is:
• positive - the virus (its genes) was detected in the sample
• negative - the virus was not detected in the sample.

Sometimes the test result might be reported as a 'weak positive', which means a very small \
amount of virus is in the sample. This could mean the person was tested towards the end of the \
illness when the level of virus in their body was low.

The accuracy of test results

The viral test for COVID-19 is accurate when taken in ideal conditions. A recent laboratory \
study found that different COVID-19 testing kits correctly detected COVID-19 in samples more \
than 95% (and frequently 100%) of the time. When tests were done on samples without the virus, \
the tests correctly gave a negative result 96% of the time.

But it is important to remember that tests don't work as well in the real world. No viral \
test is 100% accurate. In real-world use, the viral test for COVID-19 is not 100% 'sensitive' \
(meaning able to correctly identify people with the disease all of the time). This means that \
if 100 people who have the disease are tested – some will have a negative result (i.e. a false \
negative result).

Reasons for a false negative test result could be because:
• the sample was taken at the wrong time (too early or too late)
• the swab did not pick up any pieces of the virus, or
• the sample of mucus (or liquid from the lungs) wasn't big enough.

This means that it is very important to isolate yourself if a health professional asks you \
to, even if your test result is negative.

The viral test for COVID-19 is much better at correctly identifying people who don't have \
COVID-19 (this is known as a higher 'specificity'). We expect very few (if any) false positive \
test results (a false positive being a positive test result for someone who does not have the \
disease).

What the test results can and cannot tell us

Even when we take the uncertainties of testing into account, the results can tell us a few \
things.

A positive test tells us that a person either has COVID-19 (whether they have symptoms, or \
not) or has had COVID-19 recently. We may not be able to distinguish whether the person is \
currently infectious or not so we will take a precautionary approach.

A positive test cannot tell us:
• if the person is currently infectious
• how ill the person is likely to become.

A negative test can tell us:
• the person was unlikely to be infectious at the time of the test.

A negative test cannot tell us:
• if the person was exposed to the virus or not
• if they are in the early stages of incubating the disease
• if they caught COVID-19 in the past
• if they were infectious in the past
• that they will not get COVID-19 in the future.

Note: if a person has a negative test result and they are at a higher risk of having \
COVID-19, they may be tested again."""

EXPERIMENTAL = f"""\
{_NHS_HEAD}
• negative - the virus was not detected in the sample.
• positive - the virus was detected in the sample.
• unclear, void, borderline or inconclusive - it was not possible to provide a result for \
your sample.

Based on data about the test procedure we use, we expect very few (if any) people being given \
a 'positive' test result if they do not have the disease.

Whilst data shows the test is even better at correctly identifying people who don't have \
COVID-19, there are other reasons why some people may be given a 'negative' result when they \
do actually have COVID-19, such as:
• the sample was taken at the wrong time (too early or too late)
• the swab did not pick up any pieces of the virus, or
• the sample of mucus (or liquid from the lungs) wasn't big enough.

This means that it is very important to follow the instructions below, even if your test \
result is negative.

{_NHS_STAY}

You do not need to self-isolate if your test is negative, unless:
• you have any symptoms – if you feel unwell, stay at home until you're feeling better
• someone you live with, or who is in your support bubble, has symptoms and has not yet been \
tested
• someone you live with, or who is in your support bubble, has tested positive
• you have been told to self-isolate for 14 days
• you have diarrhoea or you're being sick. If this is the case, stay at home until 48 hours \
after they've stopped.

If you're a health or care worker, check with your employer before going back to work.

Positive test result

A positive result means you almost certainly had coronavirus when the test was done.

{_NHS_POSITIVE_TAIL}"""

# code -> (factor level, Qualtrics block, the block's column suffix, text, words printed)
WORDINGS: dict[int, tuple[str, str, str, str, int | None]] = {
    0: ("none", "FL_136", "control", "", None),
    1: ("cdc", "FL_116", "US", CDC, 225),
    2: ("nhs", "FL_115", "UK", NHS, 443),
    3: ("nz_ministry_of_health", "FL_117", "NZ", NZ, 548),
    4: ("nhs_experimental", "FL_211", "Exp", EXPERIMENTAL, 613),
}
AUTHORS_WORDING = {0: "control", 1: "US", 2: "UK", 3: "NZ", 4: "expt"}
RESULT_BLOCK = {1: "FL_111", 0: "FL_112"}
# The article's Table 4: (wording, result) -> n. Unequal counts pin each block's meaning.
TABLE4 = {
    (0, 1): 156, (0, 0): 200, (1, 1): 165, (1, 0): 177, (2, 1): 165,
    (2, 0): 178, (3, 1): 186, (3, 0): 159, (4, 1): 200, (4, 0): 158,
}  # fmt: skip

# --- outcomes --------------------------------------------------------------------------------
TRUST_STEM = "To what extent do you think that John's test result was…"
OUTCOMES: list[dict[str, Any]] = [
    {
        "var": "chance",
        "src": "predictive_value_estimate",
        "question": "What is your best guess as to the percent chance that John actually had "
        "COVID-19 at the time of his test, given his test result?",
        "scale": (0, 100, "0% = John definitely didn't have COVID-19",
                  "100% = John definitely did have COVID-19"),
    },
    {
        "var": "quality",
        "src": "QoE_result_1",
        "question": "How high or low do you think the quality of the evidence behind John's "
        "test result is?",
        "scale": (0, 100, "very low", "very high"),
    },
    {
        "var": "certainty",
        "src": "certainty_result_1",
        "question": "To what extent do you think that the result from John's test was certain "
        "or uncertain?",
        "scale": (0, 100, "very uncertain", "very certain"),
    },
    {
        "var": "accurate",
        "src": "trustworth_result_1",
        "question": f"{TRUST_STEM} Accurate?",
        "scale": (1, 7, "Not at all", "Very much"),
    },
    {
        "var": "reliable",
        "src": "trustworth_result_2",
        "question": f"{TRUST_STEM} Reliable?",
        "scale": (1, 7, "Not at all", "Very much"),
    },
    {
        "var": "trustworthy",
        "src": "trustworth_result_3",
        "question": f"{TRUST_STEM} Trustworthy?",
        "scale": (1, 7, "Not at all", "Very much"),
    },
    {
        "var": "isolate",
        "src": "Behaviour_1",
        "question": "Given John's test result, how much do you agree or disagree with the "
        'statement that "John should now isolate himself from other people"?',
        "scale": (0, 100, "completely disagree", "completely agree"),
    },
    {
        "var": "communicators",
        "src": "producers_trustworth",
        "question": "To what extent do you think the people who are responsible for "
        "communicating the results of the COVID-19 swab tests are trustworthy?",
        "scale": (1, 7, "Not at all", "Very much"),
    },
    {
        "var": "policy",
        "src": "PCR_policy",
        "question": "To what extent do you think policies and restrictions, such as rules for "
        "being allowed to enter a country, should be based on the results of a swab test?",
        "scale": (1, 7, "Not at all", "Very much"),
    },
]  # fmt: skip

# --- persona ---------------------------------------------------------------------------------
GENDER = {1: "Female", 2: "Male"}
AGE_BAND = {1: "18-24", 2: "25-34", 3: "35-44", 4: "45-54", 5: "55-64", 6: "65+"}
EDUCATION = {
    1: "No formal education above age 16",
    2: "Professional or technical qualifications above age 16",
    3: "School education up to age 18",
    4: "Degree (Bachelors) or equivalent",
    5: "Degree (Masters) or other postgraduate qualification",
    9: "Doctorate",
}
# The article's Table 3, transcribed: label -> n. Each must equal one code's count.
TABLE3 = {
    "gender": {"Male": 834, "Female": 910},
    "age_band": {"18-24": 194, "25-34": 283, "35-44": 319, "45-54": 362, "55-64": 312,
                 "65+": 274},
    "education_level": {
        "No formal education above age 16": 225,
        "Professional or technical qualifications above age 16": 325,
        "School education up to age 18": 460,
        "Degree (Bachelors) or equivalent": 528,
        "Degree (Masters) or other postgraduate qualification": 185,
        "Doctorate": 19,
    },
}  # fmt: skip
PERSONA_SRC = {"gender": ("DemGen", GENDER), "age_band": ("quota_age", AGE_BAND),
               "education_level": ("DemEdu", EDUCATION)}  # fmt: skip


def arm_text(result: int, wording: int) -> str:
    text = WORDINGS[wording][3]
    head = f"{RESULTS[result]}."
    return f"{head}\n\n{text}" if text else head


def check_texts() -> None:
    """Each text's word count equals the supplement's (bullets and lone dashes not words)."""
    for _, _, _, text, printed in WORDINGS.values():
        if printed is None:
            continue
        words = [w for w in text.split() if w not in {"•", "–"}]
        assert len(words) == printed, (len(words), printed)


# --- the data --------------------------------------------------------------------------------
@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW / DATA)
    assert len(d) == N and d["Unnamed: 0"].is_unique
    assert (d["Progress"] == 100).all() and (d["Finished"] == 1).all()
    assert (d["AttCheck"] == 5).all()
    return d


def check_assignment() -> pd.DataFrame:
    d = raw()
    result = d["FL_108_DO"].map({v: k for k, v in RESULT_BLOCK.items()})
    wording = d["FL_109_DO"].map({v[1]: k for k, v in WORDINGS.items()})
    assert result.notna().all() and wording.notna().all()
    # The authors' own coding agrees for every person.
    assert (result.map(RESULTS) == d["Test_result"]).all()
    assert (wording.map(AUTHORS_WORDING) == d["Test_wording"]).all()
    # Each person answered in exactly the block the randomiser names, and no other.
    for code, (_, _, suffix, _, _) in WORDINGS.items():
        here = wording.eq(code)
        assert d.loc[here, f"Chance_COVID{suffix}"].notna().all(), suffix
        assert d.loc[~here, f"Chance_COVID{suffix}"].isna().all(), suffix
        assert (
            d.loc[here, f"Chance_COVID{suffix}"].eq(d.loc[here, "predictive_value_estimate"]).all()
        )
    cells = pd.crosstab(wording, result).stack().to_dict()
    assert cells == TABLE4, cells
    return pd.DataFrame({"result": result.astype(int), "wording": wording.astype(int)})


def prep() -> pd.DataFrame:
    check_texts()
    d = raw()
    out = pd.DataFrame({"pid": "r" + d["Unnamed: 0"].astype(str)})
    out = pd.concat([out, check_assignment()], axis=1)
    for o in OUTCOMES:
        v = d[o["src"]]
        lo, hi = o["scale"][0], o["scale"][1]
        assert v.dropna().between(lo, hi).all() and (v.dropna() % 1 == 0).all(), o["var"]
        out[o["var"]] = v.astype("Int64")
    for field, (src, labels) in PERSONA_SRC.items():
        v = d[src]
        assert set(v.dropna().astype(int)) == set(labels), field
        out[field] = v.map(labels)
        assert out[field].value_counts().to_dict() == TABLE3[field], field
    return out


# --- the recipe ------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = []
    for wording, (level, *_rest) in WORDINGS.items():
        for result in (1, 0):
            arms.append(
                {
                    "raw_values": {"result": result, "wording": wording},
                    "condition_num": 2 * wording + (1 - result),
                    "factors": {"result": RESULTS[result], "explanation": level},
                    "text": arm_text(result, wording),
                }
            )
    rejected = {
        "Understanding_1/2/3": "ease, completeness and effort of understanding 'the information "
        "above': asked in the four explanation arms only, and their answer labels are not "
        "known (the supplement and the preregistration disagree)",
        "Confidence_answer": "'How sure or unsure are you about your answer above ...': about "
        "the person's own previous answer, which the row does not carry",
        "Reasons_behav": "free text",
        "pilot": "the pilot (OSF folder 'Pilot study data and code') is a separate sample with "
        "a different instrument: four explanation arms, a typed percentage, other questions",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_pvhba.py; every judgement is in its docstring.

Winton Centre for Risk and Evidence Communication, University of Cambridge. Respondi panel,
UK adults quota-sampled on gender and age, 29 October to 2 November 2020. 1,744 people: the
paper's analytic sample, the only file deposited (2,049 sampled; 297 failed the attention check;
8 more removed without a stated reason; no raw export).

THE EXPERIMENT. A scenario ("John has been feeling ill ... and it is positive/negative", the
result word in bold), then either nothing more or one of four explanations of COVID-19 test
results: the US CDC's, the NHS's, New Zealand's Ministry of Health's (all copied by the authors
from the public websites in September 2020, with anything naming the source removed) or the
authors' rewrite of the NHS text that adds what a positive or negative result can and cannot
show. 2 x 5 between people.

WORDS. No fielded questionnaire is deposited. The article says the supplement shows "the full
texts given to participants"; its four texts are transcribed word-for-word, with their own
headings and bullets. The scenario sentence is the article's Methods quote. OURS: the full stop
after the result word and the paragraph breaks. Kept as printed: the CDC text's "6 feet" and
"state health department".

ASSIGNMENT. The two Qualtrics randomisers (FL_108_DO result, FL_109_DO explanation). Checked:
the authors' Test_result and Test_wording agree for every person; each person's answers sit in
the explanation block the randomiser names; all ten cell counts equal the article's Table 4.

OUTCOMES. The supplement's main-study measures, in order, asked in every arm: the chance John
had COVID-19 (slider 0-100), the quality of the evidence and the certainty of the result
(0-100), whether the result was accurate, reliable, trustworthy (1-7), agreement that John
should now isolate (0-100), trust in the people who communicate the results and support for
basing policies on the test (1-7). Not built: the understanding items (explanation arms only,
labels unknown), confidence in one's own previous answer, the free-text reasons.

PERSONA. Gender and age band (asked first, the quota questions) and education (end of
survey). Codes fixed by the article's Table 3, whose counts match the codes one for one, and by
the team's April 2020 questionnaire for gender and education. Region, ethnicity, politics and
the other end-of-survey items are not built: no deposited document labels their codes for this
wave.

Checked against the article from the built rows (tests/test_gen_osf_pvhba.py): Table 4's
cells, Table 7's isolation means, Table 9's counts of 0, 100 and 48-52 answers, Tables 5 and
6's means."""
    outcomes = []
    for i, o in enumerate(OUTCOMES):
        lo, hi, lo_lab, hi_lab = o["scale"]
        out: dict[str, Any] = {
            "var": o["var"],
            "task_num": i,
            "question": o["question"],
            "scale": {"min": lo, "max": hi, "min_label": lo_lab, "max_label": hi_lab},
        }
        if hi == 7:
            out["response_recode"] = {k: k for k in range(1, 8)}
        outcomes.append(out)
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": (
            "A COVID-19 test result, positive or negative, with no explanation or one of four "
            "official explanations of what a result means (US CDC, NHS, New Zealand, or an NHS "
            "rewrite): the chance John has COVID-19, trust in the result, and whether he should "
            "isolate (Respondi, UK, October-November 2020)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["result", "wording"],
            "shared_context": SCENARIO,
            "factors": ["result", "explanation"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 101)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_SRC},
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
