#!/usr/bin/env python3
"""Write recipes/reshare_856403_<experiment>.yaml: would people in the UK sign up to buy
electricity from their neighbours' solar panels, and does who runs it, how the technology
records trades, or calling it blockchain (or Bitcoin's technology) change their minds?

    uv run python scripts/gen_reshare_856403.py --prep    # check the files, write the coded CSV
    uv run python scripts/gen_reshare_856403.py           # write the four recipes
    uv run python scripts/gen_reshare_856403.py --check   # exit 1 if a recipe differs

Fell, Schneiders and Shipworth, "Consumer Demand for Blockchain-Enabled Peer-to-Peer Electricity
Trading in the United Kingdom: An Online Survey Experiment", Energies 12(20), 3913 (2019),
doi:10.3390/en12203913 (open access, CC BY 4.0; UCL Discovery 10083157). Data and documentation:
UK Data Service ReShare record 856403, "Consumer Demand for Blockchain-Enabled Peer-to-Peer
Electricity Trading in the United Kingdom: An Online Survey Experiment, 2018",
doi:10.5255/UKDA-SN-856403. The data file is End User Licence (registered users), downloaded by
rich with his UKDS login; the questionnaire is CC BY-SA. Populus online omnibus, UK, end of
November 2018, 2,064 people.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

DATA HANDLING. UKDS End User Licence data. This script reads respondent rows locally and writes
the coded CSV beside the deposit (gitignored); it prints nothing but counts. Nothing from it goes
to Jev or any other service.

FILES (data/raw/reshare_856403/, gitignored)
  856403_Survey_data_for_MDPI.xlsx   the deposit: sheet Rawdata (row 0 names, row 1 labels, data
                                     from row 2, 2,064 people), Source (the codebook).
  856403_questionnaire.docx -> questionnaire.txt (`textutil -convert txt`)   the fielded
                                     questionnaire, the only authority on wording.
  paper/paper.pdf -> paper/paper.txt (`pdftotext -layout`)   the article (UCL Discovery,
                                     publisher's version, fetched 17 Dec 2026).
  paper/s1/   the article's supplement (mdpi.com/1996-1073/12/20/3913/s1, fetched 17 Dec 2026):
              "Final survey ... .docx" (the same questionnaire, the same seven pictures,
              byte-identical), the authors' SPSS outputs "Exp 1-4 code and outputs.docx", and
              "Survey data for MDPI.sav", the authors' own file. The .sav is used for VALUE
              LABELS only, where the Excel export lost two (below); --prep asserts that its data
              equal the deposit's in every column used here.

THE DESIGN (questionnaire; the article, section 2). Four between-subjects experiments in a row
at the start of the omnibus, "participants were re-randomized before each experiment":
  1. the offer (`q2scenario`, 9 arms): share of the household's electricity met (a quarter 25%,
     a half 50%, three-quarters 75%) x where the sellers are (streets in your neighbourhood; the
     town, city or region; across the whole country). Then Q2, sign up? No / Yes.
  2. the operator (`q3scenario`, 4): local council, community energy group, energy supplier,
     social media company. Then Q3, "Does knowing this about the offer make you more or less
     likely to want to participate?"
  (Q4, the manipulation check, three yes/no statements about the offer.)
  3. the technology (`q5scenario`, 8 codes, 4 texts): tamper-proof, anonymous, visible to all,
     no central authority, each with its benefit and its cost. Then Q5 (the same question, "the
     technology").
  4. the name (`q6scenario`, 3): distributed ledger technology (DLT); blockchain; blockchain,
     "the same technology used to run 'Bitcoin'". Then Q6 (as Q5).

CONTEXT CARRIED BY EACH ROW. "This energy offer", "the offer" and "the technology" in the later
screens refer back to what the person saw before, so each row's condition is everything shown
up to and including its own screen, in that person's arms (the repeated-measures ruling,
CONVENTIONS "Narrating what the respondent did"; del_sandbox_jul2020_global_goals): the
instruction, their offer, then each later screen. The questions asked in between are narrated
as asked, never as answered, by the ZWR6EZ / IP 9.14 precedent: `You were asked: "<question>"`,
the words `You were asked:` and the quotation marks ADDED. Q4 (the manipulation check, three
statements, between Q3 and Q5) is NOT narrated: an omission of something shown, not an
addition (the reshare_858804 precedent). So one recipe per experiment, each keyed on the
combination of its own and the earlier assignments:
  offer       9 arms   (factors share, sellers)
  operator   36 arms   (+ operator)
  technology 144 arms  (+ technology)
  name      426 arms   (+ name; 6 of the 432 combinations drew nobody and are not declared)
Every earlier factor is a factor of the later recipes too, so the structured metadata says which
offer, operator and technology a person had seen, and QC rule 5 checks each one shows in the
words. The assignments are not independent: q5scenario's spread across q3scenario's codes is
lopsided (the deposit's own counts: 127 of the 259 shown technology code 1 had seen the council
arm, 118 of 257 at code 8 the social media arm), which is how Populus's block randomisation
fell. It does not change any row. Every combination of the first three experiments has people
in it; six of the 432 four-way combinations have none and are not declared (asserted).

THE SCREENS (questionnaire, word for word; typography to ASCII):
  - The instruction, the last paragraph of the opening slide: "The next pages will show you
    details of some new ways of buying your energy. Please read them carefully imagining they
    are on offer you now, and answer the questions." ("on offer you now" as printed). The rest
    of the slide (what the section is, how long it takes, consent and anonymity) is survey
    mechanics, dropped. Q1 (who pays the bills) sits between the slide and the offer: persona.
  - The offer: its three opening lines, then the arm's sentence pair (the " - " after each
    "[SHOW TEXT IF ALLOCATED SCENARIO n]" directive is the directive's, dropped), then "You
    would continue to buy the rest of your energy from your current supplier."
  - Each later screen: its sentence or paragraphs, the directive dropped.
THE PICTURES. The offer screen also showed two pictures, a street map for the neighbourhood,
the town or region, or the country, and a pie chart of the share with "25%", "50%" or "75%"
printed on it ("[SHOW IMAGE FOR SCENARIO 1,2 AND 3]" ...). The deposit holds them only as
cropped screenshots inside the questionnaire (word/media, seven PNGs; the seventh is the region
map for the demographics), and the article's Figure 1 shows one whole screen: the reach
sentence and its map on the left, the share sentence and its pie on the right. Each picture
restates its own sentence (the map, the reach; the pie, the share and its percentage); neither
carries a fact the words do not. The build is TEXT ONLY, with no clause about the pictures and
the questionnaire's sentence order (share, then reach), not the screen's two-column layout. THIS
IS THE BUILD'S RISKIEST JUDGEMENT: a model reading these rows does not know the offer was
illustrated. A text-and-image version is possible later (the pictures and the arm-to-picture
mapping are both in hand) and would need the screenshots cropped as Figure 1 shows them.
THE TECHNOLOGY CODES. q5scenario has EIGHT codes ("Scenario 1" .. "Scenario 8") and the
questionnaire four texts. The authors' own recode, x3recode ("Recode from 8 to 4 cats"), maps
codes k and k+4 to text k (asserted exactly), and their article and SPSS outputs analyse the
four only. Nothing in the deposit, questionnaire, article or supplement says what told k from
k+4. Built on the authors' mapping, both codes as one arm. Checked on the answers: within each
text, codes k and k+4 do not differ (chi-square across the four texts, 10.6 on 8 df, p ~ 0.23),
so if they were different screens the difference did not show. Second-riskiest judgement.

OUTCOMES (questionnaire, word for word). One per recipe, task 0:
  offer       Q2 "Would you sign up to participate in this offer if it was available to you
              today?", No 0 / Yes 1 (the deposit codes 1 Yes, 2 No): binary_ordered.
  operator    Q3 "Does knowing this about the offer make you more or less likely to want to
              participate?"
  technology, name   Q5, Q6 "Does knowing this about the technology make you more or less likely
              to want to participate?"
  Q3, Q5, Q6: 1 "Less likely", 2 "No difference", 3 "More likely" (the deposit codes 1 More,
  2 No difference, 3 Less; recoded to the authors' own x2uptake / x3uptake / x4uptake order,
  asserted equal): an ordinal_scale of three points with a labelled middle. The article's
  pre-analysis plan treats it as "an ordered scale of likelihood of uptake"; the questionnaire
  rotates the on-screen order of More and Less ("[ROTATE STATEMENTS 'A' AND 'B']"), which a
  scale does not record. No outcome holds a Don't know (asserted), so nothing is dropped.
  NOT BUILT: Q4 (the manipulation check: CONVENTIONS, attention and recall checks are not
  outcomes; 3 x 2,064 answers); Q9 climate concern and Q10 technology adoption (attitudes asked
  after all four experiments: not persona, the 1V3H2N precedent, and not an outcome of any one
  of them); Q7 the electricity supplier's name (a company brand, not a persona attribute any
  other study carries).

PERSONA (deposit labels word for word; Populus's panel profile and the omnibus's own household
questions, all after the experiments; none names anything in a condition, rich's ruling of
16 Dec 2026 on post-stimulus persona that names nothing in it):
  - gender <- demogs_gender (Male / Female);
  - age_band <- demogs_age ("18-24" .. "65+"; the deposit holds bands only);
  - region <- demogs_region, GO Region, twelve names. Two are the older names of today's
    regions, "Eastern" (East of England) and "Yorkshire & Humberside" (Yorkshire and the
    Humber): a new crosswalk scheme, uk_reshare_856403, maps them, a renaming and not a merge
    (catalog/persona_crosswalk_region.json, _about);
  - ethnicity <- demogs_ethnicity (six labels, all in the ethnicity crosswalk; "Chinese" merges
    into "Asian or Asian British" there; Refused blank);
  - social_grade <- demogs_seg (A .. E);
  - housing_type <- q14 (Q14, "Do you live in...?"); urban_rural <- demogs_town;
  - household_size <- q15 (Q15), code 8 "8+" written "8 or more" (CONVENTIONS, household size
    top codes: its own label says so);
  - people_aged_15_and_under_in_household <- q16 (Q16). The Excel export lost code 1's label;
    the authors' .sav labels it "None" (the questionnaire's Q18 lists 0 first);
  - own_children_aged_18_or_under <- demogs_children1-6, the ticked labels joined by "; " in
    the codebook's order ("No children aged 18 or under", or "Yes - children aged under 5 years
    old; ..."); Refused blank;
  - education_level <- demogs_education (Populus's six labels; Don't know, Refused blank);
  - religion_group <- demogs_religion; the Excel export lost code 8's label, the .sav's is
    "None" (896 people); Refused blank. Under its own name: "Christian" and "Sikh" are in no
    religion crosswalk scheme, and none is added here;
  - marital_status_detail <- demogs_marital (Single, Co Habiting are in no scheme); Refused blank;
  - household_income_band <- demogs_income, "Up to 7,000" .. "83,001 or more" as printed (no
    pound sign in the label; none added); Prefer not / Don't know blank. Own name: the bands
    straddle every canonical edge;
  - employment_status <- demogs_status (Populus's seven labels); Refused blank;
  - longstanding_condition_or_disability <- demogs_disability1-6, ticked labels joined by "; ";
    Refused blank;
  - responsible_for_electricity_bills <- q1 (Q1, asked before the offer);
  - owns_or_benefits_from <- q81-q89 (Q8), ticked labels joined by "; " ("None of these"
    alone where ticked); Don't know blank.
  Under their own names where the label set is in no crosswalk (marital, education, religion,
  income, employment), so QC rule 14 has nothing to report and no scheme is invented here.
  LEFT OUT: platform, opinion influencer, foreign holidays, food shopping, cars, ITV region,
  nearest city, public-sector occupation, the survey weight, and the authors' derived columns.

JEV. scripts/recipe_prep.py was NOT run (paid calls; none approved). Its four questions are
answered from the files: the assignments are q2scenario, q3scenario, q5scenario (via
x3recode) and q6scenario, whose codebook labels quote the screens (asserted below); the persona
is above; the non-answers are the labelled Don't know / Refused / Prefer not codes; the only
directives are the SHOW TEXT / SHOW IMAGE / SPLIT SAMPLE / ROTATE notes, all handled above.

ANSWER KEY (tests/test_gen_reshare_856403.py, from the BUILT rows; the article and the authors'
SPSS outputs, all unweighted): Figure 4's nine uptake percentages; Table 4's model 1a and 2a
odds ratios (and 1a's p-values); Table 5's full-sample odds ratios for Experiments 2-4, "more
likely" and "less likely" each; the "over 40%" less likely under the Bitcoin arm.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_856403"
RAW = REPO / "data" / "raw" / STUDY_ID
XLSX = RAW / "856403_Survey_data_for_MDPI.xlsx"
Q_TXT = RAW / "questionnaire.txt"
PAPER_TXT = RAW / "paper" / "paper.txt"
SAV = RAW / "paper" / "s1" / "Survey data for MDPI.sav"
DATA_FILE = f"{STUDY_ID}.sav"
N = 2064

LICENCE = (
    "UK Data Service ReShare: data End User Licence (registered users), downloaded by rich with "
    "his UKDS login; questionnaire CC BY-SA"
)
PAPER = (
    'Fell, Schneiders and Shipworth, "Consumer Demand for Blockchain-Enabled Peer-to-Peer '
    'Electricity Trading in the United Kingdom: An Online Survey Experiment", Energies 12(20), '
    "3913 (2019), doi:10.3390/en12203913. Data: UK Data Service ReShare 856403, "
    "doi:10.5255/UKDA-SN-856403."
)

# --- the screens (questionnaire, typography normalised) --------------------------------------
INSTRUCTION = (
    "The next pages will show you details of some new ways of buying your energy. Please read "
    "them carefully imagining they are on offer you now, and answer the questions."
)
OFFER_HEAD = [
    "A new energy offer is available which allows you to buy energy directly from homes and "
    "businesses with their own solar panels.",
    "Energy bought this way is slightly cheaper than what you get from your usual supplier.",
    "If you participate:",
]
OFFER_TAIL = "You would continue to buy the rest of your energy from your current supplier."
SHARES = {
    "25%": "You could meet around a quarter (25%) of your household's electricity needs through "
    "the offer.",
    "50%": "You could meet around a half (50%) of your household's electricity needs through the "
    "offer.",
    "75%": "You could meet around three-quarters (75%) of your household's electricity needs "
    "through the offer.",
}
SELLERS = {
    "neighbourhood": "You would buy electricity directly from homes and businesses located on "
    "streets in your neighbourhood.",
    "town, city or region": "You would buy electricity directly from homes and businesses "
    "located in the town, city or region that you live in.",
    "whole country": "You would buy electricity directly from homes and businesses located "
    "across the whole country.",
}
# q2scenario -> (share, sellers): the questionnaire's scenarios 1-9, the codebook's labels
# "low street" .. "high national".
OFFERS = {
    1 + 3 * s + p: (share, sellers)
    for s, sellers in enumerate(SELLERS)
    for p, share in enumerate(SHARES)
}
OFFER_LABELS = {
    1 + 3 * s + p: f"{lvl} {place}"
    for s, place in enumerate(("street", "region", "national"))
    for p, lvl in enumerate(("low", "med", "high"))
}
OPERATORS = {
    1: ("local council", "This energy offer is being operated by your local council."),
    2: (
        "community energy group",
        "This energy offer is being operated by a local community energy group (made up mainly "
        "of volunteers).",
    ),
    3: ("energy supplier", "This energy offer is being operated by an energy supplier."),
    4: (
        "social media company",
        "This energy offer is being operated by a well-known online social media company.",
    ),
}
TECH_LEAD = (
    "This sort of offer is made possible by a technology that records how much electricity you "
    "buy, and who from, "
)
TECHNOLOGIES = {
    1: (
        "immutability",
        TECH_LEAD + "in a way which is very difficult for someone to tamper with.\nThis "
        "unchangeability is to avoid fraud and cyber attacks. However, it also means that the "
        "system cannot be easily changed at a later date (e.g. to make corrections).",
    ),
    2: (
        "anonymity",
        TECH_LEAD + "in a way which is completely anonymous. This anonymity protects your "
        "identity, but it does mean that you cannot see exactly who you buy electricity from.",
    ),
    3: (
        "transparency",
        TECH_LEAD + "in a way which is visible to all participants. This transparency means you "
        "can easily see how much energy is being bought and sold, but your pattern and history "
        "of energy trading could be used to reveal your identity.",
    ),
    4: (
        "decentralisation",
        TECH_LEAD + "without being controlled by a central authority (such as an energy "
        "supplier). This decentralisation reduces costs and gives you more control over your "
        "data, but means it can be harder to sort out any complaints you may have.",
    ),
}
NAMES = {
    1: (
        "distributed ledger technology",
        "The technology used to run this offer is called 'distributed ledger technology (DLT)'.",
    ),
    2: ("blockchain", "The technology used to run this offer is called 'blockchain'."),
    3: (
        "blockchain, as used to run Bitcoin",
        "The technology used to run this offer is called 'blockchain'. Blockchain is the same "
        "technology used to run 'Bitcoin', the online currency.",
    ),
}
Q2 = "Would you sign up to participate in this offer if it was available to you today?"
Q3 = "Does knowing this about the offer make you more or less likely to want to participate?"
Q56 = "Does knowing this about the technology make you more or less likely to want to participate?"
ASKED = 'You were asked: "{q}"'  # ADDED words: `You were asked:` and the quotation marks

LIKELY = {
    "min": 1,
    "max": 3,
    "min_label": "Less likely",
    "max_label": "More likely",
    "mid_label": "No difference",
}
YESNO = {"min": 0, "max": 1, "min_label": "No", "max_label": "Yes"}
# deposit code -> our code (deposit: 1 More likely, 2 No difference, 3 Less likely)
LIKELY_RECODE = {1: 3, 2: 2, 3: 1}
Q2_RECODE = {1: 1, 2: 0}  # deposit: 1 Yes, 2 No

EXPERIMENTS = ["offer", "operator", "technology", "name"]
# Combinations nobody drew: offer, operator, technology, name codes as digits (asserted).
EMPTY_COMBINATIONS = {"name": {1133, 2342, 6141, 7133, 7213, 9421}}


def offer_text(q2s: int) -> str:
    share, sellers = OFFERS[q2s]
    lines = [*OFFER_HEAD, f"{SHARES[share]} {SELLERS[sellers]}", OFFER_TAIL]
    return INSTRUCTION + "\n\n" + "\n".join(lines)


def condition_text(codes: tuple[int, ...]) -> str:
    """Everything shown up to the experiment's own screen, for these assignment codes."""
    parts = [offer_text(codes[0])]
    if len(codes) > 1:
        parts += [ASKED.format(q=Q2), OPERATORS[codes[1]][1]]
    if len(codes) > 2:
        parts += [ASKED.format(q=Q3), TECHNOLOGIES[codes[2]][1]]
    if len(codes) > 3:
        parts += [ASKED.format(q=Q56), NAMES[codes[3]][1]]
    return "\n\n".join(parts)


def factors(codes: tuple[int, ...]) -> dict[str, str]:
    share, sellers = OFFERS[codes[0]]
    out = {"share": share, "sellers": sellers}
    for key, table, i in (
        ("operator", OPERATORS, 1),
        ("technology", TECHNOLOGIES, 2),
        ("name", NAMES, 3),
    ):
        if len(codes) > i:
            out[key] = table[codes[i]][0]
    return out


def arm_code(codes: tuple[int, ...]) -> int:
    """One integer per combination: the digits are the assignment codes in order."""
    return int("".join(str(c) for c in codes))


# --- persona ----------------------------------------------------------------------------------
# field -> (column, codes left blank as non-answers)
SINGLE: dict[str, tuple[str, set[int]]] = {
    "gender": ("demogs_gender", {3}),
    "age_band": ("demogs_age", {8}),
    "region": ("demogs_region", {13}),
    "ethnicity": ("demogs_ethnicity", {7}),
    "social_grade": ("demogs_seg", {7}),
    "housing_type": ("q14", {5}),
    "urban_rural": ("demogs_town", {5}),
    "household_size": ("q15", {9}),
    "people_aged_15_and_under_in_household": ("q16", {10}),
    "education_level": ("demogs_education", {7, 8}),
    "religion_group": ("demogs_religion", {9}),
    "marital_status_detail": ("demogs_marital", {8}),
    "household_income_band": ("demogs_income", {14, 15}),
    "employment_status": ("demogs_status", {8}),
    "responsible_for_electricity_bills": ("q1", {4}),
}
# field -> (column prefix, number of items, the item that is a non-answer)
MULTI: dict[str, tuple[str, int, int]] = {
    "own_children_aged_18_or_under": ("demogs_children", 6, 6),
    "longstanding_condition_or_disability": ("demogs_disability", 6, 6),
    "owns_or_benefits_from": ("q8", 9, 9),
}
# The two labels the Excel export lost, from the authors' .sav (asserted in check_deposit).
LOST_LABELS = {("demogs_religion", 8): "None", ("q16", 1): "None"}
HOUSEHOLD_TOP = {8: "8 or more"}  # q15 code 8, labelled "8+"
NON_ANSWER = re.compile(r"don.t know|refused|prefer not", re.I)
PERSONA_FIELDS = [*SINGLE, *MULTI]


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
        "​": "",
    }.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def read() -> tuple[pd.DataFrame, dict[str, str]]:
    """The deposit's Rawdata sheet as numbers, and each column's label."""
    raw = pd.read_excel(XLSX, sheet_name="Rawdata", header=None)
    names = [str(v) for v in raw.iloc[0, 1:]]
    labels = {n: norm(str(v)) for n, v in zip(names, raw.iloc[1, 1:], strict=True)}
    df = raw.iloc[2:, 1:].copy()
    df.columns = names
    return df.apply(pd.to_numeric).reset_index(drop=True), labels


@cache
def codebook() -> dict[str, dict[int, str]]:
    """Variable -> {code: label} from the Source sheet (an empty label kept as '')."""
    src = pd.read_excel(XLSX, sheet_name="Source", header=None)
    out: dict[str, dict[int, str]] = {}
    current: list[str] = []
    in_values = False
    for _, r in src.iterrows():
        tag = r[1]
        if tag == "QUESTION":
            current, in_values = [], False
            continue
        if tag == "VARIABLES":
            in_values = False
            current.append(str(r[2]))
            continue
        if tag == "VALUES":
            in_values = True
            for v in current:
                out[v] = {}
            code, label = r[2], r[3]
        elif in_values and pd.isna(tag) and pd.notna(r[2]):
            code, label = r[2], r[3]
        elif in_values and pd.notna(tag) and pd.isna(r[2]):
            # continuation rows put the code in column 1
            code, label = tag, r[2]
        else:
            if pd.isna(tag) and pd.notna(r[2]) and not in_values:
                current.append(str(r[2]))
            continue
        try:
            c = int(code)
        except (TypeError, ValueError):
            continue
        for v in current:
            out[v][c] = "" if pd.isna(label) else norm(str(label))
    return out


def label(col: str, code: int) -> str:
    if (col, code) in LOST_LABELS:
        return LOST_LABELS[(col, code)]
    return codebook()[col][code]


def _flat(path: Path) -> str:
    text = re.sub(r"(?m)^\s*•\s*", " ", path.read_text())
    return norm(text)


def check_texts() -> None:
    """Every word we take is in the questionnaire; the article's design facts hold."""
    q = _flat(Q_TXT)
    for s in (INSTRUCTION, *OFFER_HEAD, OFFER_TAIL, Q2, Q3, Q56, TECH_LEAD.strip()):
        assert s in q, s
    for n, (share, sellers) in OFFERS.items():
        want = f"[SHOW TEXT IF ALLOCATED SCENARIO {n}] - {SHARES[share]} {SELLERS[sellers]}"
        assert want in q, n
    for n, (_, text) in OPERATORS.items():
        assert f"[SHOW TEXT IF ALLOCATED SCENARIO {n}] - {text}" in q, n
    for n, (_, text) in TECHNOLOGIES.items():
        assert f"[SHOW TEXT IF ALLOCATED SCENARIO {n}]- {norm(text)}" in q.replace(
            "[SHOW TEXT IF ALLOCATED SCENARIO 1] -", "[SHOW TEXT IF ALLOCATED SCENARIO 1]-"
        ), n
    for n, (_, text) in NAMES.items():
        assert f"[SHOW TEXT IF ALLOCATED SCENARIO {n}]- {text}" in q, n
    assert q.count(Q56) == 2 and q.count(Q3) == 1
    assert "[SPLIT SAMPLE INTO 9 EACH SHOWN 1 OF THE FOLLOWING SCENARIOS]" in q
    assert q.count("[SPLIT SAMPLE INTO 4 EACH SHOWN 1 OF THE FOLLOWING SCENARIOS]") == 2
    assert "[SPLIT SAMPLE INTO 3 EACH SHOWN 1 OF THE FOLLOWING SCENARIOS]" in q
    assert q.count("[SHOW IMAGE FOR SCENARIO") == 6
    paper = norm(PAPER_TXT.read_text())
    assert "participants were re-randomized before each experiment" in paper
    assert "online survey experiment (n = 2064)" in paper


def check_deposit() -> None:
    df, labs = read()
    cb = codebook()
    assert len(df) == N and df["serial"].is_unique
    # The assignments, by their codebook labels.
    assert {k: v for k, v in cb["q2scenario"].items() if k <= 9} == OFFER_LABELS
    for n, (_, text) in OPERATORS.items():
        assert cb["q3scenario"][n] == text, n
    for n, (_, text) in NAMES.items():
        # The export cut code 3's label at 120 characters ("... 'Bitcoin', t").
        assert text.startswith(cb["q6scenario"][n]) and len(cb["q6scenario"][n]) > 60, n
    assert cb["q5scenario"] == {**{k: f"Scenario {k}" for k in range(1, 9)}, 9: "Don't know"}
    assert set(df["q2scenario"]) == set(range(1, 10))
    assert set(df["q3scenario"]) == set(range(1, 5))
    assert set(df["q5scenario"]) == set(range(1, 9))
    assert set(df["q6scenario"]) == set(range(1, 4))
    # The authors' 8 -> 4 recode is codes k and k+4 to text k.
    assert ((df["q5scenario"] - 1) % 4 + 1).equals(df["x3recode"])
    x3 = {1: "immutability", 2: "anonymity", 3: "transparency", 4: "decentralisation"}
    assert cb["x3recode"] == x3 and {k: v[0] for k, v in TECHNOLOGIES.items()} == x3
    # Every outcome answered, no Don't know; the recodes agree with the authors' codings.
    assert set(df["q2"]) == {1, 2} and (df["q2"].map(Q2_RECODE) == df["x1yes"]).all()
    assert cb["q2"] == {1: "Yes", 2: "No", 3: "Don't know"}
    for q, x in (("q3", "x2uptake"), ("q5", "x3uptake"), ("q6", "x4uptake")):
        assert set(df[q]) == {1, 2, 3}, q
        assert cb[q] == {1: "More likely", 2: "No difference", 3: "Less likely", 4: "Don't know"}
        assert (df[q].map(LIKELY_RECODE) == df[x]).all(), q
    assert labs["q2"] == f"Q2. {Q2}" and labs["q3"] == f"Q3. {Q3}"
    assert labs["q5"] == f"Q5. {Q56}" and labs["q6"] == f"Q6. {Q56}"
    # Persona: declared blanks are non-answers, and nothing else stored is.
    for col, blank in SINGLE.values():
        stored = set(df[col].astype(int))
        assert stored <= set(cb[col]), col
        for code in stored - blank:
            assert not NON_ANSWER.search(label(col, code)) and label(col, code), (col, code)
        for code in blank:
            assert NON_ANSWER.search(cb[col][code]), (col, code)
    for col, k, dk in MULTI.values():
        items = df[[f"{col}{i}" for i in range(1, k + 1)]]
        assert items.isin([0, 1]).all().all() and (items.sum(axis=1) >= 1).all(), col
        assert NON_ANSWER.search(labs[f"{col}{dk}"]), col
    # The exclusive items stand alone: no "No" or "None of these" beside a ticked item.
    for col, alone in (("demogs_children", 1), ("demogs_disability", 5), ("q8", 8)):
        n = MULTI_LOOKUP[col]
        items = df[[f"{col}{i}" for i in range(1, n + 1)]]
        assert (items.sum(axis=1)[items[f"{col}{alone}"].eq(1)] == 1).all(), col
    assert cb["q15"][8] == "8+"
    # The authors' .sav: the same people and answers, and the two labels the export lost.
    sav, meta = pyreadstat.read_sav(SAV)
    sav = sav.set_index(sav["serial"].astype(int))
    mine = df.set_index(df["serial"].astype(int))
    used = ["q2scenario", "q3scenario", "q5scenario", "q6scenario", "q2", "q3", "q5", "q6"]
    used += [c for c, _ in SINGLE.values()]
    used += [f"{p}{i}" for p, k, _ in MULTI.values() for i in range(1, k + 1)]
    assert set(sav.index) == set(mine.index)
    for c in used:
        assert (sav.loc[mine.index, c].astype(int) == mine[c]).all(), c
    for (col, code), lab in LOST_LABELS.items():
        assert cb[col][code] == "", (col, code)
        assert meta.variable_value_labels[col][float(code)] == lab, (col, code)


MULTI_LOOKUP = {col: k for col, k, _ in MULTI.values()}


def single_value(name: str, col: str, blank: set[int], code: int) -> str | None:
    if code in blank:
        return None
    if name == "household_size" and code in HOUSEHOLD_TOP:
        return HOUSEHOLD_TOP[code]
    return label(col, code)


def multi_value(col: str, k: int, dk: int, row: pd.Series, labs: dict[str, str]) -> str | None:
    ticked = [i for i in range(1, k + 1) if row[f"{col}{i}"] == 1]
    if dk in ticked:
        return None
    return "; ".join(labs[f"{col}{i}"].split(" - ", 1)[1] for i in ticked)


def prep() -> pd.DataFrame:
    check_texts()
    check_deposit()
    df, labs = read()
    out = pd.DataFrame({"id": df["serial"].astype(int)})
    tech = (df["q5scenario"] - 1) % 4 + 1
    cols = [df["q2scenario"], df["q3scenario"], tech, df["q6scenario"]]
    for k, exp in enumerate(EXPERIMENTS):
        combos = zip(*(c.astype(int) for c in cols[: k + 1]), strict=True)
        out[f"arm_{exp}"] = [arm_code(tuple(c)) for c in combos]
    out["q2"] = df["q2"].map(Q2_RECODE)
    for q in ("q3", "q5", "q6"):
        out[q] = df[q].map(LIKELY_RECODE)
    for name, (col, blank) in SINGLE.items():
        out[name] = [single_value(name, col, blank, int(v)) for v in df[col]]
    for name, (col, k, dk) in MULTI.items():
        out[name] = [multi_value(col, k, dk, r, labs) for _, r in df.iterrows()]
    return out.sort_values("id").reset_index(drop=True)


# --- the recipes ------------------------------------------------------------------------------
OUTCOME = {
    "offer": ("q2", Q2, YESNO, Q2_RECODE),
    "operator": ("q3", Q3, LIKELY, LIKELY_RECODE),
    "technology": ("q5", Q56, LIKELY, LIKELY_RECODE),
    "name": ("q6", Q56, LIKELY, LIKELY_RECODE),
}
FACTORS = {
    "offer": ["share", "sellers"],
    "operator": ["share", "sellers", "operator"],
    "technology": ["share", "sellers", "operator", "technology"],
    "name": ["share", "sellers", "operator", "technology", "name"],
}
TITLES = {
    "offer": "an offer to buy electricity directly from homes and businesses with solar panels, "
    "meeting a quarter, a half or three-quarters of the household's needs from sellers in the "
    "neighbourhood, the town, city or region, or the whole country: would you sign up?",
    "operator": "the same offer run by the local council, a community energy group, an energy "
    "supplier or a social media company: more or less likely to take part?",
    "technology": "the same offer, its technology described as tamper-proof, anonymous, visible "
    "to all or without a central authority, each with its cost: more or less likely to take "
    "part?",
    "name": "the same offer, its technology called distributed ledger technology, blockchain, or "
    "blockchain as used to run Bitcoin: more or less likely to take part?",
}
TITLE_TAIL = " (UK adults, Populus online omnibus, November 2018)"
RECIPE_NOTE = {
    "offer": "Experiment 1 of 4: the offer (q2scenario, 9 arms, share x sellers); outcome Q2.",
    "operator": "Experiment 2 of 4: the operator (q3scenario, 4), shown after the person's own "
    "offer and Q2; 36 arms, one per offer x operator; outcome Q3.",
    "technology": "Experiment 3 of 4: the technology (q5scenario's 8 codes, the authors' 4 "
    "texts), shown after the offer, Q2, the operator, Q3 (and Q4, not narrated); 144 arms; "
    "outcome Q5.",
    "name": "Experiment 4 of 4: the name (q6scenario, 3), shown after everything before it; 426 "
    "arms (6 of the 432 combinations drew nobody); outcome Q6.",
}
NOTES = """\
{paper}

GENERATED by scripts/gen_reshare_856403.py; every judgement is in its docstring.

UK Data Service ReShare, data End User Licence. Populus online omnibus, UK, end of November 2018,
2,064 people. Four short experiments in a row, each person re-randomised before each: an offer to
buy electricity directly from homes and businesses with their own solar panels (a quarter, a half
or three-quarters of the household's needs; sellers in the neighbourhood, the town, city or
region, or the whole country), then who runs it, then how its technology records trades, then
what the technology is called. {this}

CONDITION. Everything the person was shown up to this experiment's screen, in their own arms,
word for word from the fielded questionnaire (typography to ASCII): the instruction, the offer,
and each later screen. ADDED WORDS, ours: `You were asked:` and the quotation marks around each
question asked in between, narrated as asked, never as answered. NOT NARRATED: Q4, the
manipulation check between the operator and technology screens (an omission, not an addition).
NOT IN THE TEXT: the offer screen's two pictures, a map of where the sellers are and a pie chart
of the share with its percentage printed on it. Each restates its own sentence; the deposit holds
them only as cropped screenshots in the questionnaire; the build is text only and says nothing
about them (the riskiest judgement; see the generator). The technology assignment has eight codes
and the questionnaire four texts; the authors' own recode (x3recode) maps codes k and k+4 to text
k, and the answers do not differ between them; built on that mapping.

OUTCOME. Q2 No 0 / Yes 1; Q3, Q5, Q6 1 Less likely, 2 No difference, 3 More likely (the authors'
order; the deposit codes them the other way). No Don't know in the file.

PERSONA (the panel profile and the omnibus's household questions, all after the experiments;
none names anything in a condition): gender, age band, region, ethnicity, social grade, home
type, urban or rural, household size, children 15 and under in the household, own children 18
and under, education, religion, marital status, household income band, working status,
longstanding condition or disability, who pays the electricity bills (Q1, asked before the
offer), and energy technologies owned (Q8). Not persona: climate concern and technology adoption
(attitudes asked after the experiments). Not built: Q4 (manipulation check), Q9, Q10, Q7.

Reproduced from the built rows (tests/test_gen_reshare_856403.py): Figure 4's nine uptake
percentages, Table 4's model 1a and 2a odds ratios, Table 5's full-sample odds ratios."""

REJECTED = {
    "q4_1 q4_2 q4_3": "the manipulation check (Q4): not an outcome (CONVENTIONS, attention and "
    "recall checks)",
    "q9 q10": "climate concern and technology adoption, attitudes asked after all four "
    "experiments: not persona, and not an outcome of any one experiment",
    "q7": "the electricity supplier's company name: not a persona attribute",
    "weight": "Populus's survey weight: not an answer; the article's analyses are unweighted",
    "platform": "the device the survey was taken on: survey mechanics",
}


def arms_for(exp: str, coded: pd.DataFrame) -> list[dict[str, Any]]:
    k = EXPERIMENTS.index(exp) + 1
    tables: list[dict[int, Any]] = [OFFERS, OPERATORS, TECHNOLOGIES, NAMES]
    combos: list[tuple[int, ...]] = [()]
    for t in tables[:k]:
        combos = [(*c, code) for c in combos for code in t]
    present = set(coded[f"arm_{exp}"].astype(int))
    empty = {arm_code(c) for c in combos} - present
    assert present <= {arm_code(c) for c in combos}, exp
    assert empty == EMPTY_COMBINATIONS.get(exp, set()), (exp, sorted(empty))
    return [
        {
            "raw_values": {f"arm_{exp}": arm_code(c)},
            "condition_num": arm_code(c),
            "factors": factors(c),
            "text": condition_text(c),
        }
        for c in combos
        if arm_code(c) not in empty
    ]


def recipe(exp: str) -> dict[str, Any]:
    coded, _ = pyreadstat.read_sav(RAW / DATA_FILE)  # consume --prep's output, not the deposit
    assert len(coded) == N
    var, question, scale, recode = OUTCOME[exp]
    return {
        "study_id": STUDY_ID,
        "experiment": exp,
        "source": "ukds_reshare",
        "title": TITLES[exp][0].upper() + TITLES[exp][1:] + TITLE_TAIL,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES.format(paper=PAPER, this=RECIPE_NOTE[exp]),
        "condition": {
            "source_vars": [f"arm_{exp}"],
            "factors": FACTORS[exp],
            "considered_and_rejected": REJECTED,
            "arms": arms_for(exp, coded),
        },
        "outcomes": [
            {
                "var": var,
                "task_num": 0,
                "question": question,
                "scale": scale,
                "response_recode": {v: v for v in sorted(set(recode.values()))},
            }
        ],
        "response_recode": {},
        "missing_codes": [],
        "persona_map": {name: name for name in PERSONA_FIELDS},
    }


def write_sav(df: pd.DataFrame, path: Path) -> None:
    """The coded file as SPSS, every persona label a value label on a numeric code.

    Not CSV: the pipeline's delimited reader treats the text "None" as missing (its default NA
    handling is deliberate, sources/delimited.py), and "None" is a real answer here twice
    (religion; children 15 and under). A value label survives; a CSV cell would not.
    """
    out = df.copy()
    value_labels: dict[str, dict[float, str]] = {}
    for name in PERSONA_FIELDS:
        labs = sorted(out[name].dropna().unique())
        codes = {lab: float(k) for k, lab in enumerate(labs, 1)}
        out[name] = out[name].map(codes).astype(float)
        value_labels[name] = {v: k for k, v in codes.items()}
    pyreadstat.write_sav(out, path, variable_value_labels=value_labels)


def recipe_path(exp: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{exp}.yaml"


def render(exp: str) -> str:
    return yaml.safe_dump(recipe(exp), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        path = RAW / DATA_FILE
        write_sav(prep(), path)
        print(f"wrote {path.relative_to(REPO)}")
        return 0
    bad = 0
    for exp in EXPERIMENTS:
        text, path = render(exp), recipe_path(exp)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            bad += not same
            continue
        path.write_text(text)
        print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
