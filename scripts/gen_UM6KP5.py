#!/usr/bin/env python3
"""Write recipes/UM6KP5_io_cues.yaml: elite cues and confidence in the UN, EU, IMF and WTO.

    uv run python scripts/gen_UM6KP5.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_UM6KP5.py           # write the recipe
    uv run python scripts/gen_UM6KP5.py --check   # exit 1 if the recipe differs

Dellmuth L & Tallberg J, "Elite Communication and the Popular Legitimacy of International
Organizations", British Journal of Political Science 51 (2021) 1292-1313,
doi:10.1017/S0007123419000620. Harvard Dataverse doi:10.7910/DVN/UM6KP5 (Dellmuth & Tallberg;
CC0 1.0, version 2, released 11 Sep 2025; read from the Dataverse API on 11 Dec 2026).
YouGov online panels in Germany, the UK and the US, January 2015; 3,270 interviews in the UK
(the paper, p. 16). Only the UK sample is built.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/UM6KP5/). Elitecom.dta is the deposit's data file as its ORIGINAL upload
(datafile 3636328 with ?format=original; Stata 14, cp1252 strings); Dataverse's ingested
Elitecom.tab of it is kept beside it and agrees on every numeric column for the UK rows
(asserted in tests/test_gen_UM6KP5.py). Also kept: soa.pdf (the deposit's "Supplementary Online
Appendix.pdf", datafile 3636329) and its `pdftotext` (no -layout) text soa.txt; the paper as
deposited (paper_Dellmuth_Tallberg.pdf, datafile 3636330) and its `pdftotext` text paper.txt;
the authors' do-files (Tests_and_appendices.do, Figures1-3.do, Figures4-6.do) and readme.rtf.

THE DESIGN (the paper, pp. 16-20). Four rounds, each the same experiment about a different
international organisation, in a fixed order for everyone: UN, EU, IMF, WTO (NAFTA was asked
only in the US). In each round a respondent is in one of twelve treatment groups (a 3 x 2 x 2
of the elite speaking: civil society organisations, the organisation itself or the British
government; what it speaks about: procedure (democratic) or performance (doing a good job);
valence: praise or criticism) or the control group, which gets the confidence question with
no vignette. Treated respondents were re-allocated each round and "never allocated to the
same treatment group twice"; "Respondents who were placed in the control group remained in
this group throughout the four rounds." Both are true of the UK deposit (asserted): 657
people are control in all four rounds and nobody else is control in any, and no treated
person repeats a group.

ASSIGNMENT, proved three ways (all asserted). The deposit is long: one row per person and
round (`io5`: 1 UN, 2 EU, 4 IMF, 5 WTO in the UK), and each row has exactly one of
`exa` .. `exm` answered. (1) The variable labels name the groups: `exa`-`exl` carry
"Q10a." .. "Q10l." and the start of the WTO round's twelve vignettes in Appendix A's order,
`exm` "Q10m." and the control question (labels are cut at Stata's 80 characters; `exj`'s
reads "Q10i." where its value-label set is q10j, a typo in the label only). (2) The authors'
do-file defines every treatment dummy from these letters (`t_cso_p` = a or c, `t_in_p` = a,
e or i, `t_p` = a, c, e, g, i or k, and so on), which fixes each letter's elite, object and
valence independently of the truncated labels; they agree with Appendix A's group order.
(3) The built rows reproduce the paper's UK tables (below). So letter k is treatment group k
(a = 1 .. l = 12) and m is the control group, in every round, and `io5` says which
organisation the round's wording named.

WORDING AUTHORITY. Appendix A, "Wording of survey questions", whose footnote says the
questions "are taken from the UK questionnaire", in the order they appear, and prints every
round in full: each group's vignette with the organisation's name filled in, the question,
and the scale. No Qualtrics or YouGov script is deposited. The paper's Table 1 prints the
twelve vignettes as templates with "(IO)" and "(COUNTRY)"; filling those with the round's
name and "British" gives Appendix A's sentence exactly for all 48 (asserted), so the two
prints agree. Typography only is normalised (curly quotes and dashes, line breaks of the
PDF); Appendix A's page numbers and its instruction "For US change ..." (US only) are not
text anyone saw. Words are kept as printed, including group 8's "doing a very bad job when
trying to solve" where groups 4 and 12 have "a very poor job in trying to solve", and
"civil society organizations" and "World Trade Organization" in American spelling.

THE CONDITION. Before the first round, treated respondents read "Now some questions about
what you think about specific statements on international politics." and the control group
"Now some questions about what you think about international politics." (Appendix A, "Only
to the 2400 randomized respondent" and "Only to control group (600 persons)"); the paper's
footnote 3 calls this the instruction that preceded the vignettes, "clarifying their status
as statements rather than facts". Because the control group was control in every round, the
version a person read is fixed by the assignment for all four of their rows, so every row
starts with it. Then a treated row has its vignette sentence word-for-word ("As you may
know, ..."), and the control row nothing more. The question that followed the vignette on
the same screen ("How much confidence do you personally have in the UN?") is the outcome.
The survey's opening ("This survey is conducted by researchers at Stockholm University ...")
is background, not condition (CONVENTIONS, Background), and is left out.

EARLIER ROUNDS ARE NOT NARRATED (the riskiest judgement in this build). A row for the EU, IMF
or WTO round shows only that round's screen and the block's opening sentence; the vignettes
the person met in the earlier rounds are not in it. The ruling for repeated measures
(CONVENTIONS, "Repeated measures within one block") narrates earlier screens when the ORDER
of screens is what was randomised; here the order is fixed and what was randomised is each
round's vignette, drawn afresh, so earlier vignettes are independent of this round's and
the paper analyses each round as its own experiment (Appendices G and I). Narrating them
would turn 49 conditions into thousands of histories. No text cites a round number, so no
row says where it sat (CONVENTIONS, Sequence signposting).

ARMS. One arm per (organisation, treatment group): 48 treated arms coded io5 * 100 + group
(101 .. 512) and one control arm, coded 13, shared by all four rounds because its text names
no organisation (the question does). Each round's outcome reads its own assignment column
(`arm_un`, `arm_eu`, `arm_imf`, `arm_wto`). Factors: io (un, eu, imf, wto; "none" for the
control), elite (cso, io, government), object (procedure, performance), valence (positive,
negative), each "control" in the control arm.

OUTCOMES (tasks 0-3: UN, EU, IMF, WTO). Treated: "How much confidence do you personally have
in the UN?" (EU, IMF, WTO likewise), Appendix A's question after every vignette of that
round. Control: "How much confidence do you personally have in the United Nations (UN)?"
(the full name, as Appendix A prints it for the control group), set per task on the control
arm. Scale 0 "No confidence at all" .. 10 "Complete confidence", as Appendix A ("Single
choice for all questions") and the deposit's value labels give it; 11 "Don't know" is not an
answer and is dropped (2,304 of 13,080 person-rounds). The paper's own phrasing of the
question ("on a scale from 0 (no confidence) to 10 (complete confidence)") is a paraphrase;
Appendix A is followed.

NOT BUILT, with reasons. q1-q6 (TV news, discussing politics, generalised trust, left-right,
the British government's job and democracy, confidence in the British government) and q11
(ranking one's belonging to region, Great Britain, Europe, the world): attitudes asked in
this survey before the experiment, several in the outcome's own domain (confidence in an
institution; a European identity for an EU question), so neither outcomes of the
manipulation nor persona. qvote (2010 general-election vote): a five-year-old vote that
repeats party identification. Germany and the US: not UK samples (the US questionnaire also
asks about NAFTA). `weight`: a survey weight, used only by the answer key.

PERSONA (YouGov profile variables, "asked before the experiment", Appendix A). None names
the condition's content.
- age <- age (18-89, as stored);
- gender <- gender. Stored 0/1 with a value-label set {1 Female, 2 Male}; Table B1 codes
  gender "dichotomous (1="female")" and prints 51.77% female for the UK, which is the share
  coded 1 (1,693 of 3,270, asserted). So 1 is Female and 0, the only other value, Male;
- region <- region_UK (the twelve Government Office Regions, the crosswalk's names; no UK
  respondent has 13 "Non UK & Invalid");
- education <- education_UK (YouGov's 18-level qualification list, as in UDFLIA; 19 "Don't
  know" and 20 "Prefer not to say" blank);
- income <- household_income_UK (YouGov's 15 household bands, the crosswalk's uk_yougov_15
  labels as stored; 16 "Don't know" and 17 "Prefer not to answer" blank);
- party_id <- qpartyid ("political party id", the labels as stored: "Yes - Labour" ..
  "No don't think of myself as any of these"; 11 "Don't know" blank). Kept: party is not the
  outcome's domain (confidence in an organisation), it was measured before and apart from
  the survey, and the condition never says what any party's supporters think, so nothing in
  it can be matched against the persona (CONVENTIONS, the condition must not name the
  respondent's own persona category). The government cue names "the British government"
  (in January 2015 a Conservative-Liberal Democrat coalition) but no party. 6MRVOM_eu_share
  keeps a past party vote beside an EU outcome on the same reasoning.

REFERENCE (tests/test_gen_UM6KP5.py, from the BUILT rows with the deposit's weight joined by
id). Appendix G's UK tables: G5 (elite x valence against control and against each other),
G6 (object x valence), G7 (valence) and G8 (each organisation separately), all weighted
differences of means, which is what `reg conf t [aw=weight]` estimates. Every printed N and
coefficient reproduces to the printed precision except where the table itself is
inconsistent, and those cells are asserted as they are: G7's positive-against-control
coefficient is printed 0.326 (ours 0.362, N 6,540 exact: transposed digits); in G8 the
WTO column's last six rows are printed one block out of place (G8's "Government +/-" WTO
cells are our procedure +/- cells, its "Input +/-" our performance +/-, its "Output +/-"
our government +/-; each N and coefficient matches its true row exactly), UN CSO- and WTO
IO+ are printed with the wrong sign (their t values are printed unsigned), and two Ns differ
by transposed digits (IMF positive 1510 for 1520, UN negative 1723 for 1732).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, which this build's brief did
not allow. Its four questions are answered from the files: the assignment is which of
exa..exm is answered, within the round `io5` (labels, do-file and tables); the persona is
the YouGov profile variables above; the non-answers are 11 "Don't know" and the persona
codes listed; and Appendix A has no directives that gate stimulus text other than the US
instruction, which does not apply.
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
STUDY_ID = "UM6KP5"
RAW = REPO / "data" / "raw" / STUDY_ID
DTA = RAW / "Elitecom.dta"  # datafile 3636328, ?format=original
TAB = RAW / "Elitecom.tab"  # datafile 3636328, Dataverse's ingest
SOA_TXT = RAW / "soa.txt"  # pdftotext soa.pdf (Supplementary Online Appendix.pdf)
PAPER_TXT = RAW / "paper.txt"  # pdftotext paper_Dellmuth_Tallberg.pdf
DOFILE = RAW / "Tests_and_appendices.do"
DATA_FILE = f"{STUDY_ID}.csv"
EXPERIMENT = "io_cues"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
UK = 2

LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/UM6KP5 (Dataverse API, "
    "latestVersion.license, version 2). The article is published by Cambridge University "
    "Press (BJPS); its copy and the Supplementary Online Appendix are files of the CC0 "
    "deposit. Read 11 Dec 2026."
)
PAPER = (
    'Dellmuth L & Tallberg J, "Elite Communication and the Popular Legitimacy of International '
    'Organizations", British Journal of Political Science 51 (2021) 1292-1313, '
    "doi:10.1017/S0007123419000620. Harvard Dataverse doi:10.7910/DVN/UM6KP5."
)
TITLE = (
    "Elite cues and confidence in international organisations: civil society organisations, "
    "the organisation itself or the British government praising or criticising the UN, EU, "
    "IMF or WTO for being democratic or for doing a good job (UK adults, January 2015)"
)

# io5 code -> (key, full name, abbreviation). Rounds in the fixed order of the paper.
IOS: dict[int, tuple[str, str, str]] = {
    1: ("un", "United Nations (UN)", "UN"),
    2: ("eu", "European Union (EU)", "EU"),
    4: ("imf", "International Monetary Fund (IMF)", "IMF"),
    5: ("wto", "World Trade Organization (WTO)", "WTO"),
}
LETTERS = "abcdefghijkl"  # exa .. exl = treatment groups 1 .. 12
CONTROL_VAR = "exm"
CONTROL = 13
# Treatment group -> (elite, object, valence), as Table 1 and Appendix A order them.
GROUPS: dict[int, tuple[str, str, str]] = {
    1: ("cso", "procedure", "positive"),
    2: ("cso", "procedure", "negative"),
    3: ("cso", "performance", "positive"),
    4: ("cso", "performance", "negative"),
    5: ("io", "procedure", "positive"),
    6: ("io", "procedure", "negative"),
    7: ("io", "performance", "positive"),
    8: ("io", "performance", "negative"),
    9: ("government", "procedure", "positive"),
    10: ("government", "procedure", "negative"),
    11: ("government", "performance", "positive"),
    12: ("government", "performance", "negative"),
}
# The do-file's dummies: name -> the (elite, object, valence) value it marks.
DO_DUMMIES: dict[str, tuple[int, str]] = {
    "t_cso_p": (0, "cso"),
    "t_cso_n": (0, "cso"),
    "t_io_p": (0, "io"),
    "t_io_n": (0, "io"),
    "t_gov_p": (0, "government"),
    "t_gov_n": (0, "government"),
    "t_in_p": (1, "procedure"),
    "t_in_n": (1, "procedure"),
    "t_out_p": (1, "performance"),
    "t_out_n": (1, "performance"),
    "t_p": (2, "positive"),
    "t_n": (2, "negative"),
}

INTRO_TREATED = (
    "Now some questions about what you think about specific statements on international politics."
)
INTRO_CONTROL = "Now some questions about what you think about international politics."
US_INSTRUCTION = (
    'For US change "European Union (EU)" to "NAFTA (The North American Free Trade Agreement)"'
)
SCALE_MIN, SCALE_MAX, DONT_KNOW = "No confidence at all", "Complete confidence", 11
UK_PEOPLE, UK_CONTROL_PEOPLE, UK_FEMALE = 3270, 657, 1693

PERSONA_VARS = {
    "age": "age",
    "gender": "gender",
    "region": "region_UK",
    "education": "education_UK",
    "income": "household_income_UK",
    "party_id": "qpartyid",
}
PERSONA_MISSING = {
    "region_UK": {13: "Non UK & Invalid"},
    "education_UK": {19: "Don't know", 20: "Prefer not to say"},
    "household_income_UK": {16: "Don't know", 17: "Prefer not to answer"},
    "qpartyid": {11: "Don't know"},
}
GENDER = {1: "Female", 0: "Male"}  # see the docstring: Table B1, 1 = female

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def norm(raw: str) -> str:
    """Typography and spacing only."""
    s = raw
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The printed instrument (Appendix A) and the paper's Table 1
# ---------------------------------------------------------------------------


@cache
def experiment_block() -> list[str]:
    """Appendix A from BEGIN EXPERIMENT up to QUESTIONS TO ALL RESPONDENTS, one item per line,
    page numbers removed, typography normalised."""
    text = SOA_TXT.read_text()
    body = text.split("BEGIN EXPERIMENT", 1)[1].split("QUESTIONS TO ALL RESPONDENTS", 1)[0]
    lines = [norm(x) for x in body.splitlines()]
    return [x for x in lines if x and not re.fullmatch(r"\d+", x)]


_HEAD = re.compile(r"(?:R O U N D |ROUND ?)(\d)$")
_GROUP = re.compile(r"Treatment group (\d+) - 200 respondents$")
_CONTROL = re.compile(r"Control group - 600 respondents$")


@cache
def appendix_a() -> dict[int, dict[int, str]]:
    """Round (1-4) -> group (1-12, 13 = control) -> the printed text, lines joined."""
    rounds: dict[int, dict[int, list[str]]] = {}
    rnd: int | None = None
    grp: int | None = None
    for line in experiment_block():
        if m := _HEAD.search(line):
            rnd, grp = int(m.group(1)), None
            rounds[rnd] = {}
            continue
        if m := _GROUP.fullmatch(line):
            grp = int(m.group(1))
        elif _CONTROL.fullmatch(line):
            grp = CONTROL
        elif grp is not None:
            assert rnd is not None
            rounds[rnd].setdefault(grp, []).append(line)
            continue
        else:
            continue  # round 1's intros and scale, read by check_intro_and_scale
        assert rnd is not None and grp not in rounds[rnd], (rnd, grp)
        rounds[rnd][grp] = []
    assert list(rounds) == [1, 2, 3, 4], list(rounds)
    out: dict[int, dict[int, str]] = {}
    for r, groups in rounds.items():
        assert list(groups) == list(range(1, 14)), (r, list(groups))
        out[r] = {g: " ".join(ls) for g, ls in groups.items()}
    # The one instruction to the interviewer, US only, sits in round 2's first group.
    assert out[2][1].startswith(US_INSTRUCTION + " "), out[2][1]
    out[2][1] = out[2][1].removeprefix(US_INSTRUCTION + " ")
    return out


ROUND_OF = {1: 1, 2: 2, 4: 3, 5: 4}  # io5 -> Appendix A's round number


def question(io5: int, control: bool) -> str:
    _, full, abbr = IOS[io5]
    return f"How much confidence do you personally have in the {full if control else abbr}?"


@cache
def vignettes() -> dict[tuple[int, int], str]:
    """(io5, group 1-12) -> the vignette sentence, with the question that follows it removed."""
    out: dict[tuple[int, int], str] = {}
    for io5, rnd in ROUND_OF.items():
        printed = appendix_a()[rnd]
        q = question(io5, control=False)
        for g in GROUPS:
            text = printed[g]
            assert text.endswith(" " + q), (io5, g, text)
            vig = text.removesuffix(" " + q)
            assert vig.startswith("As you may know, ") and vig.endswith("."), vig
            assert vig.count(".") == 1, vig  # one sentence
            out[(io5, g)] = vig
        assert printed[CONTROL] == question(io5, control=True), printed[CONTROL]
    return out


def check_intro_and_scale() -> None:
    block = experiment_block()
    i = block.index("Only to the 2400 randomized respondent")
    assert block[i + 1] == INTRO_TREATED
    j = block.index("Only to control group (600 persons)")
    assert block[j + 1] == INTRO_CONTROL
    k = block.index("Single choice for all questions")
    assert block[k + 1] == f"0- {SCALE_MIN}"
    assert block[k + 2] == f"12345678910- {SCALE_MAX}"  # 1 .. 9 unlabelled, then 10
    assert block[k + 3] == f"{DONT_KNOW}- Don't know"
    soa = norm(SOA_TXT.read_text())
    assert "These sample questions are taken from the UK questionnaire." in soa


@cache
def table_1() -> list[str]:
    """The paper's Table 1: the twelve vignette templates, in treatment order."""
    text = PAPER_TXT.read_text()
    body = text.split("Table 1. Vignettes", 1)[1].split("We operationalize legitimacy", 1)[0]
    body = norm(body.split("Government", 1)[1])
    out = re.findall(r"As you may know, .*?\.(?= As you may know|$)", body)
    assert len(out) == 12, out
    return out


def check_table_1() -> None:
    for (io5, g), vig in vignettes().items():
        _, full, _ = IOS[io5]
        filled = table_1()[g - 1].replace("(IO)", full).replace("(COUNTRY)", "British")
        assert filled == vig, (io5, g, filled, vig)


def check_instrument() -> None:
    check_intro_and_scale()
    check_table_1()


# ---------------------------------------------------------------------------
# The deposit
# ---------------------------------------------------------------------------


@cache
def dta() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_dta(str(DTA), encoding="cp1252")
    return df, meta


@cache
def uk() -> pd.DataFrame:
    df, _ = dta()
    return df[df["country"] == UK].reset_index(drop=True)


def ex_vars() -> list[str]:
    return [f"ex{c}" for c in LETTERS] + [CONTROL_VAR]


def do_file_groups() -> dict[str, tuple[str, str, str]]:
    """Letter -> (elite, object, valence), read from the do-file's dummy definitions."""
    parts: dict[str, list[str | None]] = {c: [None, None, None] for c in LETTERS}
    text = DOFILE.read_text()
    for name, (slot, value) in DO_DUMMIES.items():
        m = re.search(rf"^replace {name} =1 if (.+?)\s*$", text, re.M)
        assert m, name
        letters = re.findall(r"ex([a-l])r ~=\.", m.group(1))
        assert letters, name
        for c in letters:
            assert parts[c][slot] in (None, value), (name, c)
            parts[c][slot] = value
    out: dict[str, tuple[str, str, str]] = {}
    for c, (e, o, v) in parts.items():
        assert e and o and v, (c, parts[c])
        out[c] = (e, o, v)
    return out


def check_deposit() -> None:
    _, meta = dta()
    labels = meta.column_names_to_labels
    vl, v2l = meta.value_labels, meta.variable_to_label
    assert vl[v2l["country"]][UK] == "UK"
    assert vl[v2l["io5"]] == {1: "UN", 2: "EU", 3: "NAFTA", 4: "IMF", 5: "WTO"}
    u = uk()
    assert len(u) == UK_PEOPLE * 4 and u["id"].nunique() == UK_PEOPLE
    rounds = u.groupby("id")["io5"].apply(lambda s: tuple(sorted(s.astype(int))))
    assert all(r == (1, 2, 4, 5) for r in rounds)
    # Exactly one of exa .. exm answered on each row.
    assert u[ex_vars()].notna().sum(axis=1).eq(1).all()
    # The labels: Q10a .. Q10l carry the WTO round's vignettes in order, Q10m its control.
    for g, c in enumerate(LETTERS, start=1):
        lab = norm(labels[f"ex{c}"])
        assert re.match(r"Q10[a-l]\. ", lab), lab
        start = lab.split(". ", 1)[1]
        assert (vignettes()[(5, g)] + " " + question(5, False)).startswith(start), (c, lab)
        assert v2l[f"ex{c}"] == f"q10{c}"
    lab = norm(labels[CONTROL_VAR])
    assert question(5, True).startswith(lab.removeprefix("Q10m. ")), lab
    # The do-file's dummies agree with Appendix A's group order.
    assert do_file_groups() == {c: GROUPS[g] for g, c in enumerate(LETTERS, start=1)}
    # The scale, as the deposit labels it.
    for v in ex_vars():
        lab_set = vl[v2l[v]]
        assert lab_set[0] == f"0 - {SCALE_MIN}" and lab_set[10] == f"10 - {SCALE_MAX}", v
        assert norm(lab_set[DONT_KNOW]) == "Don't know", v
        assert set(u[v].dropna()) <= set(range(0, 12)), v
    # The control group is control in all four rounds; nobody repeats a treatment group.
    arm = assignment(u)
    control_rounds = arm.eq(CONTROL).groupby(u["id"]).sum()
    assert set(control_rounds) == {0, 4} and int(control_rounds.eq(4).sum()) == UK_CONTROL_PEOPLE
    treated = arm[arm.ne(CONTROL)].groupby(u["id"][arm.ne(CONTROL)])
    assert not treated.apply(lambda s: s.duplicated().any()).any()
    # Persona: constant within person, labels as declared.
    people = u.drop_duplicates("id")
    for var in PERSONA_VARS.values():
        assert u.groupby("id")[var].nunique(dropna=False).eq(1).all(), var
        assert people[var].notna().all(), var
    assert set(people["gender"]) == {0, 1} and vl[v2l["gender"]] == {1: "Female", 2: "Male"}
    assert int(people["gender"].eq(1).sum()) == UK_FEMALE
    assert "gender is dichotomous (1=" in norm(SOA_TXT.read_text())
    assert people["age"].between(18, 99).all()
    for var, missing in PERSONA_MISSING.items():
        for code, label in missing.items():
            assert norm(vl[v2l[var]][code]) == label, (var, code)
        assert set(people[var]) <= set(vl[v2l[var]]), var


def assignment(frame: pd.DataFrame) -> pd.Series:
    """Each row's group: 1 .. 12 from exa .. exl, 13 for exm."""
    out = pd.Series(pd.NA, index=frame.index, dtype="Int64")
    for g, v in enumerate(ex_vars(), start=1):
        out[frame[v].notna()] = g
    assert out.notna().all()
    return out


def answer(frame: pd.DataFrame) -> pd.Series:
    """Each row's raw answer (0 .. 10, or 11 Don't know), from whichever ex var it has."""
    return frame[ex_vars()].bfill(axis=1).iloc[:, 0].astype(int)


def persona_label(var: str, value: Any) -> str | None:
    _, meta = dta()
    code = int(value)
    if var == "gender":
        return GENDER[code]
    if code in PERSONA_MISSING.get(var, {}):
        return None
    return norm(meta.value_labels[meta.variable_to_label[var]][code])


def arm_code(io5: int, group: int) -> int:
    return CONTROL if group == CONTROL else io5 * 100 + group


def prep() -> pd.DataFrame:
    """One row per UK person: each round's arm code and raw answer, persona labels."""
    check_instrument()
    check_deposit()
    u = uk().copy()
    u["group"] = assignment(u)
    u["answer"] = answer(u)
    out = pd.DataFrame({"id": sorted(u["id"].astype(int).unique())}).set_index("id")
    for io5, (key, _, _) in IOS.items():
        r = u[u["io5"] == io5].set_index(u.loc[u["io5"] == io5, "id"].astype(int))
        out[f"arm_{key}"] = [arm_code(io5, int(g)) for g in r.loc[out.index, "group"]]
        out[f"conf_{key}"] = r.loc[out.index, "answer"].astype(int)
    people = u.drop_duplicates("id").set_index(u.drop_duplicates("id")["id"].astype(int))
    for field, var in PERSONA_VARS.items():
        if var == "age":
            out[field] = people.loc[out.index, var].astype(int)
        else:
            out[field] = [persona_label(var, v) for v in people.loc[out.index, var]]
    return out.reset_index()


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def condition_text(io5: int, group: int) -> str:
    if group == CONTROL:
        return INTRO_CONTROL
    return f"{INTRO_TREATED}\n\n{vignettes()[(io5, group)]}"


def recipe() -> dict[str, Any]:
    check_instrument()
    arms: list[dict[str, Any]] = []
    n = 0
    for io5, (key, _, _) in IOS.items():
        for g, (elite, obj, valence) in GROUPS.items():
            arms.append(
                {
                    "raw": arm_code(io5, g),
                    "condition_num": n,
                    "factors": {"io": key, "elite": elite, "object": obj, "valence": valence},
                    "text": condition_text(io5, g),
                }
            )
            n += 1
    arms.append(
        {
            "raw": CONTROL,
            "condition_num": n,
            "factors": {
                "io": "none",
                "elite": "control",
                "object": "control",
                "valence": "control",
            },
            "text": INTRO_CONTROL,
            "items": {
                t: {"outcome_question": question(io5, control=True)} for t, io5 in enumerate(IOS)
            },
        }
    )
    outcomes = [
        {
            "var": f"conf_{key}",
            "task_num": t,
            "question": question(io5, control=False),
            "scale": {"min": 0, "max": 10, "min_label": SCALE_MIN, "max_label": SCALE_MAX},
            "condition_var": f"arm_{key}",
        }
        for t, (io5, (key, _, _)) in enumerate(IOS.items())
    ]
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_UM6KP5.py; every judgement is in its docstring.

YouGov UK online panel, January 2015, 3,270 adults (the deposit also holds Germany and the
US; only the UK is built). Four rounds in a fixed order, UN, EU, IMF, WTO. In each round a
respondent was either in one of twelve treatment groups, re-drawn every round and never the
same twice, or in the control group, which 657 people were in all four rounds. A treated
respondent read one sentence in which civil society organisations, the organisation itself
or the British government praised or criticised it for being democratic or for doing a good
job, then answered "How much confidence do you personally have in the UN?" (and so on); the
control group was asked about "the United Nations (UN)" with no sentence before it.

The condition is Appendix A of the Supplementary Online Appendix ("taken from the UK
questionnaire"), word-for-word: the sentence that opened the block, which treated and
control respondents read in different versions and which the paper (footnote 3) calls the
instruction clarifying that the vignettes are statements, not facts; then, for a treated
row, its round's vignette. The paper's Table 1 templates, filled with each organisation's
name and "British", equal all 48 of Appendix A's vignettes. The vignettes of earlier rounds
are not narrated in later rounds' rows: what was randomised is each round's vignette,
drawn afresh, not the order of rounds, which was fixed. The control arm is one condition for
all four rounds (its text names no organisation; its question does).

Assignment: the deposit's exa .. exl are treatment groups 1 .. 12 and exm the control,
within the round named by io5 (the labels, the authors' do-file dummies and the paper's
tables all agree). Outcomes: tasks 0-3, confidence in the UN, EU, IMF and WTO, 0 No
confidence at all .. 10 Complete confidence; 11 "Don't know" dropped (2,304 of 13,080).

Not built: the attitude questions asked before the experiment (TV news, discussing
politics, generalised trust, left-right, the British government's record, confidence in the
British government, belonging to region, Britain, Europe or the world), the 2010 vote, and
the German and US samples.

Persona (YouGov profile): age, gender (stored 0/1; Table B1's "1=female" and its 51.77%
fix 1 as Female and 0 as Male), region, education and household income (non-answers
blank), and party identification as stored ("Yes - Labour" .. "No don't think of myself
as any of these"; "Don't know" blank), which the condition never speaks for.

Reproduced from the built rows with the deposit's weights: Appendix G's UK Tables G5, G6,
G7 and G8, every N and weighted difference of means, with the table's own misprints
(a transposed coefficient in G7; in G8 a misplaced WTO block, two sign slips and two
transposed Ns) asserted as found."""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes,
        "condition": {
            "source_var": "arm_un",
            "factors": ["io", "elite", "object", "valence"],
            "considered_and_rejected": {
                "q1_q6_q11": "attitudes asked before the experiment (news, discussing politics, "
                "trust, left-right, the British government's record and confidence in it, "
                "belonging to region, Britain, Europe or the world): not outcomes of the "
                "manipulation, several in the outcome's domain, so not persona",
                "qvote": "2010 general-election vote: repeats party identification",
                "weight": "survey weight, used only by the answer key",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 11)},
        "missing_codes": [DONT_KNOW],
        "persona_map": {field: field for field in PERSONA_VARS},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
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
