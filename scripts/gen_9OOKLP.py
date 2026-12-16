#!/usr/bin/env python3
"""Write recipes/9OOKLP_study1.yaml and recipes/9OOKLP_study2.yaml: does a political scandal at
one level of government change trust in politicians at the other?

    uv run python scripts/gen_9OOKLP.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_9OOKLP.py           # write the two recipes
    uv run python scripts/gen_9OOKLP.py --check   # exit 1 if either recipe differs

Larner J, Johns R, Henderson A, McMillan F & Carman C, "Political Scandals and Vertical
Contagion in Multilevel Systems", British Journal of Political Science 55, e154 (2025),
doi:10.1017/S0007123425000043 (open access, CC BY). Replication data: Harvard Dataverse
doi:10.7910/DVN/9OOKLP (CC0 1.0, version 1, released 7 Nov 2025; read from the Dataverse API
on 16 Dec 2026). Both studies ran in the Scottish Opinion (SCOOP) Monitor, online, by YouGov.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/9OOKLP/, gitignored)
  Study_1.orig, Study_2.orig  the deposit's Stata files (the Dataverse originals, .dta 118):
        YouGov exports with every variable label and value label. Study 1 keeps the whole
        export (140 columns, YouGov profile then the questionnaire in order); Study 2 is a
        53-column subset in the same order.
  Study1_main.R, Study2_main.R  the authors' code for Table 2 / Table 3 (the answer key).
  paper/paper.pdf, paper/paper.txt  the article (Cambridge Core) and `pdftotext -layout` of it.
  paper/supp.pdf, paper/supp.txt   the supplementary materials, likewise.
No questionnaire is deposited.

THE DESIGN (paper, "Experimental Design" and Table 1). Each study split its sample at random in
two (`trustExperimentSplit`, `trustexperimentsplit`: 1 control, 2 treatment). The treatment
group read a short text about a current scandal; then both groups answered the same battery,
"To what extent do you trust the following groups to behave ethically in their job?", 0 "Not
at all" to 6 "To a very large extent", about six groups. Study 1: 1-8 March 2022, 1,250
people, Partygate. Study 2: 10-15 May 2023, 1,053 people, the SNP finance scandal.

WORDING AUTHORITY. The treatment texts are Table 1 of the paper, which is TEXT in the PDF
(read here from paper.txt, and checked by eye against the rendered page 6). The paper is the
authors' own published statement of what respondents read (the UDFLIA precedent). The data
agree as far as they go: the treatment group's grid carries the text as its Stata variable
label, cut at Stata's 80 characters, and that label is the start of Table 1's text (asserted).
One difference is settled by the data: Table 1 prints 'Partygate' in single quotes, the
fielded label has “Partygate” in double ones, so the row has "Partygate" (typography
normalised to ASCII, CONVENTIONS). Study 2's text has "First Minster's" in Table 1; the data
label stops before it, so the typo cannot be checked against the screen and is kept as
printed ("source typos are kept", CONVENTIONS). The checker found the paper's body text spells
"First Minister's" correctly three times, so the slip may be in Table 1 alone and not on screen;
kept as printed, the only copy of the fielded sentence (decided 16 Dec 2026). The stem and the six group names are the
data's own labels (the stem cut at 80 characters, its end "job?" from the paper's quotation of
it); the scale's three labelled points are the value labels.

CONDITIONS. Control (code 1) saw no text before the battery: its grid's label is the stem
itself, so it carries the no-stimulus sentinel. Treatment (code 2) is the Table 1 text, word
for word. No words of ours in either.

OUTCOMES. Six per person, one per group, in the deposit's order: "<stem>\n<group>". Stored
codes 1-7 are the scale points 0-6 (value labels "0 - Not at all" .. "6 - To a very large
extent"), written as 0-6 by --prep; 8 "Don't know" is dropped (Study 2; in Study 1 the deposit
already holds it blank: no code 8 occurs). Study 1's authors analyse their own `...Re`
columns, equal to the stored code minus one on every row (asserted), and Study 2's code
subtracts one and drops 8 (Study2_main.R): our 0-6 is their scale.

PERSONA. Column order is questionnaire order (YouGov's export): Study 1 has its profile
variables, then its survey items, the trust experiment, and only after it the questions about
Partygate itself (`partygateImpact*`, `globalImpactPartygate`), which the authors would not
ask before the control group's trust battery. That is the evidence used below for "asked
before the treatment"; it is not a printed questionnaire.
  KEPT, both studies (YouGov profile data, held before the survey; standing facts):
  - age; gender; social_grade (chief income earner; 7 Refused, 8 Unknown blank);
  - income (gross household) and income_personal (gross personal), YouGov's bands; Don't know
    and Prefer not to answer blank;
  - education (YouGov's 18-level list; 19, 20 blank); ethnicity (ONS 2021 detailed list; 19
    blank); both in the labels the crosswalk's uk_yougov_18 and uk_ons_detailed_2021 schemes
    already hold;
  - religion, written in the crosswalk's canonical names of the same categories
    (RELIGION_CANONICAL), because these labels lack the "Yes - " prefix the uk_yougov_religion
    scheme keys on; 16 Prefer not to say blank;
  - country_of_birth (Scotland, England, Wales, Northern Ireland, Outside the UK);
  - westminster_constituency (2010 boundaries; geography);
  - past votes, recalled and stored in the profile: vote_2019 (GE 2019; 99 Don't know blank),
    eu_referendum_vote (4 Can't remember blank), scottish_independence_referendum_2014_vote
    (4 Can't remember blank), scottish_parliament_2021_constituency_vote (98 Don't know blank).
    Party votes are kept although both scandals are about parties: they were cast and recorded
    before the survey, they are not trust (the outcome's domain), and the text says nothing
    about what any party's voters think, so no answer follows from the condition by
    substitution (CONVENTIONS, ruled by rich on IP 9.16).
  KEPT, Study 1 only (asked in the survey BEFORE the experiment, by column order):
  - party_id (`partyID`), general_election_vote_intention (`voteIntWestminster`; 98 "Would not
    vote" kept, 99 Don't know blank) and scottish_independence_referendum_vote_intention
    (`voteIntIndy`; 4 Don't know blank). The last two are the paper's moderators.
  LEFT OUT:
  - Study 2's vote intentions (`voteIntentionWestminster`, `voteIntentionIndy`,
    `voteIntentionDeFacto`, the tradeoff items): they sit AFTER the experiment in the file, and
    a vote intention for or against the SNP is exactly what an SNP-finance prime could move.
  - `publicOfficialsTrust`, `socialTrust*` (Study 1, before the experiment): trust, the
    outcome's own domain. `bendRules`, `govtPerformance*`, `econEval*`, `ptv*`,
    `partygateImpact*`, `globalImpact*` (after the experiment). `polAttention*`: its wording and
    scale endpoints are not in the deposit. `workType`: its value labels are cut at 120
    characters mid-word. Holyrood constituency: the Westminster one already places the person.
    Earlier votes (2016, 2017) and list votes: the votes above already carry them.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the split variable the authors' own
code uses; the persona is above; the non-answers are the labelled Don't know / Prefer not /
Refused / Unknown / Can't remember codes and Stata's user-missing Skipped / Not Asked; the
texts carry no questionnaire directives.

ANSWER KEY (tests/test_gen_9OOKLP.py, from the BUILT rows): the supplementary materials'
Tables 1 and 2 (= the authors' Table_2.tex / Table_3.tex): per outcome, control mean, treatment
mean, difference and N, to the three decimals printed.
"""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "9OOKLP"
RAW = REPO / "data" / "raw" / STUDY_ID
PAPER_TXT = RAW / "paper" / "paper.txt"
SUPP_TXT = RAW / "paper" / "supp.txt"

LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/9OOKLP (Dataverse API, "
    "latestVersion.license, version 1, released 7 Nov 2025). Read 16 Dec 2026. The article is "
    "open access under CC BY."
)
PAPER = (
    'Larner J, Johns R, Henderson A, McMillan F & Carman C, "Political Scandals and Vertical '
    'Contagion in Multilevel Systems", British Journal of Political Science 55, e154 (2025), '
    "doi:10.1017/S0007123425000043. Harvard Dataverse doi:10.7910/DVN/9OOKLP."
)
SENTINEL = "No stimulus was shown; the question was asked of everyone."

# --- the words ------------------------------------------------------------------------------
STEM = "To what extent do you trust the following groups to behave ethically in their job?"
# Item suffix -> the group's name (its variable label, word for word).
ITEMS: dict[str, str] = {
    "MP": "Members of Parliament",
    "MSP": "Members of the Scottish Parliament",
    "ScotMin": "Ministers in the Scottish Government",
    "UKMin": "Ministers in the UK Government",
    "CivWest": "Civil servants at Westminster",
    "CivScot": "Civil servants at Holyrood",
}
TRUST_LABELS = {
    1: "0 - Not at all",
    2: "1",
    3: "2",
    4: "3 - To some extent",
    5: "4",
    6: "5",
    7: "6 - To a very large extent",
    8: "Don't know",
}
DONT_KNOW = 8

# Table 1, typography normalised. Study 1's quotes are the data label's double ones.
TEXT_1 = (
    'In recent weeks, there has been intense media coverage of the Downing Street "Partygate" '
    "scandal. The Prime Minister and his staff are accused of holding multiple social gatherings "
    "that broke COVID-19 guidelines and laws."
)
TEXT_2 = (
    "In recent weeks, there has been intense media coverage of the Scottish National Party's "
    "finance scandal. The First Minster's husband and former chief executive of the SNP, and "
    "other party officials, are accused of breaking the law by mishandling party donations."
)

# --- persona --------------------------------------------------------------------------------
RELIGION_CANONICAL = {
    1: "No, I do not regard myself as belonging to any particular religion.",
    2: "Church of England, Anglican or Episcopal",
    3: "Roman Catholic",
    4: "Presbyterian or Church of Scotland",
    5: "Methodist",
    6: "Baptist",
    7: "United Reformed Church",
    8: "Free Presbyterian",
    9: "Brethren",
    10: "Jewish",
    11: "Hindu",
    12: "Muslim",
    13: "Sikh",
    14: "Buddhist",
    15: "Other religion",
    17: "Orthodox Christian",
    18: "Pentecostal",
    19: "Evangelical, independent or non-denominational",
}
# The deposit's own label for each religion code (asserted), so the rename is visible.
RELIGION_SOURCE = {
    1: "No, I do not regard myself as belonging to any particular religion.",
    2: "Church of England/Anglican/Episcopal",
    3: "Roman Catholic",
    4: "Presbyterian/Church of Scotland",
    5: "Methodist",
    6: "Baptist",
    7: "United Reformed Church",
    8: "Free Presbyterian",
    9: "Brethren",
    10: "Judaism",
    11: "Hinduism",
    12: "Islam",
    13: "Sikhism",
    14: "Buddhism",
    15: "Other",
    16: "Prefer not to say",
    17: "Orthodox Christian",
    18: "Pentecostal (e.g. Assemblies of God, Elim Pentecostal Church, New Testament Church of "
    "God, Redeemed Christian Church of",
    19: "Evangelical – independent/non-denominational (e.g. FIEC, Pioneer, Vineyard, Newfrontiers)",
}


@dataclass
class PersonaField:
    """One persona field: its column in each study, and the codes left blank."""

    s1: str | None
    s2: str | None
    blank: set[int] = field(default_factory=set)
    rename: dict[int, str] | None = None


PERSONA: dict[str, PersonaField] = {
    "age": PersonaField("age", "age"),
    "gender": PersonaField("gender", "profile_gender"),
    "social_grade": PersonaField("socialGrade", "profile_socialgrade_cie", {7, 8}),
    "income": PersonaField("incomeHousehold", "profile_gross_household", {16, 17}),
    "income_personal": PersonaField("incomePersonal", "profile_gross_personal", {15, 16}),
    "education": PersonaField("educationLevel", "profile_education_level", {19, 20}),
    "ethnicity": PersonaField("ethnicity", "ethnicity_new", {19}),
    "religion": PersonaField("religion", "profile_religion", {16}, RELIGION_CANONICAL),
    "country_of_birth": PersonaField("birthplace", "birthplace_scotland"),
    "westminster_constituency": PersonaField("constituencyWetminster", "profile_pcon_2010_new"),
    "vote_2019": PersonaField("voteChoice2019", "pastvote_ge_2019", {99}),
    "eu_referendum_vote": PersonaField("voteChoiceEURef", "pastvote_EURef", {4}),
    "scottish_independence_referendum_2014_vote": PersonaField(
        "voteChoiceIndyRef", "referendumrecall", {4}
    ),
    "scottish_parliament_2021_constituency_vote": PersonaField(
        "voteChoice2021Constituency", "holyrood_constituency_2021", {98}
    ),
    "party_id": PersonaField("partyID", None),
    "general_election_vote_intention": PersonaField("voteIntWestminster", None, {99}),
    "scottish_independence_referendum_vote_intention": PersonaField("voteIntIndy", None, {4}),
}
# The coded file names the two income columns as YouGov's profile does (Study 2's own names;
# Study 1's incomeHousehold / incomePersonal carry the same labels, "Income - gross household"
# and "Income - gross personal"), so tests/test_income_fields.py can tell which is which.
CODED_COLUMN = {"income": "profile_gross_household", "income_personal": "profile_gross_personal"}


def column(name: str) -> str:
    return CODED_COLUMN.get(name, name)


# Labels that mean no answer: every blank code's label must be one of these (asserted).
NON_ANSWER = {
    "Refused",
    "Unknown",
    "Don't know",
    "Prefer not to answer",
    "Prefer not to say",
    "Can't remember",
}


@dataclass(frozen=True)
class Study:
    key: str  # "study1" / "study2"
    file: str
    split: str
    n: int
    arm_n: dict[int, int]
    text: str
    scandal: str
    when: str
    # the authors' recoded columns (Study 1 only): item suffix -> column
    authors_re: bool
    # columns that must sit before / after the split in the file (the order evidence)
    before: tuple[str, ...]
    after: tuple[str, ...]
    id_var: str

    @property
    def data_file(self) -> str:
        return f"{STUDY_ID}_{self.key}.csv"

    @property
    def recipe(self) -> Path:
        return REPO / "recipes" / f"{STUDY_ID}_{self.key}.yaml"

    def col(self, f: PersonaField) -> str | None:
        return f.s1 if self.key == "study1" else f.s2


STUDIES = {
    "study1": Study(
        key="study1",
        file="Study_1.orig",
        split="trustExperimentSplit",
        n=1250,
        arm_n={1: 616, 2: 634},
        text=TEXT_1,
        scandal="partygate",
        when="1-8 March 2022",
        authors_re=True,
        before=("partyID", "voteIntWestminster", "voteIntIndy", "publicOfficialsTrust"),
        after=("partygateImpact", "globalImpactPartygate", "bendRules", "govtPerformanceUK"),
        id_var="id",
    ),
    "study2": Study(
        key="study2",
        file="Study_2.orig",
        split="trustexperimentsplit",
        n=1053,
        arm_n={1: 507, 2: 546},
        text=TEXT_2,
        scandal="snp_finance",
        when="10-15 May 2023",
        authors_re=False,
        before=("polAttentionpdl",),
        after=("voteIntentionWestminster", "voteIntentionIndy", "voteIntentionDeFacto"),
        id_var="ID",
    ),
}


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def outcome_var(item: str) -> str:
    return f"trust_{item}"


# --- reading -------------------------------------------------------------------------------
@cache
def read(study_key: str) -> tuple[pd.DataFrame, Any]:
    st = STUDIES[study_key]
    df, meta = pyreadstat.read_dta(RAW / st.file)
    return df, meta


SYSTEM = re.compile(r"^(\[-?\d+\])?(Skipped|Not Asked)$")


def labels(meta: Any, col: str) -> dict[int, str]:
    """A column's value labels, without YouGov's system codes (Skipped, Not Asked): Study 1
    stores those as Stata extended missing values, Study 2 as plain codes (8/9, 98/99, ...)."""
    return {
        int(k): v
        for k, v in meta.value_labels[meta.variable_to_label[col]].items()
        if not isinstance(k, str) and not SYSTEM.match(v)
    }


def check_paper() -> None:
    """Table 1's texts, the stem's quotation, and the published table numbers are in the files."""
    paper = norm(PAPER_TXT.read_text())
    # Table 1's cells wrap inside a two-column layout; the sample and n columns sit on the first
    # line of each text, so take the words between the markers and drop them.
    for st, start, end in [
        (STUDIES["study1"], "Study 1 ", " Study 2 "),
        (STUDIES["study2"], "Study 2 ", " political cleavage"),
    ]:
        i = paper.index(start, paper.index("Table 1. Description of experiment treatments"))
        cell = paper[i + len(start) : paper.index(end, i + 1)]
        cell = re.sub(r" YouGov 1,\d{3} \d{1,2}-\d{1,2} \w+ 20\d\d", "", cell)
        want = st.text.replace('"Partygate"', "'Partygate'")
        assert cell == want, (st.key, cell)
    assert f"'{STEM[:-1]}" in paper  # the paper quotes it: 'To what ... their job?
    assert "'Not at all' to 'To a very large extent'" in paper


def check_deposit(st: Study) -> None:
    df, meta = read(st.key)
    lab = meta.column_names_to_labels
    cols = list(df.columns)
    assert len(df) == st.n and df[st.id_var].is_unique
    assert df[st.split].value_counts().to_dict() == st.arm_n
    # The grids: control's label is the stem, treatment's the text (both cut at 80 chars).
    assert STEM.startswith(lab["trustExperimentGroup1"]), lab["trustExperimentGroup1"]
    assert len(lab["trustExperimentGroup1"]) == 80
    assert st.text.startswith(norm(lab["trustExperimentGroup2"])), lab["trustExperimentGroup2"]
    assert len(lab["trustExperimentGroup2"]) >= 78  # 80 bytes; Study 1's ends in a curly quote
    for item, name in ITEMS.items():
        for g in (1, 2):
            c = f"trustExperimentGroup{g}{item}"
            assert lab[c] == name and labels(meta, c) == TRUST_LABELS, c
            # Each group answers only its own grid.
            other = df[st.split] != g
            assert df.loc[other, c].isna().all(), c
            vals = set(df[c].dropna().astype(int))
            assert vals <= set(TRUST_LABELS), (c, vals)
            if st.authors_re:
                assert DONT_KNOW not in vals, c  # Study 1 holds Don't know as blank already
                re_ = df[f"{c}Re"]
                assert (re_.isna() == df[c].isna()).all()
                assert (re_.dropna() == df[c].dropna() - 1).all(), c
    # Questionnaire order: the persona questions asked in the survey precede the experiment.
    at = cols.index(st.split)
    for c in st.before:
        assert cols.index(c) < at, c
    for c in st.after:
        assert cols.index(c) > at, c
    # Persona codes: every stored code is labelled, and every blank code means no answer.
    for name, f in PERSONA.items():
        c = st.col(f)
        if c is None or name == "age":
            continue
        labs = labels(meta, c)
        assert set(df[c].dropna().astype(int)) <= set(labs), (name, c)
        for code in f.blank:
            assert norm(labs[code]) in NON_ANSWER, (name, code, labs[code])
        if name == "religion":
            assert labs == RELIGION_SOURCE, c
    assert df["age"].between(16, 120).all()
    assert lab[st.col(PERSONA["income"]) or ""] == "Income - gross household"
    assert lab[st.col(PERSONA["income_personal"]) or ""] == "Income - gross personal"


def persona_value(meta: Any, name: str, f: PersonaField, col: str, v: Any) -> str | int | None:
    if pd.isna(v):
        return None
    if name == "age":
        return int(v)
    code = int(v)
    if code in f.blank:
        return None
    if f.rename is not None:
        return f.rename[code]
    return norm(labels(meta, col)[code])


def prep(st: Study) -> pd.DataFrame:
    check_paper()
    check_deposit(st)
    df, meta = read(st.key)
    out = pd.DataFrame({"id": df[st.id_var].astype(int), "split": df[st.split].astype(int)})
    for item in ITEMS:
        both = df[f"trustExperimentGroup1{item}"].combine_first(df[f"trustExperimentGroup2{item}"])
        scale = both.where(both != DONT_KNOW) - 1  # stored 1-7 -> the scale's 0-6
        out[outcome_var(item)] = scale.astype("Int64")
    for name, f in PERSONA.items():
        col = st.col(f)
        if col is None:
            continue
        vals = [persona_value(meta, name, f, col, v) for v in df[col]]
        out[column(name)] = pd.array(vals, dtype="Int64") if name == "age" else vals
    return out.sort_values("id").reset_index(drop=True)


# --- the recipe ----------------------------------------------------------------------------
def outcomes() -> list[dict[str, Any]]:
    return [
        {
            "var": outcome_var(item),
            "task_num": task,
            "question": f"{STEM}\n{name}",
            "scale": {
                "min": 0,
                "max": 6,
                "min_label": "Not at all",
                "max_label": "To a very large extent",
                "mid_label": "To some extent",
            },
        }
        for task, (item, name) in enumerate(ITEMS.items())
    ]


TITLES = {
    "study1": "Partygate and trust in politicians at Westminster and Holyrood: whether a "
    "reminder of the Downing Street scandal changes how far people in Scotland trust MPs, "
    "MSPs, ministers and civil servants at each level to behave ethically (YouGov, Scotland, "
    "March 2022)",
    "study2": "The SNP finance scandal and trust in politicians at Holyrood and Westminster: "
    "whether a reminder of the scandal changes how far people in Scotland trust MSPs, MPs, "
    "ministers and civil servants at each level to behave ethically (YouGov, Scotland, "
    "May 2023)",
}

PERSONA_NOTE = {
    "study1": "age, gender, social grade, household and personal income, education, ethnicity, "
    "religion (written in the crosswalk's canonical names of the same categories), country of "
    "birth, Westminster constituency, and the votes recalled in the YouGov profile (GE 2019, EU "
    "referendum, 2014 independence referendum, Holyrood 2021 constituency); and, asked in this "
    "survey BEFORE the experiment (by the export's column order), party identification, "
    "Westminster vote intention and independence referendum vote intention. Left out: "
    "trust in people in public life and social trust (asked before, but trust is the outcome's "
    "domain), everything asked after the experiment (Partygate's impact, government "
    "performance, economic evaluations, propensity to vote), political attention (wording not "
    "in the deposit), work type (labels cut mid-word).",
    "study2": "age, gender, social grade, household and personal income, education, ethnicity, "
    "religion (written in the crosswalk's canonical names of the same categories), country of "
    "birth, Westminster constituency, and the votes recalled in the YouGov profile (GE 2019, EU "
    "referendum, 2014 independence referendum, Holyrood 2021 constituency). Left out: the vote "
    "intentions (Westminster, independence, 'de facto referendum') and the tradeoff items, "
    "which follow the experiment in the export and which an SNP-finance prime could move; "
    "political attention (wording and endpoints not in the deposit); work type (labels cut "
    "mid-word).",
}


def notes(st: Study, n_rows: dict[str, int]) -> str:
    other = "Study 2 (9OOKLP_study2)" if st.key == "study1" else "Study 1 (9OOKLP_study1)"
    scandal = (
        "Partygate, the Downing Street gatherings in lockdown"
        if st.key == "study1"
        else "the SNP finance scandal ('Campervangate')"
    )
    dk = (
        "Don't know is already blank in this deposit (no code 8 occurs) and is dropped."
        if st.authors_re
        else "Code 8 Don't know is dropped."
    )
    wording = (
        "Table 1 prints single quotes around Partygate; the fielded label has double ones, "
        "which the row keeps (as ASCII)."
        if st.key == "study1"
        else "Table 1's \"First Minster's\" lies beyond the label's 80 characters, so the typo "
        "is kept as printed; the paper's body text spells it correctly, so the slip may be the table's alone."
    )
    table = 1 if st.key == "study1" else 2
    return f"""\
{PAPER}

GENERATED by scripts/gen_9OOKLP.py; every judgement is in its docstring. {other} is the
sister experiment, built from the same script.

YouGov, Scottish Opinion (SCOOP) Monitor, online, {st.when}, {st.n:,} respondents (paper,
Table 1). Split at random in two ({st.split}: 1 control {st.arm_n[1]}, 2 treatment
{st.arm_n[2]}). The treatment group first read a short text about {scandal}; then
both groups said how far they trust six groups to behave ethically in their job, 0-6.

WORDING. The treatment text is Table 1 of the open-access paper, the authors' published
statement of what respondents read (the UDFLIA precedent); no questionnaire is deposited. The
treatment grid's Stata label is the same text cut at 80 characters, and matches Table 1's
start (asserted). {wording}
Control saw no text: its grid's label is the trust question itself, and it carries the
no-stimulus sentinel. No words of ours in any condition.

OUTCOMES. The trust question (the data's label, its end from the paper's quotation) and each
group's name, word for word; 0 "Not at all", 3 "To some extent", 6 "To a very large extent"
(the value labels). Stored 1-7, written 0-6, the authors' scale. {dk} Rows: {n_rows["all"]:,}.

PERSONA: {PERSONA_NOTE[st.key]} Party votes are kept although the scandal is about a party:
they were recorded before the survey, they are not trust, and the text says nothing about what
any party's voters think.

Reproduced from the built rows: the supplementary materials' Table {table}
(control and treatment means, difference and N for all six groups)."""


def recipe(st: Study) -> dict[str, Any]:
    coded = pd.read_csv(RAW / st.data_file)  # consume --prep's output, not the deposit
    n_rows = {"all": int(coded[[outcome_var(i) for i in ITEMS]].notna().sum().sum())}
    fields = [name for name, f in PERSONA.items() if st.col(f) is not None]
    rejected: dict[str, str] = {
        "publicOfficialsTrust_socialTrust" if st.key == "study1" else "polAttentionpdl": (
            "trust in people in public life and general social trust: the outcome's domain"
            if st.key == "study1"
            else "political attention: wording and endpoints not in the deposit"
        ),
        "workType": "work type: value labels cut at 120 characters mid-word",
    }
    if st.key == "study2":
        rejected["voteIntention"] = (
            "Westminster, independence and 'de facto referendum' vote intentions and the "
            "tradeoff items: asked after the experiment, and movable by an SNP-finance prime"
        )
    else:
        rejected["post_experiment"] = (
            "partygateImpact, globalImpact, bendRules, govtPerformance, econEval, ptv: asked "
            "after the experiment"
        )
    return {
        "study_id": STUDY_ID,
        "experiment": st.key,
        "source": "dataverse",
        "title": TITLES[st.key],
        "data_file": st.data_file,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(st, n_rows),
        "condition": {
            "source_vars": ["split"],
            "factors": ["scandal"],
            "considered_and_rejected": rejected,
            "arms": [
                {
                    "raw_values": {"split": 1},
                    "condition_num": 0,
                    "factors": {"scandal": "none"},
                    "text": SENTINEL,
                },
                {
                    "raw_values": {"split": 2},
                    "condition_num": 1,
                    "factors": {"scandal": st.scandal},
                    "text": st.text,
                },
            ],
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(0, 7)},
        "missing_codes": [],
        "persona_map": {name: column(name) for name in fields},
    }


def render(st: Study) -> str:
    return yaml.safe_dump(recipe(st), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    status = 0
    for st in STUDIES.values():
        if args.prep:
            path = RAW / st.data_file
            prep(st).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
            continue
        text = render(st)
        if args.check:
            same = st.recipe.exists() and st.recipe.read_text() == text
            print(("matches " if same else "DIFFERS ") + st.recipe.name)
            status |= 0 if same else 1
            continue
        st.recipe.write_text(text)
        print(f"wrote {st.recipe.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
