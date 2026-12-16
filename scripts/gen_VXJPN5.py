#!/usr/bin/env python3
"""Write recipes/VXJPN5_{q2,ccbe,cace}.yaml: three climate-policy experiments, UK YouGov 2019.

    uv run python scripts/gen_VXJPN5.py --prep    # check the files and write the coded files
    uv run python scripts/gen_VXJPN5.py           # write the three recipes
    uv run python scripts/gen_VXJPN5.py --check   # exit 1 if a recipe differs

Bechtel MM, Scheve KF & van Lieshout E, "Constant carbon pricing increases support for
climate action compared to ramping up costs over time", Nature Climate Change (2020).
Harvard Dataverse doi:10.7910/DVN/VXJPN5 (CC0 1.0, version 2, released 14 Nov 2023). The
same UK survey's CACE experiment is the subject of Bechtel, Scheve & van Lieshout,
"Improving public support for climate action through multilateralism", Nature
Communications (2022), Harvard Dataverse doi:10.7910/DVN/GCNO77 (CC0 1.0), whose code and
figures are the answer key below. YouGov, STAN0125_UK, 2,000 UK adults, 31 March to 4
April 2019 (starttime, endtime). UK only here; the US, German and French surveys are not
built.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/VXJPN5/, gitignored)
  STAN0125_UK.docx  YouGov's FIELDED UK questionnaire (the deposit's 02 UK folder). The
        authority on every word below. Read here from its word/document.xml.
  UK_OUTPUT.orig    the deposit's STAN0125_UK_OUTPUT.dta (Stata 113), 2,000 rows, one per
        respondent, all consented.
  UK.codebook.txt   YouGov's codebook, an interim delivery (1,594 interviews), used only for
        the answer scales' endpoint labels, which the docx does not print (below).
  uk_prep_import.do the authors' UK cleaning do-file.
  extra/            the deposit's US questionnaire and the German and French translations,
        read to settle how the pipes are filled (below).
  ncomms/           from GCNO77: 01 multilateralism experiment.do, SuppFig2.pdf, and
        pooled_touse.dta (the authors' analysis file, all four countries).
  screenshots/      an earlier US design (December 2018); read for the screen layout only.

THE SURVEY, in fielded order (the docx's modules): Q1a-Q1b (satisfaction), the Q2
experiment, Q4 (cost paths over time, shown as FIGURES), Q5 (free text), the 8-task cost-path
conjoint, the CCBE experiment, time and risk preferences, choice tasks, reciprocity and
gift games, an attention check, the CACE experiment, a water-pipe choice, global-warming
beliefs, party, left-right, political knowledge, and the demographics. Every persona field
below was asked AFTER all three experiments.

THE PIPES (the only words not printed in the docx)
  $country_sub = "the United Kingdom". The docx asks "Are you a citizen of $country_sub?"
        and gives that question's label as "Are you a citizen of [France, Germany, the
        United Kingdom]?": the instrument's own list of the pipe's values (asserted).
  $Q2_country = "the United Kingdom". A separate pipe whose UK value is NOT printed
        anywhere. Read as $country_sub's value because (a) the template needs the article
        inside the pipe ("Suppose $Q2_country is considering"), (b) in the US survey both
        pipes render "the United States" (screenshot 64, Q2; screenshot 63, CCBE), and (c)
        the French template puts its article outside both pipes ("la $Q2_country", "en
        $country_sub"), consistent with one country string serving both. THE RISKIEST
        JUDGEMENT OF THE BUILD: "the UK" cannot be excluded from the files.
  $Q2_cost, $CCBECost_sub = "£15" or "£60". The assignment questions' labels list each
        cost as "FR/GE/UK/US" ("Climate cost distribution Cost (FR/GE/UK/US) presented to
        respondent:"), e.g. "€28/€39/£15/$53": the UK value is the third (asserted). The US
        screens print the value bare ("$107 more per month"); the German and French
        templates put "etwa" / "environ" (about) OUTSIDE $CCBECost_sub, and the UK template
        has no "about", so the UK value is the bare amount.
  $CCBE_degree, $CCBE_year: the assignment questions' own labels ("most", "some", "few",
        "very few"; "2030", "2040", "2050").
  $CCBE_txt2 (the CCBE question): "Do you approve or disapprove of the United Kingdom
        implementing those policies?". The deposit's variable label for CCBE (the .dta
        and the codebook) is "Do you approve or disapprove of the COUNTRY implementing
        those policies?", and the US screen (screenshot 63) renders it "...of the United
        States implementing those policies?" (COUNTRY = "United States" after "the"). The
        UK form follows with "United Kingdom"; the same caveat as $Q2_country applies.
  $CACE_who: the assignment question's labels, "decides" / "and other major countries
        decide" (asserted).
  $CACE_sub (the consequences grid's stem): four full sentences, the assignment
        question's labels, one per respondent (CACE_sub, a value fill). The authors'
        `polappfirst` (= CACE_block 1) shows the "In addition, ..." stems went to those
        asked the approval question FIRST (asserted).

ANSWER SCALES. The docx prints the 1-10 grids' columns as bare numbers. The endpoint words
are YouGov's value labels (codebook and .dta): 1 "Strongly approve", 10 "Strongly
disapprove", for Q2, CCBE and CACE1 alike; the US screens show the endpoints printed beside
the grid in exactly this way (screenshots 63, 64). The codes are kept as fielded (1 =
approve); the authors reverse them (treatysupport, ctaxapprove). The docx's 8 "Skipped" / 9
"Not Asked" are YouGov's generic codes; every grid was HARD required and the data's 8s and
9s are scale points (all 2,000 answered every outcome built; asserted).

EXPERIMENT q2 (the Q2 page). CCD_treatment (cost: 1 = £15, 3 = £60; codes 2 and 4 were
US-only) x CCD_treatment2 (1 "Ability to pay condition", 2 "NOT Ability to pay condition", 3
Control): six arms. The page prints both preface sentences with no show-if; which is which
is read from the labels: "these costs would be substantially higher for richer households
and substantially lower for poorer households" is the ability-to-pay sentence, "these costs
would be higher relative to income for poorer households and lower relative to income for
richer households" the other; Control sees neither. Outcome: Q2.

EXPERIMENT ccbe (the CCBE page). CCBE_cost (1 £15, 2 £60) x CCBE_degree (1 most, 2 some, 3
few, 4 very few) x CCBE_year (1 2030, 2 2040, 3 2050): 24 arms, both paragraphs
word-for-word with the pipes filled. Outcome: CCBE.

EXPERIMENT cace (the CACE1 and CACE2 pages, which print the same paragraphs). CACE_who (1
unilateral "decides", 2 multilateral "and other major countries decide") x CACE_treatment (3
Control: no further sentence; 1 "Effectiveness Low": "Most experts think this will avoid a
few of ..."; 2 "Effectiveness High": "... avoid most of ..."): six arms. Outcomes: CACE1
(approval, task 0) and the seven Yes/No consequence items CACE2_1..7 (tasks 1-7), each
"<stem>\\n<item>", the stem a value fill from CACE_sub. CACE_block (which page came first)
is not a factor: it changes no words of the condition. The label's "In addition," on the
approval-first stems is DROPPED (decided 16 Dec 2026, CONVENTIONS "Sequence signposting"): it
points to the approval page, which these rows do not contain, so every stem reads "If these
policies ..." and the two blocks render identically.

NOT BUILT. Q4 (cost paths shown only as figures, the paper's main outcome) and Q5; the
8-task conjoint (its UK row labels are piped from fields not in the deposit, and the
screenshots are an earlier US design); TPS, RAS, the choice tasks, reciprocity, gift games,
water pipe (not experiments with a stimulus we can render, or outside scope); Q1a-Q1b and
PI_* (attitudes, in the outcomes' domain); the attention check.

PERSONA (all asked at the end of the survey, after the three experiments):
  - gender <- DEMO_gender ("What gender are you?": Male, Female);
  - region <- DEMO_region_uk and DEMO_region_england: England's nine regions as answered,
    and Scotland, Wales, Northern Ireland from the part of the UK (the canonical names);
  - year_of_birth <- DEMO_AGE ("In what year were you born?"), as answered; no age is
    computed, since the birthday is unknown (the authors' age is 2018 minus birth year);
  - education <- DEMO_educ, YouGov's 18 qualifications (the crosswalk's uk_yougov_18);
    "Don't know" and "Prefer not to say" blank;
  - income <- DEMO_faminc, gross household (uk_yougov_15); "Don't know", "Prefer not to
    answer" blank;
  - marital_status_detail <- DEMO_marstat (its six labels, no crosswalk scheme has them);
  - employment_status <- DEMO_employ (twelve labels; "Don't know" and "None of these"
    blank, the second because it names no situation);
  - number_of_children <- DEMO_children ("How many children have you had?"), as typed;
  - KEPT under rich's ruling of 16 Dec 2026 (political, asked after non-party stimuli):
    feels_closer_to_a_party <- PTY_9_1 (Yes, No) and party_id <- PTY_9_2 for those who said
    Yes ("Other (open ...)" written "Other"); left_right_self_placement <- LRSP_11 (codes
    1-11 are the screen's 0-10), "5 on a scale from 0 (left) to 10 (right)";
    general_election_vote_2017 <- DEMO_lastvote ("Other (open ...)" written "Other", "Did
    not vote" kept). None of the three stimuli names a party, a politician or an ideology;
    all three are standing dispositions unlikely to move with a policy vignette, and the
    authors use them as fixed covariates (pid_*, ideo_*, vote_*). The case against: they
    are post-treatment, and climate policy is partisan in the UK. Removing them is one line
    in PERSONA here.
  LEFT OUT: citizenship (DEMO_citizen*), political knowledge (PK_ForDex_uk), global warming
    beliefs (PI_*: the outcomes' domain).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its
questions are answered from the files: the assignments are the docx's own assignment
questions (CCD_treatment, CCD_treatment2, CCBE_cost/degree/year, CACE_treatment/who/sub);
the persona is the demographics above; the non-answers are the labels blanked above.

ANSWER KEY (tests/test_gen_VXJPN5.py, from the BUILT rows):
  - CACE1: the six UK bars of the authors' Supplementary Fig. 2a (NComms 2022), the weighted
    share approving (CACE1 <= 5, i.e. ctaxapprove > 5) by multilateralism and
    effectiveness: Control 0.60 / 0.70, High 0.63 / 0.73, Low 0.63 / 0.60 (unilateral /
    multilateral), as printed in SuppFig2.pdf;
  - every built row against the authors' own coded variables in pooled_touse.dta (their
    independent build of the same survey): Q2 against treatysupport, infotreaty and
    D_coststreaty; CCBE against Dcost_high, Dbenefits_* and Dcosts_year_*; CACE against
    Dmult, cace_info, cace_disapproval, polappfirst and the seven consequence dummies.
The NCC paper's own analysis files (03-01, 03-02) are restricted on Dataverse (403) and
analyse Q4 and the conjoint, which are not built; no published number covers Q2 or CCBE.
"""

from __future__ import annotations

import argparse
import html
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "VXJPN5"
RAW = REPO / "data" / "raw" / STUDY_ID
DOCX = RAW / "STAN0125_UK.docx"
DTA = RAW / "UK_OUTPUT.orig"
CODEBOOK = RAW / "UK.codebook.txt"
EXPERIMENTS = ("q2", "ccbe", "cace")
N = 2000


def data_file(exp: str) -> str:
    return f"{STUDY_ID}_{exp}.csv"


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{exp}.yaml"


# --- the pipes ----------------------------------------------------------------------------
COUNTRY = "the United Kingdom"  # $country_sub (asserted) and $Q2_country (inferred)
COST_HEADER = "Climate cost distribution Cost (FR/GE/UK/US) presented to respondent:"
UK_POSITION = 2  # FR/GE/UK/US

# --- the words (the docx, word-for-word after typography; asserted in check_docx) ---------
Q2_P1 = (
    "As you probably know, many experts say that countries should take action to address "
    "global warming."
)
Q2_P2 = (
    "Suppose $Q2_country is considering joining an international agreement to reduce "
    "greenhouse gas emissions. Implementing the agreement would mean that each household "
    "would have to pay on average $Q2_cost more per month through, for example, higher "
    "energy prices."
)
Q2_ABILITY = (
    "However, these costs would be substantially higher for richer households and "
    "substantially lower for poorer households."
)
Q2_NOT_ABILITY = (
    "However, these costs would be higher relative to income for poorer households and "
    "lower relative to income for richer households."
)
Q2_QUESTION = (
    "Generally speaking, do you approve or disapprove of $Q2_country joining such an agreement?"
)

CCBE_P1 = (
    "Experts suggest that $country_sub and other major economies should reduce greenhouse "
    "gas emissions today and over the coming years at a level that would raise energy "
    "prices in $country_sub by $CCBECost_sub per month and household."
)
CCBE_P2 = (
    "Suppose that this would avoid $CCBE_degree of the economically and environmentally "
    "damaging consequences of climate change by $CCBE_year."
)
CCBE_LABEL = "Do you approve or disapprove of the COUNTRY implementing those policies?"
CCBE_QUESTION = f"Do you approve or disapprove of {COUNTRY} implementing those policies?"

CACE_P1 = (
    "Suppose $country_sub $CACE_who to implement a carbon tax, which is an additional tax on "
    "the CO2 content of fuels, to address climate change."
)
CACE_LOW = (
    "Most experts think this will avoid a few of the economically and environmentally "
    "damaging consequences of climate change."
)
CACE_HIGH = (
    "Most experts think this will avoid most of the economically and environmentally "
    "damaging consequences of climate change."
)
CACE1_QUESTION = (
    "Generally speaking, do you approve or disapprove of $country_sub implementing such policies?"
)
CACE2_ITEMS = [
    "Provide better life for children and grand children",
    "Help with distributing the costs of climate change more fairly",
    "Save many plant and animal species from extinction",
    "Improve people's health",
    "Lead to more government regulation",
    "Cause energy prices to rise",
    "Cost jobs and harm the economy",
]
# CACE_sub code -> (fill key, stem). The docx's labels after typography; asserted.
IN_ADDITION = "In addition, if "


def shown_stem(label: str) -> str:
    """The stem as a row shows it: the label without "In addition," (sequence signposting)."""
    return "If " + label[len(IN_ADDITION) :] if label.startswith(IN_ADDITION) else label


CACE_SUB: dict[int, tuple[str, str]] = {
    1: (
        "approval_first_unilateral",
        "In addition, if these policies are implemented by the United Kingdom, which of the "
        "following statements below do you think are true? Will this...",
    ),
    2: (
        "approval_first_multilateral",
        "In addition, if these policies are implemented by the United Kingdom and other "
        "major economies, which of the following statements below do you think are true? "
        "Will this ...",
    ),
    3: (
        "consequences_first_unilateral",
        "If these policies are implemented by the United Kingdom, which of the following "
        "statements below do you think are true? Will this...",
    ),
    4: (
        "consequences_first_multilateral",
        "If these policies are implemented by the United Kingdom and other major economies, "
        "which of the following statements below do you think are true? Will this ...",
    ),
}

APPROVE_SCALE = {
    "min": 1,
    "max": 10,
    "min_label": "Strongly approve",
    "max_label": "Strongly disapprove",
}
YES_NO_SCALE = {"min": 1, "max": 2, "min_label": "Yes", "max_label": "No"}

# --- persona ------------------------------------------------------------------------------
ENGLAND_REGIONS = {
    1: "East Midlands", 2: "East of England", 3: "London", 4: "North East", 5: "North West",
    6: "South East", 7: "South West", 8: "West Midlands", 9: "Yorkshire and the Humber",
}  # fmt: skip
UK_PARTS = {2: "Northern Ireland", 3: "Scotland", 4: "Wales"}  # 1 England: its region
EDUCATION = [
    "No formal qualifications",
    "Youth training certificate/skillseekers",
    "Recognised trade apprenticeship completed",
    "Clerical and commercial",
    "City & Guilds certificate",
    "City & Guilds certificate - advanced",
    "ONC",
    "CSE grades 2-5",
    "CSE grade 1, GCE O level, GCSE, School Certificate",
    "Scottish Ordinary/ Lower Certificate",
    "GCE A level or Higher Certificate",
    "Scottish Higher Certificate",
    "Nursing qualification (e.g. SEN, SRN, SCM, RGN)",
    "Teaching qualification (not degree)",
    "University diploma",
    "University or CNAA first degree (e.g. BA, B.Sc, B.Ed)",
    "University or CNAA higher degree (e.g. M.Sc, Ph.D)",
    "Other technical, professional or higher qualification",
    "Don't know",
    "Prefer not to say",
]
INCOME = [
    "under £5,000 per year", "£5,000 to £9,999 per year", "£10,000 to £14,999 per year",
    "£15,000 to £19,999 per year", "£20,000 to £24,999 per year", "£25,000 to £29,999 per year",
    "£30,000 to £34,999 per year", "£35,000 to £39,999 per year", "£40,000 to £44,999 per year",
    "£45,000 to £49,999 per year", "£50,000 to £59,999 per year", "£60,000 to £69,999 per year",
    "£70,000 to £99,999 per year", "£100,000 to £149,999 per year", "£150,000 and over",
    "Don't know", "Prefer not to answer",
]  # fmt: skip
MARITAL = [
    "Married, living with spouse", "Separated", "Divorced", "Widowed",
    "Single, never married", "Domestic partnership",
]  # fmt: skip
EMPLOYMENT = [
    "In paid work (or away temporarily) (employee, self-employed, working for your family "
    "business)",
    "In education, (not paid for by employer) even if on vacation",
    "Unemployed and actively looking for a job",
    "Unemployed, actively searching for a job",
    "Unemployed, wanting a job but not actively looking for a job",
    "Permanently sick or disabled",
    "Retired",
    "In community service",
    "In military service",
    "Doing housework, looking after children or other persons",
    "Don't know",
    "None of these",
]
PARTIES = {
    1: "Conservatives", 2: "Labour Party", 3: "Liberal Democrats",
    4: "Scottish National Party", 5: "Democratic Unionist Party", 6: "Sinn Féin",
    7: "Plaid Cymru", 8: "Green Party", 98: "Other",
}  # fmt: skip
OTHER_OPEN = {
    "PI9_2_UK": "Other (open [PI9_2_UK_t])",
    "lastvote_uk": "Other (open [lastvote_uk_t])",
}
BLANK_LABELS = {"Don't know", "Prefer not to say", "Prefer not to answer", "None of these"}

PERSONA_FIELDS = [
    "gender",
    "region",
    "year_of_birth",
    "education",
    "income",
    "marital_status_detail",
    "employment_status",
    "number_of_children",
    "feels_closer_to_a_party",
    "party_id",
    "left_right_self_placement",
    "general_election_vote_2017",
]


# --- reading the instrument ---------------------------------------------------------------
def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "…": "...", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"[ \t]+", " ", s).strip()


def plain(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s)
    return norm(html.unescape(s).replace("&nbsp;", " "))


@cache
def docx_lines() -> list[str]:
    """The docx's paragraphs, in order, as text (tabs kept as spaces), typography normalised."""
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
    xml = xml.replace("<w:tab/>", " ")
    out = []
    for para in xml.split("</w:p>"):
        text = html.unescape(re.sub(r"<[^>]+>", "", para))
        # Table-of-contents field codes (TC ...) sit in front of some question tags.
        text = re.sub(r"^TC \S+ \\\\l \d \\\\f a", "", text)
        text = re.sub(r"^TC \S+ \\l \d \\f a", "", text)
        out.append(norm(text))
    return [t for t in out if t]


def page_html(page: str) -> list[str]:
    """The HTML paragraphs printed under `Page: <page>`, before its first question tag."""
    lines = docx_lines()
    i = lines.index(f"Page: {page}")
    out = []
    for line in lines[i + 1 :]:
        if re.match(r"^[A-Za-z0-9_]+- (required|Show)", line) or line.startswith("Page:"):
            break
        out.append(line)
    return out


def question(tag: str) -> tuple[str, dict[int, str]]:
    """A single-choice or grid question's text and its options {code: label}."""
    lines = docx_lines()
    i = next(k for k, t in enumerate(lines) if re.match(rf"^{re.escape(tag)}- ", t))
    text = lines[i + 2]
    opts: dict[int, str] = {}
    k = i + 3
    while k < len(lines) and not re.match(r"^(Page:|end module|Module:)", lines[k]):
        if re.fullmatch(r"\d+", lines[k]):
            j = k + 1
            while j < len(lines) and lines[j] in {"○", "□"}:
                j += 1
            opts.setdefault(int(lines[k]), lines[j])
            k = j
        k += 1
    return text, opts


def cost_labels(tag: str) -> dict[int, str]:
    """An assignment question's cost codes -> the UK amount (third of FR/GE/UK/US)."""
    _, opts = question(tag)
    out = {}
    for code, label in opts.items():
        if "/" in label:
            parts = label.split("/")
            assert len(parts) == 4 and parts[UK_POSITION].startswith("£"), label
            out[code] = parts[UK_POSITION]
    return out


def check_docx() -> None:
    """Every word the rows carry, and every pipe value, from the fielded questionnaire."""
    lines = docx_lines()
    # $country_sub's values, the instrument's own list.
    i = lines.index("Are you a citizen of $country_sub?")
    assert (
        lines[i + 1 : i + 40].count(
            "varlabel Are you a citizen of [France, Germany, the United Kingdom]?"
        )
        == 1
    )
    # The cost pipes: header and the UK amounts.
    assert COST_HEADER in lines
    assert cost_labels("CCD_treatment") == {1: "£15", 2: "£30", 3: "£60", 4: "£75"}
    assert cost_labels("CCBE_cost") == {1: "£15", 2: "£60"}
    # Q2 page: the two paragraphs, then the two prefaces, as printed.
    q2 = page_html("Q2_page")
    assert [plain(x) for x in q2] == [f"{Q2_P1} {Q2_P2}", Q2_ABILITY, Q2_NOT_ABILITY], q2
    assert question("Q2_grid")[0] == Q2_QUESTION
    _, t2 = question("CCD_treatment2")
    assert [t2[c] for c in (1, 2, 3)] == [
        "Treatment 1: Ability to pay condition",
        "Treatment 2: NOT Ability to pay condition",
        "Control",
    ]
    # CCBE page.
    assert [plain(x) for x in page_html("CCBE_page")] == [f"{CCBE_P1} {CCBE_P2}"]
    assert question("CCBE_grid")[0] == "$CCBE_txt2"
    assert {k: v for k, v in question("CCBE_degree")[1].items() if k < 8} == DEGREES
    assert {k: v for k, v in question("CCBE_year")[1].items() if k < 8} == YEARS
    # CACE pages: both print the same three paragraphs.
    for page in ("CACE1_page", "CACE2_page"):
        assert [plain(x) for x in page_html(page)] == [CACE_P1, CACE_LOW, CACE_HIGH], page
    assert question("CACE1_grid")[0] == CACE1_QUESTION
    assert question("CACE2_grid")[0] == "$CACE_sub"
    assert {k: v for k, v in question("CACE_who")[1].items() if k < 8} == WHO
    _, tr = question("CACE_treatment")
    assert [tr[c] for c in (3, 1, 2)] == [
        "Control: No further information",
        "Treatment 1: Effectiveness Low Treatment",
        "Treatment 2: Effectiveness High Treatment",
    ]
    _, sub = question("CACE_sub")
    assert {k: v for k, v in sub.items() if k < 8} == {k: s for k, (_, s) in CACE_SUB.items()}
    i = lines.index("CACE2_grid- required")
    rows = [lines[lines.index(f"CACE2_{k}- required", i) + 1] for k in range(1, 8)]
    assert rows == CACE2_ITEMS, rows
    # Persona option lists, in order.
    for tag, want in [
        ("educ_uk", EDUCATION),
        ("income_uk", INCOME),
        ("marstat_16", MARITAL),
        ("employ_17", EMPLOYMENT),
    ]:
        got = [v for _, v in sorted(question(tag)[1].items()) if v not in SKIP_LABELS]
        assert got == want, (tag, got)
    for tag in ("PI9_2_UK", "lastvote_uk"):
        got = {k: v for k, v in question(tag)[1].items() if v not in SKIP_LABELS}
        want = {k: (OTHER_OPEN[tag] if k == 98 else v) for k, v in PARTIES.items()}
        if tag == "lastvote_uk":
            want[99] = "Did not vote"
        assert got == want, (tag, got)
    assert question("gender_13")[1][1] == "Male" and question("gender_13")[1][2] == "Female"
    assert question("LRSP_11_grid")[0] == (
        'In politics people sometimes talk of "left" and "right". Where would you place '
        "yourself on this scale, where 0 means the left and 10 means the right?"
    )


SKIP_LABELS = {"Skipped", "Not Asked", "Not randomized"}
DEGREES = {1: "most", 2: "some", 3: "few", 4: "very few"}
YEARS = {1: "2030", 2: "2040", 3: "2050"}
WHO = {1: "decides", 2: "and other major countries decide"}


def check_codebook() -> None:
    """The endpoint labels of the three 1-10 grids (YouGov's value labels)."""
    text = CODEBOOK.read_text()
    for var in ("Q2", "CCBE", "CACE1"):
        block = text.split(f"Name:          {var}\n", 1)[1].split("=====", 1)[0]
        assert re.search(r"\s1\s+1-Strongly approve\n", block), var
        assert re.search(r"\s10\s+10-Strongly disapprove\n", block), var


# --- reading the deposit ------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    df = pd.io.stata.StataReader(str(DTA)).read(convert_categoricals=False)
    return df


@cache
def variable_labels() -> dict[str, str]:
    reader = pd.io.stata.StataReader(str(DTA))
    reader.read()
    return dict(reader.variable_labels())


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N and df["caseid"].nunique() == N and (df["consent"] == 1).all()
    assert variable_labels()["CCBE"] == CCBE_LABEL
    assert set(df["CCD_treatment"]) == {1, 3} and set(df["CCD_treatment2"]) == {1, 2, 3}
    assert set(df["CCBE_cost"]) == {1, 2} and set(df["CCBE_degree"]) == set(DEGREES)
    assert set(df["CCBE_year"]) == set(YEARS)
    assert set(df["CACE_treatment"]) == {1, 2, 3} and set(df["CACE_who"]) == set(WHO)
    # CACE_sub is (block, who): block 1 got the "In addition" stems.
    want_sub = (df["CACE_block"] - 1) * 2 + df["CACE_who"]
    assert (df["CACE_sub"] == want_sub).all()
    for var in ("Q2", "CCBE", "CACE1"):
        assert set(df[var]) <= set(range(1, 11)) and df[var].notna().all(), var
    for k in range(1, 8):
        assert set(df[f"CACE2_{k}"]) == {1, 2}, k
    assert set(df["DEMO_gender"]) == {1, 2}
    assert set(df["DEMO_region_uk"]) <= {1, 2, 3, 4}
    eng = df["DEMO_region_uk"] == 1
    assert set(df.loc[eng, "DEMO_region_england"]) == set(ENGLAND_REGIONS)
    assert (df.loc[~eng, "DEMO_region_england"] == 99).all()
    assert set(df["DEMO_educ"]) <= set(range(1, 21))
    assert set(df["DEMO_faminc"]) <= set(range(1, 18))
    assert set(df["DEMO_marstat"]) <= set(range(1, 7))
    assert set(df["DEMO_employ"]) <= set(range(1, 13))
    assert set(df["PTY_9_1"]) == {1, 2}
    assert (df.loc[df["PTY_9_1"] == 2, "PTY_9_2"] == 999).all()
    assert set(df.loc[df["PTY_9_1"] == 1, "PTY_9_2"]) <= set(PARTIES)
    assert set(df["DEMO_lastvote"]) <= set(PARTIES) | {99}
    assert set(df["LRSP_11"]) <= set(range(1, 12))
    assert df["DEMO_AGE"].between(1900, 2001).all()
    assert df["DEMO_children"].between(0, 20).all()


def label(labels: list[str], code: float) -> str | None:
    text = labels[int(code) - 1]
    return None if text in BLANK_LABELS else text


def persona(df: pd.DataFrame) -> pd.DataFrame:
    out = pd.DataFrame(index=df.index)
    out["gender"] = df["DEMO_gender"].map({1: "Male", 2: "Female"})
    out["region"] = [
        ENGLAND_REGIONS[int(e)] if p == 1 else UK_PARTS[int(p)]
        for p, e in zip(df["DEMO_region_uk"], df["DEMO_region_england"], strict=True)
    ]
    out["year_of_birth"] = df["DEMO_AGE"].astype(int).astype(str)
    out["education"] = [label(EDUCATION, v) for v in df["DEMO_educ"]]
    out["income"] = [label(INCOME, v) for v in df["DEMO_faminc"]]
    out["marital_status_detail"] = [label(MARITAL, v) for v in df["DEMO_marstat"]]
    out["employment_status"] = [label(EMPLOYMENT, v) for v in df["DEMO_employ"]]
    out["number_of_children"] = df["DEMO_children"].astype(int).astype(str)
    out["feels_closer_to_a_party"] = df["PTY_9_1"].map({1: "Yes", 2: "No"})
    out["party_id"] = df["PTY_9_2"].map(PARTIES)
    out["left_right_self_placement"] = [
        f"{int(v) - 1} on a scale from 0 (left) to 10 (right)" for v in df["LRSP_11"]
    ]
    out["general_election_vote_2017"] = df["DEMO_lastvote"].map({**PARTIES, 99: "Did not vote"})
    return out[PERSONA_FIELDS]


def prep() -> dict[str, pd.DataFrame]:
    """One coded file per experiment: id, its assignment, its answers, the persona."""
    check_docx()
    check_codebook()
    df = deposit()
    check_deposit(df)
    df = df.sort_values("caseid").reset_index(drop=True)
    pid = df["caseid"].astype(int)
    people = persona(df)
    frames = {
        "q2": df[["CCD_treatment", "CCD_treatment2", "Q2"]],
        "ccbe": df[["CCBE_cost", "CCBE_degree", "CCBE_year", "CCBE"]],
        "cace": df[
            ["CACE_treatment", "CACE_who", "CACE1", *[f"CACE2_{k}" for k in range(1, 8)]]
        ].assign(cace2_stem=df["CACE_sub"].map(lambda c: CACE_SUB[int(c)][0])),
    }
    out = {}
    for exp, frame in frames.items():
        coded = pd.concat([pid.rename("caseid"), frame.astype("object"), people], axis=1)
        for c in frame.columns:
            if c != "cace2_stem":
                coded[c] = frame[c].astype(int)
        out[exp] = coded
    return out


# --- the arms ------------------------------------------------------------------------------
def fill(text: str, cost: str | None = None) -> str:
    text = text.replace("$country_sub", COUNTRY).replace("$Q2_country", COUNTRY)
    if cost is not None:
        text = text.replace("$Q2_cost", cost).replace("$CCBECost_sub", cost)
    assert "$" not in text, text
    return text


Q2_COST = {1: ("15_pounds", "£15"), 3: ("60_pounds", "£60")}
Q2_PREFACE = {
    1: ("ability_to_pay", Q2_ABILITY),
    2: ("not_ability_to_pay", Q2_NOT_ABILITY),
    3: ("none", None),
}
CCBE_COST = {1: ("15_pounds", "£15"), 2: ("60_pounds", "£60")}
CACE_WHO = {1: "unilateral", 2: "multilateral"}
CACE_INFO = {3: ("none", None), 1: ("low", CACE_LOW), 2: ("high", CACE_HIGH)}


def q2_arms() -> list[dict[str, Any]]:
    arms = []
    for cost_code, (cost_level, cost) in Q2_COST.items():
        for pre_code, (pre_level, preface) in Q2_PREFACE.items():
            paras = [Q2_P1, fill(Q2_P2, cost)] + ([preface] if preface else [])
            arms.append(
                {
                    "raw_values": {"CCD_treatment": cost_code, "CCD_treatment2": pre_code},
                    "condition_num": len(arms),
                    "factors": {"household_cost": cost_level, "cost_distribution": pre_level},
                    "text": "\n\n".join(paras),
                }
            )
    return arms


def ccbe_arms() -> list[dict[str, Any]]:
    arms = []
    for cost_code, (cost_level, cost) in CCBE_COST.items():
        for deg_code, degree in DEGREES.items():
            for year_code, year in YEARS.items():
                p2 = CCBE_P2.replace("$CCBE_degree", degree).replace("$CCBE_year", year)
                arms.append(
                    {
                        "raw_values": {
                            "CCBE_cost": cost_code,
                            "CCBE_degree": deg_code,
                            "CCBE_year": year_code,
                        },
                        "condition_num": len(arms),
                        "factors": {
                            "household_cost": cost_level,
                            "share_of_damage_avoided": degree.replace(" ", "_"),
                            "by_year": year,
                        },
                        "text": "\n\n".join([fill(CCBE_P1, cost), fill(p2)]),
                    }
                )
    return arms


def cace_arms() -> list[dict[str, Any]]:
    arms = []
    for who_code, who_level in CACE_WHO.items():
        for info_code, (info_level, info) in CACE_INFO.items():
            p1 = fill(CACE_P1.replace("$CACE_who", WHO[who_code]))
            arms.append(
                {
                    "raw_values": {"CACE_who": who_code, "CACE_treatment": info_code},
                    "condition_num": len(arms),
                    "factors": {"who_implements": who_level, "expert_effectiveness": info_level},
                    "text": "\n\n".join([p1] + ([info] if info else [])),
                }
            )
    return arms


# --- the recipes ---------------------------------------------------------------------------
LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/VXJPN5 (Dataverse API, "
    "latestVersion.license, version 2, released 14 Nov 2023). Read 16 Dec 2026. The answer "
    "key's deposit, doi:10.7910/DVN/GCNO77, is CC0 1.0 too."
)
PAPER = (
    'Bechtel MM, Scheve KF & van Lieshout E, "Constant carbon pricing increases support for '
    'climate action compared to ramping up costs over time", Nature Climate Change (2020); '
    'and, for the CACE experiment, "Improving public support for climate action through '
    'multilateralism", Nature Communications (2022). Harvard Dataverse doi:10.7910/DVN/VXJPN5 '
    "and doi:10.7910/DVN/GCNO77."
)
TITLES = {
    "q2": "Would you approve of the UK joining a climate agreement costing each household £15 or "
    "£60 a month, told the costs fall more on richer households, more on poorer ones relative "
    "to income, or nothing about who pays? (UK adults, YouGov, spring 2019)",
    "ccbe": "Approval of cutting emissions at a cost of £15 or £60 a month per household, told "
    "it would avoid most, some, few or very few of climate change's damage by 2030, 2040 or "
    "2050 (UK adults, YouGov, spring 2019)",
    "cace": "A UK carbon tax, decided by the UK alone or with other major countries, with or "
    "without experts saying it would avoid a few or most of climate change's damage: "
    "approval and expected consequences (UK adults, YouGov, spring 2019)",
}
COMMON_NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_VXJPN5.py; every judgement is in its docstring.

YouGov, STAN0125_UK, 2,000 UK adults, 31 March to 4 April 2019. Wording: YouGov's fielded UK
questionnaire (STAN0125_UK.docx), word-for-word after typography. Its pipes are filled as
follows. $country_sub is "the United Kingdom": the docx's own list of the pipe's values
("Are you a citizen of [France, Germany, the United Kingdom]?"). $Q2_country and the CCBE
question's $CCBE_txt2 are NOT printed for the UK; both are written with "the United
Kingdom", from the US survey's renderings ("the United States" in both places), the
deposit's label for CCBE ("...of the COUNTRY implementing those policies?") and the
country-sub value. That is an inference, recorded as the build's riskiest judgement. Costs
are the UK entry of the questionnaire's "FR/GE/UK/US" cost labels (£15, £60). The 1-10
grids' endpoint words ("Strongly approve" = 1, "Strongly disapprove" = 10) are YouGov's
value labels; the docx prints the columns as bare numbers.

PERSONA (asked at the end of the survey, after all three experiments): gender, region
(England's regions, else the part of the UK), year of birth, education (YouGov's 18; don't
know / prefer not blank), gross household income (prefer not / don't know blank), marital
status and employment status under their own names ("None of these" and "Don't know"
blank), number of children ever had; and, ruled by rich (16 Dec 2026), whether the person
feels closer to a party and which ("Other" for the open option), left-right (0-10), and
2017 general election vote. Political, asked after the stimulus, kept because no stimulus
names a party, politician or ideology and the authors treat them as fixed covariates."""


EXP_NOTES = {
    "q2": """\
THE EXPERIMENT (the survey's first, after two satisfaction questions). Cost (CCD_treatment:
£15 or £60 a month) crossed with a sentence on who bears it (CCD_treatment2): "Ability to
pay" (costs substantially higher for richer households), "NOT Ability to pay" (higher
relative to income for poorer households), or Control (no sentence). The page prints both
sentences without a show-if; which is which is read from the assignment labels. Outcome:
Q2, 1 Strongly approve .. 10 Strongly disapprove, as fielded (the authors reverse it).
Every respondent answered. The next page (Q4, cost paths shown as figures) is not built.

Reproduced from the built rows: every person's arm and answer equal the authors' own coded
variables (infotreaty, D_coststreaty, treatysupport) in their analysis file. No published
number covers this experiment.""",
    "ccbe": """\
THE EXPERIMENT (after the 8-task conjoint). Cost (CCBE_cost: £15 or £60 a month per
household) x share of the damage avoided (CCBE_degree: most, some, few, very few) x year
(CCBE_year: 2030, 2040, 2050), each filled into the page's two paragraphs word-for-word.
Outcome: CCBE, 1 Strongly approve .. 10 Strongly disapprove. The question is the pipe
$CCBE_txt2, written "Do you approve or disapprove of the United Kingdom implementing those
policies?" (see above). Every respondent answered.

Reproduced from the built rows: every person's arm and answer equal the authors' coded
variables (Dcost_high, Dbenefits_*, Dcosts_year_*) in their analysis file. No published
number covers this experiment.""",
    "cace": """\
THE EXPERIMENT (near the end, after the economic games and an attention check). "Suppose the
United Kingdom decides / and other major countries decide to implement a carbon tax ..."
(CACE_who), with no further sentence (Control) or "Most experts think this will avoid a few
/ most of ..." (CACE_treatment: low, high). Two pages print the same paragraphs: CACE1,
approval, 1 Strongly approve .. 10 Strongly disapprove (task 0); and CACE2, seven Yes/No
items on what the policy will do (tasks 1-7). Half the people saw the approval page first
(CACE_block 1); their stem's "In addition," refers to that page and is dropped (sequence
signposting), so all stems read "If these policies ...".
The stem is the assignment question CACE_sub's own label, written per person as a value
fill ({{cace2_stem}}); the block is not a factor, since it changes no words of the
condition. "Will this …" is written "Will this ...". Every respondent answered all eight.

Reproduced from the built rows: the six UK bars of the authors' Supplementary Fig. 2a
(Nature Communications 2022), the weighted share approving by multilateralism and
effectiveness, to the two decimals printed; and every person's arm and eight answers equal
the authors' coded variables (Dmult, cace_info, cace_disapproval, polappfirst, the seven
consequence dummies).""",
}

CONSIDERED = {
    "q2": {
        "Q4_4": "cost paths over time, shown only as figures (the paper's main outcome)",
        "Q5": "free-text reason for Q4",
        "Q1a_Q1b": "satisfaction with the environment and economy, asked before: attitudes, "
        "not persona",
    },
    "ccbe": {
        "CPCP": "the 8-task cost-path conjoint: its UK row labels are piped from fields not "
        "in the deposit",
    },
    "cace": {
        "CACE_block": "which page came first; it changes no words of the condition, only the "
        "consequences stem's opening, which the cace2_stem fill carries",
        "CACE_sub": "the consequences stem, carried as a value fill, not an arm",
        "attention_score": "an attention check on colours, asked before",
        "PI_warm_PI_7": "global-warming beliefs, asked after, in the outcomes' domain",
    },
}


def outcomes(exp: str) -> list[dict[str, Any]]:
    if exp == "q2":
        return [{"var": "Q2", "task_num": 0, "question": fill(Q2_QUESTION), "scale": APPROVE_SCALE}]
    if exp == "ccbe":
        return [{"var": "CCBE", "task_num": 0, "question": CCBE_QUESTION, "scale": APPROVE_SCALE}]
    out: list[dict[str, Any]] = [
        {"var": "CACE1", "task_num": 0, "question": fill(CACE1_QUESTION), "scale": APPROVE_SCALE}
    ]
    for k, item in enumerate(CACE2_ITEMS, 1):
        out.append(
            {
                "var": f"CACE2_{k}",
                "task_num": k,
                "question": "{{cace2_stem}}\n" + item,
                "scale": YES_NO_SCALE,
            }
        )
    return out


def recipe(exp: str) -> dict[str, Any]:
    arms = {"q2": q2_arms, "ccbe": ccbe_arms, "cace": cace_arms}[exp]()
    source_vars = list(arms[0]["raw_values"])
    out: dict[str, Any] = {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": exp,
        "title": TITLES[exp],
        "data_file": data_file(exp),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "caseid",
        "notes": COMMON_NOTES + "\n\n" + EXP_NOTES[exp],
        "condition": {
            "source_vars": source_vars,
            "factors": list(arms[0]["factors"]),
            "considered_and_rejected": CONSIDERED[exp],
            "arms": arms,
        },
        "outcomes": outcomes(exp),
        "response_recode": {k: k for k in range(1, 11)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }
    if exp == "cace":
        out["value_fills"] = {
            "cace2_stem": {
                "var": "cace2_stem",
                "kind": "text",
                "mapping": {key: shown_stem(stem) for key, stem in CACE_SUB.values()},
            }
        }
    return out


def render(exp: str) -> str:
    return yaml.safe_dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        for exp, frame in prep().items():
            path = RAW / data_file(exp)
            frame.to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)} ({len(frame):,} people)")
        return 0
    status = 0
    for exp in EXPERIMENTS:
        text, path = render(exp), recipe_path(exp)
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
