#!/usr/bin/env python3
"""Write the osf_m58zx recipes: the UK sample of the 12-country climate-disinformation
inoculation study (two text recipes and one image recipe).

    uv run python scripts/gen_osf_m58zx.py --prep        # fetch the tweet pictures the survey served
    uv run python scripts/gen_osf_m58zx.py --ocr         # re-read every picture (macOS Vision)
    uv run python scripts/gen_osf_m58zx.py --catalogue   # (re)write this study's images.json entries
    uv run python scripts/gen_osf_m58zx.py               # write the derived data files and recipes
    uv run python scripts/gen_osf_m58zx.py --check       # exit 1 if any of them differs

Spampatti T, Hahnel UJJ, Trutnevyte E & Brosch T, "Psychological inoculation strategies to
fight climate disinformation across 12 countries", Nature Human Behaviour (2024), a Registered Report.
Deposit OSF m58zx, no licence set on the node (recorded; rich, 9 Nov 2026: a missing licence
does not block a private build). Fetched 17 Dec 2026 into data/raw/osf_m58zx/ (gitignored):
Materials/Main_Survey_Spampatti_et_al.qsf (the fielded Qualtrics survey, one master for every
country), Materials/Tweet_Images/ (the 20 tweet pictures), Data/RAW/Showdown_UK_RAW.csv (the
UK export, 719 rows), Data/Preprocessed/Showdown.csv (the authors' preprocessed file, all 12
countries), Data/Codebook_Spampatti_et_al.xlsx, OSF_Script_Spampatti_et_al.R and
Stimuli_Validation/ (the 78-tweet corpus the 20 were chosen from).

WHO. The authors' own rule (OSF_Script lines 74-76): the UK export's completes (T_Delay_3, the
last truth item, answered), first 568 in file order, "the preregistered N per country". 576
completes; the last 8 are not analysed and not built. All 568 have Country "UK" and
UserLanguage EN. The information sheet (QID2) names Tobia Spampatti, University of Geneva, and
"the standard MSI compensation": an MSI panel sample, fielded 15-26 May 2023.

THE DESIGN (the .qsf flow). Consent; demographics (gender, age, years of education, political
ideology); then, in random order, four CRT questions and a pre-treatment rating of feelings
about climate mitigation actions (Affect_T1, with its explanation page); an attention check.
Then `Condition` is drawn evenly from -1, 0, 1 .. 6 (FL_8) and:
  - -1 (pure control): nothing; the manipulation-check items; NO tweets.
  - 0 (disinformation control): the manipulation-check items, a page of instructions
    (QID513), the 20 tweets.
  - 1 .. 6 (inoculations): an instructions page (QID415), the IPCC page (QID401), the warning
    page (QID404), the strategy's two pages (Inoc_k_1, Inoc_k_2), the manipulation-check items,
    a page of instructions (QID433), the 20 tweets. Strategies, by their pages' content and the
    authors' match variables (Match_scicon, Match_trustsci, Match_tc, Match_moral) and groups
    (cognitive 1, 3, 5; socio-affective 2, 4, 6): 1 scientific consensus, 2 trust in climate
    scientists, 3 transparent communication, 4 moralization, 5 accuracy nudge, 6 positive
    emotions.
Then, for everyone: nine climate-belief items (CCB), the tree-planting effort task (WEPT, 0-8
pages), and twenty true/false statements about climate change (the authors' "MIST").

THE TWEETS. Twenty groups (FL_32 .. FL_51), each a picture page ("Science - k - Info" or
"Action - k - Info") then a page asking "In general, what kind of feelings do you have when
you think about actions to mitigate climate change?" (slider 0-100). A block randomiser
(FL_29, SubSet 20) shows all twenty in a random order, recorded per person in FL_29_DO_FL_32
.. FL_29_DO_FL_51 (the position, 1-20, of each group; the authors' Trial_1 .. Trial_20).
Asserted: every person in arms 0-6 has a permutation of 1-20 and twenty answers; no one in
arm -1 has either.

WHICH PICTURE. Read from the instrument: each Info block shows one Qualtrics graphic
(fpse.qualtrics.com/CP/Graphic.php?IM=...). --prep fetches each from the survey's own URL;
those files are what respondents were served and are what we catalogue. Each is the same
picture as the deposit's Materials/Tweet_Images/<Science|Action>_<kk>.jpg (same pixel size;
--ocr reads the same words from both; the bytes differ because Qualtrics re-encoded them).

WORDS IN THE PICTURES (text_in_image). Every picture is a white tweet card: a grey
placeholder avatar, a bare "@" (no name, no handle), a three-dot menu, the tweet's text, and
"12:00 PM · Jun 1, 2021". The text is the authors' corpus (Climate_Disinformation_Corpus_OSF.csv,
text_clean, read as cp1252), one row per tweet, matched by OCR and asserted by --ocr:
whitespace collapsed (the card wraps lines), curly quotes and the en dash made straight and
"-" (CONVENTIONS, Characters). Spelling kept ("your seeing", "Willfully-blind", "2$ PER YEAR").

CONDITIONS. All words are the instrument's, after typography (HTML removed, a page per
paragraph, curly quotes straight), except the following, which are OURS and recorded here:
  - DROPPED as survey mechanics (CONVENTIONS, Sequence signposting): "You will be able to
    advance the page shortly", "Click the blue arrow to begin.", "Please click the arrow to
    begin."
  - TWEETS NARRATED (CONVENTIONS, Narrating what the respondent did; Repeated measures within
    one block). The tweets are part of the treatment (arm 0 differs from arm -1 only by them),
    and the same question follows each, so a row carries every tweet the person had seen, in
    that person's recorded order, each quoted word-for-word from its picture's text_in_image
    body, joined by OUR words:
      TWEETS_LEAD: 'You were then shown these tweets, one per page, and after each one asked
      "In general, what kind of feelings do you have when you think about actions to mitigate
      climate change?":'
    then the tweets one per line in quotation marks. The question is quoted, never answered.
    The pictures' other words ("@", the time stamp) are the same on all twenty and are left to
    the picture catalogue. ONE PUNCTUATION CHANGE: Action 9's "[the rush to green policies]"
    is quoted as "(the rush to green policies)", round brackets, because QC rule 21 treats any
    square-bracket pair in a row as an unresolved fill (the q9w6s precedent); text_in_image
    keeps the square brackets.
  - IMAGE RECIPE (osf_m58zx_tweets): one row per person per tweet. The condition is the arm's
    pages, then the fill `tweets_before`, then the tweet quoted and its picture:
      position 1:   'You were then shown this tweet:'
      position k>1: TWEETS_LEAD, the k-1 earlier tweets, then 'You were then shown this tweet:'
    both OURS; written per row into the derived data file by this script from FL_29_DO.
  - TEXT RECIPE osf_m58zx_posttest: arms 0-6 end with the fill `tweets_shown` (TWEETS_LEAD and
    all twenty in the person's order); arm -1 is the project's sentinel, "No stimulus was
    shown; the question was asked of everyone." (CONVENTIONS, A source with no stimulus).
  - TEXT RECIPE osf_m58zx_threat (the manipulation-check items, asked before any tweet): arms
    -1 and 0 had seen nothing at that point and are one condition (`raws`), the sentinel.
Earlier OUTCOME blocks are not narrated (osf_ytf89, osf_cfst2: they are measures, not
treatment): the manipulation-check items before the tweets; the belief items before the WEPT;
the WEPT before the truth items. The pre-treatment Affect_T1 page and the CRT are before
randomisation and are not part of any arm.

OUTCOMES.
  osf_m58zx_threat (task 0-3): Threat_1 .. Threat_4, "Indicate your level of agreement with the
    following statements:" and the item; 1 "Strongly disagree" .. 7 "Strongly agree" (only the
    ends labelled). An attitude asked of every arm, not a recall check, so built.
  osf_m58zx_posttest:
    task 0-8  CCB items in the .qsf's choice order, "Please rate how much you agree with the
              following statements:" and the item; 1 "Strongly disagree", 3 "Neither agree nor
              disagree", 5 "Strongly agree" (the .qsf's RecodeValues; "Somewhat" labels of 2
              and 4 not carried, ledger 133).
    task 9    WEPT: the number of the eight tree pages the person chose to complete, 0-8 (the
              run of "yes" on WEPT1confirm .. WEPT8confirm; asserted a run of yeses then at
              most one "no"). The question is the task's instruction screens word-for-word and
              the first page's question, then OUR sentence "Your answer is how many of the 8
              pages you chose to complete." (osf_ytf89's wording). The two pictures on these
              screens are replaced by OUR clauses "(here the screen showed the Eden
              Reforestation Projects logo)" and "(here the screen showed a small picture of a
              green tree)". The authors score WEPT_90 (pages at least 90% correct) instead,
              which is a performance score, not the choice; not built.
    task 10-29 the truth items in the .qsf's choice order: the instruction page, then 'Please
              categorize the following statements as either "False Statement" or "Real
              Statement"' and, on the next line, the statement; 1 "Real", 2 "False" (the .qsf's choice ids; the
              export's recode 1 / 0 turned back).
  osf_m58zx_tweets (task 0): the feelings slider, 0 "Very negative", 50 "Neutral", 100 "Very
    positive" ("Negative" and "Positive" at 25 and 75 not carried, ledger 133).
NOT BUILT: Affect_T1 (pre-treatment, the same question as the tweet outcome: a person's own
earlier answer is never put in a row, rich 19 Nov 2026); CRT (pre-treatment, free text scored
by the authors); attention checks; demand questions and comments (after everything).

PERSONA, all asked at the START, before randomisation: age (typed, 18-100 validated), gender
(0 Male, 1 Female, 2 "Non-binary / third gender"; 999 "Prefer not to say" left absent),
education (years of formal education, the .qsf's labels; 999 "Prefer not to answer" left
absent; crosswalk scheme uk_osf_m58zx_years), political ideology (1-10, only the ends
labelled, written "8 out of 10 (1 - Extreme Liberalism/Left, 10 - Extreme
Conservativism/Right)", the 9ntgf form; the ends word-for-word, "out of 10" ours). The
condition names no persona group's view.

UK FIT. UK adults on an MSI panel. Several tweets are American in reference ("CA pays more",
"the Biden administration", "Gas Prices", dollars) and were shown to the UK sample as they
are; kept as fielded. The inoculations, belief items and truth items have no national content.

INDEPENDENT REFERENCE (tests/test_gen_osf_m58zx.py): the authors' preprocessed file
(Data/Preprocessed/Showdown.csv, Country UK, 568 people), read in the test independently of
this script: per person, their Threat mean, CCB mean (CCB_real_2 and _3 reversed), MIST_score
(correct categorisations), Trial positions and each tweet's affect answer are reproduced from
the BUILT rows, and so are the per-condition means and each inoculation's difference from the
disinformation control.

Jev (scripts/recipe_prep.py) was not run: a paid call (rich's cost rule), and every question
it asks is answered by the instrument: `Condition` is the flow's randomiser field, the
persona questions are the demographics block's, the non-answers are the 999 "Prefer not"
codes the .qsf assigns.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import struct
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
STUDY_ID = "osf_m58zx"
RAW = REPO / "data" / "raw" / STUDY_ID
QSF = RAW / "Materials" / "Main_Survey_Spampatti_et_al.qsf"
UK_RAW = RAW / "Data" / "RAW" / "Showdown_UK_RAW.csv"
CORPUS = RAW / "Stimuli_Validation" / "Climate_Disinformation_Corpus_OSF.csv"
DEPOSIT_TWEETS = RAW / "Materials" / "Tweet_Images"
IMG_DIR = RAW / "images"
OCR_FILE = IMG_DIR / "ocr.json"
TEXT_RECIPES = REPO / "recipes"
IMAGE_RECIPES = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

N_PEOPLE = 568
ARM_N = {-1: 68, 0: 69, 1: 75, 2: 70, 3: 72, 4: 74, 5: 67, 6: 73}

LICENCE = (
    "OSF m58zx sets no licence (recorded 17 Dec 2026; rich, 9 Nov 2026: a missing licence does "
    "not block a private build). The tweet pictures are the authors' renderings of posts from "
    "their climate-disinformation corpus, fetched from the survey's own Qualtrics library. "
    "Used privately for model training, never redistributed."
)
CITATION = (
    'Spampatti T, Hahnel UJJ, Trutnevyte E & Brosch T, "Psychological inoculation strategies '
    'to fight climate disinformation across 12 countries", Nature Human Behaviour (2024); '
    "OSF m58zx (no licence set)."
)

# Condition -> (factor level, the inoculation's two page tags)
ARMS: dict[int, str] = {
    -1: "pure_control",
    0: "disinformation_control",
    1: "scientific_consensus",
    2: "trust_in_scientists",
    3: "transparent_communication",
    4: "moralization",
    5: "accuracy_nudge",
    6: "positive_emotions",
}

# tweet code 1-20 -> (Info block description, Affect tag, flow group, deposit file, type, k)
TWEETS: dict[int, tuple[str, str, str, str, str, int]] = {}
for _k in range(1, 11):
    TWEETS[_k] = (
        f"Science - {_k} - Info",
        f"Sci_{_k}_Affect_1",
        f"FL_{31 + _k}",
        f"Science_{_k:02d}.jpg",
        "science",
        _k,
    )
    TWEETS[10 + _k] = (
        f"Action - {_k} - Info",
        f"Act_{_k}_Affect_1",
        f"FL_{41 + _k}",
        f"Action_{_k:02d}.jpg",
        "action",
        _k,
    )

# The corpus row (0-based, Climate_Disinformation_Corpus_OSF.csv) each tweet's words come
# from. Found by matching OCR of each picture against the corpus; --ocr re-asserts it.
CORPUS_ROW = {
    1: 52, 2: 6, 3: 42, 4: 67, 5: 58, 6: 66, 7: 5, 8: 46, 9: 7, 10: 54,
    11: 64, 12: 33, 13: 34, 14: 59, 15: 29, 16: 26, 17: 14, 18: 32, 19: 18, 20: 30,
}  # fmt: skip
CARD_TOP = "@"
CARD_TIME = "12:00 PM · Jun 1, 2021"
DESCRIPTION = (
    "A white tweet-style card: a round grey placeholder avatar at the top left with a bare '@' "
    "beside it (no name or handle), a grey three-dot menu at the top right, the post's text in "
    "large black type, and a small grey time stamp below it, over a thin grey rule. No likes, "
    "retweets, replies or buttons."
)

SENTINEL = "No stimulus was shown; the question was asked of everyone."
AFFECT_Q = (
    "In general, what kind of feelings do you have when you think about actions to mitigate "
    "climate change?"
)
TWEETS_LEAD = (
    f'You were then shown these tweets, one per page, and after each one asked "{AFFECT_Q}":'
)
THIS_TWEET = "You were then shown this tweet:"
LOGO = "(here the screen showed the Eden Reforestation Projects logo)"  # ours
TREE = "(here the screen showed a small picture of a green tree)"  # ours
WEPT_ANSWER = "Your answer is how many of the 8 pages you chose to complete."  # ours
WEPT_PAGES = 8
OUR_WORDS = [TWEETS_LEAD, THIS_TWEET, LOGO, TREE, WEPT_ANSWER, SENTINEL]


# ---------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------

_BLOCK_TAGS = r"(?:p|div|br|h[1-6]|li|ul|ol|table|tr|td|center)"
_IMG = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)[\"'][^>]*>", re.I)
_TYPO = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "…": "..."}
)
# Survey mechanics, dropped (see the docstring).
_MECHANICS = re.compile(
    r"\s*(?:You will be able to advance(?: the page)? shortly\.?|Click the blue arrow to begin\.|"
    r"Please click the arrow to begin\.)"
)


def typo(s: str) -> str:
    return s.translate(_TYPO)


def html_parts(s: str | None) -> list[tuple[str, str]]:
    """An HTML fragment as ("text", line) and ("img", url) parts, in screen order."""
    s = s or ""
    s = _IMG.sub(lambda m: f"\x00IMG:{html.unescape(m.group(1))}\x00", s)
    s = re.sub(rf"</?{_BLOCK_TAGS}\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = typo(html.unescape(s))
    out: list[tuple[str, str]] = []
    for part in s.split("\x00"):
        if part.startswith("IMG:"):
            out.append(("img", part[4:]))
            continue
        for line in part.split("\n"):
            line = _MECHANICS.sub("", line)
            line = re.sub(r"[ \t\r​]+", " ", line).strip()
            if line:
                out.append(("text", line))
    return out


@cache
def qsf() -> dict[str, Any]:
    return json.loads(QSF.read_text())


@cache
def questions() -> dict[str, dict[str, Any]]:
    return {
        e["PrimaryAttribute"]: e["Payload"] for e in qsf()["SurveyElements"] if e["Element"] == "SQ"
    }


@cache
def blocks() -> dict[str, dict[str, Any]]:
    payload = next(e for e in qsf()["SurveyElements"] if e["Element"] == "BL")["Payload"]
    listed = list(payload.values()) if isinstance(payload, dict) else payload
    return {b["Description"].replace("\xa0", " "): b for b in listed if "Description" in b}


def block_questions(desc: str) -> list[dict[str, Any]]:
    qs = questions()
    return [
        qs[el["QuestionID"]]
        for el in blocks()[desc]["BlockElements"]
        if el["Type"] == "Question" and qs[el["QuestionID"]]["QuestionType"] != "Timing"
    ]


def by_tag(tag: str) -> dict[str, Any]:
    found = [p for p in questions().values() if p.get("DataExportTag") == tag]
    assert len(found) == 1, (tag, len(found))
    return found[0]


def page(desc: str) -> str:
    """A display block's words, one line per paragraph; asserted to hold no picture."""
    lines: list[str] = []
    for p in block_questions(desc):
        assert p["QuestionType"] == "DB", (desc, p["DataExportTag"])
        parts = html_parts(p["QuestionText"])
        assert all(k == "text" for k, _ in parts), desc
        lines.extend(v for _, v in parts)
    assert lines, desc
    return "\n".join(lines)


def _one(p: dict[str, Any]) -> str:
    parts = html_parts(p["QuestionText"])
    assert all(k == "text" for k, _ in parts), p["DataExportTag"]
    return " ".join(v for _, v in parts)


def _label(s: str) -> str:
    return " ".join(v for k, v in html_parts(s) if k == "text")


# ---------------------------------------------------------------------------
# The flow
# ---------------------------------------------------------------------------


@cache
def flow() -> dict[str, Any]:
    payload: dict[str, Any] = next(e for e in qsf()["SurveyElements"] if e["Element"] == "FL")[
        "Payload"
    ]
    return payload


def _find(node: dict[str, Any], flow_id: str) -> dict[str, Any] | None:
    if node.get("FlowID") == flow_id:
        return node
    for c in node.get("Flow", []):
        hit = _find(c, flow_id)
        if hit is not None:
            return hit
    return None


def _block_name(node: dict[str, Any]) -> str:
    ids = {b["ID"]: d for d, b in blocks().items()}
    return ids[node["ID"]]


def check_flow() -> None:
    """The structure the docstring describes, read off the .qsf."""
    root = flow()
    top = [
        (n["Type"], _block_name(n) if n["Type"] in ("Block", "Standard") else n["FlowID"])
        for n in root["Flow"]
    ]
    names = [t[1] for t in top]
    for before, after in [
        ("Demographics", "FL_5"),
        ("FL_5", "Attention Check"),
        ("Attention Check", "FL_8"),
        ("FL_8", "FL_9"),
        ("FL_9", "Manipulation_Check"),
        ("Manipulation_Check", "FL_11"),
        ("FL_11", "FL_12"),
        ("FL_12", "FL_13"),
        ("FL_13", "CCB"),
        ("CCB", "WEPT_Info"),
        ("WEPT-8", "MIST"),
    ]:
        assert names.index(before) < names.index(after), (before, after)
    # the randomiser: one of nine embedded-data settings, evenly
    rnd = _find(root, "FL_8")
    assert rnd is not None and rnd["SubSet"] == 1 and rnd["EvenPresentation"] is True
    values = sorted(int(n["EmbeddedData"][0]["Value"]) for n in rnd["Flow"])
    assert values == [-1, 0, 1, 2, 3, 4, 5, 6, 7], values  # 7: never drawn in the UK file
    # inoculations: Condition >= 1, then each k its own two blocks
    fl9 = _find(root, "FL_9")
    assert fl9 is not None and '"RightOperand": "1"' in json.dumps(fl9["BranchLogic"])
    assert [_block_name(n) for n in fl9["Flow"][:3]] == [
        "Instructions Block - Inoculation",
        "Inoculation_Opening",
        "Inoculation_Warning",
    ]
    for k in range(1, 7):
        br = fl9["Flow"][2 + k]
        assert f'"RightOperand": "{k}"' in json.dumps(br["BranchLogic"]), k
        assert [_block_name(n) for n in br["Flow"]] == [f"Inoculation_{k}_1", f"Inoculation_{k}_2"]
    fl11, fl12, fl13 = (_find(root, f) for f in ("FL_11", "FL_12", "FL_13"))
    assert fl11 and '"Operator": "EqualTo", "RightOperand": "0"' in json.dumps(fl11["BranchLogic"])
    assert [_block_name(n) for n in fl11["Flow"]] == ["Post instructions - Control"]
    assert fl12 and '"RightOperand": "1"' in json.dumps(fl12["BranchLogic"])
    assert [_block_name(n) for n in fl12["Flow"]] == ["Post instructions - Inoculation"]
    assert fl13 and '"GreaterThanOrEqual", "RightOperand": "0"' in json.dumps(fl13["BranchLogic"])
    tweets = _find(root, "FL_29")
    assert tweets is not None and tweets["SubSet"] == 20
    for code, (info, _, group, *_rest) in TWEETS.items():
        g = _find(tweets, group)
        assert g is not None, (code, group)
        names = [_block_name(n) for n in g["Flow"] if n["Type"] == "Standard"]
        assert names == [info, info.replace("Info", "Affect")], (code, names)


# ---------------------------------------------------------------------------
# The arms
# ---------------------------------------------------------------------------


def inoculation_pages(k: int) -> list[str]:
    return [
        page("Instructions Block - Inoculation"),
        page("Inoculation_Opening"),
        page("Inoculation_Warning"),
        page(f"Inoculation_{k}_1"),
        page(f"Inoculation_{k}_2"),
    ]


def pre_tweet_pages(cond: int) -> list[str]:
    """Everything shown after randomisation and before the first tweet (outcomes aside)."""
    if cond == 0:
        return [page("Post instructions - Control")]
    return [*inoculation_pages(cond), page("Post instructions - Inoculation")]


def check_pages() -> None:
    for k in range(1, 7):
        text = "\n".join(inoculation_pages(k))
        assert "advance" not in text and "arrow" not in text, k
        assert "${" not in text
    for c in range(0, 7):
        assert "arrow" not in "\n".join(pre_tweet_pages(c)), c


# ---------------------------------------------------------------------------
# The tweets
# ---------------------------------------------------------------------------


def _graphic(code: int) -> str:
    """The Qualtrics graphic id the tweet's Info block shows (exactly one picture)."""
    qs = block_questions(TWEETS[code][0])
    assert len(qs) == 1
    parts = html_parts(qs[0]["QuestionText"])
    imgs = [v for k, v in parts if k == "img"]
    assert len(imgs) == 1 and not [v for k, v in parts if k == "text"], code
    m = re.fullmatch(r"https://fpse\.qualtrics\.com/CP/Graphic\.php\?IM=(IM_\w+)", imgs[0])
    assert m, imgs[0]
    return m.group(1)


def image_id(code: int) -> str:
    _, _, _, _, kind, k = TWEETS[code]
    return f"{STUDY_ID}_{kind}_{k}"


def picture_file(code: int) -> Path:
    return IMG_DIR / f"{_graphic(code)}.jpg"


@cache
def corpus() -> pd.DataFrame:
    return pd.read_csv(CORPUS, encoding="cp1252")


def body(code: int) -> str:
    """The tweet's words: the corpus text, typography normalised, whitespace collapsed."""
    text = str(corpus().loc[CORPUS_ROW[code], "text_clean"])
    return re.sub(r"\s+", " ", typo(text)).strip()


def text_in_image(code: int) -> str:
    return f"{CARD_TOP} / {body(code)} / {CARD_TIME}"


def quoted(code: int) -> str:
    """The tweet's words as a row quotes them: square brackets made round (rule 21)."""
    return '"' + body(code).replace("[", "(").replace("]", ")") + '"'


def _jpeg_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    i = 2
    while i < len(data):
        assert data[i] == 0xFF, path
        marker = data[i + 1]
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5 : i + 9])
            return w, h
        i += 2 + length
    raise AssertionError(f"no frame header in {path}")


def prep() -> None:
    """Fetch every tweet picture from the survey's own graphic URL."""
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    for code in TWEETS:
        g = _graphic(code)
        dest = picture_file(code)
        r = subprocess.run(
            ["curl", "-sL", "--max-time", "60", "-o", str(dest), "-w", "%{http_code} %{content_type}",
             f"https://fpse.qualtrics.com/CP/Graphic.php?IM={g}"],
            capture_output=True, text=True, check=False,
        )  # fmt: skip
        assert r.stdout == "200 image/jpeg", (code, r.stdout)
        print(f"{image_id(code)}  {g}  {hashlib.sha256(dest.read_bytes()).hexdigest()[:16]}")


def verify_pictures() -> None:
    """Each served picture has its deposit twin's pixel size; the words are --ocr's check."""
    for code, (_, _, _, dep, _, _) in TWEETS.items():
        assert _jpeg_size(picture_file(code)) == _jpeg_size(DEPOSIT_TWEETS / dep), code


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
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY])
        }
    }
    out[path] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""


def fold(text: str) -> str:
    """What OCR can tell apart: letters and digits, case and look-alikes folded."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.translate(str.maketrans({"l": "i", "|": "i", "1": "i", "0": "o"}))
    return re.sub(r"[^a-z0-9]", "", text)


def run_ocr() -> list[str]:
    """OCR the served and the deposit pictures; each must read as its tweet's body and time."""
    paths = {code: (picture_file(code), DEPOSIT_TWEETS / TWEETS[code][3]) for code in TWEETS}
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for pair in paths.values() for p in pair]],
            check=True, capture_output=True,
        )  # fmt: skip
    raw = json.loads(res.stdout)
    read: dict[str, dict[str, str]] = {}
    problems = []
    for code, pair in paths.items():
        read[image_id(code)] = {}
        for which, p in zip(("served", "deposit"), pair, strict=True):
            lines = [ln["text"] for ln in sorted(raw[str(p)], key=lambda ln: ln["y"])]
            text = " ".join(lines)
            read[image_id(code)][which] = text
            if fold(text) != fold(body(code) + CARD_TIME):
                problems.append(f"{image_id(code)} {which}: OCR {text!r}")
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    # the corpus row is the only one whose words are this tweet's
    folded = [fold(str(t)) for t in corpus()["text_clean"]]
    for code, row in CORPUS_ROW.items():
        if [i for i, f in enumerate(folded) if f == folded[row]] != [row]:
            problems.append(f"{image_id(code)}: corpus row {row} is not unique")
    return problems


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

MIST_TAGS = {  # .qsf choice -> the UK export's column (ChoiceDataExportTags)
    str(i): t
    for i, t in enumerate(
        [f"T_Support_{k}" for k in range(1, 6)]
        + ["T_Delaying_1", "T_Delaying_2", "T_Delay_3", "T_Delay_4", "T_Delay_5"]
        + [f"F_Support_{k}" for k in range(1, 6)]
        + [f"F_Delay_{k}" for k in range(1, 6)],
        1,
    )
}
GENDER = {0: "Male", 1: "Female", 2: "Non-binary / third gender"}  # 999 "Prefer not to say"
IDEOLOGY_ENDS = ("Extreme Liberalism/Left", "Extreme Conservativism/Right")


@cache
def sample() -> pd.DataFrame:
    """The authors' UK sample: completes, first 568 in file order."""
    d = pd.read_csv(UK_RAW, low_memory=False)
    done = d[d["T_Delay_3"].notna()]
    assert len(done) == 576, len(done)
    s = done.iloc[:N_PEOPLE].reset_index(drop=True)
    assert (s["Country"] == "UK").all() and (s["UserLanguage"] == "EN").all()
    assert s["ResponseId"].is_unique and s["ui"].is_unique
    assert s["Condition"].astype(int).value_counts().to_dict() == ARM_N
    return s


def check_data() -> None:
    s = sample()
    cond = s["Condition"].astype(int)
    pos = s[[f"FL_29_DO_{TWEETS[c][2]}" for c in TWEETS]]
    aff = s[[TWEETS[c][1] for c in TWEETS]]
    shown = cond >= 0
    assert pos[shown].notna().all().all() and pos[~shown].isna().all().all()
    assert aff[shown].notna().all().all() and aff[~shown].isna().all().all()
    for _, r in pos[shown].iterrows():
        assert sorted(r.astype(int)) == list(range(1, 21))
    assert aff[shown].stack().between(0, 100).all()
    assert (aff[shown].stack() % 1 == 0).all()
    # questionnaire codes as the .qsf declares them
    assert set(s["Gender"].astype(int)) <= {0, 1, 2, 999}
    assert set(s["Education"].astype(int)) <= {1, 2, 3, 4, 999}
    assert set(s["Pol_ideo"].astype(int)) <= set(range(1, 11))
    assert s["Age"].between(18, 100).all() and (s["Age"] % 1 == 0).all()
    threat = s[[f"Threat_{k}" for k in range(1, 5)]]
    assert threat.notna().all().all() and threat.stack().isin(range(1, 8)).all()
    ccb = s[list(ccb_tags().values())]
    assert ccb.notna().all().all() and ccb.stack().isin(range(1, 6)).all()
    mist = s[list(MIST_TAGS.values())]
    assert mist.notna().all().all() and mist.stack().isin([0, 1]).all()


def ccb_tags() -> dict[str, str]:
    p = by_tag("CCB")
    out: dict[str, str] = {k: p["ChoiceDataExportTags"][k] for k in p["ChoiceOrder"]}
    return out


def ideology(v: Any) -> str:
    lo, hi = IDEOLOGY_ENDS
    return f"{int(v)} out of 10 (1 - {lo}, 10 - {hi})"


def education_labels() -> dict[int, str]:
    p = by_tag("Education")
    return {int(p["RecodeValues"][k]): _label(v["Display"]) for k, v in p["Choices"].items()}


def persona(s: pd.DataFrame) -> pd.DataFrame:
    edu = education_labels()
    assert edu[999] == "Prefer not to answer"
    lo, hi = (_label(by_tag("Pol_ideo")["Choices"][k]["Display"]) for k in ("1", "10"))
    assert (lo, hi) == IDEOLOGY_ENDS
    g = by_tag("Gender")
    assert {int(g["RecodeValues"][k]): _label(v["Display"]) for k, v in g["Choices"].items()} == {
        **GENDER,
        999: "Prefer not to say",
    }
    return pd.DataFrame(
        {
            "age": s["Age"].astype(int),
            "gender": s["Gender"].astype(int).map(GENDER),
            "education": s["Education"].astype(int).map(lambda c: None if c == 999 else edu[c]),
            "ideology": s["Pol_ideo"].map(ideology),
        }
    )


def order(r: pd.Series) -> list[int]:
    """The person's tweet codes in the order shown (FL_29_DO positions)."""
    pos = {c: int(r[f"FL_29_DO_{TWEETS[c][2]}"]) for c in TWEETS}
    return sorted(pos, key=lambda c: pos[c])


def tweets_listed(codes: list[int]) -> str:
    return TWEETS_LEAD + "\n" + "\n".join(quoted(c) for c in codes)


def derive_threat() -> pd.DataFrame:
    s = sample()
    out = pd.DataFrame({"participant_id": s["ResponseId"], "cond": s["Condition"].astype(int)})
    for k in range(1, 5):
        out[f"threat_{k}"] = s[f"Threat_{k}"].astype(int)
    return pd.concat([out, persona(s)], axis=1)


def wept_pages(s: pd.DataFrame) -> pd.Series:
    conf = s[[f"WEPT{i}confirm" for i in range(1, WEPT_PAGES + 1)]]
    out = []
    for _, row in conf.iterrows():
        seq = list(row)
        n = 0
        while n < WEPT_PAGES and seq[n] == 1:
            n += 1
        rest = seq[n:]
        assert not rest or (rest[0] == 2 and all(pd.isna(x) for x in rest[1:])), seq
        out.append(n)
    return pd.Series(out, index=s.index)


def derive_posttest() -> pd.DataFrame:
    s = sample()
    out = pd.DataFrame({"participant_id": s["ResponseId"], "cond": s["Condition"].astype(int)})
    out["tweets_shown"] = [
        tweets_listed(order(r)) if int(r["Condition"]) >= 0 else None for _, r in s.iterrows()
    ]
    for i, tag in enumerate(ccb_tags().values(), 1):
        out[f"ccb_{i}"] = s[tag].astype(int)
    out["wept"] = wept_pages(s)
    for i, tag in MIST_TAGS.items():
        out[f"truth_{i}"] = s[tag].astype(int).map({1: 1, 0: 2})
    return pd.concat([out, persona(s)], axis=1)


def derive_tweets() -> pd.DataFrame:
    s = sample()
    per = persona(s)
    recs = []
    for i, r in s.iterrows():
        if int(r["Condition"]) < 0:
            continue
        seq = order(r)
        for k, code in enumerate(seq, 1):
            before = THIS_TWEET if k == 1 else tweets_listed(seq[: k - 1]) + "\n\n" + THIS_TWEET
            recs.append(
                {
                    "participant_id": r["ResponseId"],
                    "cond": int(r["Condition"]),
                    "tweet": code,
                    "position": k,
                    "tweets_before": before,
                    "affect": int(r[TWEETS[code][1]]),
                    **per.loc[i].to_dict(),
                }
            )
    return pd.DataFrame(recs)


# ---------------------------------------------------------------------------
# Outcomes
# ---------------------------------------------------------------------------


def threat_outcomes() -> list[dict[str, Any]]:
    p = by_tag("Threat")
    stem = _one(p)
    labels = [_label(p["Answers"][k]["Display"]) for k in p["AnswerOrder"]]
    # the screen labels the ends and prints each point's number in brackets
    assert labels == [
        "Strongly disagree [1]", "[2]", "[3]", "[4]", "[5]", "[6]", "Strongly agree [7]"
    ], labels  # fmt: skip
    out = []
    for i, k in enumerate(p["ChoiceOrder"]):
        assert p["ChoiceDataExportTags"][k] == f"Threat_{int(k)}"
        out.append(
            {
                "var": f"threat_{int(k)}",
                "task_num": i,
                "question": f"{stem} {_label(p['Choices'][k]['Display'])}",
                "scale": {
                    "min": 1,
                    "max": 7,
                    "min_label": "Strongly disagree",
                    "max_label": "Strongly agree",
                },
                "response_recode": {c: c for c in range(1, 8)},
            }
        )
    return out


def _wept_text() -> str:
    def with_pictures(p: dict[str, Any], clauses: list[str]) -> str:
        parts = html_parts(p["QuestionText"])
        imgs = [k for k, _ in parts if k == "img"]
        assert len(imgs) == len(clauses), p["DataExportTag"]
        it = iter(clauses)
        return "\n".join(next(it) if k == "img" else v for k, v in parts)

    return "\n\n".join(
        [
            _one(by_tag("WEPT_Instructions")) + "\n" + _one(by_tag("WEPTdemo1")),
            with_pictures(by_tag("WEPTtree Instruction"), [LOGO]),
            _one(by_tag("WEPT Instructions2")),
            with_pictures(by_tag("WEPT1confirm"), [TREE]),
            WEPT_ANSWER,
        ]
    )


def posttest_outcomes() -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    ccb = by_tag("CCB")
    assert ccb["RecodeValues"] == {"20": 1, "21": 2, "22": 3, "23": 4, "24": 5}
    labels = [_label(ccb["Answers"][k]["Display"]) for k in ccb["AnswerOrder"]]
    assert labels[0] == "Strongly disagree" and labels[2] == "Neither agree nor disagree"
    assert labels[4] == "Strongly agree"
    stem = _one(ccb)
    for i, k in enumerate(ccb["ChoiceOrder"], 1):
        out.append(
            {
                "var": f"ccb_{i}",
                "question": f"{stem} {_label(ccb['Choices'][k]['Display'])}",
                "scale": {
                    "min": 1,
                    "max": 5,
                    "min_label": labels[0],
                    "mid_label": labels[2],
                    "max_label": labels[4],
                },
                "response_recode": {c: c for c in range(1, 6)},
            }
        )
    out.append(
        {
            "var": "wept",
            "question": _wept_text(),
            "scale": {"min": 0, "max": WEPT_PAGES},
            "response_recode": {c: c for c in range(WEPT_PAGES + 1)},
        }
    )
    mist = by_tag("MIST")
    assert mist["ChoiceDataExportTags"] == MIST_TAGS
    assert mist["RecodeValues"] == {"1": "1", "2": "0"}
    real, false = (_label(mist["Answers"][k]["Display"]) for k in mist["AnswerOrder"])
    assert (real, false) == ("Real", "False")
    intro = html_parts(by_tag("MIST_Instr")["QuestionText"])
    assert all(k == "text" for k, _ in intro)
    head = "\n".join(v for _, v in intro)
    stem = _one(mist)
    for k in mist["ChoiceOrder"]:
        out.append(
            {
                "var": f"truth_{k}",
                "question": f"{head}\n\n{stem}\n{_label(mist['Choices'][k]['Display'])}",
                "scale": {"min": 1, "max": 2, "min_label": real, "max_label": false},
                "response_recode": {1: 1, 2: 2},
            }
        )
    for i, o in enumerate(out):
        o["task_num"] = i
    return [
        {k: o[k] for k in ("var", "task_num", "question", "scale", "response_recode")} for o in out
    ]


def tweet_outcomes() -> list[dict[str, Any]]:
    qs = {_one(by_tag(TWEETS[c][1].removesuffix("_1"))) for c in TWEETS}
    assert qs == {AFFECT_Q}, qs
    p = by_tag("Sci_1_Affect")
    labels = [_label(p["Labels"][k]["Display"]) for k in sorted(p["Labels"], key=int)]
    assert labels == ["Very negative", "Negative", "Neutral", "Positive", "Very positive"]
    assert p["Configuration"]["CSSliderMin"] == 0 and p["Configuration"]["CSSliderMax"] == 100
    return [
        {
            "var": "affect",
            "task_num": 0,
            "question": AFFECT_Q,
            "scale": {
                "min": 0,
                "max": 100,
                "min_label": labels[0],
                "mid_label": labels[2],
                "max_label": labels[4],
            },
            "response_recode": {c: c for c in range(101)},
        }
    ]


# ---------------------------------------------------------------------------
# Recipes
# ---------------------------------------------------------------------------

PERSONA_MAP = {"age": "age", "gender": "gender", "education": "education", "ideology": "ideology"}


def _head(experiment: str, title: str, data_file: str, lead: str) -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": experiment,
        "title": title,
        "data_file": data_file,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"{CITATION}\n\n{lead}\n\nGENERATED by scripts/gen_osf_m58zx.py; its docstring "
        "follows.\n\n" + (__doc__ or "").strip(),
    }


def _tail() -> dict[str, Any]:
    return {
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


CONSIDERED = {
    "FL_8_DO_FL_155 .. FL_8_DO_FL_162": "the randomiser's display record of the nine "
    "Condition settings; Condition is the assignment",
    "FL_5_DO_CRT, FL_5_DO_Affect_T1, CRT_DO_*": "order of the pre-treatment blocks, before "
    "randomisation",
    "Threat_DO_*, CCB_DO_*, MIST_DO_*, MIST_ADO_*, WEPT*nums_DO_*": "item order within a "
    "matrix; each item is its own row",
}


def recipe_threat() -> dict[str, Any]:
    arms = [
        {
            "raws": [-1, 0],
            "condition_num": 0,
            "factors": {"inoculation": "none"},
            "text": SENTINEL,
        }
    ]
    for k in range(1, 7):
        arms.append(
            {
                "raw": k,
                "condition_num": k,
                "factors": {"inoculation": ARMS[k]},
                "text": "\n\n".join(inoculation_pages(k)),
            }
        )
    r = _head(
        "threat",
        "Inoculating against climate disinformation (UK): one of six inoculation messages or "
        "none, then four items on wanting to defend one's climate beliefs (MSI panel, 2023)",
        f"{STUDY_ID}_threat.csv",
        "THIS RECIPE: the manipulation-check items (Threat_1-4), asked after the inoculation "
        "pages and before any tweet. Arms -1 and 0 had seen nothing yet and are one condition.",
    )
    r["condition"] = {
        "source_var": "cond",
        "factors": ["inoculation"],
        "considered_and_rejected": CONSIDERED,
        "arms": arms,
    }
    r["outcomes"] = threat_outcomes()
    return r | _tail()


def recipe_posttest() -> dict[str, Any]:
    arms: list[dict[str, Any]] = [
        {"raw": -1, "condition_num": 0, "factors": {"arm": ARMS[-1]}, "text": SENTINEL}
    ]
    for c in range(0, 7):
        arms.append(
            {
                "raw": c,
                "condition_num": c + 1,
                "factors": {"arm": ARMS[c]},
                "text": "\n\n".join(pre_tweet_pages(c)) + "\n\n{{tweets_shown}}",
            }
        )
    r = _head(
        "posttest",
        "Inoculating against climate disinformation (UK): no tweets, or twenty climate-"
        "disinformation tweets after one of six inoculation messages or none, then climate "
        "beliefs, a tree-planting effort task and twenty true/false climate statements (MSI "
        "panel, 2023)",
        f"{STUDY_ID}_posttest.csv",
        "THIS RECIPE: the outcomes after the tweets (CCB, WEPT, the truth items), all eight "
        "arms; the tweets are narrated in each person's recorded order through the fill "
        "tweets_shown.",
    )
    r["condition"] = {
        "source_var": "cond",
        "factors": ["arm"],
        "considered_and_rejected": CONSIDERED,
        "arms": arms,
    }
    r["outcomes"] = posttest_outcomes()
    r = r | _tail()
    r["value_fills"] = {"tweets_shown": {"var": "tweets_shown", "kind": "text"}}
    return r


def recipe_tweets() -> dict[str, Any]:
    arms = []
    for c in range(0, 7):
        lead = "\n\n".join(pre_tweet_pages(c))
        for code in TWEETS:
            _, _, _, _, kind, k = TWEETS[code]
            arms.append(
                {
                    "raw_values": {"cond": c, "tweet": code},
                    "condition_num": c * 20 + code - 1,
                    "factors": {
                        "inoculation": "none" if c == 0 else ARMS[c],
                        "tweet": f"{kind}_{k}",
                    },
                    "text": f"{lead}\n\n{{{{tweets_before}}}}\n{quoted(code)}\n<image>",
                    "images": [image_id(code)],
                }
            )
    r = _head(
        "tweets",
        "Inoculating against climate disinformation (UK): after one of six inoculation messages "
        "or none, twenty climate-disinformation tweets (pictures) in a random order, feelings "
        "about climate mitigation actions rated after each (MSI panel, 2023)",
        f"{STUDY_ID}_tweets.csv",
        "THIS RECIPE: the feelings rating after each tweet, one row per person per tweet, arms "
        "0-6 (arm -1 saw no tweets). Each row carries the tweets seen before it through the "
        "fill tweets_before, in the person's recorded order.",
    )
    r["condition"] = {
        "source_vars": ["cond", "tweet"],
        "factors": ["inoculation", "tweet"],
        "considered_and_rejected": {
            **CONSIDERED,
            "position": "the tweet's place in the person's order (FL_29_DO); it reaches the "
            "text through tweets_before",
        },
        "arms": arms,
    }
    r["outcomes"] = tweet_outcomes()
    r = r | _tail()
    r["value_fills"] = {"tweets_before": {"var": "tweets_before", "kind": "text"}}
    return r


class _Dumper(yaml.SafeDumper):
    pass


def dump(r: dict[str, Any]) -> str:
    return yaml.dump(r, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, Any]]:
    verify_pictures()
    out: dict[str, dict[str, Any]] = {}
    for code in TWEETS:
        f = picture_file(code)
        g = _graphic(code)
        info, _, _, dep, _, _ = TWEETS[code]
        out[image_id(code)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
            "source": f"https://fpse.qualtrics.com/CP/Graphic.php?IM={g}, the graphic survey "
            f"block '{info}' displays (OSF m58zx, Materials/Main_Survey_Spampatti_et_al.qsf), "
            "fetched 17 Dec 2026; the same picture as the deposit's Materials/Tweet_Images/"
            f"{dep} (same size and words; re-encoded by Qualtrics). Words from the authors' "
            f"corpus, Stimuli_Validation/Climate_Disinformation_Corpus_OSF.csv row {CORPUS_ROW[code]}.",
            "licence": "A picture from the survey of OSF m58zx, which sets no licence; the "
            "authors' rendering of a post in their disinformation corpus. Not redistributed.",
            "text_in_image": text_in_image(code),
            "description": DESCRIPTION,
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


# ---------------------------------------------------------------------------


def outputs() -> dict[Path, str]:
    check_flow()
    check_pages()
    check_data()
    return {
        RAW / f"{STUDY_ID}_threat.csv": derive_threat().to_csv(index=False),
        RAW / f"{STUDY_ID}_posttest.csv": derive_posttest().to_csv(index=False),
        RAW / f"{STUDY_ID}_tweets.csv": derive_tweets().to_csv(index=False),
        TEXT_RECIPES / f"{STUDY_ID}_threat.yaml": dump(recipe_threat()),
        TEXT_RECIPES / f"{STUDY_ID}_posttest.yaml": dump(recipe_posttest()),
        IMAGE_RECIPES / f"{STUDY_ID}_tweets.yaml": dump(recipe_tweets()),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="fetch the pictures")
    ap.add_argument("--ocr", action="store_true", help="re-read every picture (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    args = ap.parse_args()
    if args.prep:
        prep()
        return 0
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or f"OCR agrees with all {2 * len(TWEETS)} pictures")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(TWEETS)} {STUDY_ID} entries)")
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
