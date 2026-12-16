#!/usr/bin/env python3
"""Write recipes/osf_drvsa.yaml: does telling people that Ukrainian refugees may claim
Universal Credit, or may work, change how many visas they think the UK should grant?

    uv run python scripts/gen_osf_drvsa.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_osf_drvsa.py           # write the recipe
    uv run python scripts/gen_osf_drvsa.py --check   # exit 1 if the recipe differs

Afonso A, Negash SM & Wolff EA, "Does the welfare entitlement of refugees reduce openness to
refugee migration? A survey experiment on the welfare entitlement of Ukrainian refugees in the
United Kingdom", Journal of Ethnic and Migration Studies 50(14), 3418-3433 (2024),
doi:10.1080/1369183X.2024.2311646 (open access, CC BY 4.0). Data, questionnaire and code: OSF
project drvsa, "Do Refugee Rights Influence Preferences for Refugee Numbers? ...", licensed
CC-By Attribution 4.0 International (OSF API node_license, read 16 Dec 2026). Prolific, UK
adults, 31 May to 2 June 2022, 1,203 respondents.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_drvsa/, gitignored; downloaded from the OSF API 16 Dec 2026)
  questionnaire_UKRv3.pdf, q.txt  the Qualtrics print of the survey and `pdftotext -layout`.
  ukr_data.dta                    the authors' analysis file (Qualtrics export merged with
                                  Prolific's demographic export, plus their recodes).
  analysis.do                     "Ukraine asylum paper analysis.do", the authors' code.
  pre_analysis_plan_UKR.pdf, pap.txt  the pre-registration (written before fielding).
  weighting_targets_BES2019.xlsx, CodingschemeNSSEC.pdf  not used.
  paper/paper.pdf, paper/paper.txt  the article (Leiden repository copy, CC BY 4.0).

THE DESIGN (questionnaire's survey flow; paper, "Treatments"). After a block of background
questions, everyone read "Now you will be shown information about a current political topic.
Please read it carefully." Then a BlockRandomizer put each person, evenly, into one of four
blocks, recorded as `group` (0 control 301, 1 welfare 301, 2 work 301, 3 work and welfare
300; asserted, and each group answered only its own block's "I have read" item and its own
recall check, asserted). Every block opens with the same two paragraphs on the war and UK
visas; the three treatment blocks then add, on the next page, the welfare text, the work
text, or both. Then all answered the one outcome, then a recall check, then the end.

WORDING AUTHORITY. The questionnaire print is the fielded instrument's export, and the
article, written after fielding, reprints the same texts word for word (asserted below, both
files). The pre-analysis plan's texts are older drafts ("nearly 6 million", "About 107'000
visas ... 54'000"), not used. One sign the print is not the final survey in every respect:
it asks "Where do you live?" with four nations, while the data hold a twelve-region
variable `region` (raw Qualtrics integer, nested exactly within the authors' float `country`,
asserted). No stimulus text depends on it, and the article agrees with the print on every
stimulus word. Typography: the print's curly quotes become ASCII (CONVENTIONS); "6,7 million"
is kept as printed (a decimal comma, a word, not a glyph).

CONDITIONS. shared_context: the focus line and the two opening paragraphs, which every arm
read (the control block is exactly these). Arm text: control none; welfare, work and joint
the treatment page word for word (joint has two paragraphs; its welfare paragraph reads
"... can also claim ...", worded differently from the welfare arm's, as printed). Factors
welfare (no/yes) and work (no/yes), the 2x2 the four blocks make. Dropped: the "Click below
to confirm that you have read the text above ... I have read the text above carefully."
items (survey mechanics). No words of ours.

OUTCOME. `immig_dv`, the question word for word, 0-10, its three labelled points as the
scale's labels. Every respondent answered (asserted). NOT BUILT: the four recall checks
(`attcheck_t0`..`t3`, one per group): post-stimulus checks are not outcomes (CONVENTIONS),
1,203 answers.

EXCLUDED RESPONDENT. One row's Prolific export reads status "RETURNED" and "CONSENT REVOKED"
in every Prolific column (asserted: exactly one, in group 3). The authors keep it; we drop
it, because the person withdrew their consent on the platform, and the answer key adds it
back from the deposit to reproduce the published N of 1,203 (tests). 1,202 rows built.

PERSONA. Every survey question below sits in the "Individual variables" block, asked BEFORE
the focus line and the treatment (questionnaire survey flow). Labels are the questionnaire's.
  - age; gender (0 Male, 1 Female, 2 "Non-binary / third gender", the print's 98 recoded by
    the authors with the same label; Prefer not to say already blank);
  - british_citizen <- uk_citizen, "Are you a British citizen?", Yes / No (blank: 9);
  - region <- `region`, written as the crosswalk's canonical names of the same regions
    ("North East (England)" -> "North East", "Yorkshire and The Humber" -> "Yorkshire and the
    Humber"); the question's wording is not in the print (see WORDING AUTHORITY);
  - education_level <- edlevel, the six labels (Other/blank: 18), under its own name: the
    education crosswalk has no scheme for these labels and none may be added here;
  - employment_status <- employment, six labels (Other/blank: 35), own name for the same
    reason ("A homemaker or stay-at-home parent" has no canonical match);
  - personal_income_before_tax <- income_quintile, the five bands as printed ("Less than
    17'400 GBP" ...); Don't know / Prefer not blank (59). Own name: the income crosswalk has no
    scheme for these bands, and the article calls them personal income before tax;
  - feeling_about_income <- subj_insec (Don't know / Prefer not blank: 25);
  - left_right_self_placement <- lr_scale, rendered as the VXJPN5 precedent does: "5 on a
    scale from 0 (left) to 10 (right)" (the point is the stored code; the endpoint labels are
    the print's; "on a scale from ... to" is OURS, so a middle point keeps its meaning);
  - redistribution_preference <- redist, the same way: "3 on a scale from 0 (Government should
    try to make incomes equal) to 10 (Government should be less concerned about equal
    incomes)". Stored 1-10 and 12 for the screen's points 0-10 (value labels, asserted): the
    point is read from the label, never from the code;
  - voted_2019 <- vote_2019, Yes / No / "I wasn't eligible to vote" (Don't know blank: 10);
  - vote_2019 <- party_voted2019, the party (Don't know, code 12, blank; asked only of those
    who voted);
  - general_election_vote_intention <- party_votenow, the party or "I would not vote" (Don't
    know blank). Party and left-right asked before a stimulus that names no party (rich, 16 Dec
    2026, allows them even after one);
  - ethnicity <- ethnicitysimplified, Prolific's profile (White, Asian, Black, Mixed, Other),
    mapped by the existing crosswalk; blank for one person.
  LEFT OUT:
  - immig_goodbad ("generally bad or good for the UK that people come to live here"): the
    outcome's own domain, immigration (CLAUDE.md, the domain rule), although asked before;
    the answer key reads it from the deposit for the paper's subgroup table;
  - occupation and empl1-4: the self-coded NS-SEC questions; the occupation labels are lists
    of example jobs, and employment status already carries work;
  - Prolific's other profile columns (sex, country of birth, nationality, first language,
    student and employment status): 'DATA EXPIRED' for many, and gender, citizenship and
    employment were asked in the survey itself;
  - the authors' recodes (edu_cat3, income3cat, ...): derived, not answers.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is `group` (the authors' `i.group`);
the persona is above; the non-answers are already blank in the deposit (no Don't know /
Prefer not / Other code is stored, asserted) apart from party_voted2019's 12 "(Don't know)";
the texts carry no directives.

ANSWER KEY (tests/test_gen_osf_drvsa.py, from the BUILT rows): the article's Table 1 / Table
A1 M1 (OLS of the outcome on the group dummies, Stata `robust` = HC1): coefficients and
standard errors to the printed three decimals, adjusted R2, N; Table 2's education subgroups
(low and middle from the built persona); Table 1's immigration subgroups (moderator read from
the deposit); the appendix's mean and SD of the outcome.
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
STUDY_ID = "osf_drvsa"
RAW = REPO / "data" / "raw" / STUDY_ID
DTA = RAW / "ukr_data.dta"
Q_TXT = RAW / "q.txt"  # pdftotext -layout questionnaire_UKRv3.pdf
PAP_TXT = RAW / "pap.txt"  # pdftotext -layout pre_analysis_plan_UKR.pdf
PAPER_TXT = RAW / "paper" / "paper.txt"  # pdftotext -layout paper/paper.pdf
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

LICENCE = (
    "CC-By Attribution 4.0 International, stated on OSF project drvsa (OSF API node_license, "
    "license 563c1cf88c5e4a3877f9e96a). Read 16 Dec 2026. The article is open access under "
    "CC BY 4.0."
)
PAPER = (
    'Afonso A, Negash SM & Wolff EA, "Does the welfare entitlement of refugees reduce openness '
    "to refugee migration? A survey experiment on the welfare entitlement of Ukrainian refugees "
    'in the United Kingdom", Journal of Ethnic and Migration Studies 50(14), 3418-3433 (2024), '
    "doi:10.1080/1369183X.2024.2311646. Data, questionnaire and code: OSF drvsa. "
    "Pre-analysis plan: osf.io/a4nj9."
)
TITLE = (
    "Ukrainian refugees' rights and how many visas the UK should grant: whether learning that "
    "they may claim Universal Credit at once, may work at once, or both, changes the number of "
    "visas people want (UK adults, Prolific, May-June 2022)"
)

# --- the words (questionnaire print, typography normalised) ----------------------------------
FOCUS = (
    "Now you will be shown information about a current political topic. Please read it carefully."
)
WAR = (
    "As you may know, the war in Ukraine has led many Ukrainians to flee their country and seek "
    "refuge in other European countries. Since 24 February 2022, nearly 6,7 million Ukrainians "
    "have left their country."
)
VISAS = (
    "In order to come to the UK, Ukrainians need a valid visa. As of 24 May 2022, about 115,000 "
    "visas for Ukrainian refugees have been issued by the UK Government. 60,000 Ukrainian visa "
    "holders have now arrived in the UK."
)
WELFARE = (
    "Under current government policy, Ukrainians arriving in the UK with a valid visa can claim "
    "Universal Credit (UC) immediately. Universal Credit is a tax-funded benefit to support "
    "people on low incomes, out of work or unable to work. The monthly standard UC allowance for "
    "a single person over 24 is £334.91, with an additional £244 for each dependent child, as "
    "well as payments to help with housing costs if necessary."
)
WORK = (
    "Under current government policy, Ukrainians arriving in the UK with a valid visa have the "
    "right to work as soon as they arrive. When employed, they have a responsibility to pay the "
    "right amount of income tax and national insurance contributions, like other UK residents."
)
JOINT_WELFARE = (
    "Ukrainians arriving in the UK with a valid visa can also claim Universal Credit (UC) "
    "immediately. Universal Credit is a tax-funded benefit to support people on low incomes, "
    "out of work or unable to work. The monthly standard UC allowance for a single person over "
    "24 is £334.91, with an additional £244 for each dependent child, as well as payments to "
    "help with housing costs if necessary."
)
SHARED = f"{FOCUS}\n\n{WAR}\n\n{VISAS}"

# group -> (welfare, work, the treatment page's paragraphs, block's question names in print)
ARMS: dict[int, tuple[str, str, list[str], tuple[str, ...]]] = {
    0: ("no", "no", [], ("control_war",)),
    1: ("yes", "no", [WELFARE], ("t1_war", "t1_benefits")),
    2: ("no", "yes", [WORK], ("t2_asylum", "t2_work")),
    3: ("yes", "yes", [WORK, JOINT_WELFARE], ("t3_asylum", "t3_joint")),
}
ARM_N = {0: 301, 1: 301, 2: 301, 3: 300}

QUESTION = (
    "Assuming that the conflict continues, how many additional visas do you think the UK should "
    'grant Ukrainians fleeing the war in the next 3 months? Answer on this scale where 0 means "much '
    'fewer visas than in the last 3 months" and 10 "many more visas than in the last 3 months".'
)
DV_LABELS = {
    0: "0 (the UK should grant much fewer visas to Ukrainians than in the last 3 months)",
    5: "5 (the UK should grant about the same number of visas to Ukrainians as in the last 3 "
    "months)",
    10: "10 (the UK should grant many more visas to Ukrainians than in the last 3 months)",
}

# --- persona ----------------------------------------------------------------------------------
REGION_CANONICAL = {
    1: "North East",
    2: "North West",
    3: "Yorkshire and the Humber",
    4: "East Midlands",
    5: "West Midlands",
    6: "East of England",
    7: "London",
    8: "South East",
    9: "South West",
    10: "Scotland",
    11: "Wales",
    12: "Northern Ireland",
}
REGION_SOURCE = {
    1: "North East (England)",
    2: "North West (England)",
    3: "Yorkshire and The Humber",
    4: "East Midlands (England)",
    5: "West Midlands (England)",
    6: "East of England",
    7: "London",
    8: "South East (England)",
    9: "South West (England)",
    10: "Scotland",
    11: "Wales",
    12: "Northern Ireland",
}
REGION_COUNTRY = {**dict.fromkeys(range(1, 10), 1), 10: 2, 11: 3, 12: 4}
CITIZEN = {1: "Yes", 0: "No"}  # the print's labels (the data's: "UK citizen: Yes" / "No")
ETHNICITY = {"White", "Asian", "Black", "Mixed", "Other"}
REVOKED = "CONSENT REVOKED"
# Self-placement scales: field -> the print's endpoints, rendered "<point> on a scale from ...".
SCALES = {
    "left_right_self_placement": "0 (left) to 10 (right)",
    "redistribution_preference": "0 (Government should try to make incomes equal) to 10 "
    "(Government should be less concerned about equal incomes)",
}
SCALE_LABELS = {
    "lr_scale": {0: "0 (left)", **{k: str(k) for k in range(1, 10)}, 10: "10 (right)"},
    "redist": {
        1: "0 (Government should try to make incomes equal)",
        **{k: str(k - 1) for k in range(2, 11)},
        12: "10 (Government should be less concerned about equal incomes)",
    },
}

# persona field -> (deposit column, codes left blank). Labels from the value labels unless
# a rename is given in persona_value().
PERSONA: dict[str, tuple[str, set[int]]] = {
    "age": ("age", set()),
    "gender": ("gender", set()),
    "british_citizen": ("uk_citizen", set()),
    "region": ("region", set()),
    "education_level": ("edlevel", set()),
    "employment_status": ("employment", set()),
    "personal_income_before_tax": ("income_quintile", set()),
    "feeling_about_income": ("subj_insec", set()),
    "left_right_self_placement": ("lr_scale", set()),
    "redistribution_preference": ("redist", set()),
    "voted_2019": ("vote_2019", set()),
    "vote_2019": ("party_voted2019", {12}),
    "general_election_vote_intention": ("party_votenow", set()),
    "ethnicity": ("ethnicitysimplified", set()),
}
# The non-answer labels the print offers; none may be stored except where declared above.
NON_ANSWER = re.compile(r"don.t know|prefer not", re.I)


def norm(s: str) -> str:
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


@cache
def read() -> tuple[pd.DataFrame, Any]:
    return pyreadstat.read_dta(DTA)


def questionnaire() -> str:
    """The print as one string, page footers removed."""
    text = re.sub(r"Page \d+ of 34|Page Break", " ", Q_TXT.read_text())
    return norm(text)


def check_texts() -> None:
    """Every word of the condition and outcome is in the print, in block order; the article
    reprints the same texts; the plan's are older drafts."""
    q = questionnaire()
    assert f"Q74 {FOCUS}" in q
    for group, (_, _, paras, names) in ARMS.items():
        block = f"{names[0]} {WAR} {VISAS}"
        if group == 0:
            assert f"control_war {WAR} {VISAS} t0_read" in q, group
            continue
        page = " ".join(paras)
        assert f"{block} {names[1]} {page} t{group}_read" in q, group
    assert f"immig_dv {QUESTION}" in q
    for code, label in DV_LABELS.items():
        assert f"{label} ({code})" in q, code
    paper = norm(re.sub(r"­\s*", "", PAPER_TXT.read_text()))
    paper = paper.replace("tax- funded", "tax-funded")  # hyphen at a line end, Table text
    assert f"{WAR} {VISAS[:-1]}" in paper  # the article drops the final full stop
    assert f"'{WELFARE}'." in paper.replace("necessary'.", "necessary.'.")
    assert f"'{WORK}'." in paper.replace("residents'.", "residents.'.")
    assert f"Treatment 3: Work and welfare. {WORK} {JOINT_WELFARE}" in paper
    pap = norm(PAP_TXT.read_text())
    assert "nearly 6 million" in pap and "6,7 million" not in pap


def labels(meta: Any, col: str) -> dict[int, str]:
    return {int(k): norm(v) for k, v in meta.variable_value_labels[col].items()}


def check_deposit() -> None:
    df, meta = read()
    assert len(df) == 1203 and df["ResponseId"].is_unique
    assert df["group"].value_counts().to_dict() == ARM_N
    assert df["consent"].eq(1).all() and df["Finished"].eq(1).all()
    # Each group saw only its own block: its own "I have read" item and recall check.
    for g in ARM_N:
        mine = df["group"].eq(g)
        for h in ARM_N:
            for c in (f"t{h}_read", f"attcheck_t{h}"):
                seen = df.loc[mine, c].notna()
                assert seen.all() if g == h else not seen.any(), (g, c)
    # The outcome: answered by all, 0-10, labels as printed.
    assert df["immig_dv"].notna().all()
    assert set(df["immig_dv"].astype(int)) == set(range(11))
    dv = labels(meta, "immig_dv")
    for code, label in DV_LABELS.items():
        assert dv[code] == label, code
    # Region nests within the authors' country.
    assert labels(meta, "region") == REGION_SOURCE
    assert (df["region"].astype(int).map(REGION_COUNTRY) == df["country"].astype(int)).all()
    # Exactly one person revoked consent on Prolific.
    revoked = df["currentcountryofresidence"].eq(REVOKED)
    assert revoked.sum() == 1 and df.loc[revoked, "status"].eq("RETURNED").all()
    assert df.loc[revoked, "group"].tolist() == [3]
    # No non-answer code stored, except the declared ones.
    for _name, (col, blank) in PERSONA.items():
        if col in ("age", "ethnicitysimplified"):
            continue
        labs = labels(meta, col)
        stored = set(df[col].dropna().astype(int))
        assert stored <= set(labs), col
        for code in stored - blank:
            assert not NON_ANSWER.search(labs[code]), (col, code, labs[code])
        for code in blank:
            assert NON_ANSWER.search(labs[code]), (col, code)
    for col, want in SCALE_LABELS.items():
        assert labels(meta, col) == want, col
    # The print's "Other (99)" for education and employment is not stored (no label, no code).
    for col in ("edlevel", "employment"):
        assert 99 not in labels(meta, col) and not df[col].eq(99).any(), col
    assert set(df["ethnicitysimplified"]) == ETHNICITY | {"", REVOKED}
    assert df["age"].between(18, 120).all()


def persona_value(meta: Any, name: str, col: str, blank: set[int], v: Any) -> Any:
    if name == "ethnicity":
        return v if v in ETHNICITY else None
    if pd.isna(v):
        return None
    if name == "age":
        return int(v)
    code = int(v)
    if code in blank:
        return None
    if name == "region":
        return REGION_CANONICAL[code]
    if name == "british_citizen":
        return CITIZEN[code]
    if name in SCALES:
        point = re.match(r"\d+", labels(meta, col)[code])
        assert point, (col, code)
        return f"{point.group()} on a scale from {SCALES[name]}"
    return labels(meta, col)[code]


def prep() -> pd.DataFrame:
    check_texts()
    check_deposit()
    df, meta = read()
    df = df[df["currentcountryofresidence"].ne(REVOKED)]
    out = pd.DataFrame(
        {
            "id": df["ResponseId"],
            "group": df["group"].astype(int),
            "immig_dv": df["immig_dv"].astype(int),
        }
    )
    for name, (col, blank) in PERSONA.items():
        vals = [persona_value(meta, name, col, blank, v) for v in df[col]]
        out[name] = pd.array(vals, dtype="Int64") if name == "age" else vals
    return out.sort_values("id").reset_index(drop=True)


# --- the recipe -------------------------------------------------------------------------------
NOTES = f"""\
{PAPER}

GENERATED by scripts/gen_osf_drvsa.py; every judgement is in its docstring.

Prolific, UK adults, 31 May to 2 June 2022, 1,203 respondents (the article). After background
questions everyone read a focus line and two paragraphs on the war and UK visas for
Ukrainians; a block randomiser (`group`) then added nothing (control, 301), the Universal
Credit text (welfare, 301), the right-to-work text (work, 301) or both (300), on the next
page. Then one question: how many visas the UK should grant in the next 3 months, 0-10.

WORDING. The questionnaire print, word for word (typography to ASCII; "6,7 million" kept as
printed); the article reprints the same texts (asserted). The pre-analysis plan's older
drafts are not used. The "I have read the text above carefully" confirmations are survey
mechanics, dropped. No words of ours. NOT BUILT: the four post-treatment recall checks
(1,203 answers; not outcomes, CONVENTIONS).

EXCLUDED: one respondent whose Prolific record reads RETURNED / CONSENT REVOKED (group 3),
kept by the authors; 1,202 rows.

PERSONA (all asked before the treatment): age, gender, British citizenship, region (the data's
twelve regions, which the print does not show; canonical names), education, employment status,
personal income before tax, feeling about income, left-right self-placement and view on
redistribution (each "<n> on a scale from <the print's endpoints>", the joining words ours), 2019 turnout and party, current vote intention, and Prolific's ethnicity. Left
out: the immigration bad-good scale (the outcome's domain), the NS-SEC occupation items, and
Prolific's other profile columns.

Reproduced from the built rows: the article's Table 1 / A1 model 1 (coefficients, robust
SEs, adjusted R2, N) and its subgroup tables."""


def recipe() -> dict[str, Any]:
    coded = pd.read_csv(RAW / DATA_FILE)  # consume --prep's output, not the deposit
    assert len(coded) == 1202
    arms = []
    for group, (welfare, work, paras, _) in ARMS.items():
        arms.append(
            {
                "raw_values": {"group": group},
                "condition_num": group,
                "factors": {"welfare": welfare, "work": work},
                "text": "\n\n".join(paras),
            }
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": NOTES,
        "condition": {
            "source_vars": ["group"],
            "shared_context": SHARED,
            "factors": ["welfare", "work"],
            "considered_and_rejected": {
                "attcheck": "post-treatment recall checks, one per group: not outcomes",
                "immig_goodbad": "immigration bad-good scale, asked before: the outcome's "
                "domain, so neither persona nor outcome",
            },
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "immig_dv",
                "task_num": 0,
                "question": QUESTION,
                "scale": {
                    "min": 0,
                    "max": 10,
                    "min_label": DV_LABELS[0].split(" (", 1)[1][:-1],
                    "max_label": DV_LABELS[10].split(" (", 1)[1][:-1],
                    "mid_label": DV_LABELS[5].split(" (", 1)[1][:-1],
                },
            }
        ],
        "response_recode": {k: k for k in range(11)},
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
