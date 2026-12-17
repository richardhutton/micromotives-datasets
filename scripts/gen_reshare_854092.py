#!/usr/bin/env python3
"""Write recipes/reshare_854092.yaml: how much people believe a Brexit claim before and after
reading a fact-check of it, when the fact-check's conclusion is plain, qualified or conditional,
its explanation basic, basic then context, or context then basic, and its sources unnamed,
named, or named and described; and how much they then trust each named source.

    uv run python scripts/gen_reshare_854092.py --prep    # check the files and write the coded CSV
    uv run python scripts/gen_reshare_854092.py           # write the recipe
    uv run python scripts/gen_reshare_854092.py --check   # exit 1 if the recipe differs

Cram L and Moore A (University of Edinburgh), "Fact checking of politically contentious claims
2017-2019", UK Data Service ReShare record 854092 (ESRC grant ES/R001901/1, "Citizens'
Expectations on Brexit Outcomes"). Access category "open", "available to any user without the
requirement for registration"; the data files and readme CC BY-SA, the survey and consent
documents CC BY (record JSON export, read 17 Dec 2026). The fact-checks were supplied by Full
Fact (the survey's own debrief). No article is cited in the record.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/reshare_854092/, gitignored; downloaded 17 Dec 2026)
  record.json  the record's JSON export (licence and access, asserted).
  854092_FactCheckingSurveyBlank.docx  the Qualtrics export of the fielded survey: THE AUTHORITY
        ON EVERY FIXED WORD (claims, questions, source lines, trust grid).
  854092_FactCheckingRawDataWave1Complete.csv, ...Wave2Complete.csv  the Qualtrics exports: one
        row per person; the S level (`Condition`), and per claim k the conclusion and explanation
        TEXT piped into that person's screen (`k Conclusion`, `k Explanation`, embedded data set
        by the per-claim randomisers FL_4 .. FL_118, whose display order agrees with the text on
        every row, asserted); the answers.
  854092_FactCheckingProcessedDataAllWavesComplete.csv  the authors' per-person file (812): their
        C/E/S codes, before/after ratings and source-trust numbers. Used to read the authors'
        CODING of each text (below) and as the answer key; never as the source of a row.
  854092_FactCheckingDataToAnalyze.csv  the authors' long analysis file (691; undecided excluded).
  854092_ReadMe.docx  the codebook.

THE DESIGN (survey docx; readme). Prolific, UK. Demographics first (gender, age, ethnicity,
education, employment, household income, political affiliation, political activity, Brexit
importance, Brexit stance). One of three blocks of nine claims at random (`Condition`): S1 no
sources, S2 "Fact-check sources: <two names>.", S3 the names each with a short description in
brackets. Within the block the nine claims came in random order (FL_18/143/164). Each claim: a
screen with the claim and "How would you rate the truthfulness/accuracy of the 'Claim' above?"
(0-10), then a screen with the claim, "Fact-check:", the person's conclusion and explanation
(and in S2/S3 the source line), and "How would you now rate ... the 'Claim' at the top?" (0-10).
Conclusion (3 levels) and explanation (3 levels) are drawn independently per claim per person.
S2 and S3 then rated 18 bodies in a grid ("Finally, please indicate how much you would trust
each body or individual in the list below ..."), 1-5, No trust .. Full trust; item 2k-1 and 2k
are the two sources of claim k (the docx order; the authors' file groups them the same way:
ECA/CPA under accounts ... E/ONS under exports). The Office for National Statistics is listed
three times (claims 2, 5 and 9) and answered three times.

TWO WAVES, AND THE AUTHORS' WAVE 1 IS NOT THIS WAVE 1 (the riskiest fact here). Wave 1, 9 July or 7 September
2018, 301 people; wave 2, 28-30 March 2019, 517 (5 Qualtrics previews dropped, asserted). The
authors' processed file has 812 people: 517 match the raw wave-2 file (513 link uniquely, both
ways, on S level and all 18 ratings; on every one the S level, the conclusion codes, age and
gender agree, and the explanation codes bar AUTHOR_E_SLIPS). Its other 295 link to NONE of the
301 raw wave-1 people, and their margins differ (S1/S2/S3 97/100/98 there against 108/99/94
here; no "Neutral" Brexit stance there against 19 here), and there its S1 people HAVE
source-trust ratings, which the instrument never asked of S1 and the raw S1 people lack. The deposited raw wave-1 file is internally sound: complete, every
NPS_GROUP agrees with its answer, every block filled is the S level's, every conclusion and
explanation text agrees with its randomiser's display order, the questions are word-for-word
wave 2's. It is a real export of this survey by real people, so it is built; the authors'
wave-1 numbers cannot serve as its answer key, and the readme does not say why the two differ.
Cannot determine from source.

WHAT EACH ROW SAYS
  before_k (task 2(k-1)): "Claim: <claim k>". The claims are the docx's, word-for-word.
  after_k (task 2(k-1)+1): the claim block up to and including the second screen (CONVENTIONS,
    repeated measures within one block): OURS "You were first shown this claim and asked how you
    would rate its truthfulness/accuracy:", "Claim: <claim>", OURS "The next screen read:",
    "Claim: <claim>", "Fact-check: <conclusion> <explanation>", and for S2/S3 the docx's source
    line. The earlier rating is narrated as asked, never as given.
  trust_j (tasks 18-35, S2 and S3 only): OURS "You had read fact-checks of several claims about
    Brexit, including this one:", then that claim's fact-check screen (claim, fact-check, source
    line) for the claim that cited body j. The grid came after all nine claims; the row carries
    the fact-check that named the body, as the authors' own grouping does, not the other eight.
  The conclusion and explanation are each person's piped text (the raw files), word-for-word;
  three texts per claim each, 27 in all, every one the docx's ${e://Field/k Conclusion} slot.
  OURS beyond the sentences above: the line breaks, and the single space joining conclusion and
  explanation (the docx shows two spaces between the two fields).
  No sequence position: the claims' order was randomised and no row names it; "Finally, " is
  dropped from the trust stem (CONVENTIONS, sequence signposting) and "please" capitalised.

OUTCOMES
  before/after: the docx's questions word-for-word, 0-10, unlabelled on the docx (eleven bare
    points; Qualtrics NPS type, and the export's NPS_GROUP columns are its own banding, unused).
  trust: the grid's stem without "Finally, " and with its five definitions, word-for-word, then
    the body's name as listed, then OURS 'Report only your rating for "<name>".' (CONVENTIONS,
    one stem, several labelled answer fields). 1 No trust .. 5 Full trust (the grid's columns).

ARMS (written out; claim-dependent text cannot be a template). Codes in the coded CSV:
  before k            -> arm code k
  after k, C, E, S    -> 1000k + 100C + 10E + S
  trust (claim k ...) -> 50000 + the after code (S2, S3 only)
  C (factor `conclusion`): 1 "depends" ("Whether or not this is correct depends on ..."), 2
  "qualified" ("Technically, this is incorrect.", claim 3 "Overall, this is unlikely."), 3
  "plain" ("This is incorrect."). These are the authors' C1, C2, C3 exactly (unanimous over the
  linked people). The readme names C1 "tentative", C2 "nuanced" and C3 "strong"; which words
  fit which text is arguable, so the factor levels describe the text instead.
  E (factor `explanation`): 1 "basic" (the shortest text), 2 "basic then context" (opens with
  E1's first words), 3 "context then basic", the readme's E1-E3. Read off the texts, not the
  authors' file, because that file is inconsistent with itself: it codes claim 2's basic-then-
  context text E3 for all 173 linked people who saw it (so claim 2 has two E3 texts and no E2),
  and claim 3's context-then-basic text E2 for 3 of 170 (AUTHOR_E_SLIPS; asserted both ways).
  The texts are identical in both waves (asserted).

PERSONA (all asked on the first page, before any claim)
  age (Q2.3, years), gender (Q2.2), ethnicity (Q2.4, choose any: one answer as given, more than
  one as the export's comma-joined string, crosswalk scheme uk_reshare_854092), education (Q2.5),
  employment (Q2.6, choose any: one answer as given; the 16 people who chose two or three are
  left blank rather than reduced to one), income (Q2.7, household), ideology (Q2.8, "<n> on a
  scale from 1 (Extremely Liberal) to 7 (Extremely Conservative)", the 4 also "(Moderate)", the
  joining words ours), political_activity (Q2.9, the label word-for-word).
  LEFT OUT: Brexit stance (Q50) and Brexit importance (Q49): the outcomes are belief in Brexit
  claims, each leave- or remain-compatible (the authors' claim_stance), and the authors' own
  analysis is the clash between the two; same domain as the outcome, as EFXNLX dropped
  eu_referendum_vote and LOGVPZ and POMIFD kept such variables out.

JEV. scripts/recipe_prep.py was NOT run: it makes paid calls and none were approved. Its four
questions are answered from the files: the assignment is `Condition` plus each claim's piped
texts; the persona is above; the non-answers are blank cells (one blank ideology, no others); the
texts carry no directives (the ${e://Field/...} fills are resolved from the export).

ANSWER KEY (tests/test_gen_reshare_854092.py, from the BUILT rows): person by person for the
513 linked wave-2 people, the authors' S, C and E codes (bar AUTHOR_E_SLIPS), age and gender;
and the authors' mean belief shift by conclusion level and by source level over those people,
to 1e-12 (their *_shift is before minus after on every row, though the readme says "after minus
before"). The authors' file holds no source trust for wave 2 (all NA), so the trust rows have no
reference beyond the export; and the raw wave 1 has none (above).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "reshare_854092"
RAW = REPO / "data" / "raw" / STUDY_ID
RECORD = RAW / "record.json"
SURVEY = RAW / "854092_FactCheckingSurveyBlank.docx"
WAVES = {
    1: RAW / "854092_FactCheckingRawDataWave1Complete.csv",
    2: RAW / "854092_FactCheckingRawDataWave2Complete.csv",
}
PROCESSED = RAW / "854092_FactCheckingProcessedDataAllWavesComplete.csv"
ANALYSE = RAW / "854092_FactCheckingDataToAnalyze.csv"
DATA_FILE = f"{STUDY_ID}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}.yaml"

N_PEOPLE = {1: 301, 2: 517}
N_LINKED = 513
N_SKIPPED = 4  # belief ratings left blank (Q64, Q77, Q99, Q157 once each); no row
CLAIMS = range(1, 10)
NAMES = ["accounts", "money", "pay", "chicken", "jobs", "davis", "euratom", "ireland", "exports"]

# --- the words (survey docx; asserted in check_instrument) ---------------------------------
CLAIM = {
    1: "The EU’s accounts have not been signed off for years.",
    2: "The UK sends £350 million a week to the EU.",
    3: "British workers have found their pay undercut by cheaper, foreign markets.",
    4: "The EU claims that chlorine-washed chicken is safe to eat.",
    5: "10,000 financial services jobs left the UK following its EU referendum.",
    6: "David Davis confirmed, then denied, that the government was doing 57 impact "
    "assessments on Brexit.",
    7: "Leaving the EU Atomic Energy Community (Euratom) will not affect the UK’s supply of "
    "cancer treatment equipment.",
    8: "Brexit means that there will have to be border controls between Northern Ireland and "
    "the Republic.",
    9: "8% of EU exports go to the UK.",
}
# Each claim's two sources: (name as listed in S2 and in the trust grid, S3's description).
SOURCES: dict[int, tuple[tuple[str, str], tuple[str, str]]] = {
    1: (
        ("The European Court of Auditors", "the EU’s independent external auditor"),
        (
            "The Committee of Public Accounts",
            "the House of Commons’ government expenditure inspectors",
        ),
    ),
    2: (
        ("The Office for National Statistics", "the UK's largest independent statistics producer"),
        ("Her Majesty’s Treasury", "the UK's economic and finance ministry"),
    ),
    3: (
        ("The Migration Observatory", "the University of Oxford’s independent research institute"),
        (
            "The Department for Business, Innovation and Skills",
            "the UK’s policymaker in the named sectors",
        ),
    ),
    4: (
        ("The European Food Safety Authority", "the EU’s independent food-risk agency"),
        (
            "The British Poultry Council",
            "the UK’s national trade group for the poultry meat industry",
        ),
    ),
    5: (
        ("Reuters", "a London-based, international news agency"),
        ("The Office for National Statistics", "the UK's largest independent statistics producer"),
    ),
    6: (
        ("David Davis", "Conservative MP, and Secretary of State for Exiting the European Union"),
        ("Theresa May", "Prime Minister of the United Kingdom, and Leader of the Conservatives"),
    ),
    7: (
        (
            "The Parliamentary Office of Science and Technology",
            "the UK’s independent policy analyst",
        ),
        (
            "The Institute for Government",
            "the UK’s independent think-tank for government improvement",
        ),
    ),
    8: (
        (
            "The Committee on European Union Affairs",
            "the Republic of Ireland’s overseer regarding its relationship with the EU",
        ),
        ("Open Europe", "Europe’s liberal think-tank and campaign group"),
    ),
    9: (
        ("Eurostat", "the EU’s official statistics producer"),
        ("The Office for National Statistics", "the UK's largest independent statistics producer"),
    ),
}
S_LEVEL = {1: "no sources", 2: "names", 3: "names and descriptions"}
C_LEVEL = {1: "depends", 2: "qualified", 3: "plain"}
E_LEVEL = {1: "basic", 2: "basic then context", 3: "context then basic"}

BEFORE_Q = "How would you rate the truthfulness/accuracy of the 'Claim' above?"
AFTER_Q = "How would you now rate the truthfulness/accuracy of the 'Claim' at the top?"
TRUST_STEM = (
    "please indicate how much you would trust each body or individual in the list below, "
    "according to the following scale:"
)
TRUST_DEFS = [
    "'No trust' = I would trust no claims they make.",
    "'Low trust' = I would trust few claims they make.",
    "'Medium trust' = I would trust some claims they make.",
    "'High trust' = I would trust most claims they make.",
    "'Full trust' = I would trust all claims they make.",
]
TRUST_LEVELS = ["No trust", "Low trust", "Medium trust", "High trust", "Full trust"]
NARRATE_FIRST = (
    "You were first shown this claim and asked how you would rate its truthfulness/accuracy:"
)
NARRATE_NEXT = "The next screen read:"
NARRATE_TRUST = "You had read fact-checks of several claims about Brexit, including this one:"

# Raw columns per S block: claim k -> (before, after); the docx's question numbers.
BLOCK_Q = {
    "S1": ["Q4.2 Q53", "Q54 Q55", "Q58 Q59", "Q61 Q62", "Q64 Q65", "Q67 Q68", "Q70 Q71",
           "Q73 Q74", "Q76 Q77"],
    "S2": ["Q91 Q93", "Q95 Q97", "Q99 Q101", "Q103 Q105", "Q107 Q109", "Q111 Q113",
           "Q115 Q117", "Q119 Q121", "Q123 Q125"],
    "S3": ["Q127 Q129", "Q131 Q133", "Q135 Q137", "Q139 Q141", "Q143 Q145", "Q147 Q149",
           "Q155 Q157", "Q159 Q161", "Q163 Q165"],
}  # fmt: skip
# The randomiser whose display order sets each claim's conclusion / explanation.
FL_C = {1: 4, 2: 22, 3: 34, 4: 52, 5: 64, 6: 77, 7: 89, 8: 101, 9: 114}
FL_E = {1: 7, 2: 26, 3: 44, 4: 56, 5: 68, 6: 81, 7: 93, 8: 105, 9: 118}

# --- persona ---------------------------------------------------------------------------------
IDEOLOGY_ENDS = "1 (Extremely Liberal) to 7 (Extremely Conservative)"
IDEOLOGY = {
    "1 – Extremely Liberal": 1,
    "2": 2,
    "3": 3,
    "4 –  Moderate": 4,
    "5": 5,
    "6": 6,
    "7 – Extremely Conservative": 7,
}
ETHNICITY = [
    "White",
    "Hispanic or Latino",
    "Asian or Pacific Islander",
    "Black, Caribbean or African American",
    "Native American or American Indian",
]
EDUCATION = [
    "GCSEs or equivalent",
    "A-Levels, Highers or equivalent",
    "Graduate Diploma",
    "Postgraduate Diploma",
    "Foundation Degree",
    "Bachelor's Degree (e.g., BA)",
    "Master's Degree (e.g., MA)",
    "Professional Degree (e.g., MD)",
    "Doctorate Degree (e.g., PhD)",
]
EMPLOYMENT = [
    "Employed full-time (i.e., 40+ hours per week)",
    "Employed part-time (i.e., up to 39 hours per week)",
    "Self-employed",
    "Military",
    "Student",
    "Homemaker",
    "Unemployed",
    "Retired",
    "Unable to work",
]
INCOME = [
    "Less than £15,000",
    "£15,000 to £24,999",
    "£25,000 to £39,999",
    "£40,000 to £64,999",
    "£65,000 to £100,000",
    "Over £100,000",
]
ACTIVITY = [
    f"{lv} (e.g., I {freq} vote in political elections and/or engage in political conversations)"
    for lv, freq in (
        ("Very low", "never"),
        ("Low", "rarely"),
        ("Average", "sometimes"),
        ("High", "often"),
        ("Very high", "always"),
    )
]
PERSONA_FIELDS = [
    "age",
    "gender",
    "ethnicity",
    "education",
    "employment",
    "income",
    "ideology",
    "political_activity",
]
N_MULTI_EMPLOYMENT = 16


def squash(s: str) -> str:
    """No whitespace at all: Word splits runs anywhere, words never change."""
    return re.sub(r"\s+", "", s)


@cache
def survey_text() -> str:
    xml = zipfile.ZipFile(SURVEY).read("word/document.xml").decode("utf-8")
    return squash(html.unescape(re.sub(r"<[^>]+>", " ", xml)))


def source_line(k: int, s: int) -> str | None:
    if s == 1:
        return None
    (a, da), (b, db) = SOURCES[k]
    if s == 2:
        return f"Fact-check sources: {a}; {b}."
    return f"Fact-check sources: {a} ({da}); {b} ({db})."


def trust_items() -> list[tuple[int, str]]:
    """The grid's 18 rows in order: (claim, name)."""
    return [(k, SOURCES[k][i][0]) for k in CLAIMS for i in (0, 1)]


def trust_question(name: str) -> str:
    stem = TRUST_STEM[0].upper() + TRUST_STEM[1:]
    return "\n".join([stem, *TRUST_DEFS]) + f'\n\n{name}\n\nReport only your rating for "{name}".'


def check_record() -> None:
    rec = json.loads(RECORD.read_text())
    assert rec["access_category"] == "open"
    assert "without the requirement for registration" in rec["access_notes"]
    lic = {d["main"]: (d["security"], d["license"]) for d in rec["documents"]}
    for f in WAVES.values():
        assert lic[f.name] == ("public", "cc_by_sa"), f.name
    assert lic[SURVEY.name] == ("public", "cc_by")
    assert rec["country"] == ["United Kingdom"]
    assert [c["name"]["family"] for c in rec["creators"]] == ["Cram", "Moore"]


def check_instrument() -> None:
    """Every fixed word is the survey docx's."""
    t = survey_text()
    for k in CLAIMS:
        # Each claim three times as the first screen, three times on the fact-check screen.
        assert t.count(squash(f"Claim: {CLAIM[k]}")) == 6, k
        tail = squash(f"${{e://Field/{k}%20Conclusion}} ${{e://Field/{k}%20Explanation}}")
        assert t.count(squash(f"Claim: {CLAIM[k]}") + squash("Fact-check:") + tail) == 3, k
        for s in (2, 3):
            line = source_line(k, s)
            assert line is not None
            assert squash(tail + line) in t, (k, s)
    assert t.count(squash(BEFORE_Q)) == 27
    assert t.count(squash(AFTER_Q)) == 27
    grid = squash("Finally, " + TRUST_STEM + " ".join(TRUST_DEFS))
    assert t.count(grid) == 1
    bare = t.replace("•", "").replace("⊗", "")  # list bullets and Qualtrics' exclusive marks
    rows = "".join(f"{name}({j})" for j, (_, name) in enumerate(trust_items(), start=1))
    levels = "".join(f"{lv}({i})" for i, lv in enumerate(TRUST_LEVELS, 1))
    assert squash(levels + rows) in bare
    for opts in (ETHNICITY, EDUCATION, EMPLOYMENT, INCOME, ACTIVITY):
        assert squash("".join(f"{o}({i})" for i, o in enumerate(opts, 1))) in bare, opts[0]
    # The Brexit questions are on the demographics page, before the first claim block.
    assert t.index(squash("Q50 Which option")) < t.index(squash("Start of Block: S1: Claim 1"))


@cache
def raw() -> pd.DataFrame:
    """Both waves, real respondents only (previews dropped), with a sequential id."""
    frames = []
    for w, path in WAVES.items():
        d = pd.read_csv(path, dtype=str, keep_default_na=False)
        # Below the names, Qualtrics' question-text and ImportId rows (wave 1's export also
        # has blank lines, which the reader skips); a respondent's id starts "R_".
        d = d[d["ResponseId"].str.startswith("R_")]
        assert set(d["DistributionChannel"]) <= {"anonymous", "preview"}
        d = d[d["DistributionChannel"].eq("anonymous")].copy()
        assert len(d) == N_PEOPLE[w], (w, len(d))
        assert (d["Finished"] == "TRUE").all() and (d["Progress"] == "100").all()
        d["wave"] = w
        frames.append(d)
    df = pd.concat(frames, ignore_index=True)
    df["id"] = range(1, len(df) + 1)
    return df


def check_raw(df: pd.DataFrame) -> None:
    assert df["ResponseId"].is_unique
    assert set(df["Condition"]) == set(BLOCK_Q)
    fl_s = {"FL_137": "S1", "FL_138": "S2", "FL_139": "S3"}
    assert (df["FL_140_DO"].map(fl_s) == df["Condition"]).all()
    all_q = {q for qs in BLOCK_Q.values() for pair in qs for q in pair.split()}
    skipped = 0
    for s, qs in BLOCK_Q.items():
        mine = {q for pair in qs for q in pair.split()}
        sub = df[df["Condition"].eq(s)]
        for q in mine:  # each rating 0-10 or skipped, NPS group consistent
            given = sub[sub[q].ne("")]
            v = given[q].astype(int)
            assert v.between(0, 10).all(), q
            grp = v.map(lambda x: "Detractor" if x <= 6 else "Passive" if x <= 8 else "Promoter")
            assert (given[f"{q}_NPS_GROUP"] == grp).all(), q
            assert sub.loc[sub[q].eq(""), f"{q}_NPS_GROUP"].eq("").all(), q
            skipped += int(sub[q].eq("").sum())
        for q in all_q - mine:
            assert sub[q].eq("").all(), (s, q)
        grid = sub[[f"Q53_{j}" for j in range(1, 19)]]
        if s == "S1":
            assert grid.eq("").all().all()
        else:
            assert grid.isin(TRUST_LEVELS).all().all(), s
    assert skipped == N_SKIPPED, skipped
    for k in CLAIMS:
        for part, fl in (("Conclusion", FL_C[k]), ("Explanation", FL_E[k])):
            pairs = set(zip(df[f"FL_{fl}_DO"], df[f"{k} {part}"], strict=True))
            assert len(pairs) == 3 and len({a for a, _ in pairs}) == 3, (k, part)
            assert len({b for _, b in pairs}) == 3, (k, part)
            for w in WAVES:  # the same three texts in both waves
                assert set(df.loc[df["wave"].eq(w), f"{k} {part}"]) == {b for _, b in pairs}
    # Persona options are the docx's.
    assert set(df["Q2.2"]) == {"Female", "Male", "Other"}
    assert df["Q2.5"].isin(EDUCATION).all() and df["Q2.7"].isin(INCOME).all()
    assert df["Q2.9"].isin(ACTIVITY).all()
    assert set(df["Q2.8"]) == {*IDEOLOGY, ""}
    for col, opts in (("Q2.4", ETHNICITY), ("Q2.6", EMPLOYMENT)):
        for v in df[col]:
            assert v and _split_multi(v, opts), (col, v)


def _split_multi(v: str, opts: list[str]) -> list[str] | None:
    """A choose-any answer back into its options (the export joins them with commas, and
    some options contain commas), or None if it cannot be read as options in list order."""
    out: list[str] = []
    rest = v
    while rest:
        hit = next((o for o in opts if rest == o or rest.startswith(o + ",")), None)
        if hit is None:
            return None
        out.append(hit)
        rest = rest[len(hit) + 1 :]
    return out if out == sorted(out, key=opts.index) else None


# --- the authors' coding of each text, read from their processed file ------------------------
@cache
def processed() -> pd.DataFrame:
    return pd.read_csv(PROCESSED, dtype=str, keep_default_na=False)


def link(df: pd.DataFrame) -> dict[int, int]:
    """Raw id -> processed subject, for people whose S level and 18 ratings match exactly one
    processed person and vice versa."""
    p = processed()
    pk: dict[tuple[str, ...], list[int]] = {}
    for r in p.itertuples(index=False):
        key = (r.S_condition, *(getattr(r, f"{n}_{x}") for n in NAMES for x in ("before", "after")))
        pk.setdefault(key, []).append(int(r.subject))
    rk: dict[tuple[str, ...], list[int]] = {}
    for _, row in df.iterrows():
        s = row["Condition"]
        key = (s, *(row[q] for pair in BLOCK_Q[s] for q in pair.split()))
        rk.setdefault(key, []).append(int(row["id"]))
    return {ids[0]: pk[k][0] for k, ids in rk.items() if len(ids) == 1 and len(pk.get(k, [])) == 1}


def text_codes(df: pd.DataFrame) -> dict[tuple[int, str], dict[str, int]]:
    """(claim, Conclusion|Explanation) -> text -> code, read off the texts themselves.

    C1 "Whether or not this is correct depends on ...", C3 the plain verdict ("This is
    incorrect."), C2 the same verdict qualified ("Technically, this is incorrect.", "Overall,
    this is unlikely."). E1 the basic explanation (the shortest), E2 basic then context (opens
    with E1's first words), E3 context then basic (does not). These are the authors' C and E
    codes (processed file) on every linked person, except where their file is inconsistent
    with itself: AUTHOR_E_SLIPS."""
    out: dict[tuple[int, str], dict[str, int]] = {}
    for k in CLAIMS:
        cs = sorted(set(df[f"{k} Conclusion"]))
        (c1,) = [t for t in cs if t.startswith("Whether or not this is correct depends on ")]
        c3, c2 = sorted((t for t in cs if t != c1), key=len)
        assert c3.startswith("This is ") and c2.endswith(", t" + c3[1:]), (k, c2, c3)
        out[(k, "Conclusion")] = {c1: 1, c2: 2, c3: 3}
        es = sorted(set(df[f"{k} Explanation"]), key=len)
        e1 = es[0]
        lead = " ".join(e1.split()[:3])
        (e2,) = [t for t in es[1:] if t.startswith(lead)]
        (e3,) = [t for t in es[1:] if not t.startswith(lead)]
        out[(k, "Explanation")] = {e1: 1, e2: 2, e3: 3}
    return out


# The authors' processed file codes these linked people's explanation differently from the
# text they were shown; everywhere else it agrees with text_codes. Claim 2's basic-then-context
# text is coded E3 for all who saw it (so their claim 2 has two E3 texts and no E2); claim 3's
# context-then-basic text is coded E2 for 3 of 170.
AUTHOR_E_SLIPS = {(2, 2, 3): 173, (3, 3, 2): 3}  # (claim, our E, their E) -> people


def author_agreement(df: pd.DataFrame) -> dict[tuple[str, int, int, int], int]:
    """(C|E, claim, ours, theirs) -> linked people, where ours != theirs."""
    links = link(df)
    assert len(links) == N_LINKED, len(links)
    assert all(df.loc[df["id"].eq(i), "wave"].item() == 2 for i in links)
    codes = text_codes(df)
    p = processed().set_index(processed()["subject"].astype(int))
    by_id = df.set_index("id")
    off: dict[tuple[str, int, int, int], int] = {}
    for rid, sid in links.items():
        for k, name in zip(CLAIMS, NAMES, strict=True):
            for part, letter in (("Conclusion", "C"), ("Explanation", "E")):
                ours = codes[(k, part)][by_id.at[rid, f"{k} {part}"]]
                theirs = int(p.at[sid, f"{name}_{letter}_condition"][1:])
                if ours != theirs:
                    key = (letter, k, ours, theirs)
                    off[key] = off.get(key, 0) + 1
    return off


def persona(row: Any) -> dict[str, Any]:
    eth = _split_multi(row["Q2.4"], ETHNICITY)
    emp = _split_multi(row["Q2.6"], EMPLOYMENT)
    assert eth and emp
    ideo = IDEOLOGY.get(row["Q2.8"])
    ideology = None
    if ideo is not None:
        mid = " (Moderate)" if ideo == 4 else ""
        ideology = f"{ideo}{mid} on a scale from {IDEOLOGY_ENDS}"
    return {
        "age": int(row["Q2.3"]),
        "gender": row["Q2.2"],
        "ethnicity": row["Q2.4"],  # crosswalked; several answers map to Mixed or Multiple
        "education": row["Q2.5"],
        "employment": emp[0] if len(emp) == 1 else None,
        "income": row["Q2.7"],
        "ideology": ideology,
        "political_activity": row["Q2.9"],
    }


def after_code(k: int, c: int, e: int, s: int) -> int:
    return 1000 * k + 100 * c + 10 * e + s


TRUST_OFFSET = 50000


def prep() -> pd.DataFrame:
    """One row per person: the 36 answers, the arm code for each, and the persona."""
    check_record()
    check_instrument()
    df = raw()
    check_raw(df)
    codes = text_codes(df)
    slips = author_agreement(df)
    assert slips == {("E", *k): n for k, n in AUTHOR_E_SLIPS.items()}, slips
    out = []
    for _, row in df.iterrows():
        s = row["Condition"]
        sn = int(s[1])
        w: dict[str, Any] = {"id": int(row["id"]), "wave": int(row["wave"])}
        for k, pair in zip(CLAIMS, BLOCK_Q[s], strict=True):
            qb, qa = pair.split()
            c = codes[(k, "Conclusion")][row[f"{k} Conclusion"]]
            e = codes[(k, "Explanation")][row[f"{k} Explanation"]]
            w[f"before_k{k}"] = int(row[qb]) if row[qb] else None
            w[f"arm_before_k{k}"] = k
            w[f"after_k{k}"] = int(row[qa]) if row[qa] else None
            w[f"arm_after_k{k}"] = after_code(k, c, e, sn)
        for j, (k, _) in enumerate(trust_items(), start=1):
            v = row[f"Q53_{j}"]
            w[f"trust_j{j}"] = TRUST_LEVELS.index(v) + 1 if v else None
            w[f"arm_trust_j{j}"] = TRUST_OFFSET + w[f"arm_after_k{k}"] if v else None
        w |= persona(row)
        out.append(w)
    frame = pd.DataFrame(out)
    for col in frame.columns:
        if col.startswith(("trust_j", "arm_trust_j", "before_k", "after_k")):
            frame[col] = frame[col].astype("Int64")
    assert frame["employment"].isna().sum() == N_MULTI_EMPLOYMENT
    return frame


# --- arms ---------------------------------------------------------------------------------
def texts(coded_codes: dict[tuple[int, str], dict[str, int]]) -> dict[tuple[int, str, int], str]:
    return {(k, part, v): t for (k, part), m in coded_codes.items() for t, v in m.items()}


def factcheck(k: int, conclusion: str, explanation: str, s: int) -> str:
    parts = [f"Claim: {CLAIM[k]}", f"Fact-check: {conclusion} {explanation}"]
    if (line := source_line(k, s)) is not None:
        parts.append(line)
    return "\n\n".join(parts)


def arms(tx: dict[tuple[int, str, int], str]) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for k in CLAIMS:
        out.append(
            {
                "raw": k,
                "factors": {
                    "claim": NAMES[k - 1],
                    "screen": "claim only",
                    "conclusion": "not shown",
                    "explanation": "not shown",
                    "sources": "not shown",
                },
                "text": f"Claim: {CLAIM[k]}",
            }
        )
    for screen, offset in (("fact-check", 0), ("trust grid", TRUST_OFFSET)):
        for k in CLAIMS:
            for c in (1, 2, 3):
                for e in (1, 2, 3):
                    for s in (1, 2, 3):
                        if screen == "trust grid" and s == 1:
                            continue  # S1 was not shown the grid
                        fc = factcheck(k, tx[(k, "Conclusion", c)], tx[(k, "Explanation", e)], s)
                        if screen == "fact-check":
                            text = "\n\n".join(
                                [NARRATE_FIRST, f"Claim: {CLAIM[k]}", NARRATE_NEXT, fc]
                            )
                        else:
                            text = f"{NARRATE_TRUST}\n\n{fc}"
                        out.append(
                            {
                                "raw": offset + after_code(k, c, e, s),
                                "factors": {
                                    "claim": NAMES[k - 1],
                                    "screen": screen,
                                    "conclusion": C_LEVEL[c],
                                    "explanation": E_LEVEL[e],
                                    "sources": S_LEVEL[s],
                                },
                                "text": text,
                            }
                        )
    return [{"raw": a["raw"], "condition_num": i, **a} for i, a in enumerate(out)]


def outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for k in CLAIMS:
        out.append(
            {
                "var": f"before_k{k}",
                "task_num": 2 * (k - 1),
                "question": BEFORE_Q,
                "scale": {"min": 0, "max": 10},
                "condition_var": f"arm_before_k{k}",
            }
        )
        out.append(
            {
                "var": f"after_k{k}",
                "task_num": 2 * (k - 1) + 1,
                "question": AFTER_Q,
                "scale": {"min": 0, "max": 10},
                "condition_var": f"arm_after_k{k}",
            }
        )
    for j, (_, name) in enumerate(trust_items(), start=1):
        out.append(
            {
                "var": f"trust_j{j}",
                "task_num": 17 + j,
                "question": trust_question(name),
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": TRUST_LEVELS[0],
                    "mid_label": TRUST_LEVELS[2],
                    "max_label": TRUST_LEVELS[4],
                },
                "condition_var": f"arm_trust_j{j}",
            }
        )
    return out


TITLE = (
    "Fact-checking Brexit claims: belief in nine claims before and after a fact-check whose "
    "conclusion strength, explanation structure and source detail vary, and trust in the "
    "fact-check's sources (UK adults, Prolific, 2018 and March 2019; University of "
    "Edinburgh, fact-checks from Full Fact)"
)
LICENCE = (
    "UK Data Service ReShare record 854092: access category open, 'available to any user "
    "without the requirement for registration'; the data files and readme CC BY-SA, the survey, "
    "consent and debrief documents CC BY (record JSON export, read 17 Dec 2026)."
)


def notes(n_arms: int) -> str:
    return f"""\
Cram L and Moore A, University of Edinburgh, "Fact checking of politically contentious claims
2017-2019", UK Data Service ReShare 854092 (ESRC ES/R001901/1). Fact-checks supplied by Full Fact.

GENERATED by scripts/gen_reshare_854092.py; every judgement is in its docstring.

Prolific, UK: wave 1 2018, 09/07/2018 in an export whose date order is not stated (301), wave 2 28-30 March 2019 (517). Each person saw one of
three source conditions (no sources; names; names with a short description), then nine Brexit
claims in random order. Per claim: rate the claim 0-10, then read a fact-check whose conclusion
(conditional "depends on", qualified "Technically", plain) and explanation (basic, basic then context, context then basic) were
drawn at random for that claim, and rate it again. The named-source groups then rated how much
they trust each of the 18 sources listed.

WORDING. The survey docx word-for-word: claims, questions, source lines, trust grid; each
person's conclusion and explanation as piped (the export's embedded data). OURS: "You were first
shown this claim and asked how you would rate its truthfulness/accuracy:" and "The next screen
read:" (after rows); "You had read fact-checks of several claims about Brexit, including this
one:" (trust rows); 'Report only your rating for "<name>".' after the trust grid; the line breaks
and the space joining conclusion and explanation. Dropped: "Finally, " opening the trust grid
(sequence position).

ARMS: {n_arms} written out: 9 claim-only screens, 243 fact-check screens (claim x 3 x 3 x 3), 162
trust-row conditions (the fact-check that named the source; source-named groups only).
Conclusion codes equal the authors' C1-C3; explanation codes are read off the texts (the authors'
file mis-codes claim 2's basic-then-context text for everyone, and 3 people's claim 3).

WAVE 1: the raw wave-1 file (built here) and the authors' processed wave 1 are different
respondents; no raw wave-1 person links, and the margins differ. Wave 2 links person by person
(513 of 517). Cannot determine from source why.

OUTCOMES: before and after belief, 0-10 unlabelled; trust 1-5 (No trust .. Full trust).

PERSONA: age, gender, ethnicity (choose any; several = Mixed or Multiple), education, employment
(choose any; the 16 with several left blank), household income, ideology 1-7 liberal to
conservative, political activity. Left out: Brexit stance and Brexit importance (same domain as
the outcome).

Reproduced from the built rows, for the 513 linked wave-2 people: the authors' S, C and E codes,
age and gender, and their mean belief shift by conclusion and by source level. The source-trust
rows have no reference beyond the export: the authors' file holds none for wave 2."""


def recipe() -> dict[str, Any]:
    # Built from the coded file --prep wrote, so the recipe consumes that step's output.
    coded = pd.read_csv(RAW / DATA_FILE)
    assert len(coded) == sum(N_PEOPLE.values())
    df = raw()
    tx = texts(text_codes(df))
    arm_list = arms(tx)
    used = set()
    for col in coded.columns:
        if col.startswith("arm_"):
            used |= set(coded[col].dropna().astype(int))
    declared = {a["raw"] for a in arm_list}
    assert used <= declared, used - declared
    assert declared - used == set(), declared - used
    return {
        "study_id": STUDY_ID,
        "source": "reshare",
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "id",
        "notes": notes(len(arm_list)),
        "condition": {
            "source_var": "arm_before_k1",
            "factors": ["claim", "screen", "conclusion", "explanation", "sources"],
            "considered_and_rejected": {
                "wave": "the fielding wave (2018, March 2019), not a randomisation",
                "FL_18_DO FL_143_DO FL_164_DO": "the claims' display order within the block; "
                "each row carries one claim and names no position",
            },
            "arms": arm_list,
        },
        "outcomes": outcomes(),
        "response_recode": {i: i for i in range(11)},
        "missing_codes": [],
        "persona_map": {field: field for field in PERSONA_FIELDS},
    }


class _Dumper(yaml.SafeDumper):
    pass


def _str(dumper: yaml.SafeDumper, data: str) -> yaml.Node:
    style = "|" if "\n" in data else None
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)


_Dumper.add_representer(str, _str)


def dump() -> str:
    return yaml.dump(recipe(), Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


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
    text = dump()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
