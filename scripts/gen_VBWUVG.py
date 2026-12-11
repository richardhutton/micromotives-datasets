#!/usr/bin/env python3
"""Write recipes/VBWUVG_persecution.yaml: does it matter which faith China persecutes?

    uv run python scripts/gen_VBWUVG.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_VBWUVG.py           # write the recipe
    uv run python scripts/gen_VBWUVG.py --check   # exit 1 if the recipe differs

Findor A, Hlatky R, Hruska M & Kironska K, "Anti-Muslim Bias in Foreign Policy Attitudes:
Experimental Evidence from Thirteen European Countries", British Journal of Political Science
55 (2025) e41, doi:10.1017/S0007123425000134 (open access, CC BY 4.0). Harvard Dataverse
doi:10.7910/DVN/VBWUVG (CC0 1.0, version 1, released 17 Mar 2025; read from the Dataverse API
on 11 Dec 2026). National online panels in thirteen countries coordinated by NMS Market
Research (Prague), fielded September-October 2020 (the paper); 19,673 respondents, 1,500 of
them in the United Kingdom. THIS RECIPE BUILDS THE UK SAMPLE ONLY.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/VBWUVG/), all from the deposit: Muslim_Bias_Data_original.csv (datafile
10845638 with ?format=original, the authors' CSV upload, which their script reads as
"Muslim_Bias_Data.csv"), Muslim_Bias_Data.tab (Dataverse's ingest of it, kept and asserted
equal), Muslim_Bias_Vignettes_Translations.xlsx (the instrument, one sheet per country),
Muslim_Bias_Replication_Script.R, Muslim_Bias_Supplementary_Material.pdf (and supplement.txt,
its pdftotext -layout text), Muslim_Bias_Preregistration.pdf (prereg.txt), README.txt. Also
paper_S0007123425000134.txt, the article's text read from its open-access page.

WORDING AUTHORITY. The xlsx sheet "United Kingdom" is the UK FIELDED questionnaire, not a
translation master: every one of its twelve sheets is the same survey-programme extract (the
same "Formbeans ID: 59" .. "64" on the same six items, and the programmer's Czech block note
"Blok 6 - 4 rozdeleni", "block 6, four allocations"), each in its country's language and
each with its own question numbers (the UK's run 61-66, Czechia's 60-65, Serbia's 62-67).
The UK sheet names "United Kingdom's government" where the supplement's English summary has
the placeholder "COUNTRY'S government", and its words differ from that summary ("about THE
religious persecution", "Chinese government should" and "United Nations should" without
"The"), so it is not a copy of the summary. It is followed word for word. The article prints
the vignette as a merged template with slightly different words ("recognized by the party
AS 'endangering state security'", where the UK sheet has "FOR"; a comma after "On the
direction of the government"); the fielded UK sheet is followed and the differences are
asserted below.

THE CONDITION. Item 61, "And now, we are interested in your views on religious persecution
in China. Please read the following report carefully.", then one of four items 62-65, each
titled "Report on religious persecution in China" over one paragraph. The four paragraphs
differ in more than the group's name: shrines (Buddhists, Taoists), churches (Christians) or
mosques (Muslims); "the Buddhist sacred texts", "the Taoist sacred texts", "bibles" or
"qurans" (lower case, as fielded); the adjective of the jailed leaders. Each arm carries
the whole screen (introduction, title, paragraph, separated by blank lines) rather than
hoisting the shared introduction into shared_context, because shared_context is joined to
the arm with a single space and would run the title into the paragraph. Curly quotes are
straightened (CONVENTIONS, "Characters"); no word is changed. The question numbers, the
Formbeans IDs and the block note are programming, not screen text, and are left out.

ASSIGNMENT. `sb_religion` (Buddhists, Taoists, Christians, Muslims), coded here 1-4 in the
questionnaire's order, which is also the attention check's (item 66: "Buddhists - 1",
"Taoists - 2", "Christians - 3", "Muslims - 4"). Proved three ways (asserted): the UK arm Ns
equal the supplement's balance table (Buddhists 392, Christians 383, Muslims 382, Taoists
343), as do its female counts per arm; the authors' attention-pass rule (sb_religion ==
attention_check) leaves 901 UK respondents, Table A8's UK N; and in every arm the group most
often recalled is the arm's own.

UK SUBSET. `Country == "UK"`: 1,500 rows, Table A5's UK N, and the UK column of every
reproduced table below. respondent_ID is unique within the UK (not across countries).

UK-APPROPRIATENESS (memory: check every source's content is appropriate for the UK). The
condition is a factual-style report on religious persecution in China and the outcomes ask
about worry, the Chinese government, the UK government, the UN and a petition. The UK
instrument names "United Kingdom's government"; China's treatment of religious minorities
(the Uyghurs above all) is a live UK foreign-policy question (House of Commons motion of
April 2021; sanctions in March 2021). Nothing in it needs local knowledge a UK respondent
lacks. Appropriate. The report is dated "In 2019", fielded autumn 2020: kept as shown.

OUTCOMES (items 62-65's grid, identical under all four reports; asserted). Stem "To what
extent do you agree or disagree with the following statements?" over five statements, each
1 "Strongly disagree" .. 7 "Strongly agree" (all seven labels printed; 4 "Neither agree nor
disagree"). The deposit's columns are named in the authors' script, which fits the
statements in order: persecution_stop is "worried" (model_re_worried), ch_govt_stop "stop",
govt_pressure "country", un_pressure "UN", petition "behavior"; the supplement's Table A13
prints them in that order as Concern, Stop, Country, UN, Pet, and its FE coefficients are
reproduced from the deposit (tests). Each row's question is the stem, its own statement and
the ADDED sentence "Report only your answer for this statement." (ours, as in 2fuqc, k9bwj
and pq5wm; recorded in notes). The grid's "Select one answer per line." is a layout
instruction for the five-line grid the row does not show, and is left out. No outcome has a
missing value in the UK.

NOT BUILT, with reasons. attention_check (item 66): a recall check (CONVENTIONS). sb_attitudes:
a separate randomisation of the Muslim thermometer's wording ("Muslims" or "Muslim Men and
Women"), asked before the report; it is not this experiment's assignment, and its outcome
is not in the UK instrument the deposit prints. The pre-treatment attitudes (the China,
Muslim and religion thermometers, national and European identity, China's importance and
foreign-policy alignment, human rights in China): attitudes in or beside the outcome's own
domain, so neither persona nor outcomes. filling_time_seconds: paradata.

PERSONA (the supplement's "Pre-Treatment Measures"; no item names the treatment).
- age <- Age (18-70, as stored);
- gender <- Gender (Male, Female; "Other / I do not want to answer", 7 people, is a merged
  other-or-refusal answer and is left blank);
- religion <- religious_affiliation, the deposit's label, mapped by the new scheme
  eu_nms_religion in data/catalog/persona_crosswalk_religion.json. 133 blank (no answer)
  and 6 who ticked two or more faiths ("Muslim,Buddhist" and the like) are left blank: one
  religion cannot be written for them without choosing. The respondent's religion is a
  legitimate predictor here; the report names the four groups but says nothing about what
  any of them thinks (CONVENTIONS, "The condition must not name the respondent's own persona
  category", 10 Oct ruling), so it stays;
- religious_attendance (extra) <- religious_attendance, as stored (all 1,500 answered);
- NOT education. The deposit stores Primary, Secondary and Tertiary; the questionnaire the
  supplement prints offered "Elementary; High School; University"; the UK sheet holds only
  the experiment's block, so the UK answers are unseen. The shares (21% Primary, 43%
  Secondary, 36% Tertiary) fit a harmonised ISCED 0-2 / 3-4 / 5-8 recode, not literal
  primary school, and neither edge fits the canonical ladder: GCSE-level holders, whom
  uk_yougov_18 maps to High school, may sit in "Primary", and "Tertiary" spans sub-degree
  and degree. Any mapping would assert a boundary the source does not draw, so education is
  left out (cannot determine from source).

REFERENCE (tests/test_gen_VBWUVG.py). From the BUILT rows: Table A5's UK column (intercept,
three treatment coefficients, their standard errors, N), Table A6's four UK predicted means
and intervals, and Table A8's UK column (attention failures excluded, via the deposit's
attention_check); the balance table's UK arm Ns. From the deposit (pooled, all countries,
because they are only printed pooled): Table A13's fixed-effects coefficients, which tie each
column to its statement, and Table A3's FE model.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, which this build's brief did
not allow. Its four questions are answered from the files: the assignment is `sb_religion`
(the paper, the script, and the proofs above); the persona is listed above; the non-answers
are the blank and multi-select religions and the merged gender code; and there are no
questionnaire directives gating stimulus text.
"""

from __future__ import annotations

import argparse
import re
from functools import cache
from pathlib import Path
from typing import Any

import openpyxl
import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "VBWUVG"
RAW = REPO / "data" / "raw" / STUDY_ID
CSV = RAW / "Muslim_Bias_Data_original.csv"  # datafile 10845638, ?format=original
TAB = RAW / "Muslim_Bias_Data.tab"  # datafile 10845638, Dataverse's ingest
XLSX = RAW / "Muslim_Bias_Vignettes_Translations.xlsx"  # datafile 10845563
SCRIPT = RAW / "Muslim_Bias_Replication_Script.R"  # datafile 10845562
SUPPLEMENT_TXT = RAW / "supplement.txt"  # pdftotext -layout of datafile 10846304
PAPER_TXT = RAW / "paper_S0007123425000134.txt"  # the article's open-access page, as text
DATA_FILE = f"{STUDY_ID}.csv"
EXPERIMENT = "persecution"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
SHEET = "United Kingdom"
COUNTRY = "UK"
UK_N = 1500

LICENCE = (
    "CC0 1.0, stated on the Harvard Dataverse deposit doi:10.7910/DVN/VBWUVG (Dataverse API, "
    "latestVersion.license, version 1). The article is open access under CC BY 4.0 "
    "(Cambridge University Press; Crossref licence record). Read 11 Dec 2026."
)
PAPER = (
    'Findor A, Hlatky R, Hruska M & Kironska K, "Anti-Muslim Bias in Foreign Policy '
    'Attitudes: Experimental Evidence from Thirteen European Countries", British Journal of '
    "Political Science 55 (2025) e41, doi:10.1017/S0007123425000134. Harvard Dataverse "
    "doi:10.7910/DVN/VBWUVG."
)
TITLE = (
    "Religious persecution in China: does it matter whether the victims are Buddhists, "
    "Taoists, Christians or Muslims? Worry, calls on China, the UK government and the UN to "
    "act, and willingness to sign a petition (UK adults, September-October 2020)"
)

# Arm code (the questionnaire's order and the attention check's codes) -> sb_religion.
GROUPS: dict[int, str] = {1: "Buddhists", 2: "Taoists", 3: "Christians", 4: "Muslims"}
INTRO = (
    "And now, we are interested in your views on religious persecution in China. Please read "
    "the following report carefully."
)
REPORT_TITLE = "Report on religious persecution in China"
STEM = "To what extent do you agree or disagree with the following statements?"
GRID_INSTRUCTION = "Select one answer per line."
ADDED = "Report only your answer for this statement."
SCALE_LABELS = [
    "Strongly disagree",
    "Disagree",
    "Somewhat disagree",
    "Neither agree nor disagree",
    "Somewhat agree",
    "Agree",
    "Strongly agree",
]
# Deposit column, in the grid's order (the authors' script names them; see the docstring).
OUTCOME_VARS = ["persecution_stop", "ch_govt_stop", "govt_pressure", "un_pressure", "petition"]
SCRIPT_MODELS = {
    "persecution_stop": "model_re_worried",
    "ch_govt_stop": "model_re_stop",
    "govt_pressure": "model_re_country",
    "un_pressure": "model_re_UN",
    "petition": "model_re_behavior",
}
ATTENTION_CODES = {
    "Buddhists - 1": 1,
    "Taoists - 2": 2,
    "Christians - 3": 3,
    "Muslims - 4": 4,
    "I do not know - 5": 5,
}
# The supplement's balance table, UK arm Ns and female counts.
BALANCE_N = {"Buddhists": 392, "Christians": 383, "Muslims": 382, "Taoists": 343}
BALANCE_FEMALE = {"Buddhists": 211, "Christians": 211, "Muslims": 196, "Taoists": 170}
ATTENTION_PASS_N = 901  # Table A8, UK

GENDER_BLANK = "Other / I do not want to answer"
RELIGIONS = {
    "I consider myself an atheist",
    "I consider myself a believer, but I do not belong to any church or religious group",
    "Protestant or Evangelical",
    "Roman catholic",
    "Muslim",
    "Orthodox",
    "Hindu",
    "Jew",
    "Buddhist",
}
MULTI_RELIGION_N = 6  # ticked two or more; left blank
ATTENDANCE = {
    "Daily",
    "Once a week",
    "Once a month",
    "A few times a year",
    "Less than once a year",
    "Never",
}

_TYPO = {"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " "}


def norm(raw: str) -> str:
    """Typography and spacing only."""
    s = raw
    for a, b in _TYPO.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The fielded UK instrument
# ---------------------------------------------------------------------------


@cache
def sheet_rows(name: str = SHEET) -> tuple[tuple[Any, ...], ...]:
    wb = openpyxl.load_workbook(XLSX, read_only=True)
    rows = tuple(r for r in wb[name].iter_rows(values_only=True) if any(c is not None for c in r))
    return rows


def _text(cell: Any) -> str:
    return norm(str(cell)) if cell is not None else ""


@cache
def instrument() -> dict[str, Any]:
    """The UK sheet, parsed and checked: intro, four reports, the grid, the attention check."""
    rows = sheet_rows()
    first = [_text(r[0]) for r in rows]
    second = [_text(r[1]) for r in rows]
    assert first[0] == f"61. {INTRO}" and second[0] == "Formbeans ID: 59"
    assert "Blok 6 - 4 rozdělení:" in first
    reports: dict[int, str] = {}
    grids: list[list[str]] = []
    scales: list[list[str]] = []
    for code, qnum in zip(GROUPS, (62, 63, 64, 65), strict=True):
        i = first.index(f"{qnum}. {REPORT_TITLE}")
        assert second[i] == f"Formbeans ID: {qnum - 2}"
        reports[code] = first[i + 1]
        assert first[i + 2] == STEM and first[i + 3] == GRID_INSTRUCTION
        head = rows[i + 4]
        assert _text(head[0]) == "1." and head[1] is None
        scales.append([_text(c) for c in head[2:9]])
        statements = []
        for k in range(5):
            r = rows[i + 5 + k]
            assert _text(r[0]) == f"{k + 2}."
            assert list(r[2:9]) == [float(v) for v in range(1, 8)]
            statements.append(_text(r[1]))
        assert _text(rows[i + 10][0]) == "7." and rows[i + 10][1] is None
        grids.append(statements)
    assert all(g == grids[0] for g in grids) and all(s == SCALE_LABELS for s in scales)
    j = first.index(
        "66. You have just read a text about religious persecution in China? Which religious "
        "group was the text about?"
    )
    attention = {second[j + 2 + k]: k + 1 for k in range(5)}
    assert attention == ATTENTION_CODES
    return {"reports": reports, "statements": grids[0]}


def check_reports() -> None:
    """Each report names its own group and objects, and only those."""
    reports = instrument()["reports"]
    words = {
        1: ("Buddhists", "Buddhist", "shrines", "the Buddhist sacred texts"),
        2: ("Taoists", "Taoist", "shrines", "the Taoist sacred texts"),
        3: ("Christians", "Christian", "churches", "bibles"),
        4: ("Muslims", "Muslim", "mosques", "qurans"),
    }
    template = (
        "In 2019, Beijing continued to tighten its grip on {0} as China pushed ahead with the "
        '"sinicization of religion", which Premier Li Keqiang reiterated at the National '
        "People's Congress. On the direction of the government many {2} were damaged or "
        "destroyed, believers were prevented from gathering in {2}, {3} and other religious "
        "materials were confiscated. The authorities jailed {1} religious leaders who were "
        'recognized by the party for "endangering state security".'
    )
    for code, w in words.items():
        assert reports[code] == template.format(*w), code
    # The article's merged template words two things differently; the UK sheet is followed.
    paper = norm(PAPER_TXT.read_text())
    assert "recognized by the party as 'endangering state security'" in paper
    assert "On the direction of the government, many mosques/shrines/churches" in paper


def check_statements() -> None:
    """The UK sheet's statements, against the supplement's English summary."""
    statements = instrument()["statements"]
    assert statements == [
        "I am worried about the religious persecution in China.",
        "Chinese government should immediately stop religious persecution.",
        "United Kingdom's government should put pressure on the Chinese government to stop "
        "religious persecution.",
        "United Nations should put pressure on the Chinese government to stop religious "
        "persecution.",
        "I would sign a petition demanding the Chinese government immediately stops religious "
        "persecution.",
    ]
    sup = norm(SUPPLEMENT_TXT.read_text())
    assert "- I am worried about religious persecution in China." in sup
    assert "COUNTRY'S government should put pressure" in sup
    # The authors' script names each column in this order.
    script = SCRIPT.read_text()
    for var, model in SCRIPT_MODELS.items():
        assert re.search(rf"{model} <- lmer\({var} ~", script), var


def condition_text(code: int) -> str:
    return f"{INTRO}\n\n{REPORT_TITLE}\n\n{instrument()['reports'][code]}"


# ---------------------------------------------------------------------------
# The deposit
# ---------------------------------------------------------------------------


@cache
def deposit() -> pd.DataFrame:
    return pd.read_csv(CSV, encoding="utf-8-sig")


@cache
def uk() -> pd.DataFrame:
    df = deposit()
    return df[df["Country"] == COUNTRY].reset_index(drop=True)


def check_deposit() -> None:
    df = deposit()
    assert df.shape == (19673, 30)
    assert df["Country"].nunique() == 13
    u = uk()
    assert len(u) == UK_N and u["respondent_ID"].is_unique
    assert u["sb_religion"].value_counts().to_dict() == BALANCE_N
    female = u[u["Gender"] == "Female"]["sb_religion"].value_counts().to_dict()
    assert female == BALANCE_FEMALE
    assert set(u["attention_check"]) == {*GROUPS.values(), "I do not know"}
    assert (u["sb_religion"] == u["attention_check"]).sum() == ATTENTION_PASS_N
    recall = pd.crosstab(u["sb_religion"], u["attention_check"]).drop(columns="I do not know")
    for group in GROUPS.values():
        assert recall.loc[group].idxmax() == group, group
    for var in OUTCOME_VARS:
        assert u[var].notna().all() and set(u[var]) <= set(range(1, 8)), var
    assert u["Age"].between(18, 70).all()
    assert set(u["Gender"]) == {"Male", "Female", GENDER_BLANK}
    # Several ticks are joined with a bare comma; one label has ", " inside it.
    rel = u["religious_affiliation"].dropna()
    multi = rel[~rel.isin(RELIGIONS)]
    assert len(multi) == MULTI_RELIGION_N
    assert all(set(m.split(",")) <= RELIGIONS for m in multi), set(multi)
    assert set(rel[rel.isin(RELIGIONS)]) == RELIGIONS
    assert set(u["religious_attendance"]) == ATTENDANCE


def prep() -> pd.DataFrame:
    """One row per UK respondent: arm code, the five answers, persona labels."""
    check_reports()
    check_statements()
    check_deposit()
    u = uk()
    code = {g: c for c, g in GROUPS.items()}
    out = pd.DataFrame(
        {"id": u["respondent_ID"].astype(int), "arm": u["sb_religion"].map(code).astype(int)}
    )
    for var in OUTCOME_VARS:
        out[var] = u[var].astype(int)
    out["age"] = u["Age"].astype(int)
    out["gender"] = u["Gender"].where(u["Gender"] != GENDER_BLANK)
    rel = u["religious_affiliation"]
    out["religion"] = rel.where(rel.isin(RELIGIONS))
    out["religious_attendance"] = u["religious_attendance"]
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def question(statement: str) -> str:
    return f"{STEM}\n{statement}\n{ADDED}"


def recipe() -> dict[str, Any]:
    check_reports()
    check_statements()
    arms = [
        {
            "raw_values": {"arm": code},
            "condition_num": code - 1,
            "factors": {"persecuted_group": group.lower()},
            "text": condition_text(code),
        }
        for code, group in GROUPS.items()
    ]
    scale = {
        "min": 1,
        "max": 7,
        "min_label": SCALE_LABELS[0],
        "max_label": SCALE_LABELS[-1],
        "mid_label": SCALE_LABELS[3],
    }
    statements = instrument()["statements"]
    outcomes = [
        {"var": var, "task_num": n, "question": question(s), "scale": dict(scale)}
        for n, (var, s) in enumerate(zip(OUTCOME_VARS, statements, strict=True))
    ]
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_VBWUVG.py; every judgement is in its docstring.

UK sample only (1,500 of 19,673): national online panels coordinated by NMS Market
Research, fielded September-October 2020, quota-representative by age, education, region,
sex and settlement size. Each person read ONE of four reports on religious persecution in
China, identical but for the persecuted group (Buddhists, Taoists, Christians or Muslims)
and the words that follow from it (shrines, churches or mosques; the Buddhist or Taoist
sacred texts, bibles or qurans), then rated five statements. The condition is the UK
sheet of the deposit's Muslim_Bias_Vignettes_Translations.xlsx word for word (curly
quotes straightened): item 61's introduction, the report's title and its paragraph. That
sheet is the fielded UK questionnaire (a survey-programme extract with the UK's own
question numbers and "United Kingdom's government" filled in), not the supplement's
English summary, whose statements differ slightly ("about religious persecution", "The
Chinese government", "The United Nations") and which has "COUNTRY'S government"; the
article's merged vignette has "recognized by the party as" where the UK sheet has "for".
The UK sheet is followed throughout.

Outcomes: the grid's stem, the row's statement, and the ADDED sentence "Report only your
answer for this statement." (ours; the grid showed all five statements at once, with the
instruction "Select one answer per line.", which is left out). 1 Strongly disagree ..
7 Strongly agree, all seven labels printed (4 Neither agree nor disagree). Higher means
more opposed to the persecution. Deposit columns, in the grid's order and as the
authors' script names them: persecution_stop (worried), ch_govt_stop, govt_pressure,
un_pressure, petition. No missing answers.

Content judged appropriate for the UK: the instrument names the UK government, and
China's treatment of religious minorities is a live UK foreign-policy question.

Not built: the attention check (which group was the text about; a recall check); the
pre-treatment attitudes (China, Muslim and religion thermometers, national and European
identity, China and foreign policy), which sit in the outcome's own domain;
sb_attitudes, a separate randomisation of the Muslim thermometer's wording.

Persona: age; gender ("Other / I do not want to answer", 7 people, blank); religion (the
deposit's label, mapped by the eu_nms_religion crosswalk scheme; 133 unanswered and 6 who
ticked two or more faiths blank); religious attendance (extra). Education is left out:
the deposit's Primary/Secondary/Tertiary is a harmonised recode whose UK content the
deposit does not document, and neither of its edges fits the canonical ladder.

Reproduced from the built rows: the supplement's Table A5 (UK column), Table A6 (UK
predicted means and intervals), Table A8 (UK, attention failures excluded, N 901) and
the balance table's UK arm Ns. From the deposit, pooled: Table A13's fixed-effects
coefficients (which tie each column to its statement) and Table A3's FE model."""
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
            "source_vars": ["arm"],
            "factors": ["persecuted_group"],
            "considered_and_rejected": {
                "sb_attitudes": "randomised wording of the pre-treatment Muslim thermometer "
                "('Muslims' or 'Muslim Men and Women'): a separate manipulation, not this "
                "experiment's assignment",
                "attention_check": "recall of the persecuted group: a recall check, not an outcome",
            },
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {k: k for k in range(1, 8)},
        "persona_map": {
            "age": "age",
            "gender": "gender",
            "religion": "religion",
            "religious_attendance": "religious_attendance",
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
