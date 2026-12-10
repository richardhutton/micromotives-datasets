#!/usr/bin/env python3
"""Write recipes/IAKUQN_messages.yaml: 36 price-policy messages, UK and US adults (2019).

    uv run python scripts/gen_IAKUQN.py --prep    # write the coded data file
    uv run python scripts/gen_IAKUQN.py           # write the recipe
    uv run python scripts/gen_IAKUQN.py --check   # exit 1 if the recipe differs

Lee JGL, Cristello JV, Buckton CH, Carey RN, Trucco EM, Schenk PM, Ikegwuonu T, Hilton S,
Golden SD & Conway DI, "Message framing to inform cancer prevention pricing interventions in
the UK and USA: a factorial experiment, 2019", BMJ Open 11 (2021) e041324,
doi:10.1136/bmjopen-2020-041324. UNC Dataverse doi:10.15139/S3/IAKUQN, "Advancing cancer
prevention: Optimizing messages" (Lee J, East Carolina University; CC0 1.0, latest version
8, 29 Oct 2020; read from the Dataverse API on 10 Dec 2026). Qualtrics Research Services
panel, UK and US adults, quota half each country, fielded 16-29 April 2019 (StartDate).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES. The data is the deposit's ORIGINAL upload, "Qualtrics Main Experiment Good Completes
2019-04-30_n1850" as SPSS (.sav, datafile 7510111 with ?format=original), not Dataverse's
ingested .tab of it. The .tab is wrong on one row: row 1839's height answer `5'9"` (a quote
inside a text cell) shifted every later column one place in the ingest (each .tab cell
holds the next column's value), so in
the .tab that person's Messages_DO_TxF1TT holds 1 and Messages_DO_TxF1AT holds 2 (they
appear to have seen two messages), their left-right answer reads 2 and their attention check
-1. In the .sav the same person saw one message (TxF1AP), and every other row of the two
files agrees apart from typed-text cells (checked when this was written; the arm columns
and the shifted row are asserted in tests/test_gen_IAKUQN.py). So
no one saw two messages: all 1,850 people are kept, each with exactly one arm (asserted).
Also used: "Messages for Main Experiment 2019-04-01" (.docx and .pdf), "Codebook for Main
Experiment 2019-04-01" (.pdf), the dissemination slides (FINAL Dissemination PowerPoint
2019-11-14 POST.pptx, whose slide 94 is a screenshot of a fielded message screen and slide
95 of the fielded intro screen), and the paper (Strathprints 92286, open access).

THE DESIGN. Between people, each saw one of 36 messages: 4 frames (F1 costs to healthcare,
F2 protecting children, F3 preventing cancer, F4 bringing use down) x 3 products (alcohol,
sugar, tobacco) x 3 policies (tax, getting rid of discounts, minimum price), "randomly
assigned ... using Qualtrics's advanced block programming" (paper). The arm is the one
filled Messages_DO_TxF{frame}{product}{policy} column (Qualtrics display-order columns;
the value is always 1). Arm codes 1-36 in the coded file are ours, in frame, product, policy
order.

ARM TEXT. The 36 cells of the Messages document's main-experiment table, read from the
.docx (each cell "F1 A T: <message>"; the label is dropped), word-for-word, typography
normalised (en dash to "-", doubled spaces in "sugary  products" and "tobacco  products"
collapsed). The .pdf prints the same table (the test asserts each message's words appear
in it in order). The message screen held the message alone: slide 94's screenshot of
F4 S T reads exactly the table's cell (asserted), with no heading. Kept as the source
words it: F4 T D lacks "for tobacco products" ("Getting rid of price discounts and special
offers is an important way to bring smoking levels down."), the only discount-ban cell
without its product.

WORDING CONFLICT, recorded. The paper's Table 1 ("Example frames used in experiment")
prints the alcohol-tax frames in their PILOT form (F1 "... reduce the financial strain on
our overburdened healthcare system", F4 "... stroke, high blood pressure, obesity, liver
disease and mental health problems"), which is the Messages document's list headed
"Originally tested frames". The main-experiment table words them "... will reduce
alcohol-related costs to healthcare" and "... stroke and liver disease". The table is
followed because it is the document the deposit names as the main experiment's messages,
the only fielded screen we have (F4 S T) matches it word-for-word and has the table's short
F4 form, and the paper itself says "All messages are provided in our linked Dataverse
repository". No message is taken from the paper.

UK AND US WORDING. One questionnaire served both countries. The data has one column per
question for everyone (the Messages_DO columns, Q9A-C, Q11-Q16), with country-specific
display only where the codebook says so: the weight and height units (Q60/Q32/Q33 UK,
Q34/Q35 US) and the trust-in-a-cancer-charity item (Cancer Research UK in the UK, American
Cancer Society in the US). The messages and outcomes contain no spelling, currency or place
word that differs by country (no currency at all), and the codebook and the Messages
document give one version. So every row carries the one wording; nothing is dropped for it.

THE INTRO SCREEN (Q8; slide 95's screenshot equals the codebook): "On the next screen, we
will show you a message ... You will not be able to see it again." Not in the condition: it
describes the survey's sequence (CONVENTIONS, "Sequence signposting"), and the row already
holds the message.

OUTCOMES, all asked of everyone after the message (codebook, "Primary/Secondary Dependent
Variables"; ForceResponse not set, so a few are blank and give no row):
- tasks 0-2, Q9A-C, policy support: the item wording is the .sav's variable label (the
  Qualtrics export; it equals the codebook's item text), answers -2 "Strongly oppose" ..
  2 "Strongly support", mid 0 "Neither oppose or support" (the .sav's labels; the codebook
  prints "Neither support nor oppose", the export is what was fielded). The question is the
  item ALONE. Its stem is unproven: the codebook prints "Please indicate the extent to which
  you oppose or support the following policies.", the paper quotes "How much do you oppose
  or support the following?", and the export keeps neither. With two sources disagreeing
  and no fielded screen, neither is written.
- tasks 3-8, Q11-Q16, reactance (Hall et al. 2016): the codebook's stem for the block (Q10,
  "Please indicate the extent to which you disagree or agree with the following statements
  about the message you viewed.", contradicted by nothing) then the statement, from the
  .sav label (equal to the codebook's). Answers -2 "Strongly disagree" .. 2 "Strongly
  agree", mid "Neither agree nor disagree".
Codes are kept as the source stores them (-2..2), as in 7jt2f.

NOT BUILT. Q17, three thoughts (free text). Q22 and Q47, attention checks (everyone in the
file passed; the codebook terminated those who failed). Q23-Q27 (nicotine dependence, asked
of smokers only) and Q36-Q43 (health orientation): asked after the message, not about it,
and possibly moved by it, so neither outcome nor persona. Q31 diagnoses, Q30 physical
function and weight and height (BMI): respondent facts, but not mapped (BMI would be our
derivation from answers typed in stones, pounds, kilograms or feet as free text, e.g.
`5'9"`; computing it is ours, not theirs). Q46 trust in the American Cancer Society (US
only, the brief) and its UK counterpart, trust in Cancer Research UK: one item per country
about a different organisation, so not one measure, and a post-message attitude toward a
cancer charity sits close to messages about preventing cancer. Education (Q6), marital
status (Q53) and ethnicity (Q51 US, Q52 UK): their labels are in no persona crosswalk
(data/catalog/persona_crosswalk_*.json, outside this generator's remit), so they are left
out rather than passed through unharmonised; QC rule 14 would report them.

PERSONA, labels from the .sav's own value labels (never typed), except country:
- country_of_residence <- Q3 "In what country do you live?" stored 1/2 with no value label
  in the .sav; the codebook's options are "1. UK 2. USA 3. Other Country". 1 = UK is
  confirmed by the UK-only items (Cancer Research UK trust and the kilogram field are filled
  only where Q3 = 1; asserted). Printed "UK" / "USA", the codebook's words.
- age <- Q4 (years, 18-86); sex <- Q5, sex assigned at birth (7 blank); gender <- Q49 "Do
  you describe yourself as..." (Female, Male, Transgender, Some other way);
  sexual_orientation <- Q50; ideology <- Q45 left-right (Far left .. Far right);
- smoked_100_cigarettes_in_lifetime <- Q7 (screening, before the message);
  days_drinking_alcohol / days_drinking_sugary_drinks / days_smoking_cigarettes
  _in_past_30_days <- Q19 / Q20 / Q21 (Every day, Some days, Not at all);
  self_rated_physical_health <- Q29 (Poor, Fair, Very good, Excellent: the four levels the
  export labels; there is no "Good"); children_under_18_in_household <- Q44 (Yes/No);
  trust_in_government <- Q46 (999 "No opinion" left blank, 55 people);
  finances_at_end_of_month <- Q48.
Everything from Q19 on was asked after the message. These are behaviours, health, standing
attitudes and demographics; trust in government and left-right are attitudes, and neither
differs by frame, product or policy (chi-square p 0.24-0.94; checked when this was written,
not asserted). The authors treat them as covariates ("Predictors and Covariates").

REFERENCE. The paper's sample description is reproduced from the BUILT rows: N 1,850, ages
18-86, mean 38.56, SD 13.56, 50.1% UK, 50.2% female (of those answering Q5). Its education
split is not (education is not in the persona): from the deposit, 37.35% graduated, 26.38%
some college, 28.92% secondary, 7.35% less; the paper prints 34.7, 26.4, 28.9 and 7.6,
which sum to 97.6, so its first figure reads as 37.4 transposed. Per-product means of each
outcome (scored 1-5, as the paper does) agree with the paper's within 0.03, and SDs within
0.01, on the analysis sample (sex answered); the paper's means come from ANOVA models with
covariates, so are not raw means. The ordering the paper reports holds on every outcome:
support tobacco > alcohol > sugar, reactance sugar > alcohol > tobacco, UK support above
US and US reactance above UK. See tests/test_gen_IAKUQN.py.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, which this build's brief
did not allow. Its four questions are answered from the files: the assignment is the one
filled Messages_DO column (asserted exactly one per person), the persona is read from the
codebook's covariate section, the only non-answer code is Q46's 999 "No opinion", and the
questions carry no directives.
"""

from __future__ import annotations

import argparse
import re
import xml.etree.ElementTree as ET
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "IAKUQN"
EXPERIMENT = "messages"
RAW = REPO / "data" / "raw" / STUDY_ID
SAV = RAW / "main_n1850.sav"  # datafile 7510111, ?format=original
TAB = RAW / "main_n1850.tab"  # datafile 7510111, Dataverse's ingest (not used for rows)
MESSAGES_DOCX = RAW / "messages.docx"  # datafile 7505493
MESSAGES_PDF = RAW / "messages.pdf"  # datafile 7505495
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

LICENCE = (
    "CC0 1.0, stated on the UNC Dataverse deposit doi:10.15139/S3/IAKUQN (Dataverse API, "
    "latestVersion.license, version 8). Read 10 Dec 2026."
)
PAPER = (
    'Lee JGL, Cristello JV, Buckton CH, et al., "Message framing to inform cancer '
    'prevention pricing interventions in the UK and USA: a factorial experiment, 2019", '
    "BMJ Open 11 (2021) e041324, doi:10.1136/bmjopen-2020-041324. UNC Dataverse "
    'doi:10.15139/S3/IAKUQN, "Advancing cancer prevention: Optimizing messages".'
)
TITLE = (
    "Do you support raising the price of alcohol, sugary products or tobacco? 36 messages "
    "varying the product, the price policy and the argument (UK and US adults, 2019)"
)

FRAMES = {
    "1": "healthcare_costs",
    "2": "protect_children",
    "3": "prevent_cancer",
    "4": "reduce_use",
}
PRODUCTS = {"A": "alcohol", "S": "sugar", "T": "tobacco"}
POLICIES = {"T": "tax", "D": "discount_ban", "P": "minimum_price"}
# Arm code (1-36) -> the Messages document's cell label, frame then product then policy.
CELLS = [f + p + q for f in FRAMES for p in PRODUCTS for q in POLICIES]
DO_PREFIX = "Messages_DO_Tx"

# Slide 94 of the dissemination deck: a screenshot of a fielded message screen, transcribed.
SCREENSHOT_F4ST = (
    "Eating fewer calories from sugar can reduce the risk of diabetes and obesity. "
    "Increasing taxes on sugary products is an important way to bring calories from sugar "
    "down."
)

SUPPORT = ["Q9A", "Q9B", "Q9C"]
REACTANCE = ["Q11", "Q12", "Q13", "Q14", "Q15", "Q16"]
REACT_STEM = (
    "Please indicate the extent to which you disagree or agree with the following "
    "statements about the message you viewed."
)
# The codebook's item wordings (PDF pages 2-4), typography normalised, to check the labels.
CODEBOOK_ITEMS = {
    "Q9A": "Increasing taxes on the product mentioned in the message.",
    "Q9B": "Getting rid of price discounts and special offers on the product mentioned in "
    "the message",
    "Q9C": "Getting rid of low-cost versions of the product mentioned in the message.",
    "Q11": "The product mentioned is legal, so the government should stop interfering with it.",
    "Q12": "The government shouldn't require policies like this for the product mentioned.",
    "Q13": "It's not the government's job to warn me about the risks of the product mentioned.",
    "Q14": "This message is trying to manipulate me",
    "Q15": "This message is manipulating people who use these products.",
    "Q16": "This message is trying to boss me around",
}

COUNTRY = {1: "UK", 2: "USA"}  # codebook Q3; the .sav has no value label
# persona field -> .sav variable (labels from the .sav)
PERSONA_VARS = {
    "age": "Q4",
    "sex": "Q5",
    "gender": "Q49",
    "sexual_orientation": "Q50",
    "ideology": "Q45",
    "smoked_100_cigarettes_in_lifetime": "Q7",
    "days_drinking_alcohol_in_past_30_days": "Q19",
    "days_drinking_sugary_drinks_in_past_30_days": "Q20",
    "days_smoking_cigarettes_in_past_30_days": "Q21",
    "self_rated_physical_health": "Q29",
    "children_under_18_in_household": "Q44",
    "trust_in_government": "Q46",
    "finances_at_end_of_month": "Q48",
}
PERSONA_MISSING = {"Q46": [999]}  # "No opinion"

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def norm(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def messages() -> dict[str, str]:
    """Cell label ("F1AT") -> message, from the .docx's main-experiment table."""
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    root = ET.fromstring(zipfile.ZipFile(MESSAGES_DOCX).read("word/document.xml"))
    out: dict[str, str] = {}
    for tc in root.iter(w + "tc"):
        text = " ".join("".join(t.text or "" for t in p.iter(w + "t")) for p in tc.iter(w + "p"))
        m = re.fullmatch(r"F(\d) ([AST]) ([TDP]): (.+)", norm(text))
        if m:
            key = m.group(1) + m.group(2) + m.group(3)
            assert key not in out, key
            out[key] = m.group(4)
    assert sorted(out) == sorted(CELLS), sorted(out)
    assert out["4ST"] == SCREENSHOT_F4ST
    # The pilot list above the table is a different wording (paper Table 1 prints it).
    assert "financial strain" not in out["1AT"] and "high blood pressure" not in out["4AT"]
    for text in out.values():
        assert "  " not in text and text.endswith(".")
    return out


def arm_text(cell: str) -> str:
    return messages()[cell[1:]]


@cache
def sav() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_sav(str(SAV))
    return df, meta


def var_label(var: str) -> str:
    return norm(sav()[1].column_names_to_labels[var])


def value_labels(var: str) -> dict[int, str]:
    return {int(k): norm(v) for k, v in sav()[1].variable_value_labels[var].items()}


def outcome_question(var: str) -> str:
    label = var_label(var)
    assert label.rstrip(".") == CODEBOOK_ITEMS[var].rstrip("."), (var, label)
    return label if var in SUPPORT else f"{REACT_STEM} {label}"


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


def arms_of(df: pd.DataFrame) -> pd.Series:
    """Each person's arm code, from the one filled Messages_DO column."""
    do = [c for c in df.columns if c.startswith(DO_PREFIX)]
    assert sorted(c[len(DO_PREFIX) + 1 :] for c in do) == sorted(CELLS)
    filled = df[do].notna()
    assert filled.sum(axis=1).eq(1).all()
    assert df[do].min(axis=1).eq(1).all() and df[do].max(axis=1).eq(1).all()
    cell = filled.idxmax(axis=1).str[len(DO_PREFIX) + 1 :]
    return cell.map({c: i for i, c in enumerate(CELLS, start=1)})


def check_deposit() -> None:
    df, _ = sav()
    assert len(df) == 1850
    assert (df["Finished"] == 1).all() and (df["Q55"] == 1).all()
    assert (df["Q22"] == 1).all() and (df["Q47"] == 2).all()  # both attention checks passed
    assert df["Q3"].value_counts().to_dict() == {1.0: 926, 2.0: 924}
    # 1 = UK: the UK-only items are filled only there.
    assert df.loc[df["Q46NGOUK"].notna(), "Q3"].eq(1).all()
    assert df.loc[df["Q46NGOUSA"].notna(), "Q3"].eq(2).all()
    assert df.loc[df["Q32_1"].str.strip().ne(""), "Q3"].eq(1).all()
    for var in SUPPORT:
        assert value_labels(var) == {
            -2: "Strongly oppose",
            -1: "Oppose",
            0: "Neither oppose or support",
            1: "Support",
            2: "Strongly support",
        }
    for var in REACTANCE:
        assert value_labels(var) == {
            -2: "Strongly disagree",
            -1: "Disagree",
            0: "Neither agree nor disagree",
            1: "Agree",
            2: "Strongly agree",
        }
    for var in SUPPORT + REACTANCE:
        assert set(df[var].dropna()) <= set(range(-2, 3)), var
    assert value_labels("Q46")[999] == "No opinion"


def prep() -> pd.DataFrame:
    """One row per person: arm, the nine answers, persona labels."""
    check_deposit()
    df, _ = sav()
    out = pd.DataFrame({"pid": range(1, len(df) + 1), "arm": arms_of(df).to_numpy()})
    for var in SUPPORT + REACTANCE:
        out[var] = pd.array(df[var].to_numpy(), dtype="Float64").astype("Int64")
    out["country_of_residence"] = df["Q3"].astype(int).map(COUNTRY).to_numpy()
    out["age"] = df["Q4"].astype(int).to_numpy()
    for field, var in PERSONA_VARS.items():
        if field == "age":
            continue
        labels = value_labels(var)
        drop = set(PERSONA_MISSING.get(var, []))
        out[field] = [None if pd.isna(v) or int(v) in drop else labels[int(v)] for v in df[var]]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def arms() -> list[dict[str, Any]]:
    out = []
    for code, cell in enumerate(CELLS, start=1):
        out.append(
            {
                "raw_values": {"arm": code},
                "condition_num": code - 1,
                "factors": {
                    "frame": FRAMES[cell[0]],
                    "product": PRODUCTS[cell[1]],
                    "policy": POLICIES[cell[2]],
                },
                "text": arm_text("F" + cell),
            }
        )
    return out


NOTES = """\
{paper}

GENERATED by scripts/gen_IAKUQN.py; every judgement is in its docstring. Qualtrics
Research Services panel, April 2019, quota half UK and half US adults (926 and 924). Each
person saw one of 36 messages: four arguments (costs to healthcare, protecting children,
preventing cancer, bringing use down) x three products (alcohol, sugary products, tobacco)
x three price policies (tax, getting rid of discounts and special offers, minimum price).
The message text is the Messages document's main-experiment table, word-for-word; a
fielded screenshot (dissemination slides, F4 sugar tax) matches it. The paper's Table 1
prints the PILOT wording of two alcohol frames, which the main experiment did not use.
One questionnaire for both countries: no message or outcome wording differs by country.
Data from the deposit's original .sav: Dataverse's .tab ingest shifts one row's later
columns (a quote in a height answer), which made that person look as if shown two messages.

OUTCOMES: tasks 0-2, support for three policies on "the product mentioned in the message"
(-2 Strongly oppose .. 2 Strongly support), the item wording alone because the codebook and
the paper word the stem differently; tasks 3-8, six reactance statements under the
codebook's stem (-2 Strongly disagree .. 2 Strongly agree). Not built: the free-text
thoughts, two attention checks, and the nicotine-dependence and health-orientation items.

Persona: country (UK/USA, the codebook's words for Q3's codes), age, sex at birth, gender,
sexual orientation, left-right, smoking history, past-30-day alcohol, sugary-drink and
cigarette use, self-rated physical health, children in the household, trust in government
("No opinion" blank), finances at the end of the month. Education, marital status and
ethnicity left out until their labels are in the persona crosswalks; the two cancer-charity
trust items (a different charity per country) and BMI left out.
Reference: N, age (mean 38.56, SD 13.56), 50.1% UK and 50.2% female reproduce the paper
from the built rows; per-product means of every outcome agree with the paper's model-based
means within 0.03 and SDs within 0.01; see tests/test_gen_IAKUQN.py."""


def recipe() -> dict[str, Any]:
    outcomes: list[dict[str, Any]] = []
    for task, var in enumerate(SUPPORT + REACTANCE):
        labels = value_labels(var)
        outcomes.append(
            {
                "var": var,
                "task_num": task,
                "question": outcome_question(var),
                "scale": {
                    "min": -2,
                    "max": 2,
                    "min_label": labels[-2],
                    "max_label": labels[2],
                    "mid_label": labels[0],
                },
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": NOTES.format(paper=PAPER),
        "condition": {
            "source_vars": ["arm"],
            "factors": ["frame", "product", "policy"],
            "considered_and_rejected": {
                "intro_screen": "Q8 says a message follows on the next screen and cannot be "
                "seen again: survey sequence, not stimulus",
                "pilot_frames": "the Messages document's 'Originally tested frames' (and the "
                "paper's Table 1) are the pilot wording; the main-experiment table is used",
            },
            "arms": arms(),
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(-2, 3)},
        "missing_codes": [],
        "persona_map": {
            "country_of_residence": "country_of_residence",
            **{field: field for field in PERSONA_VARS},
        },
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
