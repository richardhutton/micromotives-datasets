#!/usr/bin/env python3
"""Write recipes/images/researchbox3520_logos.yaml: UK beef mince choices, labels as logos (IMG150).

    uv run python scripts/gen_researchbox3520_logos.py --prep       # pictures + coded data
    uv run python scripts/gen_researchbox3520_logos.py --ocr        # read fat and price (macOS)
    uv run python scripts/gen_researchbox3520_logos.py --catalogue  # add images.json entries
    uv run python scripts/gen_researchbox3520_logos.py              # write the recipe
    uv run python scripts/gen_researchbox3520_logos.py --check      # exit 1 if it differs

Edenbrandt AK & Häsler B, "Unravelling theory in choice analysis: do consumers fill in the
blanks?", European Review of Agricultural Economics, doi:10.1093/erae/jbaf009. ResearchBox
3520, CC BY 4.0. The same survey, sample, design, question, sample rules and persona as the
text half (scripts/gen_researchbox3520.py, whose docstring holds the shared judgements and
whose functions this script reuses). This is the other half: the two arms that showed the
four labels as LOGOS. V-C ("comprehensive", 496 people): every product card shows all four
logos, an absent label faded and crossed out with a red X. V-L in the export, V-A in the paper
("affirmative", 491): only the logos of the labels a product has, an absent one's place left
blank. One recipe, `label_display` the V-C/V-L contrast, as the text recipe's is T-C/T-L.

PICTURES. Each product card in the logo arms is ONE picture in the survey PDF (Materials/
Survey beef mince.pdf): four logo places across the top (Low Climate Impact, Fair to Nature,
Premium Quality Angus, RSPCA Assured, in that order on every card), a photograph of beef mince
in a tray, and the fat content and price printed at the right. 48 cards per arm, pages 5-17
(V-C) and 21-32 (V-L), plus each arm's intro, which shows the four logos at full size, each
above its description, where the text arms print the label's name; the two arms' intro logos
are the same pixels (asserted). The PDF embeds each card as a JPEG with a soft mask that rounds
its corners; --prep writes each picture as a PNG composited over white with its own mask,
which is what the page showed (the bare JPEG has black corners no respondent saw). Every
picture is decoded with poppler's pdfimages; nothing is redrawn. 100 pictures: 96 cards and 4
logos. The lamb experiment's pictures (pages 57-73) are a different sample and not used.

TIE OF EACH CARD TO ITS CHOICE SET (the build turns on it; proved, not assumed). The cards
appear in the PDF two per screen, eight screens per block, blocks 1-3 in order: the
structure pdftotext shows for these arms (eight copies of the question under each
Beef_V?_B<k> heading) and the text arms' proven layout. Screen k of block b is taken to be
the k-th choice set of block b in design order (the export's own variable order, c2b1 c3b1
c12b1 ...), and then CHECKED against what the two pictures show, read two independent ways:
  * the labels, by pixels: in V-C a crossed-out logo carries a red X, so the count of red
    pixels in each of the four logo places separates present from absent; in V-L an absent
    logo's place is blank, so the count of non-white pixels does. Each place's counts fall
    into two groups far apart (thresholds asserted to sit in the gap).
  * the fat content and price, by OCR (macOS Vision, --ocr, stored in logo_ocr.json beside
    the deposit): every card's "<n>% FAT" and "£<x.xx>" read and parsed.
The two cards' (four labels, fat, price) must equal the set's two design alternatives, in
either order, on every one of the 48 screens of each arm; they do, and the order decides which
picture is alternative 1. A screen order other than the design's fails this (tested). Which
picture the PDF prints first varies from screen to screen, as in the text arms.

OPTION ORDER: as in the text half (CONVENTIONS, the osf_ct8ae ruling): no .qsf and no
per-person order, so the options are listed in the data file's order after the clause, the
answer coded 1 and 2 the design's alternatives and 3 neither, each option's attributes kept
as factors option_<k>_<attribute>.

CONDITION, per arm (one arm per arm-and-set, 48): the arm's intro page word-for-word, each
logo in its place as `"<the logo's words>" <image>` followed by its description; without "You
will make in total 8 purchase choices." (survey mechanics, as in the text half). Then the
clause and the options: "Option 1:" and "Option 2:" (ours), each the card's words in
quotation marks and its picture, and "Option 3:" (ours) with the screen's own opt-out line,
"If these products were the only to choose from I would not purchase any." The question is
the screen's own, with '1 means "Option 1"; 2 means "Option 2"; 3 means "Option 3".' (ours).
The intro is in each arm's text, not shared_context, because a shared context cannot cite
pictures; it is identical in all 48 arms.

WORDS IN THE PICTURES (text_in_image), left to right, then top to bottom, " / " between
groups: each logo's printed words ("LOW CLIMATE IMPACT", "FAIR TO NATURE RSPB", "Premium
Quality Angus", "RSPCA ASSURED", read from the full-size intro logos and checked by eye on the
cards), then "<n>% FAT" and "£<x.xx>". A V-C card's crossed-out logos are still printed, faded,
so their words are listed too: a V-C card's words name all four labels whatever the product
has; which are crossed out is in the picture, the card's description (ours) and the factors.
A V-L card's words name only the logos it shows.

PERSONA: age and gender, as in the text half (the 4 "Prefer to self-describe" left blank).
The raw export also holds education, household size, children and income, asked after the
choices; neither half carries them yet.

Reference: the authors' MNL in WTP space (Code/wMNL_VC.R; the V-A model) re-estimated on the
built rows equals the same model on Beef_CE_Survey.txt (Group_VC, Group_VA); opt-outs per
person by arm equal the do-file's all_SQ; and the published mixed-logit means
(wMLec_b_estimates_short.xlsx: V-C above V-A for all four labels) hold in the reproduced MNL.
See tests/test_gen_researchbox3520_logos.py.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import subprocess
import sys
import tempfile
import zlib
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_researchbox3520 as text

REPO = text.REPO
STUDY_ID = text.STUDY_ID
EXPERIMENT = "logos"
RAW = text.RAW
PDF = text.PDF
PICTURES = RAW / "logo_pictures"
OCR_FILE = RAW / "logo_ocr.json"
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
RECIPE = REPO / "recipes" / "images" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
CATALOG = REPO / "data" / "catalog" / "images.json"

TITLE = (
    "Which of two packs of beef mince would you buy, or neither? Welfare, nature, climate "
    "and quality labels shown as logos, every logo shown (absent ones crossed out) or only "
    "those present (UK)"
)

# Arm prefix -> (treatment code in the analysis file, factor level, PDF tag, arm-code offset,
# the PDF pages holding its 48 cards).
ARMS: dict[str, tuple[int, str, str, int, tuple[int, int]]] = {
    "vc": (1, "comprehensive", "Beef_VC", 0, (5, 17)),
    "vl": (2, "affirmative", "Beef_VL", 24, (21, 32)),
}
INTRO_PAGES = {"vc": (3, 4), "vl": (19, 20)}
OPT_OUT = text.OPT_OUT + "."
CLAUSE = text.CLAUSE

# The four labels in the cards' left-to-right order: design column, its printed words, the
# x-range of its place on a 300 x 201 card, and the text half's intro heading it replaces.
LOGOS = [
    ("cl", "LOW CLIMATE IMPACT", (9, 78), "Low Climate Impact - certified"),
    ("ftn", "FAIR TO NATURE RSPB", (88, 147), "Fair-to-Nature - certified"),
    ("q", "Premium Quality Angus", (157, 224), "Premium Quality Angus - certified"),
    ("rspca", "RSPCA ASSURED", (234, 293), "RSPCA Assured"),
]
LOGO_WORDS = {col: words for col, words, _, _ in LOGOS}
LOGO_ROWS = (6, 80)
CARD_SIZE = (201, 300)  # rows, columns
# Dark or saturated (non-red) pixels in a logo place: present above, absent below. The
# counts fall in two groups far apart (at most 13 and at least 493); card_logos asserts
# each count is in one of them.
STRONG = 200

LOGO_NAMES = {"cl": "Low Climate Impact", "ftn": "Fair to Nature", "q": "Premium Quality Angus"}
LOGO_NAMES["rspca"] = "RSPCA Assured"
LOGO_LOOKS = {
    "cl": "a green circle with a pale footprint and the words",
    "ftn": "a black-outlined shield with black plant and bird silhouettes over a blue wave, "
    "a green band at the foot, and the words",
    "q": "a black serrated seal around a white centre drawn with a cow's head, and the words",
    "rspca": "a hen, a pig and a fish in orange, pink and blue, above the words",
}


# ---------------------------------------------------------------------------
# Pictures, decoded from the PDF
# ---------------------------------------------------------------------------


def _pnm(path: Path) -> np.ndarray:
    data = path.read_bytes()
    magic, w, h, _maxval, body = data.split(maxsplit=4)
    w, h = int(w), int(h)
    if magic == b"P6":
        arr = np.frombuffer(body[: w * h * 3], np.uint8).reshape(h, w, 3)
    else:
        assert magic == b"P5", path
        arr = np.frombuffer(body[: w * h], np.uint8).reshape(h, w)
    return arr


@dataclass(frozen=True)
class Picture:
    page: int
    num: int  # pdfimages' running number
    rgb: np.ndarray  # composited over white with its soft mask, if it has one

    @property
    def shape(self) -> tuple[int, int]:
        return (self.rgb.shape[0], self.rgb.shape[1])


@cache
def pdf_pictures() -> tuple[Picture, ...]:
    """Every picture on pages 3-32, in the PDF's order, composited over white."""
    listing = subprocess.run(
        ["pdfimages", "-list", "-f", "3", "-l", "32", str(PDF)],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()[2:]
    rows = [line.split() for line in listing]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdfimages", "-p", "-f", "3", "-l", "32", str(PDF), f"{tmp}/i"], check=True)
        files = {int(p.stem.split("-")[2]): p for p in Path(tmp).iterdir()}
        out = []
        for i, r in enumerate(rows):
            if r[2] != "image":
                assert r[2] == "smask", r
                continue
            page, num = int(r[0]), int(r[1])
            rgb = _pnm(files[num]).astype(np.int64)
            assert rgb.ndim == 3, r
            nxt = rows[i + 1] if i + 1 < len(rows) else None
            if nxt and nxt[2] == "smask" and nxt[11] == r[11]:  # same object id: its mask
                mask = _pnm(files[int(nxt[1])]).astype(np.int64)
                mask = mask[:, :, 0] if mask.ndim == 3 else mask
                assert mask.shape == rgb.shape[:2]
                m = mask[:, :, None]
                rgb = (rgb * m + 255 * (255 - m) + 127) // 255
            out.append(Picture(page, num, rgb.astype(np.uint8)))
    return tuple(out)


def png_bytes(rgb: np.ndarray) -> bytes:
    """A plain 8-bit RGB PNG; deterministic for a given zlib."""

    def chunk(tag: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body))

    h, w, _ = rgb.shape
    raw = b"".join(b"\x00" + rgb[y].tobytes() for y in range(h))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def intro_logos(prefix: str) -> list[Picture]:
    first, last = INTRO_PAGES[prefix]
    pics = [p for p in pdf_pictures() if first <= p.page <= last]
    assert len(pics) == 4, (prefix, [p.shape for p in pics])
    return pics


def cards(prefix: str) -> list[Picture]:
    first, last = ARMS[prefix][4]
    pics = [p for p in pdf_pictures() if first <= p.page <= last]
    assert len(pics) == 48 and all(p.shape == CARD_SIZE for p in pics), prefix
    return pics


def card_logos(prefix: str, pic: Picture) -> dict[str, float]:
    """Which labels a card shows, from its pixels (see the docstring).

    A logo that is there has dark or strongly coloured pixels; a crossed-out one is faded
    to light grey under a red X, and a V-L card leaves an absent one's place white. So the
    count of pixels that are dark or saturated, the X's red excepted, is near zero for an
    absent label in either arm and in the hundreds for a present one.
    """
    a = pic.rgb.astype(np.int64)[LOGO_ROWS[0] : LOGO_ROWS[1]]
    out = {}
    for col, _, (x0, x1), _ in LOGOS:
        place = a[:, x0:x1]
        red = (place[:, :, 0] - np.maximum(place[:, :, 1], place[:, :, 2])) > 40
        strong = int(((place.min(axis=2) < 100) & ~red).sum())
        assert strong < STRONG / 5 or strong > STRONG * 2, (pic.num, col, strong)  # the gap
        out[col] = 1.0 if strong > STRONG else 0.0
        if prefix == "vc" and col != "rspca":  # RSPCA's own pink reads as red; the rest
            assert (int(red.sum()) > 100) == (out[col] == 0.0), (pic.num, col)  # X iff absent
        if prefix == "vl":
            assert int(red.sum()) == 0 or col == "rspca", (pic.num, col)  # no X in V-L
    return out


# ---------------------------------------------------------------------------
# Fat and price, read by OCR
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


def run_ocr() -> dict[str, list[str]]:
    """Every card picture's lines, top to bottom, keyed by PDF image number."""
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        paths = []
        for prefix in ARMS:
            for pic in cards(prefix):
                p = Path(tmp) / f"{pic.num}.png"
                p.write_bytes(png_bytes(pic.rgb))
                paths.append(str(p))
        res = subprocess.run([str(exe), *paths], check=True, capture_output=True)
    raw = json.loads(res.stdout)
    return {
        k.removesuffix(".png"): [x["text"] for x in sorted(v, key=lambda line: line["y"])]
        for k, v in sorted(raw.items(), key=lambda kv: int(kv[0].removesuffix(".png")))
    }


FAT_OCR = re.compile(r"^(\d+)\s*%\s*FAT$")
PRICE_OCR = re.compile(r"^[£€E]\s*(\d\.\d\d)$")  # OCR reads the pound sign as a euro sign


@cache
def ocr() -> dict[str, list[str]]:
    data: dict[str, list[str]] = json.loads(OCR_FILE.read_text())
    return data


def fat_price(pic: Picture) -> tuple[float, float]:
    lines = ocr()[str(pic.num)]
    fats = [m.group(1) for x in lines if (m := FAT_OCR.match(x.strip()))]
    prices = [m.group(1) for x in lines if (m := PRICE_OCR.match(x.strip()))]
    assert len(fats) == 1 and len(prices) == 1, (pic.num, lines)
    return float(fats[0]), float(prices[0])


# ---------------------------------------------------------------------------
# The tie of every card to its design alternative
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Card:
    prefix: str
    choice_set: int
    alternative: int  # the design's (and the export's) numbering
    pic: Picture
    levels: tuple[float, ...]  # in text.ATTRS order, as read from the picture

    @property
    def image_id(self) -> str:
        return f"{STUDY_ID}_{self.prefix}_c{self.choice_set:02d}_alt{self.alternative}"

    @property
    def file(self) -> Path:
        return PICTURES / f"{self.image_id}.png"

    def level(self, col: str) -> float:
        return self.levels[text.ATTRS.index(col)]

    @property
    def words(self) -> str:
        shown = [w for col, w, _, _ in LOGOS if self.prefix == "vc" or self.level(col) == 1]
        return " / ".join([*shown, f"{int(self.level('fat'))}% FAT", f"£{self.level('price'):.2f}"])

    @property
    def description(self) -> str:
        parts = []
        for col, w, _, _ in LOGOS:
            look = f'{LOGO_NAMES[col]} ({LOGO_LOOKS[col]} "{w}")'
            if self.level(col) == 1:
                parts.append(look)
            elif self.prefix == "vc":
                parts.append(f"{look}, faded and crossed out with a large red X")
        if self.prefix == "vc":
            top = "Across the top, four label logos in a row: " + "; ".join(parts) + "."
        elif parts:
            top = (
                "Across the top, in fixed places along a row (an absent label's place left "
                "blank): " + "; ".join(parts) + "."
            )
        else:
            top = "No label logos: the row across the top is blank."
        return (
            "A white product card with rounded corners and a thin grey border. "
            + top
            + " Below, a photograph of raw beef mince in a clear plastic tray, and to its "
            f'right, in black, "{int(self.level("fat"))}% FAT" above the price '
            f'"£{self.level("price"):.2f}" in larger type.'
        )


def screen_sets(block: int) -> list[int]:
    """Choice sets of a block in design order (the export's variable order)."""
    d = text.design()
    return sorted(int(s) for s in d.index[d.Block == block])


@cache
def choice_cards(prefix: str) -> dict[int, tuple[Card, Card]]:
    """Choice set -> (card of alternative 1, card of alternative 2), proved from pixels+OCR."""
    pics = cards(prefix)
    order = [s for b in (1, 2, 3) for s in screen_sets(b)]
    assert len(order) == 24
    out: dict[int, tuple[Card, Card]] = {}
    for k, s in enumerate(order):
        read = []
        for pic in pics[2 * k : 2 * k + 2]:
            logos = card_logos(prefix, pic)
            fat, price = fat_price(pic)
            got = {**logos, "fat": fat, "price": price}
            read.append((pic, tuple(got[a] for a in text.ATTRS)))
        alts = (text.alt(s, 1), text.alt(s, 2))
        assert {read[0][1], read[1][1]} == set(alts) and alts[0] != alts[1], (prefix, s, read)
        first = read if read[0][1] == alts[0] else read[::-1]
        out[s] = (
            Card(prefix, s, 1, first[0][0], first[0][1]),
            Card(prefix, s, 2, first[1][0], first[1][1]),
        )
    return out


def all_cards() -> list[Card]:
    return [c for p in ARMS for s in range(1, 25) for c in choice_cards(p)[s]]


# ---------------------------------------------------------------------------
# The intro
# ---------------------------------------------------------------------------


def logo_id(col: str) -> str:
    return f"{STUDY_ID}_logo_{text.FACTOR_NAME[col]}"


def logo_file(col: str) -> Path:
    return PICTURES / f"{logo_id(col)}.png"


# The intro page shows the logos in this order, each above its description.
INTRO_ORDER = ["rspca", "ftn", "cl", "q"]


def intro_paragraphs() -> list[str]:
    """The text half's paragraphs, each label heading replaced by its logo."""
    heading = {h: col for col, _, _, h in LOGOS}
    out = []
    for p in text.INTRO_PARAGRAPHS:
        head, _, rest = p.partition("\n")
        if head in heading:
            col = heading[head]
            words = next(w for c, w, _, _ in LOGOS if c == col)
            out.append(f'"{words}" <image>\n{rest}')
        else:
            out.append(p)
    return out


def intro() -> str:
    """The logo arms' intro, words asserted equal to each arm's own page."""
    paragraphs = intro_paragraphs()
    words = " ".join(paragraphs)
    for _, w, _, _ in LOGOS:
        words = words.replace(f'"{w}" <image>', "")
    for prefix in ARMS:
        tag = ARMS[prefix][2]
        pdf = " ".join(text.section(f"Intro_{tag}", f"{tag}_B1")).split()
        assert pdf == words.split(), prefix
    got = [i for p in paragraphs for i in INTRO_ORDER if f'"{LOGO_WORDS[i]}" <image>' in p]
    assert got == INTRO_ORDER
    assert sum(p.count(text.DROPPED) for p in paragraphs) == 1
    return "\n\n".join(paragraphs).replace(" " + text.DROPPED, "")


def check_intro_logos() -> None:
    """Both arms' intro logos are the same pixels, in INTRO_ORDER."""
    vc, vl = intro_logos("vc"), intro_logos("vl")
    for a, b in zip(vc, vl, strict=True):
        assert a.rgb.shape == b.rgb.shape and (a.rgb == b.rgb).all()
    # By size, matched to the logos seen on page 3-4 (see the docstring).
    assert [p.shape for p in vc] == [(314, 213), (288, 175), (188, 191), (250, 250)]


def screen_check() -> None:
    """Each arm's PDF section holds 3 blocks x 8 screens of the question and opt-out."""
    q1 = "Which beef mince product would you purchase if it was a real purchase situation?"
    for prefix in ARMS:
        tag = ARMS[prefix][2]
        for block in (1, 2, 3):
            end = (
                f"{tag}_B{block + 1}"
                if block < 3
                else ("Beef_Pilot only Comment field" if prefix == "vc" else "Intro_Beef_TC")
            )
            body = [x for x in text.section(f"{tag}_B{block}", end) if x]
            starts = [i for i, x in enumerate(body) if x == q1]
            assert len(starts) == 8 and starts[0] == 0, (tag, block)
            for a, b in zip(starts, [*starts[1:], len(body)], strict=True):
                task = body[a:b]
                # The question, then the opt-out: no card words, the cards being pictures.
                assert " ".join(task[:3]) == text.QUESTION, task
                assert " ".join(task[3:]) == OPT_OUT, task


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------


def prep() -> pd.DataFrame:
    """One row per logo-arm person: each set's arm code and answer (1/2/3), and the persona."""
    ce = text.analysis_file()
    rows = []
    for pid, g in ce.groupby("id"):
        t = int(g.treatment.iloc[0])
        prefix = next((p for p, a in ARMS.items() if a[0] == t), None)
        if prefix is None:
            continue
        assert len(g) == 8 and g.Choicesituation.nunique() == 8
        row: dict[str, Any] = {"pid": int(pid)}
        for _, r in g.iterrows():
            s = int(r.Choicesituation)
            row[f"a_c{s}"] = s + ARMS[prefix][3]
            row[f"r_c{s}"] = int(r.choice)  # 1 = design alt 1, 2 = alt 2, 3 = neither
        age = int(g.age.iloc[0])
        assert 18 <= age <= 120
        row["age"] = age
        row["gender"] = text.GENDER.get(int(g.gender.iloc[0]))
        rows.append(row)
    cols = ["pid"] + [f"{x}_c{s}" for s in range(1, 25) for x in ("a", "r")] + ["age", "gender"]
    out = pd.DataFrame(rows)[cols]
    for c in cols[1:-1]:
        out[c] = out[c].astype("Int64")
    assert len(out) == 987 and out.pid.is_unique
    return out


def write_pictures() -> None:
    PICTURES.mkdir(exist_ok=True)
    for c in all_cards():
        c.file.write_bytes(png_bytes(c.pic.rgb))
    for col, pic in zip(INTRO_ORDER, intro_logos("vc"), strict=True):
        logo_file(col).write_bytes(png_bytes(pic.rgb))


# ---------------------------------------------------------------------------
# Catalogue
# ---------------------------------------------------------------------------

LICENCE_IMG = "CC BY 4.0 (ResearchBox 3520; the box page states every posted file is CC BY 4.0)."


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def catalogue_entries() -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    pdf_ref = "https://researchbox.org/3520 (Materials/Survey beef mince.pdf"
    for col, pic in zip(INTRO_ORDER, intro_logos("vc"), strict=True):
        words = LOGO_WORDS[col]
        out[logo_id(col)] = {
            "file": str(logo_file(col).relative_to(REPO / "data")),
            "sha256": _sha(logo_file(col)),
            "source": f"{pdf_ref}, page {pic.page}, image {pic.num}, decoded with pdfimages "
            "and composited over white with its own soft mask where it has one); shown on "
            "the intro page of both logo arms (the V-L arm's copy, pages 19-20, is the same "
            "pixels)",
            "licence": LICENCE_IMG,
            "text_in_image": words,
            "description": f"The {LOGO_NAMES[col]} label logo at full size, on white: "
            f'{LOGO_LOOKS[col]} "{words}".',
        }
    for c in all_cards():
        arm = "V-C" if c.prefix == "vc" else "V-L"
        out[c.image_id] = {
            "file": str(c.file.relative_to(REPO / "data")),
            "sha256": _sha(c.file),
            "source": f"{pdf_ref}, page {c.pic.page}, image {c.pic.num}, decoded with "
            "pdfimages and composited over white with its own soft mask); the "
            f"{arm} arm's card for choice set {c.choice_set}, design alternative "
            f"{c.alternative} (Data/Beef_Design_1Sept2023.xlsx), tied by its logos (pixels) "
            "and fat and price (OCR)",
            "licence": LICENCE_IMG,
            "text_in_image": c.words,
            "description": c.description,
        }
    return out


def write_catalogue() -> None:
    """Add or refresh only this study's entries; re-read first, others are editing too."""
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def arm_text(s: int, prefix: str) -> str:
    c1, c2 = choice_cards(prefix)[s]
    return (
        f"{intro()}\n\n{CLAUSE}\n\n"
        f'Option 1:\n"{c1.words}" <image>\n\n'
        f'Option 2:\n"{c2.words}" <image>\n\n'
        f"Option 3:\n{OPT_OUT}"
    )


def arms() -> list[dict[str, Any]]:
    out = []
    logos = [logo_id(c) for c in INTRO_ORDER]
    for prefix, (_, level, _, offset, _) in ARMS.items():
        for s in range(1, 25):
            c1, c2 = choice_cards(prefix)[s]
            factors = {"label_display": level, "choice_set": f"c{s:02d}"}
            factors["design_block"] = str(int(text.design().loc[s].Block))
            for k in (1, 2):
                for a, v in zip(text.ATTRS, text.alt(s, k), strict=True):
                    factors[f"option_{k}_{text.FACTOR_NAME[a]}"] = text.level_text(a, v)
            out.append(
                {
                    "raw_values": {"a_c1": s + offset},
                    "condition_num": s + offset - 1,
                    "factors": factors,
                    "text": arm_text(s, prefix),
                    "images": [*logos, c1.image_id, c2.image_id],
                }
            )
    return out


NOTES = """\
{paper}

GENERATED by scripts/gen_researchbox3520_logos.py; every judgement is in its docstring, and
the judgements shared with the text half in scripts/gen_researchbox3520.py's. A discrete
choice experiment fielded to UK adults who buy food (TGM Research panel, autumn 2023): eight
choices between two 500 g packs of British beef mince described by four labels (RSPCA
Assured, Fair to Nature, Low Climate Impact, Premium Quality Angus), fat content and price,
or neither. Ngene design: 24 choice sets in 3 blocks of 8, each person one block. Built here:
the two arms that showed the labels as LOGOS, 987 people, 7,896 rows: label_display =
comprehensive (the authors' V-C, 496 people: all four logos on every card, an absent label's
logo faded and crossed out with a red X) and affirmative (V-L in the export, V-A in the paper,
491: only the logos a product has). The text arms are researchbox3520_text. Sample: the
authors' analysis file, re-derived from the raw export person by person.

Each product card is one picture from the survey PDF (96, plus the four logos the intro page
shows above their descriptions), composited over white with its own mask. Each card is tied
to its design choice set and alternative by what it shows: its four logo places read by
pixels (a red X, or a blank place) and its fat and price read by OCR, which must equal the
design's two alternatives on every screen, the screens taken in the design's block order.

Condition: the arm's intro page word-for-word, each logo as its printed words in quotation
marks and the picture, less "{dropped}" (survey mechanics); then the clause "{clause}"
and "Option 1:", "Option 2:" (each the card's printed words in quotation marks and the
picture), "Option 3:" and the screen's opt-out line. A V-C card's printed words include its
crossed-out logos; the crossing out is in the picture and the factors. Added words (ours):
the clause, the option labels, and after the question '1 means "Option 1"; 2 means "Option
2"; 3 means "Option 3".'. Each option's attributes are factors (option_<k>_<attribute>).

Persona: age (years) and gender (Female, Male; "Prefer to self-describe" left blank), as in
the text half. Reference: the authors' MNL in WTP space (Code/wMNL_VC.R and its V-A twin)
re-estimated on the built rows equals the same model on Beef_CE_Survey.txt; see
tests/test_gen_researchbox3520_logos.py."""


def recipe() -> dict[str, Any]:
    question = f'{text.QUESTION} 1 means "Option 1"; 2 means "Option 2"; 3 means "Option 3".'
    return {
        "study_id": STUDY_ID,
        "source": "researchbox",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": text.LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": NOTES.format(paper=text.PAPER, dropped=text.DROPPED, clause=CLAUSE),
        "condition": {
            "source_vars": ["a_c1"],
            "factors": ["label_display", "choice_set"],
            "arms": arms(),
        },
        "outcomes": [
            {
                "var": f"r_c{s}",
                "task_num": s - 1,
                "question": question,
                "scale": {"min": 1, "max": 3, "nominal": True},
                "condition_var": f"a_c{s}",
            }
            for s in range(1, 25)
        ],
        "response_recode": {1: 1, 2: 2, 3: 3},
        "missing_codes": [],
        "persona_map": {"age": "age", "gender": "gender"},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="pictures and the coded data")
    ap.add_argument("--ocr", action="store_true", help="read every card's fat and price")
    ap.add_argument("--catalogue", action="store_true", help="add images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.ocr:
        OCR_FILE.write_text(json.dumps(run_ocr(), indent=1, ensure_ascii=False))
        print(f"wrote {OCR_FILE.relative_to(REPO)}")
        return 0
    if args.prep:
        text.check_sample()
        screen_check()
        check_intro_logos()
        write_pictures()
        prep().to_csv(RAW / DATA_FILE, index=False)
        print(f"wrote {PICTURES.relative_to(REPO)}/ and {(RAW / DATA_FILE).relative_to(REPO)}")
        return 0
    if args.catalogue:
        write_catalogue()
        print(f"updated data/catalog/images.json ({STUDY_ID} logo entries only)")
        return 0
    out = render()
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == out
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(out)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
