#!/usr/bin/env python3
"""Write recipes/images/osf_6bjsn.yaml: consensus, inoculation and misinformation over a week (IMG225).

    uv run python scripts/gen_osf_6bjsn.py --ocr        # re-read the two pictures (macOS Vision)
    uv run python scripts/gen_osf_6bjsn.py --prep       # (re)write the coded long .xlsx
    uv run python scripts/gen_osf_6bjsn.py --catalogue  # (re)write this study's images.json entries
    uv run python scripts/gen_osf_6bjsn.py              # write the recipe
    uv run python scripts/gen_osf_6bjsn.py --check      # exit 1 if it differs

Maertens, Anseel & van der Linden, "Combatting climate change misinformation: Evidence for
longevity of inoculation and consensus messaging effects" (J. Environ. Psychol., 2020). OSF
6bjsn, CC BY 4.0. Fetched 18 and 22 Dec 2026 into data/raw/osf_6bjsn/ (gitignored), every
file checked against the sha256 OSF records: Part1.qsf, Part2_MISINFO.qsf and
Part2_NO_MISINFO.qsf (Qualtrics Survey Files/, the three fielded surveys) and their PDF
printouts, Consensus.png and Misinformation.png (Materials/), "CC Decay - Experiment - Raw
Dataset.csv" and "... Clean Dataset.csv" (Dataset & Analysis Scripts/), CC-Decay-Clean.R,
CC-Decay-Analyses-Exp.R, Supplement.pdf and the AsPredicted preregistration #25093.

THE DESIGN (Part1.qsf survey flow; Supplement S1). US Prolific adults, 23 June 2019. Part 1:
consent, a commitment to the follow-up, the cover story (one of "20 possible topics", then
"TOPIC 10: CLIMATE CHANGE"), the five climate questions (T1, order randomised), the
"database of media statements" page, then by `Group` (a block randomiser, evenly presented):
Control a word-sorting task; Consensus and Consensus_Misinformation the consensus pie chart;
Consensus_Inoculation_Misinformation the pie chart with the inoculation text under it. Then an
attention check, "Thank you. We would now like to ask you a few more questions.", a
distraction item, the five questions again (T2) and the demographics. Part 2, a week later
(the authors: "completed 7-9 days after Part 1"; the data: 6.7 to 8.4 days after the end of
Part 1), was one of two surveys: Part2_MISINFO for the two misinformation groups (the database
page again, then the misinformation page), Part2_NO_MISINFO for Control and Consensus (the
same survey with those two blocks behind a branch, `Group` equal to "x", that never fires).
Then the attention check, the same "Thank you" page, a distraction item and the five
questions a third time (T3).
The Supplement (S1) says the database page went to the intervention groups only; the fielded
flow (Part1.qsf, and its printout Part1.pdf p. 2) shows it to everyone, Control included, as
an unconditional block before the branches, and that is what the rows say.

WAVES, AS ROWS. Each person answers the same five questions three times, so a person has up to
three sets of five rows, and each set's condition is everything that person had been shown up
to that point (CONVENTIONS, "Repeated measures within one block"), with earlier questions
narrated as asked, never as answered. Eight arms, one per distinct text:
  0  T1, everyone: the cover story only.
  1-3  T2: the cover story; OURS "You were then asked five questions about climate change.";
       the database page; the group's page (Control's task; the pie chart; the pie chart and
       the inoculation text); the "Thank you" page. Consensus and Consensus_Misinformation saw
       the same Part 1 and share arm 2: the misinformation had not been shown yet.
  4-7  T3: the group's T2 text; OURS "You were then asked the five questions about climate
       change again, and some questions about your background."; OURS "You had agreed at the
       start to" + the commitment item's own words, "a 2-minute follow-up study in 1 week (you
       will receive a message through Prolific for this)", + OURS ". In the follow-up:"; then
       for the misinformation groups the database page and the misinformation page; then the
       "Thank you" page.
The time gap is stated only in the commitment item's words, which every respondent confirmed
(the survey ends for anyone who does not). The pages that say "Part 1" / "Part 2" (the end of
Part 1, the welcome to Part 2) are left out: a row cannot cite a numbered position (QC 15),
and the commitment item carries the same fact. Left out as survey mechanics: consent and
information sheet, the Prolific ID, the "please click next" sentences, both attention checks,
both distraction items ("Do you prefer movies with a happy ending ...", "Did you watch all
seasons of Game of Thrones?"), the debriefs, and the "---" rule under "Please read carefully."

WORDS OF OURS, all listed: "You were then asked five questions about climate change."; "You
were then asked the five questions about climate change again, and some questions about your
background."; "You had agreed at the start to" ... ". In the follow-up:"; for Control's task,
"Categories:" and "Items:" before the task's own group and item names (Part1.qsf QID25); "A pie
chart:" before the consensus picture's words; "A statement above a petition card:" before the
misinformation picture's words. Typography normalised to ASCII (curly quotes, em dashes).

PICTURES. Two, catalogued in data/catalog/images.json. The consensus pie chart is Qualtrics
graphic IM_8ANyZvqytFx7ySN, shown at 610x394 (QID14, QID15); the OSF file Consensus.png is
610x394. The misinformation page (Part2_MISINFO QID25) shows two graphics one above the other,
IM_8GElFmemYujiNJX (653x217, the statement) and IM_6qW26YlScdMqtQF (1028x605, the petition
card); the OSF file Misinformation.png is the two stacked at one width, so it is one picture
here, standing for both. The Qualtrics library no longer serves the graphics (HTTP 308 to a
page, 22 Dec 2026), so the OSF files are what we have. The inoculation text was HTML text on
the page (QID15), not a picture, and is transcribed from the .qsf; the OSF file
Inoculation.png is a rendering of the same words and is not used.
WHICH GROUP SAW WHICH PICTURE is read from the data, not assumed: the page timers
(ConsensusTime, InoculationTIme, ControlTime, MisinfoTime) are recorded exactly for the groups
whose blocks the flow routes to them, which --prep asserts for every person.

WORDS IN THE PICTURES (text_in_image). Every printed word, " / " between blocks, a line wrap
inside a block joined with a space (the statement's "human-" / "caused" wrap is the one word
"human-caused"). Checked against macOS Vision OCR (--ocr); words OCR misses are listed in
OCR_MISSES, read by eye from enlarged crops. Left out and described instead: the handwritten
signature on the petition card and the two ticked boxes.

OUTCOMES. The same five questions at every wave, task order = Part1.qsf's Pre block order
(belief, human causation, perceived consensus, worry, support for action), every one a forced
slider showing its value: belief, causation, worry and support 1-7 with end and midpoint
labels; perceived consensus 0-100 with end labels. The wording is each wave's own: the belief
question opens "What do you think:" at T1 and T3 but not at T2 (Post1 QID33), and its lowest
label reads "I strongly believe that climate change is NOT happening" at T3 ("believe climate
change" at T1 and T2); both are per-arm overrides. Every value is a whole number in range
(asserted). The order of the five questions was randomised and not recorded, so nothing is
said about it.

WHO. The raw dataset: 480 people, all finished Part 1, 416 finished Part 2. One is dropped, as
the authors did (CC-Decay-Clean.R, the preregistered exclusion): failed BOTH attention checks.
So 479 people at T1 and T2, 415 at T3; the clean dataset holds the same 479 ids with the same
answers (asserted). `pid` is the deposit's row id.

PERSONA, asked in Part 1 after T2: year of birth (typed), state, education, sex, party, and
ideology (a 1-7 slider, labelled 1 Very Liberal, 4 Moderate, 7 Very Conservative, the other
points unlabelled). From the RAW dataset, because the clean one merges "No party / not
interested in politics" into "Other". Party is kept in the instrument's US labels (party_id),
never mapped to a UK party. The ideology field names its scale; its labelled points are
rewritten "1 (Very Liberal)", "4 (Moderate)", "7 (Very Conservative)". Age is not derived (the
authors' 2019 minus year of birth). New education crosswalk scheme us_osf_6bjsn.

UK FIT. US sample. Screened 22 Dec 2026 (Jev and a reader) as UK-appropriate for the general
tier: the US petition is itself the misinformation and reads the same anywhere; the outcomes
are universal.
"""

from __future__ import annotations

import argparse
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
sys.path.insert(0, str(REPO / "src"))

from micromotives_datasets.sources import read_any  # noqa: E402

STUDY = "osf_6bjsn"
IMG = "IMG225"
RAW = REPO / "data" / "raw" / STUDY
QSF = {
    "part1": RAW / "Part1.qsf",
    "misinfo": RAW / "Part2_MISINFO.qsf",
    "no_misinfo": RAW / "Part2_NO_MISINFO.qsf",
}
RAW_CSV = RAW / "CC Decay - Experiment - Raw Dataset.csv"
CLEAN_CSV = RAW / "CC Decay - Experiment - Clean Dataset.csv"
OCR_FILE = RAW / "ocr.json"
DATA_FILE = "osf_6bjsn_coded.xlsx"
DATA = RAW / DATA_FILE
RECIPE = REPO / "recipes" / "images" / f"{STUDY}.yaml"

ID_VAR = "pid"
ARM_VAR = "arm"

# ---------------------------------------------------------------------------
# The two pictures: words in reading order, blocks separated by " / ".
# ---------------------------------------------------------------------------

CONSENSUS_WORDS = [
    "97%",
    "of climate scientists have concluded that human-caused climate change is happening",
]
MISINFO_WORDS = [
    "There is no scientific consensus on human-caused climate change",
    "Some people claim that 97% of climate scientists have concluded that human-caused "
    "climate change is happening. But this is simply not true. In fact, more than 31,000 "
    'scientists have signed a petition stating: "There is no convincing scientific evidence '
    "that the human release of carbon dioxide will, in the foreseeable future, cause "
    "catastrophic heating of the Earth's atmosphere.\"",
    "31,487 American scientists have signed this petition, including 9,029 with PhDs",
    "Petition",
    "We urge the United States government to reject the global warming agreement that was "
    "written in Kyoto, Japan in December, 1997, and any other similar proposals. The proposed "
    "limits on greenhouse gases would harm the environment, hinder the advance of science and "
    "technology, and damage the health and welfare of mankind.",
    "There is no convincing scientific evidence that human release of carbon dioxide, methane, "
    "or other greenhouse gases is causing or will, in the foreseeable future, cause "
    "catastrophic heating of the Earth's atmosphere and disruption of the Earth's climate. "
    "Moreover, there is substantial scientific evidence that increases in atmospheric carbon "
    "dioxide produce many beneficial effects upon the natural plant and animal environments of "
    "the Earth.",
    "Please sign here",
    "Please send more petition cards for me to distribute.",
    "My academic degree is B.S. M.S. Ph.D. in the field of PHYSICS",
]

PICTURES: dict[str, dict[str, Any]] = {
    "consensus": {
        "file": "Consensus.png",
        "guid": "z2sc5",
        "words": CONSENSUS_WORDS,
        "graphics": "Qualtrics graphic IM_8ANyZvqytFx7ySN (610x394), Part1.qsf QID14 "
        "(Consensus block) and QID15 (Consensus + Inoculation block)",
        "description": "A large royal-blue pie chart on a white background, almost a full "
        "circle: a thin white wedge cut out on the right, pointing to the centre, is the "
        "missing 3%. Across the upper half, '97%' in very large bold white figures; below the "
        "wedge, three centred lines of smaller white text.",
    },
    "misinformation": {
        "file": "Misinformation.png",
        "guid": "73udj",
        "words": MISINFO_WORDS,
        "graphics": "Qualtrics graphics IM_8GElFmemYujiNJX (653x217, the statement) above "
        "IM_6qW26YlScdMqtQF (1028x605, the petition card), Part2_MISINFO.qsf QID25 "
        "(Misinformation block); the OSF file is the two stacked at one width",
        "description": "Two pictures, one above the other. Above: on white, a bold black "
        "heading and under it a paragraph of black text, like a screenshot of a document. "
        "Below: a photograph of a printed card on a mottled beige paper background; across "
        "the top of the background, two lines of large bold italic dark-green serif text. The "
        "card, white with a blue double border, carries the heading 'Petition', two paragraphs "
        "of small black serif text, a handwritten signature in black ink on a line marked "
        "'Please sign here', a ticked box beside 'Please send more petition cards for me to "
        "distribute.', a line of degree boxes with 'Ph.D.' ticked, and 'PHYSICS' handwritten "
        "in capitals on the field line.",
    },
}

# Words OCR does not return, each read by eye from an enlarged crop of the file.
# "concluded that" is set tight on the chart and OCR runs the two words together; the
# degree boxes after "B.S." and "M.S." read as a letter O.
OCR_MISSES: dict[str, set[str]] = {
    "consensus": {"concluded", "that"},
    "misinformation": {"B.S.", "M.S."},
}


def image_id(key: str) -> str:
    return f"{STUDY}_{key}"


def picture_words(key: str) -> str:
    """The catalogue's text_in_image."""
    return " / ".join(PICTURES[key]["words"])


def catalogue_entries() -> dict[str, dict[str, str]]:
    """This study's entries in data/catalog/images.json."""
    from micromotives_datasets.images import sha256_of

    out: dict[str, dict[str, str]] = {}
    for key, p in PICTURES.items():
        f = f"raw/{STUDY}/{p['file']}"
        out[image_id(key)] = {
            "file": f,
            "sha256": sha256_of(REPO / "data" / f),
            "source": f'https://osf.io/{p["guid"]}/ (OSF 6bjsn, Materials/"{p["file"]}"; '
            f"fielded as {p['graphics']})",
            "licence": "CC BY 4.0 (the licence set on the OSF node 6bjsn). The petition card is "
            "a photograph of the 'Oregon Petition' card, reproduced by the authors from van der "
            "Linden et al. (2017); its own terms are not stated.",
            "text_in_image": picture_words(key),
            "description": p["description"],
        }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    path = REPO / "data" / "catalog" / "images.json"
    current = json.loads(path.read_text())
    current.update(catalogue_entries())
    path.write_text(json.dumps(current, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------------------
# OCR (macOS Vision): every quoted word must be read somewhere in its picture,
# unless it is listed in OCR_MISSES; and every word listed there must really be
# missed, so the list cannot go stale.
# ---------------------------------------------------------------------------

_SWIFT = r"""
import Foundation
import Vision
import AppKit
var out: [String: [String]] = [:]
for path in CommandLine.arguments.dropFirst() {
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else { continue }
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = false
    try? VNImageRequestHandler(cgImage: cg, options: [:]).perform([req])
    out[(path as NSString).lastPathComponent] = (req.results ?? []).compactMap {
        $0.topCandidates(1).first?.string
    }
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


def ocr_problems(read: dict[str, list[str]]) -> list[str]:
    problems = []
    for key, p in PICTURES.items():
        # OCR splits a hyphenated word at a line end; read both halves as well.
        seen: set[str] = set()
        for line in read[p["file"]]:
            for w in line.split():
                seen.add(fold(w))
                seen.update(fold(part) for part in w.split("-"))
        words = {w for w in picture_words(key).split() if w != "/"}
        for w in sorted(words):
            missed = fold(w) not in seen and not all(
                fold(part) in seen for part in w.split("-") if fold(part)
            )
            listed = w in OCR_MISSES[key]
            if missed != listed:
                problems.append(f"{key}: {w!r} OCR missed={missed}, listed={listed}")
        for m in OCR_MISSES[key]:
            if m not in words:
                problems.append(f"{key}: OCR_MISSES lists {m!r}, not a quoted word")
    return problems


def run_ocr() -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocrbin"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        files = [str(RAW / p["file"]) for p in PICTURES.values()]
        res = subprocess.run([str(exe), *files], check=True, capture_output=True)
    read = json.loads(res.stdout)
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return ocr_problems(read)


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def survey(part: str) -> dict[str, Any]:
    return dict(json.loads(QSF[part].read_text()))


@cache
def questions(part: str) -> dict[str, dict[str, Any]]:
    return {
        e["PrimaryAttribute"]: e["Payload"]
        for e in survey(part)["SurveyElements"]
        if e["Element"] == "SQ"
    }


def ascii_typography(text: str) -> str:
    """CONVENTIONS: curly quotes and dashes to ASCII; words untouched."""
    return (
        text.replace("’", "'")
        .replace("‘", "'")
        .replace("“", '"')
        .replace("”", '"')
        .replace("—", "-")
        .replace("–", "-")
        .replace("\xa0", " ")
    )


def html_text(raw: str) -> str:
    """The page as lines: paragraphs one per line, tags and entities removed."""
    raw = re.sub(r"<br\s*/?>|</p>|</div>|</li>", "\n", raw)
    raw = html.unescape(re.sub(r"<[^>]+>", "", raw))
    raw = ascii_typography(raw)
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in raw.split("\n")]
    return "\n".join(ln for ln in lines if ln)


def qtext(part: str, qid: str) -> str:
    return html_text(questions(part)[qid]["QuestionText"])


def drop_sentence(text: str, sentence: str) -> str:
    if not text.endswith(sentence):
        raise SystemExit(f"expected {sentence!r} at the end of {text!r}")
    return text.removesuffix(sentence).strip()


CLICK_NEXT_TOPIC = "To find out what topic has been randomly selected for you, please click next."
CLICK_NEXT = "Please click next to continue."
READ_CAREFULLY = "Please read carefully."


def topic_text() -> str:
    return drop_sentence(qtext("part1", "QID5"), CLICK_NEXT_TOPIC)


def intro_text() -> str:
    """'TOPIC 10: CLIMATE CHANGE' then the paragraph (one line in the .qsf, wrapped)."""
    heading, *rest = qtext("part1", "QID41").split("\n")
    return f"{heading}\n\n{' '.join(rest)}"


def database_text(part: str = "part1", qid: str = "QID13") -> str:
    return drop_sentence(re.sub(r"\s+", " ", qtext(part, qid)), CLICK_NEXT)


def control_task() -> str:
    p = questions("part1")["QID25"]
    items = [p["Choices"][c]["Display"] for c in sorted(p["Choices"], key=int)]
    return (
        f"{html_text(p['QuestionText'])}\n"
        f"Categories: {', '.join(p['Groups'])}. Items: {', '.join(items)}."
    )


def read_carefully(qid: str, part: str = "part1") -> str:
    lines = qtext(part, qid).split("\n")
    if lines[:2] != [READ_CAREFULLY, "---"]:
        raise SystemExit(f"{part} {qid}: page no longer opens 'Please read carefully. ---'")
    return READ_CAREFULLY


def inoculation_text() -> str:
    """QID15's three paragraphs, after the pie chart."""
    raw = questions("part1")["QID15"]["QuestionText"]
    after = raw.split("/>", 2)[-1] if raw.count("<img") == 1 else None
    if after is None:
        raise SystemExit("QID15 no longer has exactly one picture")
    paras = [html_text(p) for p in re.split(r"(?:<br\s*/?>\s*){2}", after)]
    return "\n\n".join(p for p in paras if p)


THANKS = "Thank you. We would now like to ask you a few more questions."
ASKED_T1 = "You were then asked five questions about climate change."
ASKED_T2 = (
    "You were then asked the five questions about climate change again, and some questions "
    "about your background."
)
FOLLOW_UP_LEAD = "You had agreed at the start to"
FOLLOW_UP_TAIL = "In the follow-up:"
COMMITMENT_ITEM = (
    "a 2-minute follow-up study in 1 week (you will receive a message through Prolific for this)"
)
CONSENSUS_LEAD = "A pie chart:"
MISINFO_LEAD = "A statement above a petition card:"
IMAGE_MARKER = "<image>"


def check_instrument() -> None:
    """The facts the texts rest on, asserted against the three .qsf files."""
    commit = qtext("part1", "QID1")
    if f"2) {COMMITMENT_ITEM}" not in commit:
        raise SystemExit(f"commitment item changed: {commit!r}")
    for part, qid in (("part1", "QID39"), ("misinfo", "QID33"), ("no_misinfo", "QID33")):
        if qtext(part, qid) != THANKS:
            raise SystemExit(f"{part} {qid}: {qtext(part, qid)!r}")
    if database_text("misinfo", "QID34") != database_text():
        raise SystemExit("the Part 2 database page differs from Part 1's")
    read_carefully("QID14")
    read_carefully("QID15")
    read_carefully("QID25", "misinfo")
    for part, qid, ids in (
        ("part1", "QID14", ["IM_8ANyZvqytFx7ySN"]),
        ("part1", "QID15", ["IM_8ANyZvqytFx7ySN"]),
        ("misinfo", "QID25", ["IM_8GElFmemYujiNJX", "IM_6qW26YlScdMqtQF"]),
    ):
        found = re.findall(r"IM=(IM_\w+)", questions(part)[qid]["QuestionText"])
        if found != ids:
            raise SystemExit(f"{part} {qid}: graphics {found}")
    # The misinformation page is never shown in Part2_NO_MISINFO: its two blocks sit
    # behind a branch on Group == "x", a value no group has.
    flow = next(e for e in survey("no_misinfo")["SurveyElements"] if e["Element"] == "FL")
    branch = next(f for f in flow["Payload"]["Flow"] if f["Type"] == "Branch")
    cond = branch["BranchLogic"]["0"]["0"]
    if (cond["LeftOperand"], cond["RightOperand"]) != ("Group", "x"):
        raise SystemExit(f"NO_MISINFO branch changed: {cond}")
    if {b["ID"] for b in branch["Flow"]} != {"BL_b9O185gpIOxAMRf", "BL_8uFglSrEZXTBMbP"}:
        raise SystemExit("NO_MISINFO branch no longer holds exactly the database and misinfo")
    misinfo_flow = next(e for e in survey("misinfo")["SurveyElements"] if e["Element"] == "FL")
    if any(f["Type"] == "Branch" for f in misinfo_flow["Payload"]["Flow"]):
        raise SystemExit("MISINFO flow gained a branch")


# Arms, in condition_num order: (wave, Part 1 group page, follow-up page).
ARMS: list[tuple[int, str, str]] = [
    (1, "none", "none"),
    (2, "control", "none"),
    (2, "consensus", "none"),
    (2, "inoculation", "none"),
    (3, "control", "nothing"),
    (3, "consensus", "nothing"),
    (3, "consensus", "misinformation"),
    (3, "inoculation", "misinformation"),
]
PART1_LEVELS = {
    "none": "none yet (asked before it)",
    "control": "word sorting task",
    "consensus": "consensus pie chart",
    "inoculation": "consensus pie chart and inoculation text",
}
FOLLOW_UP_LEVELS = {
    "none": "not yet (asked in the first session)",
    "nothing": "no message",
    "misinformation": "misinformation",
}
GROUPS = {
    "Control": ("control", "nothing"),
    "Consensus": ("consensus", "nothing"),
    "Consensus_Misinformation": ("consensus", "misinformation"),
    "Consensus_Inoculation_Misinformation": ("inoculation", "misinformation"),
}


def arm_code(wave: int, part1: str, follow: str) -> int:
    return ARMS.index((wave, part1, follow))


def group_page(part1: str) -> str:
    consensus = f'{CONSENSUS_LEAD} "{picture_words("consensus")}" {IMAGE_MARKER}'
    if part1 == "control":
        return control_task()
    if part1 == "consensus":
        return f"{read_carefully('QID14')}\n\n{consensus}"
    return f"{read_carefully('QID15')}\n\n{consensus}\n\n{inoculation_text()}"


def arm_text(wave: int, part1: str, follow: str) -> str:
    parts = [topic_text(), intro_text()]
    if wave >= 2:
        parts += [ASKED_T1, database_text(), group_page(part1), THANKS]
    if wave == 3:
        parts += [ASKED_T2, f'{FOLLOW_UP_LEAD} "{COMMITMENT_ITEM}". {FOLLOW_UP_TAIL}']
        if follow == "misinformation":
            misinfo = f'{MISINFO_LEAD} "{picture_words("misinformation")}" {IMAGE_MARKER}'
            parts += [database_text("misinfo", "QID34"), f"{read_carefully('QID25', 'misinfo')}"]
            parts += [misinfo]
        parts += [THANKS]
    return "\n\n".join(parts)


def arm_images(wave: int, part1: str, follow: str) -> list[str]:
    out = []
    if wave >= 2 and part1 in ("consensus", "inoculation"):
        out.append(image_id("consensus"))
    if wave == 3 and follow == "misinformation":
        out.append(image_id("misinformation"))
    return out


# The five questions: (data column stem, QID per wave: T1 Part1 Pre, T2 Part1 Post1, T3 Part2).
MEASURES: list[tuple[str, dict[int, tuple[str, str]]]] = [
    ("Belief", {1: ("part1", "QID6"), 2: ("part1", "QID33"), 3: ("misinfo", "QID6")}),
    ("HumanCausation", {1: ("part1", "QID8"), 2: ("part1", "QID35"), 3: ("misinfo", "QID8")}),
    ("PSC", {1: ("part1", "QID9"), 2: ("part1", "QID36"), 3: ("misinfo", "QID9")}),
    ("Worry", {1: ("part1", "QID11"), 2: ("part1", "QID37"), 3: ("misinfo", "QID11")}),
    ("SupportForAction", {1: ("part1", "QID12"), 2: ("part1", "QID38"), 3: ("misinfo", "QID12")}),
]


def _label(raw: str) -> str | None:
    text = html_text(raw).replace("\n", " ")
    return re.sub(r"\s+", " ", text).strip() or None


def item(part: str, qid: str) -> tuple[str, dict[str, Any]]:
    """(question, scale) from the slider's own text, range and labels."""
    p = questions(part)[qid]
    cfg = p["Configuration"]
    if p["QuestionType"] != "Slider" or cfg["NumDecimals"] not in ("0", 0):
        raise SystemExit(f"{part} {qid}: not a whole-number slider")
    if p["Validation"]["Settings"]["ForceResponse"] != "ON":
        raise SystemExit(f"{part} {qid}: answering was not forced")
    labels = [
        _label(v["Display"]) for _, v in sorted(p["Labels"].items(), key=lambda kv: int(kv[0]))
    ]
    shown = [lab for lab in labels if lab]
    lo, hi = int(cfg["CSSliderMin"]), int(cfg["CSSliderMax"])
    scale: dict[str, Any] = {"min": lo, "max": hi, "min_label": shown[0], "max_label": shown[-1]}
    if len(shown) == 3:
        # Seven label slots over a 1-7 slider, the middle one labelled: it sits at 4.
        if len(labels) != 7 or labels[3] != shown[1] or (lo, hi) != (1, 7):
            raise SystemExit(f"{part} {qid}: midpoint label not at the middle of 1-7")
        scale["mid_label"] = shown[1]
    elif len(shown) != 2:
        raise SystemExit(f"{part} {qid}: {len(shown)} labels")
    return html_text(p["QuestionText"]), scale


def outcomes_and_overrides() -> tuple[list[dict[str, Any]], dict[int, dict[int, dict[str, Any]]]]:
    """The five outcomes as T1 words them; per arm, where T2 or T3 words one differently."""
    outcomes = []
    overrides: dict[int, dict[int, dict[str, Any]]] = {}
    for t, (stem, waves) in enumerate(MEASURES):
        q1, s1 = item(*waves[1])
        lo, hi = s1["min"], s1["max"]
        outcomes.append(
            {
                "var": stem,
                "task_num": t,
                "question": q1,
                "scale": s1,
                "response_recode": {i: i for i in range(lo, hi + 1)},
            }
        )
        for wave in (2, 3):
            q, s = item(*waves[wave])
            if wave == 3:
                q0, s0 = item("no_misinfo", waves[3][1])
                if (q0, s0) != (q, s):
                    raise SystemExit(f"{stem}: the two Part 2 surveys word it differently")
            if (s["min"], s["max"]) != (lo, hi):
                raise SystemExit(f"{stem} T{wave}: range changed")
            over: dict[str, Any] = {}
            if q != q1:
                over["outcome_question"] = q
            if s != s1:
                over["scale"] = s
            if over:
                for code, arm in enumerate(ARMS):
                    if arm[0] == wave:
                        overrides.setdefault(code, {})[t] = over
    return outcomes, overrides


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

RAW_ANSWER = {
    "Belief": "BeliefInCC.{w}_1_{p}",
    "HumanCausation": "HumanCausation.{w}_1_{p}",
    "PSC": "PerceivedConsensus.{w}_1_{p}",
    "Worry": "Worry.{w}_1_{p}",
    "SupportForAction": "SupportForAction.{w}_1_{p}",
}
CLEAN_ANSWER = "{stem}.T{w}"
PERSONA_RAW = {
    "year_of_birth": "Birth_T1T2",
    "state": "State_T1T2",
    "education": "Education_T1T2",
    "sex": "Sex_T1T2",
    "party_id": "PoliticalParty_T1T2",
    "ideology_1_very_liberal_to_7_very_conservative": "LeftRingWing_1_T1T2",
}
PERSONA_COL = {
    "year_of_birth": "YearOfBirth",
    "state": "State",
    "education": "Education",
    "sex": "Sex",
    "party_id": "PoliticalParty",
    "ideology_1_very_liberal_to_7_very_conservative": "Ideology",
}
TIMERS = {
    "control": "ControlTime_Page.Submit_T1T2",
    "consensus": "ConsensusTime_Page.Submit_T1T2",
    "inoculation": "InoculationTIme_Page.Submit_T1T2",
}
MISINFO_TIMER = "MisinfoTime_Page.Submit_T3"


def raw_column(stem: str, wave: int) -> str:
    return RAW_ANSWER[stem].format(w=wave, p="T3" if wave == 3 else "T1T2")


@cache
def raw() -> pd.DataFrame:
    d = pd.read_csv(RAW_CSV)
    return d.rename(columns={"Unnamed: 0": ID_VAR})


def prep() -> pd.DataFrame:
    """The coded long spreadsheet: one row per person per wave answered."""
    d = raw()
    clean = pd.read_csv(CLEAN_CSV)
    if len(d) != 480 or len(clean) != 479:
        raise SystemExit(f"{len(d)} raw / {len(clean)} clean, expected 480 / 479")
    dropped = d[~d[ID_VAR].isin(clean["id"])]
    both_failed = (dropped["AttentionCheck.1_T1T2"] == "puce") & (
        dropped["AttentionCheck2_T3"] == "cyan"
    )
    if len(dropped) != 1 or not both_failed.all():
        raise SystemExit("the clean dataset's exclusion is not the one double attention failure")
    d = d[d[ID_VAR].isin(clean["id"])].reset_index(drop=True)
    c = clean.set_index("id").loc[d[ID_VAR]].reset_index()
    rows = []
    for i, r in d.iterrows():
        part1, follow = GROUPS[r["Group_T1T2"]]
        for page, timer in TIMERS.items():
            if pd.notna(r[timer]) != (page == part1):
                raise SystemExit(f"pid {r[ID_VAR]}: {timer} disagrees with {r['Group_T1T2']}")
        finished = r["Finished_T3"] is True or r["Finished_T3"] == "TRUE"
        if pd.notna(r[MISINFO_TIMER]) != (finished and follow == "misinformation"):
            raise SystemExit(f"pid {r[ID_VAR]}: {MISINFO_TIMER} disagrees with the group")
        for wave in (1, 2, 3):
            if wave == 3 and not finished:
                if any(pd.notna(r[raw_column(s, 3)]) for s, _ in MEASURES):
                    raise SystemExit(f"pid {r[ID_VAR]}: T3 answers without finishing Part 2")
                continue
            out: dict[str, Any] = {
                ID_VAR: int(r[ID_VAR]),
                ARM_VAR: arm_code(
                    wave, "none" if wave == 1 else part1, "none" if wave < 3 else follow
                ),
            }
            for stem, _ in MEASURES:
                v = r[raw_column(stem, wave)]
                lo, hi = (0, 100) if stem == "PSC" else (1, 7)
                if pd.isna(v) or v != int(v) or not lo <= v <= hi:
                    raise SystemExit(f"pid {r[ID_VAR]} {stem} T{wave}: {v!r}")
                if v != c.loc[i, CLEAN_ANSWER.format(stem=stem, w=wave)]:
                    raise SystemExit(f"pid {r[ID_VAR]} {stem} T{wave}: raw and clean differ")
                out[stem] = int(v)
            for field, var in PERSONA_RAW.items():
                v = r[var]
                out[PERSONA_COL[field]] = int(v) if isinstance(v, float) else v
            rows.append(out)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def recipe() -> dict[str, Any]:
    check_instrument()
    ds = read_any(DATA)
    if set(ds.df[ARM_VAR].unique()) != set(range(len(ARMS))):
        raise SystemExit(f"arm codes changed: {sorted(ds.df[ARM_VAR].unique())}")
    if ARM_VAR in ds.value_labels or "Ideology" in ds.value_labels:
        raise SystemExit("arm / Ideology should be numeric")
    outcomes, overrides = outcomes_and_overrides()
    arms = []
    for code, (wave, part1, follow) in enumerate(ARMS):
        arm: dict[str, Any] = {
            "raw": code,
            "condition_num": code,
            "factors": {
                "first_session": PART1_LEVELS[part1],
                "follow_up": FOLLOW_UP_LEVELS[follow],
            },
            "text": arm_text(wave, part1, follow),
            "images": arm_images(wave, part1, follow),
        }
        if code in overrides:
            arm["items"] = overrides[code]
        arms.append(arm)

    return {
        "study_id": STUDY,
        "source": "osf",
        "title": "Climate change misinformation: a word task, the 97% consensus pie chart, or the "
        "chart with an inoculation text, then a week later the 'Oregon Petition' "
        "misinformation or nothing; belief, perceived consensus, worry and support measured "
        "before, straight after and at the follow-up (US adults, Prolific, 2019)",
        "data_file": DATA_FILE,
        "licence": "CC BY 4.0, the licence set on the OSF node 6bjsn (read 22 Dec 2026).",
        "comparable_to_socsci210": False,
        "participant_id_var": ID_VAR,
        "notes": (__doc__ or "").strip(),
        "condition": {
            "source_var": ARM_VAR,
            "factors": ["first_session", "follow_up"],
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA_COL,
        "persona_missing": {},
        "persona_label_rewrite": {
            "Ideology": {1: "1 (Very Liberal)", 4: "4 (Moderate)", 7: "7 (Very Conservative)"},
        },
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--ocr", action="store_true", help="re-read the pictures (macOS)")
    ap.add_argument("--prep", action="store_true", help="write the coded .xlsx from the raw csv")
    ap.add_argument("--catalogue", action="store_true", help="add this study's images.json entries")
    args = ap.parse_args()
    if args.ocr:
        problems = run_ocr()
        print("\n".join(problems) or "every quoted word read by OCR or listed as read by eye")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated data/catalog/images.json ({STUDY} entries only)")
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
