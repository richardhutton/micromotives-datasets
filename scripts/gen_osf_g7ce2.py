#!/usr/bin/env python3
"""Write recipes/osf_g7ce2_{uk,us,other}.yaml: the first Allais problem (a certain $1,000,000
against a gamble on $5,000,000, $1,000,000 or nothing), answered in English by Prolific samples
in 16 countries ("Large-scale multinational replication study of the Allais paradox", OSF node
g7ce2, Yuan-Na Huang and Jia-Tao Ma).

    uv run python scripts/gen_osf_g7ce2.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_g7ce2.py           # write the three recipes
    uv run python scripts/gen_osf_g7ce2.py --check   # exit 1 if any recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_g7ce2/, gitignored; every file of OSF node g7ce2, fetched through the OSF
API on 28 Dec 2026; the node has two folders, data/ and materials/, no components, no wiki,
no registration, no linked preprint)
  questionnaire.docx (materials, OSF file d7vp8)   THE AUTHORITY ON EVERY WORD BELOW. Two
        sections: "China (Chinese version)" and "Other countries (Italy, Canada, Germany,
        America, Netherlands, UK, Sweden, France, Span, Australia, South Africa, Nigeria,
        Singapore, India, Malaysia, Philippines) (English version)". Read here from its XML
        (paragraphs, tabs kept), not retyped. Its English section as text is written by --prep
        to osf_g7ce2_instrument.txt, cited in the notes so scripts/review_build.py finds it.
  Allais_paradox_data.csv (data)   10,201 people, one row each: country, Problem_1 (0 =
        option A, 1 = option B), Problem_2 (0 = C, 1 = D), Allais_type_choice, gender, age,
        education, family_income, ladder, and country-level columns (COVID-19 category, GDP,
        Hofstede classes). No participant id, no date, no order column.
  readme.docx (data)   the column key above, word-for-word.
  SI.pdf (materials, "Supplementary Information.pdf")   Extended Table 1: per country, the
        2x2 of Problem 1 by Problem 2 with totals: THE ANSWER KEY (tests/test_gen_osf_g7ce2.py).
  culture dimension.docx (materials)   which countries fall in which Hofstede class; not used.
  The paper itself was not found (searched 28 Dec 2026 by title, authors and design); the SI
  and the deposit are the only published account.

LICENCE. None stated: OSF node g7ce2 carries no licence (node_license null; OSF API, read 28
Dec 2026). A missing licence does not block a private build (rich, 9 Nov 2026).

THE DESIGN. Everyone answered both problems, nothing randomised: the questionnaire prints the
consent page, Problem 1, Problem 2, the COVID-19 ladder, then sex, year of birth, education and
family income. Problem 1: Prospect A, $1,000,000 for certain, against Prospect B, 0.10 of
$5,000,000, 0.89 of $1,000,000, 0.01 of $0. Problem 2 (the reduced-odds pair): Prospect C, 0.11
of $1,000,000, against Prospect D, 0.10 of $5,000,000. Dollars in every version.

WHICH COUNTRIES. The English section's own heading names the 16 non-China countries; the data's
17 country labels are those 16 plus China (asserted; the data spells "America", "French",
"Spain" where the heading says America, France, Span). China answered the Chinese version and is
out of scope (non-English instruments are not built). So all 9,159 non-China people are built,
in three recipes split by population (CONVENTIONS, "Population"): `uk` (1,012, UK), `us`
(1,017, US) and `other` (the 14 remaining countries, 7,130 people, General), every word the
same in all three. In `other` the respondent's country is a persona extra, named as the
heading names it, so "French" -> France (the heading's "Span" is a typo the data spells right,
so Spain stays Spain); in `uk` and `us` it is constant and left out.

PROBLEM 2 IS NOT BUILT (the instruction to the builder: build it only if a fielded source
states the button labels as shown). Its stem in the English questionnaire names "Prospects C
and D" and lists Prospect C and Prospect D, but its two answer buttons read "Prospect A" and
"Prospect B" (asserted below; each after a radio circle), word-for-word the buttons of Problem 1. The Chinese version
prints 选项C / 选项D, and the readme and SI code and report C/D, but none of those is the English
screen. There is no .qsf, no screenshot, and no paper to settle it; the SI shows no screen. A
row would have to state labels that may not be the ones respondents clicked, so Problem 2 is
left out for every country, and Problem_2 and Allais_type_choice are not built. (The Chinese
version's Prospect C also reads 0.10, not 0.11, a second sign the documents were edited apart.)

ORDER. Not recorded, and nothing says it was randomised: the questionnaire is one fixed page
sequence with Problem 1 first. Problem 1 is built as what it was, the first task after the
consent page; its row cites no position (CONVENTIONS, "Sequence signposting"), so the
questionnaire's sentence "Problem 1 has two alternative prospects (Prospects A and B)." is
left out: its "Problem 1" is a numbered self-reference, and everything else it says (two
prospects, named A and B) is on the lines that follow.

THE CONDITION, word-for-word from the English section (typography normalised: each tab of the
printed columns is one space): one arm, the four lines of the two prospects as printed,

  Prospect A: complete certainty of a good outcome $1,000,000
  Prospect B: 0.10 probability of a very good outcome $5,000,000
  0.89 probability of a good outcome $1,000,000
  0.01 probability of a bad outcome $0

Left out: the consent page (study purpose, anonymity, "switch off phone/e-mail/music", the
Prolific ID box) as in osf_esxc4, and the numbered lead sentence above.
OUTCOME: the problem's own instruction, "Please indicate your preference by clicking on the
  appropriate prospect.", then OUR enumeration '1 means "Prospect A"; 2 means "Prospect B".',
  the two buttons as printed. Nominal, codes 1-2: data 0 (option A) -> 1, 1 (option B) -> 2.
  No factor: a single arm (the ukds_7886_wtp form), whose source_var is a constant column.

WHO IS BUILT. Everyone in the deposit outside China: the authors state no exclusion rule in the
deposit or the SI, and the deposit is their analysed sample (its per-country counts are the SI's
exactly; asserted in the test). Problem_1 is answered by everyone (asserted). Participant id:
the file's row number, which is all the deposit has.

PERSONA (all asked after the problems):
  - age <- age (the authors' computation; the questionnaire asked year of birth). Blank for 19
    people, left absent. One person (India, `other`) is 99; kept as the authors kept it.
  - sex <- gender ("What is your sex?" Male / Female; readme 1 = male, 2 = female). Blank for
    19, absent.
  - education <- education, in the authors' four merged levels, labelled word-for-word from the
    readme ("below high school", "high school", "associate/ bachelor's degree in college",
    "master's degree or above"). The questionnaire offered eight, and where "Some college but
    no degree" went is not stated, so the crosswalk (scheme osf_g7ce2, merges only) keeps both
    possibilities true: below high school -> Less than high school; high school -> Below degree
    level (not further distinguished); associate/bachelor's -> Some college to bachelors (not
    further distinguished); master's or above (incl. Doctoral and Professional degree) ->
    Bachelors to postgraduate. Blank for 23, absent.
  - extra family_income_compared_with_other_families <- family_income, the questionnaire's
    five options without their "1)" numbering ("Far below average" ... "Far above average").
  - extra covid_coping_ladder_1_worst_10_best <- ladder (the 'ladder in the water' rung for
    coping with COVID-19, 10 = best off), the digits as recorded.
  - extra country (`other` only), as above.
  LEFT OUT: the country-level columns (COVID19_category, GDPpc, the six Hofstede classes): facts
  about the country, not answers by the person.

BACKGROUND. No entry in data/catalog/backgrounds.json: who ran the English survey and when are
not stated anywhere in the deposit (the English consent names no one; the Chinese consent names
the Institute of Psychology, Chinese Academy of Sciences, for the Chinese version only; the
ladder places it during the COVID-19 pandemic, but no month is given). Not guessed.

JEV. scripts/recipe_prep.py cannot read this deposit (a cleaned CSV with numeric codes and a
readme). Its four questions are answered from the files: no assignment column (one arm); the
persona is the block above; the non-answers are the deposit's blanks; no directives.

ANSWER KEY (tests/test_gen_osf_g7ce2.py): the SI's Extended Table 1, per country, the number
choosing Prospect A in Problem 1 and the country total, recomputed from the BUILT rows.
"""

from __future__ import annotations

import argparse
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_g7ce2"
RAW = REPO / "data" / "raw" / STUDY_ID
DOCX = RAW / "questionnaire.docx"
DATA = RAW / "Allais_paradox_data.csv"
DEPOSIT_PEOPLE = 10201

LICENCE = (
    "None stated: OSF node g7ce2 carries no licence (node_license null; OSF API, read 28 Dec "
    "2026). A missing licence does not block a private build (rich, 9 Nov 2026)."
)
SOURCE = (
    '"Large-scale multinational replication study of Allais paradox", OSF node g7ce2 '
    "(https://osf.io/g7ce2/), Yuan-Na Huang and Jia-Tao Ma; data, readme, questionnaire and "
    "Supplementary Information deposited 2021. No paper found."
)

ENGLISH_HEADING = (
    "Other countries (Italy, Canada, Germany, America, Netherlands, UK, Sweden, France, Span, "
    "Australia, South Africa, Nigeria, Singapore, India, Malaysia, Philippines)（English version）"
)
# The data's country label -> the heading's name, for every English-version country.
COUNTRY_NAME = {
    "Italy": "Italy",
    "Canada": "Canada",
    "Germany": "Germany",
    "America": "America",
    "Netherlands": "Netherlands",
    "UK": "UK",
    "Sweden": "Sweden",
    "French": "France",
    "Spain": "Spain",  # the heading's "Span" is its typo
    "Australia": "Australia",
    "South Africa": "South Africa",
    "Nigeria": "Nigeria",
    "Singapore": "Singapore",
    "India": "India",
    "Malaysia": "Malaysia",
    "Philippines": "Philippines",
}
# recipe key -> (data country labels, people, population words for the title)
RECIPES: dict[str, tuple[list[str], int, str]] = {
    "uk": (["UK"], 1012, "United Kingdom"),
    "us": (["America"], 1017, "United States"),
    "other": (
        sorted(c for c in COUNTRY_NAME if c not in ("UK", "America")),
        7130,
        "14 other countries",
    ),
}

PROBLEM_1 = [
    "Problem 1 has two alternative prospects (Prospects A and B).",
    "Prospect A: complete certainty of a good outcome\t\t$1,000,000",
    "Prospect B: 0.10 probability of a very good outcome\t$5,000,000",
    "0.89 probability of a good outcome\t\t$1,000,000",
    "0.01 probability of a bad outcome\t\t$0",
    "Please indicate your preference by clicking on the appropriate prospect.",
    "〇 Prospect A",
    "〇 Prospect B",
]
PROBLEM_2 = [
    "Problem 2 has two alternative prospects (Prospects C and D):",
    "Prospect C: 0.11 probability of a good outcome\t\t$1,000,000",
    "0.89 probability of a bad outcome\t\t     $0",
    "Prospect D: 0.10 probability of a very good outcome\t$5,000,000",
    "0.90 probability of a bad outcome\t\t     $0",
    "Please indicate your preference by clicking on the appropriate prospect.",
    # The buttons the docx prints under Prospects C and D: the reason Problem 2 is not built.
    "〇 Prospect A",
    "〇 Prospect B",
]
EDUCATION = {
    1: "below high school",
    2: "high school",
    3: "associate/ bachelor's degree in college",
    4: "master's degree or above",
}
FAMILY_INCOME_OPTIONS = [
    "1) Far below average",
    "2) Below average",
    "3) Average",
    "4) Above average",
    "5) Far above average",
]
SEX = {1: "Male", 2: "Female"}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def paragraphs() -> list[str]:
    """Every paragraph of the questionnaire, tabs kept, as Word stores it."""
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode()
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        t = re.sub(r"<w:tab/>", "\t", p)
        t = re.sub(r"<w:br/>", "\n", t)
        t = re.sub(r"<[^>]+>", "", t)
        t = t.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        t = t.replace("&apos;", "'").replace("&quot;", '"')
        out.append(t)
    return out


@cache
def english() -> list[str]:
    """The English section: from its heading to the end."""
    paras = paragraphs()
    starts = [i for i, p in enumerate(paras) if p.strip().startswith("Other countries (")]
    assert len(starts) == 1, starts
    return paras[starts[0] :]


def _block(lines: list[str], first: str, n: int) -> list[str]:
    i = lines.index(first)
    return lines[i : i + n]


def check_instrument() -> None:
    sec = english()
    assert re.sub(r"\s+", "", sec[0]) == re.sub(r"\s+", "", ENGLISH_HEADING), sec[0]
    assert _block(sec, PROBLEM_1[0], len(PROBLEM_1)) == PROBLEM_1
    assert _block(sec, PROBLEM_2[0], len(PROBLEM_2)) == PROBLEM_2
    # Problem 1 comes before Problem 2, and the instruction is the only one after the prospects.
    assert sec.index(PROBLEM_1[0]) < sec.index(PROBLEM_2[0])
    i = sec.index(
        "Compared with other families in general, would you say your family income is\xa0"
    )
    assert sec[i + 1 : i + 6] == ["〇 " + o for o in FAMILY_INCOME_OPTIONS], sec[i + 1 : i + 6]
    assert "What is your sex?" in [s.strip() for s in sec]
    # The heading's 16 countries are the data's 16 non-China labels, spelled as mapped.
    named = re.search(r"\((.*?)\)", ENGLISH_HEADING)
    assert named
    assert sorted(n.strip() for n in named.group(1).split(",")) == sorted(
        "Span" if v == "Spain" else v for v in COUNTRY_NAME.values()
    )


def _line(s: str) -> str:
    """Typography only: a run of tabs (and the spaces padding them) becomes one space."""
    return re.sub(r"[ ]*\t[\t ]*", " ", s).strip()


def condition_text() -> str:
    return "\n".join(_line(s) for s in PROBLEM_1[1:5])


def outcome_question() -> str:
    a, b = (s.removeprefix("〇 ") for s in PROBLEM_1[6:8])
    return f'{PROBLEM_1[5]} 1 means "{a}"; 2 means "{b}".'


def extract() -> str:
    return "\n".join(english()) + "\n"


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    d = pd.read_csv(DATA)
    assert len(d) == DEPOSIT_PEOPLE
    assert set(d["country"]) == set(COUNTRY_NAME) | {"China"}
    assert d["Problem_1"].isin([0, 1]).all() and d["Problem_2"].isin([0, 1]).all()
    assert (d["Allais_type_choice"] == ((d["Problem_1"] == 0) & (d["Problem_2"] == 1))).all()
    built = [c for k in RECIPES for c in RECIPES[k][0]]
    assert sorted(built) == sorted(COUNTRY_NAME) and len(set(built)) == len(built)
    return d


def country_rows(key: str) -> pd.DataFrame:
    labels, people, _ = RECIPES[key]
    d = deposit()
    c = d[d["country"].isin(labels)]
    assert len(c) == people, (key, len(c))
    assert c["gender"].dropna().isin([1, 2]).all()
    assert c["education"].dropna().isin(list(EDUCATION)).all()
    assert c["family_income"].dropna().isin([1, 2, 3, 4, 5]).all()
    assert c["ladder"].dropna().isin(range(1, 11)).all()
    age = c["age"].dropna()
    assert (age % 1 == 0).all() and age.between(18, 99).all()
    return c


def _text(v: Any, labels: dict[int, str]) -> str:
    return "" if pd.isna(v) else labels[int(v)]


def code(key: str) -> pd.DataFrame:
    c = country_rows(key)
    income = {i + 1: o.split(") ", 1)[1] for i, o in enumerate(FAMILY_INCOME_OPTIONS)}
    out = pd.DataFrame({"pid": [str(i) for i in c.index]})
    out["problem"] = 1
    out["choice_problem_1"] = c["Problem_1"].map({0: 1, 1: 2}).values
    out["age"] = c["age"].astype("Int64").values
    out["sex"] = [_text(v, SEX) for v in c["gender"]]
    out["education"] = [_text(v, EDUCATION) for v in c["education"]]
    out["family_income_compared_with_other_families"] = [
        _text(v, income) for v in c["family_income"]
    ]
    out["covid_coping_ladder_1_worst_10_best"] = [
        "" if pd.isna(v) else str(int(v)) for v in c["ladder"]
    ]
    if key == "other":
        out["country"] = c["country"].map(COUNTRY_NAME).values
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe_path(key: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{key}.yaml"


def coded_path(key: str) -> Path:
    return RAW / f"{STUDY_ID}_{key}.csv"


def extract_path() -> Path:
    return RAW / f"{STUDY_ID}_instrument.txt"


def title(key: str) -> str:
    return (
        "The Allais paradox, first problem: a certain $1,000,000 or a gamble on $5,000,000, "
        f"$1,000,000 or nothing ({RECIPES[key][2]}, English-language Prolific sample of a "
        "17-country replication)"
    )


def notes(key: str) -> str:
    labels, people, _ = RECIPES[key]
    where = (
        "the 14 countries other than the UK and the US that answered the English version ("
        + ", ".join(COUNTRY_NAME[c] for c in labels)
        + "; country is a persona extra)"
        if key == "other"
        else f"deposit country '{labels[0]}'"
    )
    return (
        f"{SOURCE}\n\nGENERATED by scripts/gen_osf_g7ce2.py; every judgement is in its "
        "docstring.\n\n"
        f"{people} people, {where}, everyone the deposit holds there. Each answered Allais's "
        "Problem 1 then Problem 2, in a fixed sequence; only Problem 1 is built. Problem 2 is "
        "NOT built: in the English questionnaire its stem names Prospects C and D but its two "
        "buttons read 'Prospect A' and 'Prospect B', and no fielded source (no .qsf, no "
        "screenshot, no paper) says which labels the screen showed.\n\n"
        "TEXT. Word-for-word from the English section of data/raw/osf_g7ce2/questionnaire.docx "
        f"(that section as text: data/raw/osf_g7ce2/{extract_path().name}), each tab one "
        "space. The arm: the four lines of the two prospects. The outcome: the problem's own "
        "instruction and our enumeration of its two buttons. Left out: the consent page and "
        "Prolific ID box, and the lead sentence 'Problem 1 has two alternative prospects "
        "(Prospects A and B).' (a numbered position; the prospects are named on their own "
        "lines).\n\n"
        "PERSONA. age, sex, education (the authors' four merged levels), and as extra family "
        "income compared with other families and the COVID-19 coping ladder (1 worst, 10 best)"
        + (", and country." if key == "other" else ".")
    )


def recipe(key: str) -> dict[str, Any]:
    check_instrument()
    persona_map = {
        "age": "age",
        "sex": "sex",
        "education": "education",
        "family_income_compared_with_other_families": (
            "family_income_compared_with_other_families"
        ),
        "covid_coping_ladder_1_worst_10_best": "covid_coping_ladder_1_worst_10_best",
    }
    if key == "other":
        persona_map["country"] = "country"
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": key,
        "title": title(key),
        "data_file": coded_path(key).name,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(key),
        "condition": {
            "source_var": "problem",
            "considered_and_rejected": {
                "Problem_2": "the reduced-odds problem (Prospects C and D): its buttons read "
                "'Prospect A / Prospect B' in the English questionnaire and no fielded source "
                "settles what the screen showed",
                "Allais_type_choice": "derived from Problem_1 and Problem_2",
                "country-level columns": "COVID19_category, GDPpc and the six Hofstede classes "
                "describe the country, not the person",
            },
            "arms": [{"raw": 1, "condition_num": 0, "factors": {}, "text": condition_text()}],
        },
        "outcomes": [
            {
                "var": "choice_problem_1",
                "task_num": 0,
                "question": outcome_question(),
                "scale": {"min": 1, "max": 2, "nominal": True},
            }
        ],
        "response_recode": {1: 1, 2: 2},
        "missing_codes": [],
        "persona_map": persona_map,
    }


def render(key: str) -> str:
    return yaml.safe_dump(recipe(key), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    if args.prep:
        check_instrument()
        extract_path().write_text(extract())
        for key in RECIPES:
            data = code(key)
            data.to_csv(coded_path(key), index=False)
            print(f"wrote {coded_path(key).relative_to(REPO)} ({len(data)} people)")
        return 0
    status = 0
    for key in RECIPES:
        text = render(key)
        path = recipe_path(key)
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
