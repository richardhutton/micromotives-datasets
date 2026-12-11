#!/usr/bin/env python3
"""Write the osf_kmfpg image recipe: evidence that two healthy-eating policies work, shown
as a text panel, an infographic, either with a Mars bar re-expression, or not at all, then
perceived effectiveness, support and subjective comprehension (`evidence`).

    uv run python scripts/gen_osf_kmfpg.py --catalogue   # extract the five pictures, (re)write images.json entries
    uv run python scripts/gen_osf_kmfpg.py               # write the derived data file and the recipe
    uv run python scripts/gen_osf_kmfpg.py --check       # exit 1 if any of them differs

Reynolds JP, Hobson A, Ventsel M, Pilling MA, Marteau TM, Hollands GJ, "Effect of visualising
and re-expressing evidence of policy effectiveness on perceived effectiveness: a
population-based survey experiment", Behavioural Public Policy 9 (2025) 709-727,
doi:10.1017/bpp.2022.32 (published online 2022; open access). Preregistered as OSF kmfpg and
ISRCTN15915360. Data, protocol and code: https://osf.io/kmfpg, fetched through the OSF API on
11 Dec 2026 into data/raw/osf_kmfpg/ (gitignored): protocol.docx ("201119 Protocol for
visualising and analogising study.docx"), sap.docx, old_protocol.docx, power.R, data.csv
("Visualising and analogising study - raw data CSV - OSF.csv", cp1252) and analysis.R. The
paper and its Supplementary Material (S2398063X2200032Xsup001.docx, Cambridge Core) are in
data/raw/osf_kmfpg/paper/. No licence on the OSF project. Permission: Gareth Hollands, 2 Nov
2026, for the group's deposits, credit required; rich confirmed on 9 Nov 2026 that it covers
this study (data/catalog/image_contacts.json, entry for IMG106).

SAMPLE (paper, Participants): 4,500 adults in England, OnePoll online panel, quotas on age,
gender, region and education, October to November 2020; all passed the attention check, none
excluded. All 4,500 are built; the deposit holds completes only (protocol, "Participant drop
out").

THE DESIGN. One between-subjects factor, `Intervention` ("Invervention 1" .. "Invervention 5",
the deposit's spelling), five groups (paper, Design; authors' analysis.R recode): 1 Control
(894), 2 Assert and Quantify (892), 3 Assert, Quantify and Visualise (894), 4 Assert, Quantify
and Re-express (927), 5 Assert, Quantify, Visualise and Re-express (893). Ns asserted; they are
the paper's Table 1 and Table S1. Built as three factors: `evidence` (none / stated),
`format` (text panel / infographic), `re_expression` (none / Mars bars). The control group
saw the text panel without the result sentence.

WHAT WAS FIELDED (THE RISKIEST JUDGEMENT, the tracker's open question). Every group saw ONE
PICTURE, the text groups included: the five stimuli are images of a turquoise-bordered text
panel (groups 1, 2, 4) or an infographic (3, 5). The protocol (OSF, 19 Nov 2020, before
fielding) embeds them as Appendices A-E (word/media/image3..image7.png); `old_protocol.docx`
embeds the same seven files byte for byte. The published paper says "There were no
deviations from the protocol", prints group 5's infographic as its Figure 2, and reprints all
five as "Supplement B - Interventions" of its Supplementary Material, under each group's name.
Compared here, file by file:
  - group 3: the supplement's picture is BYTE-IDENTICAL to protocol Appendix C (sha256
    4134b798..., asserted in code);
  - groups 1, 2, 4, 5: the supplement's pictures are re-rasterised at a smaller size (about
    1,200 px wide against 1,378) with the same words, layout and colours, read side by side
    at full size. Scaled to a common 688 x 452 grid (sips) and compared as greyscale, each
    protocol picture's mean absolute difference from its own supplement counterpart is 0.42
    / 0.47 / 0.61 / 0.72 (of 255), against 1.2 to 49.8 for every other pairing, so the
    pairing is unambiguous; the text groups' nearest wrong match (Assert and Quantify against
    Re-express, 1.24-1.32) differs by the Mars bar sentence, visible on reading;
  - group 5: the paper's Figure 2 (page 5 of the PDF, 688 x 452) is the same infographic,
    read side by side.
The deposit holds no screenshot of the live survey, so "fielded" rests on the authors'
published statement that Supplement B shows the interventions and that the protocol was
followed; nothing in the deposit contradicts it. The catalogued files are the protocol's (the
OSF deposit the paper names as its materials, at full resolution), extracted byte for byte
from protocol.docx by this script; the supplement's sha256 for each is recorded in the image
source.

WORDING AUTHORITY FOR THE QUESTIONS: the data export's column headers, NOT the questionnaire
in the protocol (Appendix F) or the paper (Supplement C, a copy of Appendix F). They differ,
and the export is what the platform fielded: its stems differ in words ("Making the following
change(s) in cafes and restaurants will reduce ..." against "Making this change in cafes and
restaurants will reduce ..."; "The information about these two changes was clear" against "I
found the information about the two changes to be clear"), its scale labels differ ("Somewhat
agree" against "Agree a little"), and its recall item reads "Select up to two" and has a "None
of these / I don't know" option the protocol lacks, which only a fielded instrument would
record. The paper's own quoted wordings (Measures) match neither exactly. The export headers
are used word-for-word after typography only (non-breaking spaces, runs of whitespace, a
missing space after a full stop before a capital: "proposed.Please"); every question below is
asserted equal to its header so read.

CONDITION: OUR lead "The information shown:", the picture's printed words in quotation marks
(TEXT_IN_IMAGE, transcribed from the files at full size, " / " between blocks, ours), then
`<image>`. No shared context: the deposit holds no instruction that preceded the picture, so
none is written. The Mars logo on each of the small wrappers in group 5's pile is left to the
description (a brand mark, not text read); the description says what the picture shows.

OUTCOMES (11 per person, task_num 0-10, the export's column order; items within a block were
shown in random order, which was not recorded):
  - 0-5 perceived effectiveness, 1 "Strongly disagree" .. 7 "Strongly agree" (midpoint
    "Neither agree nor disagree"; 2 Disagree, 3 Somewhat disagree, 5 Somewhat agree, 6 Agree,
    the authors' coding): the block's intro "The following six questions are about your views
    on the effectiveness of the two different changes that have been proposed. Please
    indicate whether you agree or disagree with each statement." (the export's empty header
    column), then the stem and item. Two stems x three items (replace, reduce, both).
  - 6-8 acceptability, 1 "Strongly oppose" .. 7 "Strongly support" (midpoint "Neither support
    nor oppose"): "The next three questions are about your views on implementing the changes
    in cafes and restaurants. Please indicate whether you support or oppose each change." then
    the item.
  - 9-10 subjective comprehension, 1 "Strongly disagree" .. 7 "Strongly agree": "The next two
    questions are about the information that we gave you about 'Making cafes and restaurants
    healthier'. Please indicate whether you agree or disagree with each statement." then the
    item. The control group answered too (they were given information about the two changes).
  Each block intro's FIRST sentence ("The following six questions are about ...", "The next
  three questions are about ...", "The next two questions are about ...") counts or points at
  the block, and is dropped whole (coordinator ruling, 11 Dec 2026, after the checker's flag;
  precedents manylabs1_anchoring_everest and gh396; CONVENTIONS, survey mechanics). The
  second, instruction sentence is kept word-for-word, then the stem and item; no word inside
  a sentence is edited. What each question rates is still named by its own words: the
  effectiveness stems name the change and the setting; the support items name the change
  ("Replacing some higher calorie foods with lower calorie foods", "Making both of these
  changes") under "support or oppose each change", though "in cafes and restaurants" and
  "implementing" went with the dropped sentence (the condition names cafes and restaurants);
  the comprehension items name "The information about these/the two changes", which is the
  condition the row carries, though the title 'Making cafes and restaurants healthier' went
  with the dropped sentence (it is the picture's printed title, quoted in the condition).
  check_headers still asserts the full intros against the export.
  NOT BUILT: the recall items (CONVENTIONS, "Attention and recall checks are not outcomes":
  which changes were described, and what their effect was; 9,000 rows), the attention check
  (every answer 4), height and weight (BMI), the numeracy item and "Do you know what a Mars
  Bar is?" (asked after the outcomes and not measures of response to the stimulus; the Mars
  bar question is the re-expression's manipulation context), and the open comment (not in
  the deposit).

PERSONA, all provided by the panel or asked before treatment (protocol, Other measures):
  age (`How old are you?`; "80 or older", 49 people, is a top code: age is left absent for
  them and the extra `age_band` reads "80 or older", so no exact age is invented and the
  answer is not lost); gender (`Are you..?`, Female / Male); region (`Where in the UK do you
  live?`, nine English regions as OnePoll names them; "East Anglia", 489 people, is mapped to
  East of England by crosswalk scheme uk_osf_kmfpg: East Anglia lies wholly inside the East of
  England region, so the mapping only coarsens, and its share here, 10.9%, is the East of
  England's share of England's adults, which the panel's regional quota targeted); education
  (four NQF-level bands, scheme uk_osf_kmfpg in persona_crosswalk_education.json); ethnicity
  (18 ONS-style answers to the five ONS groups, scheme uk_osf_kmfpg; trailing spaces
  stripped). NOT mapped: BMI, numeracy and Mars bar knowledge (post-treatment; see above).

INDEPENDENT REFERENCE (tests/test_gen_osf_kmfpg.py, from the BUILT rows): the paper's Table 1
(means and SDs by group of the composite outcomes, two decimals), Table 2 (OLS: evidence vs
control; visualise and re-express in the 2x2), Table 3's comprehension model, Table S1 (group
Ns, gender and region by group, mean age), and Table S6 (support among the control group).

Jev (scripts/recipe_prep.py) was not run: it is a paid call (rich's cost rule), and every
question it asks is answered by the deposit and the authors' code: the assignment column is
`Intervention`, decoded by analysis.R's own recode; the persona columns are the five
demographic questions; no persona label is a non-answer except the age top code.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_kmfpg"
EXPERIMENT = "evidence"
RAW = REPO / "data" / "raw" / STUDY_ID
RAW_CSV = RAW / "data.csv"
PROTOCOL = RAW / "protocol.docx"
OLD_PROTOCOL = RAW / "old_protocol.docx"
SUPPLEMENT = RAW / "paper" / "supp001.docx"
IMAGE_DIR = RAW / "images"
RECIPE_DIR = REPO / "recipes" / "images"
CATALOG = REPO / "data" / "catalog" / "images.json"

N = 4_500
ARM_N = {
    "control": 894,
    "assert_quantify": 892,
    "visualise": 894,
    "re_express": 927,
    "visualise_re_express": 893,
}

# arm -> (export label, condition_num, factors, protocol media file, supplement media file)
ARMS: dict[str, tuple[str, int, dict[str, str], str, str]] = {
    "control": (
        "Invervention 1",
        0,
        {"evidence": "none", "format": "text panel", "re_expression": "none"},
        "image3.png",
        "image1.png",
    ),
    "assert_quantify": (
        "Invervention 2",
        1,
        {"evidence": "stated", "format": "text panel", "re_expression": "none"},
        "image4.png",
        "image2.png",
    ),
    "visualise": (
        "Invervention 3",
        2,
        {"evidence": "stated", "format": "infographic", "re_expression": "none"},
        "image5.png",
        "image3.png",
    ),
    "re_express": (
        "Invervention 4",
        3,
        {"evidence": "stated", "format": "text panel", "re_expression": "Mars bars"},
        "image6.png",
        "image4.png",
    ),
    "visualise_re_express": (
        "Invervention 5",
        4,
        {"evidence": "stated", "format": "infographic", "re_expression": "Mars bars"},
        "image7.png",
        "image5.png",
    ),
}
# The protocol's appendix heading before each picture, and the supplement's.
PROTOCOL_HEADING = {
    "control": "Appendix A. Intervention provided to the Control group",
    "assert_quantify": "Appendix B. Intervention provided to the Assert and Quantify group.",
    "visualise": "Appendix C. Intervention provided to the Assert, Quantify, and Visualise group.",
    "re_express": "Appendix D. Intervention provided to the Assert, Quantify, and Analogise group.",
    "visualise_re_express": (
        "Appendix E. Intervention provided to the Assert, Quantify, Visualise, and Analogise group."
    ),
}
SUPPLEMENT_HEADING = {
    "control": "Control group",
    "assert_quantify": "Assert and Quantify group",
    "visualise": "Assert, Quantify, and Visualise group",
    "re_express": "Assert, Quantify, and Re-express",
    "visualise_re_express": "Assert, Quantify, Visualise, and Re-express",
}
SUPPLEMENT_SAME_FILE = "visualise"  # byte-identical in both documents

LICENCE = (
    "None stated on OSF (kmfpg). Author permission: Gareth Hollands, 2 Nov 2026, for the "
    "group's deposits, credit required; covers this study (rich, 9 Nov 2026; "
    "data/catalog/image_contacts.json)."
)

LEAD = "The information shown:"  # ours

# --- the pictures' words, transcribed from the files at full size; " / " between blocks ---
_PANEL = [
    "Making Cafes and Restaurants Healthier",
    "The problem:",
    "63% of adults in England are overweight or obese.",
    "Eating too many calories in cafes and restaurants contributes to this.",
    "A study tested two changes to cut calories in these settings:",
    "Change 1: Replace some higher calorie foods with lower calorie foods.",
    "Change 2: Reduce portion sizes of some higher calorie foods.",
]
_RESULT = "As a result of the two changes, people ate 11.5% fewer calories."
_MARS = "That's like every person eating 76 fewer Mars Bars per year."
_INFO = [
    "Making cafes and restaurants healthier",
    "1 The Problem",
    "63% of adults in England are overweight or obese",
    "Eating too many calories in cafes and restaurants contributes to this",
    "2 A study tested two changes to cut calories in these settings",
    "A Replace some higher calorie foods with lower calorie foods",
    "Before",
    "After",
    "B Reduce portion sizes of some higher calorie foods",
    "Before",
    "After",
    "3 As a result of the two changes...",
    "people ate 11.5% fewer calories",
]
_INFO_MARS = "That's like every person eating 76 fewer Mars Bars per year"

TEXT_IN_IMAGE: dict[str, str] = {
    "control": " / ".join(_PANEL),
    "assert_quantify": " / ".join([*_PANEL, _RESULT]),
    "visualise": " / ".join(_INFO),
    "re_express": " / ".join([*_PANEL, _RESULT, _MARS]),
    "visualise_re_express": " / ".join([*_INFO, _INFO_MARS]),
}

_PANEL_DESC = (
    "A plain text panel: dark navy text on white inside a thin turquoise rectangular border, "
    "with white space around it. The title in bold, centred; below it, left-aligned lines in a "
    "regular sans-serif face: 'The problem:' and two sentences, a blank line, then the sentence "
    "introducing the study and the two changes, each on its own line. No pictures."
)
_INFO_DESC = (
    "An infographic in turquoise, red, dark navy and white. The title in large white bold "
    "letters on a turquoise banner across the top; below it three columns, each headed by a "
    "large turquoise numeral in a circle. Column 1, 'The Problem': a ring chart, about two "
    "thirds red and one third turquoise, with '63%' in large red figures in the middle and "
    "'overweight or obese' in red bold; below it the sentence about eating out, with 'too many "
    "calories in cafes and restaurants' in red bold. Column 2, on a pale grey panel: the "
    "heading with 'two changes' in bold, then two turquoise bars lettered A and B in white "
    "circles, 'Replace' and 'Reduce' in white bold. Under A, 'Before': four round meal icons, "
    "three of a burger, chips and a cola bottle in red rings and one of a wrap, salad and a "
    "glass of water in a turquoise ring; a turquoise arrow to 'After': two burger meals and two "
    "of the healthier meal. Under B, 'Before': one large burger meal icon; an arrow to 'After': "
    "the same icon much smaller. Column 3, its heading with 'result' in bold: a long turquoise "
    "arrow pointing down beside 'people ate', with '11.5%' and 'fewer calories' in large "
    "turquoise bold."
)
DESCRIPTIONS: dict[str, str] = {
    "control": _PANEL_DESC,
    "assert_quantify": _PANEL_DESC
    + " A further line after a blank line gives the result of the two changes.",
    "visualise": _INFO_DESC
    + " The words sit lower in the column, level with the arrow; the rest of the column is "
    "white.",
    "re_express": _PANEL_DESC
    + " Two further lines after a blank line give the result of the two changes and the Mars "
    "bar comparison.",
    "visualise_re_express": _INFO_DESC
    + " The words sit level with the top half of the arrow. Below the arrow, 'That's like every "
    "person eating' with '76' in large bold figures and 'fewer Mars Bars' in bold, and under it "
    "a pyramid of small Mars bars in black wrappers, each with the red Mars logo, filling the "
    "bottom of the column.",
}

# --- the questions: the export's headers after typography -----------------------------------

EFF_INTRO = (
    "The following six questions are about your views on the effectiveness of the two "
    "different changes that have been proposed. Please indicate whether you agree or disagree "
    "with each statement."
)
EFF_STEMS = [
    "Making the following change(s) in cafes and restaurants will reduce the number of calories "
    "that people eat:",
    "England’s problem with eating too many calories can be helped by:",
]
ITEMS = [
    "Replacing some higher calorie foods with lower calorie foods",
    "Reducing the portion size of some higher calorie foods",
    "Making both of these changes",
]
ACC_INTRO = (
    "The next three questions are about your views on implementing the changes in cafes and "
    "restaurants. Please indicate whether you support or oppose each change."
)
COMP_INTRO = (
    "The next two questions are about the information that we gave you about 'Making cafes "
    "and restaurants healthier'. Please indicate whether you agree or disagree with each "
    "statement."
)
COMP_ITEMS = [
    "The information about these two changes was clear",
    "The information about the two changes was easy to understand",
]
AGREE = [
    "Strongly disagree",
    "Disagree",
    "Somewhat disagree",
    "Neither agree nor disagree",
    "Somewhat agree",
    "Agree",
    "Strongly agree",
]
SUPPORT = [
    "Strongly oppose",
    "Oppose",
    "Somewhat oppose",
    "Neither support nor oppose",
    "Somewhat support",
    "Support",
    "Strongly support",
]

# (derived column, export column index, block intro, stem or None, item, scale labels)
OUTCOMES: list[tuple[str, int, str, str | None, str, list[str]]] = [
    ("pe_replace_reduce_calories", 8, EFF_INTRO, EFF_STEMS[0], ITEMS[0], AGREE),
    ("pe_portion_reduce_calories", 9, EFF_INTRO, EFF_STEMS[0], ITEMS[1], AGREE),
    ("pe_both_reduce_calories", 10, EFF_INTRO, EFF_STEMS[0], ITEMS[2], AGREE),
    ("pe_replace_england_helped", 11, EFF_INTRO, EFF_STEMS[1], ITEMS[0], AGREE),
    ("pe_portion_england_helped", 12, EFF_INTRO, EFF_STEMS[1], ITEMS[1], AGREE),
    ("pe_both_england_helped", 13, EFF_INTRO, EFF_STEMS[1], ITEMS[2], AGREE),
    ("support_replace", 14, ACC_INTRO, None, ITEMS[0], SUPPORT),
    ("support_portion", 15, ACC_INTRO, None, ITEMS[1], SUPPORT),
    ("support_both", 16, ACC_INTRO, None, ITEMS[2], SUPPORT),
    ("comprehension_clear", 17, COMP_INTRO, None, COMP_ITEMS[0], AGREE),
    ("comprehension_easy", 18, COMP_INTRO, None, COMP_ITEMS[1], AGREE),
]
EFF_INTRO_COLUMN = 7
NOT_BUILT = {
    19: "attention check (every answer 4)",
    **dict.fromkeys(range(20, 28), "recall check: which changes were described (CONVENTIONS)"),
    28: "recall check: the effect of the two changes (CONVENTIONS)",
    29: "height (BMI), asked after the outcomes",
    30: "weight (BMI), asked after the outcomes",
    31: "numeracy, asked after the outcomes; not a response to the stimulus",
    32: "Mars bar knowledge, asked after the outcomes; the re-expression's context",
}

# --- persona -------------------------------------------------------------------------------

ID_COL = 0
GENDER_COL, AGE_COL, REGION_COL, EDUCATION_COL, ETHNICITY_COL, ARM_COL = 1, 2, 3, 4, 5, 6
AGE_TOP = "80 or older"
N_AGE_TOP = 49
PERSONA_MAP = {
    "age": "age",
    "age_band": "age_band",
    "gender": "gender",
    "region": "region",
    "education": "education",
    "ethnicity": "ethnicity",
}


def typography(s: str) -> str:
    s = s.replace("\xa0", " ")
    s = re.sub(r"\.(?=[A-Z])", ". ", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------


@cache
def raw() -> pd.DataFrame:
    df = pd.read_csv(RAW_CSV, encoding="cp1252", dtype=str, keep_default_na=False)
    assert df.shape == (N, 33), df.shape
    assert df.iloc[:, ID_COL].is_unique
    return df


def check_headers() -> None:
    """Every question this build renders is the export's own header, after typography."""
    cols = list(raw().columns)
    assert typography(cols[EFF_INTRO_COLUMN]) == EFF_INTRO
    assert (raw().iloc[:, EFF_INTRO_COLUMN] == "").all()  # an intro, no answers
    for _, i, intro, stem, item, _ in OUTCOMES:
        head, tail = cols[i].split("  - ")
        assert typography(tail) == item, (i, tail)
        want = stem if stem is not None else intro
        assert typography(head) == want, (i, head)
    assert set(NOT_BUILT) | {i for _, i, *_ in OUTCOMES} | {EFF_INTRO_COLUMN} == set(range(7, 33))


def check_stimuli_against_paper() -> None:
    """The protocol's five appendix pictures, in order under their group headings, are the
    supplement's five under the same groups' names; group 3's is the same file."""
    prot = _pictures_by_heading(PROTOCOL)
    supp = _pictures_by_heading(SUPPLEMENT)
    for arm, (*_, prot_media, supp_media) in ARMS.items():
        assert prot[PROTOCOL_HEADING[arm]] == prot_media, (arm, prot.get(PROTOCOL_HEADING[arm]))
        assert supp[SUPPLEMENT_HEADING[arm]] == supp_media, (arm, supp.get(SUPPLEMENT_HEADING[arm]))
    order = list(prot)
    assert [order.index(PROTOCOL_HEADING[a]) for a in ARMS] == sorted(
        order.index(PROTOCOL_HEADING[a]) for a in ARMS
    )
    same = ARMS[SUPPLEMENT_SAME_FILE]
    assert _member_bytes(PROTOCOL, same[3]) == _member_bytes(SUPPLEMENT, same[4])
    # The pre-fielding "old" protocol embeds the same seven files byte for byte.
    with zipfile.ZipFile(PROTOCOL) as a, zipfile.ZipFile(OLD_PROTOCOL) as b:
        media = sorted(n for n in a.namelist() if n.startswith("word/media/"))
        assert media == sorted(n for n in b.namelist() if n.startswith("word/media/"))
        assert all(a.read(n) == b.read(n) for n in media)


_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def _pictures_by_heading(docx: Path) -> dict[str, str]:
    """For each paragraph followed by a picture: its text (typography only) -> the media
    file of the first picture after it, in document order."""
    from xml.etree import ElementTree as ET

    with zipfile.ZipFile(docx) as z:
        root = ET.fromstring(z.read("word/document.xml"))
        rels = z.read("word/_rels/document.xml.rels").decode()
    target = {}
    for m in re.finditer(r"<Relationship [^>]*>", rels):
        rid = re.search(r'Id="([^"]+)"', m.group(0))
        tgt = re.search(r'Target="media/([^"]+)"', m.group(0))
        if rid and tgt:
            target[rid.group(1)] = tgt.group(1)
    out: dict[str, str] = {}
    last = ""
    for p in root.iter(_W + "p"):
        text = typography("".join(t.text or "" for t in p.iter(_W + "t")))
        blips = [
            v
            for el in p.iter()
            if el.tag.endswith("}blip")
            for k, v in el.attrib.items()
            if k.endswith("embed")
        ]
        if blips and last and last not in out:
            out[last] = target[blips[0]]
        if text:
            last = text
    return out


def _member_bytes(docx: Path, media: str) -> bytes:
    with zipfile.ZipFile(docx) as z:
        return z.read(f"word/media/{media}")


def derive() -> pd.DataFrame:
    d = raw()
    out = pd.DataFrame({"participant_id": d.iloc[:, ID_COL].astype(int)})
    arm_of = {label: i + 1 for i, (label, *_) in enumerate(ARMS.values())}
    out["arm"] = d.iloc[:, ARM_COL].map(arm_of)
    assert out["arm"].notna().all()
    counts = out["arm"].value_counts().to_dict()
    assert counts == {i + 1: ARM_N[a] for i, a in enumerate(ARMS)}, counts
    for name, i, *_, labels in OUTCOMES:
        v = d.iloc[:, i].str.strip().map({lab: k for k, lab in enumerate(labels, 1)})
        assert v.notna().all(), (name, set(d.iloc[:, i]) - set(labels))
        out[name] = v.astype(int)
    age = d.iloc[:, AGE_COL]
    top = age == AGE_TOP
    assert int(top.sum()) == N_AGE_TOP
    nums = pd.to_numeric(age.where(~top), errors="raise")
    assert nums.dropna().between(18, 79).all()
    out["age"] = nums.astype("Int64")
    out["age_band"] = age.where(top, "")
    out["gender"] = d.iloc[:, GENDER_COL]
    assert set(out["gender"]) == {"Female", "Male"}
    out["region"] = d.iloc[:, REGION_COL].map(typography)
    out["education"] = d.iloc[:, EDUCATION_COL]
    out["ethnicity"] = d.iloc[:, ETHNICITY_COL].str.strip()
    for col in ("region", "education", "ethnicity"):
        assert (out[col] != "").all(), col
    return out


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------


def image_id(arm: str) -> str:
    return f"{STUDY_ID}_{arm}"


def arm_text(arm: str) -> str:
    return f'{LEAD} "{TEXT_IN_IMAGE[arm]}" <image>'


def arms() -> list[dict[str, Any]]:
    return [
        {
            "raw": k,
            "condition_num": num,
            "factors": dict(factors),
            "text": arm_text(name),
            "images": [image_id(name)],
        }
        for k, (name, (_, num, factors, _, _)) in enumerate(ARMS.items(), 1)
    ]


BLOCK_POINTER = (
    "The following six questions are about ",
    "The next three questions are about ",
    "The next two questions are about ",
)


def instruction(intro: str) -> str:
    """The intro without its first sentence, which counts or points at the block."""
    first, rest = intro.split(". ", 1)
    assert first.startswith(BLOCK_POINTER), first
    assert rest.startswith("Please indicate whether you ") and rest.count(". ") == 0, rest
    return rest


def question(intro: str, stem: str | None, item: str) -> str:
    return " ".join(p for p in (instruction(intro), stem, item) if p)


def outcomes() -> list[dict[str, Any]]:
    out = []
    for t, (name, _, intro, stem, item, labels) in enumerate(OUTCOMES):
        out.append(
            {
                "var": name,
                "task_num": t,
                "question": question(intro, stem, item),
                "scale": {
                    "min": 1,
                    "max": 7,
                    "min_label": labels[0],
                    "max_label": labels[-1],
                    "mid_label": labels[3],
                },
                "response_recode": {i: i for i in range(1, 8)},
            }
        )
    return out


NOTES = "\n\n".join(
    [
        "Reynolds JP, Hobson A, Ventsel M, Pilling MA, Marteau TM, Hollands GJ, 'Effect of "
        "visualising and re-expressing evidence of policy effectiveness on perceived "
        "effectiveness: a population-based survey experiment', Behavioural Public Policy 9 "
        "(2025) 709-727, doi:10.1017/bpp.2022.32. Data, protocol and code: https://osf.io/kmfpg "
        "(no licence; author permission, Gareth Hollands, credit required).",
        "GENERATED by scripts/gen_osf_kmfpg.py; every judgement is in its docstring.",
        "SAMPLE. 4,500 adults in England, OnePoll panel with quotas on age, gender, region and "
        "education, October-November 2020. All built; none excluded (all passed the attention "
        "check).",
        "CONDITION. One picture per group, the text groups included (a bordered text panel): "
        "OUR words 'The information shown:', the picture's printed words in quotation marks, "
        "and the picture. Five groups: control (background and the two changes, no evidence), "
        "assert and quantify (adds 'people ate 11.5% fewer calories'), the same as an "
        "infographic, the text with the Mars bar re-expression, and the infographic with it "
        "(894 / 892 / 894 / 927 / 893). The pictures are the protocol's Appendices A-E; the "
        "paper says the protocol was followed and reprints all five as its Supplement B "
        "(group 3's byte-identical, the others the same pictures re-rasterised).",
        "OUTCOMES (11), word-for-word from the data export's headers, which are the fielded "
        "wording and differ from the protocol's questionnaire: six perceived-effectiveness "
        "items (two stems x replace / reduce portions / both), three support items, two "
        "subjective-comprehension items, all 1-7. Each block intro's first sentence, which "
        "counts or points at the block ('The next three questions are about ...'), is dropped "
        "whole; the instruction sentence ('Please indicate whether you ...') is kept "
        "word-for-word. Not built: the recall items (9,000 rows), the attention check, "
        "height, weight, numeracy and Mars bar knowledge.",
        "PERSONA. age (the 49 '80 or older' have no age; extra age_band says so), gender, "
        "region ('East Anglia' to East of England, scheme uk_osf_kmfpg), education (four NQF "
        "bands, scheme uk_osf_kmfpg), ethnicity (ONS five groups, scheme uk_osf_kmfpg).",
        "REFERENCE: the paper's Tables 1, 2, 3 (comprehension), S1 and S6 reproduced from the "
        "built rows (tests/test_gen_osf_kmfpg.py).",
    ]
)

TITLE = (
    "Evidence that replacing higher calorie foods and cutting portion sizes in cafes and "
    "restaurants reduced calories eaten, shown as text or as an infographic, with or without a "
    "Mars bar comparison, or not shown, then perceived effectiveness, support and "
    "comprehension (England, 2020)"
)


def recipe() -> dict[str, Any]:
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": f"{STUDY_ID}_{EXPERIMENT}.csv",
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": NOTES,
        "condition": {
            "source_var": "arm",
            "factors": ["evidence", "format", "re_expression"],
            "considered_and_rejected": {
                f"column {i}": reason for i, reason in sorted(NOT_BUILT.items())
            },
            "arms": arms(),
        },
        "outcomes": outcomes(),
        "response_recode": {i: i for i in range(1, 8)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def dump(r: dict[str, Any]) -> str:
    return yaml.safe_dump(r, sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------


def image_path(arm: str) -> Path:
    return IMAGE_DIR / f"{image_id(arm)}.png"


def extract_images() -> None:
    IMAGE_DIR.mkdir(exist_ok=True)
    for arm, (*_, media, _) in ARMS.items():
        image_path(arm).write_bytes(_member_bytes(PROTOCOL, media))


def catalogue_entries() -> dict[str, dict[str, str]]:
    import hashlib

    from micromotives_datasets.images import sha256_of

    out = {}
    for arm, (*_, media, supp_media) in ARMS.items():
        f = image_path(arm)
        assert f.read_bytes() == _member_bytes(PROTOCOL, media), f
        supp_sha = hashlib.sha256(_member_bytes(SUPPLEMENT, supp_media)).hexdigest()
        same = " (the same file)" if arm == SUPPLEMENT_SAME_FILE else ""
        out[image_id(arm)] = {
            "file": str(f.relative_to(REPO / "data")),
            "sha256": sha256_of(f),
            "source": (
                "https://osf.io/kmfpg/ (Protocol and analysis plan / '201119 Protocol for "
                f"visualising and analogising study.docx', {PROTOCOL_HEADING[arm]}, embedded "
                f"word/media/{media}). Reprinted as the fielded intervention in the paper's "
                "Supplementary Material (doi:10.1017/bpp.2022.32, S2398063X2200032Xsup001.docx, "
                f"'Supplement B - Interventions', '{SUPPLEMENT_HEADING[arm]}', "
                f"word/media/{supp_media}, sha256 {supp_sha}{same})."
            ),
            "licence": LICENCE,
            "text_in_image": TEXT_IN_IMAGE[arm],
            "description": DESCRIPTIONS[arm],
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
    check_headers()
    check_stimuli_against_paper()
    return {
        RAW / f"{STUDY_ID}_{EXPERIMENT}.csv": derive().to_csv(index=False),
        RECIPE_DIR / f"{STUDY_ID}_{EXPERIMENT}.yaml": dump(recipe()),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if any output differs")
    ap.add_argument(
        "--catalogue",
        action="store_true",
        help="extract the pictures and write this study's images.json entries",
    )
    args = ap.parse_args()
    if args.catalogue:
        check_stimuli_against_paper()
        extract_images()
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(ARMS)} {STUDY_ID} entries)")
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
