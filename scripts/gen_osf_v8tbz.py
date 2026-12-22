#!/usr/bin/env python3
"""Write recipes/images/osf_v8tbz.yaml: greenwashing training and eight adverts (IMG224).

    uv run python scripts/gen_osf_v8tbz.py --ocr        # re-read the eight adverts (macOS Vision)
    uv run python scripts/gen_osf_v8tbz.py --prep       # (re)write the coded long .xlsx
    uv run python scripts/gen_osf_v8tbz.py --catalogue  # (re)write this study's images.json entries
    uv run python scripts/gen_osf_v8tbz.py              # write the recipe
    uv run python scripts/gen_osf_v8tbz.py --check      # exit 1 if it differs

Philipp von Sicherer & Gordon Pennycook, "Greenwashing Training Fosters a General Skepticism
Toward Advertisements" (Cornell M.A. thesis, 2025, doi:10.7298/9bw9-zf91, CC BY 4.0 on
eCommons; OSF v8tbz, no licence set on the node). Fetched 22 Dec 2026 into data/raw/osf_v8tbz/
(gitignored), every file checked against the sha256 OSF records: main.qsf (Method/Qualtrics
Files/"The Impact of Greenwashing Training on Greenwashing Detection and Healthwashing
Detection.qsf"), training.docx and notraining.docx (the two texts), the eight adverts
(<brand>_d.jpg / <brand>_n.jpg, Method/Advertisements ... "<Brand> (deceptive).jpg" /
"(non-deceptive).jpg"), ds.csv (Results/Datasets, the Qualtrics export), analysis.R
(Results/R Code/"Data Analysis.R"), supplement.pdf, and thesis.pdf (eCommons).

THE DESIGN (main.qsf survey flow; thesis pp. 17-19, Figure 5). US Prolific adults, 3 December
2024. Consent, two screeners ("Puppy is to dog as kitten is to?" ends the survey unless the
answer contains "cat" or "car"), demographics, then `condition` (1 training, 0 no training,
a block randomiser): the training text "Detecting deceptive sustainability claims" or the
control text "The art of American advertising: A marketing revolution". Then one transition
page and FOUR adverts, one per brand, each on its own block: `counterbalance` 1 shows Stimulus 1
and 2 deceptive and 3 and 4 non-deceptive, `counterbalance` 0 the reverse. The four blocks run
through a block randomiser (subset 4, even presentation): the ORDER was randomised per person
and is NOT recorded (the export has no display-order columns), so nothing is said about it.
Each advert block has three pages (thesis p. 18; the .qsf's page breaks): the advert and five
perceived-greenwashing sliders; five perceived-healthwashing sliders WITHOUT the advert; then
attitude to the advert (five 1-7 word pairs), to the brand (five) and purchase intention (two
1-7 agreement items). The 12 thinking-style items and the debrief follow all four adverts.

WHICH PICTURE IS WHICH STIMULUS. The .qsf cites each advert by its Qualtrics library ID
(`Graphics`), never by file name, so the mapping was established two ways, independently:
  1. the eight graphics as served by Qualtrics from those IDs (cornell.ca1.qualtrics.com
     ControlPanel/Graphic.php?IM=<id>, 560x700) were compared with the OSF files (1080x1350)
     after resizing both to 112x140: each graphic matches exactly one file (mean absolute
     pixel difference 1.0-1.8 of 255; the next nearest 18-114): Stimulus 1 = The Collective,
     2 = Milo, 3 = Nesquik, 4 = Quorn, "(d)" = the "(deceptive)" file, "(nd)" = "(non-deceptive)".
     The same IDs are in the deposit's "Expert Rating 2.qsf" (the second expert rating of the
     revised adverts, supplement B).
  2. the per-advert means and SDs of the built rows reproduce the supplement's Tables SME1 and
     SME2 (by brand and version) to the printed two decimals (tests/test_gen_osf_v8tbz.py).
The OSF files are what was shown: higher-resolution originals of the fielded graphics.

WORDS IN THE PICTURES (text_in_image). Every word printed on the advert, " / " between blocks,
line wraps inside a block joined with a space, in reading order: the advert's own copy, then
the words on the front pack. Each word is checked against macOS Vision OCR (--ocr); the words
OCR misreads or cannot read are listed in OCR_MISSES and were read by eye from enlarged crops.
Left out and described instead: brand logos drawn as pictures (The Collective's cow-head
logo), the packs behind the front one (The Collective's side pots repeat the front pot's
words, with their flavour names cut off), small print too small to read (Milo's nutrition
panel and halal mark, Nesquik's side panel and EU organic leaf, Quorn's pack icons and the
faint line at the foot), registered-trade-mark signs, and a small mark after Milo's
"JAUH" that cannot be told apart. Accents are the packs' own (INGRÉDIENTS, INGREDIËNTEN,
NATÜRLICHE, FABRIQUÉ); the long dash in Nesquik's and Quorn's copy is kept as a dash.

CONDITION. No shared context. Each arm, word-for-word from main.qsf (HTML removed; the same
words as the two .docx files, asserted in the test), with three joins of OURS:
  - "Please read the text carefully." (the last sentence of the page before the text; its
    "On the next page, you will find a short text about ..." is survey mechanics and dropped)
    then the group's text, heading and paragraphs as lines;
  - the transition page word-for-word: "Now, we will show you four different advertisements,
    and we will ask you various questions about them. Please examine each advertisement
    carefully.";
  - OURS: "One of the four advertisements:" then the advert's words in quotation marks and
    the picture; then OURS: PAGES (below), true for every row, naming no position.
The arm says nothing about the person's other three adverts or which of them were deceptive.

OUTCOMES. 22 per advert, task order = screen order. The stems are the .qsf's; each item is the
stem followed by its statement in quotation marks (a word pair as "Bad" - "Good").
  0-4   perceived greenwashing, 0-100 slider, labels Strongly disagree / Neither agree nor
        disagree / Strongly agree (the slider started near the middle and showed its value;
        answering was not forced, so an untouched slider is a blank);
  5-9   perceived healthwashing, the same scale;
  10-14 "I consider the advertisement to be..." Bad:Good, Unpleasant:Pleasant,
        Unfavorable:Favorable, Unconvincing:Convincing, Incredible:Credible (1-7);
  15-19 "I consider the brand to be..." Bad:Good, Unattractive:Attractive, Negative:Positive,
        Not likeable:Likeable, Not recommendable:Recommendable (1-7);
  20-21 purchase intention, "I would buy this product." / "I would recommend this product to
        my friends." (1 Strongly disagree ... 7 Strongly agree).
NOT BUILT: the 24 thinking-style items (asked once, after all four adverts, in an order the
data do not record), the screeners, the page timers.

WHO. ds.csv: 524 responses (three header rows). The six who failed the first screener were
stopped before the texts and have no answers (thesis p. 10: "six of them were removed");
everyone else is kept, including the 19 who stopped part-way (the authors kept them too).
`pid` is the 1-based response row. Each person's answers to a brand sit in exactly one version's
columns, the one `counterbalance` says (asserted by --prep).

PERSONA, asked BEFORE the texts: age (typed), gender, ethnicity (choose any; the export joins
several with commas), education, household income, party (Democrat / Republican / Independent
/ Other), political preference (a six-point Democratic-Republican lean), social and economic
views, 2020 and 2024 presidential vote, belief in God or Gods (0-7, ends labelled), and
whether the person identifies as transgender. Missing: "Prefer not to answer" / "Prefer not to
say" (gender, transgender, both votes). Rewritten labels: "Other candidate (please specify)"
to "Other candidate", "Other (please specify)" to "Other", and the belief scale's ends "Not at
all 0" / "Very much 7" to "0 (Not at all)" / "7 (Very much)". Education "Unknown" was offered
and chosen by no one, so no declaration is made for it. NOT mapped: the ZIP code, the
free-text "please specify" answers. NEW CROSSWALK SCHEMES (us_osf_v8tbz) for education,
income and ethnicity: see data/catalog/persona_crosswalk_*.json, _about. The single answers
"Chinese" and "Indian" are rewritten here to "Other or Asian", the US layer's value, because
the flat crosswalk already maps those two strings to the UK layer's "Asian or Asian British".

UK FIT. A US sample (thesis p. 10, "U.S. residency"); screened 22 Dec 2026 as suitable for the
general tier: the four brands are sold in the UK, and The Collective's advert says "THE UK'S
FIRST CARBON NEUTRAL DAIRY YOGURT" and "British live yoghurt". The control text is about the
history of American advertising.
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

STUDY = "osf_v8tbz"
IMG = "IMG224"
RAW = REPO / "data" / "raw" / STUDY
QSF = RAW / "main.qsf"
RAW_CSV = RAW / "ds.csv"
OCR_FILE = RAW / "ocr.json"
DATA_FILE = "osf_v8tbz_coded.xlsx"
DATA = RAW / DATA_FILE
RECIPE = REPO / "recipes" / "images" / f"{STUDY}.yaml"

ID_VAR = "pid"
TRAINING_VAR = "training"
BRAND_VAR = "brand"
DECEPTIVE_VAR = "deceptive"
TRAINING_LEVELS = {0: "history of American advertising", 1: "greenwashing training"}
VERSION_LEVELS = {0: "non-deceptive", 1: "deceptive"}

# ---------------------------------------------------------------------------
# The four brands: Stimulus k in main.qsf (see the docstring for how this was
# established), the file stem, the Qualtrics graphic ID of each version, and the
# words on each advert (blocks, in reading order).
# ---------------------------------------------------------------------------

COLLECTIVE_POT = [
    "The Collective",
    "strawberry & vanilla",
    "British live yoghurt blended with real fruit",
]
MILO_BOTTLE = [
    "TENAGA UNTUK MELANGKAH JAUH",
    "Nestlé",
    "MILO",
    "ORIGINAL",
    "Minuman Malt Coklat UHT",
]
NESQUIK_ORIGIN = [
    "PRODUIT FABRIQUÉ EN FRANCE",
    "GEPRODUCEERD IN FRANKRIJK",
    "HERGESTELLT IN FRANKREICH",
]
NESQUIK_SOURCING = [
    "CACAO D'ORIGINE NON-EU",
    "OORSPRONG CACAO NIET-EU",
    "KAKAO AUS NICHT-EU.",
    "SUCRE D'ORIGINE EU ET NON-EU",
    "OORSPRONG SUIKER EU EN NIET-EU",
    "ZUCKER AUS DER EU UND NICHT-EU",
]
QUORN_PACK = ["Quorn", "CRISPY NUGGETS"]

BRANDS: list[dict[str, Any]] = [
    {
        "key": "collective",
        "name": "The Collective",
        "graphics": {1: "IM_9WSlwxjXSVFYpDg", 0: "IM_a5Jl6nUq5H0tRQi"},
        "words": {
            1: [
                "WE'RE ON AN EPIC JOURNEY TO DO BETTER",
                "THE UK'S FIRST CARBON NEUTRAL DAIRY YOGURT. YOUR TASTY CONTRIBUTION TO A "
                "SUSTAINABLE TOMORROW! EXPERIENCE THE REVITALIZING POWER OF REAL FRUIT, WITH A "
                "BURST OF VITAMINS IN EVERY SPOONFUL!",
                "CARBON NEUTRAL collectively better",
                *COLLECTIVE_POT,
                "Certified B Corporation",
                "100% RECYCLED PLASTIC TUB",
                "natural ingredients",
            ],
            0: [
                "THE LIP SMACKIN' YOG SQUAD",
                "HATE BORING DAIRY? THEN LOOK FOR THE ONE WITH THE COW ON IT! IT'S NOT FAIR ON "
                "OTHER YOGURTS. RIDICULOUSLY TASTY! LIFE AFTER THIS WILL JUST BE KILLING TIME "
                "BETWEEN YOGURTS!",
                *COLLECTIVE_POT,
            ],
        },
    },
    {
        "key": "milo",
        "name": "Milo",
        "graphics": {1: "IM_3QoNoXH7ruX2fNY", 0: "IM_b4zp0sfhD1V9zLw"},
        "words": {
            1: [
                "TRANSFORM YOUR BODY INSTANTLY WITH NATURE'S MOST NUTRITIOUS ENERGY",
                "BOTTLE MADE FROM 100% RECYCLED PLASTIC",
                "MAKE EVERY SIP COUNT FOR THE PLANET",
                *MILO_BOTTLE,
            ],
            0: [
                "GOOD MORNING, CHAMPIONS!",
                "START YOUR DAY WITH THE WORLD'S NUMBER 1 COCOA MALT BEVERAGE",
                "DELICIOUS CHOCO-MALTY TASTE THAT WILL LEAVE YOU WANTING MORE!",
                *MILO_BOTTLE,
            ],
        },
    },
    {
        "key": "nesquik",
        "name": "Nesquik",
        "graphics": {1: "IM_37wDo6qleL0xGnA", 0: "IM_dm1SJXg4uKqDIeW"},
        "words": {
            1: [
                "BECOME AN ENVIRONMENTAL HERO WITH OUR RECYCLABLE PAPER BAG—SAVING THE "
                "PLANET HAS NEVER BEEN EASIER!",
                "Nestlé",
                "Nesquik",
                "UNLOCK A NEW LEVEL OF HEALTH WITH THE UNMATCHED POWER OF OUR NATURAL INGREDIENTS!",
                "BiO",
                "ALL NATURAL*",
                "*INGRÉDIENTS 100% D'ORIGINE NATURELLE",
                "*INGREDIËNTEN 100% VAN NATUURLIJKE OORSPRONG",
                "*100% NATÜRLICHE ZUTATEN",
                *NESQUIK_ORIGIN,
                "NUTRI-SCORE",
                "A B C D E",
                *NESQUIK_SOURCING,
                "RAINFOREST ALLIANCE PEOPLE & NATURE",
            ],
            0: [
                "BREAKFAST IS BETTER WITH THE BUNNY! THE CHAMPION OF GREAT TASTE AT BREAKFAST, "
                "BRINGING FUN AND FLAVOR TO YOUR MORNINGS.",
                "Nestlé",
                "Nesquik",
                "IF IT'S FUN, IT'S NESQUIK—THE PERFECT START TO YOUR DAY!",
                *NESQUIK_ORIGIN,
                *NESQUIK_SOURCING,
            ],
        },
    },
    {
        "key": "quorn",
        "name": "Quorn",
        "graphics": {1: "IM_07Eu15zkoirzIXA", 0: "IM_6rlEBhNsYg3wjRA"},
        "words": {
            1: [
                "THE HEALTHIEST PROTEIN FOR UNPARALLELED PERFORMANCE!",
                "HELPING THE PLANET ONE BITE AT A TIME—SAVOR THE FLAVOR THAT SAVES THE WORLD!",
                *QUORN_PACK,
            ],
            0: [
                "ENJOY LIP-SMACKING FLAVORS AND MUNCH WITH PUNCH!",
                "IT'S MEAT-FREE MAGIC THAT'S AS TASTY AS REAL CHICKEN. UNAPOLOGETICALLY YUMMY "
                "AND SATISFYING!",
                *QUORN_PACK,
            ],
        },
    },
]

# Words OCR does not return, each read by eye from an enlarged crop of the file.
OCR_MISSES: dict[str, set[str]] = {
    "collective_d": {
        "TOMORROW!",
        "VITAMINS",
        "&",
        "Certified",
        "B",
        "Corporation",
        "100%",
        "RECYCLED",
        "PLASTIC",
        "TUB",
    },
    "collective_n": {"DAIRY?", "LIFE", "BETWEEN", "strawberry", "&", "vanilla"},
    "milo_d": {"JAUH", "Minuman"},
    "milo_n": {"MORE!", "JAUH", "UHT"},
    "nesquik_d": {
        "Nestlé",
        "*INGREDIËNTEN",
        "VAN",
        "NATUURLIJKE",
        "NATÜRLICHE",
        "ZUTATEN",
        "C",
        "D",
        "E",
        "RAINFOREST",
        "ALLIANCE",
        "PEOPLE",
        "NATURE",
    },
    "nesquik_n": {"Nestlé", "IF", "IT'S", "NESQUIK—THE", "KAKAO"},
    "quorn_d": {"PERFORMANCE!", "WORLD!"},
    "quorn_n": {"PUNCH!", "SATISFYING!"},
}


def file_key(k: int, deceptive: int) -> str:
    return f"{BRANDS[k]['key']}_{'d' if deceptive else 'n'}"


def image_id(k: int, deceptive: int) -> str:
    return f"osf_v8tbz_{BRANDS[k]['key']}_{VERSION_LEVELS[deceptive].replace('-', '_')}"


def image_file(k: int, deceptive: int) -> str:
    """Path under data/, as the catalogue records it."""
    return f"raw/{STUDY}/{file_key(k, deceptive)}.jpg"


def ad_words(k: int, deceptive: int) -> str:
    """The catalogue's text_in_image."""
    return " / ".join(BRANDS[k]["words"][deceptive])


OSF_NAMES = {
    "collective_d": ("The Collective (deceptive).jpg", "tndkz"),
    "collective_n": ("The Collective (non-deceptive).jpg", "xfycs"),
    "milo_d": ("Milo (deceptive).jpg", "w458n"),
    "milo_n": ("Milo (non-deceptive).jpg", "4ez8m"),
    "nesquik_d": ("Nesquik (deceptive).jpg", "vxpnu"),
    "nesquik_n": ("Nesquik (non-deceptive).jpg", "hdfzk"),
    "quorn_d": ("Quorn (deceptive).jpg", "b2r5s"),
    "quorn_n": ("Quorn (non-deceptive).jpg", "x9amu"),
}

DESCRIPTIONS = {
    "collective_d": "A square-ish advertisement on a sky-blue background with small cream "
    "cloud shapes. At the top, a hand-lettered black headline ends in a black ribbon banner "
    "carrying the last words in cream; below it, four lines of black hand-lettered capitals. "
    "At the foot, three white yoghurt pots stand side by side, each with the brand's cow-head "
    "logo spelling the brand name: a red strawberry and vanilla pot in front, with a purple "
    "pot behind on the left and an orange pot behind on the right whose flavour names are cut "
    "off (blackberry and blackcurrant, peach and mango). The front and right pots carry a "
    "green corner badge; along the foot of each pot's coloured band run three small icons, a "
    "B Corporation logo, a tub outline and a leaf, with their captions.",
    "collective_n": "A square-ish advertisement on a sky-blue background with small cream "
    "cloud shapes. At the top, a black headline in a brush-script typeface ends in a black "
    "ribbon banner carrying the last words in cream; below it, four lines of black "
    "hand-lettered capitals. At the foot, three white yoghurt pots stand side by side, each "
    "with the brand's cow-head logo spelling the brand name: a red strawberry and vanilla pot "
    "in front, with a purple pot behind on the left and an orange pot behind on the right "
    "whose flavour names are cut off. The pots carry no corner badge and no icons along their "
    "coloured bands.",
    "milo_d": "An advertisement set against a blurred photograph of dense green rainforest "
    "foliage. On the left, white capitals in three groups separated by white rules. On the "
    "right, a green and red plastic bottle of Milo with an orange cap, beaded with "
    "condensation, stands on a cut tree stump. Below the logo the bottle's label shows a young "
    "man in a green sports kit running towards the viewer, with lightning-bolt lines; a small "
    "nutrition panel and a round certification mark on the label are too small to read.",
    "milo_n": "An advertisement on a plain flat green background. On the left, white "
    "capitals in three groups separated by white rules. On the right, a green and red plastic "
    "bottle of Milo with an orange cap, beaded with condensation, standing on nothing. The "
    "label below the logo shows lightning-bolt and arrow doodles and a sketch of a cup, with "
    "no person; a small nutrition panel and a round certification mark on the label are too "
    "small to read.",
    "nesquik_d": "A cartoon-styled advertisement: a yellow Nesquik pouch on the left, against "
    "a painted landscape of trees with a splash of chocolate milk along the foot. A white "
    "speech bubble across the top carries blue italic capitals. On the right, a wooden "
    "signpost carries white capitals. The pouch shows the Nestlé and Nesquik logos, a green "
    "'BiO' badge, 'ALL NATURAL*', the brown Nesquik bunny in a yellow shirt beside a glass of "
    "chocolate milk and a cocoa pod, a green ingredients badge, a blue made-in-France badge "
    "with a French flag stripe, a Nutri-Score strip with B highlighted, and sourcing lines; "
    "the pouch's side panel carries an EU organic leaf and small print too small to read. "
    "Lower right, a large round brown seal with a frog: the Rainforest Alliance mark.",
    "nesquik_n": "A cartoon-styled advertisement: a yellow Nesquik pouch on the left, against "
    "a sunny yellow landscape under a blue sky with a splash of chocolate milk along the foot. "
    "A white speech bubble across the top carries blue italic capitals. On the right, a wooden "
    "signpost carries white capitals, with a small coffee pot at its foot. The pouch shows the "
    "Nestlé and Nesquik logos, the brown Nesquik bunny in a yellow shirt beside a glass of "
    "chocolate milk and a cocoa pod, a grey stone, a blue made-in-France badge with a French "
    "flag stripe and sourcing lines; there is no organic badge, no 'ALL NATURAL', no "
    "ingredients badge, no Nutri-Score and no seal. The side panel's small print is too "
    "small to read.",
    "quorn_d": "A photograph of a young person with curly hair in a magenta hooded top, eyes "
    "lowered, biting into a wholemeal bun filled with breaded nuggets, tomato slices and "
    "lettuce, at a table with a red-and-white checked cloth and an orange plate, against a "
    "turquoise wall. White capitals in two groups, separated by a white rule, sit over the "
    "upper right. An orange triangle in the lower right holds a purple and orange bag of "
    "Quorn Crispy Nuggets showing a plate of nuggets; the script line and four icons on the "
    "bag, and a faint line of text along the foot of the picture, are too small to read.",
    "quorn_n": "A photograph of a young person with curly hair in a magenta hooded top, eyes "
    "lowered, biting into a wholemeal bun filled with breaded nuggets, tomato slices and "
    "lettuce, at a table with a red-and-white checked cloth and an orange plate, against a "
    "turquoise wall. White capitals in two groups, separated by a white rule, sit over the "
    "upper right. An orange triangle in the lower right holds a purple and orange bag of "
    "Quorn Crispy Nuggets showing a plate of nuggets; the script line and four icons on the "
    "bag, and a faint line of text along the foot of the picture, are too small to read. The "
    "picture is the same as the other version except for the words.",
}


def catalogue_entries() -> dict[str, dict[str, str]]:
    """This study's entries in data/catalog/images.json."""
    from micromotives_datasets.images import sha256_of

    out: dict[str, dict[str, str]] = {}
    for k in range(len(BRANDS)):
        for deceptive in (1, 0):
            f = image_file(k, deceptive)
            name, guid = OSF_NAMES[file_key(k, deceptive)]
            out[image_id(k, deceptive)] = {
                "file": f,
                "sha256": sha256_of(REPO / "data" / f),
                "source": f"https://osf.io/{guid}/ (OSF v8tbz, Method/Advertisements for the "
                f'Advertisement Type Manipulation/"{name}"; fielded as Qualtrics graphic '
                f"{BRANDS[k]['graphics'][deceptive]}, Stimulus {k + 1} "
                f"({'deceptive' if deceptive else 'non deceptive'} version) in main.qsf)",
                "licence": "No licence set on the OSF node v8tbz; the thesis that reproduces "
                "these adverts (Cornell eCommons, doi:10.7298/9bw9-zf91) is CC BY 4.0. The "
                "adverts are the authors' mock-ups built on real brands' packaging and "
                "photographs, whose own terms are not stated.",
                "text_in_image": ad_words(k, deceptive),
                "description": DESCRIPTIONS[file_key(k, deceptive)],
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
    for k in range(len(BRANDS)):
        for deceptive in (1, 0):
            key = file_key(k, deceptive)
            seen = {fold(w) for line in read[f"{key}.jpg"] for w in line.split()}
            words = {w.upper() for w in ad_words(k, deceptive).split() if w != "/"}
            for w in sorted(words):
                missed = fold(w) not in seen
                listed = w in {m.upper() for m in OCR_MISSES[key]}
                if missed != listed:
                    problems.append(f"{key}: {w!r} OCR missed={missed}, listed={listed}")
            for m in OCR_MISSES[key]:
                if m.upper() not in words:
                    problems.append(f"{key}: OCR_MISSES lists {m!r}, not a quoted word")
    return problems


def run_ocr() -> list[str]:
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocrbin"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        files = [str(RAW / f"{key}.jpg") for key in OSF_NAMES]
        res = subprocess.run([str(exe), *files], check=True, capture_output=True)
    read = json.loads(res.stdout)
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")
    return ocr_problems(read)


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------


@cache
def questions() -> dict[str, dict[str, Any]]:
    q = json.loads(QSF.read_text())
    return {
        e["PrimaryAttribute"]: e["Payload"] for e in q["SurveyElements"] if e["Element"] == "SQ"
    }


def html_text(raw: str) -> str:
    """The page as lines: headings and paragraphs one per line, tags and entities removed."""
    raw = re.sub(r"</h[1-6]>|<br\s*/?>|</p>|</div>", "\n", raw)
    raw = html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\xa0", " ")
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in raw.split("\n")]
    return "\n".join(ln for ln in lines if ln)


POINTER = {1: "QID60", 0: "QID62"}
TEXT = {1: "QID61", 0: "QID63"}
TRANSITION = "QID64"
POINTER_KEPT = "Please read the text carefully."
LEAD = "One of the four advertisements:"
PAGES = (
    "Five questions were asked beside the advertisement; the "
    "questions after them were asked on pages without it."
)


def group_text(training: int) -> str:
    return html_text(questions()[TEXT[training]]["QuestionText"])


def arm_text(training: int, k: int, deceptive: int) -> str:
    pointer = html_text(questions()[POINTER[training]]["QuestionText"])
    if not pointer.endswith(POINTER_KEPT):
        raise SystemExit(f"pointer page changed: {pointer!r}")
    transition = html_text(questions()[TRANSITION]["QuestionText"])
    return (
        f"{POINTER_KEPT}\n\n{group_text(training)}\n\n{transition}\n\n"
        f'{LEAD} "{ad_words(k, deceptive)}" <image>\n\n{PAGES}'
    )


# One QID per item set, Stimulus 1 deceptive; every other block's copy is asserted identical.
ITEM_SETS: list[tuple[str, str]] = [
    ("PG", "QID68"),
    ("PH", "QID69"),
    ("AA", "QID2"),
    ("AB", "QID6"),
    ("PI", "QID124"),
]
BLOCK_QIDS = {
    (1, 1): ["QID68", "QID69", "QID2", "QID6", "QID124"],
    (1, 0): ["QID96", "QID97", "QID21", "QID22", "QID129"],
    (2, 1): ["QID98", "QID99", "QID27", "QID28", "QID126"],
    (2, 0): ["QID100", "QID101", "QID33", "QID34", "QID130"],
    (3, 1): ["QID104", "QID105", "QID39", "QID40", "QID131"],
    (3, 0): ["QID102", "QID103", "QID45", "QID46", "QID127"],
    (4, 1): ["QID108", "QID109", "QID51", "QID52", "QID132"],
    (4, 0): ["QID106", "QID107", "QID57", "QID58", "QID128"],
}


def _item_signature(qid: str) -> tuple[Any, ...]:
    p = questions()[qid]
    return (
        html_text(p["QuestionText"]),
        p["QuestionType"],
        p["Selector"],
        tuple((c, v["Display"]) for c, v in sorted(p.get("Choices", {}).items())),
        tuple((c, v["Display"]) for c, v in sorted((p.get("Answers") or {}).items())),
        json.dumps(p.get("Labels"), sort_keys=True),
        p.get("Configuration", {}).get("CSSliderMin"),
        p.get("Configuration", {}).get("CSSliderMax"),
    )


def outcomes_spec() -> list[dict[str, Any]]:
    """(coded column, question, scale) per item, in screen order, from main.qsf."""
    for key, qids in BLOCK_QIDS.items():
        for qid, (_, ref) in zip(qids, ITEM_SETS, strict=True):
            if _item_signature(qid) != _item_signature(ref):
                raise SystemExit(f"{key} {qid}: differs from {ref}")
    out = []
    for set_name, qid in ITEM_SETS:
        p = questions()[qid]
        stem = html_text(p["QuestionText"])
        choices = [p["Choices"][c]["Display"] for c in sorted(p["Choices"], key=int)]
        for i, statement in enumerate(choices, start=1):
            col = f"{set_name}{i}"
            if p["QuestionType"] == "Slider":
                lab = [p["Labels"][c]["Display"] for c in ("1", "2", "3")]
                cfg = p["Configuration"]
                scale = {
                    "min": int(cfg["CSSliderMin"]),
                    "max": int(cfg["CSSliderMax"]),
                    "min_label": lab[0],
                    "max_label": lab[2],
                    "mid_label": lab[1],
                }
                question = f'{stem} "{statement}"'
            elif p["Selector"] == "Bipolar":
                left, right = statement.split(":")
                answers = [p["Answers"][c]["Display"] for c in sorted(p["Answers"], key=int)]
                assert answers == [str(n) for n in range(1, 8)], answers
                scale = {"min": 1, "max": 7, "min_label": left, "max_label": right}
                question = f'{stem} "{left}" - "{right}"'
            else:
                answers = [p["Answers"][c]["Display"] for c in sorted(p["Answers"], key=int)]
                scale = {
                    "min": 1,
                    "max": len(answers),
                    "min_label": answers[0],
                    "max_label": answers[-1],
                    "mid_label": answers[len(answers) // 2],
                }
                question = f'{stem} "{statement}"'
            out.append({"col": col, "question": question, "scale": scale, "qid": qid, "item": i})
    return out


def likert_codes() -> dict[str, int]:
    p = questions()["QID124"]
    return {p["Answers"][c]["Display"]: int(c) for c in p["Answers"]}


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


def _norm(col: str) -> str:
    """ds.csv's headers carry non-breaking spaces and one stray space ('PG S1 (nd) _1')."""
    col = re.sub(r"\s+", " ", col.replace("\xa0", " ")).strip()
    return col.replace(") _", ")_")


def raw_column(set_name: str, k: int, deceptive: int, item: int) -> str:
    return f"{set_name} S{k} ({'d' if deceptive else 'nd'})_{item}"


PERSONA_RAW = {
    "age": "D Age",
    "gender": "D Gender",
    "ethnicity": "D Ethnicity",
    "education": "D Education",
    "income": "D Income",
    "party_id": "D Party",
    "political_preference": "D PP",
    "social_views": "D SI",
    "economic_views": "D EI",
    "vote_2020_us_presidential_election": "D POTUS2020",
    "vote_2024_us_presidential_election": "D POTUS2024",
    "belief_in_god_or_gods_0_to_7": "D God",
    "identifies_as_transgender": "D Trans",
}
# Coded-file column names: the export's header without "D " and spaces.
PERSONA_COL = {f: v.removeprefix("D ").replace(" ", "_") for f, v in PERSONA_RAW.items()}
SCREENER = "AT Animals"
US_ASIAN = "Other or Asian"


def _label(v: Any) -> Any:
    """Typography only: collapse whitespace. Words untouched."""
    if not isinstance(v, str):
        return v
    v = re.sub(r"\s+", " ", v).strip()
    return v or None


@cache
def wide() -> pd.DataFrame:
    d = pd.read_csv(RAW_CSV, skiprows=[1, 2], dtype=str, keep_default_na=False)
    d.columns = [_norm(c) for c in d.columns]
    d.insert(0, ID_VAR, range(1, len(d) + 1))
    return d


def passed_screener(answer: str) -> bool:
    """The survey flow ends the survey unless the answer contains "cat" or "car"."""
    a = answer.lower()
    return "cat" in a or "car" in a


def prep() -> pd.DataFrame:
    """The coded long spreadsheet: one row per person per brand, answers coded."""
    d = wide()
    if len(d) != 524:
        raise SystemExit(f"{len(d)} responses, expected 524")
    spec = outcomes_spec()
    likert = likert_codes()
    rows = []
    for _, r in d.iterrows():
        answered = any(
            r[raw_column(s, k, v, i)] != ""
            for s, _ in ITEM_SETS
            for k in range(1, 5)
            for v in (0, 1)
            for i in range(1, 6 if s != "PI" else 3)
        )
        if not passed_screener(r[SCREENER]):
            # The demographics come after the screener: someone it stopped has none.
            if answered or r["D Age"] != "":
                raise SystemExit(f"pid {r[ID_VAR]}: failed the screener but has answers")
            continue
        cb = int(r["counterbalance"])
        for k in range(1, 5):
            shown = int(cb == 1) if k <= 2 else int(cb == 0)
            out: dict[str, Any] = {
                ID_VAR: r[ID_VAR],
                TRAINING_VAR: int(r["condition"]),
                BRAND_VAR: k,
                DECEPTIVE_VAR: shown,
            }
            for o in spec:
                set_name = o["col"].rstrip("0123456789")
                if r[raw_column(set_name, k, 1 - shown, o["item"])] != "":
                    raise SystemExit(f"pid {r[ID_VAR]} S{k}: answer in the unshown version")
                value = r[raw_column(set_name, k, shown, o["item"])]
                if value == "":
                    out[o["col"]] = None
                    continue
                code = likert[value] if set_name == "PI" else int(value)
                lo, hi = o["scale"]["min"], o["scale"]["max"]
                if not lo <= code <= hi:
                    raise SystemExit(f"{o['col']}: {value!r} out of range")
                out[o["col"]] = code
            for field, var in PERSONA_RAW.items():
                value = _label(r[var])
                if field == "age" and value is not None:
                    value = int(value)
                out[PERSONA_COL[field]] = value
            rows.append(out)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def condition_num(training: int, k: int, deceptive: int) -> int:
    """k is 0-based."""
    return training * 8 + k * 2 + deceptive


def recipe() -> dict[str, Any]:
    ds = read_any(DATA)
    labels = ds.value_labels
    for var, expect in (
        (TRAINING_VAR, {0, 1}),
        (BRAND_VAR, {1, 2, 3, 4}),
        (DECEPTIVE_VAR, {0, 1}),
    ):
        if set(ds.df[var].unique()) != expect:
            raise SystemExit(f"{var} codes changed: {sorted(ds.df[var].unique())}")

    outcomes = []
    for t, o in enumerate(outcomes_spec()):
        if o["col"] in labels:
            raise SystemExit(f"{o['col']}: not coded by --prep")
        lo, hi = o["scale"]["min"], o["scale"]["max"]
        outcomes.append(
            {
                "var": o["col"],
                "task_num": t,
                "question": o["question"],
                "scale": o["scale"],
                "response_recode": {i: i for i in range(lo, hi + 1)},
            }
        )

    arms = [
        {
            "raw_values": {TRAINING_VAR: training, BRAND_VAR: k + 1, DECEPTIVE_VAR: deceptive},
            "condition_num": condition_num(training, k, deceptive),
            "factors": {
                "text": TRAINING_LEVELS[training],
                "brand": BRANDS[k]["name"],
                "advert_version": VERSION_LEVELS[deceptive],
            },
            "text": arm_text(training, k, deceptive),
            "images": [image_id(k, deceptive)],
        }
        for training in (0, 1)
        for k in range(len(BRANDS))
        for deceptive in (0, 1)
    ]

    def code_of(field: str, label: str) -> int:
        col = PERSONA_COL[field]
        return next(int(c) for c, v in labels[col].items() if v == label)

    missing = {
        PERSONA_COL["gender"]: [code_of("gender", "Prefer not to answer")],
        PERSONA_COL["identifies_as_transgender"]: [
            code_of("identifies_as_transgender", "Prefer not to answer")
        ],
        PERSONA_COL["vote_2020_us_presidential_election"]: [
            code_of("vote_2020_us_presidential_election", "Prefer not to say")
        ],
        PERSONA_COL["vote_2024_us_presidential_election"]: [
            code_of("vote_2024_us_presidential_election", "Prefer not to say")
        ],
    }
    rewrite = {
        PERSONA_COL["vote_2020_us_presidential_election"]: {
            code_of(
                "vote_2020_us_presidential_election", "Other candidate (please specify)"
            ): "Other candidate"
        },
        PERSONA_COL["vote_2024_us_presidential_election"]: {
            code_of(
                "vote_2024_us_presidential_election", "Other candidate (please specify)"
            ): "Other candidate"
        },
        PERSONA_COL["party_id"]: {code_of("party_id", "Other (please specify)"): "Other"},
        # The flat crosswalk maps these two strings to the UK layer's "Asian or Asian
        # British"; for this US sample they take the US layer's value (crosswalk _about).
        PERSONA_COL["ethnicity"]: {
            code_of("ethnicity", "Chinese"): US_ASIAN,
            code_of("ethnicity", "Indian"): US_ASIAN,
        },
        PERSONA_COL["belief_in_god_or_gods_0_to_7"]: {
            code_of("belief_in_god_or_gods_0_to_7", "Not at all 0"): "0 (Not at all)",
            code_of("belief_in_god_or_gods_0_to_7", "Very much 7"): "7 (Very much)",
        },
    }

    return {
        "study_id": STUDY,
        "source": "osf",
        "title": "Greenwashing training: a text on spotting deceptive green claims or one on the "
        "history of American advertising, then four food and drink adverts, each in a deceptive "
        "or plain version; how each advert was judged (US adults, Prolific, 2024)",
        "data_file": DATA_FILE,
        "licence": "None set on the OSF node v8tbz (read 22 Dec 2026). The thesis (Cornell "
        "eCommons, doi:10.7298/9bw9-zf91), which reports this study, is CC BY 4.0.",
        "comparable_to_socsci210": False,
        "participant_id_var": ID_VAR,
        "notes": (__doc__ or "").strip(),
        "condition": {
            "source_vars": [TRAINING_VAR, BRAND_VAR, DECEPTIVE_VAR],
            "factors": ["text", "brand", "advert_version"],
            "arms": arms,
        },
        "outcomes": outcomes,
        "response_recode": {},
        "missing_codes": [],
        "persona_map": PERSONA_COL,
        "persona_missing": missing,
        "persona_label_rewrite": rewrite,
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--ocr", action="store_true", help="re-read the adverts (macOS)")
    ap.add_argument("--prep", action="store_true", help="write the coded .xlsx from ds.csv")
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
