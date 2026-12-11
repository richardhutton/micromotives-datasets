#!/usr/bin/env python3
"""Write recipes/osf_m8zhk_covid_advice.yaml: Covid-19 advice from science or the UK government.

    uv run python scripts/gen_osf_m8zhk.py           # write the coded data file and the recipe
    uv run python scripts/gen_osf_m8zhk.py --check   # exit 1 if either differs

Zarzeczna N, Hanel PHP, Rutjens BT, Bono SA, Chen Y-C & Haddock G, "Scientists, speak up!
Source impacts trust in health advice across five countries", Journal of Experimental
Psychology: Applied 30(3), 430-441 (2024); accepted manuscript from the Essex repository
(https://repository.essex.ac.uk/36140/). Data and materials: OSF node m8zhk
(https://osf.io/m8zhk/), CC-By Attribution 4.0 International (OSF API, node licence
563c1cf88c5e4a3877f9e96a, read 11 Dec 2026). The UK, US and Canadian samples came from
Prolific; the UK and Canadian surveys ran at the end of November 2020 (manuscript, Procedure).

Files, downloaded 11 Dec 2026 to data/raw/osf_m8zhk/ (each md5 equal to OSF's): `df_OSF.sav`
(4,620 respondents, five countries), `code_OSF.R` (the authors' analysis, read, never run),
`Covid_compliance_UK.docx` (the UK questionnaire, a Qualtrics printout), the US and Canadian
printouts (reference only), and the accepted manuscript (`scientists_manuscript_accepted.pdf`,
read through `pdftotext -layout` as ms.txt). Every judgement is here:

* SCOPE: UK RESPONDENTS ONLY, `country` = 1 (the .sav labels it "uk"; the R script's own
  factor labels 1 "UK"). 937 people, every one with an arm and with all six built answers
  (asserted). The US and Canadian versions name their own governments and the Malaysian and
  Taiwanese ones were translated; the core dataset is UK and general. ALL 937 are built: the
  authors' attention check ("This is a test item. Please indicate three.", inside the faith
  in science grid, AFTER every built outcome) removes 12, and the test applies it, as the
  paper does, only to reproduce the paper's figures.

* THE DESIGN. 2 x 2 between people: `source` (science: "a scientific article that recently
  appeared in the Journal of Medicine"; government: "a recent briefing delivered by the UK
  government led by Boris Johnson") x `certainty` (certain: the actions "will prevent" the
  spread; uncertain: they "may prevent" it and "potentially" reduce the risk). The .sav's
  `Condition` holds the arm as a string, Government_certain / Government_uncertain /
  Science_certain / Science_uncertain, coded here 1-4 in the data file. Each names one of
  the printout's four blocks (Condition_UK_government_Certain, ..._Uncertain,
  Condition_Scientific_findings_Certain, ..._Uncertain), the R script reads the same
  strings into `source` and `certainty`, and the data agree on the source factor without
  the names: the recall check ("Who was the source of ...?", not built) reads "The UK
  government" for 437 of 468 government-arm people and "Scientific findings from the Journal
  of Medicine" for 372 of 469 science-arm people (asserted, > 75% each). The certainty
  factor has no such witness (the paper: the manipulation "was not effective"), so its
  mapping rests on the names alone.

* WORDING AUTHORITY: the UK printout, read from the .docx's XML (paragraphs, line breaks
  and the one picture), never retyped. The arm's screen held two questions on one page: the
  introduction (instr_SU / instr_SC / instr_GU / instr_GC) and the advice itself (SU_stim
  ...). The arm text is the introduction's first two sentences, a blank line, then the
  advice: its opening sentence, the six numbered actions one per paragraph, and the closing
  "Specifically, ..." sentence, separated by blank lines as the source's line breaks have
  them. Typography only: non-breaking spaces and the run of spaces after each list number
  collapse to one space. Words are kept as printed, including two differences that are not
  part of the manipulation and that the respondent did read:
  - the government introductions open "Now, we would like to present you ..." and the
    science ones "We would like to present you ...";
  - in Science_certain the first action reads "Washing hands with soap ..." where the
    other three arms read "Washing your hands with soap ...".
  LEFT OUT of the introduction: "After reading the information, you will be asked some
  questions about its content, so please read the information carefully. These questions
  will appear on the next page." (the same in all four arms, asserted): instrument
  mechanics about pages the row does not carry (CONVENTIONS, "Sequence signposting").
  The only picture in the .docx (word/media/image1.png, 1,543 bytes, used ten times) is the
  printout's small "shuffle" icon beside each grid, Qualtrics' mark that the grid's rows
  were shown in a random order; it is not on any respondent's screen and no arm text sits
  in a picture (the drawing count per paragraph is asserted: none in an introduction or an
  advice paragraph). The fill-in-the-blank and screen-out blocks before the arm (Prolific
  ID, captcha, a request to turn off phone notifications) carry no content.

* OUTCOMES, in the printout's order after the advice page (task_num 0-5):
  - 0-3: the grid "How likely will you engage in the following activities in the coming
    days?" with "I will wear a face covering in enclosed spaces (e.g., supermarket, public
    transport).", "I will regularly wash my hands thoroughly.", "I will socially distance
    from strangers on the street.", "I will be at places where other people will also be
    (e.g., restaurant, pub, church, cafe).", 1 "Very unlikely" .. 5 "Very likely". The
    question is the stem, a space, the item. The .sav's `face`, `hands`, `space`, `places`
    (1-5) are its `xface` .. `xplaces` with the code for "5 - Very likely" (7) written as 5
    (asserted cell by cell); the item wordings equal the x-variables' labels (asserted).
    `places` is the answer as given; the authors' `placesR` reverses it for their composite
    and is not built. "In the coming days" is late November 2020 and stays word-for-word.
  - 4: "How trustworthy are the scientific findings about the Covid-19 prevention measures
    in your opinion?" (science arms) and "How trustworthy are the government's reports about
    the Covid-19 prevention measures in your opinion?" (government arms; an `items` override
    on those two arms), 1 "Not at all trustworthy" .. 7 "Very trustworthy". The .sav keeps
    both in one column, `trust`, labelled with the science wording.
  - 5: "How likely it is that the information about the effectiveness of the Covid-19
    preventive measures presented earlier reflects reality?", 1 "Very unlikely" .. 7 "Very
    likely" (`reality`; grammar as printed). "Presented earlier" points at the advice, which
    is the row's condition.
  Scale end labels are the printout's, without their "1 - " / "5 - " prefixes; the .sav's
  value labels are asserted to agree.

  NOT BUILT, with reasons and counts (UK):
  - `xtravel` / `xhome`, "How likely will you engage in the activities listed below? - I
    will self-isolate after travelling abroad." / "- I will work at home as much as
    possible.", 1-5 plus "Not applicable" (6 in the printout). WHAT CODE 5 MEANS CANNOT BE
    DETERMINED FROM THE SOURCE. The .sav labels 5 "5 - Very likely" and holds no code 6, so
    on that reading "Not applicable" was blanked (671 and 393 UK blanks) and 5 is the top of
    the scale (210 and 415). But the authors' own `travel` and `home` (same file) keep 1-4
    and blank every 5, and the manuscript's count of "not applicable" answers (working from
    home 4,224, self-isolating 3,014, all countries, after the attention check) is the count
    of blanks AFTER 5 is blanked as well (the .sav gives 4,263 and 3,048 before that check),
    so the authors read 5 as "Not applicable". Either reading makes the other's counts
    odd. The answers are real, but which of two opposite answers a 5 records is not known,
    so neither outcome is built: up to 937 x 2 rows.
  - `confidence`, "How confident are you that your answers to the two previous questions are
    correct?": it is about two other rows' answers, which this row does not contain
    (CONVENTIONS, "Sequence signposting"). 937 answers.
  - `certainty_check` ("How certain is it that complying with the Covid-19 measures
    presented earlier prevents its spread?") and `source_check`: the paper's manipulation
    checks (CONVENTIONS, "Attention and recall checks are not outcomes"). 1,874 answers.
  - The individual-difference measures asked after these (trust in the UK government,
    faith in science, Covid-19 threat, Covid-19 knowledge, spirituality): the paper uses them
    as descriptives and moderators, not as responses to the advice; persona below takes
    only stable demographics.

* PERSONA, all asked at the end, in "Demographics" (a block the advice cannot have moved
  except by accident): age (years, 18-88); gender (`gender`: 1 "Woman", 2 "Man", 3 "Other,
  please specify:" written "Other", the instruction being scripting and the specified text
  not in the deposit; 6 "Prefer not to say" blank; labels read from the .sav); and four
  declared extras, as k369t and 3krjz declare theirs, each label written from the .sav's
  own end labels: religiosity ("How religious are you?", "k on a scale from 1 (Not religious
  at all) to 7 (Very religious)"; the .sav's top label is "Very religious - 7"; one UK blank),
  left-right self-placement on social issues and on economic issues ("k on a scale from 1
  (Left) to 10 (Right)"; the questions name social issues "e.g., minorities' rights, women's
  rights, abortion" and economic issues "e.g., welfare state, healthcare funding, taxes,
  unemployment"), and years of formal education (a typed number, written as given, 2-35;
  no crosswalk turns years into a qualification, so it is not `education`). Not mapped:
  county and nationality (free text, not in the deposit), religious affiliation (not in the
  deposit), the social-status ladder and spirituality. Domain: no persona field is a trust
  or a health-behaviour item, and the advice names no persona category.

* INDEPENDENT REFERENCE (tests/test_gen_osf_m8zhk.py), all from the BUILT rows (arm from the
  factors, answers from the responses, persona from the persona extras), with only the
  attention check joined from the .sav by participant, to the manuscript's 925 UK people:
  Table 1's UK age, education, political orientation and religiosity means and SDs and its
  50.8% women; the UK source effect on trust (mean of trust and reality), d = 0.66; and Table
  2's UK models, source x political orientation t(920) = 2.85 with the four simple means
  at +-1 SD (science 5.90 and 5.66, government 4.80 and 5.05, SEs .09 .08 .08 .09) and source
  x religiosity t = 0.78. Coefficients cannot see the condition's words (ledger: EFXNLX);
  they check the arm's source, the trust and reality ties and the persona.

Jev (scripts/recipe_prep.py) was not run: it is a paid call, and the assignment column is
named by its own values and the authors' script, the outcomes by the printout.
"""

from __future__ import annotations

import argparse
import io
import re
import sys
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_m8zhk"
EXPERIMENT = "covid_advice"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "df_OSF.sav"
DOCX = RAW / "Covid_compliance_UK.docx"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
DERIVED = RAW / DATA_FILE
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

UK = 1
UK_N = 937

# .sav Condition -> (code in the data file, printout block tag, condition_num, source, certainty)
ARMS: dict[str, tuple[int, str, int, str, str]] = {
    "Science_certain": (1, "SC", 0, "science", "certain"),
    "Science_uncertain": (2, "SU", 1, "science", "uncertain"),
    "Government_certain": (3, "GC", 2, "government", "certain"),
    "Government_uncertain": (4, "GU", 3, "government", "uncertain"),
}
PRINTOUT_BLOCK = {
    "SC": "Condition_Scientific_findings_Certain",
    "SU": "Condition_Scientific_findings_Uncertain",
    "GC": "Condition_UK_government_Certain",
    "GU": "Condition_UK_government_Uncertain",
}
# The recall check's right answer for each source (not built; evidence for the mapping).
SOURCE_ANSWER = {"science": 4, "government": 2}
MECHANICS = (
    "After reading the information, you will be asked some questions about its content, so "
    "please read the information carefully. These questions will appear on the next page."
)

# (data column, .sav x-variable holding the as-fielded code, grid item number)
GRID: list[tuple[str, str, int]] = [
    ("face", "xface", 1),
    ("hands", "xhands", 2),
    ("space", "xspace", 3),
    ("places", "xplaces", 4),
]
OUTCOME_COLUMNS = [c for c, _, _ in GRID] + ["trust", "reality"]

# Persona: (field, data column, .sav variable)
PERSONA_SCALES: dict[str, tuple[str, int]] = {
    # .sav variable -> (field name, top code); end labels read from the .sav
    "Religiosity": ("religiosity", 7),
    "Politics_social": ("left_right_self_placement_on_social_issues", 10),
    "Politics_economy": ("left_right_self_placement_on_economic_issues", 10),
}
GENDER_MISSING = [6]  # "Prefer not to say"

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "—": "-", "–": "-", "\xa0": " "}


def typography(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The printout
# ---------------------------------------------------------------------------


@cache
def paragraphs() -> list[tuple[str, int]]:
    """The .docx's paragraphs in order: (text with \\n for line breaks, pictures in it)."""
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
    out: list[tuple[str, int]] = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        text: list[str] = []
        pictures = 0
        for tok in re.finditer(r"<w:t(?: [^>]*)?>([^<]*)</w:t>|<w:br/>|<w:tab/>|<w:drawing>", p):
            s = tok.group(0)
            if s == "<w:br/>":
                text.append("\n")
            elif s == "<w:tab/>":
                text.append("\t")
            elif s == "<w:drawing>":
                pictures += 1
            else:
                text.append(tok.group(1))
        out.append(("".join(text), pictures))
    assert sum(n for _, n in out) == 10, "the printout's grid icons"
    return out


def _find(tag: str) -> int:
    hits = [i for i, (t, _) in enumerate(paragraphs()) if t.startswith(tag + " ")]
    assert len(hits) == 1, (tag, hits)
    return hits[0]


def _question(tag: str, stop: str, pictures_allowed: bool = False) -> str:
    """Text of question `tag`: its paragraph and any untagged ones up to `stop`.

    Pictures are refused unless allowed: the grids carry the printout's shuffle icon,
    the introduction and the advice must carry none.
    """
    i, j = _find(tag), _find(stop)
    chunk = paragraphs()[i:j]
    if not pictures_allowed:
        assert all(n == 0 for _, n in chunk), (tag, "picture inside stimulus text")
    return "\n".join(t for t, _ in chunk)[len(tag) + 1 :]


INSTR_TAG = {"SC": "instr_SC", "SU": "instr_SU", "GC": "instr_GC", "GU": "instr_GU"}
STIM_STOP = {"SC": "timing_SC", "SU": "timing_SU", "GC": "timing_GOVC", "GU": "timing_GU"}
TRUST_TAG = {"SC": "trust_SC", "SU": "trustSU", "GC": "trustGC", "GU": "trustGU"}
REALITY_TAG = {"SC": "reality_SC", "SU": "realitySU", "GC": "reality_GC", "GU": "reality_GU"}
CONF_TAG = {"SC": "confidenceSC", "SU": "confidenceSU", "GC": "confidenceGC", "GU": "confidenceGU"}
GRID_TAG = {"SC": "compliance_1SC", "SU": "compliance_1SU", "GC": "compliance_1GC"}
GRID_TAG["GU"] = "compliance_1GU"
GRID_STOP = {"SC": "Compliance_2SC", "SU": "Compliance_2SU", "GC": "Compliance_2GC"}
GRID_STOP["GU"] = "Compliance_2GU"


def block_of(tag: str) -> str:
    """The printout block a question tag sits in."""
    i = _find(tag)
    for t, _ in reversed(paragraphs()[:i]):
        if t.startswith("Start of Block: "):
            return t[len("Start of Block: ") :]
    raise AssertionError(tag)


def introduction(block: str) -> str:
    raw = typography(_question(INSTR_TAG[block], f"{block}_stim"))
    assert raw.endswith(MECHANICS), (block, raw)
    return raw[: -len(MECHANICS)].strip()


def advice(block: str) -> list[str]:
    """The advice paragraph by paragraph: opening sentence, six actions, closing sentence."""
    raw = _question(f"{block}_stim", STIM_STOP[block])
    lines = [typography(s) for s in raw.split("\n")]
    lines = [s for s in lines if s]
    assert len(lines) == 8, (block, lines)
    for n, line in enumerate(lines[1:7], start=1):
        assert line.startswith(f"{n}. "), (block, line)
    assert lines[7].startswith("Specifically, ")
    return lines


def arm_text(block: str) -> str:
    return "\n\n".join([introduction(block), *advice(block)])


def check_structure() -> None:
    """The four arms differ only where the design says, plus the two recorded slips."""
    for block, tag in INSTR_TAG.items():
        assert block_of(tag) == PRINTOUT_BLOCK[block]
    science = "This information was taken from a scientific article that recently appeared in "
    science += "the Journal of Medicine."
    gov = "This information was taken from a recent briefing delivered by the UK government "
    gov += "led by Boris Johnson."
    opening = "we would like to present you with some information about measures designed to "
    opening += "help prevent the spread of Covid-19."
    for block in ("SC", "SU"):
        assert introduction(block) == f"{opening[0].upper()}{opening[1:]} {science}"
    for block in ("GC", "GU"):
        assert introduction(block) == f"Now, {opening} {gov}"
    a = {b: advice(b) for b in INSTR_TAG}
    for b, lines in a.items():
        who = "scientific findings" if b[0] == "S" else "government reports"
        verb = "will" if b[1] == "C" else "may"
        assert lines[0] == (
            f"The {who} indicate that the following actions {verb} prevent the spread of the virus:"
        ), (b, lines[0])
        show = "the scientific data show" if b[0] == "S" else "the government reports show"
        pot = "potentially " if b[1] == "U" else ""
        assert lines[7] == (
            f"Specifically, {show} that the above actions {pot}reduce the risk of catching or "
            f"passing the virus on and {pot}prevent the spread of droplets carrying the virus."
        ), (b, lines[7])
    # The six actions are the same in every arm, except "Washing hands" in SC alone.
    assert a["SU"][1:7] == a["GC"][1:7] == a["GU"][1:7]
    assert a["SC"][1] == a["SU"][1].replace("Washing your hands", "Washing hands")
    assert a["SC"][2:7] == a["SU"][2:7]


# ---- outcomes from the printout ----


def grid() -> tuple[str, list[str], tuple[str, str]]:
    """(stem, the four items, (min label, max label)), asserted equal across arms."""
    seen = set()
    for block, tag in GRID_TAG.items():
        raw = _question(tag, GRID_STOP[block], pictures_allowed=True)
        lines = [typography(s) for s in raw.split("\n")]
        stem = lines[0]
        rest = [typography(t) for t, _ in paragraphs()[_find(tag) + 1 : _find(GRID_STOP[block])]]
        choices = [s for s in rest if re.fullmatch(r"\d( - .+)? \(\d\)", s)]
        items = [m.group(1) for s in rest if (m := re.fullmatch(r"(I will .+) \((\d)\)", s))]
        assert [c.split(" (")[0] for c in choices] == [
            "1 - Very unlikely",
            "2",
            "3",
            "4",
            "5 - Very likely",
        ], choices
        lo, hi = choices[0].split(" - ")[1][:-4], choices[-1].split(" - ")[1][:-4]
        seen.add((stem, tuple(items), (lo, hi)))
    assert len(seen) == 1, seen
    stem, items, labels = seen.pop()
    return stem, list(items), labels


def scale_labels(tag: str, stop: str) -> tuple[str, str]:
    """End labels of a 1-7 single-choice question, from the printout."""
    rest = [typography(t) for t, _ in paragraphs()[_find(tag) + 1 : _find(stop)]]
    opts = [s for s in rest if re.fullmatch(r".+ \(\d\)", s)]
    assert len(opts) == 7, (tag, opts)
    lo = re.fullmatch(r"1 - (.+) \(1\)", opts[0])
    hi = re.fullmatch(r"7 - (.+) \(7\)", opts[-1])
    assert lo and hi, opts
    return lo.group(1), hi.group(1)


def trust_question(block: str) -> str:
    return typography(paragraphs()[_find(TRUST_TAG[block])][0])[len(TRUST_TAG[block]) + 1 :]


def reality_question(block: str) -> str:
    return typography(paragraphs()[_find(REALITY_TAG[block])][0])[len(REALITY_TAG[block]) + 1 :]


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(SAV))
    return df, meta


@cache
def sample() -> pd.DataFrame:
    df, meta = deposit()
    assert meta.variable_value_labels["country"][1.0] == "uk"
    uk = df[df["country"] == UK].copy()
    assert len(uk) == UK_N and uk["ps"].is_unique
    assert set(uk["Condition"]) == set(ARMS)
    return uk


def check_data() -> None:
    """The .sav's columns are what the printout says they are."""
    uk = sample()
    _, meta = deposit()
    labels = meta.variable_value_labels
    _, items, _ = grid()
    for (col, xvar, n), item in zip(GRID, items, strict=True):
        assert typography(meta.column_names_to_labels[xvar]) == item, (xvar, item)
        assert n == items.index(item) + 1
        assert labels[xvar] == {1.0: "1 - Very unlikely", 2.0: "2", 3.0: "3", 4.0: "4"} | {
            7.0: "5 - Very likely"
        }
        recoded = uk[xvar].map({1: 1, 2: 2, 3: 3, 4: 4, 7: 5})
        assert recoded.notna().all() and (recoded == uk[col]).all(), col
    assert typography(meta.column_names_to_labels["trust"]) == trust_question("SC")
    assert typography(meta.column_names_to_labels["reality"]) == reality_question("SC")
    for var in ("trust", "reality"):
        lab = labels[var]
        assert sorted(lab) == [float(k) for k in range(1, 8)]
    # The recall check agrees with the arm's source, arm by arm.
    for name, (_, _, _, source, _) in ARMS.items():
        arm = uk[uk["Condition"] == name]
        share = (arm["source_check"] == SOURCE_ANSWER[source]).mean()
        assert share > 0.75, (name, share)
    # xtravel / xhome: the two readings of code 5 (not built; see docstring).
    for x, own in (("xtravel", "travel"), ("xhome", "home")):
        assert labels[x][5.0] == "5 - Very likely" and 6.0 not in labels[x]
        assert uk.loc[uk[x] == 5, own].isna().all()


def derive() -> pd.DataFrame:
    uk = sample()
    _, meta = deposit()
    out = pd.DataFrame({"participant_id": uk["ps"].astype(int).to_numpy()})
    out["condition"] = uk["Condition"].map({k: v[0] for k, v in ARMS.items()}).to_numpy()
    for col in OUTCOME_COLUMNS:
        v = uk[col]
        hi = 5 if col in {c for c, _, _ in GRID} else 7
        assert v.notna().all() and v.between(1, hi).all() and (v == v.round()).all(), col
        out[col] = v.astype(int).to_numpy()
    assert uk["age"].between(18, 88).all()
    out["age"] = uk["age"].astype(int).to_numpy()
    assert set(uk["gender"]) <= set(meta.variable_value_labels["gender"])
    out["gender"] = uk["gender"].astype(int).to_numpy()
    for var, (_, top) in PERSONA_SCALES.items():
        v = uk[var]
        assert v.dropna().between(1, top).all()
        out[var] = pd.array(v.astype("Int64").tolist(), dtype="Int64")
    edu = uk["edu"]
    assert edu.notna().all() and (edu == edu.round()).all()
    out["edu"] = edu.astype(int).to_numpy()
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

LICENCE = (
    "CC BY 4.0 ('CC-By Attribution 4.0 International'), the licence of OSF node m8zhk (https://osf.io/m8zhk/, "
    "read via the OSF API on 11 Dec 2026)."
)
TITLE = (
    "Covid-19 prevention advice said to come from a scientific journal or from the UK "
    "government, stated as certain or uncertain, then intentions to follow it and trust in it "
    "(Prolific, UK, November 2020)"
)
NOTES = """\
Zarzeczna N, Hanel PHP, Rutjens BT, Bono SA, Chen Y-C & Haddock G, "Scientists, speak up!
Source impacts trust in health advice across five countries", Journal of Experimental
Psychology: Applied 30(3), 430-441 (2024). Data and materials: OSF m8zhk (CC BY 4.0).

GENERATED by scripts/gen_osf_m8zhk.py; every judgement is in its docstring. Prolific, UK,
end of November 2020. One screen of Covid-19 prevention advice (six actions), said to come
from "a scientific article that recently appeared in the Journal of Medicine" or "a recent
briefing delivered by the UK government led by Boris Johnson", and saying the actions "will"
or "may" prevent the spread. Built: all 937 UK respondents (the US, Canadian, Malaysian and
Taiwanese samples are not).

WORDING: the UK Qualtrics printout (Covid_compliance_UK.docx), word-for-word. Left out of
the introduction: its closing sentences about questions appearing on the next page
(mechanics). Kept as printed: the government introductions begin "Now, we would like" and
the science ones "We would like"; Science_certain's first action reads "Washing hands" where
the others read "Washing your hands".

OUTCOMES: four intentions "in the coming days" (face covering, hand washing, distancing,
being at places with other people), 1-5, and two judgements of the advice (how trustworthy,
worded for its source, and how likely it reflects reality), 1-7. Not built: self-isolating
after travel and working at home (the deposit and the authors' own recode disagree on
whether code 5 is "Very likely" or "Not applicable"), confidence in "the two previous
questions" (refers to other rows), and the certainty and source manipulation checks.

PERSONA: age, gender, religiosity (1-7), left-right self-placement on social and on economic
issues (1-10) and years of formal education, all asked at the end of the survey.

REFERENCE: the manuscript's UK figures (Table 1 sample description, d = 0.66 for source on
trust, Table 2's source x political orientation and source x religiosity models) are
reproduced from the built rows; see tests/test_gen_osf_m8zhk.py."""


def _end(label: str) -> str:
    """'1 - Not religious at all' -> 'Not religious at all'; 'Very religious - 7' -> 'Very religious'."""
    m = re.fullmatch(r"\d+ - (.+)|(.+) - \d+|(\D+)", label.strip())
    assert m, label
    return next(g for g in m.groups() if g)


def persona_rewrite() -> dict[str, dict[int, str]]:
    _, meta = deposit()
    labels = meta.variable_value_labels
    out: dict[str, dict[int, str]] = {}
    g = {int(k): v for k, v in labels["gender"].items()}
    assert g == {1: "Woman", 2: "Man", 3: "Other, please specify:", 6: "Prefer not to say"}
    out["gender"] = {k: v.removesuffix(", please specify:") for k, v in g.items() if k != 6}
    for var, (_, top) in PERSONA_SCALES.items():
        lab = {int(k): v for k, v in labels[var].items()}
        assert sorted(lab) == list(range(1, top + 1)), var
        lo, hi = _end(lab[1]), _end(lab[top])
        out[var] = {k: f"{k} on a scale from 1 ({lo}) to {top} ({hi})" for k in range(1, top + 1)}
    return out


def arms() -> list[dict[str, Any]]:
    out = []
    for code, block, num, source, certainty in sorted(ARMS.values(), key=lambda a: a[2]):
        arm: dict[str, Any] = {
            "raw_values": {"condition": code},
            "condition_num": num,
            "factors": {"source": source, "certainty": certainty},
            "text": arm_text(block),
        }
        if source == "government":
            arm["items"] = {4: {"outcome_question": trust_question(block)}}
        out.append(arm)
    return out


def outcomes() -> list[dict[str, Any]]:
    stem, items, (lo, hi) = grid()
    out: list[dict[str, Any]] = [
        {
            "var": col,
            "task_num": i,
            "question": f"{stem} {item}",
            "scale": {"min": 1, "max": 5, "min_label": lo, "max_label": hi},
        }
        for i, ((col, _, _), item) in enumerate(zip(GRID, items, strict=True))
    ]
    # Trust: the science wording is the default; government arms override it.
    assert trust_question("SC") == trust_question("SU")
    assert trust_question("GC") == trust_question("GU") != trust_question("SC")
    assert len({reality_question(b) for b in INSTR_TAG}) == 1
    tlo, thi = scale_labels(TRUST_TAG["SC"], REALITY_TAG["SC"])
    for b in INSTR_TAG:
        assert scale_labels(TRUST_TAG[b], REALITY_TAG[b]) == (tlo, thi)
        assert scale_labels(REALITY_TAG[b], CONF_TAG[b]) == scale_labels(
            REALITY_TAG["SC"], CONF_TAG["SC"]
        )
    rlo, rhi = scale_labels(REALITY_TAG["SC"], CONF_TAG["SC"])
    out.append(
        {
            "var": "trust",
            "task_num": 4,
            "question": trust_question("SC"),
            "scale": {"min": 1, "max": 7, "min_label": tlo, "max_label": thi},
        }
    )
    out.append(
        {
            "var": "reality",
            "task_num": 5,
            "question": reality_question("SC"),
            "scale": {"min": 1, "max": 7, "min_label": rlo, "max_label": rhi},
        }
    )
    return out


def recipe() -> dict[str, Any]:
    check_structure()
    check_data()
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": NOTES,
        "condition": {
            "source_vars": ["condition"],
            "factors": ["source", "certainty"],
            "considered_and_rejected": {
                "xtravel": "self-isolating after travel: the deposit labels code 5 'Very "
                "likely' while the authors' own recode and the paper's counts treat it as "
                "'Not applicable'; cannot be determined",
                "xhome": "working at home: as xtravel",
                "confidence": "asks about 'the two previous questions', other rows' answers",
                "certainty_check": "manipulation check",
                "source_check": "recall check",
            },
            "arms": arms(),
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            "gender": "gender",
            **{field: var for var, (field, _) in PERSONA_SCALES.items()},
            "years_of_formal_education": "edu",
        },
        "persona_missing": {"gender": GENDER_MISSING},
        "persona_label_rewrite": persona_rewrite(),
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def same_csv(wide: pd.DataFrame) -> bool:
    if not DERIVED.exists():
        return False
    on_disk = pd.read_csv(DERIVED)
    return bool(on_disk.equals(pd.read_csv(io.StringIO(wide.to_csv(index=False)))))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if recipe or data differ")
    args = ap.parse_args()
    wide = derive()
    text = render()
    if args.check:
        ok, ok_csv = RECIPE.exists() and RECIPE.read_text() == text, same_csv(wide)
        print(f"recipe {'matches' if ok else 'DIFFERS'}; data {'matches' if ok_csv else 'DIFFERS'}")
        return 0 if ok and ok_csv else 1
    wide.to_csv(DERIVED, index=False)
    RECIPE.write_text(text)
    print(f"wrote {DERIVED.relative_to(REPO)} {wide.shape} and {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
