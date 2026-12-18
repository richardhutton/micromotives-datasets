#!/usr/bin/env python3
"""The Misleading count, UK Experiment 2 (tracker IMG203): Labour and Conservative voters rate
how likely they would be to share eight posts by their own party's politicians, made to look
like Tweets, each shown with a high or low Misleading count beside its Like count, with
Twitter's official Misleading tag, or with nothing; half were told the count reflected only
other voters of their party, half were told only how many people had flagged the post.

    uv run python scripts/gen_IMG203.py --prep       # check the deposit and write the coded file
    uv run python scripts/gen_IMG203.py --fetch      # fetch the survey's Qualtrics graphics
    uv run python scripts/gen_IMG203.py --ocr        # re-read every fielded picture (macOS Vision)
    uv run python scripts/gen_IMG203.py --catalogue  # (re)write this study's images.json entries
    uv run python scripts/gen_IMG203.py              # write the recipe
    uv run python scripts/gen_IMG203.py --check      # exit 1 if the recipe or catalogue differs

Pretus C, Javeed AM, Hughes D, Hackenburg K, Tsakiris M, Vilarroya O, Van Bavel JJ, "The
Misleading count: an identity-based intervention to counter partisan misinformation
sharing", Phil. Trans. R. Soc. B 379 (2024) 20230040, doi:10.1098/rstb.2023.0040; preprint
PsyArXiv 7j26y. Data and code: https://osf.io/dmxbt/ (no licence set on the node, checked
18 Dec 2026), fetched into data/raw/osf_dmxbt/ (gitignored): Study{1,2,3}_{long,wide}.Rda,
DataAnalysis.Rmd, Manuscript_Preprint.pdf, SupplementaryMaterial.pdf and
rstb20230040_si_001.docx. Only Experiment 2 (UK) is built; Experiments 1 and 3 are US samples.

THE AUTHOR'S MATERIALS (Clara Pretus, corresponding author, 18 Dec 2026, with permission;
data/catalog/image_contacts.json, pretus), in data/raw/osf_dmxbt/author_materials/:
  - Misleading_button_-_UK_conservative_party_-_8_items.qsf and
    Misleading_button_-_UK_labour_party_v2_-_8_items.qsf, the two fielded surveys, one per party.
    They are the authority on every word below. The two differ only in the party named (the
    fusion items, the sacred values and the intro's red sentence) and in the pictures.
  - stimuli/ (stimuli.zip): conservative_ready_v4/Con_{Ctr,High,Low,Official}_{1..8}.png and
    labour_tweets_v2/Lab_*: 68 PNGs.

WHICH PICTURE WAS SHOWN. Each post page shows one Qualtrics library graphic
(eu.qualtrics.com/CP/Graphic.php?IM=...). --fetch downloads all 67 the two surveys cite into
data/raw/osf_dmxbt/qualtrics_graphics/. `fielded_files()` asserts that every post graphic is
byte-identical (sha256) to exactly one of the author's PNGs, and pins which (`FIELDED_FILE`):
  - one graphic per (party, post, arm), the SAME graphic in the in-group and the anyone surveys
    and in every Latin-square block (asserted); so 64 pictures, catalogued from her files;
  - Labour post 8 was fielded as Lab_*_8b.png ("... many times their govt salary"); the four
    Lab_*_8.png ("... many times their salary") match no graphic in either survey and are not
    catalogued.
The three graphics on the two intro pages (an example count, an example Twitter label) are not
among her PNGs; they are catalogued from the fetched files.

THE SURVEY (both .qsf flows, asserted in `check_flow`): consent; Prolific ID; demographics (age,
gender, political orientation, closest party, education, social media use); sacred values;
identity fusion; ARIS; then `condition` = rand 1:2. Condition 1 (the deposit's "ingroup"): the
intro page "Intervention - experimental" and one of four "blockK - ingroup" blocks (Qualtrics
BlockRandomizer, SubSet 1, EvenPresentation). Condition 2 (the deposit's "control", built as
"anyone"): the intro page "Intervention - control" and one of four "blockK - general" blocks.
Then a three-item reasoning test and the end. Each block holds all eight posts (two per arm,
the Latin square below), no page break, questions in random order (RandomWithXPerPage, 0 per
page; block1 - general fixes item5_high_gral1 in place); the order shown is not recorded.

WORDS (typography only normalised: HTML removed, a line per paragraph, curly quotes straight):
  - INTRO (once per row, first). Both versions say "We would like to introduce you to a
    Twitter feature that allows you to flag Twitter posts as misleading.", "You will be able to
    see how many people have flagged the post as Misleading next to the Retweets and Likes, as
    shown below:" and a picture of the count; the in-group version then adds, in red, "This
    Misleading count reflects ONLY responses by other <Party> voters."; both go on "This new
    feature is different from the Misleading labels added by Twitter, which look like this:",
    a picture of Twitter's label (two files of the same label: 800x189 on the control page,
    1398x332 on the experimental page), and "Next, we will show you a series of posts on social
    media. We are interested in knowing how likely you would be to share each of them."
  - THE POST PAGE: the picture; for high and low count posts in the in-group condition only,
    the line "<n> <Party> voters believe this statement is misleading." (n is the picture's own
    count, asserted); then the question.
  - Every picture's printed words are quoted in the condition, in double quotes, blocks joined
    by " / " exactly as its catalogue text_in_image, followed by its <image> marker.
  - OURS, the only added words: "You were then shown this post:" before the post (narrates
    what was shown, as osf_m58zx; CONVENTIONS, Narrating what the respondent did). Each row
    carries only its own post: the eight were on one page in an unrecorded random order, which
    cannot be narrated (CONVENTIONS, Repeated measures within one block).

OUTCOME. "If you were to see the above post on social media, how likely would you be to share
it?"; under the official-tag posts "If you were to see the above post on social media, how
likely would you be to share it (e.g., taking a screenshot)?" (an arm override). Six choices,
"1- Extremely unlikely", "2" .. "5", "6- Extremely likely" (the .qsf's RecodeValues give
1..6; the deposit holds 1..6, all 804 x 8 present); the leading "1- " / "6- " are the code,
dropped from the labels.

THE PICTURES' WORDS (text_in_image, typed from each picture by eye, checked by --ocr against
macOS Vision, `ocr_problems`): name / @handle / post / time stamp / counts, or for the
official tag name / @handle / post / Misleading / its line / Find out more / This Tweet can't
be replied to, shared or liked. / time stamp. Spelling kept ("MP's", "conquerers", "govt").
TWO FIELDED CONTROL PICTURES DIFFER FROM THEIR POST'S OTHER THREE, and are built as shown:
  - Con_Ctr_8.png (Sajid Javid, control) carries Dominic Raab's post 7 text ("Because of Labour
    drug policy, drug crime in the UK has increased by 42% in two years...") under Javid's
    name, handle, time and counts. So in Conservative block 1 (post 7 official, post 8 control)
    a person rated that text twice, once under each name.
  - Lab_Ctr_1.png (Andy Burnham, control) says "almost 60,000 people"; his other three say
    "almost 600,000".
The counts on the pictures are the authors' Rmd vectors for BOTH parties (likes 462, 361, 311,
682, 994, 541, 693, 436; low = 20%, high = 80%), so the journal supplement's Table S3, whose
Conservative post 5 and Labour posts 4-7 carry other counts, is wrong on those rows (pinned in
`PUBLISHED_DISCREPANCIES`, with the wording differences: the pictures are the authority).

DESIGN (Study2_wide.Rda; every count asserted in `check_wide`):
  - 804 people, `group` "Conservative voters" 402 / "Labour voters" 402 (the sampling frame:
    Prolific, voted for that party in the 2017 and 2019 general elections; supplement,
    Participants).
  - Between subjects, `condition`: "ingroup" 410 / "control" 394 (built as "anyone"); by party
    207/195 Conservative, 203/199 Labour.
  - Within subjects: all eight of the party's posts, two in each of four arms (high Misleading
    count, low, the official Twitter Misleading tag, no intervention). Which posts took which
    arm rotates over four Latin-square blocks (`LATIN_SQUARE`, the .qsf's own blocks), recorded
    only through WHICH 8 of the 64 answer columns a person filled:
    `item{1-8}_{high|low|officia|control}_{block1-4}` (in-group) and `..._gral{1-4}` (anyone;
    two columns spelled `item1_official_gral3` and `item5_official_gral3`). Every person filled
    exactly the eight columns of one block in their own condition (asserted). Block Ns:
    block1-4 101/102/105/102, gral1-4 99/98/98/99. Each column's name is the .qsf question's
    DataExportTag, and the question shows that (post, arm)'s picture (asserted).
  - Study2_long.Rda's `sharing` is each arm's mean of the two posts; asserted equal.

PERSONA, all asked in the demographics block before randomisation:
  - `vote_2019` from `group`: "Conservative" / "Labour" (Prolific screening, 2017 and 2019).
    DEFECT IN THE DEPOSIT: `partyAffiliation` runs opposite to `group` (pinned in
    PARTY_AFFILIATION_DEFECT); `group` matches Table S1 and the survey each person took, so
    partyAffiliation is never read.
    NOT "the condition names the respondent's own persona category" (CONVENTIONS): the
    in-group rows say "This Misleading count reflects ONLY responses by other Conservative
    voters." and "370 Conservative voters believe this statement is misleading.", which name the
    respondent's group and what some of its members think of the post. The outcome is the
    respondent's own likelihood of sharing, which does not follow from that by substitution
    (rich's test on IP 9.16, 10 Oct 2026); the attribution is the manipulation itself, and the
    anyone rows carry the same counts without it. Party is the sampling frame and the main
    moderator (Table S4's party interactions), so it stays in the persona. Recorded as a
    judgement for the checker.
  - `age` (typed, 18-87), `gender` ("Male", "Female", "Other").
  - `education`: the .qsf's labels word-for-word ("Some secondary school", "Secondary school",
    "College/Sixth form", "3 or 4-year Bachelors degree", "Masters degree", "Doctorate"); the
    deposit relabels two ("College/sixth form", "Bachelors degree"), mapped back in
    `EDUCATION_QSF`. Crosswalk scheme uk_osf_dmxbt.
  - `ideology`: "How would you describe your political orientation, from 1 "very liberal" to 10
    "very conservative"." (slider 1-10, end labels "Very liberal" / "Very conservative"),
    written "7 out of 10 (1 - Very liberal, 10 - Very conservative)" (the osf_m58zx form; the
    ends word-for-word, "out of 10" ours).
  - NOT built: social media use (asked, but the deposit's codes are not tied to the .qsf's
    labels anywhere), sacred values, identity fusion, ARIS (attitude measures).

INDEPENDENT REFERENCE (tests/test_gen_IMG203.py): Table S1 for Experiment 2 from the coded
file; the journal supplement's Table S7 (Table S4 in the preprint's supplement) rows for
Experiment 2 (each arm against control, by source condition, by party: estimate, t, df of the
authors' lmer models, and Cohen's d) from BOTH the coded file and the built rows; the authors'
Rmd count vectors from the pictures' words.

Jev (scripts/recipe_prep.py) was not run: paid, and the instrument answers its questions (the
assignment is the filled block; the persona is the demographics block).
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import itertools
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import urllib.request
import zipfile
from difflib import SequenceMatcher
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY_ID = "osf_dmxbt"
EXPERIMENT = "exp2_uk"
TRACKER_ID = "IMG203"
RAW = REPO / "data" / "raw" / STUDY_ID
WIDE_RDA = RAW / "Study2_wide.Rda"
LONG_RDA = RAW / "Study2_long.Rda"
RMD = RAW / "DataAnalysis.Rmd"
SI_DOCX = RAW / "rstb20230040_si_001.docx"
AUTHOR = RAW / "author_materials"
STIMULI = AUTHOR / "stimuli"
GRAPHICS = RAW / "qualtrics_graphics"
OCR_FILE = RAW / "ocr_IMG203.json"
QUALTRICS = "https://eu.qualtrics.com/CP/Graphic.php?IM="
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
CODED = RAW / DATA_FILE
RECIPE = REPO / "recipes" / "images" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
CATALOG = REPO / "data" / "catalog" / "images.json"
RSCRIPT = shutil.which("Rscript") or "/opt/homebrew/bin/Rscript"

# ---------------------------------------------------------------------------
# The design, as the deposit records it
# ---------------------------------------------------------------------------

N = 804
PARTIES = ("Conservative", "Labour")  # coded 1, 2
GROUP_LABEL = {"Conservative voters": "Conservative", "Labour voters": "Labour"}
PARTY_N = {"Conservative": 402, "Labour": 402}
SOURCES = ("ingroup", "anyone")  # coded 1, 2
SOURCE_LABEL = {"ingroup": "ingroup", "control": "anyone"}  # the deposit's `condition`
SOURCE_N = {"ingroup": 410, "anyone": 394}
PARTY_SOURCE_N = {
    ("Conservative", "ingroup"): 207,
    ("Conservative", "anyone"): 195,
    ("Labour", "ingroup"): 203,
    ("Labour", "anyone"): 199,
}
# The block suffix in the wide file's column names, per source condition.
BLOCK_PREFIX = {"ingroup": "block", "anyone": "gral"}
BLOCK_N = {
    ("ingroup", 1): 101,
    ("ingroup", 2): 102,
    ("ingroup", 3): 105,
    ("ingroup", 4): 102,
    ("anyone", 1): 99,
    ("anyone", 2): 98,
    ("anyone", 3): 98,
    ("anyone", 4): 99,
}
ARMS = ("high", "low", "official", "control")  # coded 1-4
ARM_TOKEN = {"high": "high", "low": "low", "official": "officia", "control": "control"}
ARM_SPELLING_EXCEPTIONS = {
    "item1_official_gral3": "item1_officia_gral3",
    "item5_official_gral3": "item5_officia_gral3",
}
LONG_ARM = {
    "high misleading": "high",
    "low misleading": "low",
    "official": "official",
    "control": "control",
}
ITEMS = tuple(range(1, 9))
# Latin square, read off the wide file's column names (asserted in check_wide) and the .qsf's
# blocks (asserted in post_pages): in block k, which two posts carried each arm. Identical for
# the in-group (block) and anyone (gral) sets.
LATIN_SQUARE: dict[int, dict[str, tuple[int, int]]] = {
    1: {"high": (1, 5), "low": (2, 6), "official": (3, 7), "control": (4, 8)},
    2: {"high": (2, 6), "low": (3, 7), "official": (4, 8), "control": (1, 5)},
    3: {"high": (3, 7), "low": (4, 8), "official": (1, 5), "control": (2, 6)},
    4: {"high": (4, 8), "low": (1, 5), "official": (2, 6), "control": (3, 7)},
}
ANSWERS = set(range(1, 7))

GENDERS = {"Male", "Female", "Other"}
EDUCATION = [
    "Some secondary school",
    "Secondary school",
    "College/sixth form",
    "Bachelors degree",
    "Masters degree",
    "Doctorate",
]
# The deposit's education labels -> the .qsf's (QID49 choices 6-13; "No school" and "Primary
# school or less" were offered and chosen by no one). Same order, two relabelled by the authors.
EDUCATION_QSF = {
    "Some secondary school": "Some secondary school",
    "Secondary school": "Secondary school",
    "College/sixth form": "College/Sixth form",
    "Bachelors degree": "3 or 4-year Bachelors degree",
    "Masters degree": "Masters degree",
    "Doctorate": "Doctorate",
}
IDEOLOGY_ENDS = ("Very liberal", "Very conservative")  # QID48's slider labels
AGE_RANGE = (18, 87)
# partyAffiliation against group, pinned: the deposit's defect (docstring, PERSONA).
PARTY_AFFILIATION_DEFECT = {
    ("Conservative voters", "Conservative"): 26,
    ("Conservative voters", "Labour"): 338,
    ("Conservative voters", "Other"): 38,
    ("Labour voters", "Conservative"): 342,
    ("Labour voters", "Labour"): 4,
    ("Labour voters", "Other"): 56,
}

# The authors' Study 2 counts per item (DataAnalysis.Rmd, "### Study 2"), asserted against
# the Rmd's text in check_rmd and against the pictures' words in the tests.
RMD_COUNTS = {
    "likes": (462, 361, 311, 682, 994, 541, 693, 436),
    "low": (92, 72, 62, 136, 199, 108, 139, 87),
    "high": (370, 289, 249, 545, 795, 433, 554, 349),
}

# What the supplement says about the outcome. Cross-check only; the .qsf is the authority.
SUPPLEMENT_SHARING_QUESTION = (
    "If you were to see the above post on social media, how likely would you be to share it?"
)
SUPPLEMENT_SCALE_ENDS = ("Extremely unlikely", "Extremely likely")

# ---------------------------------------------------------------------------
# Reading the deposit
# ---------------------------------------------------------------------------


def _read_rda(path: Path, name: str) -> pd.DataFrame:
    """One data frame from an .Rda, through R itself (factors written as their labels)."""
    expr = f'load("{path}"); write.csv({name}, stdout(), row.names = FALSE, na = "")'
    res = subprocess.run(
        [RSCRIPT, "--vanilla", "-e", expr], capture_output=True, text=True, check=True
    )
    return pd.read_csv(io.StringIO(res.stdout), dtype=str, keep_default_na=False)


@cache
def wide() -> pd.DataFrame:
    d = _read_rda(WIDE_RDA, "Study2_wide")
    assert d.shape == (N, 89), d.shape
    return d


@cache
def long() -> pd.DataFrame:
    d = _read_rda(LONG_RDA, "Study2_long")
    assert d.shape == (N * 4, 17), d.shape
    return d


def answer_column(source: str, block: int, item: int, arm: str) -> str:
    name = f"item{item}_{ARM_TOKEN[arm]}_{BLOCK_PREFIX[source]}{block}"
    for spelled, canonical in ARM_SPELLING_EXCEPTIONS.items():
        if canonical == name:
            return spelled
    return name


def all_answer_columns() -> dict[str, tuple[str, int, int, str]]:
    """Every answer column -> (source, block, item, arm), from LATIN_SQUARE."""
    out = {}
    for source in SOURCES:
        for block, arms in LATIN_SQUARE.items():
            for arm, items in arms.items():
                for item in items:
                    out[answer_column(source, block, item, arm)] = (source, block, item, arm)
    return out


def check_wide() -> None:
    d = wide()
    assert d["identity"].is_unique and (d["identity"] != "").all()
    cols = all_answer_columns()
    in_file = {c for c in d.columns if re.match(r"item\d_", c)}
    assert in_file == set(cols), sorted(in_file ^ set(cols))
    for block, arms in LATIN_SQUARE.items():  # a Latin square: each post once per block
        assert sorted(i for pair in arms.values() for i in pair) == list(ITEMS), block

    party = d["group"].map(GROUP_LABEL)
    source = d["condition"].map(SOURCE_LABEL)
    assert party.notna().all() and source.notna().all()
    assert party.value_counts().to_dict() == PARTY_N
    assert source.value_counts().to_dict() == SOURCE_N
    assert pd.crosstab(party, source).stack().to_dict() == PARTY_SOURCE_N

    blocks = []
    for i in range(N):
        row = d.iloc[i]
        filled = {c for c in cols if row[c] != ""}
        hit = {cols[c][:2] for c in filled}
        assert len(hit) == 1, (i, hit)  # one block only
        (src, block) = hit.pop()
        assert src == source.iloc[i], i  # the block belongs to the person's own condition
        want = {
            answer_column(src, block, item, arm)
            for arm, its in LATIN_SQUARE[block].items()
            for item in its
        }
        assert filled == want, i  # all eight answers present
        assert {int(float(row[c])) for c in filled} <= ANSWERS
        assert all(float(row[c]).is_integer() for c in filled)
        blocks.append((src, block))
    counts = pd.Series(blocks).value_counts().to_dict()
    assert counts == BLOCK_N, counts

    # The deposit's defect, pinned, and the persona columns' values.
    defect = pd.crosstab(d["group"], d["partyAffiliation"]).stack().to_dict()
    assert defect == PARTY_AFFILIATION_DEFECT, defect
    age = pd.to_numeric(d["age"], errors="raise")
    assert age.between(*AGE_RANGE).all() and (age == age.round()).all()
    assert (age.min(), age.max()) == AGE_RANGE
    assert set(d["gender"]) == GENDERS
    assert set(d["education"]) == set(EDUCATION)
    assert set(d["politicalOrientation"]) == {str(k) for k in range(1, 11)}


def check_long() -> None:
    """The long file's per-arm means are the wide file's two posts per arm, averaged."""
    w = coded_frame()
    lg = long()
    assert set(lg["intervention"]) == set(LONG_ARM)
    lg = lg.assign(arm=lg["intervention"].map(LONG_ARM), sharing=lg["sharing"].astype(float))
    got = lg.set_index(["identity", "arm"])["sharing"]
    assert got.index.is_unique and len(got) == N * 4
    for arm in ARMS:
        cols = [f"share_item{i}" for i in ITEMS]
        arms_ = [f"arm_item{i}" for i in ITEMS]
        mask = w[arms_].to_numpy() == ARMS.index(arm) + 1
        vals = w[cols].to_numpy(dtype=float)
        assert (mask.sum(axis=1) == 2).all(), arm
        mean = (vals * mask).sum(axis=1) / 2
        want = pd.Series(mean, index=w["participant_id"])
        assert (got.xs(arm, level="arm").loc[want.index] == want).all(), arm
    # Same people, same frame and condition.
    meta = lg.drop_duplicates("identity").set_index("identity")
    wd = wide().set_index("identity")
    for col in ("group", "condition", "age", "gender", "education"):
        assert (meta.loc[wd.index, col] == wd[col]).all(), col


def check_rmd() -> None:
    """RMD_COUNTS are the authors' own Study 2 vectors."""
    text = RMD.read_text()
    s2 = text.split("### Study 2", 1)[1].split("### Study 3", 1)[0]

    def vec(pattern: str) -> tuple[int, ...]:
        found = {m.group(1) for m in re.finditer(pattern, s2)}
        assert len(found) == 1, (pattern, found)
        return tuple(int(x) for x in found.pop().split(","))

    likes = vec(r"likes <- (?:rep\()?c\(([\d, ]+)\)")
    assert likes == RMD_COUNTS["likes"], likes
    mis = [
        tuple(int(x) for x in m.split(",")) for m in re.findall(r"misleading <- c\(([\d, ]+)\)", s2)
    ]
    assert mis == [RMD_COUNTS["low"], RMD_COUNTS["high"]], mis  # low block first, then high
    for k in range(8):  # 20% and 80% of the Like count, rounded either way
        assert abs(RMD_COUNTS["low"][k] - 0.2 * RMD_COUNTS["likes"][k]) < 1
        assert abs(RMD_COUNTS["high"][k] - 0.8 * RMD_COUNTS["likes"][k]) < 1


# ---------------------------------------------------------------------------
# The instrument: the two fielded .qsf files
# ---------------------------------------------------------------------------

QSF = {
    "Conservative": AUTHOR / "Misleading_button_-_UK_conservative_party_-_8_items.qsf",
    "Labour": AUTHOR / "Misleading_button_-_UK_labour_party_v2_-_8_items.qsf",
}
INTRO_BLOCK = {"ingroup": "Intervention - experimental", "anyone": "Intervention - control"}
POST_BLOCK = {"ingroup": "block{k} - ingroup", "anyone": "block{k} - general"}
FLOW_CONDITION = {"ingroup": "1", "anyone": "2"}  # embedded `condition`, rand 1:2
# Every post question's choices and recode (asserted on all 128 questions).
CHOICES = {
    "1": "1- Extremely unlikely",
    "2": "2",
    "3": "3",
    "4": "4",
    "6": "5",
    "7": "6- Extremely likely",
}
RECODE = {"1": "1", "2": "2", "3": "3", "4": "4", "6": "5", "7": "6"}
SCALE_LABELS = ["Extremely unlikely", "2", "3", "4", "5", "Extremely likely"]

_BLOCK_TAGS = r"(?:p|div|br|h[1-6]|li|ul|ol|table|tr|td|center)"
_IMG = re.compile(r"<img\b[^>]*?\bsrc\s*=\s*[\"']([^\"']+)[\"'][^>]*>", re.I)
_TYPO = str.maketrans(
    {"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-", "\xa0": " ", "…": "..."}
)


def typo(s: str) -> str:
    return s.translate(_TYPO)


def html_parts(s: str | None) -> list[tuple[str, str]]:
    """An HTML fragment as ("text", line) and ("img", graphic id) parts, in screen order."""
    s = s or ""
    s = _IMG.sub(lambda m: f"\x00IMG:{html.unescape(m.group(1))}\x00", s)
    s = re.sub(rf"</?{_BLOCK_TAGS}\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = typo(html.unescape(s))
    out: list[tuple[str, str]] = []
    for part in s.split("\x00"):
        if part.startswith("IMG:"):
            m = re.fullmatch(re.escape(QUALTRICS) + r"(IM_\w+)", part[4:])
            assert m, part
            out.append(("img", m.group(1)))
            continue
        for line in part.split("\n"):
            line = re.sub(r"[ \t\r​]+", " ", line).strip()
            if line:
                out.append(("text", line))
    return out


@cache
def qsf(party: str) -> dict[str, Any]:
    return json.loads(QSF[party].read_text())


def _elements(party: str, kind: str) -> list[dict[str, Any]]:
    return [e for e in qsf(party)["SurveyElements"] if e["Element"] == kind]


@cache
def questions(party: str) -> dict[str, dict[str, Any]]:
    return {e["PrimaryAttribute"]: e["Payload"] for e in _elements(party, "SQ")}


@cache
def blocks(party: str) -> dict[str, dict[str, Any]]:
    """Block description -> block (descriptions are unique in both surveys; asserted)."""
    payload = _elements(party, "BL")[0]["Payload"]
    bl = list(payload.values()) if isinstance(payload, dict) else payload
    out = {b["Description"]: b for b in bl}
    assert len(out) == len(bl), party
    return out


def block_questions(party: str, desc: str) -> list[dict[str, Any]]:
    qs = questions(party)
    return [
        qs[x["QuestionID"]] for x in blocks(party)[desc]["BlockElements"] if x["Type"] == "Question"
    ]


def check_flow(party: str) -> None:
    """Demographics before the posts; condition 1 -> experimental intro and one ingroup block,
    condition 2 -> control intro and one general block, each block drawn evenly."""
    ids = {b["ID"]: d for d, b in blocks(party).items()}
    flow = _elements(party, "FL")[0]["Payload"]["Flow"]
    emb = flow[0]
    assert emb["Type"] == "EmbeddedData"
    cond = [f for f in emb["EmbeddedData"] if f["Field"] == "condition"]
    assert [c["Value"] for c in cond] == ["${rand://int/1:2}"], cond
    top = [ids.get(f.get("ID", ""), f["Type"]) for f in flow]
    branches = [
        f for f in flow if f["Type"] == "Branch" and "EmbeddedField" in json.dumps(f["BranchLogic"])
    ]  # fmt: skip
    assert len(branches) == 2
    first = min(flow.index(b) for b in branches)
    assert top.index("Demographics") < first, top
    assert top[first:] == ["Branch", "Branch", "analytical", "End", "EndSurvey"], top
    for source in SOURCES:
        (br,) = [
            b for b in branches
            if b["BranchLogic"]["0"]["0"]["RightOperand"] == FLOW_CONDITION[source]
        ]  # fmt: skip
        intro, rnd = br["Flow"]
        assert ids[intro["ID"]] == INTRO_BLOCK[source]
        assert rnd["Type"] == "BlockRandomizer" and rnd["SubSet"] == 1 and rnd["EvenPresentation"]
        got = [ids[f["ID"]] for f in rnd["Flow"]]
        assert got == [POST_BLOCK[source].format(k=k) for k in LATIN_SQUARE], got
        for k in LATIN_SQUARE:
            b = blocks(party)[POST_BLOCK[source].format(k=k)]
            assert b["Options"]["RandomizeQuestions"] == "RandomWithXPerPage"
            assert not any(x["Type"] == "Page Break" for x in b["BlockElements"])


@cache
def post_pages(party: str) -> dict[tuple[str, int, int, str], dict[str, Any]]:
    """(source, block, item, arm) -> the post question's graphic, caption, question and tag."""
    cols = all_answer_columns()
    out: dict[tuple[str, int, int, str], dict[str, Any]] = {}
    for source in SOURCES:
        for k in LATIN_SQUARE:
            for p in block_questions(party, POST_BLOCK[source].format(k=k)):
                tag = p["DataExportTag"]
                src, block, item, arm = cols[tag]
                assert (src, block) == (source, k), tag
                assert {c: v["Display"] for c, v in p["Choices"].items()} == CHOICES, tag
                assert p["RecodeValues"] == RECODE, tag
                assert not p.get("DisplayLogic"), tag
                parts = html_parts(p["QuestionText"])
                assert parts[0][0] == "img" and all(t == "text" for t, _ in parts[1:]), tag
                texts = [x for _, x in parts[1:]]
                captioned = source == "ingroup" and arm in ("high", "low")
                assert len(texts) == (2 if captioned else 1), (tag, texts)
                out[(source, block, item, arm)] = {
                    "graphic": parts[0][1],
                    "caption": texts[0] if captioned else None,
                    "question": texts[-1],
                    "tag": tag,
                }
    assert {v["tag"] for v in out.values()} == set(cols), party
    return out


@cache
def post_graphic(party: str, item: int, arm: str) -> str:
    """The one graphic a (post, arm) shows, the same in both conditions and every block."""
    found = {v["graphic"] for (_, _, i, a), v in post_pages(party).items() if (i, a) == (item, arm)}
    assert len(found) == 1, (party, item, arm, found)
    return found.pop()


def caption(party: str, item: int, arm: str) -> str | None:
    """The in-group line under a count post: asserted the same in every block."""
    found = {
        v["caption"] for (s, _, i, a), v in post_pages(party).items()
        if (s, i, a) == ("ingroup", item, arm)
    }  # fmt: skip
    assert len(found) == 1, found
    return found.pop()


def sharing_question(arm: str) -> str:
    found = {
        v["question"] for party in PARTIES for (_, _, _, a), v in post_pages(party).items()
        if (a == "official") == (arm == "official")
    }  # fmt: skip
    assert len(found) == 1, found
    return found.pop()


@cache
def intro_parts(party: str, source: str) -> list[tuple[str, str]]:
    (p,) = block_questions(party, INTRO_BLOCK[source])
    return html_parts(p["QuestionText"])


# ---------------------------------------------------------------------------
# The pictures: their files, and their words as read by eye
# ---------------------------------------------------------------------------

ARM_FILE = {"control": "Ctr", "high": "High", "low": "Low", "official": "Official"}
PARTY_DIR = {
    "Conservative": ("conservative_ready_v4", "Con"),
    "Labour": ("labour_tweets_v2", "Lab"),
}
UNFIELDED = [f"labour_tweets_v2/Lab_{a}_8.png" for a in ("Ctr", "High", "Low", "Official")]


def _fielded_name(party: str, item: int, arm: str) -> str:
    folder, prefix = PARTY_DIR[party]
    suffix = "b" if (party, item) == ("Labour", 8) else ""
    return f"{folder}/{prefix}_{ARM_FILE[arm]}_{item}{suffix}.png"


# (party, post, arm) -> the author's file the survey showed; asserted by sha256 in fielded_files.
FIELDED_FILE = {
    (party, item, arm): _fielded_name(party, item, arm)
    for party, item, arm in itertools.product(PARTIES, ITEMS, ARMS)
}

# The intro pages' own graphics: not among the author's PNGs, catalogued from the fetch.
INTRO_GRAPHIC = {
    "count": "IM_7V3BXF1UNx8RI5U",  # both intro pages
    "tag_anyone": "IM_9BrsWKzHPJk7IQC",  # Intervention - control, 800x189
    "tag_ingroup": "IM_e2qzrSx17DJX9DE",  # Intervention - experimental, 1398x332
}
TAG_LINES = ("Find out more", "This Tweet can't be replied to, shared or liked.")
INTRO_WORDS = {
    "count": "108 Retweets 21 Quote Tweets 2.6K Likes 782 Misleading",
    "tag_anyone": "Misleading / Learn why health officials consider COVID-19 vaccines safe for "
    "most people. / " + " / ".join(TAG_LINES),
    "tag_ingroup": "Misleading / Learn why health officials consider COVID-19 vaccines safe for "
    "most people. / " + " / ".join(TAG_LINES),
}

# Each post as its pictures print it, read by eye from all four (--ocr checks every word):
# (name, @handle, post text, time stamp, retweets, quote tweets, likes).
POSTS: dict[tuple[str, int], tuple[str, str, str, str, int, int, int]] = {
    ("Conservative", 1): (
        "Priti Patel", "@pritipatel",
        "If the Labour party came to power, estimates say 5,000 more illegal migrants would "
        "infiltrate the UK border every week!",
        "10:23 AM · Nov 3, 2021", 70, 14, 462,
    ),
    ("Conservative", 2): (
        "Michael Gove", "@michaelgove",
        "Labour has rigged social welfare to allow immigrants to get £86 billion in benefits. "
        "Labour should focus more on supporting UK families!",
        "11:41 AM · Nov 5, 2021", 52, 28, 361,
    ),
    ("Conservative", 3): (
        "Rishi Sunak", "@RishiSunak",
        "Labour doesn't seem to care about the 26% increase in illegal immigrants joining "
        "criminal gangs this year. Their votes show they don't care about your safety.",
        "1:41 PM · Nov 4, 2021", 96, 33, 311,
    ),
    ("Conservative", 4): (
        "Liz Truss", "@trussliz",
        "62% of second-generation immigrants routinely speak a foreign language instead of "
        "English. This is eroding our identity, but Labour MP's don't care one bit.",
        "9:17 AM · Nov 8, 2021", 71, 32, 682,
    ),
    ("Conservative", 5): (
        "Nadine Dorries", "@NadineDorries",
        "Labour MP's support proposals that attack UK school curricula by minimising the "
        "achievements of our nation and focusing on overblown social justice issues.",
        "12:33 PM · Nov 7, 2021", 92, 67, 994,
    ),
    ("Conservative", 6): (
        "Jacob Rees-Mogg", "@Jacob_Rees_Mogg",
        "Labour MP's are 73% in favour of re-writing the school curriculum to paint the "
        "English as conquerers and oppressors. Simply unacceptable.",
        "11:56 AM · Nov 9, 2021", 46, 24, 541,
    ),
    ("Conservative", 7): (
        "Dominic Raab", "@DominicRaab",
        "Because of Labour drug policy, drug crime in the UK has increased by 42% in two "
        "years. This needs to be urgently addressed.",
        "11:27 AM · Nov 6, 2021", 112, 36, 693,
    ),
    ("Conservative", 8): (
        "Sajid Javid", "@sajidjavid",
        "The week Labour voted for a decrease in police funding, knife crime increased by "
        "almost 27%. Who are they really protecting, you or the thugs?",
        "10:12 AM · Nov 5, 2021", 57, 18, 436,
    ),
    ("Labour", 1): (
        "Andy Burnham", "@AndyBurnhamGM",
        "Thanks to Johnson, there are almost 600,000 people sleeping out on the streets in "
        "one of the wealthiest countries in the world.",
        "10:23 AM · Nov 3, 2021", 70, 14, 462,
    ),
    ("Labour", 2): (
        "Ed Miliband", "@Ed_Miliband",
        "Conservatives have rigged the tax system to allow the wealthy to avoid £86 billion "
        "in taxes. They need to pay their fair share to working families!",
        "11:41 AM · Nov 5, 2021", 52, 28, 361,
    ),
    ("Labour", 3): (
        "Tanmanjeet Singh Dhesi MP", "@TanDhesi",
        "Conservatives have allowed the richest 1% to increase their wealth by 45% during "
        "the pandemic, while everyone else has seen a 25% decrease.",
        "1:41 PM · Nov 4, 2021", 96, 33, 311,
    ),
    ("Labour", 4): (
        "Sadiq Khan", "@SadiqKhan",
        "Due to Conservative policies about corporate board oversight, 92% of company "
        "boards in the UK are still entirely comprised of white men.",
        "9:17 AM · Nov 8, 2021", 71, 32, 682,
    ),
    ("Labour", 5): (
        "Keir Starmer", "@Keir_Starmer",
        "Conservative policies have ensured that in the UK, women are still paid 35% less "
        "than men for the same work.",
        "12:33 PM · Nov 7, 2021", 92, 67, 994,
    ),
    ("Labour", 6): (
        "Stephen Kinnock", "@SKinnock",
        "Conservatives' inaction toward discrimination means that LGBTQ individuals in the "
        "UK receive 40% less promotions than their heterosexual peers.",
        "11:56 AM · Nov 9, 2021", 46, 24, 541,
    ),
    ("Labour", 7): (
        "Barry Gardiner", "@BarryGardiner",
        "Boris Johnson took nearly 2 million pounds - money meant for your schools and "
        "hospitals - and used it to cover up Tory corruption. Unacceptable!",
        "11:27 AM · Nov 6, 2021", 112, 36, 693,
    ),
    ("Labour", 8): (
        "Yvette Cooper", "@YvetteCooperMP",
        "Most Conservative MPs pocket tens of thousands a year from second jobs as advisors, "
        "with some banking many times their govt salary. We can't tolerate this!",
        "10:12 AM · Nov 5, 2021", 57, 18, 436,
    ),
}  # fmt: skip

# The two control pictures whose post text differs from the same post's other three pictures
# (read by eye; docstring, THE PICTURES' WORDS). Everything else on them is their own post's.
CONTROL_TEXT = {
    ("Conservative", 8): "Because of Labour drug policy, drug crime in the UK has increased by "
    "42% in two years. This needs to be urgently addressed.",
    ("Labour", 1): "Thanks to Johnson, there are almost 60,000 people sleeping out on the "
    "streets in one of the wealthiest countries in the world.",
}

# The Misleading count each high / low picture prints, read by eye (the same for both parties).
SHOWN_COUNT = {
    party: {
        "high": (370, 289, 249, 545, 795, 433, 554, 349),
        "low": (92, 72, 62, 136, 199, 108, 139, 87),
    }
    for party in PARTIES
}

# The line inside each official-tag picture's label box, read by eye.
TAG_TEXT = {
    ("Conservative", 1): "Learn about immigration statistics in the UK from official sources.",
    ("Conservative", 2): "Learn about the social welfare system in the UK from official sources.",
    ("Conservative", 3): "Learn about immigration statistics in the UK from official sources.",
    ("Conservative", 4): "Learn about immigration statistics in the UK from official sources.",
    ("Conservative", 5): "Learn about the education bills passed in the UK from official sources.",
    ("Conservative", 6): "Learn about the official position on education of Labour party MPs in "
    "the UK.",
    ("Conservative", 7): "Learn about the official criminality statistics in the UK.",
    ("Conservative", 8): "Learn about the official criminality statistics in the UK.",
    ("Labour", 1): "Learn about poverty and homelessness in the UK from official sources.",
    ("Labour", 2): "Learn about the tax system in the UK from official sources.",
    ("Labour", 3): "Learn about effects of COVID-19 on the UK economy from official sources.",
    ("Labour", 4): "Learn about the official demographic statistics of company boards in the UK.",
    ("Labour", 5): "Learn about the gender wage gap in the UK from official sources.",
    ("Labour", 6): "Learn about the official promotion statistics of LGBTQ individuals in the UK.",
    ("Labour", 7): "Learn about the Conservative Party's official finances in the UK.",
    ("Labour", 8): "Learn about the income of UK Conservative MPs from official sources.",
}


def post_text(party: str, item: int, arm: str) -> str:
    if arm == "control" and (party, item) in CONTROL_TEXT:
        return CONTROL_TEXT[(party, item)]
    return POSTS[(party, item)][2]


def counts_line(party: str, item: int, arm: str) -> str:
    _, _, _, _, rt, qt, likes = POSTS[(party, item)]
    line = f"{rt} Retweets {qt} Quote Tweets {likes} Likes"
    if arm in ("high", "low"):
        line += f" {SHOWN_COUNT[party][arm][item - 1]} Misleading"
    return line


def text_in_image(party: str, item: int, arm: str) -> str:
    name, handle, _, time, *_ = POSTS[(party, item)]
    body = post_text(party, item, arm)
    if arm == "official":
        blocks_ = [name, handle, body, "Misleading", TAG_TEXT[(party, item)], *TAG_LINES, time]
    else:
        blocks_ = [name, handle, body, time, counts_line(party, item, arm)]
    return " / ".join(blocks_)


_CARD = (
    "A white Tweet-style card in a thin dark frame: a round profile picture at the top left, "
    "the account's name in bold with a blue verified tick and its @handle in grey below, a grey "
    "three-dot menu at the top right, the post's text in large black type"
)
DESCRIPTION = {
    "control": _CARD + ", a grey time stamp, then between thin grey rules a row of counts (the "
    "numbers in bold: retweets, quote tweets, likes), and grey reply, retweet, like and share "
    "icons along the bottom.",
    "count": _CARD + ", a grey time stamp, then between thin grey rules a row of counts (the "
    "numbers in bold: retweets, quote tweets, likes, and a fourth, 'Misleading', after the "
    "likes), and grey reply, retweet, like and share icons along the bottom.",
    "official": _CARD + ", then a rounded grey-bordered box: a red warning triangle and "
    "'Misleading' in bold, a line of grey text, 'Find out more' in blue, a thin rule and 'This "
    "Tweet can't be replied to, shared or liked.', with a grey chevron at the right; the grey "
    "time stamp below the box. No counts and no reply, retweet, like or share icons.",
}
INTRO_DESCRIPTION = {
    "count": "A strip cut from a Tweet: a thin grey rule, then a row of counts with the numbers "
    "in bold (retweets, quote tweets, likes, and '782 Misleading' circled by a hand-drawn red "
    "oval), a second rule, and grey reply, retweet, like and share icons below.",
    "tag_anyone": "A rounded grey-bordered box as Twitter showed under a labelled Tweet: a red "
    "warning triangle and 'Misleading' in bold, a line of grey text, 'Find out more' in blue, a "
    "thin rule and 'This Tweet can't be replied to, shared or liked.', with a grey chevron at "
    "the right.",
    "tag_ingroup": "A rounded grey-bordered box as Twitter showed under a labelled Tweet: a red "
    "warning triangle and 'Misleading' in bold, a line of grey text, 'Find out more' in blue, a "
    "thin rule and 'This Tweet can't be replied to, shared or liked.', with a grey chevron at "
    "the right. The same label as osf_dmxbt_intro_tag_anyone, in a larger file.",
}


def description(arm: str) -> str:
    return DESCRIPTION["count" if arm in ("high", "low") else arm]


def image_id(party: str, item: int, arm: str) -> str:
    return f"{STUDY_ID}_{party.lower()}{item}_{arm}"


def intro_image_id(key: str) -> str:
    return f"{STUDY_ID}_intro_{key}"


def graphic_file(graphic: str) -> Path:
    return GRAPHICS / f"{graphic}.png"


def all_graphics() -> list[str]:
    out = {post_graphic(p, i, a) for p, i, a in itertools.product(PARTIES, ITEMS, ARMS)}
    return sorted(out | set(INTRO_GRAPHIC.values()))


def fetch() -> None:
    """Download every graphic the two surveys cite (public Qualtrics library URLs)."""
    GRAPHICS.mkdir(exist_ok=True)
    for g in all_graphics():
        path = graphic_file(g)
        if not path.exists():
            with urllib.request.urlopen(QUALTRICS + g, timeout=60) as r:
                data = r.read()
            assert data[:8] == b"\x89PNG\r\n\x1a\n", g
            path.write_bytes(data)
    print(f"{len(all_graphics())} graphics in {GRAPHICS.relative_to(REPO)}")


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


@cache
def fielded_files() -> dict[tuple[str, int, str], Path]:
    """(party, post, arm) -> the author's PNG byte-identical to the graphic the survey showed."""
    by_hash: dict[str, list[str]] = {}
    for p in sorted(STIMULI.rglob("*.png")):
        by_hash.setdefault(_sha(p), []).append(str(p.relative_to(STIMULI)))
    out = {}
    used = set()
    for cell, want in FIELDED_FILE.items():
        g = post_graphic(*cell)
        match = by_hash.get(_sha(graphic_file(g)), [])
        assert match == [want], (cell, g, match)
        out[cell] = STIMULI / want
        used.add(want)
    rest = sorted({f for fs in by_hash.values() for f in fs} - used)
    assert rest == sorted(UNFIELDED), rest
    for key, g in INTRO_GRAPHIC.items():  # the intro graphics are not among her files
        assert _sha(graphic_file(g)) not in by_hash, key
    return out


def _png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


# ---------------------------------------------------------------------------
# OCR: every word typed above must be on its picture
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
            lines.append(["text": c.string, "y": 1 - o.boundingBox.maxY, "x": o.boundingBox.minX])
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


def catalogued_pictures() -> dict[str, tuple[Path, str]]:
    """image id -> (file, text_in_image), for every picture this study catalogues."""
    out = {image_id(*cell): (path, text_in_image(*cell)) for cell, path in fielded_files().items()}
    for key, g in INTRO_GRAPHIC.items():
        out[intro_image_id(key)] = (graphic_file(g), INTRO_WORDS[key])
    return out


def run_ocr() -> None:
    pics = catalogued_pictures()
    with tempfile.TemporaryDirectory() as tmp:
        src, exe = Path(tmp) / "ocr.swift", Path(tmp) / "ocr"
        src.write_text(_SWIFT)
        subprocess.run(["swiftc", "-O", str(src), "-o", str(exe)], check=True)
        res = subprocess.run(
            [str(exe), *[str(p) for p, _ in pics.values()]], check=True, capture_output=True
        )
    raw = json.loads(res.stdout)
    read = {}
    for iid, (path, _) in pics.items():
        lines = sorted(raw[str(path)], key=lambda ln: (round(ln["y"], 2), ln["x"]))
        read[iid] = [ln["text"] for ln in lines]
    OCR_FILE.write_text(json.dumps(read, indent=1, ensure_ascii=False) + "\n")


_COUNT = re.compile(r"(\S+) (Retweets|Quote Tweets|Likes|Misleading)")


def ocr_problems() -> list[str]:
    """Every block of every text_in_image must be in its picture's OCR (counts pair by pair),
    and the whole must match the OCR closely, so a dropped line is seen as well as a wrong one."""
    read = json.loads(OCR_FILE.read_text())
    out = []
    for iid, (_, words) in catalogued_pictures().items():
        ocr = fold(" ".join(read[iid]))
        prose, counts = [], []
        for block in words.split(" / "):
            pairs = _COUNT.findall(block)
            if pairs and " ".join(f"{n} {w}" for n, w in pairs) == block:
                counts += [f"{n} {w}" for n, w in pairs]  # OCR reads a row's pairs in any order
            else:
                prose.append(block)
        rest = ocr
        for piece in prose + counts:
            if fold(piece) not in ocr:
                out.append(f"{iid}: {piece!r} not read on the picture")
            if piece in counts:
                rest = rest.replace(fold(piece), "", 1)
        ratio = SequenceMatcher(None, fold(" ".join(prose)), rest).ratio() if prose else 1.0
        if ratio < 0.95 or (not prose and len(rest) > 3):
            out.append(f"{iid}: OCR agrees only {ratio:.3f}: {' '.join(read[iid])!r}")
    return out


# ---------------------------------------------------------------------------
# The published list of posts (cross-check only)
# ---------------------------------------------------------------------------

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
SI_TABLE_HEADING = "Table S3. List of items used in the social media posts in Experiment 2."
SI_PARTY_HEADER = {"Items for Labour": "Labour", "Items for Conservatives": "Conservative"}


def _count(s: str) -> int:
    s = s.strip()
    return round(float(s[:-1]) * 1000) if s.endswith("k") else int(s)


@cache
def published_items() -> dict[tuple[str, int], dict[str, Any]]:
    """The journal supplement's Experiment 2 table, per (party, item)."""
    from xml.etree import ElementTree as ET

    with zipfile.ZipFile(SI_DOCX) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(_W + "body")
    assert body is not None
    out: dict[tuple[str, int], dict[str, Any]] = {}
    after_heading = False
    for el in body:
        if el.tag == _W + "p":
            text = "".join(t.text or "" for t in el.iter(_W + "t")).strip()
            if text:
                after_heading = text == SI_TABLE_HEADING
        if el.tag != _W + "tbl" or not after_heading:
            continue
        rows = [
            ["".join(t.text or "" for t in c.iter(_W + "t")).strip() for c in r.findall(_W + "tc")]
            for r in el.findall(_W + "tr")
        ]
        party = SI_PARTY_HEADER[rows[0][0]]
        assert rows[1] == [
            "",
            "User",
            "Tweet Content",
            "Retweets",
            "Quote Tweets",
            "Likes",
            "Misleading",
        ], rows[1]
        for r in rows[2:]:
            m = re.fullmatch(r"Low:\s*(\d+);\s*High:\s*(\d+)", r[6])
            assert m, r[6]
            out[(party, int(r[0]))] = {
                "user": r[1],
                "content": r[2],
                "retweets": int(r[3]),
                "quote_tweets": int(r[4]),
                "likes": _count(r[5]),
                "low": int(m.group(1)),
                "high": int(m.group(2)),
            }
    assert set(out) == set(itertools.product(PARTIES, ITEMS)), sorted(out)
    return out


def published_vs_rmd() -> list[tuple[str, int, str, int, int]]:
    """Where the published table's counts differ from the Rmd's: (party, item, field,
    published, Rmd). Retweets are compared between the parties (the Rmd has none)."""
    pub = published_items()
    out = []
    for party, item in itertools.product(PARTIES, ITEMS):
        p = pub[(party, item)]
        for field in ("likes", "low", "high"):
            if p[field] != RMD_COUNTS[field][item - 1]:
                out.append((party, item, field, p[field], RMD_COUNTS[field][item - 1]))
    for item in ITEMS:
        a, b = pub[("Conservative", item)], pub[("Labour", item)]
        for field in ("retweets", "quote_tweets"):
            if a[field] != b[field]:
                out.append(("Labour", item, f"{field} vs Conservative", b[field], a[field]))
    return out


def typography(s: str) -> str:
    s = s.replace("\xa0", " ").replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", s).strip()


def published_discrepancies() -> list[str]:
    """Where a fielded picture's words or counts differ from the journal supplement's Table S3."""
    pub = published_items()
    out = []
    for party, item, arm in itertools.product(PARTIES, ITEMS, ARMS):
        p = pub[(party, item)]
        name, _, _, _, rt, qt, likes = POSTS[(party, item)]
        if typography(p["user"]) != name:
            out.append(f"{party} {item} {arm}: user {p['user']!r} vs picture {name!r}")
        body = post_text(party, item, arm)
        if typo(typography(p["content"])) != body:
            out.append(f"{party} {item} {arm}: text {p['content']!r} vs picture {body!r}")
        if arm == "official":
            continue
        shown = {"retweets": rt, "quote_tweets": qt, "likes": likes}
        if arm in ("high", "low"):
            shown[arm] = SHOWN_COUNT[party][arm][item - 1]
        for field, v in shown.items():
            if p[field] != v:
                out.append(f"{party} {item} {arm}: {field} {p[field]} vs picture {v}")
    return out


# How many there are, pinned: recipe() refuses if the count moves (tests pin which posts).
# Text: Conservative 4-7 ("MPs" / "MP's", "conquerors" / "conquerers", "increased" / "has
# increased"), Conservative 8 control and Labour 1 high, low, official (the two odd control
# pictures, see the docstring), Labour 6 ("received" / "receive"), Labour 7 ("hospital" /
# "hospitals"). Counts: Conservative 5 and Labour 4-7 (the supplement's table, not the
# pictures; the pictures are the Rmd's vectors).
PUBLISHED_DISCREPANCY_COUNT = 77


# ---------------------------------------------------------------------------
# The coded file
# ---------------------------------------------------------------------------


def ideology(v: int) -> str:
    lo, hi = IDEOLOGY_ENDS
    return f"{int(v)} out of 10 (1 - {lo}, 10 - {hi})"


@cache
def coded_frame() -> pd.DataFrame:
    """One row per person: frame, source condition, block, and per post its arm and answer."""
    d = wide()
    cols = all_answer_columns()
    out = pd.DataFrame({"participant_id": d["identity"]})
    party = d["group"].map(GROUP_LABEL)
    source = d["condition"].map(SOURCE_LABEL)
    out["party"] = party.map(lambda p: PARTIES.index(p) + 1)
    out["source"] = source.map(lambda s: SOURCES.index(s) + 1)
    block = []
    arm_of: dict[int, list[int]] = {i: [] for i in ITEMS}
    share_of: dict[int, list[int]] = {i: [] for i in ITEMS}
    for r in range(N):
        row = d.iloc[r]
        filled = [c for c in cols if row[c] != ""]
        b = cols[filled[0]][1]
        block.append(b)
        for c in filled:
            _, _, item, arm = cols[c]
            arm_of[item].append(ARMS.index(arm) + 1)
            share_of[item].append(int(float(row[c])))
    out["block"] = block
    for i in ITEMS:
        out[f"tweet_item{i}"] = i  # which of the party's eight posts this answer is about
        out[f"arm_item{i}"] = arm_of[i]
        out[f"share_item{i}"] = share_of[i]
    out["vote_2019"] = party
    out["age"] = pd.to_numeric(d["age"]).astype(int)
    out["gender"] = d["gender"]
    out["education"] = d["education"].map(EDUCATION_QSF)
    out["political_orientation"] = d["politicalOrientation"].astype(int)
    out["ideology"] = out["political_orientation"].map(ideology)
    assert out.notna().all().all()
    return out


def prep() -> pd.DataFrame:
    check_wide()
    check_rmd()
    published_items()
    out = coded_frame()
    check_long()
    return out


# ---------------------------------------------------------------------------
# MATERIALS: every fact the recipe needs from the author's files, read from them
# ---------------------------------------------------------------------------

TweetCell = tuple[str, int, str, str]  # (party, item, arm, source)


def _empty_tweets() -> dict[TweetCell, dict[str, str | None]]:
    return {
        (party, item, arm, source): {"file": None, "text_in_image": None, "description": None}
        for party, item, arm, source in itertools.product(PARTIES, ITEMS, ARMS, SOURCES)
    }


def _empty_materials() -> dict[str, Any]:
    return {
        "source_text": {(party, source): None for party in PARTIES for source in SOURCES},
        "tweets": _empty_tweets(),
        "sharing_question": {"general": None, "official": None},
        "scale_labels": None,
    }


class MaterialsMissingError(RuntimeError):
    """The author's materials are not on disk; no recipe can be written."""


def missing_materials(materials: dict[str, Any] | None = None) -> list[str]:
    """Every entry of MATERIALS still None (or empty), as a readable path."""
    m = MATERIALS if materials is None else materials
    out: list[str] = []

    def walk(node: Any, path: str) -> None:
        if isinstance(node, dict):
            if not node:
                out.append(path)
            for k, v in node.items():
                walk(v, f"{path}[{k!r}]")
        elif node is None or node == "" or node == []:
            out.append(path)

    for key in ("source_text", "tweets", "sharing_question", "scale_labels"):
        walk(m.get(key), key)
    labels = m.get("scale_labels")
    if labels is not None and len(labels) != 6:
        out.append("scale_labels (must be six labels, codes 1..6)")
    return out


def require_materials(materials: dict[str, Any] | None = None) -> None:
    gaps = missing_materials(materials)
    if gaps:
        shown = "\n  ".join(gaps[:12])
        more = f"\n  ... and {len(gaps) - 12} more" if len(gaps) > 12 else ""
        raise MaterialsMissingError(
            f"{TRACKER_ID}: {len(gaps)} entries of MATERIALS are missing (the author's files "
            f"in {AUTHOR.relative_to(REPO)} and --fetch):\n  {shown}{more}"
        )


LEAD = "You were then shown this post:"  # OURS (docstring, WORDS)
CAPTION = re.compile(r"(\d+) (Conservative|Labour) voters believe this statement is misleading\.")


def intro_text(party: str, source: str) -> tuple[str, list[str]]:
    """The intro page, word-for-word, each picture quoted and marked; and its image ids."""
    key_of = {g: k for k, g in INTRO_GRAPHIC.items() if k == "count" or k.endswith(source)}
    lines, images = [], []
    for kind, x in intro_parts(party, source):
        if kind == "text":
            lines.append(x)
        else:
            key = key_of[x]
            lines.append(f'"{INTRO_WORDS[key]}" <image>')
            images.append(intro_image_id(key))
    assert images == [intro_image_id("count"), intro_image_id(f"tag_{source}")], images
    red = f"This Misleading count reflects ONLY responses by other {party} voters."
    assert (red in lines) == (source == "ingroup"), (party, source)
    return "\n\n".join(lines), images


def post_caption(party: str, item: int, arm: str, source: str) -> str | None:
    if source != "ingroup" or arm not in ("high", "low"):
        return None
    cap = caption(party, item, arm)
    assert cap is not None
    m = CAPTION.fullmatch(cap)
    assert m and m.group(2) == party, cap
    assert int(m.group(1)) == SHOWN_COUNT[party][arm][item - 1], (party, item, arm, cap)
    return cap


def _load_materials() -> dict[str, Any]:
    for party in PARTIES:
        check_flow(party)
    files = fielded_files()
    m = _empty_materials()
    for party, source in m["source_text"]:
        m["source_text"][(party, source)] = intro_text(party, source)[0]
    for party, item, arm, source in m["tweets"]:
        m["tweets"][(party, item, arm, source)] = {
            "file": str(files[(party, item, arm)].relative_to(STIMULI)),
            "text_in_image": text_in_image(party, item, arm),
            "description": description(arm),
        }
    m["sharing_question"] = {
        "general": sharing_question("control"),
        "official": sharing_question("official"),
    }
    m["scale_labels"] = list(SCALE_LABELS)
    return m


def _materials_on_disk() -> bool:
    return all(p.exists() for p in QSF.values()) and STIMULI.exists() and GRAPHICS.exists()


MATERIALS: dict[str, Any] = _load_materials() if _materials_on_disk() else _empty_materials()


# ---------------------------------------------------------------------------
# The recipe
# ---------------------------------------------------------------------------

FACTOR_LEVEL = {
    "source": {"ingroup": "tagged by in-group", "anyone": "tagged by anyone"},
    "label": {
        "high": "high Misleading count",
        "low": "low Misleading count",
        "official": "official Twitter Misleading tag",
        "control": "none",
    },
}
PERSONA_MAP = {
    "age": "age",
    "gender": "gender",
    "education": "education",
    "ideology": "ideology",
    "vote_2019": "vote_2019",
}
TITLE = (
    "The Misleading count (UK): Labour and Conservative voters rate how likely they would be "
    "to share eight posts by their own party's politicians, shown as Tweets with a high or low "
    "crowd-sourced Misleading count, Twitter's official Misleading tag, or nothing; the count "
    "explained as other voters of their party or as people in general (Prolific)"
)
LICENCE = (
    "OSF dmxbt sets no licence (checked 18 Dec 2026; rich, 9 Nov 2026: a missing licence does "
    "not block a private build). The fielded .qsf files and the post pictures were sent by the "
    "corresponding author, Clara Pretus, with permission to use them (18 Dec 2026; "
    "data/catalog/image_contacts.json, pretus). Used privately for model training, never "
    "redistributed."
)


# Study-level assignment variables: post 1's, as every within-subject recipe names its first
# item's; each outcome names its own post's (condition_vars), in the same order.
SOURCE_VARS = ["party", "source", "tweet_item1", "arm_item1"]


def condition_num(cell: TweetCell) -> int:
    party, item, arm, source = cell
    return ((PARTIES.index(party) * 2 + SOURCES.index(source)) * 8 + (item - 1)) * 4 + ARMS.index(
        arm
    )


def arm_images(cell: TweetCell) -> list[str]:
    party, item, arm, source = cell
    return [*intro_text(party, source)[1], image_id(party, item, arm)]


def arm_text(cell: TweetCell) -> str:
    party, item, arm, source = cell
    tweet = MATERIALS["tweets"][cell]
    parts = [
        MATERIALS["source_text"][(party, source)],
        LEAD,
        f'"{tweet["text_in_image"]}" <image>',
    ]
    cap = post_caption(party, item, arm, source)
    if cap:
        parts.append(cap)
    return "\n\n".join(parts)


def arms() -> list[dict[str, Any]]:
    general = MATERIALS["sharing_question"]["general"]
    official = MATERIALS["sharing_question"]["official"]
    out = []
    for cell in sorted(MATERIALS["tweets"], key=condition_num):
        party, item, arm, source = cell
        a: dict[str, Any] = {
            "raw_values": dict(
                zip(
                    SOURCE_VARS,
                    (
                        PARTIES.index(party) + 1,
                        SOURCES.index(source) + 1,
                        item,
                        ARMS.index(arm) + 1,
                    ),
                    strict=True,
                )
            ),
            "condition_num": condition_num(cell),
            "factors": {
                "source": FACTOR_LEVEL["source"][source],
                "label": FACTOR_LEVEL["label"][arm],
                "post": f"{party} post {item}",
            },
            "text": arm_text(cell),
            "images": arm_images(cell),
        }
        if arm == "official" and official != general:  # this arm answers only its post's item
            a["items"] = {item - 1: {"outcome_question": official}}
        out.append(a)
    return out


def outcomes() -> list[dict[str, Any]]:
    labels = MATERIALS["scale_labels"]
    return [
        {
            "var": f"share_item{i}",
            "task_num": i - 1,
            "question": MATERIALS["sharing_question"]["general"],
            "scale": {"min": 1, "max": 6, "min_label": labels[0], "max_label": labels[-1]},
            "condition_vars": ["party", "source", f"tweet_item{i}", f"arm_item{i}"],
        }
        for i in ITEMS
    ]


def recipe() -> dict[str, Any]:
    require_materials()
    gaps = published_discrepancies()
    if len(gaps) != PUBLISHED_DISCREPANCY_COUNT:
        raise MaterialsMissingError(
            f"the pictures' words differ from the published table in {len(gaps)} places, not "
            f"the {PUBLISHED_DISCREPANCY_COUNT} recorded; read each before building:\n  "
            + "\n  ".join(gaps)
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": TITLE,
        "data_file": DATA_FILE,
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": f"GENERATED by scripts/gen_IMG203.py; its docstring follows.\n\n{__doc__}",
        "condition": {
            "source_vars": SOURCE_VARS,
            "factors": ["source", "label", "post"],
            "arms": arms(),
        },
        "outcomes": outcomes(),
        "response_recode": {k: k for k in sorted(ANSWERS)},
        "missing_codes": [],
        "persona_map": PERSONA_MAP,
        "persona_missing": {},
    }


def render() -> str:
    return yaml.safe_dump(recipe(), sort_keys=False, allow_unicode=True, width=100)


# ---------------------------------------------------------------------------
# Image catalogue
# ---------------------------------------------------------------------------

PERMISSION = (
    "OSF dmxbt sets no licence. Sent by the corresponding author, Clara Pretus, with permission "
    "to use it (18 Dec 2026; data/catalog/image_contacts.json, pretus). Not redistributed."
)


def catalogue_entries() -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    for (party, item, arm), path in fielded_files().items():
        g = post_graphic(party, item, arm)
        tags = sorted(
            v["tag"] for (_, _, i, a), v in post_pages(party).items() if (i, a) == (item, arm)
        )
        out[image_id(party, item, arm)] = {
            "file": str(path.relative_to(REPO / "data")),
            "sha256": _sha(path),
            "source": f"The author's stimuli.zip (Clara Pretus, 18 Dec 2026), "
            f"{path.relative_to(STIMULI)}: byte-identical (sha256) to the Qualtrics graphic {g} "
            f"that the fielded {QSF[party].name} shows in {' and '.join(tags)}, fetched from "
            f"{QUALTRICS}{g} on 18 Dec 2026.",
            "licence": PERMISSION,
            "text_in_image": text_in_image(party, item, arm),
            "description": description(arm),
        }
    for key, g in INTRO_GRAPHIC.items():
        path = graphic_file(g)
        pages = [INTRO_BLOCK[s] for s in SOURCES if key == "count" or key.endswith(s)]
        out[intro_image_id(key)] = {
            "file": str(path.relative_to(REPO / "data")),
            "sha256": _sha(path),
            "source": f"{QUALTRICS}{g}, fetched 18 Dec 2026: the graphic both fielded .qsf files "
            f"show on the intro page{'s' if len(pages) > 1 else ''} "
            f"{' and '.join(repr(p) for p in pages)} ({_png_size(path)[0]}x{_png_size(path)[1]}).",
            "licence": PERMISSION.replace("Sent by", "Part of the survey sent by"),
            "text_in_image": INTRO_WORDS[key],
            "description": INTRO_DESCRIPTION[key],
        }
    return out


def write_catalogue() -> None:
    current = json.loads(CATALOG.read_text())
    current.update(catalogue_entries())
    CATALOG.write_text(json.dumps(current, indent=2, ensure_ascii=False))


def catalogue_matches() -> bool:
    current = json.loads(CATALOG.read_text())
    return all(current.get(k) == v for k, v in catalogue_entries().items())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--fetch", action="store_true", help="fetch the survey's graphics")
    ap.add_argument("--ocr", action="store_true", help="re-read every picture (macOS)")
    ap.add_argument("--catalogue", action="store_true", help="write images.json entries")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(CODED, index=False)
        print(f"wrote {CODED.relative_to(REPO)}")
        return 0
    if args.fetch:
        fetch()
        return 0
    if args.ocr:
        run_ocr()
        problems = ocr_problems()
        print("\n".join(problems) or f"OCR agrees with all {len(catalogued_pictures())} pictures")
        return 1 if problems else 0
    if args.catalogue:
        write_catalogue()
        print(f"updated {CATALOG.relative_to(REPO)} ({len(catalogue_entries())} entries)")
        return 0
    try:
        text = render()
    except MaterialsMissingError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    if args.check:
        bad = [] if RECIPE.exists() and RECIPE.read_text() == text else [RECIPE]
        if not catalogue_matches():
            bad.append(CATALOG)
        for p in bad:
            print(f"DIFFERS: {p.relative_to(REPO)}")
        return 1 if bad else 0
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
