#!/usr/bin/env python3
"""Write recipes/1V3H2N.yaml: does blaming the government for Covid's unequal toll raise
support for taxing the rich?

    uv run python scripts/gen_1V3H2N.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_1V3H2N.py           # write the recipe
    uv run python scripts/gen_1V3H2N.py --check   # exit 1 if the recipe differs

Alvarado M, Querubin P, Scheve K & Stasavage D, "Testing the Compensatory Theory: A Survey
Experiment on COVID-19 and Redistributive Preferences in the UK", Journal of Politics,
doi:10.1086/736111. Harvard Dataverse doi:10.7910/DVN/1V3H2N (CC0 1.0, version 1, released
3 March 2025; read from the Dataverse API on 14 Dec 2026). Prolific, UK adults, July 2023,
4,001 started, 3,997 consented.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES. data/raw/1V3H2N/: the deposit's rawdata.tab (the Qualtrics export with its two
header rows: question text, then import ids), Codebook.txt (the authors' cleaned file
described variable by variable, with tabulations), the five do-files and the read-me.
data/raw/1V3H2N_pap/pap.pdf: the pre-analysis plan, OSF osf.io/akm7b/files/gtazf, whose
Appendix A is the survey questionnaire. No Qualtrics .qsf or printout is deposited.

WORDING AUTHORITY, and its limits (rich, 14 Dec 2026).
The export carries every question's wording in its first header row but not the three
treatment texts. Kenneth Scheve, asked for them, replied (14 Dec 2026) that they are in the
pre-analysis plan and in Table 1 of the paper. The plan was written before fielding, which
CONVENTIONS ("Source authority") does not accept on its own, so three further checks were
made, and rich ruled the result good enough to build (14 Dec 2026):
- the author pointed to the plan as the texts;
- every respondent wrote a description of the text they read (Q14, Q17, Q20, one per arm),
  and the details peculiar to each arm appear in that arm's descriptions only: lockdowns,
  working from home, hospitality in T2's (12%, 12%, 3%) and in no other; the world wars and
  the excess profits tax in T3's (10%, 9%) and in no other; T1's figures in all three;
- every question the export does word (the description prompt, every outcome, every
  demographic) matches the plan's Appendix A word for word.
Asked whether the three texts went out exactly as the plan prints them, Scheve replied (14
Dec 2026): "Yes, that is the exact text." The author's confirmation closes the one doubt the
checks above could not.

The plan's own lists are NOT taken as the code order: its employment list puts "On
government training" fourth, but the authors' do-file labels code 4 "Unemployed and looking
for work" and 7 "On gvt training" (4 people), and its party list has no code for the 375
people at code 6, so the party question changed before fielding. Code meanings therefore come
from the do-file's labels and the codebook, the WORDS from the plan.

The answer options of the outcome grids are images in the plan (pages 20-21), screenshots of
the Qualtrics grids, read by eye: social insurance "Strongly favour" .. "Strongly oppose",
"Neither favour nor oppose" between; fairness "Extremely unfair", "Unfair", "Neutral",
"Fair", "Extremely fair". The do-file codes 1 = oppose/unfair .. 5 = favour/fair, and the
answers agree (raising the minimum wage: 2,058 at 5).

The excess profits tax question's middle option is "Might or might not" in the plan and
"Maybe yes, maybe not" in the do-file's labels; which one was fielded is unknown, so the
scale names its endpoints only ("Definitely not", "Definitely yes"), on which both agree.

ANSWER ORDER. Each scale question was shown with its options ascending or descending,
recorded per person (Q26_DO, Q32_DO, Q4_DO, Q45_DO, and Q25_ADO / Q29_ADO for the two
grids). The codes are label-anchored: each question's mean is the same in both directions
(asserted), so no code is flipped, and the instruction states the codes, not a screen order.

CONDITIONS (`Treatment`, coded as the authors' `treat`: 0 Control, 1-3 T1-T3). Control saw "To answer more questions,
please click on the arrow." (survey mechanics): the no-stimulus sentinel. T1, T2 and T3 are
the plan's texts word for word, opening with its "Before we continue, please read this short
text about the Covid-19 pandemic carefully. You will be asked some questions about it later."
T2 and T3 are T1 with one further paragraph. Each ends with one sentence of OURS narrating the
writing task that followed on the same page ("You were then asked to describe in your own
words what the text you just read was about."): "You were then asked to" is added, the rest is
the prompt's own words (CONVENTIONS, "Narrating what the respondent did"). Arm Ns equal the
codebook's (999, 1,001, 1,001, 996).

OUTCOMES, in the export's words (= the plan's), in the order the plan lists them; the survey
randomised the order of the first block, and each row carries one question.
  0  Q23_1 preferred tax on £1m incomes, slider 0-100 (set to 35)  wide_numeric
  1  Q24_6 preferred tax on £1m company profits, slider 0-100 (set to 25)  wide_numeric
  2  Q26 excess profits tax in a pandemic, 1 Definitely not .. 5 Definitely yes
  3-6  Q10.6_1-4 position on four social insurance policies, 1 Strongly oppose .. 5 Strongly
     favour (the deposit's Q106 is exported as Q10.6)
  7-11 Q50_1-5 fairness of five compensatory policies, 1 Extremely unfair .. 5 Extremely fair
  12 Q30 did industry make too much profit: 1 Not enough profit, 2 A fair profit, 3 Too much
     profit (stored 0 not enough, 1 too much, 2 fair: the do-file's recode, (1=2) (2=1));
     written in order by --prep, since QC rule 7 reads a recipe recode as a quantity
  13 Q32 is the government responsible for the unequal burden (the plan's manipulation
     check, with its preamble), 1 Strongly disagree .. 5 Strongly agree
  14 Q45 trust in government, asked AFTER the text of the half randomised to that
     (FL_104_DO_FL_106), 1 Almost never .. 4 Just about always
-99 (no answer) is dropped. NOT BUILT: Q27, "select all the reforms you support", a
check-all list whose unticked boxes are blank, so no row could state an answer the person
gave; Q33, free-text reasons; the pre-treatment questions (left-right, role of government,
trust for the other half, equal treatment), which sit in the outcomes' domain, so neither
outcome nor persona; party (asked after the text, about politics, and its fielded list is
unknown); pandemic assistance.

PERSONA (asked at the end of the survey; none names the treatment's content).
- sex <- Q36 ("What is your sex?"): 1 Male, 0 Female; 9 "Other/Do not want to say" blank, a
  merged answer that is not one value;
- region <- Q39, the plan's twelve, in its order (12 Northern Ireland: 70 people), with
  "Greater London" written "London" and "South East (excluding Greater London)" written
  "South East", the canonical names of the same regions;
- ethnicity <- Q38, the do-file's four codes in the plan's words, "Black, Black British,
  Caribbean, or African" written without its serial comma, the crosswalk's form;
- age_band <- Q37, codes 1-6 = the plan's bands without "Under 18" (Prolific admits adults;
  code 6, 150 people, is "70 or over");
- household_income_monthly <- Q40, the plan's ten monthly bands; -99 blank;
- education_level <- Q41, the do-file's five codes in the plan's words;
- marital_status_detail <- Q42, the plan's five (1 "Married or in a civil partnership");
- employment_status <- Q43, the do-file's nine codes in the plan's words.
The last five are kept under their own names: no crosswalk scheme has these UK schemes, and
the married/civil-partnership merge and the monthly bands have no canonical equivalent.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, and none were approved for this
build. Its four questions are answered from the files: the assignment is `Treatment`; the
persona is the demographics above; the non-answers are -99 and Q36 code 9; and there are no
questionnaire directives in the texts.

REFERENCE (tests/test_gen_1V3H2N.py, from the BUILT rows): the codebook's arm Ns and its
tabulations of every categorical outcome; the do-file's attention and description columns.
The paper's Table 1 and figures were not available to read.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "1V3H2N"
RAW = REPO / "data" / "raw" / STUDY_ID
RAWDATA = RAW / "rawdata.tab"
PAP_TXT = REPO / "data" / "raw" / "1V3H2N_pap" / "pap.txt"  # pdftotext -layout of pap.pdf
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"
MISSING = -99

LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/1V3H2N (Dataverse API, "
    "latestVersion.license, version 1, released 3 March 2025). Read 14 Dec 2026."
)
PAPER = (
    'Alvarado M, Querubin P, Scheve K & Stasavage D, "Testing the Compensatory Theory: A '
    'Survey Experiment on COVID-19 and Redistributive Preferences in the UK", Journal of '
    "Politics, doi:10.1086/736111. Harvard Dataverse doi:10.7910/DVN/1V3H2N. Pre-analysis "
    "plan: OSF osf.io/akm7b."
)
TITLE = (
    "Covid-19 and taxing the rich: the pandemic's unequal toll, with or without the "
    "government's part in it through lockdowns or an untaxed windfall (UK adults, Prolific, "
    "July 2023)"
)

# --- the texts (the plan's Appendix A.4, word for word) ---------------------------------
INTRO = (
    "Before we continue, please read this short text about the Covid-19 pandemic carefully. "
    "You will be asked some questions about it later."
)
T1_PARAS = [
    "The Covid-19 pandemic affected people unequally. Low-income households were "
    "disproportionately affected by both Covid infections and unemployment. Indeed, the "
    "chances of dying from Covid-19 were nearly four times higher for adults in England's "
    "poorest areas than for those in the wealthiest places, and low-wage workers were three "
    "times as likely to experience job disruptions than high-wage workers.",
    "Meanwhile, the rich got even richer. During the pandemic, the richest 10% of households "
    "increased their wealth by an average of £50,000 and UK billionaire wealth increased by "
    "£54 billion in the first year of the pandemic alone.",
]
T2_PARA = (
    "Some government policies contributed to this unequal distribution of burdens. Strict "
    "lockdowns and business closures, while necessary, were especially damaging to "
    "lower-income workers who have lower potential and opportunities to work from home. "
    "Middle and high-income households on the other hand were better able to adapt to remote "
    "work, shielding them from both income and health risks. In parallel, businesses in some "
    "sectors (e.g., information technology, online retailing) gained outsized profits while "
    "others (e.g., hospitality) suffered staggering losses."
)
T3_PARA = (
    "Some government policies contributed to this unequal distribution of burdens. In past "
    "national emergencies, such as the world wars, excess profits were taxed to ensure that no "
    "one could benefit from a situation in which ordinary people suffered. Indeed, during the "
    "Second World War this tax reached 100% of excess profits relative to prewar years. "
    "However, no such measures were taken to prevent some actors from profiting from the Covid "
    "pandemic."
)
PROMPT = "Describe in your own words what the text you just read was about."
NARRATION = (
    "You were then asked to describe in your own words what the text you just read was about."
)
SENTINEL = "No stimulus was shown; the question was asked of everyone."

# Treatment value -> (treat code, factor level, paragraphs after T1's).
ARMS: dict[str, tuple[int, str, list[str]]] = {
    "Control": (0, "none", []),
    "T1": (1, "unequal_toll", []),
    "T2": (2, "unequal_toll_and_lockdowns", [T2_PARA]),
    "T3": (3, "unequal_toll_and_untaxed_excess_profits", [T3_PARA]),
}
ARM_N = {"Control": 999, "T1": 1001, "T2": 1001, "T3": 996}  # the codebook's `treatment`
DESCRIPTION_VAR = {"T1": "Q14", "T2": "Q17", "T3": "Q20"}

# --- outcomes: (var, question, scale) -----------------------------------------------------
Q_INC = (
    "In your opinion, what share of their income should individuals making £1,000,000 (one "
    "million pounds) a year pay in taxes? As a reference, under the current tax system they pay "
    "approximately 35% (£350,000)."
)
Q_CORP = (
    "In your opinion, what share of their profits should companies making £1,000,000 (one "
    "million pounds) a year pay in taxes? Absent other considerations under the current tax "
    "system they pay a rate of 25% (£250,000)."
)
SLIDER_LABEL = " - Move slider to choose a percentage"  # the slider's caption, in the export
Q_EXCESS = (
    "Do you think the government should tax the excess profits made by some companies during "
    "a pandemic?"
)
Q_INSURANCE = "What is your position on the following policies?"
INSURANCE_ITEMS = {
    "Q10.6_1": "A universal basic income for every UK resident",
    "Q10.6_2": "Raising the minimum wage",
    "Q10.6_3": "Long-term expansion of unemployment benefits",
    "Q10.6_4": "Increasing spending on social programs",
}
Q_FAIR = (
    "Some government policy interventions create an unequal burden between different groups "
    "in society. For the examples below, do you think it would be fair for the government to "
    "adopt the proposed compensatory policies?"
)
FAIR_ITEMS = {
    "Q50_1": "Higher taxes on the rich to compensate for lower burden of the pandemic",
    "Q50_2": "Higher taxes on the rich to compensate for profits derived from pandemic",
    "Q50_3": "Lower VAT taxes on the poor to compensate for higher burden of the pandemic",
    "Q50_4": "Higher benefits payments for the poor to compensate for the higher burden of the "
    "pandemic",
    "Q50_5": "Excess profits tax on corporations to compensate for profits derived from pandemic",
}
Q_PROFIT = (
    "During the pandemic do you think industry made too much profit, a fair profit or not "
    "enough profit?"
)
# Stored code -> built code (1 Not enough, 2 A fair profit, 3 Too much); the do-file's
# `recode fair_profit (1=2) (2=1)` then labels 0 not enough, 1 fair, 2 too much.
PROFIT_RECODE = {0: 1, 2: 2, 1: 3}
Q_MANIP = (
    "The Covid-19 pandemic has affected people unequally, with lower-income groups "
    "disproportionately affected both in terms of job losses and Covid infections.\n"
    "Some claim that the government is responsible for the unequal burden caused by the "
    "pandemic. Do you agree with this claim?"
)
Q_TRUST = (
    "How much do you trust British governments of any party to place the needs of the nation "
    "above the interests of their own political party?"
)


def scale5(lo: str, hi: str, mid: str | None = None) -> dict[str, Any]:
    s: dict[str, Any] = {"min": 1, "max": 5, "min_label": lo, "max_label": hi}
    if mid:
        s["mid_label"] = mid
    return s


def outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = [
        {"var": "Q23_1", "question": Q_INC, "scale": {"min": 0, "max": 100}},
        {"var": "Q24_6", "question": Q_CORP, "scale": {"min": 0, "max": 100}},
        {"var": "Q26", "question": Q_EXCESS, "scale": scale5("Definitely not", "Definitely yes")},
    ]
    for var, item in INSURANCE_ITEMS.items():
        out.append(
            {
                "var": var,
                "question": f"{Q_INSURANCE}\n{item}",
                "scale": scale5("Strongly oppose", "Strongly favour", "Neither favour nor oppose"),
            }
        )
    for var, item in FAIR_ITEMS.items():
        out.append(
            {
                "var": var,
                "question": f"{Q_FAIR}\n{item}",
                "scale": scale5("Extremely unfair", "Extremely fair", "Neutral"),
            }
        )
    out += [
        {
            "var": "Q30",
            "question": Q_PROFIT,
            "scale": {
                "min": 1,
                "max": 3,
                "min_label": "Not enough profit",
                "mid_label": "A fair profit",
                "max_label": "Too much profit",
            },
        },
        {
            "var": "Q32",
            "question": Q_MANIP,
            "scale": scale5("Strongly disagree", "Strongly agree", "Neither agree nor disagree"),
        },
        {
            "var": "Q45",
            "question": Q_TRUST,
            "scale": {
                "min": 1,
                "max": 4,
                "min_label": "Almost never",
                "max_label": "Just about always",
            },
        },
    ]
    return [{"var": o.pop("var"), "task_num": task, **o} for task, o in enumerate(out)]


# --- persona --------------------------------------------------------------------------------
REGIONS = [
    "North East", "North West", "Yorkshire and the Humber", "East Midlands", "West Midlands",
    "East of England", "London", "South East", "South West", "Scotland", "Wales",
    "Northern Ireland",
]  # fmt: skip
PLAN_REGIONS = [
    *REGIONS[:6], "Greater London", "South East (excluding Greater London)", *REGIONS[8:],
]  # fmt: skip
INCOME = [
    "Less than £770", "£771 - 1,000", "£1,001 - 1,300", "£1,301 - 1,700", "£1,701 - 2,200",
    "£2,201 - 2,700", "£2,701 - 3,300", "£3,301 - 4,200", "£4,201 - 5,600", "£5,601 or more",
]  # fmt: skip
PERSONA: dict[str, tuple[str, dict[int, str]]] = {
    "sex": ("Q36", {1: "Male", 0: "Female"}),
    "region": ("Q39", dict(enumerate(REGIONS, 1))),
    "ethnicity": (
        "Q38",
        {
            1: "White",
            2: "Black, Black British, Caribbean or African",
            3: "Asian or Asian British",
            4: "Other",
        },
    ),
    "age_band": (
        "Q37",
        dict(enumerate(["18-29", "30-39", "40-49", "50-59", "60-69", "70 or over"], 1)),
    ),
    "household_income_monthly": ("Q40", dict(enumerate(INCOME, 1))),
    "education_level": (
        "Q41",
        {
            1: "No qualifications",
            2: "Qualifications below A levels (e.g., GCSEs)",
            3: "A levels or equivalent",
            4: "Other higher education",
            5: "Degree or above",
        },
    ),
    "marital_status_detail": (
        "Q42",
        dict(
            enumerate(
                [
                    "Married or in a civil partnership",
                    "Widowed",
                    "Divorced",
                    "Separated",
                    "Never Married",
                ],
                1,
            )
        ),
    ),
    "employment_status": (
        "Q43",
        {
            1: "Full-time employee",
            2: "Part-time employee",
            3: "Self-employed or small business owner",
            4: "Unemployed and looking for work",
            5: "Student",
            6: "Not in the labour force (e.g.: retired, full-time parent)",
            7: "On government training or employment programme",
            8: "Permanently sick or disabled",
            9: "Other",
        },
    ),
}
PERSONA_BLANK = {"Q36": {9}, "Q40": {MISSING}}


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------------------------
@cache
def raw() -> tuple[pd.DataFrame, pd.Series]:
    """The export's respondents (consented) and its question-text header row."""
    df = pd.read_csv(RAWDATA, sep="\t", low_memory=False, dtype=str)
    header = df.iloc[0]
    body = df.iloc[2:].reset_index(drop=True)
    assert len(body) == 4001
    body = body[body["Consent"].eq("1")].reset_index(drop=True)
    return body, header


def num(s: pd.Series) -> pd.Series:
    return pd.to_numeric(s, errors="coerce").astype("Int64")


def check_plan() -> None:
    """The plan's texts and every question the export words, word for word."""
    plan = norm(PAP_TXT.read_text())
    plan = re.sub(r"(\w)- (\w)", r"\1\2", plan)  # pdftotext's line-end hyphenation
    plan = re.sub(r" \d{1,2} (?=[a-z])", " ", plan)  # a page number inside a sentence
    for text in [INTRO, *T1_PARAS, T2_PARA, T3_PARA, PROMPT, Q_INC, Q_CORP, Q_EXCESS,
                 Q_INSURANCE, Q_FAIR, Q_PROFIT, Q_MANIP.replace("\n", " "), Q_TRUST]:  # fmt: skip
        assert (
            norm(text).replace("lower-income workers", "lowerincome workers")
            in plan.replace("lower-income workers", "lowerincome workers")
            or norm(text) in plan
        ), text[:60]
    for label in PLAN_REGIONS + INCOME + list(PERSONA["employment_status"][1].values()):
        assert norm(label) in plan, label


def check_export() -> None:
    body, header = raw()
    h = {c: norm(str(header[c])) for c in body.columns}
    assert h["Q23_1"] == norm(Q_INC + SLIDER_LABEL)
    assert h["Q24_6"] == norm(Q_CORP + SLIDER_LABEL)
    assert h["Q26"] == norm(Q_EXCESS)
    for var, item in INSURANCE_ITEMS.items():
        assert h[var] == norm(f"{Q_INSURANCE} - {item}"), var
    for var, item in FAIR_ITEMS.items():
        assert h[var] == norm(f"{Q_FAIR} - {item}"), var
    assert h["Q30"] == norm(Q_PROFIT)
    assert h["Q32"] == norm(Q_MANIP), h["Q32"]
    assert h["Q45"] == h["Q4"] == norm(Q_TRUST)
    for var in DESCRIPTION_VAR.values():
        assert h[var] == norm(PROMPT + " [Please write at least one sentence]"), var
    # Arms: the codebook's Ns; each arm and only it wrote a description.
    assert body["Treatment"].value_counts().to_dict() == ARM_N
    for arm, var in DESCRIPTION_VAR.items():
        wrote = body[var].fillna("").str.strip().ne("")
        assert wrote[body["Treatment"].eq(arm)].mean() > 0.99, arm
        assert not wrote[body["Treatment"].ne(arm)].any(), arm
    # Each arm's own details appear in its own descriptions only (see the docstring).
    text = pd.Series("", index=body.index)
    for arm, var in DESCRIPTION_VAR.items():
        sel = body["Treatment"].eq(arm)
        text[sel] = body.loc[sel, var].fillna("").str.lower()
    share = lambda pat: text.str.contains(pat, regex=True).groupby(body["Treatment"]).mean()  # noqa: E731
    lock, war = share(r"lockdown|lock down|from home|remote"), share(r"world war|excess")
    assert lock["T2"] > 0.08 and lock[["T1", "T3"]].max() < 0.02, lock
    assert war["T3"] > 0.08 and war[["T1", "T2"]].max() < 0.01, war
    # Codes label-anchored in both display directions (means within 0.2).
    for var, pre in [("Q26", "Q26_DO_"), ("Q32", "Q32_DO_"), ("Q45", "Q45_DO_"),
                     ("Q10.6_1", "Q25_ADO_"), ("Q10.6_2", "Q25_ADO_"), ("Q50_2", "Q29_ADO_")]:  # fmt: skip
        cols = [c for c in body.columns if c.startswith(pre)]
        order = body[cols].fillna("-").agg("|".join, axis=1)
        means = num(body[var]).where(lambda x: x != MISSING).groupby(order).mean().dropna()
        assert len(means) == 2 and means.max() - means.min() < 0.2, (var, means)
    # Q45 only for the post-treatment half.
    post = body["FL_104_DO_FL_106"].eq("1")
    assert post.sum() == 2004 and body.loc[~post, "Q45"].isna().all()
    # Codes within the declared sets.
    for var in [o["var"] for o in outcomes()]:
        vals = set(num(body[var]).dropna()) - {MISSING}
        o = next(o for o in outcomes() if o["var"] == var)
        allowed = (
            set(PROFIT_RECODE)
            if var == "Q30"
            else set(range(o["scale"]["min"], o["scale"]["max"] + 1))
        )
        assert vals <= allowed, (var, vals - allowed)
    for var, labels in PERSONA.values():
        vals = set(num(body[var]).dropna())
        assert vals <= set(labels) | PERSONA_BLANK.get(var, set()), (var, vals)


def prep() -> pd.DataFrame:
    check_plan()
    check_export()
    body, _ = raw()
    out = pd.DataFrame(
        {"ResponseId": body["ResponseId"], "treat": body["Treatment"].map(lambda t: ARMS[t][0])}
    )
    for o in outcomes():
        out[o["var"]] = num(body[o["var"]])
    # Q30 written in order here (rule 7 reads a recipe recode as a quantity; these stored
    # codes are not one): 0 not enough -> 1, 2 fair -> 2, 1 too much -> 3.
    out["Q30"] = out["Q30"].map(lambda v: PROFIT_RECODE.get(v, v) if pd.notna(v) else v)
    for field, (var, labels) in PERSONA.items():
        out[field] = [labels.get(int(v)) if pd.notna(v) else None for v in num(body[var])]
    return out


def arm_text(arm: str) -> str:
    if arm == "Control":
        return SENTINEL
    _, _, extra = ARMS[arm]
    return "\n\n".join([INTRO, *T1_PARAS, *extra, NARRATION])


def recipe() -> dict[str, Any]:
    arms = [
        {
            "raw_values": {"treat": code},
            "condition_num": code,
            "factors": {"information": level},
            "text": arm_text(arm),
        }
        for arm, (code, level, _) in ARMS.items()
    ]
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_1V3H2N.py; every judgement is in its docstring.

Prolific, UK adults, July 2023, 3,997 who consented. Each person was randomly given one of
four: no text (control), or a short text on the pandemic's unequal toll (T1), T1 plus how
lockdowns hit lower-income workers (T2), or T1 plus how excess profits were taxed in the world
wars but not in the pandemic (T3). Then questions on taxing the rich, social insurance, the
fairness of compensatory policies, industry profits, the government's responsibility and
trust in government.

WORDING. The three texts are the pre-analysis plan's (OSF akm7b, Appendix A.4), which
Kenneth Scheve named as the texts (14 Dec 2026); no fielded script is deposited. The plan
predates fielding, so rich ruled (14 Dec 2026) that it is good enough on this evidence: each
arm's own details appear in that arm's written descriptions and no other, and every question
the export words matches the plan. Scheve then confirmed the plan's texts are the fielded
ones ("Yes, that is the exact text.", 14 Dec 2026). The last sentence of each treatment text is OURS in
part: "You were then asked to" narrates the writing task that followed on the same page; the
rest is the prompt's words. Control's "To answer more questions, please click on the arrow."
is survey mechanics; it carries the no-stimulus sentinel.

OUTCOMES. The export's words, which equal the plan's. Sliders 0-100 (set at 35 and 25);
431 and 381 people answer exactly the preset value, which cannot be told apart from a slider
left untouched, and are kept as answers, as the authors keep them. Q32 is the plan's
"manipulation check" but asks an opinion (is the government responsible), not recall, and the
authors analyse it as an outcome, so it is built as one.
The excess profits tax scale names its endpoints only: its middle option is "Might or might
not" in the plan and "Maybe yes, maybe not" in the authors' labels. Grid options read from
the plan's screenshots (favour/oppose, British spelling; unfair/fair with "Neutral"). Q30 is
rebuilt in order (stored 0 not enough, 1 too much, 2 fair). Q45 (trust) only for the half
asked it after the text. Options were shown ascending or descending per person; the codes are
label-anchored (asserted), so none is flipped. -99 dropped. Not built: Q27 (select all that
apply), Q33 (free text), the pre-treatment questions, party (asked after the text; its
fielded list is unknown), pandemic assistance.

PERSONA (end of survey): sex (9 "Other/Do not want to say" blank), region (the plan's
"Greater London" and "South East (excluding Greater London)" written London and South East),
ethnicity ("Caribbean, or African" written without the serial comma), and, under their own
names because no crosswalk scheme has them: age band, monthly household income (-99 blank),
education level, marital status (married merged with civil partnership), employment status.
Code meanings from the authors' do-file and codebook; words from the plan.

Reproduced from the built rows: the codebook's arm Ns and its tabulation of every
categorical outcome. The paper's Table 1 and figures were not read (paywalled)."""
    return {
        "study_id": STUDY_ID,
        "source": "dataverse",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "ResponseId",
        "notes": notes,
        "condition": {
            "source_vars": ["treat"],
            "factors": ["information"],
            "considered_and_rejected": {
                "pre_treatment": "Q2_1 left-right, Q3 role of government, Q4 trust (half), Q5_1 "
                "equal treatment: asked before the text, in the outcomes' domain, so neither "
                "outcome nor persona",
                "Q9_Q11": "mock-vignette attention check on another topic, before the text",
                "Q14_Q17_Q20": "free-text descriptions of the text read",
                "Q27": "select-all list of tax reforms: unticked boxes are blank",
                "Q33": "free-text reasons",
                "Q44": "party, asked after the text; its fielded list differs from the plan's",
                "Q46": "pandemic assistance received",
            },
            "arms": arms,
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(0, 101)},
        "missing_codes": [MISSING],
        "persona_map": {field: field for field in PERSONA},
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
