#!/usr/bin/env python3
"""Write recipes/reshare_858804.yaml: does justifying a city-centre driving charge on
environmental grounds, on health grounds, or on either with the other as a co-benefit, change
how far people approve of it?

    uv run python scripts/gen_reshare_858804.py --prep    # check the files, write the coded CSV
    uv run python scripts/gen_reshare_858804.py           # write the recipe
    uv run python scripts/gen_reshare_858804.py --check   # exit 1 if the recipe differs

Brown J & Stowasser T, "Justifying a Driving Charge: Health versus Environmental Messaging and
Public Approval" (University of Stirling; ESRC-funded; pre-registered at osf.io/3puad). Data,
survey flow and Stata code: UK Data Service ReShare record 858804, "Survey of Public Approval of
a City-Centre Driving Charge, 2024", doi:10.5255/UKDA-SN-858804, which `succeeds` record 858451
(doi:10.5255/UKDA-SN-858451) holding the same 698 answers under longer column names (asserted).
Both records: access category "open", "available to any user without the requirement for
registration for download/access", document licence cc_by (ReShare JSON export, read 16 Dec
2026). Prolific, UK residents aged 18+, quota-matched to the UK on age, gender and ethnicity,
fielded 23 August 2024, 698 respondents after the authors' exclusions.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/reshare_858804/, gitignored; downloaded 16 Dec 2026)
  858804_Bundle.zip -> b858804/858804_bundle/ (the zip nests a second, identical copy one level
      down, plus the 858451-named CSV): "Justifying a driving charge _ Dataset.csv" (the data),
      "Survey flow to aid data sheet interpretation.pdf" (the Qualtrics print; flow.txt is its
      `pdftotext -layout`), README.txt, the cleaning and analysis do-files and their Stata logs
      (Justifying_driving_charge_analysis.log is the answer key), census files (not used).
  858451_bundle.zip -> b858451/858451_bundle/: the earlier deposit; the same survey print
      (byte-identical) and the same data (asserted).

UK? Yes, the whole of it: the consent screen requires "a UK resident", the data's country of
residence is England 584, Scotland 59, Wales 37, Northern Ireland 18. No city is named: the
charge is hypothetical, "the city centre" with no place given, and the texts speak of "the UK".

THE DESIGN (survey flow). After consent, a BlockRandomizer put each person in one of five
blocks: four justification blocks (E environmental, H health, Eh environmental with a health
co-benefit, He health with an environmental co-benefit), each one paragraph followed by five
agree/disagree statements about "this issue" and one question on when the UK will feel its
effects; or the control block, an ESRC funder paragraph and six filler questions about research
councils. Then each treatment group saw a block repeating its own paragraph as a reminder, the
policy vignette and the approval question, then the motive question; the control group saw the
vignette, approval and motive. Then demographics, then climate-change beliefs and political
trust. The data carry no assignment column: each block's items sit in their own columns, blank
for everyone else, and the authors infer the group from which are filled (cleaning do-file).
`--prep` does the same and asserts that every person has answers in exactly one block's
columns, on the approval, motive and attention-check items AND on the psychological-distance
(treatment) or filler (control) items, the two blocks agreeing. Group sizes 154 / 141 / 138 /
135 / 130, the README's (asserted).

WORDING AUTHORITY. The Qualtrics print (both deposits ship the same file). The four paragraphs
as first shown (Block 2) and as repeated in the reminder blocks are the same words (asserted;
the reminders break E, H and Eh into lines, which is layout). Typography to ASCII ("people's").

CONDITIONS. One factor, `justification`, five levels, the authors' coding 0-4.
  - Approval, motive, climate beliefs and trust: the arm's text is its justification paragraph
    and then the vignette, "Assume that policy-makers are introducing a new transport policy
    which does not exist at the moment: All petrol and diesel vehicles that enter the city
    centre will be charged." -- the block the approval question sat in, word for word. The
    control text is the vignette alone. The "____" rule under each reminder is layout, dropped.
  - The six distance items (treatment arms only): the paragraph alone (item `condition_text`),
    because they were asked on its first showing, before the vignette existed for them.
  - NOT IN ANY ROW: the control block's ESRC paragraph and its six filler questions (a placebo
    for completion time, naming the funder, nothing about the policy; the authors' control is
    "policy description only, no justification"); for the treatment arms, the distance items
    answered between the first showing and the reminder are not narrated. Both are omissions of
    things shown, not additions; no words of ours anywhere.

OUTCOMES (task, column, scale). Every wording word for word from the print.
  0-4 the distance statements, in the print's row order (local, far, developing countries,
      people like me, uncertain), each "Thinking about the <environmental | health |
      environmental-health | health-environmental> issue above, how much do you agree or
      disagree with the following statements:" then the statement (the stem names the arm's
      issue, so each arm overrides the question); 1 Strongly disagree .. 5 Strongly agree;
  5   when the UK will start feeling the effects, 1 "We are already feeling the effects" ..
      5 "Never", the print's order, midpoint "In the next 25 years";
  6   approval, 1 Strongly disapprove .. 7 Strongly approve (the authors' coding);
  7   the policy makers' main reason, nominal, options numbered in the print's order with
      "Other" kept as an option (CONVENTIONS, outcome types);
  8   beliefs about climate change, nominal, the four statements in the print's order;
  9-11 political trust, "In your view, how much of the time do elected officials..." and each
      item, 1 None of the time .. 4 All or most of the time.
  8-11 were asked at the end, after demographics, of everyone: measured after the treatment, so
  outcomes, never persona (the 1V3H2N precedent for trust asked after the text).
  NOT BUILT: the attention checks (all passed by construction: the sample is post-exclusion),
  the free-text "Other, please explain" answers, the control-only filler questions.

PERSONA (all asked after the stimulus, in the demographics block; none names the treatment's
content, rich's ruling of 16 Dec 2026 on post-stimulus persona that names nothing in it):
  - age <- Age_10_TEXT, the typed age (Prefer not to say: blank, 5);
  - gender, Male / Female / Non-binary (Prefer not to say: blank, 2);
  - gross_personal_income <- Income, the eleven bands as printed ("£0-£9,999" ...; Prefer not
    to say blank, 31). Under its own existing extra name, because the income crosswalk has no
    scheme for these bands and none may be added here (catalog);
  - country_of_residence, England / Scotland / Wales / Northern Ireland (an existing extra name;
    the region crosswalk has no nation-level value for England);
  - urban_rural <- City versus rural, the four labels as printed (Prefer not to say blank, 1);
  - driving_licence <- license, Yes / No;
  - how_often_drives, how_often_drives_into_city_centre <- drive reg, drivecity, the print's
    eight labels; asked only of licence holders, so BLANK for the 125 without one (the authors
    code them "I don't drive"; we do not answer for them);
  - how_often_uses_public_transport <- Public transport, the eight labels.
  The driving items are behaviour, not opinion, and are kept although they bear directly on a
  city-centre charge: who drives into a city centre is exactly what a model of who approves
  should be able to use, and nothing in the condition states what drivers think.
  LEFT OUT: Prolific's demographics file (a separate file with no key to the survey rows).

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is the block whose columns are filled
(asserted two ways); the persona is above; the non-answers are "Prefer not to say" only
(blanked), and no outcome offers one; the texts carry no directives.

ANSWER KEY (tests/test_gen_reshare_858804.py, from the BUILT rows; the authors' Stata log):
OLS of approval on any message and on the four groups (coefficients, SEs, R2, N); the motive by
group cross-tab and the odds ratios of "raise funds"; approval on the motive; the climate-belief,
gender, age-group, area-type and income moderation models (persona and outcomes from the built
rows); the distance index's Cronbach's alpha and its regression on the environmental messages
among the treated; the trust index's alpha.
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
STUDY_ID = "reshare_858804"
RAW = REPO / "data" / "raw" / STUDY_ID
BUNDLE = RAW / "b858804" / "858804_bundle"
DATA = BUNDLE / "Justifying a driving charge _ Dataset.csv"
EARLIER = (
    RAW
    / "b858451"
    / "858451_bundle"
    / "Public approval of a city centre driving charge UK representative sample (n=698).csv"
)
FLOW_TXT = RAW / "flow.txt"  # pdftotext -layout "Survey flow to aid data sheet interpretation.pdf"
LOG = BUNDLE / "Justifying_driving_charge_analysis.log"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

LICENCE = (
    "CC BY: UK Data Service ReShare record 858804, document licence cc_by, access category "
    'open ("available to any user without the requirement for registration"), '
    "doi:10.5255/UKDA-SN-858804; it succeeds record 858451 (the same data, same terms). Read "
    "from the ReShare JSON export 16 Dec 2026."
)
PAPER = (
    'Brown J & Stowasser T, "Justifying a Driving Charge: Health versus Environmental Messaging '
    'and Public Approval" (University of Stirling, ESRC). Data, survey flow and Stata code: UK '
    'Data Service ReShare 858804, "Survey of Public Approval of a City-Centre Driving Charge, '
    '2024", doi:10.5255/UKDA-SN-858804 (succeeds 858451). Pre-registration: osf.io/3puad.'
)
TITLE = (
    "A city-centre driving charge: whether justifying it by the environment, by health, or by "
    "either with the other as a co-benefit changes how far people approve of it, what they "
    "think it is for, and how distant the issue feels (UK adults, Prolific, August 2024)"
)

# --- the words (survey print, typography normalised) -----------------------------------------
E = (
    "There is widespread agreement amongst scientists that to address climate change, we must "
    "reduce the level of greenhouse gas emissions being released into the air. Petrol and "
    "diesel vehicles produce greenhouse gas emissions that are harmful to the environment and "
    "contribute to climate change. A reduction in greenhouse gas emissions will lower the "
    "occurrence of severe weather events in the UK, such as flooding and storms."
)
H = (
    "There is widespread agreement amongst scientists that to address air pollution, we must "
    "reduce the level of toxins being released into the air. Petrol and diesel vehicles "
    "produce toxins that are harmful to humans and contribute to air pollution. A reduction in "
    "toxins will lower the occurrence of health issues in the UK, such as respiratory "
    "infections and more serious diseases."
)
EH = (
    f"{E} This will also be beneficial for people's health, as some greenhouse gas emissions "
    "contribute to air pollution."
)
HE = (
    f"{H} This will also be beneficial for the environment, as some toxins contribute to "
    "climate change."
)
VIGNETTE = (
    "Assume that policy-makers are introducing a new transport policy which does not exist at "
    "the moment: All petrol and diesel vehicles that enter the city centre will be charged."
)

# group -> (factor level, paragraph, the print's names: first showing, reminder, vignette,
#           DV, the issue named in the distance stem, the data's column suffix)
ARMS: dict[int, tuple[str, str, tuple[str, str, str, str], str, str]] = {
    0: ("none", "", ("", "", "Control Vignette", "Control DV"), "", ""),
    1: ("environmental", E, ("T1: E", "E reminder", "E Vignette", "E DV"), "environmental", "e"),
    2: ("health", H, ("T2:H", "H reminder", "H Vignette", "H DV"), "health", "h"),
    3: (
        "environmental with health co-benefit",
        EH,
        ("T3: EH", "EH reminder", "EH Vignette", "EH DV"),
        "environmental-health",
        "eh",
    ),
    4: (
        "health with environmental co-benefit",
        HE,
        ("T4: HE", "HE reminder", "HE Vignette", "HE DV"),
        "health-environmental",
        "he",
    ),
}
ARM_N = {0: 154, 1: 141, 2: 138, 3: 135, 4: 130}
GROUP_PREFIX = {0: "Control", 1: "E", 2: "H", 3: "EH", 4: "HE"}

PD_STEM = (
    "Thinking about the {issue} issue above, how much do you agree or disagree with the "
    "following statements:"
)
# task -> (coded column, data column stem, statement)
PD_ITEMS: dict[int, tuple[str, str, str]] = {
    0: ("pd_local", "local", "My local area is likely to be affected by this issue."),
    1: ("pd_far", "far", "This issue will mostly affect areas that are far away from here."),
    2: ("pd_dev", "dev", "This issue will mostly affect developing countries."),
    3: ("pd_like_me", "likeme", "This issue is likely to have a big impact on people like me."),
    4: ("pd_uncertain", "uncertain", "I am uncertain that this issue is really happening."),
}
AGREE = {
    "Strongly disagree": 1,
    "Disagree": 2,
    "Neither agree or disagree": 3,
    "Agree": 4,
    "Strongly agree": 5,
}
TEMPORAL_Q = (
    "When, if at all, do you think the United Kingdom will start feeling the effects of this issue?"
)
TEMPORAL = {
    "We are already feeling the effects": 1,
    "In the next 10 years": 2,
    "In the next 25 years": 3,
    "In the next 50 years or beyond": 4,
    "Never": 5,
}
DV_Q = "Do you approve or disapprove of this policy being implemented?"
APPROVE = {
    "Strongly disapprove": 1,
    "Disapprove": 2,
    "Somewhat disapprove": 3,
    "Neither approve or disapprove": 4,
    "Somewhat approve": 5,
    "Approve": 6,
    "Strongly approve": 7,
}
MOTIVE_Q = (
    "In your opinion, what is the main reason that policy makers are introducing this policy?"
)
MOTIVE = {
    "To reduce greenhouse gas emissions": 1,
    "To reduce toxins": 2,
    "To raise funds": 3,
    "Other": 4,
}
CC_Q = "Which of these statements most accurately reflects your beliefs about climate change?"
CAUSE = {  # the print's order
    "Climate change is happening and is caused by human activities.": 1,
    "Climate change is happening and is caused about equally by human activities and natural "
    "changes in the environment.": 2,
    "Climate change is happening but it is not caused by human activities.": 3,
    "Climate change is not happening.": 4,
}
TRUST_STEM = "In your view, how much of the time do elected officials..."
# task -> (coded column, data column, item)
TRUST_ITEMS: dict[int, tuple[str, str, str]] = {
    9: (
        "trust_laws",
        "trustlaws",
        "Do a good job promoting laws and policies that serve the public interest?",
    ),
    10: (
        "trust_resources",
        "trustresources",
        "Handle the resources available to them in a responsible way?",
    ),
    11: ("trust_info", "trustinfo", "Provide fair and accurate information to the public?"),
}
TRUST = {
    "None of the time": 1,
    "Only a little of the time": 2,
    "Some of the time": 3,
    "All or most of the time": 4,
}

# --- persona: field -> (data column, the print's labels in order) -----------------------------
PREFER_NOT = "Prefer not to say"
INCOME = [
    "£0-£9,999",
    "£10,000 - £19,999",
    "£20,000 - £29,999",
    "£30,000 - £39,999",
    "£40,000 - £49,999",
    "£50,000 - £59,999",
    "£60,000 - £69,999",
    "£70,000 - £79,999",
    "£80,000 - £89,999",
    "£90,000 - £99,999",
    "£100,000 or more",
]
FREQUENCY = [
    "Every day",
    "Almost every day",
    "Two to three times per week",
    "About once a week",
    "About once a fortnight",
    "About once a month",
    "Less than once a month",
]
PERSONA: dict[str, tuple[str, list[str]]] = {
    "age": ("Age_10_TEXT", []),
    "gender": ("Gender", ["Male", "Female", "Non-binary"]),
    "gross_personal_income": ("Income", INCOME),
    "country_of_residence": (
        "Country of residence",
        ["England", "Northern Ireland", "Scotland", "Wales"],
    ),
    "urban_rural": (
        "City versus rural",
        [
            "A city",
            "A large town (25,000+ population)",
            "A small town (5,000-24,999 population)",
            "A rural area",
        ],
    ),
    "driving_licence": ("license", ["Yes", "No"]),
    "how_often_drives": ("drive reg", [*FREQUENCY, "I don't drive"]),
    "how_often_drives_into_city_centre": ("drivecity", [*FREQUENCY, "I don't drive"]),
    "how_often_uses_public_transport": (
        "Public transport",
        [*FREQUENCY, "I don't use public transport"],
    ),
}


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def read() -> pd.DataFrame:
    return pd.read_csv(DATA)


def flow() -> str:
    """The print as one string: page footers, page breaks and matrix radio buttons removed."""
    text = re.sub(r"Page \d+ of 37|Page Break", " ", FLOW_TXT.read_text())
    text = norm(text)
    return re.sub(r"(?: o)+(?= )", "", text)  # the "o" radio buttons between matrix rows


def check_texts() -> None:
    """Every word of every condition and outcome is in the print, where the design says."""
    q = flow()
    for group, (_, para, (first, reminder, vignette, dv), issue, _) in ARMS.items():
        assert f"{vignette} {VIGNETTE} {dv} {DV_Q}" in q, group
        if group == 0:
            # The control block reaches the vignette straight after its last filler question,
            # with no paragraph between, and its vignette sits inside that block.
            assert f"Traditional media (TV, newspapers) (27) {vignette} {VIGNETTE}" in q
            assert q.index(vignette) < q.index("End of Block: Block 2(v) Control")
            continue
        assert f"{first} {para}" in q, group
        assert f"{reminder} {para} ____ {vignette} {VIGNETTE}" in q, group
        stem = PD_STEM.format(issue=issue)
        items = " ".join(f"{s} ({i + 1})" for i, (_, _, s) in PD_ITEMS.items())
        # The matrix header sits between the stem and the rows; check the rows in order.
        block = q[q.index(f"{first} {para}") :]
        block = block[: block.index("End of Block")]
        assert stem in block, group
        assert items in re.sub(r"Strongly .*?\(5\) ", "", block, count=1), group
        assert f"{TEMPORAL_Q} " in block, group
    # The answer options, in the print's order and with its codes.
    dv = " ".join(f"{k} ({c})" for k, c in zip(reversed(APPROVE), range(15, 22), strict=True))
    assert q.count(dv) == 5
    motive = " ".join(f"{k} ({c})" for k, c in zip(MOTIVE, range(8, 12), strict=True))
    assert q.count(f"{MOTIVE_Q} {motive}") == 5
    temporal = " ".join(f"{k} ({c})" for k, c in zip(TEMPORAL, range(6, 11), strict=True))
    assert q.count(f"{TEMPORAL_Q} {temporal}") == 4
    cause = " ".join(f"{k} ({c})" for k, c in zip(CAUSE, (5, 2, 6, 1), strict=True))
    assert f"cause of cc {CC_Q} {cause}" in q
    assert f"pol trust 1 {TRUST_STEM}" in q
    for i, (_, _, item) in enumerate(TRUST_ITEMS.values(), start=1):
        assert f"{item} ({i})" in q, item
    assert "you are a UK resident" in q


def coded(series: pd.Series, codes: dict[str, int]) -> pd.Series:
    """Text answers to codes; a blank stays blank and any other text stops the run."""
    out = series.map(lambda v: None if pd.isna(v) else codes[norm(str(v))])
    return pd.array(out, dtype="Int64")


def check_deposit() -> None:
    df = read()
    assert len(df) == 698
    earlier = pd.read_csv(EARLIER)
    # 858451 holds the same answers: its PD columns carry long names, in the same order.
    assert earlier.shape == (698, 65)
    shared = [c for c in df.columns if c in earlier.columns]
    assert len(shared) == 41
    for c in shared:
        assert df[c].fillna("").astype(str).equals(earlier[c].fillna("").astype(str)), c
    long = [c for c in earlier.columns if c not in df.columns]
    pd_cols = [c for c in df.columns if c not in earlier.columns and c != "Duration seconds"]
    assert len(long) == len(pd_cols) == 24
    for a, b in zip(pd_cols, long, strict=True):
        assert df[a].fillna("").astype(str).equals(earlier[b].fillna("").astype(str)), (a, b)
    # Everyone passed the second attention check (post-exclusion sample).
    assert df["Attention check 2"].eq("Disapprove").all()


def groups() -> pd.Series:
    """Each person's block, from which DV column is filled; checked against the PD block."""
    df = read()
    by_dv = pd.Series(pd.NA, index=df.index, dtype="Int64")
    for g, prefix in GROUP_PREFIX.items():
        filled = df[f"{prefix} DV"].notna()
        assert not (filled & by_dv.notna()).any(), g
        by_dv[filled] = g
        # The motive and attention check of the same block: filled for exactly the same people.
        att = {0: "Control attention c", 1: "E Attention Check"}.get(
            g, f"{prefix} Attention check 1"
        )
        assert df[f"{prefix} Motivation"].notna().equals(filled), g
        assert df[att].notna().equals(filled), g
    assert by_dv.notna().all()
    # The first block: six distance items for a treatment group, six fillers for control.
    for g, (_, _, _, _, suffix) in ARMS.items():
        mine = by_dv.eq(g)
        cols = (
            # CG Q4 is blank for one control respondent and CG Q6 is tick-all: blank-only
            # outside control is still asserted for both below.
            ["CG Q1", "CG Q2", "CG Q3", "CG Q5"]
            if g == 0
            else [f"{stem}{suffix}" for _, stem, _ in PD_ITEMS.values()] + [f"temporal{suffix}"]
        )
        assert df.loc[mine, cols].notna().all().all(), g
        assert df.loc[~mine, cols].isna().all().all(), g
    assert df.loc[by_dv.ne(0), ["CG Q4", "CG Q6"]].isna().all().all()
    assert by_dv.value_counts().to_dict() == ARM_N
    return by_dv


def merged(group: pd.Series, column: Any, codes: dict[str, int]) -> pd.Series:
    """One coded column from the per-block columns: each person's own block only."""
    df = read()
    out = pd.Series(pd.NA, index=df.index, dtype="Int64")
    for g in ARM_N:
        col = column(g)
        if col is None:
            continue
        mine = group.eq(g)
        vals = coded(df[col], codes)
        out[mine] = vals[mine.to_numpy()]
        assert pd.Series(vals)[mine.to_numpy()].notna().all(), col
    return out


def persona_value(name: str, labels: list[str], v: Any) -> Any:
    if pd.isna(v):
        return None
    if name == "age":
        return int(float(v))
    text = norm(str(v))
    if text == PREFER_NOT:
        return None
    assert text in [norm(x) for x in labels], (name, text)
    return text


def prep() -> pd.DataFrame:
    check_texts()
    check_deposit()
    df = read()
    group = groups()
    out = pd.DataFrame({"id": range(1, len(df) + 1), "group": group})
    for _task, (col, stem, _) in PD_ITEMS.items():
        out[col] = merged(group, lambda g, s=stem: f"{s}{ARMS[g][4]}" if g else None, AGREE)
    out["pd_temporal"] = merged(group, lambda g: f"temporal{ARMS[g][4]}" if g else None, TEMPORAL)
    out["approval"] = merged(group, lambda g: f"{GROUP_PREFIX[g]} DV", APPROVE)
    out["motive"] = merged(group, lambda g: f"{GROUP_PREFIX[g]} Motivation", MOTIVE)
    out["cause_cc"] = coded(df["cause of cc"], CAUSE)
    for col, src, _ in TRUST_ITEMS.values():
        out[col] = coded(df[src], TRUST)
    assert out[["approval", "motive", "cause_cc", "trust_laws"]].notna().all().all()
    # Age: the typed age where "Please type your age here:" was chosen, else blank.
    typed = df["Age"].eq("Please type your age here:")
    assert typed.sum() == 693 and df.loc[~typed, "Age"].eq(PREFER_NOT).all()
    assert df.loc[typed, "Age_10_TEXT"].notna().all() and df.loc[~typed, "Age_10_TEXT"].isna().all()
    for name, (col, labels) in PERSONA.items():
        vals = [persona_value(name, labels, v) for v in df[col]]
        out[name] = pd.array(vals, dtype="Int64") if name == "age" else vals
    assert out["age"].dropna().between(18, 100).all()
    # Asked only of licence holders: blank for the rest, never "I don't drive".
    for name in ("how_often_drives", "how_often_drives_into_city_centre"):
        assert out[name].isna().equals(out["driving_licence"].eq("No")), name
    return out


# --- the recipe -------------------------------------------------------------------------------
NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_reshare_858804.py; every judgement is in its docstring.

Prolific, UK residents 18+, quota-matched on age, gender and ethnicity, 23 August 2024, 698
respondents after the authors' exclusions. A block randomiser (no column; inferred from which
block's items are filled, asserted two ways) showed one of four justification paragraphs,
environmental (141), health (138), environmental with a health co-benefit (135), health with an
environmental co-benefit (130), each followed by five distance statements and a when-will-the-UK-
feel-it question; or (control, 154) an ESRC funder paragraph and six filler questions. Then the
treatment groups saw their paragraph again, all saw the vignette (a charge on petrol and diesel
vehicles entering the city centre), approval (7 points) and the policy makers' main reason.
Climate beliefs and political trust came at the end.

WORDING. The Qualtrics print, word for word (typography to ASCII). Approval, motive, beliefs and
trust rows: the paragraph then the vignette (the block the approval question sat in); control:
the vignette alone. The six distance rows: the paragraph alone (item condition_text), as first
shown. Not in any row: the control's ESRC placebo paragraph and filler questions, and the
distance questions answered between the paragraph's two showings. No words of ours.

NOT BUILT: attention checks, free-text "Other" explanations, control filler questions.

PERSONA (demographics block, after the stimulus; none names it): age, gender, personal income
(bands as printed), country of residence, area type, driving licence, how often they drive and
drive into a city centre (licence holders only; blank otherwise), public transport use.

Reproduced from the built rows: the authors' Stata log (treatment-effect OLS, motive cross-tab
and odds ratios, approval on motive, moderation by climate belief, gender, age group, area and
income, distance-index alpha and regression, trust alpha)."""


def recipe() -> dict[str, Any]:
    data = pd.read_csv(RAW / DATA_FILE)  # consume --prep's output, not the deposit
    assert len(data) == 698
    arms = []
    for group, (level, para, _, issue, _) in ARMS.items():
        arm: dict[str, Any] = {
            "raw_values": {"group": group},
            "condition_num": group,
            "factors": {"justification": level},
            "text": f"{para}\n\n{VIGNETTE}" if para else VIGNETTE,
        }
        if para:
            items: dict[int, dict[str, str]] = {
                task: {
                    "condition_text": para,
                    "outcome_question": f"{PD_STEM.format(issue=issue)}\n\n{statement}",
                }
                for task, (_, _, statement) in PD_ITEMS.items()
            }
            items[5] = {"condition_text": para}
            arm["items"] = items
        arms.append(arm)
    agree = {"min": 1, "max": 5, "min_label": "Strongly disagree", "max_label": "Strongly agree"}
    agree["mid_label"] = "Neither agree or disagree"
    outcomes: list[dict[str, Any]] = [
        {
            "var": col,
            "task_num": task,
            # Every arm that answers these overrides the wording with its own issue; control
            # was never asked and has no rows.
            "question": f"{PD_STEM.format(issue=ARMS[1][3])}\n\n{statement}",
            "scale": dict(agree),
        }
        for task, (col, _, statement) in PD_ITEMS.items()
    ]
    outcomes += [
        {
            "var": "pd_temporal",
            "task_num": 5,
            "question": TEMPORAL_Q,
            "scale": {
                "min": 1,
                "max": 5,
                "min_label": "We are already feeling the effects",
                "max_label": "Never",
                "mid_label": "In the next 25 years",
            },
        },
        {
            "var": "approval",
            "task_num": 6,
            "question": DV_Q,
            "scale": {
                "min": 1,
                "max": 7,
                "min_label": "Strongly disapprove",
                "max_label": "Strongly approve",
                "mid_label": "Neither approve or disapprove",
            },
        },
        {
            "var": "motive",
            "task_num": 7,
            "question": MOTIVE_Q + "".join(f"\n({c}) {k}" for k, c in MOTIVE.items()),
            "scale": {"min": 1, "max": 4, "nominal": True},
        },
        {
            "var": "cause_cc",
            "task_num": 8,
            "question": CC_Q + "".join(f"\n({c}) {k}" for k, c in CAUSE.items()),
            "scale": {"min": 1, "max": 4, "nominal": True},
        },
    ]
    outcomes += [
        {
            "var": col,
            "task_num": task,
            "question": f"{TRUST_STEM}\n\n{item}",
            "scale": {
                "min": 1,
                "max": 4,
                "min_label": "None of the time",
                "max_label": "All or most of the time",
            },
        }
        for task, (col, _, item) in TRUST_ITEMS.items()
    ]
    return {
        "study_id": STUDY_ID,
        "source": "reshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES,
        "condition": {
            "source_vars": ["group"],
            "factors": ["justification"],
            "considered_and_rejected": {
                "CG Q1-CG Q6": "control-only filler questions after the ESRC placebo paragraph: "
                "no contrast, not about the policy",
                "attention checks": "instruction checks, not outcomes",
                "explanations": "free text",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {name: name for name in PERSONA},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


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
