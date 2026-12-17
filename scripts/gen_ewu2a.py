#!/usr/bin/env python3
"""Write recipes/images/ewu2a_risk.yaml and ewu2a_test.yaml: a made-up personal cancer
risk (20% or 6%, with a risk bar) and a screening test that does not save lives,
described with or without its harms.

Scherer, TESS3 204, "Interest in Cancer Screening Tests That Lack Benefits: The Role of
Cancer Worry, Perceived Cancer Risk, and Perceived Test Risk". OSF ewu2a: the child
node en73z ("Data and Materials") holds Scherer712.zip (the data, `TESS 204
Scherer_Client.sav`; GfK's methodology note; the response-rate report; the fielded
questionnaire `TESS3 204 Scherer_QNR_V6_final.docx`, "Q" below) and
Scherer712reweighted.zip (a second .sav of 2,027 people, "the reweighted file"); the
child node mganz holds the proposal (Scherer712.pdf).

GfK KnowledgePanel, US adults aged 40 to 70 (every PPAGE in the file lies in 40-70),
fielded 25 March to 11 April 2016 (Q's header and the response-rate report). 2,171
qualified completes, all in the main file, all built. The risk feedback was made up
and every respondent was debriefed and typed a sentence saying so (Q, "Debriefing").

Every judgement is here, in code, so the recipes can be re-derived and reviewed:

* DESIGN. The preload XTESS204 (1 High Risk/Present, 2 High Risk/Absent, 3 Low
  Risk/Present, 4 Low Risk/Absent, 5 Control; 435 / 433 / 448 / 429 / 426). Arms 1-4
  were told their lifetime risk of breast (women) or prostate (men) cancer was 20%
  ("above average") or 6% ("below average"), with a risk bar; "Present" arms were
  also told the harms of the screening test. The control was told no risk and no
  harms. Which cancer a respondent heard about follows their recorded sex, PPGENDER
  (1 male: prostate; 2 female: breast), not a draw, so each arm is keyed on BOTH
  XTESS204 and PPGENDER (`raw_values`) and the factor `cancer` says which banner and
  which words were shown. It is not a manipulation.
* TWO RECIPES, because the condition changes half way. Q5 (perceived risk) and Q6
  (worry) were asked after the risk screen and BEFORE the test was described, so
  for them the test text had not happened yet, and "Present" and "Absent" had seen
  the same thing: `ewu2a_risk` has five arms (high and low, for each cancer, and the
  control). Q9, Q10, Q13, Q14 and Q15 came after the test's description: `ewu2a_test`
  has ten (XTESS204 x cancer).
* PICTURES. Four, all embedded in Q itself, the fielded questionnaire, so these are
  the study's own files rather than a researcher's draft (word/media/image1-4.png,
  copied byte for byte by --prep). Which is which is read from Q's own layout and
  asserted from the document XML: image1 sits directly under "[IF PPGENDER = 1
  (MALE) DISPLAY THE "PROSTATE BANNER" AT THE TOP OF THE SCREEN]", image2 under the
  "BREAST CANCER BANNER" directive, image3 under "[Scripter: if XTESS204=1 or
  XTESS204=2, show graph 1 BELOW THE DISPLAY1]" and image4 under the low-risk
  directive "[Scripter: if X TESS204=3 or XTESS204=4, BELOW THE DISPLAY1]" (that
  directive's missing "show graph 2" is Q's). The banners carry their words
  ("Prostate Cancer Risk Assessment Tool"), transcribed in `text_in_image`; the two
  bars carry "HIGH", "AVERAGE", "LOW" and "YOUR RISK", and differ only in where the
  marker sits, which only the picture says. QC rules 1 and 5 compare words AND
  images (docs/CONVENTIONS.md, Image conditions).
* CONDITION. shared_context is Q's opening screen DISPLAY1, word-for-word, which
  everyone read; its last line ("Please select "Next" at the bottom of the screen to
  continue.") is survey mechanics and is dropped. The risk screen (Display1) and the
  test screen (Display2a for women, Display2b for men) are word-for-word from Q, with
  every bracketed fill resolved for the arm: PPGENDER to prostate / breast, XTESS204
  to "20%, or above average" / "6%, or below average", "20%" / "6%", "higher" /
  "lower". The test screen's harms block "[IF XTESS2014 = 1 OR 3]" (Display2a's
  "2014" is Q's typo for 204; Display2b has it right) is shown to arms 1 and 3 only;
  Display2b's inline "[IF XTESS204 = 1 OR 3: The test may also say that you have
  cancer but follow-up tests show that you don't.]" likewise. Display2a has no such
  sentence, and the proposal (Scherer712.pdf, conditions 3 and 4) has the same
  asymmetry, so the breast and prostate "Present" texts differ by that sentence as
  designed. The control's test text is the "Absent" text. Both routings are
  confirmed by the reweighted file's screen timers, which name the screen each person
  saw: t_display2a_condition_1_and_3 / t_display2b_condition_1_and_3 are filled for
  exactly XTESS204 1 and 3 (women / men), the *_condition_2_4_5 ones for exactly 2, 4
  and 5, and t_display1 for exactly 1-4 (checked in --check).
  The connecting words are OURS, recorded word-for-word here:
  - before the risk screen: "You were first asked questions about how many of your
    relatives had been diagnosed with <cancer> cancer and which of a list of
    statements were true of you. The next screen showed a banner at the top:" (the
    screen itself says "Your answers to the previous questions allowed us to
    estimate...", so the row says what those questions were; Q1 and Q2a/Q2b were
    asked of arms 1-4 only, so it is true of everyone it is written for);
  - "The screen read:" and "Below the text:" (Q: the graph goes "BELOW THE
    DISPLAY1");
  - in `ewu2a_test`, between the two screens: "You were then asked how likely you
    thought it was that you would develop <cancer> cancer one day, and how worried
    you were about it. The next screen read:" (Q5 and Q6 were asked of everyone,
    the control included, whose text opens with "You were first asked how likely
    ...").
  The control's `ewu2a_risk` arm text is empty: before Q5 the control saw only the
  opening screen, which is the shared context.
* OUTCOMES, word-for-word from Q, each scale's end labels Q's own (Q: "please do not
  show numbers in the scale", so the codes are positions, labelled only at the ends):
  - `ewu2a_risk`: Q5 (task 0) how likely you will develop <cancer> cancer, 1-7, "I
    feel I am at very low risk" .. "I feel I am at very high risk"; Q6 (task 1) how
    worried, 1-7, "Not at all" .. "Extremely".
  - `ewu2a_test`: Q9 (task 0) how risky is this screening test, 1-7, "Not at all
    risky" .. "Very risky"; Q10 (task 1) would you get it, 1 "Yes, I would get this
    screening test" / 2 "No, I would not get this screening test"; Q13 (task 2) what
    you believed about the test, 1-7, with Q's labelled midpoint "I was unsure"; Q14
    (task 3, control only) does the test give important information about your
    health, 1-7, "No, not at all" .. "Yes, definitely"; Q15 (task 4, control only)
    would you still want it if something else could reduce your risk, 1 "Yes, I
    would still want to get this test" / 2 "No, I would no longer want to get this
    test" (Q's words; the .sav's label for 1 reads "Yes, I would get this  test").
  Q5, Q6 and Q15 name the cancer through Q's own fill, "[if PPGENDER=1, insert:
  prostate / if PPGENDER=2, insert: breast]", resolved per row from PPGENDER
  (`respondent_vars`). The only change made to it is dropping the comma before
  "insert", which the shared directive parser does not read; it is scripting
  notation, never shown, and the rendered words are Q's.
  -1 "Refused" is the only non-answer on every outcome (`missing_codes`).
* NOT BUILT. Q12 ("what were you told about the test?") is the recall check: its
  answer is stated in the condition, so it is not an outcome (docs/CONVENTIONS.md),
  2,146 answers. Q11 and Q16A are free text. Q1 (relatives with this cancer) and
  Q2a/Q2b (risk factors, multi-select) were asked BEFORE any stimulus and fed the
  fictitious calculator; they describe the respondent, not a response to anything
  shown. Q16 (ever screened) and Q17 (anyone close diagnosed), control only, are
  history, not reactions to the test. QF1 is the panel's closing comment box.
* WHO. All 2,171 completes; `CaseID` is the participant id. The authors' published
  analysis (and the reweighted file) drops the 144 people in arms 1-4 who answered
  Q12 "I was told that the screening test reduces cancer deaths": the reweighted file
  is exactly the main file minus those 144 (asserted in the tests). They are kept
  here: each saw the screens their arm says, and their answers are real. The answer
  key applies the authors' exclusion to reproduce the published figures.
* PERSONA. The standard GfK preloads, the same fields and variables as jtgyq
  (TESS3, the same deposit layout): PPAGE, PPGENDER, PPEDUCAT, PPETHM, PPINCIMP,
  PPMARIT, PPWORK, PPREG4, PPHHSIZE, PPHOUSE, PPRENT, PPMSACAT, PPNET, and the merged
  party7, ideo, rel1, rel2. Left absent: ideo 8, rel1 14 and rel2 7 (each "Refused");
  party7 has no Refused here. rel1 code 2's label is cut off in the .sav ("... Church
  of Ch"); `persona_label_rewrite` restores it from Q's sample-variable list. Code 3
  keeps its curly apostrophe, which is the canonical vocabulary's spelling (jtgyq's
  older rewrite to a straight one draws a QC rule 14 warning here). The banner and the fills name a
  cancer that follows the respondent's sex, which the persona carries; the condition
  states nothing about what men or women think or do, so nothing in a row is
  derivable by substitution (docs/CONVENTIONS.md, persona category).
* UK FIT. The question (would you want a screening test that does not save lives) is
  general. Three phrases are American and are kept word-for-word: the risk screen
  compares the respondent with "In the U.S., the average lifetime risk ... 13%" and
  "the average American", and the harms list says "thousands of dollars in debt"
  (as IMG92 and IMG151, US references recorded and kept). The sample is American.
* ANSWER KEY. Not in SocSci210. The TESS study page (tessexperiments.org/study/
  scherer712), summarising Scherer et al., "A Bias for Action in Cancer Screening?",
  J Exp Psychol Appl: "51% wanted the test when harms were not described and 34%
  when they were", and the risk manipulation did not change that. Reproduced from
  our Q10 rows with the authors' exclusion (tests/test_gen_ewu2a.py).
* NOT ASKED OF JEV. The assignment is the preload Q's own directives name, the
  persona is jtgyq's, and the only non-answer code is each item's own "Refused"; no
  paid call.

    uv run python scripts/gen_ewu2a.py --prep       # copy the four pictures out of Q
    uv run python scripts/gen_ewu2a.py --catalogue  # (re)write this study's images.json entries
    uv run python scripts/gen_ewu2a.py              # write both recipes
    uv run python scripts/gen_ewu2a.py --check      # exit 1 if either differs
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from typing import Any

import yaml

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from micromotives_datasets.sources import read_any  # noqa: E402

STUDY = "ewu2a"
RAW = REPO / "data" / "raw" / STUDY
DATA_FILE = "TESS 204 Scherer_Client.sav"
REWEIGHTED = RAW / "reweighted" / DATA_FILE
QUEX = RAW / "TESS3 204 Scherer_QNR_V6_final.docx"
IMAGES = RAW / "images"
RECIPES = {
    "risk": REPO / "recipes" / "images" / f"{STUDY}_risk.yaml",
    "test": REPO / "recipes" / "images" / f"{STUDY}_test.yaml",
}
LICENCE = (
    "None stated: the TESS deposit on OSF (ewu2a, child nodes en73z and mganz) gives no "
    "reuse terms (OSF API node_license empty), and TESS has since suspended operations. "
    "Used with rich's ruling of 9 Nov 2026 that an unstated licence does not block an "
    "image build."
)
ID_VAR = "CaseID"
COND_VAR = "XTESS204"
SEX_VAR = "PPGENDER"
XTESS204_LABELS = {
    1: "High Risk/Present",
    2: "High Risk/Absent",
    3: "Low Risk/Present",
    4: "Low Risk/Absent",
    5: "Control",
}
CANCER = {1: "prostate", 2: "breast"}  # PPGENDER 1 Male, 2 Female
RISK = {1: "high", 2: "high", 3: "low", 4: "low", 5: "none"}
HARMS = {1: "present", 2: "absent", 3: "present", 4: "absent", 5: "absent"}

# (key, media member, the directive paragraph directly above it in Q)
PICTURES = [
    (
        "prostate_banner",
        "word/media/image1.png",
        "[IF PPGENDER = 1 (MALE) DISPLAY THE “PROSTATE BANNER” AT THE TOP OF THE SCREEN]",
    ),
    (
        "breast_banner",
        "word/media/image2.png",
        "[IF PPGENDER = 2 (FEMALE) DISPLAY THE “BREAST CANCER BANNER” AT THE TOP OF THE SCREEN]",
    ),
    (
        "graph_high",
        "word/media/image3.png",
        "[Scripter: if XTESS204=1 or XTESS204=2, show graph 1 BELOW THE DISPLAY1]",
    ),
    (
        "graph_low",
        "word/media/image4.png",
        "[Scripter: if X TESS204=3 or XTESS204=4, BELOW THE DISPLAY1]",
    ),
]
BANNER = {"prostate": "prostate_banner", "breast": "breast_banner"}
GRAPH = {"high": "graph_high", "low": "graph_low"}

TEXT_IN_IMAGE = {
    "prostate_banner": "Prostate Cancer Risk Assessment Tool",
    "breast_banner": "Breast Cancer Risk Assessment Tool",
    "graph_high": "HIGH\nAVERAGE\nLOW\nYOUR\nRISK",
    "graph_low": "HIGH\nAVERAGE\nLOW\nYOUR\nRISK",
}
_BAR = (
    "A tall, narrow vertical bar filled with a colour gradient: red at the top, through "
    "orange and yellow, to green at the bottom. To its left a vertical scale line with "
    "end ticks, labelled in small capitals running up the page: HIGH near the top, "
    "AVERAGE in the middle, LOW near the bottom. "
)
DESCRIPTIONS = {
    "prostate_banner": (
        "A wide, short banner: a pale blue strip with a slightly darker edge, and the "
        "words Prostate Cancer Risk Assessment Tool in mid-blue type across it, left of "
        "centre. Nothing else is in it."
    ),
    "breast_banner": (
        "A wide, short banner: a pale blue strip with a slightly darker edge, and the "
        "words Breast Cancer Risk Assessment Tool in mid-blue type across it, left of "
        "centre. Nothing else is in it."
    ),
    "graph_high": _BAR
    + (
        "A thick black horizontal line crosses the bar about a fifth of the way down, in "
        "the red-orange part, above the AVERAGE label, with YOUR RISK in black capitals "
        "on two lines just to its right."
    ),
    "graph_low": _BAR
    + (
        "A thick black horizontal line crosses the bar about four fifths of the way down, "
        "in the yellow-green part, below the AVERAGE label and just above LOW, with YOUR "
        "RISK in black capitals on two lines just to its right."
    ),
}

OPENING = (
    "You were first asked questions about how many of your relatives had been diagnosed "
    "with {c} cancer and which of a list of statements were true of you. The next "
    "screen showed a banner at the top:"
)
SCREEN_READ = "The screen read:"
BELOW = "Below the text:"
THEN_ASKED = (
    "You were then asked how likely you thought it was that you would develop {c} "
    "cancer one day, and how worried you were about it. The next screen read:"
)
FIRST_ASKED = (
    "You were first asked how likely you thought it was that you would develop {c} "
    "cancer one day, and how worried you were about it. The next screen read:"
)


def image_id(key: str) -> str:
    return f"{STUDY}_{key}"


def image_file(key: str) -> str:
    return f"raw/{STUDY}/images/{key}.png"


# ---------------------------------------------------------------------------
# The fielded questionnaire
# ---------------------------------------------------------------------------


def _clean(text: str) -> str:
    """Typography only: non-breaking spaces to spaces, runs of spaces to one."""
    return re.sub(r"[ \t]+", " ", text.replace("\xa0", " ")).strip()


def paragraphs() -> list[tuple[str, bool, list[str]]]:
    """Q's body as (text, is_list_item, embedded media members), in document order."""
    with zipfile.ZipFile(QUEX) as z:
        xml = z.read("word/document.xml").decode("utf-8")
        rels = z.read("word/_rels/document.xml.rels").decode("utf-8")
    rid = dict(re.findall(r'Id="(rId\d+)"[^>]*Target="(media/[^"]+)"', rels))
    rid.update({a: b for b, a in re.findall(r'Target="(media/[^"]+)"[^>]*Id="(rId\d+)"', rels)})
    body = xml[xml.index("<w:body>") :]
    out = []
    for p in re.findall(r"<w:p[ >].*?</w:p>", body, flags=re.S):
        text = "".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)</w:t>", p))
        media = [f"word/{rid[r]}" for r in re.findall(r'r:embed="(rId\d+)"', p)]
        out.append((text, "<w:numPr>" in p, media))
    return out


def _index(paras: list[tuple[str, bool, list[str]]], text: str) -> int:
    hits = [i for i, (t, _, _) in enumerate(paras) if _clean(t) == _clean(text)]
    if len(hits) != 1:
        raise SystemExit(f"Q: expected one paragraph {text!r}, found {len(hits)}")
    return hits[0]


def _block(paras: list[tuple[str, bool, list[str]]], start: str, end: str) -> list[str]:
    """The non-empty paragraphs strictly between two headings, list items bulleted."""
    i, j = _index(paras, start), None
    for k in range(i + 1, len(paras)):
        if _clean(paras[k][0]).startswith(end):
            j = k
            break
    if j is None:
        raise SystemExit(f"Q: no {end!r} after {start!r}")
    return [("• " if li else "") + _clean(t) for t, li, _ in paras[i + 1 : j] if _clean(t)]


def picture_members() -> dict[str, str]:
    """Each picture, read off Q: the media in the paragraph right after its directive."""
    paras = paragraphs()
    out: dict[str, str] = {}
    for key, member, directive in PICTURES:
        i = _index(paras, directive)
        nxt = next(k for k in range(i + 1, len(paras)) if paras[k][2] or _clean(paras[k][0]))
        if paras[nxt][2] != [member]:
            raise SystemExit(f"{key}: Q shows {paras[nxt][2]} after its directive, not {member}")
        out[key] = member
    every = [m for _, _, media in paras for m in media]
    if sorted(every) != sorted(out.values()):
        raise SystemExit(f"Q embeds {every}, not exactly the four pictures")
    return out


SEX_FILL = re.compile(
    r"\[if PPGENDER=1, insert: prostate / if PPGENDER=2, insert: breast\]", flags=re.I
)
LEVEL_FILL = re.compile(
    r"\[if XTESS204=1 or XTESS204=2, insert: ([^/\]]+?) ?/ ?if XTESS204=3 or XTESS204=4, "
    r"insert: ([^\]]+?)\]",
    flags=re.I,
)
DIRECTIVE = re.compile(r"\[[^\]]*\]")


def resolve(text: str, sex: int, code: int) -> str:
    """Q's fills for one (PPGENDER, XTESS204), resolved; anything else bracketed fails."""
    text = SEX_FILL.sub(CANCER[sex], text)
    if code in (1, 2, 3, 4):
        text = LEVEL_FILL.sub(lambda m: (m[1] if code in (1, 2) else m[2]).strip(), text)
    inline = re.compile(r"\[IF XTESS204 = 1 OR 3: ([^\]]+)\] ?")
    text = inline.sub(lambda m: (m[1] + " ") if code in (1, 3) else "", text)
    if DIRECTIVE.search(text):
        raise SystemExit(f"unresolved directive in {text!r}")
    return _clean(text)


def instrument() -> dict[str, Any]:
    """Every stimulus and outcome wording, read from Q."""
    paras = paragraphs()
    opening = _block(paras, "DISPLAY1.", "Base:")
    if opening[-1] != "Please select “Next” at the bottom of the screen to continue.":
        raise SystemExit("DISPLAY1's last line changed")
    risk = _block(paras, "Display1 [display]", "Base:")
    # The two banner directives, then the three paragraphs, then the two graph directives.
    if risk[:2] != [PICTURES[0][2], PICTURES[1][2]] or risk[5:] != [
        PICTURES[2][2],
        PICTURES[3][2],
    ]:
        raise SystemExit(f"Display1's layout changed: {risk}")
    tests: dict[str, dict[str, Any]] = {}
    for name, cancer, gate in (
        ("Display2a [Display]", "breast", "[IF XTESS2014 = 1 OR 3]"),
        ("Display2b [Display]", "prostate", "[IF XTESS204 = 1 OR 3]"),
    ):
        lines = _block(paras, name, "Base:")
        g = lines.index(gate)
        tests[cancer] = {"always": lines[:g], "harms": lines[g + 1 :]}
        if len(tests[cancer]["harms"]) != 4 or not all(
            x.startswith("• ") for x in tests[cancer]["harms"][1:]
        ):
            raise SystemExit(f"{name}: the harms block changed")

    def question(head: str) -> list[str]:
        return _block(paras, head, "Base:")

    return {
        "opening": " ".join(opening[:-1]),
        "risk": risk[2:5],
        "tests": tests,
        "Q5": question("Q5 [S, Horizontal]"),
        "Q6": question("Q6 [S, Horizontal]"),
        "Q9": question("Q9 [S, Horizontal]"),
        "Q10": question("Q10 [S]"),
        "Q13": question("Q13 [S, horizontal]"),
        "Q14": question("Q14 [S, horizontal]"),
        "Q15": question("Q15 [S]"),
    }


def _seven(lines: list[str], mid: bool = False) -> tuple[str, dict[str, Any]]:
    """A 7-point horizontal item: its question, its end labels (and midpoint)."""
    if lines[-7:] != [str(i) for i in range(1, 8)]:
        raise SystemExit(f"not a 1-7 item: {lines}")
    labels = lines[1:-7]
    scale: dict[str, Any] = {"min": 1, "max": 7, "min_label": labels[0], "max_label": labels[-1]}
    if mid:
        if len(labels) != 3:
            raise SystemExit(f"expected a labelled midpoint: {labels}")
        scale["mid_label"] = labels[1]
    elif len(labels) != 2:
        raise SystemExit(f"expected two end labels: {labels}")
    return lines[0], scale


def _sex_fill_for_parser(text: str) -> str:
    """Q's fill, minus the comma before 'insert' that the shared parser cannot read."""
    return text.replace("PPGENDER=1, insert:", "PPGENDER=1 insert:").replace(
        "PPGENDER=2, insert:", "PPGENDER=2 insert:"
    )


# ---------------------------------------------------------------------------
# Pictures
# ---------------------------------------------------------------------------


def extract() -> None:
    members = picture_members()
    IMAGES.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(QUEX) as z:
        for key, member in members.items():
            (IMAGES / f"{key}.png").write_bytes(z.read(member))


def catalogue_entries() -> dict[str, dict[str, str]]:
    """This study's entries in data/catalog/images.json, each checked byte for byte."""
    from micromotives_datasets.images import sha256_of

    members = picture_members()
    out: dict[str, dict[str, str]] = {}
    with zipfile.ZipFile(QUEX) as z:
        for key, member, directive in PICTURES:
            f = image_file(key)
            if (REPO / "data" / f).read_bytes() != z.read(members[key]):
                raise SystemExit(f"{f} is not {member} of the fielded questionnaire")
            out[image_id(key)] = {
                "file": f,
                "sha256": sha256_of(REPO / "data" / f),
                "source": (
                    "OSF ewu2a (child node en73z), TESS deposit Scherer712.zip: embedded in "
                    f'the fielded questionnaire "TESS3 204 Scherer_QNR_V6_final.docx" as '
                    f"{member}, copied byte for byte. It sits directly under Q's directive "
                    f'"{directive}" on the risk screen Display1.'
                ),
                "licence": LICENCE,
                "text_in_image": TEXT_IN_IMAGE[key],
                "description": DESCRIPTIONS[key],
            }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = REPO / "data" / "catalog" / "images.json"
    current = json.loads(path.read_text())
    current.update(catalogue_entries())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------


def risk_screen(q: dict[str, Any], sex: int, code: int) -> str:
    c = CANCER[sex]
    body = "\n".join(resolve(p, sex, code) for p in q["risk"])
    return f'{OPENING.format(c=c)} <image>\n{SCREEN_READ} "{body}"\n{BELOW} <image>'


def test_screen(q: dict[str, Any], sex: int, code: int) -> str:
    t = q["tests"][CANCER[sex]]
    lines = list(t["always"]) + (list(t["harms"]) if code in (1, 3) else [])
    return "\n".join(resolve(x, sex, code) for x in lines)


def _arm(code: int | list[int], sex: int | list[int], num: int, factors: dict[str, str],
         text: str, images: list[str]) -> dict[str, Any]:  # fmt: skip
    return {
        "raw_values": {COND_VAR: code, SEX_VAR: sex},
        "condition_num": num,
        "factors": factors,
        "text": text,
        "images": images,
    }


def risk_arms(q: dict[str, Any]) -> list[dict[str, Any]]:
    arms = []
    for level, codes in (("high", [1, 2]), ("low", [3, 4])):
        for sex in (1, 2):
            c = CANCER[sex]
            arms.append(
                _arm(
                    codes,
                    sex,
                    len(arms),
                    {"risk_feedback": level, "cancer": c},
                    risk_screen(q, sex, codes[0]),
                    [image_id(BANNER[c]), image_id(GRAPH[level])],
                )
            )
    arms.append(
        _arm(5, [1, 2], len(arms), {"risk_feedback": "none", "cancer": "not shown"}, "", [])
    )
    return arms


def test_arms(q: dict[str, Any]) -> list[dict[str, Any]]:
    arms = []
    for code in (1, 2, 3, 4, 5):
        for sex in (1, 2):
            c = CANCER[sex]
            level = RISK[code]
            test = test_screen(q, sex, code)
            if code == 5:
                text = f'{FIRST_ASKED.format(c=c)} "{test}"'
                images: list[str] = []
            else:
                text = f'{risk_screen(q, sex, code)}\n{THEN_ASKED.format(c=c)} "{test}"'
                images = [image_id(BANNER[c]), image_id(GRAPH[level])]
            arms.append(
                _arm(
                    code,
                    sex,
                    (code - 1) * 2 + (sex - 1),
                    {"risk_feedback": level, "harms_information": HARMS[code], "cancer": c},
                    text,
                    images,
                )
            )
    return arms


def _binary(lines: list[str], labels: list[str]) -> tuple[str, dict[str, Any]]:
    return lines[0], {"min": 1, "max": 2, "min_label": labels[0], "max_label": labels[1]}


def outcomes(q: dict[str, Any], which: str) -> list[dict[str, Any]]:
    seven = {i: i for i in range(1, 8)}
    two = {1: 1, 2: 2}
    if which == "risk":
        items = [("Q5", *_seven(q["Q5"]), seven), ("Q6", *_seven(q["Q6"]), seven)]
    else:
        q10 = q["Q10"]
        if q10[1:] != [
            "• Yes, I would get this screening test",
            "• No, I would not get this screening test",
        ]:
            raise SystemExit(f"Q10 changed: {q10}")
        q15 = q["Q15"]
        if [re.sub(r"\s*\d$", "", x) for x in q15[1:]] != [
            "Yes, I would still want to get this test",
            "No, I would no longer want to get this test",
        ]:
            raise SystemExit(f"Q15 changed: {q15}")
        items = [
            ("Q9", *_seven(q["Q9"]), seven),
            ("Q10", *_binary(q10, [x[2:] for x in q10[1:]]), two),
            ("Q13", *_seven(q["Q13"], mid=True), seven),
            ("Q14", *_seven(q["Q14"]), seven),
            ("Q15", *_binary(q15, [re.sub(r"\s*\d$", "", x) for x in q15[1:]]), two),
        ]
    return [
        {
            "var": var,
            "task_num": t,
            "question": _sex_fill_for_parser(question),
            "scale": scale,
            "response_recode": recode,
        }
        for t, (var, question, scale, recode) in enumerate(items)
    ]


def _verify_data() -> None:
    ds = read_any(RAW / DATA_FILE)
    df, labels = ds.df, ds.value_labels
    if {int(k): v for k, v in labels[COND_VAR].items()} != XTESS204_LABELS:
        raise SystemExit(f"{COND_VAR} value labels changed: {labels[COND_VAR]}")
    if {int(k): v for k, v in labels[SEX_VAR].items() if int(k) > 0} != {1: "Male", 2: "Female"}:
        raise SystemExit("PPGENDER labels changed")
    if set(df[SEX_VAR].dropna().astype(int)) != {1, 2} or df[SEX_VAR].isna().any():
        raise SystemExit("PPGENDER is not 1/2 for everyone")
    if set(df[COND_VAR].dropna().astype(int)) != set(XTESS204_LABELS) or df[COND_VAR].isna().any():
        raise SystemExit(f"{COND_VAR} codes changed")
    if not df[ID_VAR].is_unique:
        raise SystemExit(f"{ID_VAR} is not unique")


def verify_routing() -> dict[str, set[int]]:
    """The reweighted file's screen timers say which screen each person saw.

    Returns, for each timer, the XTESS204 codes of the people it is filled for (by sex
    for the test screens); --check and the tests compare it with the recipes' routing.
    """
    rw = read_any(REWEIGHTED).df
    out: dict[str, set[int]] = {}
    for col in (
        "t_display1",
        "t_display2a_condition_1_and_3",
        "t_display2a_condition_2_4_5",
        "t_display2b_condition_1_and_3",
        "t_display2b_condition_2_4_5",
    ):
        seen = rw[rw[col].notna()]
        out[col] = set(seen[COND_VAR].astype(int))
        if "display2a" in col and set(seen[SEX_VAR].astype(int)) != {2}:
            raise SystemExit(f"{col} filled for men")
        if "display2b" in col and set(seen[SEX_VAR].astype(int)) != {1}:
            raise SystemExit(f"{col} filled for women")
    expected = {
        "t_display1": {1, 2, 3, 4},
        "t_display2a_condition_1_and_3": {1, 3},
        "t_display2a_condition_2_4_5": {2, 4, 5},
        "t_display2b_condition_1_and_3": {1, 3},
        "t_display2b_condition_2_4_5": {2, 4, 5},
    }
    if out != expected:
        raise SystemExit(f"screen timers disagree with the routing: {out}")
    return out


PERSONA_MAP = {
    "age": "PPAGE",
    "gender": "PPGENDER",
    "education": "PPEDUCAT",
    "ethnicity": "PPETHM",
    "income": "PPINCIMP",
    "marital_status": "PPMARIT",
    "employment": "PPWORK",
    "region": "PPREG4",
    "household_size": "PPHHSIZE",
    "housing_type": "PPHOUSE",
    "housing_ownership": "PPRENT",
    "urban_rural": "PPMSACAT",
    "internet_access": "PPNET",
    "party_id": "party7",
    "ideology": "ideo",
    "religion": "rel1",
    "religious_attendance": "rel2",
}


def protestant_label() -> str:
    """rel1 code 2 in full, from Q's sample-variable list (the .sav cuts it off)."""
    for t, _, _ in paragraphs():
        m = re.search(r"2 (Evangelical or Protestant Christian \([^)]*\));", t)
        if m:
            return m[1]
    raise SystemExit("Q's XREL1 list not found")


def recipe(which: str) -> dict[str, Any]:
    _verify_data()
    q = instrument()
    if which == "risk":
        arms = risk_arms(q)
        title_tail = "rated their own risk of that cancer and their worry about it"
        factors = ["risk_feedback", "cancer"]
    else:
        arms = test_arms(q)
        title_tail = (
            "then read about a screening test that does not save lives, with or without "
            "its harms, and said whether they would get it"
        )
        factors = ["risk_feedback", "harms_information", "cancer"]
    rec: dict[str, Any] = {
        "study_id": STUDY,
        "source": "tess",
        "experiment": which,
        "title": "Interest in Cancer Screening Tests That Lack Benefits: people aged 40-70 "
        "were told a made-up lifetime risk of breast or prostate cancer (20%, above average, "
        f"or 6%, below average, with a risk bar) or nothing, and {title_tail}",
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": ID_VAR,
        "notes": (__doc__ or "").strip(),
        "condition": {
            "source_vars": [COND_VAR, SEX_VAR],
            "shared_context": q["opening"],
            "factors": factors,
            "arms": arms,
            "considered_and_rejected": {
                "weight": "Post-stratification weight; not an assignment.",
            },
        },
        "outcomes": outcomes(q, which),
        "respondent_vars": [SEX_VAR],
        "response_recode": {},
        "missing_codes": [-1],
        "persona_map": PERSONA_MAP,
        "persona_label_rewrite": {
            "rel1": {2: protestant_label()},
        },
        "persona_missing": {"ideo": [8], "rel1": [14], "rel2": [7]},
    }
    return rec


def render(which: str) -> str:
    return yaml.safe_dump(recipe(which), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--prep", action="store_true", help="copy the pictures out of Q")
    ap.add_argument("--catalogue", action="store_true", help="add this study's images.json entries")
    args = ap.parse_args()
    if args.prep:
        extract()
        print(f"wrote {IMAGES.relative_to(REPO)}/{{{','.join(k for k, *_ in PICTURES)}}}.png")
        return 0
    if args.catalogue:
        write_catalogue()
        print(f"updated data/catalog/images.json ({STUDY} entries only)")
        return 0
    if args.check:
        verify_routing()
        ok = True
        for which, path in RECIPES.items():
            same = path.exists() and path.read_text() == render(which)
            print(f"{path.name}: " + ("matches generator" if same else "DIFFERS from generator"))
            ok &= same
        return 0 if ok else 1
    verify_routing()
    for which, path in RECIPES.items():
        path.write_text(render(which))
        print(f"wrote {path.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
