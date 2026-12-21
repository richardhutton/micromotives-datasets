"""The osf_2rtqn recipes (moral deliberation and sharing known fake news, UK Studies 1a and
1b) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- each condition shows its headline's picture once, its arm's words and nothing of another
  arm's, and (Study 1a) every headline shown before it in the fixed order;
- the loop index to headline mapping is confirmed from the people's own free-text reasons,
  which the generator never reads;
- the pictures the deposit holds are byte-identical to the served ones they stand for;
- the answer key: the authors' cleaned long files ("Study 1a/1b data for R ANON.txt", what
  their models are fitted to) reproduced row for row from the BUILT rows, and the counts their
  rendered analysis prints, written out here.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_2rtqn.py"
RAW = REPO / "data" / "raw" / "osf_2rtqn"
RECIPE = {s: REPO / "recipes" / "images" / f"osf_2rtqn_study{s}.yaml" for s in ("1a", "1b")}
BUILT = {
    s: REPO / "data" / "processed" / "images" / f"osf_2rtqn_study{s}.parquet" for s in ("1a", "1b")
}
DTA = {s: RAW / f"Study {s} anonymized raw data.dta" for s in ("1a", "1b")}
R_FILE = {s: RAW / f"Study {s} data for R ANON.txt" for s in ("1a", "1b")}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_2rtqn", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


needs_raw = pytest.mark.skipif(not DTA["1b"].exists(), reason="osf_2rtqn not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and DTA["1b"].exists()),
    reason="osf_2rtqn not built",
)

# Written out here, not taken from the generator: the 22 headlines in loop order (1a shows
# the first 11), and a word or phrase each one's subject brings into people's reasons.
HEADLINES = {
    "apple": "airpod|apple",
    "nestle": "nestl|coca|aquifer|aquifier|brazil",
    "amazon": "amazon|drone|white house|bomb",
    "facebook": "facebook|rothschild|world war|new world",
    "fisherprice": "fisher|toy|bong|toker",
    "battleroyale": "fortnite|battle|royale",
    "hm": "h&m|h and m|racist|clothing|ethnic",
    "heineken": "heineken|toddler|beer",
    "loreal": "oreal|monkey|cosmetic",
    "mcdonalds": "mcdonald|horse|meat",
    "nutella": "nutella|carcino|spread",
    "oreo": "oreo|templar|freemason",
    "snapchat": "snapchat|lens|facial",
    "starbucks": "starbucks|straw",
    "tiktok": "tik ?tok|contact details",
    "uber": "uber|kidnap|tampa",
    "united": "united|slap",
    "dyson": "dyson|vacuum|emasculat|boston",
    "isis": "isis|daesh|whatsapp|interschool",
    "nike": "nike|jordan",
    "anchor": "anchor|butter|hiv|dairy",
    "netflix": "netflix|account",
}
ORDER = list(HEADLINES)
ARM = {"boring": "interest", "uneth": "ethics", "control": "none"}

# The rendered analysis (analyses-and-results-for-all-studies-2024-12-11.html): "Number of
# obs", "groups: id", and table(condUneth) / table(condiCat) (condiCat 1 boring, 2 control,
# 3 uneth: Stata's encode, alphabetical).
PRINTED = {
    "1a": {"obs": 1098, "people": 105, "per_arm": {"interest": 605, "ethics": 493}},
    "1b": {
        "obs": 3326,
        "people": 311,
        "per_arm": {"interest": 1157, "none": 1144, "ethics": 1025},
    },
}


@pytest.fixture(scope="module")
def gen() -> Any:
    return _gen()


def _rows(study: str) -> pd.DataFrame:
    d = pd.read_parquet(BUILT[study])
    d["rid"] = d["participant_id"].str.split(":").str[-1]
    d["headline"] = d["factors"].map(lambda f: f["headline"])
    d["deliberation"] = d["factors"].map(lambda f: f["deliberation"])
    d["item"] = d["headline"].map(lambda h: ORDER.index(h) + 1)
    return d


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue(gen: Any) -> None:
    for p, text in gen.outputs().items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


@needs_raw
def test_loop_index_is_the_headline_people_wrote_about(gen: Any) -> None:
    """Independent of the qsf: in each loop index's reasons, its own headline's subject is the
    one mentioned most often."""
    for study, n in (("1a", 11), ("1b", 22)):
        df = pd.read_stata(DTA[study], convert_categoricals=False)
        for k in range(1, n + 1):
            text = (df[f"reason1{k}"].fillna("") + " " + df[f"reason2{k}"].fillna("")).str.lower()
            hits = {h: int(text.str.contains(kw).sum()) for h, kw in HEADLINES.items()}
            best = max(hits, key=lambda h: hits[h])
            assert best == ORDER[k - 1], (study, k, hits)
            assert hits[best] >= 2 * sorted(hits.values())[-2], (study, k, hits)
        assert [gen.loop(study)[k][0] for k in range(1, n + 1)] == ORDER[:n]


@needs_raw
def test_each_condition_shows_its_headline_and_its_arms_words(gen: Any) -> None:
    for study, n_arms, n in (("1a", 2, 11), ("1b", 3, 22)):
        arms = load(RECIPE[study]).condition.arms
        assert len(arms) == n_arms * n
        for arm in arms:
            name, delib = arm.factors["headline"], arm.factors["deliberation"]
            (image,) = arm.images
            assert image == f"osf_2rtqn_{name}"
            assert arm.text.count("<image>") == 1
            caption = gen.CAPTION[name]
            assert f"below it:\n{caption}\n\n<image>" in arm.text
            assert ("ethical or unethical" in arm.text) == (delib == "ethics")
            assert ("How unethical would it be" in arm.text) == (delib == "ethics")
            assert ("interesting or boring" in arm.text) == (delib == "interest")
            assert ("How boring would it be" in arm.text) == (delib == "interest")
            assert ("On the same page" in arm.text) == (delib != "none")
            assert "please move the slider" not in arm.text
            assert arm.text.startswith("In a moment, you'll rate some fake news headlines")
            k = ORDER.index(name) + 1
            earlier = [gen.CAPTION[h] for h in ORDER[: k - 1]]
            if study == "1a" and k > 1:
                after = arm.text.split('Twitter)?":\n', 1)[1]
                block = after.split("\n\nYou were then shown this")[0]
                assert block.split("\n") == earlier
            else:
                assert "these headlines, one per page" not in arm.text
            later = [gen.CAPTION[h] for h in ORDER[k:]]
            assert not any(c in arm.text for c in later)


@needs_raw
def test_deposit_pictures_are_the_served_ones(gen: Any) -> None:
    def sha(p: Path) -> str:
        return hashlib.sha256(p.read_bytes()).hexdigest()

    cat = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    for name in ORDER:
        entry = cat[f"osf_2rtqn_{name}"]
        assert sha(REPO / "data" / entry["file"]) == entry["sha256"]
        assert entry["text_in_image"].endswith(gen.CAPTION[name])
    pairs = {
        "study 1a fake news apple.jpeg": "apple",
        "study 1b fake news amazon.jpeg": "amazon",
        "study 1a fake news h&m.jpeg": "hm",
        "study 1b fake news anchor.jpeg": "anchor",
        "study 1a fake news nutella.jpeg": "nutella",
        "study 1b fake news dyson.jpeg": "dyson",
    }
    for f, name in pairs.items():
        assert sha(RAW / "deposit_pictures" / f) == cat[f"osf_2rtqn_{name}"]["sha256"], f


@needs_built
@pytest.mark.parametrize("study", ["1a", "1b"])
def test_answer_key_authors_long_file(study: str) -> None:
    rows = _rows(study)
    r = pd.read_csv(R_FILE[study], sep="|")
    printed = PRINTED[study]
    assert len(r) == printed["obs"] == len(rows)
    assert r["responseid"].nunique() == printed["people"] == rows["rid"].nunique()
    got = sorted(zip(rows["rid"].astype(str), rows["item"], rows["response_num"], strict=True))
    want = sorted(
        zip(r["responseid"].astype(str), r["item"], r["share"].astype(float), strict=True)
    )
    assert got == want
    assert rows["deliberation"].value_counts().to_dict() == printed["per_arm"]
    # each person's arm is the authors' coding of them
    if study == "1a":
        arm = r.groupby("responseid")["condUneth"].first().map({1: "ethics", 0: "interest"})
    else:
        arm = (
            r.groupby("responseid")["condiCat"].first().map({1: "interest", 2: "none", 3: "ethics"})
        )
    mine = rows.groupby("rid")["deliberation"].first()
    assert {str(k): v for k, v in mine.items()} == {str(k): v for k, v in arm.items()}


@needs_built
@pytest.mark.parametrize("study", ["1a", "1b"])
def test_persona_is_the_persons_own(study: str) -> None:
    rows = _rows(study)
    df = pd.read_stata(DTA[study], convert_categoricals=False).set_index("responseid")
    p = rows.drop_duplicates("rid").set_index("rid")["persona"].map(json.loads)
    raw = df.loc[p.index]
    g = p.map(lambda x: x["gender"])
    want = raw["male"].map({0: "Female", 1: "Male", 2: "Non-binary"})
    assert (g.fillna("-") == want.fillna("-")).all()
    a = p.map(lambda x: x["age"])
    keep = raw["age"].notna() & (raw["age"] != 0)
    assert (a[keep] == raw["age"][keep].astype(int)).all()
    assert a[~keep].isna().all()
    assert (raw["age"] == 0).sum() == (1 if study == "1a" else 0)
    if study == "1a":
        ev = p.map(lambda x: x["extra"].get("shares_news_headlines"))
        labels = {1: "Yes - regularly", 5: "Yes - rarely", 6: "No - never"}
        assert (ev.fillna("-") == raw["evershare"].map(labels).fillna("-")).all()
    else:
        assert p.map(lambda x: x["extra"] == {}).all()
