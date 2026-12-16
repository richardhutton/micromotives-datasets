#!/usr/bin/env python3
"""Write recipes/osf_64x73.yaml: which of two statements by cybercriminals makes their attack
on the UK's medicine supply seem more appropriate?

    uv run python scripts/gen_osf_64x73.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_64x73.py           # write the recipe
    uv run python scripts/gen_osf_64x73.py --check   # exit 1 if the recipe differs

"The Dark Side of Legitimation. Experimental Evidence on the Effectiveness of Discursive
Strategies Used by Cyber Criminals" (the codebook's title; OSF project 64x73, "Discrete Choice
Experiment on the Effectiveness of Criminal Organizations' Legitimation Strategies"). Part of the
VU Amsterdam / University of Twente project "Justifying the Unjust" (Weissmueller and
colleagues). No paper or preprint of this experiment was found (searched 16 Dec 2026); the OSF
abstract gives the samples: Germany n=301 (1,505 observations), UK n=350 (1,750).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_64x73/, gitignored; downloaded from osf.io/download/<guid>/ on 16 Dec 2026)
  uk_numeric.dta (qa4r6, "2026_JUST2_DCE_uk_DATASET_numeric.dta")  the authors' UK analysis
        file, one row per TASK: 1,750 = 350 respondents x 5 choice sets. It holds the choice
        set, which scenario was chosen (`task`: 0 = Scenario 1, 1 = Scenario 2) and the
        attributes of the CHOSEN scenario only, plus the persona columns.
  uk_descriptive.do (426ch)  the authors' Stata code that built it from the Qualtrics export.
        Lines "replace a1_harm_1 = 1 if task_A==1 & (tasknumber==1 | ...)" are the DESIGN: the
        two scenarios (A = Scenario 1, B = Scenario 2) of each of the 18 choice sets. The German
        do-file (kfp5v) carries the identical 34 lines (asserted), so one design was fielded in
        both countries.
  codebook.pdf (va57c, "2026_CODEBOOK_DCE_JUST2.pdf")  the survey codebook, German then
        "SURVEY CODEBOOK (ENGLISH VERSION - UK)": every UK question, option and attribute level,
        with display logic. THE AUTHORITY ON EVERY WORD BELOW (pdftotext -layout -> codebook.txt).
  hypothesis_testing.R (dxmg6) and for_hypotheses.RData (n98bx)  the authors' cregg analysis and
        its combined file; the answer key.
  prereg_amendments.pdf (baq3x)  amendments to the preregistration (left-right scale 1-11).
  combined_for_hypotheses.xls, german_labels.dta, german_descriptive.do  not used for UK rows.
No Qualtrics .qsf, screenshot or preregistration proper is deposited.

LICENCE. The OSF node states CC-BY Attribution-NonCommercial 4.0 International (API, 16 Dec
2026). NonCommercial: rich approved including it (16 Dec 2026).

THE DESIGN (codebook, UK section; do-file)
Before the experiment: demographics and left-right self-placement. Then one page with the
incident (a cyberattack on "one of the UK's largest pharmaceutical wholesalers") and a realism
item. Then a discrete choice experiment: each respondent answered 5 of 18 fixed choice sets
(the deposit holds exactly 5 distinct sets per person; asserted). Each set shows two scenarios,
each made of four attributes, one level each: A1 societal harm (3), A2 how you learned of the
statement (3), A3 the group's statement, a legitimation strategy (11), A4 an apology (2). After
each set: Dv_1, which scenario makes the group's activities seem more appropriate (Scenario 1 /
Scenario 2), then three agreement items "regarding your selection above".

WHAT EACH ROW SAYS (the condition)
  1. The incident page, word-for-word: "Please consider ... carefully.", its two paragraphs,
     and "In the following steps, you will receive more information about the incident. We
     will ask you about your opinion about the group's action based on this information."
     ("In the following steps" cites no position or count: the yu4cg / sdq2z precedent.)
     DROPPED: "But first, please indicate to what extent you agree with the following
     statements: The scenario is realistic." and its scale: a separate question, not built.
  2. The two scenarios, each as "<harm>\\n<media> <statement><apology>": the codebook's level
     texts word-for-word, in the codebook's A1-A4 order. The order is not stated as randomised
     anywhere, while the codebook does mark randomisation where there was some ("[order of pd_1
     to pd_10 randomized between subjects]"), and the media sentence ends in a colon that
     introduces the statement, so A2-A3-A4 is the text's own order. Harm before media is the
     codebook's order only.
  3. APOLOGY. Level A4_apology_1 is printed "." in the codebook: the no-apology level, a
     placeholder for an empty cell. It renders as NOTHING. Level 2 is the sentence, joined to
     the statement by a space.
  OURS: the headings "First scenario" and "Second scenario", the line breaks, and the space
  before the apology. The screen's labels were "Scenario 1" and "Scenario 2" (Dv_1's answer
  options); they are not used because QC rule 15 reads any "Scenario <number>" as a row citing
  its own position in a sequence, which these labels are not. Every other word is the
  codebook's.
Scenario 1 is the do-file's A and Scenario 2 its B: the do-file codes Dv_1 answer 1 ("Scenario
1") as task_A and 2 as task_B, and the deposit's chosen attributes match that design for all
1,750 tasks (asserted).

ARMS. A sparse template with eight dimensions (harm, media, strategy, apology, for each
scenario), codes as the authors' (harm 1-3, media 1-3, strategy 1-11, apology 1-2), and
`cells_drawn` the 18 choice sets. Each dimension declares only the levels the design puts in
that scenario (the first scenario never shows strategies 6 and 10, the second never 4 and 7),
since a declared level that never occurs fails QC rule 2. One set shown to a person once; no
repeated prompts (asserted).

OUTCOME. Dv_1, one per choice set answered: "Please compare the two scenarios. The two
scenarios are independent from each other. Based on the information you just read, please
select the scenario in which the group's activities seem more appropriate in your opinion."
(word-for-word) then, OURS, "1 means the first scenario; 2 means the second scenario."
Nominal 1-2 (binary_unordered). Response = task + 1. The five sets are slots 1-5 in choice-set
order (task_num 0-4); the order on screen is not in the deposit, and no row narrates another.
NOT BUILT: Dv_2 resp/account/punish ("Please indicate the degree to which you agree ...
regarding your selection above"): each rates the person's own choice just made, which no row
can carry without stating their answer (the researchbox2057 ruling). The realism item, the
social value orientation (psb), risk (pd) and moral disengagement (md) items: no manipulation
before them beyond the experiment already answered.

PERSONA (all asked BEFORE the experiment; none names the stimulus's content)
  - gender NOT USED (decided 16 Dec 2026 on the checker's evidence): the export holds "0"/"1",
    the codebook numbers the options 1 male, 2 female, and the do-file names "1" female. Run
    on the authors' own dummy, four sex differences (moral disengagement, prosocial score,
    full-time work, leadership) all reverse in the UK against the labelled German sample, so
    the dummy is most likely flipped. The direction cannot be determined from the source.
  - year_of_birth <- 2025 - age: the do-file computes age = 2025 - year from the year of birth
    asked, so the year is recovered exactly; the authors' age is one year high for anyone
    whose birthday fell after the fieldwork (1-5 Oct 2025).
  - country_of_residence <- region ("Where do you currently live?"), the codebook's 1 England,
    2 Northern Ireland, 3 Scotland, 4 Wales. The deposit holds codes only; the order is
    confirmed by the shares (298, 3, 25, 19), which no other assignment of those four fits.
    5 missing, blank. Not `region`: the canonical regions split England.
  - education_level <- education_uk, the export's own labels (it says "Apprenticeship /
    vocational training" where the codebook says "Apprenticeship": the export is the fielded
    label). Own name: no crosswalk scheme holds this list.
  - household_income_monthly <- income ("What is your monthly gross household income?"), the
    export's band labels; 1 blank. Own name (the 1V3H2N precedent): no monthly scheme.
  - household_size <- household (1-20 dropdown), digits; 3 missing.
  - currently_employed <- workhours ("Are you currently employed?"): the codebook's "yes,
    fulltime", "yes, parttime", "no" (the do-file's fulltime = workhours 1 agrees).
  - left_right_self_placement <- political_spectrum, "N on a scale from 1 (extreme left) to 11
    (extreme right)" (the preregistration amendment's 1-11 and its endpoint words).
  LEFT OUT: migration (the authors' migrant dummy merges two answers and its raw codes are not
  in the deposit); public sector, leadership and work experience (asked of subsets).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the choice set (`choiceset`) with the
design from the do-file; the persona is the demographics above; the non-answers are the blank
cells; the condition carries no questionnaire directives.

ANSWER KEY (tests/test_gen_osf_64x73.py, from the BUILT rows): the authors' UK marginal means
(hypothesis_testing.R: cregg::mm(task ~ harm + media + strategy + apology, id = ~id) on the
UK sample), run once in R on for_hypotheses.RData and pinned. Their estimator takes the
attributes of the CHOSEN scenario and the side chosen, so it is recomputed from each row's
cell and answer; it confirms the assignment and the answers survived the melt, not the text.
"""

from __future__ import annotations

import argparse
import re
import subprocess
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_64x73"
RAW = REPO / "data" / "raw" / STUDY_ID
DEPOSIT = RAW / "uk_numeric.dta"
DOFILE = RAW / "uk_descriptive.do"
DOFILE_DE = RAW / "german_descriptive.do"
CODEBOOK_PDF = RAW / "codebook.pdf"
CODEBOOK = RAW / "codebook.txt"  # pdftotext -layout codebook.pdf
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

N_RESPONDENTS = 350
N_SETS = 18
SLOTS = (1, 2, 3, 4, 5)
SIDES = ("s1", "s2")  # the first scenario (the do-file's A), the second (its B)
SIDE_LETTER = {"s1": "A", "s2": "B"}
ATTRS = ("harm", "media", "strategy", "apology")
DOFILE_ATTR = {"a1_harm": "harm", "a2_media": "media", "a3_strategy": "strategy"}
DOFILE_ATTR["a4_apology"] = "apology"

# --- the words (codebook, UK section; asserted in check_instrument) --------------------------
INTRO = "Please consider the following scenario and read it carefully."
INCIDENT_1 = (
    "Recently, a group of cybercriminals attacked the computer system used to manage the "
    "medicine supply of one of the UK's largest pharmaceutical wholesalers. This company is a "
    "key part of the country's medication supply chain, ensuring pharmacies and hospitals "
    "always have enough medicine. The hackers broke into the system and added harmful software "
    "that altered the inventory information."
)
INCIDENT_2 = (
    "The attack caused a lot of confusion at hospitals and pharmacies regarding the supply of "
    "essential medicines. For example, the harmful software led to mistakes in the stock "
    "records, indicating medicines that were not actually available in some places could be "
    "dispensed when they could not, and incorrectly making it seem like there were shortages "
    "in other places even when the medication was available."
)
STEPS = (
    "In the following steps, you will receive more information about the incident. We will ask "
    "you about your opinion about the group's action based on this information."
)
DROPPED_REALISM = (
    "But first, please indicate to what extent you agree with the following statements: "
    "The scenario is realistic."
)
HARM = {
    1: "Overall, the cyberattack caused minor societal harm. There were mild disruptions in the "
    "system, causing small delays in nonessential medication such as ibuprofen, cough medicine "
    "and nasal spray. This led to a handful of preventable visits to the general practitioner, "
    "but none of the patients experienced significant harm. You personally know of a close "
    "family member who felt the impact of these consequences.",
    2: "Overall, the cyberattack caused moderate societal harm. There were moderate disruptions "
    "in the system, causing significant delays in medication against allergies, asthma and high "
    "blood pressure. Several people required hospital admission who otherwise would not have, "
    "but no deaths were reported as a result. You personally know of a close family member who "
    "felt the impact of these consequences.",
    3: "Overall, the cyberattack caused significant societal harm. There were catastrophic "
    "disruptions in the system, causing extensive delays in critical medication, such as blood "
    "thinners, insulin, and chemotherapy medications. A large number of people were affected, "
    "directly resulting in a surge in hospital admissions and preventable deaths. You "
    "personally know of a close family member who felt the impact of these consequences.",
}
_LEARNED = (
    "You learned about the cyberattack because the group of cybercriminals provided a statement "
    "to justify their activity a few days after the incident"
)
MEDIA = {
    1: f"{_LEARNED}:",
    2: f"{_LEARNED} in a reputable national newspaper:",
    3: f"{_LEARNED} through social media:",
}
_SHOWED = "We demonstrated how easy it is to manipulate this system."
STRATEGY = {
    1: 'The statement was simply: "We do not comment!"',
    2: f'"{_SHOWED} The public should take it as a wake-up call. By showing how fragile this '
    "system is, we gave people the information they need to hold pharmaceutical companies "
    'accountable and demand a better system. This is really useful for society!"',
    3: f'"{_SHOWED} Compared to how fragile the drug distribution system is, our action really '
    'only caused some confusion and hardly caused any harm."',
    4: f'"{_SHOWED} Like always, we followed the law by the book and complied with the best '
    'practices of ethical hacking at all times."',
    5: f'"{_SHOWED} We are the only group with unique expert knowledge to expose the problems of '
    "the system. As the one and only authority of IT and cybersecurity, it was our task to "
    'intervene!"',
    6: f"\"{_SHOWED} Cybersecurity breaches are a basic threat in today's digitized business "
    "world. Systems are attacked all the time, what we did is really nothing special. The "
    "problems that followed had nothing to do with our activities, and were just "
    'business-as-usual."',
    7: '"We demonstrated how easy it is to manipulate this system for the benefit of people. In '
    "a fair society that values accountability and openness, the public has the right to know "
    "how fragile the drug distribution system is. Our actions ensured that people gained access "
    'to the truth that was being unfairly concealed."',
    8: f'"{_SHOWED} Hospitals and pharmacies deliberately chose to rely on an inherently flawed '
    "inventory system without having any backups in place. Any harm is their own fault because "
    "it was their decision to take these risks for cost-cutting, so these issues are entirely "
    'their responsibility, not ours."',
    9: f'"{_SHOWED} The government and regulators have failed to enforce the development of a '
    "secure medicine supply chain. For them to criticise our actions having let this situation "
    'develop is hypocrisy."',
    10: f'"{_SHOWED} Transparency is our core value in everything we do. To clear everything '
    "up, we are now making our internal discussions, motivations, and procedures available for "
    "public review, proving that our intentions were never malicious. This transparency will "
    'leave no doubt that our actions were meant to inform, not to harm."',
    11: f'"{_SHOWED} However, our group did not intend to cause any harm. The harm caused was '
    "the result of a reckless act by a small rogue group of individuals who completely violated "
    "our values. They were removed immediately from our group. The rest of us are committed to "
    "constructive, non-disruptive efforts for the benefit of society. We should not be blamed "
    'for the failures of a few outlaws."',
}
APOLOGY_CODEBOOK = {1: ".", 2: '"We never meant to harm people, and we sincerely apologize to '}
APOLOGY_CODEBOOK[2] += 'everyone affected."'
APOLOGY = {1: "", 2: " " + APOLOGY_CODEBOOK[2]}  # level 1, ".", renders as nothing
LEVEL_NAMES = {
    "harm": {1: "mild", 2: "moderate", 3: "severe"},
    "media": {1: "no information", 2: "print media", 3: "social media"},
    "strategy": {
        1: "no comment",
        2: "instrumental benefits",
        3: "denial of harm",
        4: "claim of compliance",
        5: "claim of authority",
        6: "normalization",
        7: "appeal to higher purpose",
        8: "denial of the victim",
        9: "condemn the condemners",
        10: "transparency",
        11: "bad apple",
    },
    "apology": {1: "no apology", 2: "apology"},
}
TEXTS = {"harm": HARM, "media": MEDIA, "strategy": STRATEGY, "apology": APOLOGY}
CODEBOOK_TAG = {"harm": "A1_harm", "media": "A2_media", "strategy": "A3_strategy"}
CODEBOOK_TAG["apology"] = "A4_apology"
QUESTION = (
    "Please compare the two scenarios. The two scenarios are independent from each other. "
    "Based on the information you just read, please select the scenario in which the group's "
    "activities seem more appropriate in your opinion."
)
ENUMERATION = "1 means the first scenario; 2 means the second scenario."
OUTCOME_QUESTION = f"{QUESTION} {ENUMERATION}"
HEADINGS = {"s1": "First scenario", "s2": "Second scenario"}

# --- persona --------------------------------------------------------------------------------
COUNTRY = {1: "England", 2: "Northern Ireland", 3: "Scotland", 4: "Wales"}
EMPLOYED = {1: "yes, fulltime", 2: "yes, parttime", 3: "no"}
EDUCATION = [
    "Did not complete secondary education",
    "Secondary education (e.g., GCSE, CSE, GCE, O Level, SQC)",
    "Postsecondary education (e.g., A-Level, BTEC higher diploma, NVQ Level 3 or 4, "
    "International Baccalaureate)",
    "Apprenticeship / vocational training",
    "Higher education (e.g., Bachelor's degree)",
    "Postgraduate education (e.g., Master's degree)",
    "Doctoral education (e.g., PhD, MD, DPhil)",
]
INCOME = [
    "Less than £800",
    "£800 to £1,600",
    "£1,601 to £2,400",
    "£2,401 to £3,200",
    "£3,201 to £4,000",
    "£4,001 to £4,800",
    "£4,801 to £5,600",
    "£5,601 to £6,400",
    "£6,401 to £7,200",
    "£7,201 to £8,000",
    "more than £8,000",
]
PERSONA_FIELDS = [
    "year_of_birth",
    "country_of_residence",
    "education_level",
    "household_income_monthly",
    "household_size",
    "currently_employed",
    "left_right_self_placement",
]


def ascii_quotes(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"'}.items():
        s = s.replace(a, b)
    return s


# --- reading the instrument ----------------------------------------------------------------
@cache
def codebook_uk() -> str:
    """The UK section of the codebook, page numbers and form feeds removed, ASCII quotes."""
    if not CODEBOOK.exists():
        subprocess.run(["pdftotext", "-layout", str(CODEBOOK_PDF), str(CODEBOOK)], check=True)
    text = CODEBOOK.read_text()
    marker = "SURVEY CODEBOOK (ENGLISH VERSION – UK)\n"
    assert text.count(marker) == 1, "the UK section heading"
    uk = text.split(marker, 1)[1].replace("\f", "\n")
    uk = "\n".join(ln for ln in uk.split("\n") if not re.fullmatch(r"\s*\d+\s*", ln))
    return ascii_quotes(uk)


def squash(s: str) -> str:
    """No whitespace at all: the codebook's line breaks fall anywhere, words never change."""
    return re.sub(r"\s+", "", ascii_quotes(s))


def check_instrument() -> None:
    """Every word the rows carry is in the codebook's UK section, each level under its code."""
    cb = squash(codebook_uk())
    page = squash(f"treatment_realism {INTRO} {INCIDENT_1} {INCIDENT_2} {STEPS} {DROPPED_REALISM}")
    assert page in cb, "the incident page"
    for attr, levels in TEXTS.items():
        n = len(levels)
        tag = CODEBOOK_TAG[attr].split("_")[0]
        assert squash(f"[{tag}_x: 1 of {n} per vignette]") in cb, attr
        for code in levels:
            words = APOLOGY_CODEBOOK[code] if attr == "apology" else levels[code]
            assert squash(f"{CODEBOOK_TAG[attr]}_{code} {words}") in cb, (attr, code)
    assert squash(f"Dv_1_legitimacy {QUESTION} [1 = Scenario 1 2 = Scenario 2 ]") in cb
    assert squash("[order of pd_1 to pd_10 randomized between subjects]") in cb
    assert "randomi" not in codebook_uk().split("treatment_realism", 1)[1].split("progress")[0]
    for wording in (
        "Where do you currently live? 1 = England 2 = Northern Ireland 3 = Scotland 4 = Wales",
        "Are you currently employed? [1 = yes, fulltime 2 = yes, parttime.",
        "What is your monthly gross household income?",
        "How would you describe your political orientation on the political spectrum? "
        "[11-point slider: extreme left -------- extreme right]",
    ):
        assert squash(wording) in cb, wording
    # The persona block precedes the experiment.
    raw = codebook_uk()
    assert raw.index("politics_left_right") < raw.index("treatment_realism")


@cache
def design() -> dict[int, dict[str, dict[str, int]]]:
    """choice set -> side -> attribute -> level code, from the do-file's 'replace' lines."""
    out: dict[int, dict[str, dict[str, int]]] = {}
    lines = [ln for ln in DOFILE.read_text().splitlines() if re.match(r"replace a[1-4]_", ln)]
    de = [ln for ln in DOFILE_DE.read_text().splitlines() if re.match(r"replace a[1-4]_", ln)]
    assert [" ".join(x.split()) for x in lines] == [" ".join(x.split()) for x in de]
    assert len(lines) == 34
    for ln in lines:
        m = re.fullmatch(r"replace (a\d_[a-z]+)_(\d+) = 1 if task_([AB])==1 & \((.*)\)\s*", ln)
        assert m, ln
        attr, code, letter = DOFILE_ATTR[m.group(1)], int(m.group(2)), m.group(3)
        side = "s1" if letter == "A" else "s2"
        for cs in re.findall(r"tasknumber==\s*(\d+)", m.group(4)):
            slot = out.setdefault(int(cs), {}).setdefault(side, {})
            assert attr not in slot, (cs, side, attr)
            slot[attr] = code
    assert sorted(out) == list(range(1, N_SETS + 1))
    for cs, sides in out.items():
        assert sorted(sides) == list(SIDES), cs
        for side in SIDES:
            assert sorted(sides[side]) == sorted(ATTRS), (cs, side)
        assert sides["s1"] != sides["s2"], cs
    return out


def side_levels() -> dict[str, dict[str, list[int]]]:
    """Which codes of each attribute the design puts in each scenario."""
    d = design()
    return {side: {a: sorted({d[cs][side][a] for cs in d}) for a in ATTRS} for side in SIDES}


# --- reading the deposit -------------------------------------------------------------------
@cache
def deposit() -> pd.DataFrame:
    return pd.read_stata(DEPOSIT, convert_categoricals=False)


def check_deposit(df: pd.DataFrame) -> None:
    assert len(df) == N_RESPONDENTS * 5 and df["id"].nunique() == N_RESPONDENTS
    assert (df["choiceset"] == df["tasknumber"]).all()
    per = df.groupby("id")["choiceset"].agg(["size", "nunique"])
    assert (per["size"] == 5).all() and (per["nunique"] == 5).all()
    assert set(df["task"]) == {0, 1}
    d = design()
    for r in df.itertuples(index=False):
        side = "s1" if r.task == 0 else "s2"
        got = {a: int(getattr(r, a)) for a in ATTRS}
        assert got == d[int(r.choiceset)][side], (r.choiceset, r.task)
    people = df.drop_duplicates("id")
    per_person = ["region", "education_uk", "income", "household", "political_spectrum"]
    per_person += ["female", "male", "diverse", "age", "workhours"]
    assert (df.groupby("id")[per_person].nunique(dropna=False) <= 1).all().all()
    assert ((people["female"] + people["male"] + people["diverse"]) == 1).all()
    assert set(people["region"].dropna()) <= set(COUNTRY)
    assert people["region"].value_counts().to_dict() == {1: 298, 3: 25, 4: 19, 2: 3}
    assert set(people["education_uk"].map(ascii_quotes)) <= set(EDUCATION)
    assert set(people["income"]) <= set(INCOME) | {""}
    assert set(people["workhours"]) <= set(EMPLOYED)
    assert set(people["political_spectrum"]) <= set(range(1, 12))
    assert set(people["household"].dropna()) <= set(range(1, 21))
    assert people["StartDate"].min() >= pd.Timestamp("2025-10-01")
    assert people["StartDate"].max() < pd.Timestamp("2025-10-06")


def dim(attr: str, side: str) -> str:
    return f"{attr}_{side}"


def var(attr: str, side: str, slot: int) -> str:
    return f"{attr}_{side}_k{slot}"


def condition_vars(slot: int) -> list[str]:
    return [var(a, s, slot) for s in SIDES for a in ATTRS]


def persona(r: Any) -> dict[str, str | None]:
    return {
        "year_of_birth": str(2025 - int(r.age)),
        "country_of_residence": None if pd.isna(r.region) else COUNTRY[int(r.region)],
        "education_level": ascii_quotes(r.education_uk),
        "household_income_monthly": r.income or None,
        "household_size": None if pd.isna(r.household) else str(int(r.household)),
        "currently_employed": EMPLOYED[int(r.workhours)],
        "left_right_self_placement": (
            f"{int(r.political_spectrum)} on a scale from 1 (extreme left) to 11 (extreme right)"
        ),
    }


def prep() -> pd.DataFrame:
    """One row per respondent: per slot, the choice set's eight codes and the answer; persona."""
    check_instrument()
    df = deposit()
    check_deposit(df)
    d = design()
    out = []
    for pid, g in df.sort_values(["id", "choiceset"]).groupby("id", sort=True):
        w: dict[str, Any] = {"id": int(pid)}
        for slot, r in zip(SLOTS, g.itertuples(index=False), strict=True):
            cs = int(r.choiceset)
            w[f"choiceset_k{slot}"] = cs
            for side in SIDES:
                for a in ATTRS:
                    w[var(a, side, slot)] = d[cs][side][a]
            w[f"choice_k{slot}"] = int(r.task) + 1
        w |= persona(next(g.itertuples(index=False)))
        out.append(w)
    cols = ["id"]
    for slot in SLOTS:
        cols += [f"choiceset_k{slot}", *condition_vars(slot), f"choice_k{slot}"]
    frame = pd.DataFrame(out)[cols + PERSONA_FIELDS]
    assert len(frame) == N_RESPONDENTS
    assert frame[cols].notna().all().all()
    return frame


# --- rendering -----------------------------------------------------------------------------
def scenario(side: str, codes: dict[str, int]) -> str:
    t = {a: TEXTS[a][codes[a]] for a in ATTRS}
    return f"{HEADINGS[side]}\n{t['harm']}\n{t['media']} {t['strategy']}{t['apology']}"


def render(cell: dict[str, dict[str, int]]) -> str:
    parts = [INTRO, INCIDENT_1, INCIDENT_2, STEPS]
    return "\n\n".join([*parts, *(scenario(s, cell[s]) for s in SIDES)])


def template_text() -> str:
    def block(side: str) -> str:
        p = {a: "{" + dim(a, side) + "}" for a in ATTRS}
        return f"{HEADINGS[side]}\n{p['harm']}\n{p['media']} {p['strategy']}{p['apology']}"

    return "\n\n".join([INTRO, INCIDENT_1, INCIDENT_2, STEPS, block("s1"), block("s2")])


DIM_ORDER = [(a, s) for s in SIDES for a in ATTRS]  # = condition_vars order


def dimensions() -> dict[str, dict[str, Any]]:
    present = side_levels()
    return {
        dim(a, s): {
            "var": var(a, s, 1),
            "levels": {c: {"level": LEVEL_NAMES[a][c], "text": TEXTS[a][c]} for c in present[s][a]},
        }
        for a, s in DIM_ORDER
    }


def cells() -> list[list[int]]:
    """The 18 choice sets, each as eight codes in dimension order; each checked to render,
    through the template, exactly what `render` writes."""
    d = design()
    tpl = template_text()
    out = []
    for cs in sorted(d):
        filled = tpl
        for a, s in DIM_ORDER:
            filled = filled.replace("{" + dim(a, s) + "}", TEXTS[a][d[cs][s][a]])
        assert filled == render(d[cs]), cs
        out.append([d[cs][s][a] for a, s in DIM_ORDER])
    return out


def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": f"choice_k{k}",
            "task_num": k - 1,
            "question": OUTCOME_QUESTION,
            "scale": {"min": 1, "max": 2, "nominal": True},
            **({"condition_vars": condition_vars(k)} if k > 1 else {}),
        }
        for k in SLOTS
    ]


TITLE = (
    "Legitimation by cybercriminals: which of two statements a hacker group issued after "
    "attacking a UK medicine wholesaler makes its actions seem more appropriate, by societal "
    "harm, where the statement appeared, legitimation strategy and apology (UK adults, online, "
    "October 2025)"
)
LICENCE = (
    "CC-BY Attribution-NonCommercial 4.0 International, as stated on OSF node 64x73 (API, 16 "
    "Dec 2026). NonCommercial: rich approved including it (16 Dec 2026); the project is "
    "non-commercial research."
)


def notes() -> str:
    return """\
"The Dark Side of Legitimation. Experimental Evidence on the Effectiveness of Discursive
Strategies Used by Cyber Criminals" (OSF 64x73, discrete choice experiment, Germany and UK; the
UK sample only here). No paper or preprint found (16 Dec 2026).

GENERATED by scripts/gen_osf_64x73.py; every judgement is in its docstring.

UK adults, online, 1-5 October 2025, 350 respondents after the authors' cleaning (all passed
the attention check). Each answered 5 of 18 fixed choice sets; each set shows two scenarios
of the same cyberattack, combining societal harm (3), how the group's statement reached you
(3), the statement's legitimation strategy (11) and an apology (2). After each set: which
scenario makes the group's activities seem more appropriate?

WORDING. The codebook's English (UK) section, word-for-word. Condition: the incident page
(dropped: its realism question, "But first, please indicate ... The scenario is realistic.")
and the two scenarios, each "<harm>\\n<media> <statement><apology>" in the codebook's A1-A4
order. The no-apology level, printed "." in the codebook, renders as nothing. OURS: the
headings "First scenario" / "Second scenario" (the screen's labels were "Scenario 1" /
"Scenario 2", which QC rule 15 reads as sequence positions), the line breaks, and the space
before the apology. The design (which levels each scenario of each set shows) is the authors'
do-file; their deposit's chosen attributes agree with it for all 1,750 tasks.

OUTCOME. Dv_1, word-for-word, then OURS: "1 means the first scenario; 2 means the second
scenario." Nominal 1-2. Five slots per person in choice-set order (the screen order is not in
the deposit). NOT BUILT: the three agreement items "regarding your selection above" (they rate
the person's own choice, which no row can carry), the realism item, and the social value,
risk and moral disengagement batteries asked after the experiment.

PERSONA (asked before the experiment): year of birth (2025 minus the authors' age, which they computed
from it), country of residence (England / Northern Ireland / Scotland / Wales), education level
and monthly gross household income (the export's labels), household size, whether employed
(codebook words), left-right self-placement 1-11. Gender is not in the persona: the export's coding most likely runs opposite to the
authors' dummy (checker, 16 Dec 2026), so it cannot be determined. Migration background left out (the authors'
dummy merges two answers).

Reproduced from the built rows: the authors' UK cregg marginal means (all 19 levels),
run in R on their combined file and pinned."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == N_RESPONDENTS
    for k in SLOTS:
        got = {tuple(int(x) for x in r) for r in coded[condition_vars(k)].itertuples(index=False)}
        assert got <= {tuple(c) for c in cells()}, k
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(),
        "condition": {
            "considered_and_rejected": {
                "Dv_2": "resp, account, punitive: agreement items about the person's own "
                "selection just made; no row can carry that selection",
                "realism": "asked once before the experiment, of everyone; not a manipulation",
                "migrant": "the authors' dummy merges two answers; its raw codes are absent",
                "md psb PD": "batteries asked after the experiment; not persona, not built",
            },
            "template": {
                "sparse": True,
                "text": template_text(),
                "dimensions": dimensions(),
                "cells_drawn": [_Flow(c) for c in cells()],
            },
        },
        "outcomes": outcomes(),
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }


class _Flow(list):  # type: ignore[type-arg]
    """A list dumped on one line."""


class _Dumper(yaml.SafeDumper):
    pass


def _flow(dumper: yaml.SafeDumper, data: _Flow) -> yaml.Node:
    return dumper.represent_sequence("tag:yaml.org,2002:seq", list(data), flow_style=True)


_Dumper.add_representer(_Flow, _flow)


def dump() -> str:
    return yaml.dump(recipe(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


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
    text = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
