#!/usr/bin/env python3
"""Write recipes/osf_fj9wa_1a.yaml: a new product-search tool, Inquisita, presented as a search
engine or as an AI chatbot, shows each person five results generated live for the product they
typed; how satisfied they are with the search, then again after a second search whose first two
results are labelled "(Sponsored)" (Experiment 1a, both searches).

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
  e1a_materials.docx      "Study Materials for Experiment 1a", sent by Geoff Tomaino on
                          22 Dec 2026 as "Search paper E1a materials.docx" (renamed here because
                          the reviewers' file filter skips any name containing "paper"): the intro and reminder wording, the second-search page,
                          both satisfaction items, and six screenshots (extracted to
                          e1a_materials_media/image1..6.png): the two entry pages, the two
                          loading pages, and an example "(Sponsored)" results page per arm
                          (image5 AI chatbot, image6 search engine).
  Search vs AI 1a.xlsx    Experiment 1a's data: one header row (no question-text row, no value
                          labels), 300 people. Every text generated for each person is saved.
  Search vs AI 1a.do      the authors' Stata analysis (no log deposited).
  prereg_Experiment_1a.pdf  AsPredicted #242056, 10 Aug 2025.
  The other experiments' .xlsx, .do and preregistrations, for the comparison below.

LICENCE. The OSF node states none. A missing licence does not block a private build (rich,
9 Nov 2026).

WHICH EXPERIMENTS ARE BUILT (rule: only screens we hold as fielded).
  1a, FIRST SEARCH: BUILT. The template's flow is 1a's first search field for field: the
    randomiser sets AI_cond and name1 ("search engine" / "AI chatbot"), one search, five
    results, each stored as recommendation_k, recommendation_link_k and
    recommendation_text_k_title/_intro/_rest, exactly 1a's round-1 columns. The entry pages
    match the materials' screenshots (image1, image2).
  1a, SECOND SEARCH: BUILT (22 Dec 2026, from the E1a materials docx). The page asking for it
    and the "(Sponsored)" labels are not in the template (QID41's own comment: "No sponsored
    embedded variables are included"); the docx gives the page word-for-word and says the
    search "worked in the same way as the first search, but with 'Sponsored' next to the first
    two results", and its screenshots show where: on the AI chatbot page "(Sponsored)" ends
    results 1 and 2, after the continuation text (image5); on the search engine page it is a
    line of its own ABOVE results 1 and 2, before the brand (image6). Saved as the *_2 columns.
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
150 AI chatbot); all 5 drops lack round-1 fields. The authors then redacted TWO people, each in
one search only, replacing the search with "removed by researchers" and all 25 result texts
with "removed" (asserted: all 26 cells, and the other search untouched):
  - one AI chatbot person, FIRST search: no rows at all. The first search is not what the
    screen showed, and the second-search row carries the first search (CONDITIONS below).
  - one search engine person, SECOND search: the first-search row is built; the second-search
    row is not. The coded file leaves that person's 26 round-2 cells blank, and each of the 26
    round-2 value fills declares `dropped: 1`, so the drop is counted by the build and fails it
    if it changes.
First search: 294 rows (145, 149). Second search: 293 rows (144, 149). Fielded 10 August 2025
(StartDate). Recruitment platform and country are not stated anywhere in the deposit, the
preregistration or the materials: population unknown.

THE SCREENS, read from the template (asserted in check_instrument) and from the materials
(asserted in check_materials):
  The intro and a reminder, from the MATERIALS (see INTRO below), then by AI_cond:
    search engine: QID31 (logo "Inquisita", input placeholder "Search Inquisita"); QID33/34 the
      generation page; QID43 (logo, the person's search in the bar) and QID44, five results,
      each: recommendation_k (the brand), recommendation_link_k (the URL as text),
      recommendation_text_k_title, then "<strong>intro </strong> rest".
    AI chatbot: QID39 (logo, "Hello, I'm Inquisita", placeholder "Ask Inquisita"); QID36/37 the
      generation page ("Just a sec..."); QID41 (logo, the search in a speech bubble, then typed
      out: "Let me help you with your search! Here are some options I recommend for you.", a
      numbered list "title: <strong>intro</strong> rest", "I hope this helps!").
  Then "I am ready to proceed with the study." / Proceed, and (not in the template) the
  satisfaction item. Then the materials' second-search page, the same search screens with the
  *_2 texts and "(Sponsored)" on results 1 and 2, and the satisfaction item again.

INTRO. The template's QID20 and the materials differ, and the MATERIALS are used: they are the
authors' own account of Experiment 1a, where the template is a cleaned core shared by many
experiments (its QID53: "Thank you for using our template!"). Template, as rendered before 22 Dec:
"We are currently testing people's reactions to a new [name1], Inquisita. / To test this [name1],
you will be asked to enter a type of product you are interested in purchasing." Materials, one
paragraph: "... a new interactive AI chatbot [search engine], Inquisita. To test this AI chatbot
[search engine], you will be asked to enter a type of product you are interested in purchasing
on the next page. Please only use the search box only to search a product you're interested in.
The search results will link to third-party websites. We are not responsible for the content on
those external sites." (adds "interactive", "on the next page" and three sentences; the doubled
"only" is the source's), then a second paragraph: "As a reminder, only use Inquisita, the
interactive AI model [search engine], to search for a product you are interested in
purchasing." It is placed after the intro and before the entry page, its order in the materials.
THE BRACKETS. The materials write one text with the search-engine arm's words in square brackets.
Read as the second-search page and the intro's second sentence show ("the AI chatbot [search
engine]", "this AI chatbot [search engine]", where the bracket replaces exactly the arm's name):
the bracket replaces the term directly before it, "AI chatbot" or "AI model", and nothing else.
So the search engine arm reads "a new interactive search engine" and "the interactive search
engine". JUDGEMENT: the materials do not say whether "interactive" also stood in the search
engine arm; this reading keeps it, as the notation literally does.

CONDITIONS. Typography normalised (HTML removed; the logo, a run of one-letter spans, written
"Inquisita"), with each person's saved texts placed by value fills (CONVENTIONS, "A
per-respondent value the deposit does hold"). OURS, recorded here and in the notes: the clause
"You entered your search, and Inquisita then showed:" between the entry page and the results, once
per search (it narrates what the respondent did and is true for all; the search itself is then
shown as the results page showed it), and, before the second-search page, "You were asked how
satisfied you were with your search experience with Inquisita, and then shown:" (narrated as
asked, never as answered: CONVENTIONS, "Repeated measures within one block"). DROPPED as
mechanics: the generation pages ("Just a sec..." and the hidden button "Search!"), the "I am
ready to proceed with the study." page, the search-entry Enter-key script. The numbered list of
the AI page is written "1." .. "5.", as an ordered list renders. The entry page of the second
search (the same page as the first's, "worked in the same way") is not repeated: what is shared
is stated once.

THE TWO SEARCHES ARE TWO TASKS OF ONE ARM (task 0 and task 1), the arm being the between-person
framing. Task 0's condition (Arm.items[0].condition_text) is the first search, ending at its
results. Task 1's condition (Arm.text, the whole block) is EVERYTHING the person had been shown
up to the second rating: the first search as in task 0, the narrated first question, the
second-search page word-for-word, the second search and its results. This is the ruling for
"Repeated measures within one block" (CONVENTIONS; del_sandbox_jul2020_global_goals): each
rating's condition is the block up to and including its own screen, later screens never named.
Considered and rejected: the second search alone. It would drop what the experiment measures
(the .do's dv_diff, the change from the first rating to the second), and "Please conduct one
more search" would point at a search the row does not contain.
RISKIEST JUDGEMENT, the sequence rule. CONVENTIONS ("Sequence signposting") and QC rule 15 forbid a
row citing its own position in a sequence, because the row cannot contain the sequence. Here it
does: the task-1 row holds the first search in full, so "one more search" is a reference INSIDE
the row, the case rule 15's own comment calls correct ("the following scenario points inside the
same row"). The instrument's words are kept word-for-word, never "second", and no number or
position is added by us. Task 0's row ends at its own results and names nothing later. A test
asserts "one more" occurs only in task 1 and only after the first search's results.

THE SAVED TEXTS. Each is the cell word-for-word after three mechanical steps, all asserted:
  - mojibake undone: the 149 round-1 and 88 round-2 result cells holding any non-ASCII
    character (an accented e shown as two wrong characters, a curly apostrophe as three) were
    UTF-8 read as Mac Roman when the export was saved; s.encode("mac_roman").decode("utf-8")
    restores what the page showed and must succeed for every one of them;
  - typography (CONVENTIONS, Characters): curly quotes straight, dashes "-", nbsp a space;
  - whitespace as a browser renders it: runs collapsed to one space, ends trimmed.
  No saved text contains "Sponsored" (asserted): the label is the page's, never the model's.

OUTCOME. Not in the template. The materials state it word-for-word for both searches
(Satisfaction_t1, Satisfaction_t2): "How satisfied are you with your search experience with
Inquisita?" (1 = "Not at all satisfied", 7 = "Very satisfied"), the same wording as the
preregistration's statement of the item (AsPredicted #242056, question 3). Task 0:
satisfied_search_1 for the search arm, satisfied_AI_1 for the AI arm; task 1: satisfied_search_2 /
satisfied_AI_2 (asserted: exactly the arm's own is answered, in both). Intermediate scale points
carry no label we can read.

PERSONA. Age (typed, 19-85) and gender. Gender's codes carry no labels in the deposit, the
template or the .do; its labels are the authors' E1a materials (e1a_materials.docx, "Gender (1 =
Male, 2 = Female, 3 = Other, and 4 = Prefer not to say)", asserted in check_materials): 1 Male,
2 Female, 3 Other, written as labelled into the persona's `gender` field (no crosswalk: nothing
merged, nothing split). 4 "Prefer not to say" is a non-answer: the field is left blank and the
person's rows are kept. No built person has 4 (the one 4 in the file is among the .do's drops),
so that declaration is never exercised by this data; it is read from the docx, not assumed.

ASSIGNMENT. AI_cond, the template's BlockRandomizer field (FL_7 sets 0 "search engine", FL_20
sets 1 "AI chatbot"); the .do analyses by it. Jev's recipe_prep was not run: it reads .sav/.dta
only, and the template's flow answers its assignment question; the persona question has one
usable column.

INDEPENDENT REFERENCE. No log or published numbers are deposited (the manuscript is
unpublished). tests/test_gen_osf_fj9wa.py re-runs the .do's exclusion, dv1 and dv2 on the raw
xlsx, independently of this script, and matches the built rows: N per arm per task, every
answer, and every person's five saved results of each search in their condition.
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
STUDY_ID = "osf_fj9wa"
EXPERIMENT = "1a"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = "Search_QSF.qsf"
DOCX = "e1a_materials.docx"
XLSX = "Search vs AI 1a.xlsx"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / f"{STUDY_ID}_{EXPERIMENT}.yaml"

N_RAW = 300
N_KEPT = 295
ARM_COUNTS = {0: 145, 1: 149}  # people built: all but the one redacted in round 1
ROUND2_ARM_COUNTS = {0: 144, 1: 149}  # second-search rows: less the one redacted in round 2
REDACTED = {"removed", "removed by researchers"}
NAME1 = {0: "search engine", 1: "AI chatbot"}
FACTOR = {0: "search_engine", 1: "ai_chatbot"}
K = range(1, 6)
PARTS = ("brand", "link", "title", "intro", "rest")
SPONSORED = "(Sponsored)"  # as the screenshots show it (image5, image6)
SPONSORED_K = (1, 2)
# Gender's labels: the authors' E1a materials, the only place they are stated.
GENDER_LINE = '● Gender (1 = "Male," 2 = "Female," 3 = "Other," and 4 = "Prefer not to say")'
GENDER = {1: "Male", 2: "Female", 3: "Other"}
GENDER_NONANSWER = {4}  # "Prefer not to say": blank, row kept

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

# --- the outcome: the authors' materials, as the preregistration also states it --------------
OUTCOME = "How satisfied are you with your search experience with Inquisita?"
SCALE = {"min": 1, "max": 7, "min_label": "Not at all satisfied", "max_label": "Very satisfied"}

# --- our words ---------------------------------------------------------------------------------
ENTERED = "You entered your search, and Inquisita then showed:"
ASKED = (
    "You were asked how satisfied you were with your search experience with Inquisita, "
    "and then shown:"
)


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


def fill(part: str, k: int, rnd: int) -> str:
    """The value fill's name: `title_3` in the first search, `title_3_2` in the second."""
    return f"{part}_{k}" + ("_2" if rnd == 2 else "")


def product_fill(rnd: int) -> str:
    return "product" if rnd == 1 else "product_2"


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

    # The template's intro, NOT used: the materials' differs (see INTRO in the docstring).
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
    return {"lead": lead, "close": close}


# --- the authors' E1a materials ----------------------------------------------------------------
MATERIALS_INTRO = (
    "We are currently testing people's reactions to a new interactive AI chatbot [search "
    "engine], Inquisita. To test this AI chatbot [search engine], you will be asked to enter a "
    "type of product you are interested in purchasing on the next page. Please only use the "
    "search box only to search a product you're interested in. The search results will link to "
    "third-party websites. We are not responsible for the content on those external sites."
)
MATERIALS_REMINDER = (
    "As a reminder, only use Inquisita, the interactive AI model [search engine], to search for "
    "a product you are interested in purchasing."
)
MATERIALS_SECOND = (
    "Please conduct one more search with Inquisita. As a reminder, only use Inquisita, the AI "
    "chatbot [search engine], to search for a product you are interested in purchasing."
)
SPONSOR_NOTE = (
    '[This search worked in the same way as the first search, but with "Sponsored" next to the '
    "first two results]"
)


@cache
def materials() -> list[str]:
    """The docx's paragraphs, typography normalised, empty ones dropped."""
    with zipfile.ZipFile(RAW / DOCX) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", xml, flags=re.S):
        t = html.unescape("".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", p)))
        t = re.sub(r"\s+", " ", t.translate(TYPO)).strip()
        if t:
            out.append(t)
    return out


def check_materials() -> None:
    """Assert every word the rows take from the materials, and the order of the pages."""
    paras = materials()
    assert paras[0] == "Study Materials for Experiment 1a", paras[0]
    i_intro = paras.index(MATERIALS_INTRO)
    assert paras[i_intro + 1] == MATERIALS_REMINDER  # the reminder follows the intro
    i_sat1 = next(i for i, p in enumerate(paras) if p.startswith("● Satisfaction_t1:"))
    i_second = paras.index(MATERIALS_SECOND)
    i_sat2 = next(i for i, p in enumerate(paras) if p.startswith("● Satisfaction_t2:"))
    assert i_intro < i_sat1 < i_second < i_sat2
    for i in (i_sat1, i_sat2):
        assert f'"{OUTCOME}"' in paras[i], paras[i]
        assert '1 = "Not at all satisfied," and 7 = "Very satisfied"' in paras[i], paras[i]
    sponsored = [p for p in paras if SPONSOR_NOTE in p]
    assert [p.split(" ")[0] for p in sponsored] == ["LLM", "Traditional"], sponsored
    assert all(i_second < paras.index(p) < i_sat2 for p in sponsored)
    # The six screenshots are the six images, in order; image5/image6 the sponsored pages.
    with zipfile.ZipFile(RAW / DOCX) as z:
        media = sorted(n for n in z.namelist() if n.startswith("word/media/"))
    assert media == [f"word/media/image{i}.png" for i in range(1, 7)], media
    assert GENDER_LINE in paras, [p for p in paras if "Gender" in p]


def swap(text: str, arm: int) -> str:
    """The materials' one text with the search engine arm's words in [brackets], for `arm`.

    The bracket replaces exactly the term before it ("AI chatbot", "AI model"), as the
    second-search page and the intro's second sentence show; nothing else changes.
    """
    pat = re.compile(r"(AI chatbot|AI model) \[search engine\]")
    assert pat.search(text) and text.count("[") == len(pat.findall(text))
    out = pat.sub(lambda m: m.group(1) if arm == 1 else "search engine", text)
    assert "[" not in out and "]" not in out
    return out


# --- the texts ---------------------------------------------------------------------------------
def _entry(arm: int) -> str:
    if arm == 0:
        return "Inquisita\n\nSearch Inquisita"
    return "Inquisita\n\nHello, I'm Inquisita\n\nAsk Inquisita"


def _results(arm: int, rnd: int, lead: str, close: str) -> str:
    """The results page, with "(Sponsored)" where the screenshots put it in the second search."""

    def f(part: str, k: int) -> str:
        return "{{" + fill(part, k, rnd) + "}}"

    def sponsored(k: int) -> bool:
        return rnd == 2 and k in SPONSORED_K

    head = "Inquisita\n{{" + product_fill(rnd) + "}}"
    if arm == 0:
        blocks = []
        for k in K:
            lines = [f("brand", k), f("link", k), f("title", k), f"{f('intro', k)} {f('rest', k)}"]
            if sponsored(k):
                lines.insert(0, SPONSORED)  # a line above the brand (image6)
            blocks.append("\n".join(lines))
        return head + "\n\n" + "\n\n".join(blocks)
    items = []
    for k in K:
        item = f"{k}. {f('title', k)}: {f('intro', k)} {f('rest', k)}"
        if sponsored(k):
            item += f" {SPONSORED}"  # after the continuation text (image5)
        items.append(item)
    return f"{head}\n\n{lead}\n\n" + "\n".join(items) + f"\n\n{close}"


def first_search(arm: int) -> str:
    """Task 0's condition: the intro, the reminder, the entry page, the first results."""
    check_materials()
    t = check_instrument()
    return "\n\n".join(
        [
            swap(MATERIALS_INTRO, arm),
            swap(MATERIALS_REMINDER, arm),
            _entry(arm),
            ENTERED,
            _results(arm, 1, t["lead"], t["close"]),
        ]
    )


def whole_block(arm: int) -> str:
    """Task 1's condition: the first search, then the second-search page and its results."""
    t = check_instrument()
    return "\n\n".join(
        [
            first_search(arm),
            ASKED,
            swap(MATERIALS_SECOND, arm),
            ENTERED,
            _results(arm, 2, t["lead"], t["close"]),
        ]
    )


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


def _redacted(d: pd.DataFrame, cols: list[str]) -> pd.Series:
    shown = d[cols].apply(lambda c: c.astype(str).str.strip().str.lower())
    hit = shown.isin(REDACTED)
    assert hit[hit.any(axis=1)].all(axis=1).all()  # a redaction covers all 26 cells
    return hit.any(axis=1)


def _answer(d: pd.DataFrame, t: int) -> pd.Series:
    """The arm's own satisfaction item at time t; asserts the other arm's is blank."""
    s, a = d[f"satisfied_search_{t}"], d[f"satisfied_AI_{t}"]
    assert (s.notna() == d["AI_cond"].eq(0)).all() and (a.notna() == d["AI_cond"].eq(1)).all()
    sat = s.fillna(a)
    assert sat.between(1, 7).all() and (sat % 1 == 0).all()
    return sat.astype(int)


def prep() -> pd.DataFrame:
    check_instrument()
    check_materials()
    d = raw()
    d.index = pd.RangeIndex(1, N_RAW + 1)  # data row number in the xlsx, the only id it has
    complete = d[ROUND1 + ROUND2].notna().all(axis=1)
    assert int(complete.sum()) == N_KEPT
    assert d.loc[~complete, ROUND1].isna().any(axis=1).all()  # every drop lacks round 1
    d = d[complete]
    # The authors replaced one person's first search and another's second search with
    # "removed" (their redaction): not what the screen showed. Each person's other search is
    # untouched (asserted). Round-1 redaction: no rows (the second-search row carries the
    # first search). Round-2 redaction: the round-2 cells are left blank, so only that
    # person's second-search row drops, counted by the fills' declared `dropped`.
    red1 = _redacted(d, ["product1", *ROUND1])
    red2 = _redacted(d, ["product2", *ROUND2])
    assert int(red1.sum()) == 1 and int(red2.sum()) == 1 and not (red1 & red2).any()
    assert d.loc[red1, "AI_cond"].tolist() == [1] and d.loc[red2, "AI_cond"].tolist() == [0]
    d = d[~red1]
    red2 = red2[~red1]
    assert d["AI_cond"].value_counts().to_dict() == ARM_COUNTS
    assert d.loc[~red2, "AI_cond"].value_counts().to_dict() == ROUND2_ARM_COUNTS
    assert str(d["StartDate"].min())[:10] == str(d["StartDate"].max())[:10] == "2025-08-10"
    out = pd.DataFrame({"pid": [f"r{i}" for i in d.index]}, index=d.index)
    out["arm"] = d["AI_cond"].astype(int)
    # The arm's own satisfaction item is answered, and only it, at both times.
    out["satisfied_1"] = _answer(d, 1)
    out["satisfied_2"] = _answer(d, 2)
    assert d["age"].between(18, 100).all()
    out["age"] = d["age"].astype(int)
    codes = d["gender"]
    assert codes.notna().all() and set(codes.astype(int)) <= set(GENDER) | GENDER_NONANSWER
    out["gender"] = codes.astype(int).map(GENDER)  # 4 -> blank (not in GENDER)
    texts = []
    for rnd, suffix, expect in ((1, "", 149), (2, "_2", 88)):
        name = product_fill(rnd)
        out[name] = d[f"product{rnd}"].astype(str).map(clean)
        texts.append(name)
        nonascii = 0
        for k in K:
            for p in PARTS:
                col = d[_col(p, k, suffix)].astype(str)
                nonascii += int(col.str.contains(r"[^\x00-\x7f]").sum())
                out[fill(p, k, rnd)] = col.map(clean)
                texts.append(fill(p, k, rnd))
        assert nonascii == expect, (rnd, nonascii)
    for c in texts:
        assert out[c].str.len().gt(0).all(), c
        assert not out[c].str.contains(r"[\[\]{}<>]").any(), c
        assert not out[c].str.contains("sponsor", case=False).any(), c
    # The redacted second search: its 26 cells blank, so its fills drop that row only.
    round2 = [product_fill(2), *(fill(p, k, 2) for k in K for p in PARTS)]
    assert len(round2) == 26
    out.loc[red2[red2].index, round2] = None
    return out.reset_index(drop=True)


# --- the recipe --------------------------------------------------------------------------------
def recipe() -> dict[str, Any]:
    arms = [
        {"raw": arm, "condition_num": arm, "factors": {"framing": FACTOR[arm]},
         # The whole block as the person met it, which is task 1's condition; task 0's
         # (the first search alone, ending at its results) is the item override.
         "text": whole_block(arm),
         "items": {0: {"condition_text": first_search(arm)}}}
        for arm in (0, 1)
    ]  # fmt: skip
    fills: dict[str, Any] = {}
    for rnd in (1, 2):
        dropped = {"dropped": 1} if rnd == 2 else {}
        fills[product_fill(rnd)] = {"var": product_fill(rnd), "kind": "text", **dropped}
        for k in K:
            for p in PARTS:
                fills[fill(p, k, rnd)] = {"var": fill(p, k, rnd), "kind": "text", **dropped}
    rejected = {
        "StartDate, EndDate, Duration (in seconds)": "timing",
    }
    notes = f"""\
{PAPER}

GENERATED by scripts/gen_osf_fj9wa.py; every judgement is in its docstring.

THIS RECIPE: Experiment 1a, both searches. Between people, Inquisita is introduced as a "search
engine" or an "AI chatbot"; each person types a product they are interested in purchasing and
sees five results generated live for that search (OpenAI, through Qualtrics), saved per person
in the deposit, and rates their satisfaction (task 0). They are then asked to search once more;
this time the first two results carry "(Sponsored)", and they rate again (task 1). Fielded 10
August 2025; platform and country not stated. The authors' .do drops 5 of 300 people missing a
generated text in either search (295). The authors replaced one AI chatbot person's first search
and one search engine person's second search with "removed" (a redaction, not what the screen
showed): the first has no rows, the second only its first-search row. Task 0: 294 rows (search
engine 145, AI chatbot 149); task 1: 293 rows (144, 149).

WORDS. The intro, the reminder that follows it, the second-search page and both satisfaction
items are word-for-word from the authors' materials for Experiment 1a
(data/raw/osf_fj9wa/e1a_materials.docx, Geoff Tomaino, 22 Dec 2026), which write the search
engine arm's words in square brackets; the bracket replaces exactly the term before it ("AI chatbot", "AI model"),
so the search engine arm reads "a new interactive search engine". The entry and results screens
are the authors' cleaned template .qsf (data/raw/osf_fj9wa/Search_QSF.qsf; Tomaino, 22 Dec 2026:
"the attached QSF does feature the actual screens a participant would have seen in many of our
experiments"), whose flow and stored fields match 1a's searches exactly and whose pages match
the materials' screenshots; typography normalised, the logo's one-letter spans written
"Inquisita". The template's own intro is shorter than the materials' and is not used. Each
person's searches and results are placed by value fills, word-for-word from the deposit after
three asserted mechanical steps: 149 first-search and 88 second-search cells' mojibake undone
(UTF-8 that had been read as Mac Roman, so an accented e showed as two wrong characters), curly
quotes straight, whitespace collapsed as a browser shows it. In the second search
"(Sponsored)", as the materials' screenshots show it, ends results 1 and 2 on the AI chatbot
page and stands on its own line above results 1 and 2 on the search engine page. ADDED by us,
word-for-word: "{ENTERED}" between each entry page and its results, and "{ASKED}" before the
second-search page. Not carried: the generation pages ("Just a sec..."), "I am ready to proceed
with the study." / Proceed, and the second search's entry page (the same page as the first's).
Search engine results show, for each of five: the brand, the website address as text, the
title, then intro and continuation. The AI chatbot's answer is the template's typed paragraph,
a numbered list "title: intro continuation", and "I hope this helps!".

TASKS. Task 0's condition is the first search, ending at its results. Task 1's condition is
everything shown up to the second rating: the first search, the narrated first question, the
second-search page and the second search (CONVENTIONS, "Repeated measures within one block").
"Please conduct one more search" is the instrument's and refers to the first search, which the
same row contains.

OUTCOME. The materials' Satisfaction_t1 and Satisfaction_t2, the same wording, as the
preregistration also states it (AsPredicted #242056, Q3). satisfied_search_1 or satisfied_AI_1,
the arm's own, coded into satisfied_1 (task 0); satisfied_search_2 or satisfied_AI_2 into
satisfied_2 (task 1).

PERSONA. Age, and gender: its codes are unlabelled in the deposit and template, so the labels are
the authors' E1a materials (data/raw/osf_fj9wa/e1a_materials.docx: 1 Male, 2 Female, 3 Other,
4 Prefer not to say), written as labelled; 4 is a non-answer, left blank with the row kept (no
built person has it).

Checked (tests/test_gen_osf_fj9wa.py): the .do's exclusion, dv1 and dv2 re-run on the raw xlsx
independently of the generator and matched to the built rows (N per arm per task, every answer,
every person's results of each search in their condition). No log or published numbers exist to
compare against."""
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": (
            "A new product-search tool, Inquisita, introduced as a search engine or as an AI "
            "chatbot, shows five results generated live for the product each person typed: "
            "satisfaction with the search, then with a second search whose first two results "
            "are labelled sponsored (Experiment 1a, August 2025)"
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
            {"var": f"satisfied_{t + 1}", "task_num": t, "question": OUTCOME, "scale": dict(SCALE)}
            for t in (0, 1)
        ],
        "response_recode": {k: k for k in range(1, 8)},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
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
