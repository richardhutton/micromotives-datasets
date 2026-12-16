#!/usr/bin/env python3
"""PREPARED, NOT BUILDABLE YET. The Misleading count, UK Experiment 2 (tracker IMG203):
Labour and Conservative voters rate how likely they would be to share eight partisan posts
made to look like Tweets, each shown with a high or low Misleading count beside its Like
count, with Twitter's official Misleading tag, or with nothing; half were told the count was
how many fellow party voters had tagged the post, half how many users of any kind had.

    uv run python scripts/gen_IMG203.py --prep    # check the deposit and write the coded file
    uv run python scripts/gen_IMG203.py           # write the recipe (REFUSES: materials awaited)
    uv run python scripts/gen_IMG203.py --check   # exit 1 if the recipe differs (REFUSES too)

Pretus C, Javeed AM, Hughes D, Hackenburg K, Tsakiris M, Vilarroya O, Van Bavel JJ, "The
Misleading count: an identity-based intervention to counter partisan misinformation
sharing", Phil. Trans. R. Soc. B 379 (2024) 20230040, doi:10.1098/rstb.2023.0040; preprint
PsyArXiv 7j26y. Data and code: https://osf.io/dmxbt/ (fetched into data/raw/osf_dmxbt/,
gitignored): Study{1,2,3}_{long,wide}.Rda, DataAnalysis.Rmd, Manuscript_Preprint.pdf,
SupplementaryMaterial.pdf (the preprint's supplement) and rstb20230040_si_001.docx (the
journal's supplement; the same tables, numbered differently). Experiment 2's preregistration
is https://osf.io/nmwvs (not fetched). Only Experiment 2 (UK) is built here; Experiments 1 and
3 are US samples.

WHY THIS CANNOT BE BUILT YET. The rows' conditions are pictures of Tweets, and the deposit
holds none of them: no image, no .qsf, no screenshot of the survey. The corresponding author
has agreed to send her materials (tracker IMG203, 16 Dec 2026). Until they arrive, every word
of the condition and the question is unknown, so `MATERIALS` below is empty and `recipe()`
raises `MaterialsMissingError` naming every missing entry. Nothing here guesses a tweet's text,
layout, handle, count wording or question wording. --prep works now and codes the deposit.

AWAITED FROM THE AUTHOR, and where each item plugs in (all in `MATERIALS`):
  1. `source_text[(party, "ingroup")]`, `source_text[(party, "anyone")]`: the words that
     told each half of the sample what the Misleading count meant ("fellow Labour/Conservative voters" against
     "anyone", per the paper; the fielded words are unknown and may differ by party, which is
     why the key is (party, source)). Rendered once at the head of every row's condition, since
     it was shown before the posts. If it was shown on every post instead, the arm text
     changes shape, not the plug-in point.
  2. `tweets[(party, item, arm, source)]`: for every one of 2 x 8 x 4 x 2 = 128 cells,
     `file` (the author's picture, which `--catalogue` will copy into data/raw/osf_dmxbt/images
     and enter in data/catalog/images.json once written), `text_in_image` (every word printed
     on it, word-for-word, " / " between blocks, read from the picture) and `description`
     (OURS, written from the picture, checked like any condition text). If her files show
     the pictures do not differ between the two source conditions, the same file is named
     under both keys; whether the control and official-tag pictures differ by source is
     itself unknown.
  3. `sharing_question["general"]`: the question under the high-count, low-count and control
     posts. The supplement quotes "If you were to see the above post on social media, how
     likely would you be to share it?" (`SUPPLEMENT_SHARING_QUESTION`, kept for cross-checking
     only: CLAUDE.md, the fielded questionnaire is the authority).
  4. `sharing_question["official"]`: the question under the official-tag posts. The paper says
     the tag prevents sharing, so participants were asked how likely they would be to share
     "through other means (e.g., taking a screenshot)"; its words are unknown. If it equals
     the general question, put the same string; the recipe then omits the override.
  5. `scale_labels`: the six answer labels, code 1 to 6. The supplement names only the ends,
     1 "Extremely unlikely" and 6 "Extremely likely" (`SUPPLEMENT_SCALE_ENDS`, cross-check).
Ideally also the .qsf, which would settle 1-5 at once and say (a) whether political
orientation, social media use and identity fusion were asked before the posts (see PERSONA),
(b) the political orientation scale's end labels, and (c) whether the order of the posts
was recorded (it is not in the deposit; the paper says the posts "were presented in a
randomized order").

DESIGN (Study2_wide.Rda; every count asserted in `check_wide`):
  - 804 people, `group` "Conservative voters" 402 / "Labour voters" 402 (the sampling frame:
    Prolific, voted for that party in the 2017 and 2019 general elections; supplement,
    Participants).
  - Between subjects, `condition`: "ingroup" 410 ("tagged by in-group") / "control" 394
    ("tagged by anyone"); by party 207/195 Conservative, 203/199 Labour.
  - Within subjects: all eight of the party's posts, two in each of four arms (high Misleading
    count, 80% of the Like count; low, 20%; the official Twitter Misleading tag; no
    intervention). Which posts took which arm rotates over four Latin-square blocks
    (`LATIN_SQUARE`), recorded only through WHICH 8 of the 64 answer columns a person filled:
    `item{1-8}_{high|low|officia|control}_{block1-4}` for the in-group condition and
    `..._gral{1-4}` for the anyone condition (two columns are spelled
    `item1_official_gral3` and `item5_official_gral3`).
    Every person filled exactly the eight columns of one block, in their own source
    condition (asserted). Block Ns: block1-4 101/102/105/102, gral1-4 99/98/98/99.
  - Answers 1-6, all 804 x 8 present. Study2_long.Rda's `sharing` is each arm's mean of the
    two posts; asserted equal to the wide file, so the two files agree on who saw what.
  - The order the eight posts were shown in is not recorded.

THE POSTS (cross-check only, never the condition). The journal supplement's Table S3 ("List
of items used in the social media posts in Experiment 2"; Table S6 in the preprint's
supplement) prints each party's eight posts: user, tweet content, retweets, quote tweets,
likes and the low/high Misleading counts. `published_items()` parses it from the .docx. The
authors' DataAnalysis.Rmd also hard-codes the Study 2 likes and Misleading counts per item
(`RMD_COUNTS`, asserted against the Rmd's text). They DISAGREE, and only the pictures can
settle which was shown:
  - the Rmd's likes run 462, 361, 311, 682, 994, 541, 693, 436 for both parties (one vector),
    low = 20% and high = 80% of each;
  - the published Conservative table matches the Rmd except item 5 (1.2k likes, 240 / 960,
    against 994, 199 / 795);
  - the published Labour table's counts differ at items 4-7: item 4 repeats item 1's
    figures, item 5 item 3's, and items 6 and 7 carry the Conservative table's items 4 and 5
    (71/32/682 and 92/67/1.2k), as if the column were shifted;
  - the supplement's text says both parties' posts carried "the exact same number of likes,
    retweets, and the same Misleading count", which the Rmd satisfies and the published
    Labour table does not.
`published_vs_rmd()` lists these; the test pins the list so a re-fetched file that changes it
is noticed. Once the pictures arrive, each `text_in_image` is compared with the published
tweet content (`published_discrepancies`), and any difference is reported, not resolved here.

PERSONA (coded now; the persona map waits on the recipe):
  - `vote_2019` from `group`: "Conservative voters" -> "Conservative", "Labour voters" ->
    "Labour". Pre-treatment by construction (Prolific screening). DEFECT IN THE DEPOSIT:
    `partyAffiliation` runs opposite to `group` (Conservative voters: 26 Conservative, 338
    Labour, 38 Other; Labour voters: 342, 4, 56). `group` is right: its mean ages (47.5,
    38.3) and political orientation means (6.55 right of centre, 3.24 left) are the
    supplement's Table S1 by party, and the posts each group rated are its own party's
    (the Rmd's per-group analysis). partyAffiliation is never read.
  - `age` (numeric, 18-87; Table S1's range), `gender` ("Male", "Female", "Other"),
    `education` (six labels, word-for-word; a crosswalk scheme in
    data/catalog/persona_crosswalk_education.json is still to be written, not done here).
  - `political_orientation` (1-10, no labels in the deposit): coded but NOT mapped, because
    its end labels and whether it was asked before the posts are unknown (awaiting the .qsf).
  - NOT coded: TwitterUse/FacebookUse/InstagramUse (codes 1-5 with no labels), identity fusion
    and sacred values (attitude measures whose position in the survey is unknown).

INDEPENDENT REFERENCE (tests/test_gen_IMG203.py, from the CODED file, since no row can be
built): the journal supplement's Table S7 (Table S4 in the preprint's supplement) rows for
Experiment 2: (a) each arm against control, (b) by source condition, (c) by party, estimates,
t and df of the authors' lmer models on per-person arm means; Cohen's d for (a); and Table S1
for Experiment 2 (Ns, age, gender, higher education, political orientation by party).

Jev (scripts/recipe_prep.py) was not run: paid, and the deposit answers its questions (the
assignment is the filled block; the persona columns are the demographics above).
"""

from __future__ import annotations

import argparse
import io
import itertools
import re
import shutil
import subprocess
import sys
import zipfile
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
DATA_FILE = f"{STUDY_ID}_{EXPERIMENT}.csv"
CODED = RAW / DATA_FILE
RECIPE = REPO / "recipes" / "images" / f"{STUDY_ID}_{EXPERIMENT}.yaml"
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
# Latin square, read off the wide file's column names (asserted in check_wide): in block k,
# which two posts carried each arm. Identical for the in-group (block) and anyone (gral) sets.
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
# the Rmd's text in check_rmd. Cross-check only: the pictures are the authority.
RMD_COUNTS = {
    "likes": (462, 361, 311, 682, 994, 541, 693, 436),
    "low": (92, 72, 62, 136, 199, 108, 139, 87),
    "high": (370, 289, 249, 545, 795, 433, 554, 349),
}

# What the supplement says about the outcome. Cross-check only.
SUPPLEMENT_SHARING_QUESTION = (
    "If you were to see the above post on social media, how likely would you be to share it?"
)
SUPPLEMENT_SCALE_ENDS = ("Extremely unlikely", "Extremely likely")

# ===========================================================================
# AWAITED FROM THE AUTHOR. Every None below is a fact only her materials can supply. Do not
# fill any entry from the paper, the supplement or a guess: recipe() refuses to run until
# all of them are filled from her files, and the docstring says what goes where.
# ===========================================================================

TweetCell = tuple[str, int, str, str]  # (party, item, arm, source)


def _empty_tweets() -> dict[TweetCell, dict[str, str | None]]:
    return {
        (party, item, arm, source): {"file": None, "text_in_image": None, "description": None}
        for party, item, arm, source in itertools.product(PARTIES, ITEMS, ARMS, SOURCES)
    }


MATERIALS: dict[str, Any] = {
    # 1. What each half was told the Misleading count meant, word-for-word, per party.
    "source_text": {(party, source): None for party in PARTIES for source in SOURCES},
    # 2. One picture per (party, item, arm, source): her file name, its printed words, and
    #    OUR description written from it.
    "tweets": _empty_tweets(),
    # 3-4. The sharing question, word-for-word: under count and control posts, and under
    #      official-tag posts.
    "sharing_question": {"general": None, "official": None},
    # 5. The six answer labels, codes 1..6.
    "scale_labels": None,
}

# ===========================================================================


class MaterialsMissingError(RuntimeError):
    """The author's materials have not been entered; no recipe can be written."""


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
            f"{TRACKER_ID}: {len(gaps)} entries of MATERIALS are still awaited from the "
            f"author (see the docstring, AWAITED FROM THE AUTHOR):\n  {shown}{more}"
        )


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


def published_discrepancies(materials: dict[str, Any] | None = None) -> list[str]:
    """Once pictures are transcribed: each cell whose printed words do not contain the
    published user and tweet content. Reported, never resolved here."""
    m = MATERIALS if materials is None else materials
    out = []
    for cell, entry in m["tweets"].items():
        text = entry.get("text_in_image")
        if text is None:
            continue
        party, item, _, _ = cell
        pub = published_items()[(party, item)]
        t = typography(text)
        for field in ("user", "content"):
            if typography(pub[field]) not in t:
                out.append(f"{cell}: published {field} {pub[field]!r} not in the picture's words")
    return out


# ---------------------------------------------------------------------------
# The coded file
# ---------------------------------------------------------------------------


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
    out["education"] = d["education"]
    out["political_orientation"] = d["politicalOrientation"].astype(int)  # NOT mapped yet
    return out


def prep() -> pd.DataFrame:
    check_wide()
    check_rmd()
    published_items()
    out = coded_frame()
    check_long()
    return out


# ---------------------------------------------------------------------------
# The recipe: refuses until MATERIALS is filled from the author's files
# ---------------------------------------------------------------------------

LEAD = "The post shown:"  # OURS, as in the other image recipes
FACTOR_LEVEL = {
    "source": {"ingroup": "tagged by in-group", "anyone": "tagged by anyone"},
    "label": {
        "high": "high Misleading count",
        "low": "low Misleading count",
        "official": "official Twitter Misleading tag",
        "control": "none",
    },
}
PERSONA_MAP = {"vote_2019": "vote_2019", "age": "age", "gender": "gender", "education": "education"}


def condition_num(cell: TweetCell) -> int:
    party, item, arm, source = cell
    return ((PARTIES.index(party) * 2 + SOURCES.index(source)) * 8 + (item - 1)) * 4 + ARMS.index(
        arm
    )


def image_id(cell: TweetCell) -> str:
    party, item, arm, source = cell
    return f"{STUDY_ID}_{party.lower()}{item}_{arm}_{source}"


def arm_text(cell: TweetCell) -> str:
    party, _, _, source = cell
    tweet = MATERIALS["tweets"][cell]
    intro = MATERIALS["source_text"][(party, source)]
    return f'{intro}\n\n{LEAD} "{tweet["text_in_image"]}" <image>'


def arms() -> list[dict[str, Any]]:
    general = MATERIALS["sharing_question"]["general"]
    official = MATERIALS["sharing_question"]["official"]
    out = []
    for cell in sorted(MATERIALS["tweets"], key=condition_num):
        party, item, arm, source = cell
        a: dict[str, Any] = {
            "raw_values": {
                "party": PARTIES.index(party) + 1,
                "source": SOURCES.index(source) + 1,
                "tweet": item,
                "arm": ARMS.index(arm) + 1,
            },
            "condition_num": condition_num(cell),
            "factors": {
                "source": FACTOR_LEVEL["source"][source],
                "label": FACTOR_LEVEL["label"][arm],
                "post": f"{party} post {item}",
            },
            "text": arm_text(cell),
            "images": [image_id(cell)],
        }
        if arm == "official" and official != general:
            a["outcome_question"] = official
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
    if gaps:
        raise MaterialsMissingError(
            "the pictures' words differ from the published table; settle each with the "
            "author or record the ruling before building:\n  " + "\n  ".join(gaps)
        )
    return {
        "study_id": STUDY_ID,
        "source": "osf",
        "experiment": EXPERIMENT,
        "title": None,  # written with the build, from what the pictures show
        "data_file": DATA_FILE,
        "licence": None,  # to be recorded from the OSF project and the author's permission
        "comparable_to_socsci210": False,
        "participant_id_var": "participant_id",
        "notes": None,  # written with the build
        "condition": {
            "source_vars": ["party", "source", "tweet", "arm"],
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
    r = recipe()
    for key in ("title", "licence", "notes"):
        if r[key] is None:
            raise MaterialsMissingError(f"recipe field {key!r} is still to be written")
    return yaml.safe_dump(r, sort_keys=False, allow_unicode=True, width=100)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="check the deposit and code the data")
    ap.add_argument("--check", action="store_true", help="exit 1 if the recipe differs")
    args = ap.parse_args()
    if args.prep:
        prep().to_csv(CODED, index=False)
        print(f"wrote {CODED.relative_to(REPO)}")
        return 0
    try:
        text = render()
    except MaterialsMissingError as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 2
    if args.check:
        same = RECIPE.exists() and RECIPE.read_text() == text
        print(("matches " if same else "DIFFERS ") + RECIPE.name)
        return 0 if same else 1
    RECIPE.write_text(text)
    print(f"wrote {RECIPE.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
