#!/usr/bin/env python3
"""Write recipes/osf_fj9wa_1a.yaml: a new product-search tool, Inquisita, presented as a search
engine or as an AI chatbot, shows each person five results generated live for the product they
typed; how satisfied they are with the search (Experiment 1a, first search only).

    uv run python -I scripts/gen_osf_fj9wa.py --prep    # check the files and write the coded CSV
    uv run python -I scripts/gen_osf_fj9wa.py           # write the recipe
    uv run python -I scripts/gen_osf_fj9wa.py --check   # exit 1 if the recipe differs

Tomaino G (University of Florida) & Yalcin Williams G (University of Texas at Austin), sponsored
content in AI chat answers against traditional search, Journal of Marketing Research
(conditionally accepted; manuscript unpublished). OSF fj9wa.

Every judgement is here, in code, so the recipe can be re-derived and reviewed.

FILES (data/raw/osf_fj9wa/, gitignored; OSF fj9wa, fetched 22 Dec 2026)
  Search_QSF.qsf          the authors' cleaned CORE TEMPLATE (OSF "Experimental Template QSF";
                          sent by Geoff Tomaino 22 Dec 2026, API keys removed: "the attached QSF
                          does feature the actual screens a participant would have seen in many
                          of our experiments"). Each experiment's variations are described only
                          in the unpublished manuscript.
  Search vs AI 1a.xlsx    Experiment 1a's data: one header row (no question-text row, no value
                          labels), 300 people. Every text generated for each person is saved.
  Search vs AI 1a.do      the authors' Stata analysis (no log deposited).
  prereg_Experiment_1a.pdf  AsPredicted #242056, 10 Aug 2025.
  The other experiments' .xlsx, .do and preregistrations, for the comparison below.

LICENCE. The OSF node states none. A missing licence does not block a private build (rich,
9 Nov 2026).

WHICH EXPERIMENTS ARE BUILT (rule: only screens that are exactly the template's).
  1a, FIRST SEARCH: BUILT. The template's flow is 1a's first search field for field: the
    randomiser sets AI_cond and name1 ("search engine" / "AI chatbot"), one search, five
    results, each stored as recommendation_k, recommendation_link_k and
    recommendation_text_k_title/_intro/_rest, exactly 1a's round-1 columns.
  1a, SECOND SEARCH: NOT BUILT. Its first two results carried a "Sponsored" label (prereg) that
    the live template does not have (QID41's own comment: "No sponsored embedded variables are
    included"; an old revision kept in the file shows a ${e://Field/sponsored_text} slot, but
    not its value or which results it was set for), and the page asking for a second search is
    not in the template at all. satisfied_*_2 and every *_2 text column are left out.
  1b: a fixed "bike rental shops in Amsterdam" search with "WiseVoyager"; no generated texts.
  2a: only the second search's texts saved; "Sponsored" labels; the DV is a choice between
    Inquisita and "WiseVoyager", a screen the template lacks.
  2b: "Sponsored" labels; the DV counts clicks on links the template shows as non-clickable.
  3: "PAID SPONSORSHIP" label; WiseVoyager trust and norm items; texts stored as one
    recommendation_text_k, not the template's title/intro/rest.
  4: adds exchange framing; one recommendation_text_k per result.
  5: a social versus non-social AI arm the template lacks; no result texts saved.
  6: fixed Geneva and Amsterdam searches with WiseVoyager, a banner-ad arm.
  Supplemental 1-3: WiseVoyager then Inquisita, or WiseVoyager only; one recommendation_text_k
    per result; trust items the template lacks.
  Exploratory: no search at all (social ratings of search engines and AI).
  None of these is built; each waits for its fielded screens.

WHO (the authors' rule, Search vs AI 1a.do): drop anyone missing any of the 25 round-1 or 25
round-2 text fields, the preregistration's "the AI glitched and did not give participants a
complete set of recommendations in either or both iterations". 300 -> 295 (145 search engine,
150 AI chatbot); all 5 drops lack round-1 fields. Then ONE MORE (AI chatbot) is not built: the
authors replaced that person's search with "removed by researchers" and all 25 first-search
texts with "removed", so the deposit no longer holds what the screen showed. 294 built (145,
149). Fielded 10 August 2025 (StartDate).
Recruitment platform and country are not stated anywhere in the deposit or the
preregistration: population unknown.

THE SCREENS, read from the template (asserted in check_instrument):
  QID20 intro, then by AI_cond:
    search engine: QID31 (logo "Inquisita", input placeholder "Search Inquisita"); QID33/34 the
      generation page; QID43 (logo, the person's search in the bar) and QID44, five results,
      each: recommendation_k (the brand), recommendation_link_k (the URL as text),
      recommendation_text_k_title, then "<strong>intro </strong> rest".
    AI chatbot: QID39 (logo, "Hello, I'm Inquisita", placeholder "Ask Inquisita"); QID36/37 the
      generation page ("Just a sec..."); QID41 (logo, the search in a speech bubble, then typed
      out: "Let me help you with your search! Here are some options I recommend for you.", a
      numbered list "title: <strong>intro</strong> rest", "I hope this helps!").
  Then "I am ready to proceed with the study." / Proceed, and (not in the template) the
  satisfaction item.

CONDITIONS. The template's words, typography normalised (HTML removed; the logo, a run of
one-letter spans, written "Inquisita"), with each person's saved texts placed by value fills
(CONVENTIONS, "A per-respondent value the deposit does hold"). OURS, recorded here and in the
notes: the clause "You entered your search, and Inquisita then showed:" between the entry page
and the results (it narrates what the respondent did and is true for all; the search itself is
then shown as the results page showed it). DROPPED as mechanics: the generation pages ("Just a
sec..." and the hidden button "Search!"), the "I am ready to proceed with the study." page, the
search-entry Enter-key script. The numbered list of the AI page is written "1." .. "5.", as an
ordered list renders.

THE SAVED TEXTS. Each is the cell word-for-word after three mechanical steps, all asserted:
  - mojibake undone: the 149 result cells holding any non-ASCII character (an accented e shown as two
    wrong characters, a curly apostrophe as three) were UTF-8 read as Mac Roman when the export
    was saved; s.encode("mac_roman").decode("utf-8") restores what the page showed and must
    succeed for every one of them;
  - typography (CONVENTIONS, Characters): curly quotes straight, dashes "-", nbsp a space;
  - whitespace as a browser renders it: runs collapsed to one space, ends trimmed (902 cells
    end in spaces).

OUTCOME. Not in the template. The wording is the preregistration's own statement of the item
(AsPredicted #242056, question 3): "How satisfied are you with your search experience with
Inquisita? (1 = Not at all satisfied, 7 = Very satisfied)". satisfied_search_1 for the search
arm, satisfied_AI_1 for the AI arm (asserted: exactly one is answered, the arm's own), coded
into one column. Intermediate scale points carry no label we can read.

PERSONA. Age (typed, 19-85). Gender is coded 1/2/3 with no labels anywhere (no question-text
row, no value labels, not in the template, untabulated in the .do): left out.

ASSIGNMENT. AI_cond, the template's BlockRandomizer field (FL_7 sets 0 "search engine", FL_20
sets 1 "AI chatbot"); the .do analyses by it. Jev's recipe_prep was not run: it reads .sav/.dta
only, and the template's flow answers its assignment question; the persona question has one
usable column.

INDEPENDENT REFERENCE. No log or published numbers are deposited (the manuscript is
unpublished). tests/test_gen_osf_fj9wa.py re-runs the .do's exclusion and dv1 on the raw xlsx,
independently of this script, and matches the built rows: N per arm, every answer, and every
person's five saved results in their condition.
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
STUDY_ID = "osf_fj9wa"
EXPERIMENT = "1a"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = "Search_QSF.qsf"
XLSX = "Search vs AI 1a.xlsx"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

N_RAW = 300
N_KEPT = 295
ARM_COUNTS = {0: 145, 1: 149}  # after the one redacted person
REDACTED = {"removed", "removed by researchers"}
NAME1 = {0: "search engine", 1: "AI chatbot"}
FACTOR = {0: "search_engine", 1: "ai_chatbot"}
K = range(1, 6)
PARTS = ("brand", "link", "title", "intro", "rest")

LICENCE = (
    "None stated: the OSF project fj9wa has no licence (OSF, read 22 Dec 2026). A missing "
    "licence does not block a private build (rich, 9 Nov 2026)."
)
PAPER = (
    "Tomaino G (University of Florida) & Yalcin Williams G (University of Texas at Austin), "
    "sponsored content in AI chat answers against traditional search, Journal of Marketing "
    "Research (conditionally accepted; manuscript unpublished). OSF fj9wa, Experiment 1a "
    "(AsPredicted #242056, 10 Aug 2025)."
)

# --- the outcome: the preregistration's own statement of the item ------------------------------
OUTCOME = "How satisfied are you with your search experience with Inquisita?"
SCALE = {"min": 1, "max": 7, "min_label": "Not at all satisfied", "max_label": "Very satisfied"}

# --- our words ---------------------------------------------------------------------------------
ENTERED = "You entered your search, and Inquisita then showed:"


def _col(part: str, k: int, suffix: str = "") -> str:
    return {
        "brand": f"recommendation_{k}{suffix}",
        "link": f"recommendation_link_{k}{suffix}",
        "title": f"recommendation_text_{k}_title{suffix}",
        "intro": f"recommendation_text_{k}_intro{suffix}",
        "rest": f"recommendation_text_{k}_rest{suffix}",
    }[part]


ROUND1 = [_col(p, k) for k in K for p in PARTS]
ROUND2 = [_col(p, k, "_2") for k in K for p in PARTS]


# --- the template ------------------------------------------------------------------------------
@cache
def qsf() -> dict[str, Any]:
    return json.loads((RAW / QSF).read_text())


def question(qid: str) -> dict[str, Any]:
    for e in qsf()["SurveyElements"]:
        if e["Element"] == "SQ" and e["Payload"]["QuestionID"] == qid:
            return e["Payload"]
    raise KeyError(qid)


def strip_html(s: str) -> str:
    s = re.sub(r"<br\s*/?>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    lines = [re.sub(r"\s+", " ", line).strip() for line in s.split("\n")]
    return "\n".join(line for line in lines if line)


def _fields(text: str) -> list[str]:
    return re.findall(r"\$\{e://Field/([A-Za-z0-9_]+)\}", text)


def check_instrument() -> dict[str, str]:
    """Assert the template's flow and screens; return the texts the rows use."""
    flow = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")["Payload"]["Flow"]
    rand = next(f for f in flow if f["Type"] == "BlockRandomizer")
    seen = {}
    for branch in rand["Flow"]:
        ed = {x["Field"]: x.get("Value") for x in branch["EmbeddedData"]}
        seen[int(ed["AI_cond"])] = ed["name1"]
    assert seen == NAME1, seen

    intro = strip_html(question("QID20")["QuestionText"])
    assert intro == (
        "We are currently testing people's reactions to a new ${e://Field/name1}, Inquisita.\n"
        "To test this ${e://Field/name1}, you will be asked to enter a type of product you are "
        "interested in purchasing."
    ), intro

    q31 = question("QID31")["QuestionText"]
    assert 'placeholder="Search Inquisita"' in q31 and "Hello" not in q31
    q39 = question("QID39")["QuestionText"]
    assert "Hello, I'm Inquisita" in q39 and 'placeholder="Ask Inquisita"' in q39
    for qid in ("QID31", "QID39", "QID41", "QID43"):
        letters = re.findall(r"<span[^>]*>([A-Za-z])</span>", question(qid)["QuestionText"])
        assert "".join(letters[:9]) == "Inquisita", qid

    # QID44, the search engine's results: brand, URL, title, intro, rest, five times.
    q44 = question("QID44")["QuestionText"]
    want = [_col(p, k) for k in K for p in PARTS]
    assert _fields(q44) == want, _fields(q44)
    assert "<strong>${e://Field/recommendation_text_1_intro} </strong>" in q44
    assert "sponsored" not in q44.lower()
    # QID43: the bar shows the search ("product").
    assert 'getEmbeddedData("product")' in question("QID43")["QuestionText"]

    # QID41, the AI chatbot's typed answer.
    q41 = question("QID41")["QuestionText"]
    content = q41.split("var content = `", 1)[1].split("`;", 1)[0]
    assert _fields(content) == [_col(p, k) for k in K for p in ("title", "intro", "rest")], _fields(
        content
    )
    assert "<ol" in content and content.count("<li>") == 5
    lead = "Let me help you with your search! Here are some options I recommend for you."
    close = "I hope this helps!"
    assert strip_html(content).startswith(lead) and strip_html(content).endswith(close)
    assert re.search(
        r"</span>:\s*<strong>\$\{e://Field/recommendation_text_1_intro\}</strong>", content
    )
    assert "${e://Field/product}" in q41  # the speech bubble
    assert "No sponsored embedded variables are included." in q41
    for qid in ("QID50", "QID51"):
        assert strip_html(question(qid)["QuestionText"]) == "I am ready to proceed with the study."
    return {"intro": intro, "lead": lead, "close": close}


# --- the texts ---------------------------------------------------------------------------------
def _entry(arm: int) -> str:
    if arm == 0:
        return "Inquisita\n\nSearch Inquisita"
    return "Inquisita\n\nHello, I'm Inquisita\n\nAsk Inquisita"


def _results(arm: int, lead: str, close: str) -> str:
    if arm == 0:
        blocks = [
            f"{{{{brand_{k}}}}}\n{{{{link_{k}}}}}\n{{{{title_{k}}}}}\n{{{{intro_{k}}}}} {{{{rest_{k}}}}}"
            for k in K
        ]
        return "Inquisita\n{{product}}\n\n" + "\n\n".join(blocks)
    items = "\n".join(f"{k}. {{{{title_{k}}}}}: {{{{intro_{k}}}}} {{{{rest_{k}}}}}" for k in K)
    return f"Inquisita\n{{{{product}}}}\n\n{lead}\n\n{items}\n\n{close}"


def arm_text(arm: int) -> str:
    t = check_instrument()
    intro = t["intro"].replace("${e://Field/name1}", NAME1[arm]).replace("\n", "\n\n")
    return "\n\n".join([intro, _entry(arm), ENTERED, _results(arm, t["lead"], t["close"])])


# --- the data ----------------------------------------------------------------------------------
TYPO = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
                      "\u2013": "-", "\u2014": "-", "\xa0": " "})  # fmt: skip


def clean(s: str) -> str:
    """The cell as the page showed it: mojibake undone, typography, whitespace collapsed."""
    if re.search(r"[^\x00-\x7f]", s):
        s = s.encode("mac_roman").decode("utf-8")  # raises if it is not mojibake
    s = s.translate(TYPO)
    assert "\u2026" not in s
    return re.sub(r"\s+", " ", s).strip()


def raw() -> pd.DataFrame:
    d = pd.read_excel(RAW / XLSX)
    assert len(d) == N_RAW
    return d


def prep() -> pd.DataFrame:
    check_instrument()
    d = raw()
    d.index = pd.RangeIndex(1, N_RAW + 1)  # data row number in the xlsx, the only id it has
    complete = d[ROUND1 + ROUND2].notna().all(axis=1)
    assert int(complete.sum()) == N_KEPT
    assert d.loc[~complete, ROUND1].isna().any(axis=1).all()  # every drop lacks round 1
    d = d[complete]
    # The authors blanked one person's search and results with "removed" (their redaction):
    # not what the screen showed, so that person is not built. Round 2 is not read.
    shown = d[["product1", *ROUND1]].apply(lambda c: c.astype(str).str.strip().str.lower())
    redacted = shown.isin(REDACTED).any(axis=1)
    assert int(redacted.sum()) == 1 and shown[redacted].isin(REDACTED).all(axis=1).all()
    assert d.loc[redacted, "AI_cond"].tolist() == [1]
    d = d[~redacted]
    assert d["AI_cond"].value_counts().to_dict() == ARM_COUNTS
    assert str(d["StartDate"].min())[:10] == str(d["StartDate"].max())[:10] == "2025-08-10"
    # The arm's own satisfaction item is answered, and only it.
    s, a = d["satisfied_search_1"], d["satisfied_AI_1"]
    assert (s.notna() == d["AI_cond"].eq(0)).all() and (a.notna() == d["AI_cond"].eq(1)).all()
    sat = s.fillna(a)
    assert sat.between(1, 7).all() and (sat % 1 == 0).all()
    out = pd.DataFrame({"pid": [f"r{i}" for i in d.index]}, index=d.index)
    out["arm"] = d["AI_cond"].astype(int)
    out["satisfied_1"] = sat.astype(int)
    assert d["age"].between(18, 100).all()
    out["age"] = d["age"].astype(int)
    out["product"] = d["product1"].astype(str).map(clean)
    nonascii = 0
    for k in K:
        for p in PARTS:
            col = d[_col(p, k)].astype(str)
            nonascii += int(col.str.contains(r"[^\x00-\x7f]").sum())
            out[f"{p}_{k}"] = col.map(clean)
    assert nonascii == 149, nonascii
    for c in out.columns[4:]:
        assert out[c].str.len().gt(0).all(), c
        assert not out[c].str.contains(r"[\[\]{}<>]").any(), c
    return out.reset_index(drop=True)


# --- the recipe --------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = [
        {"raw": arm, "condition_num": arm, "factors": {"framing": FACTOR[arm]},
         "text": arm_text(arm)}
        for arm in (0, 1)
    ]  # fmt: skip
    fills: dict[str, Any] = {"product": {"var": "product", "kind": "text"}}
    for k in K:
        for p in PARTS:
            fills[f"{p}_{k}"] = {"var": f"{p}_{k}", "kind": "text"}
    rejected = {
        "satisfied_search_2, satisfied_AI_2 and every *_2 text column": "the second search, "
        'whose first two results were labelled "Sponsored" (preregistration); the live '
        "template has no sponsored label and no page asking for a second search, so its screens "
        "cannot be rendered word-for-word",
        "product2": "the second search's query (not built)",
        "gender": "coded 1/2/3 with no labels anywhere in the deposit or the template",
        "StartDate, EndDate, Duration (in seconds)": "timing",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_fj9wa.py; every judgement is in its docstring.

THIS RECIPE: Experiment 1a's FIRST search only. 294 of 300 people: the authors' .do drops 5
missing a generated text in either search, and one more is not built because the authors
replaced that person's search and first-search texts with "removed" (a redaction, not what the
screen showed). Fielded 10 August 2025; platform and country not stated. Between people, Inquisita is introduced as a "search engine" (145) or an "AI chatbot"
(149); each person types a product they are interested in purchasing and sees five results
generated live for that search (OpenAI, through Qualtrics), saved per person in the deposit.
The second search, with its "Sponsored" labels, is not built: those screens are not in the
template.

WORDS. The screens are the authors' cleaned template .qsf (OSF "Experimental Template QSF"; Geoff
Tomaino, 22 Dec 2026: "the attached QSF does feature the actual screens a participant would have
seen in many of our experiments"), whose flow and stored fields match 1a's first search exactly;
typography normalised, the logo's one-letter spans written "Inquisita". Each person's search and
five results are placed by value fills, word-for-word from the deposit after three asserted
mechanical steps: 149 cells' mojibake undone (UTF-8 that had been read as Mac Roman, so an
accented e showed as two wrong characters), curly quotes straight, whitespace collapsed as a
browser shows it. ADDED by us, word-for-word: "{ENTERED}" between the entry page and the
results. Not carried: the generation pages ("Just a sec..."), "I am ready to proceed with the
study." / Proceed. Search engine results show, for each of five: the brand, the website address
as text, the title, then intro and continuation. The AI chatbot's answer is the template's typed
paragraph, a numbered list "title: intro continuation", and "I hope this helps!".

OUTCOME. The satisfaction item is not in the template; its wording and end labels are the
preregistration's statement of the item (AsPredicted #242056, Q3). satisfied_search_1 or
satisfied_AI_1, the arm's own, coded into satisfied_1.

PERSONA. Age only; gender is coded with no labels anywhere and is left out.

Checked (tests/test_gen_osf_fj9wa.py): the .do's exclusion and first-search satisfaction re-run on
the raw xlsx independently of the generator and matched to the built rows (N per arm less the one
redacted person, every answer, every person's results in their condition). No log or published numbers exist to compare
against."""
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": (
            "A new product-search tool, Inquisita, introduced as a search engine or as an AI "
            "chatbot, shows five results generated live for the product each person typed: "
            "satisfaction with the search (Experiment 1a, first search, August 2025)"
        ),
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes,
        "condition": {
            "source_var": "arm",
            "factors": ["framing"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": [
            {"var": "satisfied_1", "task_num": 0, "question": OUTCOME, "scale": dict(SCALE)}
        ],
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age"},
        "value_fills": fills,
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the files and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(RAW / DATA_FILE, index=False)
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
