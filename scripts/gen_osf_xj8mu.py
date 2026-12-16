#!/usr/bin/env python3
"""Write recipes/osf_xj8mu_s{1,2,3}_dynamic_norm.yaml: does hearing that more and more people
in your country are acting on climate change make you want to act too? (UK respondents)

    uv run python scripts/gen_osf_xj8mu.py --prep    # check the files and write the coded CSVs
    uv run python scripts/gen_osf_xj8mu.py           # write the three recipes
    uv run python scripts/gen_osf_xj8mu.py --check   # exit 1 if a recipe differs

Maertens R, Götz F, Xu R, Roozenbeek J, Kyrychenko Y, Rode JB, Golino H, Remshard M,
Lewandowski J & Goldberg B, "The Cognitive-Affective-Behavioural Structure of Misinformation
Resilience", PsyArXiv preprint r8nhc (v2, 18 Apr 2026). Data, instruments and code: OSF xj8mu
(Cambridge Social Decision-Making Lab). Three longitudinal online studies with quota samples;
UK respondents in all three.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

FILES (data/raw/osf_xj8mu/, gitignored; fetched from OSF xj8mu, osfstorage)
  s1_T0.qsf, s2_T0.qsf, s3_T0.qsf  the FIELDED Qualtrics surveys of each study's first wave
        ("MRM (2023) - Study 1 - T0.qsf", "MRM (2023) - Study 2 - T0.qsf", "MRM (2024) - Study
        3 - T0.qsf"). The authority on every word below.
  s1_T10.qsf, s2_T10.qsf, s3_T10.qsf  the follow-up waves (read for scope only).
  Study_1_..._Raw_Dataset.csv, Study_2_..._Raw_Dataset.csv, s3_raw.csv  the authors' raw
        datasets: Qualtrics exports of T0 merged with T10, labels as text.
  Study_1_..._Clean_Dataset.csv, s2_clean.csv, s3_clean.csv  the authors' cleaned datasets
        (the reference in tests/test_gen_osf_xj8mu.py).
  s{1,2,3}_analyses.R, s2_cleaning2.R, s3_cleaning2.R  the authors' code.

LICENCE. The OSF project states none (node_license is null; read from the OSF API on 16 Dec
2026). The preprint (PsyArXiv r8nhc) is CC BY 4.0, which covers the paper, not the data.

THE DESIGN READ (all three studies; asserted in check_instrument)
Each T0 survey is a misinformation-resilience study: a 4-arm randomiser (`Intervention`:
Prebunking, Cobunking, Debunking, Control; Study 3 crosses it with `Topic`: climate change or
cryptocurrency), then a misinformation post, headline ratings, MIST/MOCRI, and so on. That
experiment is NOT built here: in Studies 1 and 2 the prebunking and debunking are videos, and
in all three the misinformation post every arm saw before any outcome is a picture (Study 3's
post question holds two <img> tags and no words), so its conditions cannot be text.
LATER in each survey, after the "Self-state" block, a second and independent randomiser
(BlockRandomizer, SubSet 1, EvenPresentation true) sends each person to one of two blocks,
"DynNorm Con" or "DynNorms Exp". That is the experiment built here, once per study. Its texts
are identical in the three surveys (asserted).
  Control ("DynNorm Con"): page 1 "Climate change is an issue that needs to be urgently
    addressed."; page 2 the outcome.
  Dynamic norm ("DynNorms Exp"): page 1 the same sentence; page 2 "More and more people in the
    country you live in have been changing their behavior to help stop climate change." (bold);
    page 3 the same sentence again, with "How do you feel about this growing trend?"; page 4
    the outcome.

WHAT EACH ROW SAYS (the condition)
  shared_context: "Climate change is an issue that needs to be urgently addressed."
  control: nothing further.
  dynamic norm: the trend sentence, a blank line, the trend sentence again (page 3 repeats it,
    and it is kept as the respondent read it), then one sentence of OURS narrating the
    question that followed on that page: "You were then asked: " + the question word-for-word
    (CONVENTIONS, "Narrating what the respondent did": narrated as asked, not as answered).
  OURS: "You were then asked: " and the line breaks. Every other word is the instrument's,
  including its US spelling "behavior".

ASSIGNMENT. The data has no column for this randomiser (no FL_*_DO field). It is read from the
ROUTING, never the response (CONVENTIONS, "A study with no assignment column"): each block's
first-page timer records a page submit for everyone shown that page, answered or not
(Con_interven_text_t_Page.Submit; Exp_interven_text2_t_Page.Submit, the trend page). Every UK
respondent has exactly one of the two (asserted), and the outcome is answered exactly where
the timer says the block was shown (asserted), so no one is ambiguous and nothing is dropped.

UK RESPONDENTS. `Country` == "United Kingdom of Great Britain and Northern Ireland": the
answer to "In which country do you currently reside?" (the screening question QID513; a
person naming neither a fielded country was screened out by the survey flow). Not the panel's
`Sample` field: in Study 1 three people who name the UK carry Sample NG or IN, kept because
the question asks where they live. Study 1's raw file repeats 32 UK T0 responses across 76
rows (2 to 5 copies each, 44 rows surplus) because the T0-T10 merge matched one T0 response to several T10 ones; every
T0 column agrees across the copies (asserted), so each T0 response is kept once: 1,449 people,
not 1,493. The authors' clean file carries the same repeats.

OUTCOME (task 0; both arms; the next page after the block's text)
  "How much would you like to take actions to stop climate change?" Shown "A great deal", "A
  lot", "A moderate amount", "A little", "Not at all" (codes 1-5 in the .qsf). Built ascending
  so that a larger number means more: 1 Not at all, 2 A little, 3 A moderate amount, 4 A lot,
  5 A great deal (written by --prep from the label text in the export).

NOT BUILT (each recorded in the recipe's considered_and_rejected)
  - Exp_liking ("How do you feel about this growing trend?"): asked in the dynamic-norm arm
    only, about what that arm was shown; it is narrated in that arm's condition.
  - Con_DynN_percep and the three Con_*_liking items: asked in the control arm only, AFTER the
    outcome; the liking items repeat the person's own previous answer on screen.
  - EnvAtt ("To what extent do you think it is important to stop climate change, even if it
    has some costs to you personally?"), the next block, asked of both arms: the questions
    before it differ by arm and the control arm's include a fill of the person's own answer,
    so no single condition per arm can state what preceded it.
  - T10: Study 3 re-randomised the same block in its follow-up survey for the 1,257 UK people
    who returned, so a second assignment for people who had already met it, and the same
    person could answer the same condition and outcome twice (QC rule 24). Studies 1 and 2
    asked the outcome again at T10 ("Act") with no manipulation; a delayed measure that the
    row format cannot place in time.
  - The misinformation experiment (`Intervention`, `Condition`, Study 3 `Topic`): randomised
    earlier and crossed with this one; see THE DESIGN READ.

PERSONA (the demographics block at the end of each survey; none names the manipulation)
  - age <- Age ("What is your current age?"), a typed number; one Study 1 answer of 44.4 is
    left blank, not rounded.
  - gender <- Gender: Woman, Man, Non-binary; "Other, please specify:" written "Other";
    "Prefer not to say" blank.
  - education_level <- Education, the .qsf's six labels (codes per its RecodeValues: 1-5, 7),
    kept under their own name because the education crosswalk has four of the six.
  - left_right_self_placement <- Political_Ideology_1, rendered "k on a scale from 1 (Very
    left/progressive) to 7 (Very right/conservative)", the grid's own end labels (its middle
    label, "Centre", is left out as the other recipes do). Asked after the experiment; kept on
    the osf_yu4cg ruling (rich, 16 Dec 2026): a standing disposition the condition does not
    name.
  - Study 3 only: nation_of_residence <- UK_Nation ("Which of the following best describes
    your current residence?"): England, Scotland, Wales, and "Northern Island" written
    "Northern Ireland" (the option's misspelling of the place it names); "Other, please
    specify:" and "Prefer not to say" blank. party_id <- UK_PoliticalParty ("Which of the
    following best describes your political preference?"), the .qsf's labels; "Other, please
    specify:" written "Other", "Prefer not to say" blank.
  NOT persona: news use (in the domain of the main experiment), life satisfaction, self-state,
  the quota age band (the typed age is finer), the US-only questions.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls, and none were approved for this
build. Its four questions are answered from the files: the assignment is read from the block
timers (above); the persona is the demographics above; the non-answers are "Prefer not to
say", "Other, please specify:" (nation) and the one non-integer age; and the texts hold no
questionnaire directives.

REFERENCE (tests/test_gen_osf_xj8mu.py, from the BUILT rows). No published estimate of this
experiment exists: the preprint does not report it, and the authors' scripts only enter
Con_Act/Exp_Act into correlation matrices. The independent reference is the authors' own
cleaned datasets, built by their cleaning scripts from the same exports: for every UK person
in them, the built arm and answer must equal theirs, decoded through their recode of Act
(cleaning2.R: 1 Not at all, 2 A moderate amount, 3 A lot, 4 A little, 5 A great deal). It
tests the melt (assignment and answers); it cannot test the text.
"""

from __future__ import annotations

import argparse
import html
import json
import re
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_xj8mu"
RAW = REPO / "data" / "raw" / STUDY_ID
UK = "United Kingdom of Great Britain and Northern Ireland"

STUDIES: dict[str, dict[str, Any]] = {
    "s1": {
        "qsf": "s1_T0.qsf",
        "data": "Study_1_Datasets_and_Cleaning_Scripts_MRM__2023____Study_1___Raw_Dataset.csv",
        "clean": "Study_1_Datasets_and_Cleaning_Scripts_MRM__2023____Study_1___Clean_Dataset.csv",
        "suffix": "",
        "id": "ResponseId.T0",
        "n_uk_rows": 1493,
        "n_uk": 1449,
        "arm_n": {0: 746, 1: 703},
        "label": "Study 1",
        "fielded": "July-August 2023",
        "countries": "the UK, the US, India, Kenya and Nigeria",
    },
    "s2": {
        "qsf": "s2_T0.qsf",
        "data": "Study_2_Datasets_and_Cleaning_Scripts_MRM__2023____Study_2___Raw_Dataset.csv",
        "clean": "s2_clean.csv",
        "suffix": "",
        "id": "ResponseId.T0",
        "n_uk_rows": 1294,
        "n_uk": 1294,
        "arm_n": {0: 628, 1: 666},
        "label": "Study 2",
        "fielded": "December 2023",
        "countries": "the UK, the US and Australia",
    },
    "s3": {
        "qsf": "s3_T0.qsf",
        "data": "s3_raw.csv",
        "clean": "s3_clean.csv",
        "suffix": ".T0",
        "id": "Unnamed: 0",
        "n_uk_rows": 2282,
        "n_uk": 2282,
        "arm_n": {0: 1135, 1: 1147},
        "label": "Study 3",
        "fielded": "July 2024",
        "countries": "the UK and the US",
    },
}

LICENCE = (
    "None stated: the OSF project xj8mu has no licence (node_license null; OSF API, read 16 "
    "Dec 2026). The preprint, PsyArXiv r8nhc, is CC BY 4.0; that covers the paper, not the data."
    " Built on rich's approval (16 Dec 2026), as for 0EIQXL and osf_yu4cg."
)
PAPER = (
    "Maertens R, Götz F, Xu R, Roozenbeek J, Kyrychenko Y, Rode JB, Golino H, Remshard M, "
    'Lewandowski J & Goldberg B, "The Cognitive-Affective-Behavioural Structure of '
    'Misinformation Resilience", PsyArXiv preprint r8nhc (v2, April 2026). Data, Qualtrics '
    "surveys and code: OSF xj8mu."
)

# --- the texts (the .qsf, word for word) -------------------------------------------------
CLIMATE = "Climate change is an issue that needs to be urgently addressed."
TREND = (
    "More and more people in the country you live in have been changing their behavior to "
    "help stop climate change."
)
LIKING_Q = "How do you feel about this growing trend?"
NARRATION = f"You were then asked: {LIKING_Q}"
ACT_Q = "How much would you like to take actions to stop climate change?"
ACT_SHOWN = ["A great deal", "A lot", "A moderate amount", "A little", "Not at all"]
ACT_CODE = {label: 5 - i for i, label in enumerate(ACT_SHOWN)}  # Not at all 1 .. great deal 5
# The authors' recode (s2_cleaning2.R l.1533-1544, s3_cleaning2.R l.2343-): NOT monotone.
AUTHORS_ACT = {
    1: "Not at all",
    2: "A moderate amount",
    3: "A lot",
    4: "A little",
    5: "A great deal",
}

ARMS: dict[int, tuple[str, str]] = {
    0: ("none", ""),
    1: ("dynamic_norm", f"{TREND}\n\n{TREND}\n{NARRATION}"),
}

# --- persona -------------------------------------------------------------------------------
GENDER = {"Woman": "Woman", "Man": "Man", "Non-binary": "Non-binary",
          "Other, please specify:": "Other"}  # fmt: skip
GENDER_BLANK = {"Prefer not to say"}
EDUCATION = [
    "Less than high school",
    "High school graduate",
    "Some higher education",
    "Undergraduate degree (bachelor degree or equivalent)",
    "Postgraduate degree (master degree or equivalent)",
    "Doctorate (PhD)",
]
EDUCATION_CODE = dict(zip(["1", "2", "3", "4", "5", "7"], EDUCATION, strict=True))
IDEOLOGY_ENDS = ("Very left/progressive", "Very right/conservative")
NATION = {"England": "England", "Scotland": "Scotland", "Wales": "Wales",
          "Northern Island": "Northern Ireland"}  # fmt: skip
NATION_BLANK = {"Other, please specify:", "Prefer not to say"}
PARTY_BLANK = {"Prefer not to say"}
PARTY_OTHER = "Other, please specify:"


def norm(s: str) -> str:
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    for a, b in {"’": "'", "‘": "'", "“": '"', "”": '"', "\xa0": " "}.items():
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


# --- the instrument --------------------------------------------------------------------------
@cache
def qsf(study: str) -> dict[str, Any]:
    out: dict[str, Any] = json.loads((RAW / STUDIES[study]["qsf"]).read_text())
    return out


def questions(study: str) -> dict[str, dict[str, Any]]:
    """DataExportTag -> question payload."""
    return {
        e["Payload"]["DataExportTag"]: e["Payload"]
        for e in qsf(study)["SurveyElements"]
        if e["Element"] == "SQ"
    }


def blocks(study: str) -> dict[str, dict[str, Any]]:
    """Block description (stripped) -> block."""
    bl = next(e for e in qsf(study)["SurveyElements"] if e["Element"] == "BL")["Payload"]
    items = bl.values() if isinstance(bl, dict) else bl
    return {b["Description"].strip(): b for b in items if "Description" in b}


def flow_nodes(study: str) -> list[dict[str, Any]]:
    fl = next(e for e in qsf(study)["SurveyElements"] if e["Element"] == "FL")["Payload"]
    out: list[dict[str, Any]] = []

    def walk(n: dict[str, Any]) -> None:
        out.append(n)
        for c in n.get("Flow", []):
            walk(c)

    walk(fl)
    return out


def block_questions(study: str, block: str) -> list[str]:
    qs = {p["QuestionID"]: p for p in questions(study).values()}
    return [
        qs[e["QuestionID"]]["DataExportTag"]
        for e in blocks(study)[block]["BlockElements"]
        if e.get("Type") == "Question"
    ]


def check_instrument(study: str) -> None:
    """The design read, asserted: the randomiser, the block texts, the outcome's options."""
    bl = blocks(study)
    con, exp = bl["DynNorm Con"]["ID"], bl["DynNorms Exp"]["ID"]
    rands = [
        n
        for n in flow_nodes(study)
        if n.get("Type") == "BlockRandomizer" and {c.get("ID") for c in n["Flow"]} == {con, exp}
    ]
    assert len(rands) == 1, study
    assert rands[0]["SubSet"] == 1 and rands[0]["EvenPresentation"] is True, study
    # Nothing else routes on these blocks: each appears once in the flow.
    for bid in (con, exp):
        assert sum(n.get("ID") == bid for n in flow_nodes(study)) == 1, (study, bid)

    q = questions(study)
    text = {tag: norm(p["QuestionText"]) for tag, p in q.items()}
    assert block_questions(study, "DynNorms Exp") == [
        "Exp_intervent_text", "Exp_interv_text_t", "Exp_intervent_text_2",
        "Exp_interven_text2_t", "Exp_intervent_text_3", "Exp_liking", "Exp_Act",
    ], study  # fmt: skip
    assert block_questions(study, "DynNorm Con")[:3] == [
        "Con_intervent_text", "Con_interven_text_t", "Con_Act",
    ], study  # fmt: skip
    assert text["Exp_intervent_text"] == text["Con_intervent_text"] == CLIMATE
    assert text["Exp_intervent_text_2"] == text["Exp_intervent_text_3"] == TREND
    assert text["Exp_liking"] == LIKING_Q
    assert text["Exp_Act"] == text["Con_Act"] == ACT_Q
    for tag in ("Exp_Act", "Con_Act"):
        ch = q[tag]["Choices"]
        assert [norm(ch[k]["Display"]) for k in q[tag]["ChoiceOrder"]] == ACT_SHOWN, (study, tag)
        assert not q[tag].get("DisplayLogic"), (study, tag)
    # Page breaks: the trend page, then the trend sentence with the liking question.
    els = [e.get("Type") for e in bl["DynNorms Exp"]["BlockElements"]]
    assert els.count("Page Break") == 3, (study, els)
    # Persona questions.
    assert [norm(q["Education"]["Choices"][k]["Display"]) for k in
            q["Education"]["ChoiceOrder"]] == EDUCATION  # fmt: skip
    assert q["Education"]["RecodeValues"] == {"9": "1", "10": "2", "11": "3", "12": "4",
                                              "13": "5", "15": "7"}  # fmt: skip
    labels = [norm(c["Display"]) for c in q["Political_Ideology"]["ColumnLabels"]]
    assert labels == [IDEOLOGY_ENDS[0], "Centre", IDEOLOGY_ENDS[1]], labels
    assert len(q["Political_Ideology"]["Answers"]) == 7
    assert text["Country"] == "In which country do you currently reside?"
    if study == "s3":
        nat = {norm(c["Display"]) for c in q["UK_Nation"]["Choices"].values()}
        assert nat == set(NATION) | NATION_BLANK, nat


@cache
def party_labels() -> list[str]:
    q = questions("s3")["UK_PoliticalParty"]
    return [norm(q["Choices"][k]["Display"]) for k in q["ChoiceOrder"]]


# --- the data --------------------------------------------------------------------------------
@cache
def uk(study: str) -> pd.DataFrame:
    """UK respondents, one row per T0 response."""
    cfg = STUDIES[study]
    d = pd.read_csv(RAW / cfg["data"], low_memory=False, dtype=str)
    d = d[d["Country"].eq(UK)].reset_index(drop=True)
    assert len(d) == cfg["n_uk_rows"], (study, len(d))
    pid = cfg["id"]
    assert d[pid].notna().all()
    if d[pid].duplicated().any():
        # The T0-T10 merge's repeats: only T10 columns may differ between copies.
        t10_only = {"Act", "DNorms_Interp", "DNorms_Interp2", "Unnamed: 0"}
        rep = d[d[pid].duplicated(keep=False)]
        differ = {
            c for _, g in rep.groupby(pid) for c in g.columns if g[c].nunique(dropna=False) > 1
        }
        bad = {c for c in differ if not c.endswith(".T10") and c not in t10_only
               and not c.startswith("Timer_Misin3_")}  # fmt: skip
        assert not bad, (study, sorted(bad))
        d = d.drop_duplicates(pid).reset_index(drop=True)
    assert len(d) == cfg["n_uk"], (study, len(d))
    return d


def assignment(study: str) -> pd.Series:
    """0 control, 1 dynamic norm, from each block's page timer (the routing)."""
    d, s = uk(study), STUDIES[study]["suffix"]
    con = d[f"Con_interven_text_t_Page.Submit{s}"].notna()
    exp = d[f"Exp_interven_text2_t_Page.Submit{s}"].notna()
    assert (con ^ exp).all(), study  # exactly one block each
    # The outcome is answered where, and only where, the routing says the block was shown.
    assert d[f"Con_Act{s}"].notna().equals(con) and d[f"Exp_Act{s}"].notna().equals(exp), study
    assert d.loc[exp, f"Exp_liking{s}"].notna().all(), study
    arm = exp.astype(int)
    assert arm.value_counts().to_dict() == STUDIES[study]["arm_n"], study
    return arm


def prep(study: str) -> pd.DataFrame:
    check_instrument(study)
    d, s = uk(study), STUDIES[study]["suffix"]
    arm = assignment(study)
    act_label = d[f"Con_Act{s}"].fillna(d[f"Exp_Act{s}"])
    assert set(act_label) <= set(ACT_CODE), set(act_label)
    out = pd.DataFrame(
        {
            "pid": study + "_" + d[STUDIES[study]["id"]],
            "dynamic_norm": arm,
            "act": act_label.map(ACT_CODE),
        }
    )
    # Persona.
    age = pd.to_numeric(d["Age"], errors="coerce")
    assert age.notna().all() and age.between(18, 100).all(), study
    whole = age.eq(age.round())
    assert (~whole).sum() == (1 if study == "s1" else 0), study
    out["age"] = age.where(whole).astype("Int64")
    assert set(d["Gender"].dropna()) <= set(GENDER) | GENDER_BLANK, study
    out["gender"] = d["Gender"].map(GENDER)
    assert set(d["Education"].dropna()) <= set(EDUCATION_CODE), study
    out["education_level"] = d["Education"].map(EDUCATION_CODE)
    ideo = pd.to_numeric(d["Political_Ideology_1"], errors="coerce").astype("Int64")
    assert set(ideo.dropna()) <= set(range(1, 8)), study
    lo, hi = IDEOLOGY_ENDS
    out["left_right_self_placement"] = [
        f"{int(v)} on a scale from 1 ({lo}) to 7 ({hi})" if pd.notna(v) else None for v in ideo
    ]
    if study == "s3":
        assert set(d["UK_Nation"].dropna()) <= set(NATION) | NATION_BLANK
        out["nation_of_residence"] = d["UK_Nation"].map(NATION)
        party = d["UK_PoliticalParty"]
        assert set(party.dropna()) <= set(party_labels()), set(party.dropna()) - set(party_labels())
        out["party_id"] = party.map(
            lambda v: (
                None if pd.isna(v) or v in PARTY_BLANK else ("Other" if v == PARTY_OTHER else v)
            )
        )
    return out


# --- the recipes -----------------------------------------------------------------------------
def experiment(study: str) -> str:
    return f"{study}_dynamic_norm"


def data_file(study: str) -> str:
    return f"{STUDY_ID}_{experiment(study)}.csv"


def recipe_path(study: str) -> Path:
    return REPO / "recipes" / f"{STUDY_ID}_{experiment(study)}.yaml"


def persona_fields(study: str) -> list[str]:
    base = ["age", "gender", "education_level", "left_right_self_placement"]
    return base + (["nation_of_residence", "party_id"] if study == "s3" else [])


def recipe(study: str) -> dict[str, Any]:
    cfg = STUDIES[study]
    arms = [
        {
            "raw_values": {"dynamic_norm": code},
            "condition_num": code,
            "factors": {"norm": level},
            "text": text,
        }
        for code, (level, text) in ARMS.items()
    ]
    rejected = {
        "Intervention": "the misinformation experiment (prebunking, cobunking, debunking, "
        "control), randomised earlier in the survey and crossed with this one; not built "
        "because the misinformation post every arm saw is a picture"
        + (" and the prebunking and debunking are videos" if study != "s3" else ""),
        "Condition": "the same misinformation experiment collapsed to intervention vs control",
        "Exp_liking": "asked in the dynamic-norm arm only, about what that arm was shown; "
        "narrated in that arm's condition",
        "Con_DynN_percep": "asked in the control arm only, after the outcome",
        "Con_liking": "Con_downward/upward/noChange_liking: control arm only, after the "
        "outcome, and each repeats the person's own previous answer on screen",
        "EnvAtt": "asked of both arms after the block, but after different questions per arm, "
        "the control arm's including a fill of the person's own answer",
    }
    if study == "s3":
        rejected["Topic"] = (
            "the misinformation experiment's topic (climate change or cryptocurrency), "
            "randomised earlier and crossed with this one"
        )
        rejected["T10"] = (
            "the follow-up survey re-randomised this block for the 1,257 UK people who "
            "returned: a second assignment for people who had already met it"
        )
    else:
        rejected["Act"] = "the outcome asked again in the T10 follow-up with no manipulation"
    persona_note = (
        'age (typed; one answer of 44.4 left blank), gender ("Other, please specify:" '
        "written Other; Prefer not to say blank), education level (the survey's six labels, "
        "under their own name), left-right self-placement (1 Very left/progressive to 7 Very "
        "right/conservative; asked after the experiment, kept on the osf_yu4cg ruling)"
    )
    if study != "s1":
        persona_note = persona_note.replace("; one answer of 44.4 left blank", "")
    if study == "s3":
        persona_note += (
            ', nation of residence (the option "Northern Island" written Northern Ireland; '
            'Other and Prefer not to say blank) and party preference ("Which of the following '
            'best describes your political preference?"; Other written Other, Prefer not to '
            "say blank)"
        )
    dup_note = (
        "\n\nThe raw file repeats 32 UK T0 responses across 76 rows (44 surplus) from the T0-T10 "
        "merge; every T0 "
        "column agrees across the copies, so each is kept once: 1,449 people, not 1,493."
        if study == "s1"
        else ""
    )
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_xj8mu.py; every judgement is in its docstring.

{cfg["label"]} of three, online quota samples in {cfg["countries"]}, fielded {cfg["fielded"]}.
Built for the UK respondents only: Country (the answer to "In which country do you currently
reside?") is "United Kingdom of Great Britain and Northern Ireland". {cfg["n_uk"]:,} people.{
        dup_note
    }

THE EXPERIMENT. Late in the survey each person was randomly sent (evenly) to one of two
blocks. Both open with "Climate change is an issue that needs to be urgently addressed." The
dynamic-norm block adds, on its own page, "More and more people in the country you live in
have been changing their behavior to help stop climate change.", then shows that sentence
again with "How do you feel about this growing trend?". Both then ask "How much would you like
to take actions to stop climate change?". Words are the fielded .qsf's. OURS: "You were then
asked: " before the liking question, which narrates it as asked (CONVENTIONS, "Narrating what
the respondent did"). The trend sentence appears twice because two pages showed it.

ASSIGNMENT. No column records this randomiser. It is read from the routing: each block's page
timer (Con_interven_text_t, Exp_interven_text2_t) records a submit for everyone shown the
page. Every UK respondent has exactly one, and answered the outcome in that block and no
other.

EARLIER IN THE SURVEY, and not in the condition: the paper's misinformation experiment
(prebunking, cobunking, debunking or control, then a misinformation post, headline ratings
and other measures{", on climate change or cryptocurrency" if study == "s3" else ", on GMOs"}).
It was randomised independently of this one. It is not built: the post is a picture{
        "" if study == "s3" else " and the prebunking and debunking are videos"
    }.

OUTCOME. Shown "A great deal" .. "Not at all"; built ascending, 1 Not at all .. 5 A great
deal. Nothing is missing. Not built: the liking and perception questions (one arm each), the
next block's EnvAtt (different questions precede it in each arm), and the T10 follow-up.

PERSONA (end of survey): {persona_note}.

No published estimate of this experiment exists. Checked against the authors' cleaned
dataset: every UK person's arm and answer agree with theirs, decoded through their recode
(tests/test_gen_osf_xj8mu.py)."""
    return {
        "study_id": STUDY_ID,
        "experiment": experiment(study),
        "source": "osf",
        "title": (
            "Dynamic norms and climate action: told that more and more people in your country "
            f"are acting on climate change, or not (UK adults, {cfg['label']} of the "
            f"misinformation resilience studies, {cfg['fielded']})"
        ),
        "data_file": data_file(study),
        "min_respondent_age": 16,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_vars": ["dynamic_norm"],
            "shared_context": CLIMATE,
            "factors": ["norm"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "act",
                "task_num": 0,
                "question": ACT_Q,
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": "Not at all",
                    "mid_label": "A moderate amount",
                    "max_label": "A great deal",
                },
            }
        ],
        "response_recode": {k: k for k in range(1, 6)},
        "missing_codes": [],
        "persona_map": {f: f for f in persona_fields(study)},
    }


def render(study: str) -> str:
    return yaml.safe_dump(recipe(study), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if a recipe differs")
    args = ap.parse_args()
    status = 0
    for study in STUDIES:
        if args.prep:
            path = RAW / data_file(study)
            prep(study).to_csv(path, index=False)
            print(f"wrote {path.relative_to(REPO)}")
            continue
        text, path = render(study), recipe_path(study)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(("matches " if same else "DIFFERS ") + path.name)
            status |= 0 if same else 1
            continue
        path.write_text(text)
        print(f"wrote {path.relative_to(REPO)}")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
