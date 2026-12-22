#!/usr/bin/env python3
"""Write recipes/5VJI8X.yaml: populist anti-climate rhetoric (a socio-cultural or an economic
attack on net zero, or none), with or without a subsidies counter-frame; UK adults then give
their position on net zero, a referendum vote, a petition, a party vote and four policies.

    uv run python -I scripts/gen_5VJI8X.py --prep    # check the deposit and write the coded .sav
    uv run python -I scripts/gen_5VJI8X.py           # write the recipe
    uv run python -I scripts/gen_5VJI8X.py --check   # exit 1 if the recipe differs

Bolet D, Gomm S & Green J, "Does Populist Anti-Climate Rhetoric Drive Public Opposition to
Climate Policy? Testing Socio-Cultural and Economic Frames", Environmental Politics (2026),
doi:10.1080/09644016.2026.2731598. Data: Harvard Dataverse doi:10.7910/DVN/5VJI8X (CC0 1.0).

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/5VJI8X/, gitignored)
  data_reduced.orig   the deposit's data_reduced.tab in its original Stata 118 form: 4,282 rows,
                      30 columns, one row per person, no participant id (a person is their file
                      row). The authors' RECODED file: "Don't know" (-8) is already blank in every
                      outcome (code.do: "The recoded .dta recodes -8 to missing"), and most
                      persona columns are standardised (z-scores).
                      (data_reduced.dta is a symlink to it, so scripts/recipe_prep.py can read it.)
  code.do             the authors' replication code (Gomm_Replication_Code.do).
  Appendix_final.docx the paper's appendix, SENT BY THE FIRST AUTHOR, Diane Bolet, on 22 Dec 2026
                      as the exact wording. THE INSTRUMENT IS ITS SECTION A.12 "Questionnaire"
                      (textutil -convert txt). A.9 is the balance table used as the answer key.

THE DESIGN. Six arms between people, `vignette` (Jev conf 1.00; code.do's labels 1 "Control"
2 "Socio-Cultural" 3 "Economic" 4 "Subsidies" 5 "Socio-Cult. & Subs." 6 "Econ & Subs."; A.9's
arm sizes 704/719/707/719/721/712 equal the file's). A.12 prints the six texts in that order:
"Control group + No Counter-frame", "Socio-cultural frame + No counter frame", "Economic Frame +
No Counter-frame", "Control frame + Counter frame", "Socio-cultural + Counter frame", "Economic +
Counter frame". Code 4 ("Subsidies") is the control frame with the counter-frame.

WHAT EACH ROW SAYS (the condition), A.12 word-for-word, typography kept (curly quotes, the em
dash in "costs—and"):
  shared_context: the header "Read the following information before answering the questions:"
    and the net-zero paragraph every arm read.
  each arm: its remainder. The control arm has none. The anti-climate frame is a "Some say that
    “...”" paragraph; the counter-frame follows it as "Others say that “...”". In the control +
    counter-frame arm the counter-frame stands alone and A.12 opens it "Some say that", kept so.
  NOT in any row: the screener, the attention check, the debrief items (A.12's "Debriefing
    Treatment": a recall check and a rating of the text's accuracy; neither is in the file).

OUTCOMES (A.12 "Post treatment questions"). The main outcomes were shown in random order (A.12:
"randomise the order of the main outcome variables (except the last two questions)"), so no row
states an order. "Don't know" was an option on the first four and is blank in the file.
  0 cc_pol_pos   "In general, what is your position on the net zero commitment?" Five options,
                 Completely in favour ... Completely against. The file codes 5 = in favour, 1 =
                 against: code.do rescales it "0=strongly oppose, 1=strongly support" and counts
                 support as > 3, and the control arm's 1-5 shares (4.6, 7.3, 20.3, 45.6, 22.1 %)
                 are A.9's "NZ Opinion" rows in order from opposition to support. Kept 1-5.
  1 cc_act_ref   the referendum: 1 In favour of Britain continuing its commitment to net zero,
                 0 Against (code.do's multinomial table: "0=oppose, 1=support"; A.9's
                 "Referendum Yes" 80.9 % in control).
  2 petition     the petition to abandon net zero, "Would you be willing to sign ...?". The file
                 holds only code.do's recode `petition` (1 = would NOT sign, "keep NZ"; 0 = would
                 sign). Recoded here to 1 Yes, 0 No, the instrument's question; A.9's "Petition
                 Yes" (25.2 % in control) is the share who would sign.
  3 cc_act_party "Would you vote for a political party that was committed to achieving net
                 zero?" 1 Yes, 0 No (code.do: "0=oppose, 1=support"; A.9 "Party Vote Yes").
  4-7 cc_polx1-4 the four policy measures, one stem, "Scale: 5-point from Strongly Disagree to
                 Strongly Agree". A.12 names only the ends, so only the ends are labelled. The file
                 codes 5 = Strongly agree: every item correlates positively with the pro-net-zero
                 outcomes (r 0.13-0.54) and the two subsidies are the most agreed with (means 3.65,
                 3.75) and the gas-boiler tax the least (2.33).

PERSONA (A.12 "Pre-treatment questions"). Standardised columns are put back on their own codes by
ARITHMETIC, never by a model: a z-score is a linear map of the code, so its distinct values sit on
a lattice whose step is 1/SD, and the lattice index is the code up to an offset. Every
reconstruction is checked against A.9's per-arm means and SDs (asserted in check_persona):
  - age <- age (z). Integer to 1e-4 on the lattice; the offset is forced to exactly 18 by the
    file's own agegroup bands (18-24 ... 65-99), and the six arms' means and SDs equal A.9's
    (47.05 (17.32) ... 47.52 (17.52)).
  - gender <- gender (0 Female, 1 Male). "In another way" and "Prefer not to say" do not occur.
  - education <- educ (z, 5 levels; the file's own value labels name codes 1-5 in A.12's order).
    Written in A.12's words. NEW crosswalk scheme uk_5vji8x.
  - income <- inc (z, 9 levels = A.12's nine bands; "Don't know/ Don't want to say" blank). Codes
    1-9 reproduce A.9's means and SDs. A.12's words; NEW crosswalk scheme uk_5vji8x.
  - region <- region (the file's value labels, equal to A.12's).
  - urban_rural <- urban (1 Rural, 2 Suburb, 3 Urban, A.9's levels), in A.12's words.
  - interest_in_politics <- polint (z, 4 levels; A.12's four answers, "Don't know" blank).
    Codes 1-4 reproduce A.9's means and SDs.
  - party_id <- party (the file's labels; "None" is a level of the file and of A.9, not printed
    in A.12's list).
  - eu_referendum_vote <- brexit (0 Leave, 1 Remain, A.12's words; "Can't remember/ I didn't
    vote" is blank in the file).
  LEFT OUT: left-right (A.12's scale is 0-10, eleven points, but the z-score has ten levels and
    A.9's mean fits codes 1-10, so which point is missing cannot be told); the populism index
    (the authors' mean of six of A.12's eight items, which six is not documented); household
    members, satisfaction with democracy, trust in MPs, GAL-TAN and climate scepticism (not
    asked about the person's situation, or not printed in A.12: hhmembers); job sector and car
    dependency (not in the deposit).

JEV. scripts/recipe_prep.py run on 22 Dec 2026: assignment `vignette` (1.00); persona age,
gender/gndr (same codes), income, education, region (ok), household_size (not used, above); one
label flagged, brexit "No vote", which occurs in no row.

REFERENCE (tests/test_gen_5VJI8X.py). A.9's per-arm shares for the four main outcomes and
A.2's OLS coefficients with controls, reproduced from the deposit; the built rows equal the
coded .sav (5VJI8X.sav, persona labels as value labels) answer for answer.
"""

from __future__ import annotations

import argparse
from functools import cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "5VJI8X"
RAW = REPO / "data" / "raw" / STUDY_ID
DATA = "data_reduced.orig"
DATA_FILE = f"{STUDY_ID}.sav"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
N = 4282

LICENCE = (
    "CC0 1.0 (Harvard Dataverse doi:10.7910/DVN/5VJI8X, read 16 Dec 2026). The questionnaire "
    "(the paper's appendix, section A.12) was sent by the first author, Diane Bolet, on 22 Dec "
    "2026 as the exact wording fielded, for this use."
)
PAPER = (
    'Bolet D, Gomm S & Green J, "Does Populist Anti-Climate Rhetoric Drive Public Opposition '
    'to Climate Policy? Testing Socio-Cultural and Economic Frames", Environmental Politics '
    "(2026), doi:10.1080/09644016.2026.2731598. Data: Harvard Dataverse doi:10.7910/DVN/5VJI8X."
)

# --- the texts (Appendix A.12, word-for-word) ------------------------------------------------
HEADER = "Read the following information before answering the questions:"
BASE = (
    "To achieve net-zero greenhouse gas emissions by 2050, policies are needed to replace fossil "
    "fuel-based electricity with wind and solar power, shift from petrol and diesel vehicles to "
    "electric ones, and replace gas boilers with heat pumps."
)
SOCIO_CULTURAL = (
    "Some say that “the problem is that this net zero commitment is part of a woke, cosmopolitan "
    "agenda from the green fanatics and imposed on ordinary people by the ruling class. This "
    "cultural clique wants to dictate every aspect of our values. We cannot sacrifice our culture "
    "on the altar of climate change.”"
)
ECONOMIC = (
    "Some say that “the problem is that this net zero commitment increases energy costs—and at a "
    "time when people are already struggling to make ends meet. They just want to be able to "
    "switch on the kettle without worrying about the next bill. We cannot sacrifice our "
    "hard-earned money on the altar of climate change.”"
)
SUBSIDIES = (
    "there will be subsidies and low-interest government loans for electric vehicles and heat "
    "pumps to ensure that everyone can afford to make the switch to net-zero and save money in "
    "the long term."
)
COUNTER_ALONE = f"Some say that “{SUBSIDIES}”"
COUNTER_AFTER = f"Others say that “{SUBSIDIES}”"
SHARED = f"{HEADER}\n\n{BASE}"

FRAME_TEXT = {"none": "", "socio-cultural": SOCIO_CULTURAL, "economic": ECONOMIC}
# vignette code -> (anti-climate frame, counter-frame)
ARMS: dict[int, tuple[str, str]] = {
    1: ("none", "no"),
    2: ("socio-cultural", "no"),
    3: ("economic", "no"),
    4: ("none", "yes"),
    5: ("socio-cultural", "yes"),
    6: ("economic", "yes"),
}


def arm_text(frame: str, counter: str) -> str:
    parts = [FRAME_TEXT[frame]] if frame != "none" else []
    if counter == "yes":
        parts.append(COUNTER_AFTER if parts else COUNTER_ALONE)
    return "\n\n".join(parts)


# --- outcomes (A.12, post-treatment) ---------------------------------------------------------
POLICY_STEM = (
    "In order to achieve its goal of net zero emissions by 2050, suppose that the government is "
    "considering whether to implement certain policy measures. How much do you personally agree "
    "with or disagree with the following measures?"
)
POLICIES = {
    "cc_polx1": "A ban on the sale of new petrol and diesel cars and vans from 2030.",
    "cc_polx2": "Subsidies to help consumers buy electric vehicles.",
    "cc_polx3": "A tax on gas boilers.",
    "cc_polx4": "Subsidies to help consumers buy heat pumps to replace gas boilers.",
}
AGREE = {"min": 1, "max": 5, "min_label": "Strongly disagree", "max_label": "Strongly agree"}
OUTCOMES: list[tuple[str, str, dict[str, Any]]] = [
    (
        "cc_pol_pos",
        "In general, what is your position on the net zero commitment?",
        {
            "min": 1,
            "max": 5,
            "min_label": "Completely against",
            "max_label": "Completely in favour",
            "mid_label": "Neither in favour nor against",
        },
    ),
    (
        "cc_act_ref",
        "If there was a referendum on whether Britain should continue with its commitment to "
        "achieving net zero emissions by 2050, how would you vote?",
        {
            "min": 0,
            "max": 1,
            "min_label": "Against Britain continuing its commitment to net zero",
            "max_label": "In favour of Britain continuing its commitment to net zero",
        },
    ),
    (
        "petition_sign",
        "Many people in the UK send petitions for various policy issues to the UK Government and "
        "Parliament. Imagine being presented with a petition that advocates that Britain abandons "
        "its commitment to net zero. This petition would be forwarded to the Petitions Committee "
        "in the Parliament.\n\nWould you be willing to sign this hypothetical petition?",
        {"min": 0, "max": 1, "min_label": "No", "max_label": "Yes"},
    ),
    (
        "cc_act_party",
        "Would you vote for a political party that was committed to achieving net zero?",
        {"min": 0, "max": 1, "min_label": "No", "max_label": "Yes"},
    ),
] + [(var, f"{POLICY_STEM}\n{item}", AGREE) for var, item in POLICIES.items()]

# --- persona ---------------------------------------------------------------------------------
EDUCATION = {
    1: "Did not complete secondary education",
    2: "A-Levels or equivalent",
    3: "Vocational qualification (e.g. NVQ, BTEC)",
    4: "Bachelor's degree (e.g. BA, BSc)",
    5: "Master's degree (e.g. MA, MSc, MBA) or Doctorate (e.g. PhD, DPhil)",
}
INCOME = {
    1: "Less than £9,999",
    2: "£10,000 - £19,999",
    3: "£20,000 - £29,999",
    4: "£30,000 - £39,999",
    5: "£40,000 - £49,999",
    6: "£50,000 - £59,999",
    7: "£60,000 - £69,999",
    8: "£70,000 - £79,999",
    9: "More than £80,000",
}
INTEREST = {
    1: "Not interested at all",
    2: "Not very interested",
    3: "Somewhat interested",
    4: "Very interested",
}
URBAN = {
    1: "Rural town or small city",
    2: "Suburb, outskirt of a big city",
    3: "Urban, a big city",
}
GENDER = {0: "Female", 1: "Male"}
BREXIT = {0: "Leave the European Union", 1: "Remain in the European Union"}
AGE_BANDS = {
    1824: (18, 24),
    2534: (25, 34),
    3544: (35, 44),
    4554: (45, 54),
    5564: (55, 64),
    6599: (65, 99),
}
PERSONA_FIELDS = [
    "age",
    "gender",
    "education",
    "income",
    "region",
    "urban_rural",
    "interest_in_politics",
    "party_id",
    "eu_referendum_vote",
]

# A.9 balance table: per-arm mean (SD), arms 1-6 in order.
A9_AGE = [(47.05, 17.32), (46.56, 17.25), (46.90, 17.96), (47.41, 17.55), (47.37, 17.39),
          (47.52, 17.52)]  # fmt: skip
A9_INCOME = [(4.48, 2.31), (4.39, 2.22), (4.45, 2.27), (4.50, 2.27), (4.38, 2.20), (4.49, 2.34)]
A9_INTEREST = [(2.98, 0.83), (2.83, 0.92), (2.91, 0.88), (2.95, 0.86), (2.85, 0.87),
               (2.95, 0.87)]  # fmt: skip


# --- the data --------------------------------------------------------------------------------
@cache
def raw() -> tuple[pd.DataFrame, Any]:
    df, meta = pyreadstat.read_dta(str(RAW / DATA))
    assert len(df) == N
    return df, meta


def lattice(s: pd.Series) -> pd.Series:
    """The 0-based code of a standardised column: its index on the lattice of distinct values."""
    u = np.sort(s.dropna().unique())
    step = np.diff(u).min()
    k = (s - u[0]) / step
    assert (k - k.round()).abs().max() < 1e-3, s.name
    return k.round()


def _per_arm(x: pd.Series, vignette: pd.Series) -> list[tuple[float, float]]:
    g = x.groupby(vignette)
    return [(round(m, 2), round(sd, 2)) for m, sd in zip(g.mean(), g.std(), strict=True)]


def ages() -> pd.Series:
    df, _ = raw()
    k = lattice(df["age"])
    lo = max(AGE_BANDS[int(g)][0] - kk for g, kk in zip(df["agegroup"], k, strict=True))
    hi = min(AGE_BANDS[int(g)][1] - kk for g, kk in zip(df["agegroup"], k, strict=True))
    assert lo == hi == 18, (lo, hi)  # the offset is forced by the file's own age bands
    return (k + lo).astype(int)


def check_persona() -> None:
    df, meta = raw()
    v = df["vignette"]
    assert _per_arm(ages(), v) == A9_AGE
    assert _per_arm(lattice(df["inc"]) + 1, v) == A9_INCOME
    assert _per_arm(lattice(df["polint"]) + 1, v) == A9_INTEREST
    assert lattice(df["inc"]).max() == 8 and lattice(df["polint"]).max() == 3
    assert lattice(df["educ"]).max() == 4
    assert meta.value_labels[meta.variable_to_label["educ"]] == {
        1: "No secondary education",
        2: "A-Levels",
        3: "Vocational qualifications",
        4: "Bachelor's degree",
        5: "Master's degree",
    }
    assert meta.value_labels[meta.variable_to_label["urban"]] == {
        1: "Rural",
        2: "Suburb",
        3: "Urban",
    }
    assert (df["gender"] == df["gndr"]).all() and set(df["gender"]) == {0, 1}
    # Left-right has ten levels on an eleven-point scale: not built (docstring).
    assert lattice(df["lr"]).max() == 9


def persona_labels() -> dict[str, dict[int, str]]:
    """Code -> label for every coded persona column of the prepared file."""
    _, meta = raw()
    return {
        "gender": GENDER,
        "education": EDUCATION,
        "income": INCOME,
        "region": {
            int(k): v for k, v in meta.value_labels[meta.variable_to_label["region"]].items()
        },
        "urban_rural": URBAN,
        "interest_in_politics": INTEREST,
        "party_id": {
            int(k): v for k, v in meta.value_labels[meta.variable_to_label["party"]].items()
        },
        "eu_referendum_vote": BREXIT,
    }


def persona() -> pd.DataFrame:
    """The persona as CODES; the labels travel as the prepared .sav's value labels.

    Not as text in a CSV: the pipeline's delimited reader treats the string "None" as missing,
    and "None" is a real answer to the party question (751 people).
    """
    check_persona()
    df, _ = raw()
    out = pd.DataFrame(
        {
            "age": ages(),
            "gender": df["gender"],
            "education": lattice(df["educ"]) + 1,
            "income": lattice(df["inc"]) + 1,
            "region": pd.to_numeric(df["region"]),
            "urban_rural": df["urban"],
            "interest_in_politics": lattice(df["polint"]) + 1,
            "party_id": df["party"],
            "eu_referendum_vote": pd.to_numeric(df["brexit"]),
        }
    )
    for col, labels in persona_labels().items():
        assert set(out[col].dropna().astype(int)) <= set(labels), col
    return out.astype("float64")


def outcomes_frame() -> pd.DataFrame:
    df, _ = raw()
    out = pd.DataFrame(index=df.index)
    for var in ["cc_pol_pos", "cc_act_ref", "cc_act_party", *POLICIES]:
        out[var] = pd.to_numeric(df[var]).astype("Int64")
    # `petition` is code.do's recode: 1 = would not sign, 0 = would sign. The question asks
    # whether one would sign, so 1 Yes, 0 No.
    out["petition_sign"] = (1 - pd.to_numeric(df["petition"])).astype("Int64")
    return out


def prep() -> pd.DataFrame:
    df, _ = raw()
    assert sorted(df["vignette"].unique()) == list(ARMS)
    out = pd.concat(
        [
            pd.DataFrame({"pid": "r" + (df.index + 1).astype(str), "vignette": df["vignette"]}),
            outcomes_frame(),
            persona(),
        ],
        axis=1,
    )
    return out


# --- the recipe ------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = [
        {
            "raw": code,
            "condition_num": code - 1,
            "factors": {"anti_climate_frame": frame, "counter_frame": counter},
            "text": arm_text(frame, counter),
        }
        for code, (frame, counter) in ARMS.items()
    ]
    rejected = {
        "debrief": "the two debrief items (what the text was about; how accurate it was): a "
        "recall check and a rating of the stimulus, and neither is in the file",
        "attention": "the attention check, used by the authors to exclude people before deposit",
        "polatt, polatt_bin, cc_pol_pos_bin": "the authors' derived index and dichotomies of "
        "outcomes built here item by item",
        "lr": "left-right on A.12's 0-10 scale, but the standardised column has ten levels, so "
        "which point each level is cannot be told",
        "populism, conservatism": "the authors' standardised indices; populism averages six of "
        "A.12's eight statements and which six is not documented",
        "hhmembers, satisfaction, trustmp, ccskeptic": "household size is not in A.12; the "
        "attitude items are not built as persona",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_5VJI8X.py; every judgement is in its docstring.

A pre-registered UK survey experiment (OSF t52as), 4,282 adults after the authors' consent and
attention-check exclusions, all in the file and all built. The fielding organisation and month
are not stated in the appendix, the data or the code (the authors' Qualtrics export is named
"Climate Politics in the UK – Fall 2023"), so the study has no background entry.

THE INSTRUMENT. The paper's appendix (data/raw/5VJI8X/Appendix_final.docx), section A.12 "Questionnaire", sent by the first author,
Diane Bolet, on 22 Dec 2026 as the exact wording fielded. Texts word-for-word, typography kept.

THE EXPERIMENT. Everyone read "Read the following information before answering the questions:"
and a paragraph on what net zero by 2050 requires. Then, at random: nothing more; a populist
socio-cultural attack ("Some say that “... woke, cosmopolitan agenda ...”"); or an economic one
("... increases energy costs ..."); each of the three with or without a counter-frame on
subsidies and low-interest loans ("Others say that “...”", or "Some say that “...”" where it
stands alone). Six arms, `vignette` 1-6 in A.12's order.

OUTCOMES, shown in an order randomised per person, so no row states one: position on net
zero (1 Completely against to 5 Completely in favour), a referendum vote (0 Against, 1 In
favour), willingness to sign a petition to abandon net zero (0 No, 1 Yes; the file's `petition`
is the authors' reverse, 1 = would not sign), voting for a net-zero party (0 No, 1 Yes), and
four policy measures (1 Strongly disagree to 5 Strongly agree; A.12 names only the ends). "Don't
know" answers are blank in the authors' file and not built.

PERSONA (asked before the stimulus): age, gender, education, household income (nine bands),
region, area (urban, suburb, rural town), interest in politics, party felt closest to, and the
2016 EU referendum vote. Age, education, income and interest are standardised in the file and
are put back on their codes by arithmetic (the distinct z-values lie on a lattice); age's offset
is forced by the file's age bands, and the reconstructed age, income and interest reproduce the
appendix's balance table (A.9) per arm, mean and SD. New crosswalk scheme uk_5vji8x for
education and income, merges only.

Checked against the appendix (tests/test_gen_5VJI8X.py): A.9's per-arm shares for net zero
position, referendum, petition and party vote, and A.2's OLS treatment coefficients with
controls, all reproduced from the deposit; the built rows equal the coded file."""
    outcomes = []
    for i, (var, question, scale) in enumerate(OUTCOMES):
        lo, hi = scale["min"], scale["max"]
        outcomes.append(
            {
                "var": var,
                "task_num": i,
                "question": question,
                "scale": dict(scale),
                "response_recode": {k: k for k in range(lo, hi + 1)},
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "title": (
            "Populist anti-climate rhetoric (a socio-cultural or an economic attack on net zero) "
            "with or without a subsidies counter-frame: support for net zero, a referendum, a "
            "petition, a party vote and four policies (UK adults)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_var": "vignette",
            "shared_context": SHARED,
            "factors": ["anti_climate_frame", "counter_frame"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(0, 6)},
        "missing_codes": [],
        "persona_map": {f: f for f in PERSONA_FIELDS},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        out = prep()
        for c in out.columns.drop("pid"):
            out[c] = out[c].astype("float64")
        pyreadstat.write_sav(out, str(RAW / DATA_FILE), variable_value_labels=persona_labels())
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
