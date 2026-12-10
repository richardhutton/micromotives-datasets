#!/usr/bin/env python3
"""Write recipes/manylabs2_*.yaml: two Slate 2 effects from Many Labs 2 (2 recipes).

Klein RA, Vianello M, Hasselman F, et al. (2018), "Many Labs 2: Investigating Variation in
Replicability Across Samples and Settings", Advances in Methods and Practices in
Psychological Science 1(4):443-490, doi:10.1177/2515245918810225. OSF project 8cd4r
(https://osf.io/8cd4r/), CC0 1.0 Universal on the project and on its Codebooks and Study
Files (iumfx), Data and Results (fanre) and Materials (3r9tm) components, read from the OSF
API on 10 Dec 2026. Collected 2014-2015; each person took one slate of about 13 effects in a
random order. Slate 2 is ML2_S2.csv, 8,042 people at 69 sites.

Every judgement is here, in code, so the recipes can be re-derived and reviewed.

WHAT IS BUILT. Two Slate 2 effects, one recipe each, study_id "manylabs2":
- tversky (KeyTable Tversky.1, export tags tver1.1 / tver2.1): Tversky & Kahneman (1981),
  "drive 20 minutes to save". You are buying a ceramic vase and a wall hanging; the wall
  hanging is cheaper at the other branch, 20 minutes' drive away. Between people, the
  saving is on the cheap item (vase $250, wall hanging $30 -> $20; tver2.1, the KeyTable's
  "Cheap") or on the expensive one (vase $30, wall hanging $250 -> $240; tver1.1,
  "Expensive"). "Would you make the trip to the other store?", Yes / No.
- hsee (Hsee.1, hsee1.1 / hsee2.1): Hsee (1998), "less is better". A friend's goodbye gift,
  a $90 wool scarf from a $10-$100 range (hsee1.1, "Scarf") or a $110 wool coat from a
  $100-$1,000 range (hsee2.1, "Coat"). "How generous do you think your friend was?", 0
  (not generous at all) to 6 (extremely generous).

THE ASSIGNMENT. Each arm is its own Qualtrics block holding the one question (and a page
timer); a BlockRandomizer (SubSet 1 of 2) chose the block (the .qsf survey flow, asserted
for the US version). The merged file has no clean assignment column: the display-order
columns (DO.BR.FL_18, DO.BR.FL_24) carry other studies' block names at most sites, because
the flow ids differ between site versions. So the arm is derived from which of the two
answer columns is filled, as the KeyTable's own study.vars do, and nobody in the file has
both filled (asserted). A person with neither filled has no row: whether they skipped a
question or never reached it, there is no answer to keep.

WHICH SITES. Language == "English" only, 5,719 of 8,042 people, 38 sites (sources) in 23
data files. Every English site is kept, each with its OWN version's wording, because
English sites outside the US localised the currency and amounts. The deposit ships only
the US version ("ML2 Slate 2 Qualtrics File.qsf"); the per-site versions are in OSF iumfx's
"Qualtrics (.qsf) Files.zip" (https://osf.io/download/4w83k/), whose README names
ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf as the standard version, identical to the deposit's
file for these questions (asserted). Each person's version is read from the data's `.id`
(the site's data file name), mapped to its .qsf by QSF_OF below (asserted complete):
- tversky has EIGHT wordings: US dollars (the US, UK, Canadian, Australian and New Zealand
  versions; the UK versions print "$"), UAE dirhams, Indian rupees, Malaysian ringgit
  (RM), euros (the Netherlands English version), naira, rand and shilingi. The localised
  amounts are not conversions of $30/$250 (India: Rs. 1,000 / 7,500, saving Rs. 125 or
  500); each row prints its own version's amounts, word-for-word.
- hsee has SEVEN: the UAE version kept dollars here.
NO TVERSKY ANSWERS IN INDIA. The four Indian sites (amity, amityon, isb, mturk_india; 758
people) have no tver answer at all, in either arm, though their .qsf files hold both blocks
in the survey flow; the deposit does not say why, and the published global N (7,228) is
every tver answer in the file, so the authors had none from India either. The rupee
wording therefore has no rows and no arm in the tversky recipe (asserted: none answered),
and tversky keeps 34 sites, hsee all 38.
One recipe per effect, with two factors: the randomised one (discount_on, gift) and
`currency`, the site version's wording, which is NOT randomised (it goes with the site).
QC rule 5 then sees each factor change the text. Arm codes in the derived file are ours.

THE QUESTIONS. Each block is one question: the scenario and the question in one text.
The scenario is the condition and the closing question is the outcome, both word-for-word
(asserted to end the text). hsee's first sentence, identical in all seven wordings
(asserted), is the shared context. tversky has no shared sentence: its first sentence
already carries the prices. Choices and codes from each .qsf: tversky 1 = "Yes, I would go
to the other branch.", 2 = "No, I would not go to the other branch." (choice ids; the US
version's RecodeValues are the identity, the others have none); hsee's seven buttons carry
RecodeValues 0-6, the end labels "not generous at all" (0) and "extremely generous" (6),
the same in every version (asserted). Typography normalised (HTML stripped, entities,
non-breaking spaces such as South Africa's "2 700 rand"); "€" kept as the source prints it.
No words added.

EXCLUSIONS. The KeyTable's rule for both analyses is study.cases.include = "X > 0" on the
answer. For tversky (codes 1, 2) it removes nothing beyond blanks. For hsee, on a 0-6 scale,
it also removes every real "0 = not generous at all" answer (9 scarf and 36 coat answers
across all sites, which is exactly why the published Ns are 3,850 and 3,796 where the file
holds 3,859 and 3,832). Those are genuine answers, so the rows KEEP them; the test applies
the KeyTable's rule to the built rows and asserts the published numbers, and asserts the
exact count the rule removes. No other exclusion: the published global Ns equal every
non-blank answer in the file (checked by the test).

PERSONA. Sex only ("What is your sex?": Male, Female, Other; "Prefer not to answer" and
blanks left empty), labels from each version's .qsf, identical in all 23 English versions
with choice ids 1-4 (asserted). Age, education and ethnicity are not in the public data;
absent stays absent. The site's country (`Country`) is NOT mapped: it is where the session
ran, not a fact anyone reported about themselves (MTurk India, a UAE university with many
expatriate students), the persona schema has no field for it, and CONVENTIONS ("Background")
puts where a survey ran in the background record, which is one sentence per recipe and
cannot vary by site. Kept in the derived file (`site`, `country`, `version`) for tracing;
the currency a row prints already carries the version. Also not mapped, though in the
file: the MacArthur ladder (`seslad`) and the other individual-difference measures, which
the brief did not ask for. Participant ids are the Qualtrics ResponseID, namespaced by the
pipeline ("manylabs2:R_..."); the same person appears in both recipes, as they took both.

JEV. scripts/recipe_prep.py was NOT run: it makes paid API calls, which this build's brief
did not allow. Its four questions are answered mechanically here: the assignment is the
filled answer column (asserted exclusive), the persona is the one demographic in the file,
the only non-answer label is "Prefer not to answer" (sex code 4), and the questions carry
no directives.

    uv run python scripts/gen_manylabs2.py --prep   # code the data
    uv run python scripts/gen_manylabs2.py          # write the recipes
    uv run python scripts/gen_manylabs2.py --check  # exit 1 if any recipe differs
"""

from __future__ import annotations

import argparse
import html
import json
import re
import zipfile
from functools import cache
from pathlib import Path
from typing import Any

import pandas as pd
import yaml

REPO = Path(__file__).resolve().parents[1]
STUDY = "manylabs2"
RAW = REPO / "data" / "raw" / STUDY
DATA_S2 = RAW / "ML2_S2.csv"
QSF_US = RAW / "ML2 Slate 2 Qualtrics File.qsf"
QSF_DIR = RAW / "qsf_zip"
QSF_ZIP = QSF_DIR / "Qualtrics (.qsf) Files.zip"
OSF_ZIP = RAW / "OSFdata.zip"
RECIPES = REPO / "recipes"
LICENCE = (
    "CC0 1.0 Universal, stated on OSF project 8cd4r and on its Codebooks and Study Files "
    "(iumfx), Data and Results (fanre) and Materials (3r9tm) components, read from the OSF "
    "API on 10 Dec 2026."
)
PAPER = (
    'Klein RA, Vianello M, Hasselman F, et al. (2018), "Many Labs 2: Investigating '
    'Variation in Replicability Across Samples and Settings", Advances in Methods and '
    "Practices in Psychological Science 1(4):443-490, doi:10.1177/2515245918810225. OSF "
    "project 8cd4r (https://osf.io/8cd4r/)."
)

N_SLATE2 = 8042
N_ENGLISH = 5719

# The site's data file (the merged file's `.id`) -> the .qsf it ran, from the zip.
QSF_OF = {
    "ML2_Slate2_USEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY_nunziato_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_nunziato_r.qsf",
    "ML2_Slate2_USEng_mTurk_JC_r.csv": "ML2_Slate2_US-Eng_mTurk_JC_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__brooklyn_cuny_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_brooklyn_cuny_r.qsf"
    ),
    "ML2_Slate2_USEng_Inlab_DEPLOY__georgefox_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_georgefox_r.qsf"
    ),
    "ML2_Slate2_USEng_Inlab_DEPLOY__queensland2_r.csv": (
        "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_queensland2_r.qsf"
    ),
    "ML2_Slate2_USEng_DEPLOY__hawaiion_r.csv": "ML2_Slate2_US-Eng_DEPLOY_-_hawaiion_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__Hearing_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_-_Hearing_r.qsf",
    "ML2_Slate2_USEng_Inlab_DEPLOY__jmu_r.csv": "ML2_Slate2_US-Eng_In-lab_DEPLOY_--_jmu_r.qsf",
    "ML2_Slate2_UKEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_UK-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_UKEng_Inlab_DEPLOY__salford_r.csv": "ML2_Slate2_UK-Eng_In-lab_DEPLOY_-_salford_r.qsf",
    "ML2_Slate2_CanadaEng_online_DEPLOY__carleton_r.csv": (
        "ML2_Slate2_Canada-Eng_online_DEPLOY_-_carleton_r.qsf"
    ),
    "ML2_Slate2_AustraliaEng_online_DEPLOY__unsw_r.csv": (
        "ML2_Slate2_Australia-Eng_online_DEPLOY_-_unsw_r.qsf"
    ),
    "ML2_Slate2_New_ZealandEng_online_DEPLOY__vuw_r.csv": (
        "ML2_Slate2_New_Zealand-Eng_online_DEPLOY_-_vuw_r.qsf"
    ),
    "ML2_Slate2_EngUAE_r.csv": "ML2_Slate2_Eng-UAE_r.qsf",
    "ML2_Slate2_IndiaEng_MTurk_r.csv": "ML2_Slate2_India-Eng_MTurk_r.qsf",
    "ML2_Slate2_IndiaEng_Inlab_DEPLOY__Amity_r.csv": "ML2_Slate2_India-Eng_In-lab_DEPLOY_-_Amity_r.qsf",
    "ML2_Slate2_IndiaEng_Inlab_DEPLOY__isb_r.csv": "ML2_Slate2_India-Eng_In-lab_DEPLOY_-_isb_r.qsf",
    "ML2_Slate2_MalaysiaEng_Inlab_r.csv": "ML2_Slate2_Malaysia-Eng_In-lab_r.qsf",
    "ML2_Slate2_NetherlandsEng_Inlab_r.csv": "ML2_Slate2_Netherlands-Eng_In-lab_r.qsf",
    "ML2_Slate2_NigeriaEng_Inlab_r.csv": "ML2_Slate2_Nigeria-Eng_In-lab_r.qsf",
    "ML2_Slate2_South_AfricaEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_South_Africa-Eng_In-lab_DEPLOY_r.qsf",
    "ML2_Slate2_TanzaniaEng_Inlab_DEPLOY_r.csv": "ML2_Slate2_Tanzania-Eng_In-lab_DEPLOY_r.qsf",
}
STANDARD_QSF = "ML2_Slate2_US-Eng_In-lab_DEPLOY_r.qsf"

# Currency of each version's wording, by the word or sign it prints (checked against the
# text in `wordings`: every version's text must contain its marker, and no other's).
CURRENCY_MARK = {
    "dollars": "$",
    "dirhams": "dirhams",
    "rupees": "Rs.",
    "ringgit": "RM",
    "euros": "€",
    "naira": "naira",
    "rand": "rand",
    "shilingi": "shilingi",
}

# Wordings nobody at an English site answered: no arm is declared for them (asserted).
NOT_ANSWERED = {"tversky": {"rupees"}, "hsee": set()}

SEX = {1: "Male", 2: "Female", 3: "Other"}  # 4 "Prefer not to answer" -> empty
SEX_CHOICES = ("Male", "Female", "Other", "Prefer not to answer")


# ---------------------------------------------------------------------------
# The effects
# ---------------------------------------------------------------------------

EFFECTS: dict[str, dict[str, Any]] = {
    "tversky": {
        "factor": "discount_on",
        # level -> export tag; order = condition order (the KeyTable's Cheap, Expensive)
        "arms": {"cheap_item": "tver2.1", "expensive_item": "tver1.1"},
        "question": "Would you make the trip to the other store?",
        "choices": (
            "Yes, I would go to the other branch.",
            "No, I would not go to the other branch.",
        ),
        "codes": (1, 2),
        "shared": None,
        "keytable": "Tversky.1",
        "title": (
            "Drive 20 minutes to save on a vase and wall hanging purchase: the saving on the "
            "cheap item or the expensive one; make the trip? (Many Labs 2, Tversky & "
            "Kahneman 1981)"
        ),
    },
    "hsee": {
        "factor": "gift",
        "arms": {"scarf": "hsee1.1", "coat": "hsee2.1"},
        "question": "How generous do you think your friend was?",
        "choices": ("not generous at all", "1", "2", "3", "4", "5", "extremely generous"),
        "codes": (0, 1, 2, 3, 4, 5, 6),
        "shared": (
            "Imagine you are about to leave the country and have received a goodbye gift "
            "from a friend."
        ),
        "keytable": "Hsee.1",
        "title": (
            "A friend's goodbye gift: a pricey wool scarf from a cheap range or a cheap wool "
            "coat from a pricey range; how generous was the friend? (Many Labs 2, Hsee 1998)"
        ),
    },
}

# The standard US wording, transcribed by hand from the deposit's .qsf, to catch a parser
# that reads the wrong question or mangles the text (asserted equal to the parse).
US_TEXT = {
    "tver2.1": (
        "Imagine that you are about to purchase a ceramic vase for $250, and a wall hanging "
        "for $30. The salesman informs you that the wall hanging you wish to buy is on sale "
        "for $20 at the other branch of the store, located 20 minutes drive away."
    ),
    "tver1.1": (
        "Imagine that you are about to purchase a ceramic vase for $30, and a wall hanging "
        "for $250. The salesman informs you that the wall hanging you wish to buy is on sale "
        "for $240 at the other branch of the store, located 20 minutes drive away."
    ),
    "hsee1.1": (
        "Imagine you are about to leave the country and have received a goodbye gift from a "
        "friend. It is a wool scarf, from a nearby department store. The store carries a "
        "variety of wool scarves. The worst costs $10 and the best costs $100. The one your "
        "friend bought you costs $90."
    ),
    "hsee2.1": (
        "Imagine you are about to leave the country and have received a goodbye gift from a "
        "friend. It is a wool coat, from a nearby department store. The store carries a "
        "variety of wool coats. The worst costs $100 and the best costs $1,000. The one your "
        "friend bought you costs $110."
    ),
}


# ---------------------------------------------------------------------------
# The instrument
# ---------------------------------------------------------------------------

_TYPO = {"\xa0": " ", "’": "'", "‘": "'", "“": '"', "”": '"'}


def norm(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    for a, b in _TYPO.items():
        text = text.replace(a, b)
    return re.sub(r"\s+", " ", text).strip()


def extract_qsfs() -> None:
    """Unpack the English Slate 2 versions from OSF iumfx's zip, beside it."""
    with zipfile.ZipFile(QSF_ZIP) as z:
        for name in QSF_OF.values():
            if not (QSF_DIR / name).exists():
                z.extract(name, QSF_DIR)


@cache
def questions(qsf: str) -> dict[str, dict[str, Any]]:
    """Export tag -> payload, for the questions these recipes read."""
    path = QSF_US if qsf == "deposit" else QSF_DIR / qsf
    survey = json.loads(path.read_text())
    out = {}
    for el in survey["SurveyElements"]:
        if el.get("Element") != "SQ":
            continue
        p = el["Payload"]
        tag = p.get("DataExportTag")
        if tag in US_TEXT or tag == "sex":
            assert tag not in out, (qsf, tag)
            out[tag] = p
    assert set(out) == {*US_TEXT, "sex"}, (qsf, sorted(out))
    return out


def choices(p: dict[str, Any]) -> list[tuple[int, str]]:
    """(recorded code, label) in screen order: RecodeValues where present, else the id."""
    recode = p.get("RecodeValues") or {}
    return [
        (int(recode.get(k, k)), norm(p["Choices"][k]["Display"]))
        for k in (p.get("ChoiceOrder") or p["Choices"])
    ]


def scenario(qsf: str, tag: str, effect: str) -> str:
    """The scenario on one version's screen: the question text without its closing question."""
    text = norm(questions(qsf)[tag]["QuestionText"])
    q = EFFECTS[effect]["question"]
    assert text.endswith(" " + q), (qsf, tag, text)
    return text[: -len(q)].strip()


def check_instrument(effect: str) -> None:
    """What every version's screen offered agrees with what the recipe says it did."""
    e = EFFECTS[effect]
    for qsf in [*sorted(set(QSF_OF.values())), "deposit"]:
        for tag in e["arms"].values():
            got = choices(questions(qsf)[tag])
            labels = [lab for _, lab in got]
            codes = tuple(c for c, _ in got)
            assert codes == e["codes"], (qsf, tag, codes)
            if effect == "tversky":
                assert tuple(labels) == e["choices"], (qsf, tag, labels)
            else:  # the end buttons print "<label> 0" and "<label> 6"
                want = [f"{e['choices'][0]} 0", *e["choices"][1:-1], f"{e['choices'][-1]} 6"]
                assert labels == want, (qsf, tag, labels)
        sex = choices(questions(qsf)["sex"])
        assert norm(questions(qsf)["sex"]["QuestionText"]) == "What is your sex?"
        assert sex == list(enumerate(SEX_CHOICES, 1)), (qsf, sex)
    for tag in e["arms"].values():
        # The parse of the standard version is the hand transcription, and the deposit's
        # own .qsf is the standard version for these questions.
        assert scenario(STANDARD_QSF, tag, effect) == US_TEXT[tag], tag
        assert scenario("deposit", tag, effect) == US_TEXT[tag], tag


def check_flow() -> None:
    """The deposit's .qsf: each arm is its own block, one drawn of the two."""
    survey = json.loads(QSF_US.read_text())
    els = survey["SurveyElements"]
    qid = {
        e["Payload"]["QuestionID"]: e["Payload"].get("DataExportTag")
        for e in els
        if e.get("Element") == "SQ"
    }
    blocks = next(e for e in els if e.get("Element") == "BL")["Payload"]
    blocks = blocks.values() if isinstance(blocks, dict) else blocks
    block_of = {}
    for b in blocks:
        tags = [
            qid.get(x.get("QuestionID"))
            for x in b.get("BlockElements", [])
            if x.get("Type") == "Question"
        ]
        for tag in US_TEXT:
            if tag in tags:
                assert tags == [
                    tag,
                    tag.split(".")[0] + (".1t" if tag.startswith("hsee") else ".t"),
                ]
                block_of[tag] = b["ID"]
    flow = next(e for e in els if e.get("Element") == "FL")["Payload"]

    found: list[set[str]] = []

    def walk(node: dict[str, Any]) -> None:
        if node.get("Type") == "BlockRandomizer":
            kids = {c.get("ID") for c in node.get("Flow", [])}
            for effect in EFFECTS.values():
                want = {block_of[t] for t in effect["arms"].values()}
                if kids == want:
                    assert int(node["SubSet"]) == 1
                    found.append(want)
        for c in node.get("Flow", []):
            walk(c)

    walk(flow)
    assert len(found) == 2, found


@cache
def wordings(effect: str) -> dict[str, dict[str, str]]:
    """currency -> {level: scenario}, over the English versions; each version's wording
    must be one of these and carry exactly one currency's marker."""
    e = EFFECTS[effect]
    out: dict[str, dict[str, str]] = {}
    for qsf in sorted(set(QSF_OF.values())):
        texts = {lvl: scenario(qsf, tag, effect) for lvl, tag in e["arms"].items()}
        cur = currency_of_texts(texts)
        assert out.get(cur, texts) == texts, (effect, qsf, cur)
        out[cur] = texts
    if e["shared"]:
        for texts in out.values():
            for t in texts.values():
                assert t.startswith(e["shared"] + " "), t
    return {c: out[c] for c in CURRENCY_MARK if c in out}


def currency_of_texts(texts: dict[str, str]) -> str:
    hits = {c for c, mark in CURRENCY_MARK.items() if all(mark in t for t in texts.values())}
    assert len(hits) == 1, (hits, texts)
    return hits.pop()


def version_currency(effect: str, qsf: str) -> str:
    e = EFFECTS[effect]
    return currency_of_texts({lvl: scenario(qsf, tag, effect) for lvl, tag in e["arms"].items()})


def built_wordings(effect: str) -> dict[str, dict[str, str]]:
    """The wordings that have rows: every one but NOT_ANSWERED's."""
    return {c: t for c, t in wordings(effect).items() if c not in NOT_ANSWERED[effect]}


def arm_code(effect: str, currency: str, level: str) -> int:
    """Our code: 1.. in (currency, level) order."""
    curs = list(built_wordings(effect))
    levels = list(EFFECTS[effect]["arms"])
    return curs.index(currency) * len(levels) + levels.index(level) + 1


# ---------------------------------------------------------------------------
# The data
# ---------------------------------------------------------------------------

READ = ["ResponseID", ".id", "source", "Country", "Language", "sex", *US_TEXT]


def read_s2() -> pd.DataFrame:
    df = pd.read_csv(DATA_S2, usecols=READ, low_memory=False)
    assert len(df) == N_SLATE2 and df["ResponseID"].is_unique
    return df


def english(df: pd.DataFrame) -> pd.DataFrame:
    en = df[df["Language"] == "English"].copy()
    assert len(en) == N_ENGLISH
    assert set(en[".id"]) == set(QSF_OF), sorted(set(en[".id"]) ^ set(QSF_OF))
    # No non-English site ran an English version.
    assert not set(df.loc[df["Language"] != "English", ".id"]) & set(QSF_OF)
    return en


def prep(effect: str) -> pd.DataFrame:
    """The coded file for one effect: one row per English-site person who answered it."""
    extract_qsfs()
    check_instrument(effect)
    check_flow()
    e = EFFECTS[effect]
    en = english(read_s2())
    tags = list(e["arms"].values())
    both = en[tags].notna().all(axis=1)
    assert not both.any(), int(both.sum())
    out = []
    for _, r in en.iterrows():
        filled = [(lvl, tag) for lvl, tag in e["arms"].items() if pd.notna(r[tag])]
        if not filled:
            continue
        (level, tag) = filled[0]
        value = r[tag]
        assert float(value).is_integer() and int(value) in e["codes"], (r["ResponseID"], value)
        qsf = QSF_OF[r[".id"]]
        cur = version_currency(effect, qsf)
        assert cur not in NOT_ANSWERED[effect], (r["ResponseID"], qsf)
        sex = r["sex"]
        assert pd.isna(sex) or int(sex) in (1, 2, 3, 4)
        out.append(
            {
                "pid": r["ResponseID"],
                "arm": arm_code(effect, cur, level),
                "response": int(value),
                "sex": SEX.get(int(sex), "") if pd.notna(sex) else "",
                "site": r["source"],
                "country": r["Country"],
                "version": qsf,
                "currency": cur,
                e["factor"]: level,
            }
        )
    coded = pd.DataFrame(out)
    assert set(coded["currency"]) == set(built_wordings(effect)), set(coded["currency"])
    assert coded["pid"].is_unique
    return coded


def data_file(effect: str) -> str:
    return f"{STUDY}_{effect}.csv"


# ---------------------------------------------------------------------------
# The recipes
# ---------------------------------------------------------------------------


def arms(effect: str) -> list[dict[str, Any]]:
    e = EFFECTS[effect]
    out = []
    for cur, texts in built_wordings(effect).items():
        for level, text in texts.items():
            if e["shared"]:
                text = text[len(e["shared"]) :].strip()
            code = arm_code(effect, cur, level)
            out.append(
                {
                    "raw_values": {"arm": code},
                    "condition_num": code - 1,
                    "factors": {e["factor"]: level, "currency": cur},
                    "text": text,
                }
            )
    return out


def sites_line(effect: str) -> str:
    """Which sites carry which wording, for the notes."""
    by_cur: dict[str, list[str]] = {}
    df = english(read_s2())
    for dfile, qsf in QSF_OF.items():
        cur = version_currency(effect, qsf)
        if cur in NOT_ANSWERED[effect]:
            continue
        by_cur.setdefault(cur, []).extend(sorted(set(df.loc[df[".id"] == dfile, "source"])))
    parts = [f"{cur}: {', '.join(sorted(set(s)))}" for cur, s in by_cur.items()]
    return "; ".join(sorted(parts, key=lambda p: list(CURRENCY_MARK).index(p.split(":")[0])))


NOTES = {
    "tversky": """\
Between people, the $10 saving at the other branch (20 minutes' drive away) is on the cheap
item (vase $250, wall hanging $30 on sale for $20; tver2.1, the KeyTable's "Cheap") or on the
expensive one (vase $30, wall hanging $250 on sale for $240; tver1.1, "Expensive"). The scenario
is the condition and "Would you make the trip to the other store?" the outcome, both
word-for-word from the one question text; 1 = "Yes, I would go to the other branch.", 2 = "No, I
would not go to the other branch.", as the .qsf records them. Eight wordings: English sites
outside the US localised the prices (the UK versions kept dollars), so `currency` is a second
factor, set by the site, not randomised, and every row prints its own site's amounts. The
four Indian sites (rupees; 758 people) have no tver answer in the deposit, in either arm, so
the rupee wording has no arm here; the published analysis has none from India either.""",
    "hsee": """\
Between people, the friend's goodbye gift is a $90 wool scarf from a $10-$100 range (hsee1.1,
"Scarf") or a $110 wool coat from a $100-$1,000 range (hsee2.1, "Coat"). The scenario is the
condition (its first sentence, the same in every wording, the shared context) and "How
generous do you think your friend was?" the outcome; 0 = not generous at all to 6 = extremely
generous, as the .qsf records them. Seven wordings: English sites outside the US localised the
prices (the UK and UAE versions kept dollars here), so `currency` is a second factor, set by the
site, not randomised. The KeyTable's inclusion rule ("X > 0") drops every genuine 0 answer from
the published analysis; these rows keep them, and the test reproduces the published numbers by
applying the rule to the built rows.""",
}


def notes(effect: str) -> str:
    coded = pd.read_csv(RAW / data_file(effect))
    return (
        f"{PAPER}\n\nGENERATED by scripts/gen_manylabs2.py; every judgement is in its "
        f"docstring. Slate 2 (2014-2015; each person took about 13 effects in a random "
        f"order). {len(coded):,} people at the English-language sites answered this one "
        f"(5,719 of 8,042 Slate 2 participants were at English-language sites).\n\n"
        f"{' '.join(NOTES[effect].split())}\n\nWording from each site's own fielded .qsf (OSF iumfx, "
        f'"Qualtrics (.qsf) Files.zip"; the deposit\'s .qsf is the standard US version), the '
        f"version read from the data file each person's row came from. Typography normalised; "
        f"no words added. The arm is derived from which of the two answer columns is filled "
        f"(nobody has both). Sites kept, by wording: {sites_line(effect)}. Dropped: every "
        f"non-English site (2,323 people), whose instrument is not in English.\n\nPersona: sex "
        f'only, the .qsf\'s labels ("Prefer not to answer" left empty). Age, education and '
        f"ethnicity are not in the public data. The site's country is not mapped: it is where "
        f"the session ran, not something the person reported."
    )


def recipe(effect: str) -> dict[str, Any]:
    e = EFFECTS[effect]
    if effect == "tversky":
        scale: dict[str, Any] = {
            "min": 1,
            "max": 2,
            "min_label": e["choices"][0],
            "max_label": e["choices"][1],
        }
    else:
        scale = {"min": 0, "max": 6, "min_label": e["choices"][0], "max_label": e["choices"][-1]}
    condition: dict[str, Any] = {
        "source_vars": ["arm"],
        "factors": [e["factor"], "currency"],
        "considered_and_rejected": {
            "site": (
                "The ML2 site (the data's `source`). Not randomised; its only effect on the "
                "screen is the version's wording, carried by the `currency` factor."
            ),
            "country": (
                "The country the site was in (the data's `Country`): where the session ran, "
                "not a randomised factor and not a persona attribute anyone reported."
            ),
        },
    }
    if e["shared"]:
        condition["shared_context"] = e["shared"]
    condition["arms"] = arms(effect)
    return {
        "study_id": STUDY,
        "source": "osf",
        "experiment": effect,
        "title": e["title"],
        "data_file": data_file(effect),
        "licence": LICENCE,
        "comparable_to_socsci210": False,
        "participant_id_var": "pid",
        "notes": notes(effect),
        "condition": condition,
        "outcomes": [{"var": "response", "task_num": 0, "question": e["question"], "scale": scale}],
        "response_recode": {c: c for c in e["codes"]},
        "missing_codes": [],
        "persona_map": {"sex": "sex"},
    }


def render(effect: str) -> str:
    return yaml.safe_dump(recipe(effect), sort_keys=False, allow_unicode=True, width=100)


def recipe_path(effect: str) -> Path:
    return RECIPES / f"{STUDY}_{effect}.yaml"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--prep", action="store_true", help="(re)write the coded .csv files")
    ap.add_argument("--check", action="store_true", help="exit 1 if any recipe differs")
    args = ap.parse_args()
    if args.prep:
        for effect in EFFECTS:
            prep(effect).to_csv(RAW / data_file(effect), index=False)
            print(f"wrote {(RAW / data_file(effect)).relative_to(REPO)}")
        return 0
    bad = 0
    for effect in EFFECTS:
        text = render(effect)
        path = recipe_path(effect)
        if args.check:
            same = path.exists() and path.read_text() == text
            print(f"{path.name}: {'matches' if same else 'DIFFERS from'} generator")
            bad += not same
        else:
            path.write_text(text)
            print(f"wrote {path.relative_to(REPO)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
