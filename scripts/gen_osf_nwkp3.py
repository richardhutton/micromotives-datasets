#!/usr/bin/env python3
"""Write recipes/osf_nwkp3_protest_story.yaml: answers to an anti-vaccine protest story (UK).

    uv run python scripts/gen_osf_nwkp3.py           # write the coded data file and the recipe
    uv run python scripts/gen_osf_nwkp3.py --check   # exit 1 if either differs

Wood RM, Juanchich M, Ramirez M & Zhang S, "Promoting COVID-19 vaccine confidence through
public responses to misinformation: the joint influence of message source and message
content", Social Science & Medicine (2023), PMC10030442. Data: OSF node nwkp3
(https://osf.io/nwkp3/), CC0 1.0 Universal (OSF API, node licence 563c1cf8..., read 10 Dec
2026). Pre-registration: OSF wc854 (14 Jan 2022). YouGov panels in the UK and the US, two
waves: wave 1 17-21 January 2022, wave 2 7-16 February 2022 (online appendix, p. 52).

Files, downloaded 10 Dec 2026 to data/raw/osf_nwkp3/ (each md5 equal to OSF's): the
authors' merged replication file `wjrz_replication_27_2.dta` (and its .csv, identical in
content but with the arm labels written out), `wjrz_replication_commands.do` (read, never
run), and the four YouGov codebooks (UK and US, wave 1 and wave 2, .xlsx). The online
appendix (mmc1.pdf, the journal's supplementary file, from Europe PMC) is copied beside them.
Every judgement is here:

* SCOPE: UK RESPONDENTS ONLY (`US` = 0). The US story is set in Washington DC and quotes a
  Congresswoman and the Office of the President; the core dataset is UK and general.

* THE DESIGN. Wave 1 asked the vaccine questions with no stimulus. Wave 2, about two weeks
  later, showed one news story and then asked the same questions again (pre-registration,
  "test-retest between-subjects"). Wave 2's UK codebook records the arm in
  `experiment_group`, 1-9. Groups 3-7 are this study, the .dta's own value labels naming
  them Control, Debunk (Health), Debunk (Political), Discredit (Health), Discredit
  (Political); the do-file keeps exactly these ("keep if experiment_group==3 | ... ==7") and
  its dummies (control, medical_debunk, gov_debunk, medical_condemn, gov_condemn) agree with
  the code person by person (asserted). Groups 1, 2, 8 and 9 are "other between-subjects
  condition[s] that form part of a separate study" (pre-registration, q23): their stories
  (other protest groups, a social media post, judging by the attention checks) are in no
  file, so they cannot be built: 1,027 UK respondents, not built. 650 UK respondents never
  returned for wave 2. Built: the 1,276 UK respondents in groups 3-7, as the appendix's
  Tables A1.8-A1.12 (256, 255, 251, 255, 259; asserted).

* WORDING AUTHORITY, THE STIMULUS. The deposit holds no questionnaire file (.qsf or
  script) for the story. The authority is the authors' own reproduction of it in the
  published online appendix, "Treatment Vignettes", UK Respondents, PDF pages 58-62, read
  here from the PDF's text layer (`pdftotext -layout`, never typed). docs/CONVENTIONS.md
  ("Source authority") ranks the fielded questionnaire above any appendix; none exists for
  this study, so this is the best available and that is stated, not assumed. Pages were
  rendered and read: the text layer's paragraphs, headline and byline match the page
  layout. Typography only: curly quotes straightened, the em dash written "-" (so
  "London- Crowds" and "children-including"); words kept as printed, including two
  differences between arms that look like slips and may or may not have been fielded:
  - in Debunking (Health) the spokesperson's quote ends "They aren't safe" (no full stop)
    where every other arm reads "People need to know the truth."; the same holds in the
    US appendix, so it is the appendix's text for that arm in both countries;
  - Discrediting (Political) has no closing paragraph ("Similar protests have occurred in
    cities around the world, ...", present in the other four UK arms and in the US version
    of the same arm). The page has room for it, so it is absent from the appendix, not cut
    off. Built as printed: an omission, never an invention. If the fielded story carried it,
    this arm's row lacks one sentence the respondent read.
  Each arm's text is the whole story: headline, byline, then its paragraphs, separated by
  blank lines as on the page. Not hoisted into `shared_context`, which the loader joins to
  the arm with a single space and would run the headline into the story.

* THE PHOTOGRAPH. A news photograph of a street march sat under the headline in every arm
  ("(Photo identical to condition 1)" on pages 59-62). It does not vary, so it is not a
  factor; it is not in the deposit and is not built. The rows are the story's words only.
  No text that varies by arm sits inside any picture: the only picture is that one
  photograph (checked on the rendered pages).

* ARMS AND FACTORS. 2 x 2 plus a control: `response` (none, debunking, discrediting) and
  `source` (none, health: a GP and the head of Intensive Care at St. Mary's Hospital;
  political: an MP and a spokesperson for the Cabinet Office). Each treated pair differs in
  one factor, so QC rule 5 has minimal pairs for both.

* OUTCOMES: the wave-2 questions asked after the story whose answers the deposit holds,
  closed questions only, 13 of them. Wording and labels from the WAVE-2 UK codebook
  (variable labels and value labels; asserted equal for the five persona variables across
  the wave-1 and wave-2 codebooks). The replication file renames the variables; each tie:
  - vax_child_w2 = vax_child_1, 1 "Extremely unlikely" .. 6 "Extremely likely". Wave 2's
    wording ("get your child vaccinated") is used, not wave 1's ("get the child").
  - harm_female_w2, harm_child_w2, harm_pregnant_w2 = vax_group_harm2, 3, 4 ("An adult
    female", "A child under the age of 12", "A pregnant woman"), 1-6 as above. The
    deposit has no wave-2 "An adult male" (vax_group_harm1); not built.
  - adverse_infertility_w2, adverse_miscarriage_w2, adverse_child_heart_w2 = vax_adverse1,
    2, 3 ("Infertility in women", "Miscarriages in pregnant women", "Heart damage in
    children"), 1-6; the .dta's own `adverse_labels` (Extremely Unlikely .. Extremely
    Likely) agree.
  - protest_benefitsociety_w2, _raisequestions_w2, _rinfluencepeople_w2, _threat_w2,
    _credible_w2 = antivax_protest1, 2, 3, 5, 6, 1 "Strongly disagree" .. 5 "Strongly
    agree". The wave-2 codebook has exactly these five items (no antivax_protest4, which
    wave 1 asked), matching the deposit's five.
  - booster_annual_w2 = booster_annual, 1 "I would definitely not get it" .. 5 "I would
    definitely get it".
  The names, the item sets and the scales tie each column; the composites built from them
  reproduce the paper's Table A1.22 and A1.13 coefficients exactly (below), which a
  mis-tied item would not. Grid items read: the grid's stem, a space, the item. YouGov's
  markup (**bold**, _underline_) is formatting and is dropped. Every outcome is answered by
  all 1,276 (no missing or non-answer codes occur; asserted). task_num follows the wave-2
  questionnaire order.

  NOT BUILT: wave-1 answers (pre-treatment; the story had not been shown); vax_status_w2
  (vaccinations already received, so the story cannot be its cause, and it is a record of
  the person rather than a response); the attention checks after the story (group name,
  issue: CONVENTIONS, "Attention and recall checks are not outcomes"); and the wave-2
  questions the deposit does not hold (check_aggress1, vax_protection, vax_belief,
  protest_support1, vax_first/second/booster, booster_likely, policies, liberalism). The
  attention checks and check_aggress1 sat between the story and the outcomes; the row does
  not narrate them (they ask about the story, they add nothing to it).

* PERSONA: YouGov's UK profile variables, labels read from the codebook (never typed),
  only through existing crosswalk schemes (each label asserted present): age (years; none
  outside 18-88 among the built), gender (profile_gender: Male, Female), education
  (profile_education_level, scheme uk_yougov_18; 19 "Don't know" and 20 "Prefer not to
  say" blanked), ethnicity (ethnicity_new, scheme uk_ons_detailed_2021; 19 "Prefer not to
  say" blanked), personal income (profile_gross_personal, scheme uk_yougov_14_top_merged;
  15 "Don't know", 16 "Prefer not to answer" blanked). Non-answers are blanked in the coded
  file, before it is written.
  Left out: household income (profile_gross_household): the codebook runs 1-14 bands plus
  15 "£150,000 and over" and 16-17 non-answers, and the deposit holds only 1-14 (the
  appendix: max 14), so the authors recoded 15-17 in a step the deposit does not show; band
  14 might or might not include £150,000 and over, and either label could be false. Party
  preference (political_party) and 2019 vote are wave-1 questions with no crosswalk; the
  wave-2 ideology item (ideology_UK, `liberalism`) was asked AFTER the story, so it is not
  persona; parent status is a wave-1 question. None is in a persona field here.
  Domain: no persona field names a vaccine attitude or a party, and the story names no
  persona category, so no row's answer follows from its persona by substitution.

* INDEPENDENT REFERENCE. The appendix's Table A1.22 (complete UK sample, N = 1,276) and
  Table A1.13 (N = 1,203: wave-2 time over 3 minutes and the issue check passed, both read
  from the deposit) regress the wave-2 composites "Severe Side Effects" (mean of the three
  adverse items) and "Harm Vulnerable" (mean of female, child, pregnant) on their wave-1
  values and the four treatment dummies. Rebuilt from the BUILT rows (arm from the row's
  factors, wave-2 answers from the row's responses; wave-1 values, elapsed_w2 and
  check2_issue joined from the deposit by participant), all 24 printed coefficients and
  standard errors are reproduced to the printed three decimals (tests/test_gen_osf_nwkp3.py).
  Regression coefficients cannot see the condition's words (ledger: EFXNLX); they check the
  arm assignment, the outcome ties and the responses.

Jev (scripts/recipe_prep.py) was not run: it is a paid call, and the assignment column is
named by the .dta's own value labels and the authors' do-file, the outcomes by the codebook.
"""

from __future__ import annotations

import argparse
import io
import json
import re
import subprocess
import sys
from functools import cache
from pathlib import Path
from typing import Any

import openpyxl
import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_nwkp3"
EXPERIMENT = "protest_story"
RAW = REPO / "data" / "raw" / STUDY_ID
DTA = RAW / "wjrz_replication_27_2.dta"
APPENDIX = RAW / "mmc1.pdf"
CODEBOOK_W1 = RAW / "UniOfEssex_Jan2022_Wave1_UK_codebook.xlsx"
CODEBOOK_W2 = RAW / "UniOfEssex_Feb22_Wave2_UK Codebook.xlsx"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
DERIVED = RAW / DATA_FILE
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

UK_PAGES = (58, 62)  # appendix PDF pages holding the five UK vignettes
HEADLINE = "Protesters March in London"
BYLINE = "By Gemma Wallace"
PHOTO_NOTE = "(Photo identical to condition 1)"

# experiment_group code -> (appendix condition heading, condition_num, response, source)
ARMS: dict[int, tuple[str, int, str, str]] = {
    3: ("Condition 1: Control (misinformation only)", 0, "none", "none"),
    4: ("Condition 2: Debunking (Health)", 1, "debunking", "health"),
    5: ("Condition 3: Debunking (Political)", 2, "debunking", "political"),
    6: ("Condition 4: Discrediting (Health)", 3, "discrediting", "health"),
    7: ("Condition 5: Discrediting (Political)", 4, "discrediting", "political"),
}
DTA_GROUP_LABELS = {
    3: "Control",
    4: "Debunk (Health)",
    5: "Debunk (Political)",
    6: "Discredit (Health)",
    7: "Discredit (Political)",
}
DUMMY = {3: "control", 4: "medical_debunk", 5: "gov_debunk", 6: "medical_condemn", 7: "gov_condemn"}
# Tables A1.8-A1.12, N per arm (UK).
PUBLISHED_N = {3: 256, 4: 255, 5: 251, 6: 255, 7: 259}

# (replication column, wave-2 codebook variable, grid stem variable or None), in wave-2 order.
OUTCOMES: list[tuple[str, str, str | None]] = [
    ("vax_child_w2", "vax_child_1", None),
    ("harm_female_w2", "vax_group_harm2", "vax_group_harm"),
    ("harm_child_w2", "vax_group_harm3", "vax_group_harm"),
    ("harm_pregnant_w2", "vax_group_harm4", "vax_group_harm"),
    ("adverse_infertility_w2", "vax_adverse1", "vax_adverse"),
    ("adverse_miscarriage_w2", "vax_adverse2", "vax_adverse"),
    ("adverse_child_heart_w2", "vax_adverse3", "vax_adverse"),
    ("protest_benefitsociety_w2", "antivax_protest1", "antivax_protest"),
    ("protest_raisequestions_w2", "antivax_protest2", "antivax_protest"),
    ("protest_rinfluencepeople_w2", "antivax_protest3", "antivax_protest"),
    ("protest_threat_w2", "antivax_protest5", "antivax_protest"),
    ("protest_credible_w2", "antivax_protest6", "antivax_protest"),
    ("booster_annual_w2", "booster_annual", None),
]

# (persona field, source variable, non-answer codes blanked)
PERSONA: list[tuple[str, str, set[int]]] = [
    ("gender", "profile_gender", set()),
    ("education", "profile_education_level", {19, 20}),
    ("ethnicity", "ethnicity_new", {19}),
    ("income_personal", "profile_gross_personal", {15, 16}),
]
VAR_OF = {field: var for field, var, _ in PERSONA}
SCHEMES = {
    "education": "uk_yougov_18",
    "ethnicity": "uk_ons_detailed_2021",
    "income_personal": "uk_yougov_14_top_merged",
}

_TYPO = {"…": "...", "’": "'", "‘": "'", "“": '"', "”": '"', "—": "-", "–": "-", "\xa0": " "}


def typography(s: str) -> str:
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


def strip_markup(s: str) -> str:
    """YouGov's **bold** and _underline_ markers are formatting, not words."""
    s = s.replace("**", "")
    s = re.sub(r"(?<![A-Za-z0-9])_([^_]+)_(?![A-Za-z0-9])", r"\1", s)
    assert "_" not in s and "*" not in s, s
    return typography(s)


# ---------------------------------------------------------------------------
# The stimulus: the appendix's UK vignettes
# ---------------------------------------------------------------------------


@cache
def vignettes() -> dict[str, list[str]]:
    """Appendix condition heading -> the story's paragraphs (headline and byline first)."""
    first, last = UK_PAGES
    raw = subprocess.run(
        ["pdftotext", "-layout", "-f", str(first), "-l", str(last), str(APPENDIX), "-"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    pages = [p for p in raw.split("\f") if p.strip()]
    assert len(pages) == last - first + 1, len(pages)
    out: dict[str, list[str]] = {}
    for n, page in enumerate(pages, start=first):
        paras: list[str] = []
        cur: list[str] = []
        for line in [*page.split("\n"), ""]:
            if line.strip():
                cur.append(line.strip())
            elif cur:
                paras.append(" ".join(cur))
                cur = []
        assert paras[-1] == str(n), (n, paras[-1])  # page number
        paras = paras[:-1]
        if n == first:
            assert paras[0] == "UK Respondents"
            paras = paras[1:]
        heading = paras.pop(0)
        assert heading in {a[0] for a in ARMS.values()}, heading
        # pdftotext gives the heading, headline and note/byline as one block on some pages.
        body = [typography(p) for p in paras]
        flat: list[str] = []
        for p in body:
            for part in (HEADLINE, PHOTO_NOTE, BYLINE):
                if p.startswith(part + " "):
                    flat.append(part)
                    p = p[len(part) + 1 :]
            flat.append(p)
        assert flat[0] == HEADLINE, (n, flat[0])
        if n == first:
            assert flat[1] == BYLINE  # the photograph itself, no note
            flat = [flat[0], *flat[1:]]
        else:
            assert flat[1] == PHOTO_NOTE and flat[2] == BYLINE, (n, flat[:3])
            flat = [flat[0], *flat[2:]]
        out[heading] = flat
    assert list(out) == [a[0] for a in ARMS.values()]
    return out


def check_structure() -> None:
    """The five stories share their opening and differ only where the design says."""
    v = vignettes()
    ctrl, dh, dp, ch, cp = (v[ARMS[g][0]] for g in sorted(ARMS))
    head, by, p1, p2, p3, close = ctrl
    assert (head, by) == (HEADLINE, BYLINE) and p1.startswith("London- Crowds")
    assert close.startswith("Similar protests have occurred")
    for arm in (dh, dp, ch, cp):
        assert arm[:3] == [head, by, p1] and arm[4] == p3
    # The spokesperson's quote: "They aren't safe" in Debunking (Health) only.
    assert p2.endswith('People need to know the truth."')
    assert dh[3] == p2.replace('People need to know the truth."', "They aren't safe\"")
    assert dp[3] == p2 and ch[3] == p2 and cp[3] == p2
    # Two response paragraphs per treated arm; the closing paragraph is absent in cp only.
    assert len(dh) == len(dp) == len(ch) == 8 and dh[7] == dp[7] == ch[7] == close
    assert len(cp) == 7 and close not in cp
    assert dh[5].startswith("Asked for her response, GP Theresa Robinson")
    assert dp[5].startswith("Asked for her response, MP Theresa Robinson")
    assert ch[5].startswith("GP Theresa Robinson denounced")
    assert cp[5].startswith("MP Theresa Robinson denounced")
    assert "head of Intensive Care at St. Mary's Hospital" in dh[6]
    assert "head of Intensive Care at St. Mary's Hospital" in ch[6]
    assert "spokesperson for the Cabinet Office" in dp[6] and "Cabinet Office" in cp[6]


def arm_text(group: int) -> str:
    return "\n\n".join(vignettes()[ARMS[group][0]])


# ---------------------------------------------------------------------------
# The codebooks
# ---------------------------------------------------------------------------


@cache
def codebook(path: Path) -> tuple[dict[str, str], dict[str, dict[int, str]]]:
    """(variable -> label, variable -> {code: label}) from a YouGov SPSS codebook."""
    wb = openpyxl.load_workbook(path, read_only=True)
    info: dict[str, str] = {}
    for r in wb["Variable Information"].iter_rows(min_row=3, values_only=True):
        if r[0] and r[1] is not None and str(r[1]).isdigit():
            info[str(r[0])] = str(r[2])
    values: dict[str, dict[int, str]] = {}
    var = None
    for r in wb["Variable Values"].iter_rows(min_row=3, values_only=True):
        if r[1] is None:
            continue
        if r[0]:
            var = str(r[0])
        code = str(r[1])
        if code.endswith("a"):  # SPSS user-missing (Skipped, Not Asked)
            continue
        assert var is not None
        values.setdefault(var, {})[int(float(code))] = str(r[2])
    return info, values


def question(var: str, stem: str | None) -> str:
    info, _ = codebook(CODEBOOK_W2)
    text = strip_markup(info[var])
    return text if stem is None else f"{strip_markup(info[stem])} {text}"


def scale(var: str) -> dict[str, Any]:
    _, values = codebook(CODEBOOK_W2)
    labels = values[var]
    hi = max(labels)
    assert sorted(labels) == list(range(1, hi + 1)), (var, labels)
    out: dict[str, Any] = {
        "min": 1,
        "max": hi,
        "min_label": strip_markup(labels[1]),
        "max_label": strip_markup(labels[hi]),
    }
    if hi % 2 == 1:
        out["mid_label"] = strip_markup(labels[(hi + 1) // 2])
    return out


def persona_labels(var: str) -> dict[int, str]:
    _, w1 = codebook(CODEBOOK_W1)
    _, w2 = codebook(CODEBOOK_W2)
    assert w1[var] == w2[var], var
    return w1[var]


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    with pd.io.stata.StataReader(DTA) as r:
        d = r.read(convert_categoricals=False)
        labels = r.value_labels()["experiment_group_3"]
    assert {int(k): v for k, v in labels.items()} == DTA_GROUP_LABELS
    return d


@cache
def sample() -> pd.DataFrame:
    """UK respondents in this study's five arms."""
    d = deposit()
    uk = d[d["US"] == 0]
    assert len(uk) == 2953 and uk["ID_unique"].is_unique
    assert uk["experiment_group"].isna().sum() == 650  # never returned for wave 2
    assert set(uk["experiment_group"].dropna().astype(int)) == set(range(1, 10))
    s = uk[uk["experiment_group"].isin(list(ARMS))].copy()
    s["experiment_group"] = s["experiment_group"].astype(int)
    assert s["experiment_group"].value_counts().to_dict() == PUBLISHED_N
    for g, col in DUMMY.items():
        assert ((s[col] == 1) == (s["experiment_group"] == g)).all(), col
    return s


def derive() -> pd.DataFrame:
    s = sample()
    out = pd.DataFrame(
        {
            "participant_id": s["ID_unique"].astype(int).to_numpy(),
            "experiment_group": s["experiment_group"].to_numpy(),
        }
    )
    for col, var, _ in OUTCOMES:
        v = s[col]
        hi = scale(var)["max"]
        assert v.notna().all() and v.between(1, hi).all() and (v == v.round()).all(), col
        out[col] = v.astype(int).to_numpy()
    assert s["age"].between(18, 88).all()
    out["age"] = s["age"].astype(int).to_numpy()
    for _, var, blank in PERSONA:
        labels = persona_labels(var)
        codes = s[var]
        assert codes.notna().all() and set(codes.astype(int)) <= set(labels), var
        out[var] = [None if int(c) in blank else labels[int(c)] for c in codes]
    return out


def check_persona_labels(wide: pd.DataFrame) -> None:
    """Every label used is a key of an existing crosswalk scheme."""
    for field, scheme in SCHEMES.items():
        path = REPO / "data" / "catalog" / f"persona_crosswalk_{field.split('_')[0]}.json"
        cw = json.loads(path.read_text())
        mapped = cw["schemes"][scheme]
        used = set(wide[VAR_OF[field]].dropna())
        assert used <= set(mapped), (field, used - set(mapped))
    assert set(wide["profile_gender"]) == {"Male", "Female"}


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

LICENCE = (
    "CC0 1.0 Universal, the licence of OSF node nwkp3 (https://osf.io/nwkp3/, read via the "
    "OSF API on 10 Dec 2026). The online appendix is the journal's supplementary file for "
    "PMC10030442 (Social Science & Medicine, 2023)."
)
TITLE = (
    "Protesters March in London: a news story about an anti-vaccine protest, alone or with "
    "doctors or politicians debunking its claims or condemning the protesters, then beliefs "
    "about COVID-19 vaccine harms and anti-vaccine groups (YouGov, UK, February 2022)"
)

NOTES = """\
Wood RM, Juanchich M, Ramirez M & Zhang S, "Promoting COVID-19 vaccine confidence through
public responses to misinformation: the joint influence of message source and message
content", Social Science & Medicine (2023); PMC10030442. Data: OSF nwkp3 (CC0).
Pre-registration: OSF wc854.

GENERATED by scripts/gen_osf_nwkp3.py; every judgement is in its docstring. YouGov UK
panel, two waves (17-21 Jan and 7-16 Feb 2022). Wave 2 showed one of five versions of a
news story about an anti-vaccine protest in London, then asked vaccine questions. Built: the
1,276 UK respondents in this study's five arms (experiment_group 3-7; groups 1, 2, 8 and 9
are a separate study whose stimuli are in no file). US respondents are not built.

WORDING: no questionnaire file is in the deposit. The stories are the authors' own
reproduction in the published online appendix ("Treatment Vignettes", UK Respondents,
pp. 58-62), word-for-word; the outcomes are the wave-2 UK codebook's question and value
labels. Two arm differences are as printed: Debunking (Health)'s spokesperson quote ends
"They aren't safe" instead of "People need to know the truth.", and Discrediting
(Political) lacks the closing "Similar protests ..." paragraph. A news photograph of the
march, identical in every arm, sat under the headline; it is not in the deposit and is not
built.

OUTCOMES: 13 wave-2 questions asked after the story (child vaccination, serious harm to
three groups, three side effects, five statements about anti-vaccine activist groups, an
annual booster). Not built: wave-1 answers (before the story), vaccination status, the
attention checks, and wave-2 questions the deposit does not hold.

PERSONA: age, gender, education, ethnicity and personal income from YouGov's profile, with
non-answers blanked. Household income left out: the deposit's band 14 may or may not
include "£150,000 and over", which the authors recoded in a step the deposit does not show.

REFERENCE: the appendix's Tables A1.22 and A1.13 (UK models of the wave-2 "Severe Side
Effects" and "Harm Vulnerable" composites) are reproduced from the built rows to every
printed decimal; see tests/test_gen_osf_nwkp3.py."""


def arms() -> list[dict[str, Any]]:
    return [
        {
            "raw_values": {"experiment_group": g},
            "condition_num": num,
            "factors": {"response": response, "source": source},
            "text": arm_text(g),
        }
        for g, (_, num, response, source) in ARMS.items()
    ]


def outcomes() -> list[dict[str, Any]]:
    return [
        {"var": col, "task_num": i, "question": question(var, stem), "scale": scale(var)}
        for i, (col, var, stem) in enumerate(OUTCOMES)
    ]


def recipe() -> dict[str, Any]:
    check_structure()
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
            "source_vars": ["experiment_group"],
            "factors": ["response", "source"],
            "arms": arms(),
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in range(1, 7)},
        "missing_codes": [],
        "persona_map": {
            "age": "age",
            **{field: var for field, var, _ in PERSONA},
        },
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
    check_persona_labels(wide)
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
