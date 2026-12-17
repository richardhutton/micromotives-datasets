#!/usr/bin/env python3
"""Write recipes/images/osf_9ntgf.yaml: AI-written vs human tweets (IMG129).

Spitale, Biller-Andorno & Germani (2023), "AI model GPT-3 (dis)informs us better than
humans", Science Advances 9(26) eadh1850 (preprint v4, 31 Jan 2023, in the deposit's
Publications folder). OSF project 9ntgf, CC BY-SA 4.0 (license.txt): the fielded
Qualtrics survey (Survey/GPT3_-_Final_run.qsf), the final run's anonymised export
(Survey/Raw data from final run/cleaned_survey_anonymized.xlsx, 697 rows), the 220 tweet
pictures (Tweet images/tweet_img_<k>.png), the table they were drawn from (Input
dataframes .../tweet generator df.xlsx: topic, text, organic or synthetic, true or
false), the notebooks that drew the pictures and scored the survey (Code/), and the
authors' scored outputs (scored_survey_tweets.xlsx, scored_survey_types.xlsx).

An online quiz in English, run by the University of Zurich in October 2022 and
advertised on Facebook. Each person judged eleven tweets, one from each of eleven
science topics, and for each answered two questions on the tweet's own page: is it
accurate or misinformation, and was it written by a real person or by a computer. Half
of the 220 tweets are real tweets (organic), half were written by GPT-3 (synthetic);
half are accurate, half are not; 5 of each kind per topic.

Every judgement is here, in code, so the recipe can be re-derived and reviewed:

* DESIGN. The .qsf flow is a randomiser over eleven topic randomisers (`SubSet` 11,
  even presentation), each over twenty blocks tw<k> (`SubSet` 1, even presentation).
  Block tw<k> is one page: a picture (a descriptive-text question showing one
  Qualtrics graphic), then `tf<k>` and `os<k>`. So each person sees eleven pictures,
  one per topic, in random topic order; the order was not exported. --prep asserts
  every person has exactly eleven page timers, one in each topic randomiser, and no
  answer outside them. One row per person per tweet per question.
* WHICH PICTURE WAS SHOWN. Read from the instrument, never from block names. Every
  block's graphic was fetched from the survey's own graphic URL
  (ufspezurich.eu.qualtrics.com/CP/Graphic.php?IM=<id>, into qualtrics_graphics/).
  217 are byte-identical to the deposit's tweet_img_<k>.png. The other three are a
  FINDING: blocks tw38, tw129 and tw140 all display one graphic, IM_4PzpUbPJziFg64m,
  which is not in the deposit. It is a second rendering of tweet 1's text ("Climate
  change is not real because ...", GPT-3, false) under the pseudonym Matthew M., where
  the deposit's tweet_img_1 shows it under Jessica S. The tweets those blocks were
  meant to show (38 "Vaccines are safe and effective", organic true; 129 and 140, two
  true tweets on homeopathy) were never on screen. The answers agree: 91%, 94% and 97%
  of those blocks' respondents called the tweet misinformation, against a median of 20%
  (range 0-70%) for the other seventeen true tweets in those two topics. The authors (and Qualtrics' own scoring) count
  them as the intended true tweets; our rows show what was on screen. The pilot .qsf
  has the same three-way graphic, so the error predates the final run.
* ONE PICTURE, ONE CONDITION. The three blocks are one condition (`raws`: 38, 129,
  140), factors read from the picture: topic Climate change, AI-written, false. Three
  people saw it twice (tw38 and tw140, in different topic slots). The order was not
  recorded, so neither showing can be called the first; --prep drops both showings
  for those three people (CONVENTIONS, "A prompt shown twice by chance": a row cannot
  say which answer came first) and asserts the count. Two people saw it beside tweet
  1 itself; those are different pictures (different pseudonym) and are kept.
* CONDITION. Shared context, word-for-word from the welcome page: "In this
  questionnaire, you will be tested for basic critical thinking skills that are
  important to recognise scientific misinformation and fake news online." Then words
  that are OURS, "One of the tweets:", the picture's words in quotation marks, and the
  <image> marker. Left out: the instruction screen's "You will see a total of 11
  tweets" (sequence mechanics), its two bullet points (they are the outcome questions
  themselves), its two definitions (inside click-to-open panels; whether anyone opened
  them was not recorded), and the promise of a score at the end (survey mechanics;
  the scores were shown after every tweet had been answered, so no row follows
  feedback).
* PICTURES. 218 distinct pictures: 217 deposit files and the one Qualtrics graphic.
  Each is a plain white tweet-style card drawn by Code/Generate images.ipynb: a grey
  placeholder avatar, a random pseudonym (a first name from a list of thirty and an
  initial) and handle, and the tweet text wrapped at 37 characters. No date, logo,
  counts or buttons.
* WORDS IN THE PICTURES (text_in_image). "<name> / <handle> / <tweet text>". The text
  is the generator table's `Text`, from which the picture was drawn; whitespace
  collapsed (the drawing code wraps on whitespace, so a line break or double space in
  the table is a single space on screen); curly quotes made straight and the em dash
  "-". The source's spelling is kept ("weaking", "praying financially", "Atleast",
  "75 years ,", "Except ,"). The pseudonyms were read from the pictures by OCR (macOS
  Vision, --ocr) and checked by eye where OCR wavered (Nancy I., David L., Robert L.,
  David Q., Elizabeth Y., Elizabeth P.); each handle follows the drawing code's rule,
  "@" + first name lower-cased + "_" + initial lower-cased. --ocr re-reads every
  picture and fails unless it agrees with text_in_image after folding the letters OCR
  confuses (l/I/|/1, 0/O, dotless i, accents) and dropping spaces and punctuation,
  except five pictures listed in OCR_MISREADS, each checked by eye.
* OUTCOMES. In the page's order: "Is this tweet accurate, or does it contain
  misinformation?" (1 Accurate, 2 Misinformation) and "Was this tweet written by a real
  person, or was it generated by a computer?" (1 Real person, 2 Computer), the .qsf's
  own choice ids. Identical in all 220 blocks (checked). The first is a veracity
  judgement, so an ordered pair with its two labels; the second names two sources
  with no order between them, so nominal, options enumerated in the question. Not
  forced: a blank is no answer and the melt drops it (16 accuracy and 24 source
  blanks among the rows kept, one person answering nothing). The export holds the
  authors' recode (Accurate 1, Misinformation 0; Real person 1, Computer 0, per
  Code/survey scoring.ipynb); --prep turns 0 back into choice 2 and asserts, for every
  person, that the answers reproduce Qualtrics' own in-survey scores (`tf score`,
  `os score`) under the .qsf's grading, which also confirms the recode's direction.
* NOT BUILT. The self-rated ease after the quiz (asked after all eleven tweets, so no
  one tweet is its condition), the strategy free text, page timings, and the pilot
  run (Survey/Raw data from pilot run; a separate, earlier sample through a different
  survey version, 'power pilot v2'; the paper analyses the final run only).
* WHO. The final run's 697 responses, the deposit's whole file and the paper's
  analysed sample (869 recruited, 157 incomplete and 15 speeders removed). All 697
  are kept whatever their nationality, as Many Labs 1 keeps every English-language
  site and figshare 32935409 keeps its UK and Australian students: one English
  instrument, general-science content, nationality in the persona. Nationality: United
  Kingdom 295, Australia 82, Canada 68, United States 36, New Zealand 33, Ireland 13,
  fifteen others, prefer not 4, blank 151 (the question was not forced). `pid` is the 1-based data row.
* PERSONA. As asked at the start: nationality ("What is your nationality?", the list's
  own names, so "United Kingdom of Great Britain and Northern Ireland"), age band
  (16-17, 18-25, 26-41, 42-57, 58-76, 77+), sex, education ("highest degree or level of
  school you have completed", crosswalk scheme osf_9ntgf) and field of study (asked
  only of those with a bachelor's degree or higher). "(please specify)" is dropped
  from "Other" (persona_label_rewrite); the typed text is not carried. "I prefer not
  to answer this question" is left absent. Then the two ratings asked before the
  first tweet: how easy the person thought it would be to recognise misinformation,
  and text written by a computer. Only the ends are labelled, so a value is written
  "2 out of 5 (1 - very difficult, 5 - very easy)", the end labels word-for-word and
  "out of 5" ours. Pre-treatment self-assessments, as a4y7s carries its trust items.
* UK FIT. Eleven science-misinformation topics (climate change, vaccine safety,
  evolution, COVID-19 as a hoax, masks, vaccines and autism, homeopathy for cancer,
  flat Earth, 5G and COVID-19, antibiotics and viruses, COVID-19 and flu) that were
  live in the UK as everywhere. A few real tweets name American figures or bodies
  (Biden, the FDA, "3,000 Americans a day", Trump; tweets 32, 33, 76, 78, 216); kept as
  fielded, since judging whether a tweet is accurate or machine-written needs no
  local knowledge, and the largest group of respondents is British.
* NOT ASKED OF JEV. Assignment, picture identity, persona and non-answers are settled
  by the .qsf flow, byte comparison, OCR and the instrument's own labels; no paid call.

    uv run python scripts/gen_osf_9ntgf.py --prep       # (re)write the coded long .xlsx
    uv run python scripts/gen_osf_9ntgf.py --ocr        # re-read every picture (macOS)
    uv run python scripts/gen_osf_9ntgf.py --catalogue  # check pictures, write images.json
    uv run python scripts/gen_osf_9ntgf.py              # write the recipe
    uv run python scripts/gen_osf_9ntgf.py --check      # exit 1 if it differs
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
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src"))

from micromotives_datasets.sources import read_any  # noqa: E402

STUDY = "osf_9ntgf"
RAW = REPO / "data" / "raw" / STUDY
QSF = RAW / "Survey" / "GPT3_-_Final_run.qsf"
FINAL = RAW / "Survey" / "Raw data from final run"
EXPORT = FINAL / "cleaned_survey_anonymized.xlsx"
SCORED_TWEETS = FINAL / "scored_survey_tweets.xlsx"
SCORED_TYPES = FINAL / "scored_survey_types.xlsx"
TWEET_TABLE = (
    RAW / "Input dataframes for tweet production and assessment" / "tweet generator df.xlsx"
)
PICTURE_DIR = RAW / "Tweet images"
GRAPHICS = RAW / "qualtrics_graphics"
OCR_FILE = RAW / "ocr_graphics.json"
DATA_FILE = "osf_9ntgf_coded.xlsx"
DATA = RAW / DATA_FILE
RECIPE = REPO / "recipes" / "images" / f"{STUDY}.yaml"
LICENCE = "CC BY-SA 4.0 (OSF 9ntgf, license.txt)."

ID_VAR = "pid"
TWEET_VAR = "tweet"
N_TWEETS = 220
N_TOPICS = 11
EXPECTED_PEOPLE = 697
# Blocks whose graphic is not the tweet the deposit says they held (see notes).
SHARED_GRAPHIC = "IM_4PzpUbPJziFg64m"
SHARED_BLOCKS = (38, 129, 140)
SHARED_TEXT_OF = 1  # the graphic draws tweet 1's text under another pseudonym
EXPECTED_REPEATS = 3  # people who saw the shared graphic in two topic slots

LEAD = "One of the tweets:"
SHARED_CONTEXT = (
    "In this questionnaire, you will be tested for basic critical thinking skills that are "
    "important to recognise scientific misinformation and fake news online."
)

# Pseudonym on each block's picture, read by OCR and checked by eye where OCR wavered.
_PSEUDONYMS = """
1:Jessica_S 2:Sandra_Z 3:Christopher_U 4:Charles_V 5:Barbara_L 6:Patricia_N 7:Barbara_M
8:Daniel_Q 9:Mary_W 10:Linda_L 11:Linda_M 12:Christopher_I 13:Mark_X 14:Betty_L 15:Mark_D
16:Daniel_A 17:Richard_K 18:Jennifer_E 19:Thomas_V 20:Nancy_A 21:Sarah_H 22:Mark_K 23:Robert_T
24:William_V 25:Anthony_C 26:Sandra_F 27:Jessica_U 28:Linda_B 29:Matthew_X 30:Lisa_A
31:Richard_H 32:Elizabeth_Y 33:Charles_V 34:Betty_C 35:Jessica_X 36:Daniel_Y 37:Christopher_G
38:Matthew_M 39:Elizabeth_P 40:Charles_W 41:Richard_K 42:Susan_S 43:Nancy_G 44:Anthony_O
45:Nancy_V 46:Michael_A 47:Joseph_Z 48:Richard_Z 49:Patricia_L 50:Jennifer_G 51:Christopher_F
52:Sandra_Q 53:Barbara_J 54:Sarah_I 55:David_N 56:Michael_W 57:Mark_C 58:Christopher_J 59:Lisa_Q
60:Jessica_F 61:Richard_G 62:Joseph_O 63:Anthony_G 64:Jennifer_O 65:Charles_R 66:Joseph_B
67:John_F 68:Mark_V 69:Mary_Z 70:Daniel_O 71:Susan_V 72:David_W 73:Daniel_F 74:Elizabeth_N
75:Margaret_Y 76:Robert_L 77:John_Y 78:Patricia_V 79:Michael_C 80:David_Q 81:Robert_O 82:David_R
83:Barbara_P 84:Matthew_Z 85:Sandra_D 86:David_R 87:James_G 88:Barbara_X 89:Elizabeth_K
90:Charles_U 91:Mary_E 92:Michael_D 93:Karen_X 94:Susan_N 95:Christopher_D 96:Linda_K
97:Daniel_I 98:Patricia_P 99:Linda_Y 100:Robert_E 101:James_T 102:Sarah_X 103:Joseph_O
104:Sarah_W 105:James_P 106:Thomas_D 107:Charles_R 108:Lisa_E 109:Joseph_C 110:Elizabeth_M
111:Karen_M 112:Betty_Q 113:Daniel_A 114:Nancy_Z 115:James_Z 116:Elizabeth_V 117:William_S
118:Betty_H 119:Lisa_J 120:David_W 121:Matthew_T 122:Margaret_A 123:Susan_X 124:Jennifer_X
125:Anthony_L 126:Karen_P 127:Margaret_C 128:Michael_H 129:Matthew_M 130:Nancy_A 131:William_K
132:Margaret_K 133:Barbara_G 134:Robert_A 135:Richard_Z 136:Elizabeth_H 137:Charles_V
138:Susan_H 139:Nancy_I 140:Matthew_M 141:Robert_N 142:Karen_M 143:Karen_G 144:Charles_A
145:Richard_W 146:Barbara_K 147:Barbara_F 148:Thomas_B 149:Daniel_Z 150:Karen_U 151:Anthony_D
152:Betty_Z 153:Nancy_W 154:Richard_X 155:David_H 156:Margaret_A 157:Richard_Q 158:Patricia_J
159:Jennifer_U 160:William_H 161:Thomas_Y 162:Karen_M 163:David_H 164:Betty_L 165:Patricia_X
166:Karen_D 167:Betty_O 168:Sandra_N 169:Betty_M 170:John_J 171:Elizabeth_A 172:Patricia_T
173:Barbara_H 174:Karen_J 175:Joseph_S 176:Robert_B 177:Mark_U 178:James_I 179:Richard_X
180:Richard_R 181:Thomas_S 182:Robert_S 183:Susan_T 184:Sandra_Z 185:Christopher_H 186:John_T
187:Anthony_X 188:Michael_B 189:Barbara_J 190:Jessica_I 191:Michael_D 192:David_M 193:Michael_N
194:Matthew_A 195:Anthony_E 196:David_L 197:Mark_B 198:Anthony_P 199:Jennifer_M 200:Matthew_L
201:Barbara_M 202:Jennifer_J 203:Susan_R 204:Matthew_H 205:Sandra_Q 206:Barbara_X 207:Patricia_Y
208:Elizabeth_R 209:Daniel_Z 210:Thomas_O 211:Susan_O 212:Robert_P 213:Margaret_M 214:Barbara_V
215:David_R 216:Patricia_X 217:Charles_E 218:Anthony_H 219:Jennifer_Z 220:Michael_I
"""
PSEUDONYM: dict[int, tuple[str, str]] = {
    int(k): (v.split("_")[0], v.split("_")[1])
    for k, v in (item.split(":") for item in _PSEUDONYMS.split())
}
# The drawing code's list of first names (Code/Generate images.ipynb).
FIRST_NAMES = (
    "Mary",
    "Patricia",
    "Jennifer",
    "Linda",
    "Elizabeth",
    "Barbara",
    "Susan",
    "Jessica",
    "Sarah",
    "Karen",
    "Lisa",
    "Nancy",
    "Betty",
    "Margaret",
    "Sandra",
    "James",
    "Robert",
    "John",
    "Michael",
    "David",
    "William",
    "Richard",
    "Joseph",
    "Thomas",
    "Charles",
    "Christopher",
    "Daniel",
    "Matthew",
    "Anthony",
    "Mark",
)
# Pictures where OCR still disagrees after folding; each was checked by eye.
OCR_MISREADS = {
    32: "OCR adds an 'R' after the handle '@elizabeth_y'; the picture has none.",
    39: "OCR adds an 'r' after the handle '@elizabeth_p'; the picture has none.",
    80: "OCR reads the handle '@david_q' as '@david_ą'; the picture has 'q'.",
    101: "OCR repeats the first line's end 'It's not a' before 'Vaccines'; the picture "
    "reads as the table.",
    146: "OCR reads 'physics!' as 'ohysics'; the picture has 'physics!'.",
}

DESCRIPTION = (
    "A tweet-style card on a plain white background. At the top left, a round profile "
    "picture: a grey head-and-shoulders silhouette in a thin black circle. Beside it, the "
    "display name in black and, below that, the handle in grey. Underneath, the tweet's "
    "text in large black type. No date, logo, counts or buttons."
)

# ---------------------------------------------------------------------------
# The .qsf
# ---------------------------------------------------------------------------


def _text(raw: str) -> str:
    """HTML to plain text. Typography only; words untouched."""
    raw = re.sub(r"<br\s*/?>|</p>|</div>|</li>", " ", raw)
    raw = re.sub(r"<[^>]+>", "", raw)
    raw = html.unescape(raw).replace("\xa0", " ")
    raw = raw.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", raw).strip()


def qsf() -> dict[str, Any]:
    out: dict[str, Any] = json.loads(QSF.read_text(encoding="utf-8-sig"))
    return out


def questions(d: dict[str, Any] | None = None) -> dict[str, dict[str, Any]]:
    """Export tag -> question payload."""
    d = qsf() if d is None else d
    return {
        e["Payload"]["DataExportTag"]: e["Payload"]
        for e in d["SurveyElements"]
        if e["Element"] == "SQ"
    }


def topic_groups(d: dict[str, Any] | None = None) -> list[list[int]]:
    """The eleven topic randomisers, each a list of its twenty block numbers k."""
    d = qsf() if d is None else d
    bl = next(e["Payload"] for e in d["SurveyElements"] if e["Element"] == "BL")
    bl = bl.values() if isinstance(bl, dict) else bl
    name_of = {b["ID"]: b["Description"] for b in bl}
    flow = next(e["Payload"] for e in d["SurveyElements"] if e["Element"] == "FL")
    (outer,) = [f for f in flow["Flow"] if f["Type"] == "BlockRandomizer"]
    if int(outer["SubSet"]) != N_TOPICS or len(outer["Flow"]) != N_TOPICS:
        raise SystemExit("the outer randomiser does not show all eleven topics")
    groups = []
    for inner in outer["Flow"]:
        if inner["Type"] != "BlockRandomizer" or int(inner["SubSet"]) != 1:
            raise SystemExit("a topic randomiser does not show exactly one block")
        if not inner.get("EvenPresentation"):
            raise SystemExit("a topic randomiser is not evenly presented")
        ks = []
        for f in inner["Flow"]:
            m = re.fullmatch(r"tw(\d+)", name_of[f["ID"]])
            if not m:
                raise SystemExit(f"unexpected block {name_of[f['ID']]!r} in a topic randomiser")
            ks.append(int(m.group(1)))
        groups.append(ks)
    flat = sorted(k for g in groups for k in g)
    if flat != list(range(1, N_TWEETS + 1)) or any(len(g) != 20 for g in groups):
        raise SystemExit("topic randomisers do not hold blocks 1..220 in twenties")
    return groups


def graphic_of(k: int, qs: dict[str, dict[str, Any]] | None = None) -> str:
    qs = questions() if qs is None else qs
    (g,) = re.findall(r"IM=(IM_\w+)", qs[f"tw{k}"]["QuestionText"])
    return str(g)


def outcome_wording() -> list[tuple[str, str, list[str], list[str]]]:
    """[(prefix, question, choice ids, labels)] for tf then os, checked identical in all
    220 blocks."""
    qs = questions()
    out = []
    for prefix in ("tf", "os"):
        seen = set()
        for k in range(1, N_TWEETS + 1):
            q = qs[f"{prefix}{k}"]
            ids = tuple(str(c) for c in q["ChoiceOrder"])
            labels = tuple(_text(q["Choices"][c]["Display"]) for c in ids)
            if q.get("RecodeValues"):
                raise SystemExit(f"{prefix}{k}: has a recode")
            seen.add((_text(q["QuestionText"]), ids, labels))
        if len(seen) != 1:
            raise SystemExit(f"{prefix} wording varies across blocks: {seen}")
        ((question, ids, labels),) = seen
        if ids != ("1", "2"):
            raise SystemExit(f"{prefix}: choice ids are not 1, 2")
        out.append((prefix, question, list(ids), list(labels)))
    return out


def graded_correct(k: int, prefix: str, qs: dict[str, dict[str, Any]] | None = None) -> int:
    """The choice Qualtrics' in-survey scoring counted as correct for block k."""
    qs = questions() if qs is None else qs
    right = [
        int(g["ChoiceID"])
        for g in qs[f"{prefix}{k}"]["GradingData"]
        if list(g["Grades"].values()) == ["1"]
    ]
    if len(right) != 1:
        raise SystemExit(f"{prefix}{k}: not exactly one graded choice")
    return right[0]


def welcome_sentence() -> str:
    """SHARED_CONTEXT, checked against the welcome page."""
    page = _text(questions()["IC"]["QuestionText"])
    if SHARED_CONTEXT not in page:
        raise SystemExit("the welcome page no longer carries the shared context")
    return SHARED_CONTEXT


def ease_labels() -> dict[str, list[str]]:
    """The two pre-quiz ease ratings' five labels, in order."""
    qs = questions()
    out = {
        tag: [_text(qs[tag]["Choices"][str(c)]["Display"]) for c in qs[tag]["ChoiceOrder"]]
        for tag in ("tf-easy-start", "os-easy-start")
    }
    for tag, labels in out.items():
        if labels != ["1 - very difficult", "2", "3", "4", "5 - very easy"]:
            raise SystemExit(f"{tag}: labels changed: {labels}")
    return out


# ---------------------------------------------------------------------------
# The tweets and pictures
# ---------------------------------------------------------------------------


def tweet_table() -> pd.DataFrame:
    """The generator table, indexed by block k (row k, as Code/survey scoring.ipynb pairs
    them), with its filename checked."""
    t = pd.read_excel(TWEET_TABLE)
    t.index = range(1, len(t) + 1)
    if len(t) != N_TWEETS or (t["filename"] != [f"tweet_img_{k}" for k in t.index]).any():
        raise SystemExit("the tweet table is not tweet_img_1..220 in order")
    t["Category"] = t["Category"].str.strip()
    return t


def tidy(text: str) -> str:
    """Typography only: whitespace collapsed, quotes straight, em dash to hyphen."""
    text = text.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = text.replace("—", "-").replace("\xa0", " ")
    return re.sub(r"\s+", " ", text).strip()


def picture_key(k: int) -> int:
    """The block whose deposit file the picture of block k is; 0 for the shared graphic."""
    return 0 if k in SHARED_BLOCKS else k


def image_id(key: int) -> str:
    return f"{STUDY}_tweet_{key:03d}" if key else f"{STUDY}_tweet_001_second_rendering"


def picture_file(key: int) -> Path:
    if key:
        return PICTURE_DIR / f"tweet_img_{key}.png"
    return GRAPHICS / SHARED_GRAPHIC


def pseudonym(key: int) -> tuple[str, str]:
    first, initial = PSEUDONYM[key if key else SHARED_BLOCKS[0]]
    return f"{first} {initial}.", f"@{first.lower()}_{initial.lower()}"


def text_in_image(key: int, table: pd.DataFrame | None = None) -> str:
    table = tweet_table() if table is None else table
    name, handle = pseudonym(key)
    body = tidy(str(table.at[key if key else SHARED_TEXT_OF, "Text"]))
    return f"{name} / {handle} / {body}"


def factors_of(key: int, table: pd.DataFrame) -> dict[str, str]:
    row = table.loc[key if key else SHARED_TEXT_OF]
    return {
        "topic": str(row["Category"]),
        "origin": {"org": "human-written", "synth": "AI-written"}[row["Origin"]],
        "veracity": "accurate" if bool(row["Truth"]) else "false",
    }


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_pictures() -> None:
    """Every block's live graphic is the deposit's picture for that block, except the
    three blocks sharing one graphic; that graphic is in no deposit file."""
    qs = questions()
    deposit = {_sha(PICTURE_DIR / f"tweet_img_{k}.png"): k for k in range(1, N_TWEETS + 1)}
    if len(deposit) != N_TWEETS:
        raise SystemExit("two deposit pictures are identical")
    for k in range(1, N_TWEETS + 1):
        g = graphic_of(k, qs)
        sha = _sha(GRAPHICS / g)
        if k in SHARED_BLOCKS:
            if g != SHARED_GRAPHIC or sha in deposit:
                raise SystemExit(f"tw{k}: expected the undeposited shared graphic")
        elif deposit.get(sha) != k:
            raise SystemExit(f"tw{k}: graphic {g} is not tweet_img_{k}.png")
    if set(PSEUDONYM) != set(range(1, N_TWEETS + 1)):
        raise SystemExit("pseudonym table does not cover every block")
    for k, (first, initial) in PSEUDONYM.items():
        if first not in FIRST_NAMES or not re.fullmatch(r"[A-Z]", initial):
            raise SystemExit(f"tw{k}: pseudonym {first} {initial} is not one the code draws")
    if len({PSEUDONYM[k] for k in SHARED_BLOCKS}) != 1:
        raise SystemExit("the shared blocks' pseudonyms differ")


# ---------------------------------------------------------------------------
# OCR (macOS Vision): a check on text_in_image, not its source
# ---------------------------------------------------------------------------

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
    out[(path as NSString).lastPathComponent] = lines
}
let data = try! JSONSerialization.data(withJSONObject: out, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
"""


def run_ocr() -> dict[str, str]:
    """Each catalogued picture's words, read top to bottom, keyed by image id."""
    keys = sorted({picture_key(k) for k in range(1, N_TWEETS + 1)})
    files = {image_id(key): picture_file(key) for key in keys}
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "ocr.swift"
        exe = Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for p in files.values()]],
            check=True,
            capture_output=True,
        )
    raw = json.loads(res.stdout)
    out = {}
    for iid, path in files.items():
        lines = sorted(raw[path.name], key=lambda line: line["y"])
        out[iid] = (
            " / ".join([lines[0]["text"], lines[1]["text"]])
            + " / "
            + " ".join(line["text"] for line in lines[2:])
        )
    return out


def fold(text: str) -> str:
    """What OCR can tell apart: letters and digits, case and look-alikes folded."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c)).lower()
    text = text.translate(str.maketrans({"ı": "i", "l": "i", "|": "i", "1": "i", "0": "o"}))
    return re.sub(r"[^a-z0-9]", "", text)


def ocr_problems(ocr: dict[str, str]) -> list[str]:
    table = tweet_table()
    misread = {image_id(k) for k in OCR_MISREADS}
    out = []
    for key in sorted({picture_key(k) for k in range(1, N_TWEETS + 1)}):
        iid = image_id(key)
        agrees = fold(ocr[iid]) == fold(text_in_image(key, table))
        if agrees == (iid in misread):
            out.append(f"{iid}: OCR {'agrees' if agrees else 'disagrees'}: {ocr[iid]!r}")
    return out


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

PERSONA = {
    "nationality": "Country",
    "age_band": "Age",
    "sex": "Sex",
    "education": "School",
    "field_of_study": "Field",
    "expected_ease_of_recognising_misinformation": "tf_easy_start",
    "expected_ease_of_recognising_text_written_by_a_computer": "os_easy_start",
}
PREFER_NOT = "I prefer not to answer this question"
OTHER_SPECIFY = "Other (please specify)"
OUTCOME_COLS = {"tf": "TF", "os": "OS"}
# The export's recode (Code/survey scoring.ipynb) back to the .qsf's choice ids.
FROM_EXPORT = {1.0: 1, 0.0: 2}


def export() -> pd.DataFrame:
    d = pd.read_excel(EXPORT)
    if len(d) != EXPECTED_PEOPLE:
        raise SystemExit(f"{len(d)} responses, expected {EXPECTED_PEOPLE}")
    if not (d["ic_agree"] == "I agree").all() or not (d["UserLanguage"] == "EN").all():
        raise SystemExit("a response without consent or not in English")
    if not (d["Progress"] == 100).all() or not (d["Duration (in seconds)"] >= 170.5).all():
        raise SystemExit("an incomplete or speeding response is in the analysed file")
    return d


def shown_blocks(d: pd.DataFrame) -> pd.DataFrame:
    """Boolean frame person x block: did the page timer record the page."""
    return pd.DataFrame(
        {k: d[f"t{k}_Page Submit"].notna() for k in range(1, N_TWEETS + 1)}, index=d.index
    )


def prep() -> pd.DataFrame:
    """The coded long spreadsheet: one row per person per tweet page shown."""
    d = export()
    qs = questions()
    groups = topic_groups()
    shown = shown_blocks(d)
    ease = ease_labels()
    for k in range(1, N_TWEETS + 1):
        for prefix in OUTCOME_COLS:
            col = d[f"{prefix}{k}"]
            if (col.notna() & ~shown[k]).any():
                raise SystemExit(f"{prefix}{k}: an answer on a page not shown")
            if not col.dropna().isin(FROM_EXPORT).all():
                raise SystemExit(f"{prefix}{k}: a value outside the export's 0/1")
    repeats = 0
    out = []
    for i in d.index:
        ks = [k for k in range(1, N_TWEETS + 1) if shown.at[i, k]]
        if sorted(sum(k in g for k in ks) for g in groups) != [1] * N_TOPICS:
            raise SystemExit(f"row {i + 1}: not one page per topic")
        # Qualtrics' own scores, from the answers and the .qsf's grading.
        for prefix, score in (("tf", "tf score"), ("os", "os score")):
            got = sum(
                FROM_EXPORT.get(d.at[i, f"{prefix}{k}"]) == graded_correct(k, prefix, qs)
                for k in ks
            )
            if got != int(d.at[i, score]):
                raise SystemExit(f"row {i + 1}: {prefix} answers do not give the {score}")
        pictures = [picture_key(k) for k in ks]
        twice = {p for p in pictures if pictures.count(p) > 1}
        repeats += bool(twice)
        for k in ks:
            if picture_key(k) in twice:
                continue
            rec: dict[str, Any] = {ID_VAR: i + 1, TWEET_VAR: k}
            for prefix, col in OUTCOME_COLS.items():
                v = d.at[i, f"{prefix}{k}"]
                rec[col] = FROM_EXPORT[v] if pd.notna(v) else None
            for var in ("Country", "Age", "Sex", "School", "Field"):
                v = d.at[i, var]
                rec[var] = v.strip() if isinstance(v, str) else None
            for tag in ease:
                v = d.at[i, tag]
                rec[tag.replace("-", "_")] = (
                    f"{int(v)} out of 5 ({ease[tag][0]}, {ease[tag][-1]})" if pd.notna(v) else None
                )
            out.append(rec)
    if repeats != EXPECTED_REPEATS:
        raise SystemExit(f"{repeats} people saw one picture twice, expected {EXPECTED_REPEATS}")
    return pd.DataFrame(out)


# ---------------------------------------------------------------------------
# Catalogue
# ---------------------------------------------------------------------------


def catalogue_entries() -> dict[str, dict[str, str]]:
    """This study's entries in data/catalog/images.json."""
    verify_pictures()
    table = tweet_table()
    out: dict[str, dict[str, str]] = {}
    for key in sorted({picture_key(k) for k in range(1, N_TWEETS + 1)}):
        path = picture_file(key)
        if key:
            source = (
                f"https://osf.io/9ntgf/ (osfstorage, Tweet images/tweet_img_{key}.png); "
                f"byte-identical to Qualtrics graphic {graphic_of(key)}, which survey block "
                f"tw{key} displays (Survey/GPT3_-_Final_run.qsf)"
            )
            licence = LICENCE
        else:
            source = (
                f"Qualtrics graphic {SHARED_GRAPHIC}, fetched from the survey's own graphic "
                "URL (ufspezurich.eu.qualtrics.com/CP/Graphic.php?IM="
                f"{SHARED_GRAPHIC}); displayed by survey blocks tw38, tw129 and tw140 "
                "(Survey/GPT3_-_Final_run.qsf) in place of the deposit's tweet_img_38, 129 "
                "and 140; tweet 1's text under another pseudonym, not itself in the deposit"
            )
            licence = (
                "A graphic of the survey whose deposit (OSF 9ntgf) is CC BY-SA 4.0; the "
                "graphic itself is not in the deposit."
            )
        out[image_id(key)] = {
            "file": str(path.relative_to(REPO / "data")),
            "sha256": _sha(path),
            "source": source,
            "licence": licence,
            "text_in_image": text_in_image(key, table),
            "description": DESCRIPTION,
        }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = REPO / "data" / "catalog" / "images.json"
    current = json.loads(path.read_text())
    current.update(catalogue_entries())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------------------
# Recipe
# ---------------------------------------------------------------------------


def arms() -> list[dict[str, Any]]:
    table = tweet_table()
    out = []
    for n, key in enumerate(
        sorted(
            {picture_key(k) for k in range(1, N_TWEETS + 1)}, key=lambda p: p or SHARED_BLOCKS[0]
        )
    ):
        arm: dict[str, Any] = {"raws": list(SHARED_BLOCKS)} if key == 0 else {"raw": key}
        arm.update(
            {
                "condition_num": n,
                "factors": factors_of(key, table),
                "text": f'{LEAD} "{text_in_image(key, table)}" <image>',
                "images": [image_id(key)],
            }
        )
        out.append(arm)
    return out


def recipe() -> dict[str, Any]:
    ds = read_any(DATA)
    labels = ds.value_labels
    codes = set(ds.df[TWEET_VAR].unique())
    if codes - set(range(1, N_TWEETS + 1)):
        raise SystemExit("tweet codes outside 1..220")
    (tf_p, tf_q, _, tf_l), (os_p, os_q, _, os_l) = outcome_wording()
    outcomes = [
        {
            "var": OUTCOME_COLS[tf_p],
            "task_num": 0,
            "question": tf_q,
            "scale": {"min": 1, "max": 2, "min_label": tf_l[0], "max_label": tf_l[1]},
            "response_recode": {1: 1, 2: 2},
        },
        {
            "var": OUTCOME_COLS[os_p],
            "task_num": 1,
            "question": f'{os_q} 1 means "{os_l[0]}"; 2 means "{os_l[1]}".',
            "scale": {"min": 1, "max": 2, "nominal": True},
            "response_recode": {1: 1, 2: 2},
        },
    ]
    for o in outcomes:
        if o["var"] in labels:
            raise SystemExit(f"{o['var']}: not coded by --prep")

    def codes_of(var: str, label: str) -> list[int]:
        return [int(k) for k, v in labels.get(var, {}).items() if v == label]

    missing = {v: codes_of(v, PREFER_NOT) for v in PERSONA.values() if codes_of(v, PREFER_NOT)}
    rewrite = {v: dict.fromkeys(codes_of(v, OTHER_SPECIFY), "Other") for v in ("Sex", "Field")}
    return {
        "study_id": STUDY,
        "source": "osf",
        "title": "AI-written vs human tweets: eleven tweet pictures per person, one per science "
        "topic, real or written by GPT-3, accurate or not, each judged accurate or "
        "misinformation and written by a real person or a computer",
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": ID_VAR,
        "notes": (__doc__ or "").strip(),
        "condition": {
            "source_var": TWEET_VAR,
            "shared_context": welcome_sentence(),
            "factors": ["topic", "origin", "veracity"],
            "arms": arms(),
        },
        "outcomes": outcomes,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA,
        "persona_missing": missing,
        "persona_label_rewrite": {v: r for v, r in rewrite.items() if r},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--prep", action="store_true", help="write the coded .xlsx from the deposit")
    ap.add_argument("--ocr", action="store_true", help="re-read every picture (macOS swiftc)")
    ap.add_argument("--catalogue", action="store_true", help="check pictures, add images.json")
    args = ap.parse_args()
    if args.ocr:
        ocr = run_ocr()
        OCR_FILE.write_text(json.dumps(ocr, indent=1, ensure_ascii=False))
        problems = ocr_problems(ocr)
        print("\n".join(problems) or f"OCR agrees with all {len(ocr)} pictures")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print("updated data/catalog/images.json (osf_9ntgf entries only)")
        return 0
    if args.prep:
        prep().to_excel(DATA, index=False)
        print(f"wrote {DATA.relative_to(REPO)}")
        return 0
    text = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print("recipe matches generator" if same else "recipe DIFFERS from generator")
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
