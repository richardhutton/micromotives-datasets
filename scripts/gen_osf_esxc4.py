#!/usr/bin/env python3
"""Write recipes/osf_esxc4_{uk,au,ie,us}.yaml: the classic Kahneman-Tversky (1979) risky
choices, in local currency, answered by English-language samples in the UK, Australia,
Ireland and the United States (Ruggeri et al., "Replicating patterns of prospect theory for
decision under risk", Nature Human Behaviour 4, 622-633, 2020).

    uv run python scripts/gen_osf_esxc4.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_esxc4.py           # write the four recipes
    uv run python scripts/gen_osf_esxc4.py --check   # exit 1 if any recipe differs

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_esxc4/, gitignored; every file of OSF node esxc4, "Prospect Theory
Replication v2 (Public)", fetched through the OSF API on 28 Dec 2026; the node has no
components)
  Survey Instruments/Prospect Theory Replication Survey Instruments All Languages.pdf
        151 pages, "Supplementary Material removed from manuscript: Instruments used": every
        country's survey in turn, headed "Prospect Theory Replication <language> - <country>".
        THE AUTHORITY ON EVERY WORD BELOW. Read by poppler (`pdftotext -layout`), and parsed
        here, not retyped: `items()` reads each English section's 17 items and their options.
  Analysis/data/modified_exclusions/pt_replication_modified_exclusions_data.csv
        4,098 people, the authors' final sample: one row each, the 17 choices (1 = Option A,
        the first listed; 0 = Option B), demographics, Country, Language, Sample (Direct or
        Paid, i.e. Prolific) and Presentation_Order. The authors' notebooks all read this file.
  Analysis/data/preregistered_exclusions/...csv   3,666 people, a subset of the above (the
        preregistered exclusions, which also dropped slow completers); not used.
  Analysis/data/data_column_key.xlsx   the column key: column k is survey item k, and names
        the 1979 problem each item replicates.
  Analysis/data/reference_value_by_country.xlsx   each country's reference amount (the
        1979 "3000" in local currency): UK 2,400, US 6,000, Ireland 3,000; Australia is not
        listed.
  Analysis/output/proportions_by_country.csv   the authors' per-country, per-item proportion
        choosing Option A: the answer key (tests/test_gen_osf_esxc4.py).
  Preregistration/, Analysis/code/ (the authors' notebooks), the rest of Analysis/output.
  osf_esxc4_<country>_instrument.txt (written by --prep): each English section of the PDF as
        pdftotext prints it, cited in the recipe's notes so scripts/review_build.py finds it
        (its file finder skips names containing "replication", as the PDF's does).
  The raw Qualtrics exports and the cleaning code are NOT deposited: the paper says the
  cleaning code "will be made publicly available", and the node holds only its output.

LICENCE. None stated: the OSF node esxc4 has no licence (node_license null; OSF API, read 28
Dec 2026). The paper's accepted manuscript is open (OSF preprint 2nyd6, CC BY). A missing
licence does not block a private build (rich, 9 Nov 2026).

THE DESIGN. Each person read the consent page and an Instructions page, then answered the 17
risky choices and the attention item, one per page, in an order randomised per person and
recorded (Presentation_Order, 18 entries; the attention item 18 sits sixth for every built
person, asserted, as the paper says), then the background questions. Every item is answered
by everyone: within-subject, nothing randomised but the order. Amounts are the 1979 amounts
scaled to the country's reference value (asserted: every amount in a country is the US amount
x reference / 6,000, so AU is x 1.2 of Ireland's, which matches the 1979 values), with that
country's currency sign; the probabilities are the same everywhere (asserted).

WHICH COUNTRIES. The deposit's Language column is English for exactly four countries
(Australia 282, Ireland 256, UK 290, USA 243; asserted), and the instrument PDF has exactly
four English sections, for the same four. Every other country was surveyed in its own
language and is out of scope (non-English instruments are not built here). One recipe per
country, because each country's words and amounts differ.

ITEMS 14 AND 15 ARE NOT BUILT FOR THE UK, AUSTRALIA OR IRELAND (the riskiest judgement here).
Each of those three sections prints THREE options under items 14 and 15, the middle one
starred: "*Some participants were shown this incorrect alternative for items 14 and 15,
instead of the correct alternative. This was corrected shortly after data collected had
commenced." The deposit does not say who saw which, and its coding hides it: column 14 is
blank for 142 English-language people and column 15 for 26, and the two blank sets are not
nested (in all 19 countries 37 blank on both, 187 on 14 only, 9 on 15 only; asserted). A
version fixed at one moment would make the people who saw it a time-ordered prefix for each
item, and two prefixes are always nested; so a blank is not "saw the incorrect version", it
is "chose the incorrect alternative" (which fits its content: on the gain item the starred
option is much better than Option A, on the loss item much worse, and 142 against 26 is
that pattern). It follows that a person coded 1 (Option A) on item 14 or 15 may have seen A
against the incorrect alternative or against the correct one, and nothing in the deposit
says which. A row's condition would then be a guess for an unknown share of the Option A
rows, so those two items are dropped whole for these three countries (dropping only the
ambiguous rows would leave only Option B answers). The US section prints two options for 14
and 15, with no star and no footnote, and no US answer is blank (asserted): the US was fielded
after the correction and both items are built.

THE CONDITION, word-for-word from the country's section (typography normalised: curly quotes
straightened; line breaks of the printout joined):
  Each arm (one per item), three parts, a blank line between them:
  1. The Instructions page without its last two sentences, "Once you move to the next question,
     you are not able to return to change an answer. When you are ready, please click the
     button below." (navigation). Kept: "You are about to be asked several questions about your
     own preferences. There are no right or wrong answers. Some questions may appear similar,
     but please answer each question on its own." Identical in all four sections (asserted).
     It is repeated in every arm rather than declared as shared_context, because the melt joins
     shared_context to the arm with a space, which would run it into the first option line.
     Left out: the consent page and the Prolific ID box.
  2. For items 11-13 only, the lead sentences before the question ("Imagine ...").
  3. The item's two options, one per line, as printed (the printout's radio circles are not
     rendered; no letters are added, the screen had none).
OUTCOME, one per item (task_num = item - 1): the item's question as printed ("Which option do
  you prefer?"; item 11 "What would you choose in the second level?"; items 12 and 13 "Which
  option would you prefer?"), then OUR enumeration '1 means "<first option>"; 2 means "<second
  option>".' Nominal, codes 1-2: data 1 (Option A) -> 1, data 0 (Option B) -> 2. Each item is
  its own outcome, and its arm is named by a constant column item_<k> (condition_var), the
  within-subject form (osf_stbeq).
  Not built: item 18, the attention check ("Do not choose either option, just proceed to the
  next question."; anyone who answered it was sent out of the survey, so every built person
  skipped it).
ORDER. Presentation_Order is kept in the coded files as `presentation_order` (structured
  metadata). Rows never cite a position (CONVENTIONS, "Sequence signposting"), and the row
  format has no field for it.
FACTOR. One, `item`: the survey item and the 1979 problem it replicates, from the column key
  ("5 (1979 problem 7)"; problems 1, 2, 3, 4, 7, 8, 3', 4', 7', 8', 10, 11, 12, 13, 13', 14,
  14'). One factor, because the two are one-to-one and two would be nested, not crossed.

WHO IS BUILT. The authors' final sample, as deposited (their "modified exclusions"): the
attention check ended the survey for anyone who answered it; they then dropped people faster
than three median absolute deviations below the median time, impossible incomes (99999,
billionaires, negative) or ages over 110, and people who gave the same answer to more than
14 of 17 items in under six minutes (paper, Methods). Their preregistered rule would also have
dropped slow completers; they kept them, and so does this build. Participant id: the file's row
index (the unnamed first column), unique across countries. Blank answers (items 14 and 15
only; see above) are never built.

PERSONA (all asked after the choices; demographics and standing financial facts no hypothetical
gamble could move):
  - age <- Age (the authors' computation from year of birth; 2019 - YoB for every person,
    asserted).
  - gender <- Gender: Male, Female, Other ("Prefer not to answer" is blank in the deposit).
  - education <- Education, in the AUTHORS' seven cross-country categories (Primary school,
    Secondary school, Vocational school, University Undergraduate, University Masters,
    University MBA, University PhD). Each country printed its own list (the UK's eight
    include "Sixth Form/College (A-Levels or equivalent)"); the deposit holds only the
    authors' merge, and how they merged is not stated, so the merge is kept as it is. New
    crosswalk scheme osf_esxc4 (merges only): Primary school -> Less than high school;
    Secondary school -> High school (as uk_osf scheme labels for GCSE and A-level already
    do); Vocational school -> Below degree level (not further distinguished), since a UK
    NVQ/apprenticeship and a US post-secondary vocational school both fall below a degree
    and no finer canonical level holds both; the four University levels -> Bachelors to
    postgraduate.
  - extra: personal_income_after_tax_2018 <- Personal_Income ("What was your total personal
    income, in pounds [Australian dollars / euro / US Dollars], (after taxes) in 2018?"), as
    typed, with the currency named in the key's value ("27000 pounds"); financial_situation
    <- Financial_Situation, bill_payments <- Bill_Payments, credit_debt <- Credit_Debt, each as
    the deposit labels it (the authors' labels, which shorten two bill-payment options); US
    only: financial_stress <- Financial_Stress ("In the past month, how hard has it been for
    you to pay for the very basics ...", asked only in the US).
  LEFT OUT: Awareness_of_Loss_Aversion, Loss_Awareness, Loss_Intuition (belief about loss
  aversion: the outcome's own domain); the four Additional_Income columns (0/1 per box; a
  person who skipped the question cannot be told from one who ticked "I do not have any of
  these"); Duration, Sample, YoB.

BACKGROUND. Run by Kai Ruggeri's team (consent: "contact Dr Kai Ruggeri at dar56@cam.ac.uk"),
online, directly and on Prolific, July-August 2019 ("All participants were tested over a
15-day window in July-August 2019", preprint). Recorded in data/catalog/backgrounds.json.

JEV. scripts/recipe_prep.py cannot read this deposit (a cleaned CSV with no value labels; the
labels are the authors' strings). Its four questions are answered from the files: there is no
assignment column (every item to everyone; the arm is the item); the persona is the background
block above; the non-answers are the deposit's blanks; the condition carries no directives.

ANSWER KEY (tests/test_gen_osf_esxc4.py): the share choosing Option A per country and item,
recomputed from the BUILT rows, equals the authors' Analysis/output/proportions_by_country.csv
for every built item (to 1e-9), and its sample sizes.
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
STUDY_ID = "osf_esxc4"
RAW = REPO / "data" / "raw" / STUDY_ID
PDF = (
    RAW / "Survey Instruments" / "Prospect Theory Replication Survey Instruments All Languages.pdf"
)
DATA = (
    RAW
    / "Analysis"
    / "data"
    / "modified_exclusions"
    / "pt_replication_modified_exclusions_data.csv"
)
PROPORTIONS = RAW / "Analysis" / "output" / "proportions_by_country.csv"
REFERENCE = RAW / "Analysis" / "data" / "reference_value_by_country.xlsx"

LICENCE = (
    "None stated: OSF node esxc4 carries no licence (node_license null; OSF API, read 28 Dec "
    "2026). The paper's accepted manuscript is OSF preprint 2nyd6 (CC BY). A missing licence "
    "does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    "Ruggeri K, Ali S, Berge ML, Bertoldo G, Bjorndal LD, Cortijos-Bernabeu A, et al., "
    '"Replicating patterns of prospect theory for decision under risk", Nature Human '
    "Behaviour 4, 622-633 (2020), doi:10.1038/s41562-020-0886-x. OSF node esxc4 "
    "(https://osf.io/esxc4/)."
)

# country key -> (deposit Country, PDF section heading, people, currency word, reference value)
COUNTRIES: dict[str, tuple[str, str, int, str, int]] = {
    "uk": ("UK", "English - UK", 290, "pounds", 2400),
    "au": ("Australia", "English – Australia", 282, "Australian dollars", 3600),
    "ie": ("Ireland", "English - Ireland", 256, "euro", 3000),
    "us": ("USA", "English - USA", 243, "US dollars", 6000),
}
NAMES = {"uk": "the United Kingdom", "au": "Australia", "ie": "Ireland", "us": "the United States"}
SYMBOL = {"uk": "£", "au": "$", "ie": "€", "us": "$"}
DEPOSIT_PEOPLE = 4098
# Items whose answers are ambiguous where the incorrect alternative was fielded.
STARRED = (14, 15)
KT1979 = ["1", "2", "3", "4", "7", "8", "3'", "4'", "7'", "8'", "10", "11", "12", "13", "13'",
          "14", "14'"]  # fmt: skip
INSTRUCTIONS_KEPT = (
    "You are about to be asked several questions about your own preferences. There are no "
    "right or wrong answers. Some questions may appear similar, but please answer each question "
    "on its own."
)
INSTRUCTIONS_DROPPED = (
    "Once you move to the next question, you are not able to return to change an answer. When "
    "you are ready, please click the button below."
)
QUESTIONS = {
    11: "What would you choose in the second level?",
    12: "Which option would you prefer?",
    13: "Which option would you prefer?",
}
DEFAULT_QUESTION = "Which option do you prefer?"

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}


def built_items(key: str) -> list[int]:
    return [k for k in range(1, 18) if key == "us" or k not in STARRED]


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


def _norm(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def pdf_text() -> str:
    out = subprocess.run(
        ["pdftotext", "-layout", str(PDF), "-"], check=True, capture_output=True, text=True
    ).stdout
    return out


@cache
def section(key: str) -> list[str]:
    """The lines of one country's section, from its heading to the next heading."""
    lines = pdf_text().splitlines()
    heads = [i for i, ln in enumerate(lines) if ln.startswith("Prospect Theory Replication ")]
    english = [lines[i] for i in heads if " English" in lines[i]]
    assert len(english) == 4, english
    heading = "Prospect Theory Replication " + COUNTRIES[key][1]
    start = next(i for i in heads if lines[i].strip() == heading)
    nxt = [i for i in heads if i > start]
    return lines[start : nxt[0] if nxt else len(lines)]


@cache
def instructions(key: str) -> str:
    text = _norm(" ".join(section(key)))
    m = re.search(r"Instructions (.*?) 1 Which option", text)
    assert m, key
    return m.group(1)


@cache
def items(key: str) -> dict[int, dict[str, Any]]:
    """Items 1-17 of a section: the stem as printed and its options (starred flagged)."""
    out: dict[int, dict[str, Any]] = {}
    cur: list[str] | None = None
    started = False
    for raw in section(key):
        line = raw.strip()
        if not line:
            continue
        head = re.match(r"^(\d{1,2}) (\S.*)$", line)
        if head and int(head.group(1)) == len(out) + 1 and (started or head.group(1) == "1"):
            k = int(head.group(1))
            if k == 18:
                break
            started = True
            out[k] = {"stem": [head.group(2)], "options": []}
            cur = out[k]["stem"]
            continue
        if not started:
            continue
        opt = re.match(r"^o\s+(.*)$", line)
        if opt:
            out[len(out)]["options"].append([opt.group(1)])
            cur = out[len(out)]["options"][-1]
            continue
        assert cur is not None
        cur.append(line)
    assert sorted(out) == list(range(1, 18)), (key, sorted(out))
    result: dict[int, dict[str, Any]] = {}
    for k, v in out.items():
        options = [_norm(" ".join(o)) for o in v["options"]]
        result[k] = {
            "stem": _norm(" ".join(v["stem"])),
            "options": [o.rstrip("*").strip() for o in options],
            "starred": [o.endswith("*") for o in options],
        }
    return result


def item_parts(key: str, k: int) -> tuple[str, str, list[str]]:
    """(lead, question, the two options shown) of item k."""
    it = items(key)[k]
    stem = it["stem"]
    question = QUESTIONS.get(k, DEFAULT_QUESTION)
    assert stem.endswith(question), (key, k, stem)
    lead = stem[: -len(question)].strip()
    assert bool(lead) == (k in QUESTIONS), (key, k, lead)
    options = [o for o, s in zip(it["options"], it["starred"], strict=True) if not s]
    assert len(options) == 2, (key, k, it["options"])
    return lead, question, options


def _amounts(text: str, symbol: str) -> list[float]:
    """Non-zero amounts in order (a zero is printed "nothing" in some sections, "$0" in others)."""
    found = re.findall(re.escape(symbol) + r"([\d,]+)", text)
    return [v for v in (float(x.replace(",", "")) for x in found) if v]


def _probabilities(text: str) -> list[str]:
    return re.findall(r"[\d.]+%", text)


def check_instrument() -> None:
    for key in COUNTRIES:
        assert instructions(key) == f"{INSTRUCTIONS_KEPT} {INSTRUCTIONS_DROPPED}", key
        its = items(key)
        for k, it in its.items():
            n_star = sum(it["starred"])
            if k in STARRED and key != "us":
                assert len(it["options"]) == 3 and it["starred"] == [False, True, False], (key, k)
            else:
                assert len(it["options"]) == 2 and n_star == 0, (key, k)
        # The footnote is printed in every section with a starred option, and only there.
        joined = _norm(" ".join(section(key)))
        assert ("incorrect alternative for items 14 and 15" in joined) == (key != "us"), key
    # Amounts: each country is the US scaled by its reference value; probabilities identical.
    ref = pd.read_excel(REFERENCE)
    refs = dict(zip(ref["Country"], ref["Reference Number"], strict=True))
    assert refs["United Kingdom"] == 2400 and refs["United States"] == 6000
    assert refs["Ireland"] == 3000 and "Australia" not in refs
    for key, (_, _, _, _, value) in COUNTRIES.items():
        for k in range(1, 18):
            lead_c, _, opts_c = item_parts(key, k)
            lead_u, _, opts_u = item_parts("us", k)
            text_c, text_u = " ".join([lead_c, *opts_c]), " ".join([lead_u, *opts_u])
            a_c, a_u = _amounts(text_c, SYMBOL[key]), _amounts(text_u, "$")
            assert len(a_c) == len(a_u) and a_c, (key, k)
            assert all(abs(c - u * value / 6000) < 1e-9 for c, u in zip(a_c, a_u, strict=True)), (
                key,
                k,
                a_c,
                a_u,
            )
            assert _probabilities(text_c) == _probabilities(text_u), (key, k)


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    d = pd.read_csv(DATA)
    assert len(d) == DEPOSIT_PEOPLE and d["Unnamed: 0"].is_unique
    eng = d["Language"] == "English"
    assert set(d.loc[eng, "Country"]) == {c[0] for c in COUNTRIES.values()}
    assert not d.loc[~eng, "Country"].isin([c[0] for c in COUNTRIES.values()]).any()
    blank14, blank15 = d["14"].isna(), d["15"].isna()
    assert ((blank14 & blank15).sum(), (blank14 & ~blank15).sum(), (~blank14 & blank15).sum()) == (
        37,
        187,
        9,
    )
    for col in [str(k) for k in range(1, 18) if k not in STARRED]:
        assert d[col].notna().all(), col
    return d


def country_rows(key: str) -> pd.DataFrame:
    name, _, people, _, _ = COUNTRIES[key]
    d = deposit()
    c = d[(d["Country"] == name) & (d["Language"] == "English")].copy()
    assert len(c) == people, (key, len(c))
    for k in range(1, 18):
        v = c[str(k)]
        assert v.dropna().isin([0.0, 1.0]).all(), (key, k)
    if key == "us":
        assert c[[str(k) for k in STARRED]].notna().all().all()
    order = c["Presentation_Order"].str.split("|")
    assert order.map(lambda o: sorted(o, key=int) == [str(i) for i in range(1, 19)]).all()
    assert order.map(lambda o: o.index("18") == 5).all()
    assert ((c["YoB"] + c["Age"]) == 2019).all() and c["Age"].between(18, 110).all()
    return c


def _money(v: float) -> str:
    return str(int(v)) if float(v).is_integer() else str(v)


def code(key: str) -> pd.DataFrame:
    c = country_rows(key)
    currency = COUNTRIES[key][3]
    out = pd.DataFrame({"pid": c["Unnamed: 0"].astype(str).values})
    for k in built_items(key):
        out[f"item_{k}"] = k
        v = c[str(k)]
        out[f"choice_{k}"] = v.map({1.0: 1, 0.0: 2}).astype("Int64").values
    out["presentation_order"] = c["Presentation_Order"].values
    out["age"] = c["Age"].astype(int).values
    out["gender"] = c["Gender"].values
    out["education"] = c["Education"].values
    out["personal_income_after_tax_2018"] = [
        f"{_money(v)} {currency}" for v in c["Personal_Income"]
    ]
    out["financial_situation"] = c["Financial_Situation"].values
    out["bill_payments"] = c["Bill_Payments"].values
    out["credit_debt"] = c["Credit_Debt"].values
    if key == "us":
        out["financial_stress"] = c["Financial_Stress"].values
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def recipe_path(key: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{key}.yaml"


def coded_path(key: str) -> Path:
    return RAW / f"{STUDY_ID}_{key}.csv"


def extract_path(key: str) -> Path:
    """The country's section of the PDF as text, for scripts/review_build.py, whose file finder
    skips any name containing "replication" (the PDF's own name does)."""
    return RAW / f"{STUDY_ID}_{key}_instrument.txt"


def extract(key: str) -> str:
    return "\n".join(section(key)) + "\n"


def title(key: str) -> str:
    return (
        "Prospect theory replicated: the classic Kahneman-Tversky risky choices between gambles "
        f"and sure amounts, gains and losses, in local currency ({NAMES[key]}, English-language "
        "sample of a 19-country replication, 2019)"
    )


def notes(key: str) -> str:
    name, _, people, _, value = COUNTRIES[key]
    n_items = len(built_items(key))
    dropped = (
        ""
        if key == "us"
        else " Items 14 and 15 are NOT built: some early respondents were shown an incorrect "
        "alternative instead of the correct second option, the deposit does not say who, and "
        "those who chose it are blank; an Option A answer could have been given against either "
        "version, so the condition of those rows cannot be known."
    )
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_osf_esxc4.py; every judgement is in its "
        "docstring.\n\n"
        f"{people} people in {NAMES[key]} (the authors' final sample, deposit Country '{name}', "
        "English instrument), July-August 2019, recruited directly and on Prolific. Each "
        f"answered all 17 risky choices of Kahneman and Tversky (1979), in local currency "
        f"(reference value {value:,}, the 1979 '3000'), one per page in a randomised order "
        f"recorded per person, plus an attention item (not built). {n_items} items are built, "
        f"one outcome each.{dropped}\n\n"
        "TEXT. Word-for-word from the country's section of 'Prospect Theory Replication Survey "
        "Instruments All Languages.pdf' (that section as text, by pdftotext: "
        f"data/raw/osf_esxc4/{extract_path(key).name}), typography normalised. Each arm: the Instructions page "
        "without its navigation sentences, the lead of items 11-13, and the item's two "
        "options, one per line. Outcome: the item's question with our enumeration of its two "
        "options (1 the first listed, 2 the second). Left out: consent, Prolific ID, the "
        "attention item, and every row's position in the sequence (kept in the coded file as "
        "presentation_order).\n\n"
        "PERSONA. age, gender, education (the authors' cross-country categories), and as extra "
        "the 2018 after-tax personal income as typed, financial situation, bill payments and "
        "credit/debt as the deposit labels them"
        + (", and financial stress (US only)." if key == "us" else ".")
    )


def arm_text(key: str, k: int) -> str:
    lead, _, options = item_parts(key, k)
    return "\n\n".join([INSTRUCTIONS_KEPT, *([lead] if lead else []), "\n".join(options)])


def outcome_question(key: str, k: int) -> str:
    _, question, (a, b) = item_parts(key, k)
    return f'{question} 1 means "{a}"; 2 means "{b}".'


def recipe(key: str) -> dict[str, Any]:
    check_instrument()
    arms = []
    outcomes = []
    for k in built_items(key):
        arms.append(
            {
                "raw": k,
                "condition_num": k - 1,
                "factors": {"item": f"{k} (1979 problem {KT1979[k - 1]})"},
                "text": arm_text(key, k),
            }
        )
        outcomes.append(
            {
                "var": f"choice_{k}",
                "task_num": k - 1,
                "question": outcome_question(key, k),
                "scale": {"min": 1, "max": 2, "nominal": True},
                "condition_var": f"item_{k}",
            }
        )
    persona_map = {
        "age": "age",
        "gender": "gender",
        "education": "education",
        "personal_income_after_tax_2018": "personal_income_after_tax_2018",
        "financial_situation": "financial_situation",
        "bill_payments": "bill_payments",
        "credit_debt": "credit_debt",
    }
    if key == "us":
        persona_map["financial_stress"] = "financial_stress"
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
            "source_var": f"item_{built_items(key)[0]}",
            "factors": ["item"],
            "considered_and_rejected": {
                "presentation_order": "each person's item order (randomised, recorded): kept in "
                "the coded file; a row never cites its position",
                "item_18": "attention check ('Do not choose either option'); answering it ended "
                "the survey",
                "Awareness_of_Loss_Aversion": "belief about loss aversion, the outcome's own "
                "domain, asked after the choices",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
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
        for key in COUNTRIES:
            data = code(key)
            data.to_csv(coded_path(key), index=False)
            extract_path(key).write_text(extract(key))
            print(
                f"wrote {coded_path(key).relative_to(REPO)} ({len(data)} people) and its instrument"
            )
        return 0
    status = 0
    for key in COUNTRIES:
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
