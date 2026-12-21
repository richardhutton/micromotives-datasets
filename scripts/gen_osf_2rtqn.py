#!/usr/bin/env python3
"""Write the osf_2rtqn recipes: moral deliberation and intentions to share headlines people
know are fake news, the two UK studies (1a and 1b). Two image recipes.

    uv run python scripts/gen_osf_2rtqn.py --prep        # fetch the 22 headline pictures the survey served
    uv run python scripts/gen_osf_2rtqn.py --ocr         # re-read every picture (macOS Vision)
    uv run python scripts/gen_osf_2rtqn.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_2rtqn.py               # write the derived data files and recipes
    uv run python scripts/gen_osf_2rtqn.py --check       # exit 1 if any of them differs

Effron D, Qiu J & Shulman D, OSF project 2rtqn, "Moral Deliberation Reduces People's
Intentions to Share Headlines They Know are 'Fake News'" (the node's title; contributors
Daniel Effron, Judy Qiu, Deborah Shulman). No licence set on the node (recorded 21 Dec 2026;
rich, 9 Nov 2026: a missing licence does not block a private build). Fetched 21 Dec 2026 into
data/raw/osf_2rtqn/ (gitignored): Study_1a.qsf and Study_1b.qsf (the fielded Qualtrics
surveys), "Study 1a anonymized raw data.dta" and "Study 1b anonymized raw data.dta" (the
Qualtrics exports, 140 and 427 rows), the authors' Stata wrangling files ("study 1a/1b data
wrangling with anonymized data.do"), their cleaned long files for R ("Study 1a/1b data for R
ANON.txt"), the analysis ("analyses and results for all studies 2024-12-11.Rmd") and its
rendered output (analyses-and-results-for-all-studies-2024-12-11.html), and the headline
pictures the deposit holds (deposit_pictures/, 20 files). `mmds fetch` skips .qsf, .do, .Rmd,
.html and .jpeg, so those were fetched by their OSF download links. Studies 2, 3 and 4 are US
samples (American politics, US-only screens) and are not built.

UK. Both studies drop respondents whose IP address was outside the UK (`nonUKip`, the .do
files' "pre-registered exclusions": "drop if nonUKip == 1 //non-UK IP addresses"); Study 1b's
survey flow also ends the survey for any GeoIP country other than GB (FL_63). Study 1a's flow
has a GeoIP branch on "US" with nothing inside it (a no-op), so its UK sample rests on the
exclusion. Both recruit on Prolific (PROLIFIC_PID embedded data; anon_prolific_pid in the
exports). Fielded 29 August 2019 (1a) and 30 August to 2 September 2019 (1b), from the
exports' startdate.

WHO. The authors' own rule, reproduced from their .do files and asserted equal to their R
files person for person: drop previews (status 1) and those never assigned (condi blank);
sort by startdate; drop non-UK IP addresses; keep the first of any repeated Prolific ID, then
of any repeated IP address (1b drops non-UK IPs after the duplicates; the order is kept); drop
anyone who answered none of the sharing questions. Study 1a: 105 people (interest 56, ethics
49), 1,098 answers. Study 1b: 311 people (interest 108, none 105, ethics 98), 3,326 answers.
The paper's analysis (the rendered .html) reports exactly these: "Number of obs: 1098,
groups: id, 105" with 605 and 493 observations per condition, and "Number of obs: 3326,
groups: id, 311" with 1157, 1144 and 1025.

THE DESIGN (the .qsf flows). After an attention check and consent, a block randomiser sets
`condi` and two piped words: "boring" (first_word "interesting", second_word "boring"),
"uneth" ("ethical", "unethical") and, in 1b only, "control" (no words). Then:
  - "Intro to headlines", one page: Q317 (every arm), then Q298 (boring) or Q297 (uneth), the
    arm's description of what it will be asked. In 1a a page asking evershare comes first.
  - The DV loop, one page per headline: the headline picture (Q589 / Q559, `<img
    src="${lm://Field/2}">`), then reason1 and reason2 (free text, "...would be
    ${e://Field/first_word} or ${e://Field/second_word}."; 1b shows them only when condi is not
    control), then the uneth slider (uneth arm) or the boring slider (boring arm), then
    `share`, all on the SAME page (no page break in the block).
Study 1a: a static loop of 11 headlines with Randomization "None": every person saw the same
11 in the same order. Asserted from the data as well: every one of the ten people who stopped
part-way answered (and was timed on) exactly the first k headlines. Study 1b: a static loop of
22 headlines (1a's 11 first) with Randomization "Subset", TotalRandSubset 11: each person saw a
random 11 of the 22. The export records which (the timing and answer columns) but not in what
order.

WHICH PICTURE. Read from the instrument: loop field 2 of each loop is a Qualtrics library
graphic, https://lbs.eu.qualtrics.com/CP/Graphic.php?IM=..., field 1 its name ("apple" ..
"netflix"). Both .qsf files give the same graphic for each of 1a's 11 names (asserted).
--prep fetches each from that URL; those files are what respondents were served and are what
we catalogue. The 20 pictures the deposit holds (13 distinct) are each byte-identical to the
served picture of the same name (asserted by sha256); the other 9 (oreo, snapchat, starbucks,
tiktok, uber, united, isis, nike, netflix) exist only in the Qualtrics library. The row-to-picture mapping is the export's loop index (share_2<k> is loop
k); it was checked independently against the people's own free-text reasons, which name each
headline's subject (the generator does not use the reasons; tests/test_gen_osf_2rtqn.py
checks a keyword per headline against them).

WORDS IN THE PICTURES. Every picture is a photograph or graphic with the headline printed
below it in black. The headline is transcribed by eye and asserted against macOS Vision OCR
(--ocr). Spelling kept: "Aquifier" (nestle), "hospitalized", "7 month-old". text_in_image also
lists the legible words inside the photographs (brand names on signs and packs, the meme's
text in the facebook picture, the box text in fisherprice); descriptions say what is there.

CONDITIONS. All quoted words are the instrument's, after typography (HTML removed, &nbsp; as a
space, curly quotes straight, bold and underline dropped). Piped words are filled with the
arm's values from the flow. OURS, recorded here:
  - THIS_ONE: "You were then shown this headline, a picture with these words below it:" then
    the headline's printed words, then <image>.
  - SAME_PAGE: "On the same page you were first asked:" then reason1, reason2 and the arm's
    slider question, each in quotation marks on its own line. The control arm (1b) saw neither
    and has no such line. The slider's own instruction "(please move the slider to answer)" is
    survey mechanics and is dropped; its end labels are not carried.
  - Study 1a only, positions 2-11 (CONVENTIONS, Repeated measures within one block): the
    order was fixed by the design, so every row carries the headlines the person had already
    been shown, in that order, after EARLIER: 'You were then shown these headlines, one per
    page, and on each page asked "<reason1>", "<reason2>", "<slider>" and "<share>":' and the
    earlier headlines' printed words one per line. Questions are narrated as asked, never
    answered. Only the row's own headline is shown as a picture.
  - Study 1b: the order was not recorded, so each row carries only its own headline (as
    osf_p6xjs); which other headlines a person saw is not in the row.
Nothing else is ours. Q317's "In a moment, you'll rate some fake news headlines..." and the arm
line Q297 / Q298 are quoted in full.

OUTCOME (task 0), `share`, on the headline's page after the arm's questions: "If you came
across this headline, how likely would you be to share it on social media (for example,
through Facebook or Twitter)?" 1 "Not at All Likely" .. 7 "Extremely Likely" (the middle label
"Somewhat Likely" at 4 is not carried, ledger 133). Missing answers dropped, as the authors do.
NOT BUILT: reason1 and reason2 (free text); the uneth and boring sliders (they are the
manipulation, each asked in one arm only); 1b's attention items `attn` and `true1`..`true22`
(checks); 1b's evershare (asked after everything; the block is "sharingCheck" and the .do
notes it "didn't have good test-retest reliability"); comments.

PERSONA, asked at the end (Final Info) in both studies: age (typed, validated 0-115; one
person in 1a typed 0, left absent), gender (`male`: 0 "Female", 1 "Male", 2 "Non-binary", the
.qsf's recode values; blank left absent). Study 1a also asked, BEFORE any manipulation text
(its own page at the start of the intro block), "Do you ever share news headlines on social
media - for example, by posting them on Facebook or Twitter?" (1 "Yes - regularly", 5 "Yes -
rarely", 6 "No - never", the .qsf's choices): carried as the extra field
shares_news_headlines, label word-for-word.

UK FIT. UK adults rating false headlines about consumer brands sold in the UK (two name UK
places: Birmingham, a British dairy). Some are American in reference (the White House, Tampa,
Boston, dollars); shown to the UK sample as they are.

INDEPENDENT REFERENCE (tests/test_gen_osf_2rtqn.py): the authors' cleaned long files
("Study 1a/1b data for R ANON.txt", the files their models are fitted to) are reproduced
exactly from the BUILT rows: the same people (responseid), the same headlines (item) and every
sharing answer, 1,098 and 3,326 rows; and the counts the rendered analysis prints (obs, people,
observations per condition) are written out in the test. The models themselves are crossed
random-effects lmer fits with no closed form, and are not refitted.

Jev (scripts/recipe_prep.py) was not run: a paid call (rich's cost rule), and the instrument
answers every question it asks (the assignment is `condi`; the persona questions are the
Final Info block's; the only non-answers are blanks and one typed age of 0).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_2rtqn"
RAW = REPO / "data" / "raw" / STUDY_ID
IMG_DIR = RAW / "images"
DEPOSIT_PICS = RAW / "deposit_pictures"
OCR_FILE = RAW / "ocr.json"
IMAGE_RECIPES = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

STUDIES = ["1a", "1b"]
QSF = {s: RAW / f"Study_{s}.qsf" for s in STUDIES}
DTA = {s: RAW / f"Study {s} anonymized raw data.dta" for s in STUDIES}
N_LOOP = {"1a": 11, "1b": 22}
ARMS = {"1a": ["boring", "uneth"], "1b": ["boring", "uneth", "control"]}
DELIBERATION = {"boring": "interest", "uneth": "ethics", "control": "none"}
PIPED = {"boring": ("interesting", "boring"), "uneth": ("ethical", "unethical")}
N_PEOPLE = {"1a": {"boring": 56, "uneth": 49}, "1b": {"boring": 108, "uneth": 98, "control": 105}}
N_ROWS = {"1a": 1098, "1b": 3326}
AGE_TYPED_ZERO = {"1a": 1, "1b": 0}

LICENCE = (
    "OSF 2rtqn sets no licence (recorded 21 Dec 2026; rich, 9 Nov 2026: a missing licence does "
    "not block a private build). The headline pictures are the authors' stimuli, served from "
    "their Qualtrics library. Used privately for model training, never redistributed."
)
CITATION = (
    "Effron D, Qiu J & Shulman D, \"Moral Deliberation Reduces People's Intentions to Share "
    "Headlines They Know are 'Fake News'\", OSF project 2rtqn (no licence set)."
)

_TYPO = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "…": "..."}
)


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", s.translate(_TYPO)).strip()


def html_text(raw: str) -> str:
    """Qualtrics HTML to paragraphs: a div is a paragraph, tags dropped, spaces collapsed."""
    s = re.sub(r"(?i)<br\s*/?>", "\n", raw)
    s = re.sub(r"(?i)</div>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    paras = [clean(p) for p in s.split("\n")]
    return "\n\n".join(p for p in paras if p)


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def qsf(study: str) -> dict[str, Any]:
    data: dict[str, Any] = json.loads(QSF[study].read_text())
    return data


def questions(study: str) -> dict[str, dict[str, Any]]:
    """Every question in the survey's blocks (the trash excluded), by its export tag."""
    q = qsf(study)
    by_id = {
        e["PrimaryAttribute"]: e["Payload"] for e in q["SurveyElements"] if e["Element"] == "SQ"
    }
    out: dict[str, dict[str, Any]] = {}
    for b in _blocks(study):
        if b.get("Type") == "Trash":
            continue
        for el in b.get("BlockElements", []):
            if el["Type"] == "Question":
                p = by_id[el["QuestionID"]]
                assert p["DataExportTag"] not in out, p["DataExportTag"]
                out[p["DataExportTag"]] = p
    return out


def _blocks(study: str) -> list[dict[str, Any]]:
    for e in qsf(study)["SurveyElements"]:
        if e["Element"] == "BL":
            p = e["Payload"]
            return [b for b in (p.values() if isinstance(p, dict) else p) if isinstance(b, dict)]
    raise AssertionError("no blocks")


def loop_block(study: str) -> dict[str, Any]:
    (b,) = [b for b in _blocks(study) if b.get("Options", {}).get("Looping") == "Static"]
    return b


@cache
def loop(study: str) -> dict[int, tuple[str, str]]:
    """Loop index -> (name, Qualtrics graphic id), from loop-and-merge fields 1 and 2."""
    opts = loop_block(study)["Options"]["LoopingOptions"]
    out = {}
    for k, v in opts["Static"].items():
        m = re.fullmatch(r"https://lbs\.eu\.qualtrics\.com/CP/Graphic\.php\?IM=(IM_\w+)", v["2"])
        assert m, v
        out[int(k)] = (v["1"], m.group(1))
    assert sorted(out) == list(range(1, N_LOOP[study] + 1))
    return out


HEADLINES = [name for _, (name, _) in sorted(loop("1b").items())] if QSF["1b"].exists() else []


def check_instrument() -> None:
    for s in STUDIES:
        opts = loop_block(s)["Options"]["LoopingOptions"]
        if s == "1a":
            assert opts["Randomization"] == "None", opts["Randomization"]
            assert loop_block(s)["Description"] == "DV loop - 1st 11 headlines"
        else:
            assert opts["Randomization"] == "Subset" and opts["TotalRandSubset"] == "11"
        # the picture is the only thing on the loop page above the questions
        qs = questions(s)
        pic = qs["Q589" if s == "1a" else "Q559"]["QuestionText"]
        assert pic.startswith('<img src="${lm://Field/2}" />'), pic
        # every piece of the loop block, in page order, with no page break inside
        tags = [
            (el.get("QuestionID") and _tag(s, el["QuestionID"])) or el["Type"]
            for el in loop_block(s)["BlockElements"]
        ]
        assert tags[1:6] == ["reason1", "reason2", "uneth", "boring", "share"], tags
        assert "Page Break" not in tags, tags
    # the 1a loop is the 1b loop's first 11, picture for picture
    assert all(loop("1a")[k] == loop("1b")[k] for k in range(1, 12))
    # the arms' piped words, from each flow's embedded data
    for s in STUDIES:
        assert arm_words(s) == {a: PIPED.get(a) for a in ARMS[s]}, arm_words(s)
    # what each arm's display logic shows
    for s in STUDIES:
        qs = questions(s)
        assert _shown_if(qs["Q298"]) == ("condi", "EqualTo", "boring")
        assert _shown_if(qs["Q297"]) == ("condi", "EqualTo", "uneth")
        assert _shown_if(qs["uneth"]) == ("condi", "EqualTo", "uneth")
        assert _shown_if(qs["boring"]) == ("condi", "EqualTo", "boring")
        assert not qs["share"].get("DisplayLogic") and not qs["Q317"].get("DisplayLogic")
        if s == "1b":
            assert _shown_if(qs["reason1"]) == ("condi", "NotEqualTo", "control")
            assert _shown_if(qs["reason2"]) == ("condi", "NotEqualTo", "control")
        else:
            assert not qs["reason1"].get("DisplayLogic")
    # the same words in both surveys
    for tag in ("Q317", "Q297", "Q298", "reason1", "reason2", "uneth", "boring", "share"):
        assert questions("1a")[tag]["QuestionText"] == questions("1b")[tag]["QuestionText"], tag
    labels = [
        html_text(v["Display"]) for _, v in sorted(questions("1a")["share"]["Answers"].items())
    ]
    assert labels == [
        "Not at All Likely\n\n1",
        "2",
        "3",
        "Somewhat Likely\n\n4",
        "5",
        "6",
        "Extremely Likely\n\n7",
    ], labels
    for s in STUDIES:
        g = questions(s)["male"]
        assert {k: v["Display"] for k, v in g["Choices"].items()} == {
            "4": "Female",
            "5": "Male",
            "7": "Non-binary",
        }
        assert g["RecodeValues"] == {"4": "0", "5": "1", "7": "2"}
    ev = questions("1a")["evershare"]
    assert {k: v["Display"] for k, v in ev["Choices"].items()} == EVERSHARE
    # 1b ends the survey outside GB; 1a's GeoIP branch is empty
    flows = {s: json.dumps(_flow(s)) for s in STUDIES}
    assert '"RightOperand": "GB"' in flows["1b"]
    geo_1a = [f for f in _flow("1a")["Flow"] if "GeoIP" in json.dumps(f.get("BranchLogic", {}))]
    assert len(geo_1a) == 1 and not geo_1a[0].get("Flow"), geo_1a


def _tag(study: str, qid: str) -> str:
    for e in qsf(study)["SurveyElements"]:
        if e["Element"] == "SQ" and e["PrimaryAttribute"] == qid:
            return str(e["Payload"]["DataExportTag"])
    raise KeyError(qid)


def _shown_if(q: dict[str, Any]) -> tuple[str, str, str]:
    (cond,) = [
        v
        for v in q["DisplayLogic"]["0"].values()
        if isinstance(v, dict) and v.get("LogicType") == "EmbeddedField"
    ]
    return cond["LeftOperand"], cond["Operator"], cond["RightOperand"]


def _flow(study: str) -> dict[str, Any]:
    (f,) = [e["Payload"] for e in qsf(study)["SurveyElements"] if e["Element"] == "FL"]
    return dict(f)


def arm_words(study: str) -> dict[str, tuple[str, str] | None]:
    """condi -> (first_word, second_word) set beside it in the block randomiser."""
    (rand,) = [f for f in _flow(study)["Flow"] if f["Type"] == "BlockRandomizer"]
    out: dict[str, tuple[str, str] | None] = {}
    for ed in rand["Flow"]:
        vals = {d["Field"]: d["Value"] for d in ed["EmbeddedData"]}
        words = (vals["first_word"], vals["second_word"]) if "first_word" in vals else None
        out[vals["condi"]] = words
    return out


EVERSHARE = {"1": "Yes – regularly", "5": "Yes – rarely", "6": "No – never"}


# ---------------------------------------------------------------------------
# Words
# ---------------------------------------------------------------------------


def intro() -> str:
    return html_text(questions("1a")["Q317"]["QuestionText"])


def arm_line(arm: str) -> str | None:
    tag = {"boring": "Q298", "uneth": "Q297"}.get(arm)
    return html_text(questions("1a")[tag]["QuestionText"]) if tag else None


def reasons(arm: str) -> list[str]:
    first, second = PIPED[arm]
    out = []
    for tag in ("reason1", "reason2"):
        t = html_text(questions("1a")[tag]["QuestionText"])
        t = t.replace("${e://Field/first_word}", first).replace("${e://Field/second_word}", second)
        assert "${" not in t
        out.append(t)
    return out


SLIDER_MECHANICS = " (please move the slider to answer)"


def slider(arm: str) -> str:
    t = html_text(questions("1a")[arm]["QuestionText"])
    assert t.endswith(SLIDER_MECHANICS), t
    return t.removesuffix(SLIDER_MECHANICS)


def share_q() -> str:
    return html_text(questions("1a")["share"]["QuestionText"])


THIS_ONE = "You were then shown this headline, a picture with these words below it:"
SAME_PAGE = "On the same page you were first asked:"


def earlier_lead(arm: str) -> str:
    r1, r2 = reasons(arm)
    return (
        f'You were then shown these headlines, one per page, and on each page asked "{r1}", '
        f'"{r2}", "{slider(arm)}" and "{share_q()}":'
    )


# The words printed below each picture, by eye; --ocr asserts them. Typography as printed.
CAPTION = {
    "apple": "A man was hospitalized in December 2018 after an Apple Airpod exploded in his ear.",
    "nestle": "Coca-Cola and Nestle are negotiating with the Brazilian government to privatize "
    "the Guarani Aquifier in South America.",
    "amazon": "A rogue Amazon drone attempted to deliver a bomb to the White House.",
    "facebook": 'Facebook vice president Jeff Rothschild said "In order to finalize the New World '
    "Order process we need a 3rd world war to exterminate 90% of the world's population.\"",
    "fisherprice": 'Fisher-Price manufactured a "Tiny Toker" toyset featuring a toy bong and '
    "other marijuana paraphernalia.",
    "battleroyale": 'Fortnite Games announced on Twitter that it is ending "Battle Royale" due to '
    "a copyright infringement lawsuit from a competitor.",
    "hm": 'H&M created an "Equally Racist" collection featuring children of various ethnicities '
    "in offensive clothing.",
    "heineken": "A vintage Heineken advertisement showed a toddler drinking a beer and boasted "
    "about having the youngest customers in the business.",
    "loreal": "A video shows a monkey that was severely injured at a L'Oreal cosmetics testing "
    "facility.",
    "mcdonalds": "A McDonald's in Birmingham was caught with horse meat and human meat in their "
    "freezers.",
    "nutella": "A study has determined that Nutella brand spread includes a known carcinogen "
    "among its ingredients.",
    "oreo": "Symbols embossed on the exterior surfaces of Oreo cookies link the product to the "
    "alleged conspiratorial activities of the Knights Templar and Freemasons.",
    "snapchat": 'Snapchat is using its "Lenses" photo and video filtering technology to create a '
    "facial recognition database for use by law enforcement agencies.",
    "starbucks": "Starbucks is replacing single-use plastic straws with paper straws wrapped in "
    "single-use plastic packaging.",
    "tiktok": "TikTok's settings allow unauthorized users to obtain the personal contact details "
    "of other users who have not made their details public.",
    "uber": "A woman who entered an uber in Tampa, Florida, on 18 February 2019 was the victim "
    'of an attempted kidnapping by a "sex traffic worker."',
    "united": "A United Airlines flight attendant slapped a 7 month-old baby in the face for "
    "crying during a flight.",
    "dyson": "A Boston man sued appliance manufacturer Dyson Ltd. for $2.3 million after being "
    "partially emasculated by a vacuum cleaner.",
    "isis": 'ISIS/Daesh created a Whatsapp group called "Interschools," and once users join it '
    "they cannot leave.",
    "nike": "Michael Jordan resigned from the board at Nike and took his Air Jordan line of "
    "apparel with him.",
    "anchor": "A worker at a British dairy that produces Anchor Butter contaminated the company's "
    "products with HIV-infected blood.",
    "netflix": "Netflix is shutting down in June 2020 because too many people share their "
    "accounts with their friends.",
}

# Legible words inside the photographs (not the caption), read by eye.
PHOTO_WORDS = {
    "apple": [],
    "nestle": ["Nestlé"],
    "amazon": [],
    "facebook": [
        '"IN ORDER TO FINALIZE THE NEW WORLD ORDER PROCESS WE NEED A 3RD WORLD WAR TO '
        "EXTERMINATE 90% OF THE GLOBAL POPULATION. THIS WILL RESOLVE THE PROBLEM OF HUMAN "
        "OVERPOPULATION, AS WELL AS PUT AN END TO CIVIL DISOBEDIENCE. WE WILL THEN PROCEED TO "
        "AUTOMIZE INDUSTRY AND CREATE A GLOBALIZED FEUDALIST SYSTEM IN THE NAME OF SAVING OUR "
        'PLANET."'
    ],
    "fisherprice": [
        "Fisher-Price",
        "5-10 Years",
        "TINY TOKER",
        "Clouds of FUN!",
        "Includes:",
        "It's LIT!",
    ],
    "battleroyale": ["FORTNITE", "BATTLE ROYALE"],
    "hm": [],
    "heineken": ["Why we have the youngest customers in the business", "Heineken"],
    "loreal": ["L'ORÉAL"],
    "mcdonalds": ["McDonald's Restaurant", "McDonald's"],
    "nutella": ["nutella", "FERRERO", "HAZELNUT SPREAD WITH COCOA"],
    "oreo": ["OREO"],
    "snapchat": ["Lenses", "Press and hold on a face to apply special effects and filters."],
    "starbucks": ["STARBUCKS"],
    "tiktok": ["Tik Tok", "musical.ly"],
    "uber": ["UBER"],
    "united": ["UNITED"],
    "dyson": ["dyson", "telescope system"],
    "isis": ["WhatsApp", "INTERSCHOOLS WHATSAPP GROUP"],
    "nike": ["BULLS", "23"],
    "anchor": ["ANCHOR", "Original Butter Co", "BUTTER", "250g"],
    "netflix": ["NETFLIX"],
}

_CAP = "Below it, the headline in black type on white."
DESCRIPTION = {
    "apple": "A close-up photograph of a pair of white wired earphones lying on a dark wooden "
    "table, their cable plugged into the bottom of a smartphone at the right.",
    "nestle": "A photograph of the top of an office building against a blue sky, with a large "
    "white 'Nestlé' sign and the company's bird-and-nest logo along its dark upper storey.",
    "amazon": "A photograph-style image of a four-rotor drone carrying a taped cardboard parcel "
    "beneath it, flying over a city of low and mid-rise buildings under a blue sky.",
    "facebook": "A meme: on the left, white capital letters on black quoting a statement in "
    "quotation marks (the left edge is slightly cut, clipping the first letter of some lines); on "
    "the right, a photograph of a grey-haired, smiling man in glasses and a dark shirt.",
    "fisherprice": "A photograph of a toy box: the Fisher-Price logo and 'TINY TOKER' in large "
    "blue letters at the top, a boy in an orange T-shirt blowing a puff of smoke beside a blue "
    "toy bong, round badges reading 'Clouds of FUN!' and 'It's LIT!', and an 'Includes:' panel "
    "showing a bong, a smiling green cannabis-leaf plush toy, a pipe and a lighter.",
    "battleroyale": "Promotional art for the video game: the 'FORTNITE BATTLE ROYALE' logo at the "
    "top left, a blond cartoon soldier with a rifle crouched behind a wooden wall, other "
    "characters, a glider, a hot-air balloon and a flying bus over grassland.",
    "hm": "A close-up photograph of a stack of folded T-shirts in many colours and patterns.",
    "heineken": "A sepia photograph of an old magazine advertisement: a baby drinking from a "
    "green beer bottle, a second Heineken bottle at the lower left, the advertisement's headline "
    "in black, a block of body copy too small to read, and a slogan along the bottom edge cut "
    "off by the frame. The picture is narrow and tall, with the headline below it running to "
    "six lines.",
    "loreal": "A photograph of the top of a modern office building with large silver letters "
    "reading 'L'ORÉAL' along its roofline against a blue sky.",
    "mcdonalds": "A photograph of a McDonald's restaurant with golden arches on a tall sign, "
    "yellow awnings, and cars and a motorbike in the car park under a grey cloudy sky.",
    "nutella": "A photograph of rows of Nutella jars on a shelf, their labels showing the "
    "'nutella' name, 'FERRERO', a slice of bread with spread, hazelnuts and a flower.",
    "oreo": "A photograph of a row of Oreo-style sandwich cookies lying on their sides on a white "
    "surface, some with white filling and some with pink, the front one embossed 'OREO' within a "
    "decorative pattern.",
    "snapchat": "A photograph of a hand holding a smartphone whose screen shows a yellow "
    "'Lenses' screen with instructions and a selfie of a smiling blonde woman wearing a pink "
    "heart-eyes filter, with a row of round filter icons along the bottom.",
    "starbucks": "A close-up photograph of a clear plastic cold-drink cup with a domed lid and a "
    "green straw, the green Starbucks logo printed on the cup.",
    "tiktok": "A graphic on white: the TikTok musical-note logo above 'Tik Tok' on the left, a red "
    "circle with a white waveform above 'musical.ly' on the right, with black and red diagonal "
    "bands at the top and bottom corners.",
    "uber": "A photograph of a dark office building entrance with a tall black pillar bearing a "
    "white square logo and 'UBER' in white letters, glass walls and ceiling lights behind.",
    "united": "A photograph of the side of a white airliner's fuselage with 'UNITED' in large "
    "dark blue letters above a row of windows and a door, against a blue sky.",
    "dyson": "A photograph of a turquoise and grey Dyson cylinder vacuum cleaner with its hose "
    "and attachments coiled around it, lying on wooden floorboards.",
    "isis": "A green graphic of WhatsApp logos and a shadowy cartoon figure in a black hat and "
    "coat, with 'INTERSCHOOLS' in red and 'WHATSAPP GROUP' in black capitals; small channel "
    "logos in the bottom corners.",
    "nike": "A photograph of the basketball player Michael Jordan standing with his hands on his "
    "hips in a white Chicago Bulls jersey with the number 23, an arena crowd blurred behind him.",
    "anchor": "Two photographs stacked: above, police officers in uniform, their faces blurred, "
    "leading away a handcuffed person in a black hooded jacket past brick houses; below, a "
    "yellow tub of Anchor spreadable and a yellow block of Anchor butter, each with the red "
    "anchor logo.",
    "netflix": "A photograph of a laptop in a dark room, its screen filled with the white "
    "'NETFLIX' wordmark on red, with a second screen of film posters behind it.",
}


def text_in_image(name: str) -> str:
    return " / ".join([*PHOTO_WORDS[name], CAPTION[name]])


def description(name: str) -> str:
    return f"{DESCRIPTION[name]} {_CAP}"


# ---------------------------------------------------------------------------
# Conditions
# ---------------------------------------------------------------------------


def arm_text(study: str, arm: str, item: int) -> str:
    """The condition for the share question on headline `item` (a loop index)."""
    name = loop(study)[item][0]
    parts = [intro()]
    line = arm_line(arm)
    if line:
        parts.append(line)
    if study == "1a" and item > 1:
        before = [CAPTION[loop(study)[k][0]] for k in range(1, item)]
        parts.append(earlier_lead(arm) + "\n" + "\n".join(before))
    parts.append(f"{THIS_ONE}\n{CAPTION[name]}")
    parts.append("<image>")
    if arm != "control":
        asked = [*reasons(arm), slider(arm)]
        parts.append(SAME_PAGE + "\n" + "\n".join(f'"{q}"' for q in asked))
    return "\n\n".join(parts)


def cells(study: str) -> list[tuple[str, int]]:
    return [(arm, item) for arm in ARMS[study] for item in range(1, N_LOOP[study] + 1)]


def image_id(name: str) -> str:
    return f"{STUDY_ID}_{name}"


def picture_file(name: str) -> Path:
    graphic = dict(loop("1b").values())[name]
    return IMG_DIR / f"{graphic}.jpg"


# ---------------------------------------------------------------------------
# Pictures
# ---------------------------------------------------------------------------

# The deposit's own files, by loop name; each byte-identical to the served picture.
DEPOSIT_FILE = {
    "apple": ["study 1a fake news apple.jpeg", "study 1b fake news apple.jpeg"],
    "nestle": ["study 1a fake news nestle.jpeg"],
    "amazon": ["study 1b fake news amazon.jpeg"],
    "facebook": ["study 1a fake news facebook.jpeg", "study 1b fake news facebook.jpeg"],
    "fisherprice": ["study 1a fake news fisher price.jpeg", "study 1b fake news fisher-price.jpeg"],
    "battleroyale": [
        "study 1a fake news battle royale.jpeg",
        "study 1b fake news battle royale.jpeg",
    ],
    "hm": ["study 1a fake news h&m.jpeg", "study 1b fake news h and m.jpeg"],
    "heineken": ["study 1a fake news heineken.jpeg"],
    "loreal": ["study 1a fake news loreal.jpeg", "study 1b fake news loreal.jpeg"],
    "mcdonalds": ["study 1a fake news mcdonalds.jpeg", "study 1b fake news mcdonalds.jpeg"],
    "nutella": ["study 1a fake news nutella.jpeg"],
    "dyson": ["study 1b fake news dyson.jpeg"],
    "anchor": ["study 1b fake news anchor.jpeg"],
}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_pictures() -> None:
    for name in HEADLINES:
        assert picture_file(name).exists(), name
        for f in DEPOSIT_FILE.get(name, []):
            assert sha(DEPOSIT_PICS / f) == sha(picture_file(name)), (name, f)
    held = {sha(p) for p in DEPOSIT_PICS.glob("*.jpeg")}
    assert len(list(DEPOSIT_PICS.glob("*.jpeg"))) == 20 and len(held) == 13
    assert held == {sha(picture_file(n)) for n in DEPOSIT_FILE}


def prep() -> None:
    """Fetch every headline picture from the survey's own graphic URL."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    for name in HEADLINES:
        dest = picture_file(name)
        r = subprocess.run(
            ["curl", "-sL", "--max-time", "60", "-o", str(dest), "-w", "%{http_code} %{content_type}",
             f"https://lbs.eu.qualtrics.com/CP/Graphic.php?IM={dest.stem}"],
            capture_output=True, text=True, check=False,
        )  # fmt: skip
        assert r.stdout == "200 image/jpeg", (name, r.stdout)
        print(f"{image_id(name)}  {dest.stem}  {sha(dest)[:16]}")


def where_shown(name: str) -> str:
    ks = {s: [k for k, (n, _) in loop(s).items() if n == name] for s in STUDIES}
    out = [f"Study_{s}.qsf loop {k[0]}" for s, k in ks.items() if k]
    return " and ".join(out)


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for name in HEADLINES:
        f = picture_file(name)
        dep = DEPOSIT_FILE.get(name)
        twin = (
            f"; byte-identical to the deposit's {' and '.join(repr(d) for d in dep)}"
            if dep
            else "; the deposit holds no copy"
        )
        out[image_id(name)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": sha(f),
            "source": f"https://lbs.eu.qualtrics.com/CP/Graphic.php?IM={f.stem}, loop-and-merge "
            f"field 2 of the headline '{name}' ({where_shown(name)}; OSF 2rtqn), fetched 21 Dec "
            f"2026{twin}.",
            "licence": "A stimulus of OSF 2rtqn, which sets no licence: the authors' picture of a "
            "fake news headline. Not redistributed.",
            "text_in_image": text_in_image(name),
            "description": description(name),
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


def fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.translate(str.maketrans({"l": "i", "|": "i", "1": "i", "0": "o"}))
    return re.sub(r"[^a-z0-9]", "", text)


_SWIFT = r"""
import Foundation
import Vision
import AppKit
var out: [String: [[String: Any]]] = [:]
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    var lines: [[String: Any]] = []
    for o in req.results ?? [] {
        if let c = o.topCandidates(1).first {
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY, "x0": o.boundingBox.minX])
        }
    }
    out[path] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""


def run_ocr() -> list[str]:
    """Every caption must be read, word for word, from the bottom of its picture."""
    paths = {n: picture_file(n) for n in HEADLINES}
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocrbin"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for p in paths.values()]], check=True, capture_output=True
        )
    raw = json.loads(res.stdout)
    problems = []
    read = {}
    for n, p in paths.items():
        lines = sorted(raw[str(p)], key=lambda ln: (round(ln["y"] * 60), ln["x0"]))
        read[n] = [ln["text"] for ln in lines]
        got = fold(" ".join(read[n]))
        if not got.endswith(fold(CAPTION[n])):
            problems.append(f"{n}: caption not read: {CAPTION[n]!r}")
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return problems


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def export(study: str) -> pd.DataFrame:
    df = pd.read_stata(DTA[study], convert_categoricals=False)
    return df


def share_cols(study: str) -> list[str]:
    return [f"share_2{k}" for k in range(1, N_LOOP[study] + 1)]


def timing_cols(study: str) -> list[str]:
    q = "q595" if study == "1a" else "q294"
    return [f"{q}_3{k}" for k in range(1, N_LOOP[study] + 1)]


@cache
def people(study: str) -> pd.DataFrame:
    """The authors' analysed people, by their .do file's steps, in its order."""
    df = export(study)
    df = df[(df["status"] != 1) & (df["condi"] != "")]
    df = df.sort_values("startdate", kind="stable")
    # Stata's sort breaks ties arbitrarily; no repeated ID or IP ties on startdate, so which
    # copy "duplicates drop" keeps does not depend on it
    for key in ("anon_prolific_pid", "anon_ip"):
        rep = df[df.duplicated(key, keep=False)]
        assert not rep.duplicated([key, "startdate"]).any(), key
    if study == "1a":
        df = df[df["nonUKip"] != 1]
    df = df.drop_duplicates("anon_prolific_pid").drop_duplicates("anon_ip")
    if study == "1b":
        df = df[df["nonUKip"] != 1]
    df = df[df[share_cols(study)].notna().any(axis=1)].copy()
    assert df["condi"].value_counts().to_dict() == N_PEOPLE[study]
    assert df["responseid"].is_unique
    # a page was answered only if it was shown (its timer ran)
    shown = df[timing_cols(study)].notna().to_numpy()
    assert not (df[share_cols(study)].notna().to_numpy() & ~shown).any()
    if study == "1a":
        # fixed order: everyone who stopped early saw exactly the first k headlines
        for row in shown:
            k = int(row.sum())
            assert row[:k].all() and not row[k:].any()
        assert (shown.sum(axis=1) < 11).sum() == 10
    else:
        assert set(shown.sum(axis=1)) <= set(range(1, 12))
    return df


def gender(v: Any) -> str | None:
    if pd.isna(v):
        return None
    return {0: "Female", 1: "Male", 2: "Non-binary"}[int(v)]


def age(v: Any) -> int | None:
    if pd.isna(v) or int(v) == 0:
        return None
    assert 18 <= v <= 100 and v == int(v), v
    return int(v)


def derive(study: str) -> pd.DataFrame:
    cs = cells(study)
    recs = []
    for _, r in people(study).iterrows():
        for k in range(1, N_LOOP[study] + 1):
            v = r[f"share_2{k}"]
            if pd.isna(v):
                continue
            assert v in (1, 2, 3, 4, 5, 6, 7)
            rec: dict[str, Any] = {
                "participant_id": r["responseid"],
                "cell": cs.index((r["condi"], k)) + 1,
                "share": int(v),
                "age": age(r["age"]),
                "gender": gender(r["male"]),
            }
            if study == "1a":
                ev = r["evershare"]
                rec["shares_news_headlines"] = (
                    None if pd.isna(ev) else clean(EVERSHARE[str(int(ev))])
                )
            recs.append(rec)
    out = pd.DataFrame(recs)
    assert len(out) == N_ROWS[study]
    zero = people(study)["age"].eq(0).sum()
    assert zero == AGE_TYPED_ZERO[study]
    out["age"] = out["age"].astype("Int64")
    return out


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------

TITLE = {
    "1a": "Moral deliberation and sharing known fake news, Study 1a (UK): eleven false "
    "headlines about brands, each rated for how ethical or how interesting it would be to share "
    "before saying how likely the person would be to share it (Prolific, August 2019)",
    "1b": "Moral deliberation and sharing known fake news, Study 1b (UK): eleven of 22 false "
    "headlines about brands, each rated for how ethical or how interesting it would be to share, "
    "or not rated at all, before saying how likely the person would be to share it (Prolific, "
    "August-September 2019)",
}


def recipe(study: str) -> dict[str, Any]:
    arms = []
    for i, (arm, item) in enumerate(cells(study)):
        name = loop(study)[item][0]
        arms.append(
            {
                "raw": i + 1,
                "condition_num": i,
                "factors": {"deliberation": DELIBERATION[arm], "headline": name},
                "text": arm_text(study, arm, item),
                "images": [image_id(name)],
            }
        )
    rejected = {
        "condi (assignment)": "read from the export into `cell` with the headline's loop index",
        "reason1, reason2": "free text",
        "uneth, boring sliders": "the manipulation itself, each asked in one arm only",
    }
    if study == "1a":
        rejected["headline order"] = (
            "fixed by the design (loop Randomization None); carried in the text, not a factor"
        )
    else:
        rejected["headline order"] = (
            "a random 11 of 22, order not recorded; earlier headlines not narrated"
        )
        rejected["attn, true1-true22, evershare"] = "checks, asked after everything"
    persona_map = {"age": "age", "gender": "gender"}
    if study == "1a":
        persona_map["shares_news_headlines"] = "shares_news_headlines"
    lo, hi = "Not at All Likely", "Extremely Likely"
    n_cond = len(arms)
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": f"study{study}",
        "title": TITLE[study],
        "data_file": f"{STUDY_ID}_study{study}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"{CITATION}\n\nTHIS RECIPE: Study {study}, one row per person per headline "
        f"answered. {n_cond} conditions: {len(ARMS[study])} arms x {N_LOOP[study]} headlines."
        "\n\nGENERATED by scripts/gen_osf_2rtqn.py; its docstring follows.\n\n"
        + (__doc__ or "").strip(),
        "condition": {
            "source_var": "cell",
            "factors": ["deliberation", "headline"],
            "considered_and_rejected": rejected,
            "arms": arms,
        },
        "outcomes": [
            {
                "var": "share",
                "task_num": 0,
                "question": share_q(),
                "scale": {"min": 1, "max": 7, "min_label": lo, "max_label": hi},
                "response_recode": {k: k for k in range(1, 8)},
            }
        ],
        "response_recode": {},
        "missing_codes": [],
        "persona_map": persona_map,
        "persona_missing": {},
    }


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_instrument()
    verify_pictures()
    out = {}
    for s in STUDIES:
        out[RAW / f"{STUDY_ID}_study{s}.csv"] = derive(s).to_csv(index=False)
        out[IMAGE_RECIPES / f"{STUDY_ID}_study{s}.yaml"] = dump(recipe(s))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="fetch the pictures the survey served")
    ap.add_argument("--ocr", action="store_true", help="re-read every picture (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    args = ap.parse_args()
    if args.prep:
        prep()
        return 0
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or f"OCR agrees with all {len(HEADLINES)} captions")
        return 1 if problems else 0
    if args.catalogue:
        verify_pictures()
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(HEADLINES)} {STUDY_ID} entries)")
        return 0
    files = outputs()
    if args.check:
        bad = [p for p, text in files.items() if not p.exists() or p.read_text() != text]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    for p, text in files.items():
        p.write_text(text)
        print(f"wrote {p.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
