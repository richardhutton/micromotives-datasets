"""The Misleading count, UK Experiment 2 (IMG203, osf_dmxbt).

- the generator refuses to write a recipe while any of the author's materials is missing,
  and the guard is shown to fail in both directions (it raises with one gap left, and passes
  once every entry is filled with test strings, which never leave this file);
- the recipe and the image catalogue are what the generator derives from the two fielded
  .qsf files and the author's pictures; every post graphic the surveys show is byte-identical
  to exactly one of her PNGs (Labour post 8 is her `_8b` set); every word typed from a
  picture is found on it by OCR, and the OCR check is shown to catch a changed word and a
  dropped sentence;
- the counts printed on the pictures are the authors' Rmd vectors, for both parties; the
  journal supplement's Table S3 differs from the pictures, and where is pinned;
- the coded file is what --prep derives, and its design is the deposit's: Ns by party and
  source condition, the Latin-square blocks, two posts per arm per person, answers 1-6;
- the BUILT ROWS give back every answer of the coded file in its own post and arm, and the
  paper's own numbers are reproduced from both the coded file and the built rows: the
  supplement's Table S7 (preprint Table S4) rows for Experiment 2 (effect of each arm, by
  source condition, by party: estimate, t and df of the authors' lmer models; Cohen's d) and
  Table S1 for Experiment 2. Like any coefficient check, these see the assignment and the
  answers, never the condition text (ledger: EFXNLX); the text is checked against the
  instrument by the tests above.

Tests needing the gitignored deposit, the author's files, the coded file or the build skip
without them.
"""

from __future__ import annotations

import copy
import importlib.util
import itertools
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_IMG203.py"
BUILT = REPO / "data" / "processed" / "images" / "osf_dmxbt_exp2_uk.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_IMG203", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.WIDE_RDA.exists(), reason="osf_dmxbt not downloaded")
needs_coded = pytest.mark.skipif(not gen.CODED.exists(), reason="run gen_IMG203.py --prep")
needs_materials = pytest.mark.skipif(
    bool(gen.missing_materials()), reason="IMG203: author's materials or graphics not on disk"
)
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="build osf_dmxbt_exp2_uk first")

# Written out here, not read from the generator.
ARM_CODE = {"high": 1, "low": 2, "official": 3, "control": 4}
PARTY_CODE = {"Conservative": 1, "Labour": 2}
SOURCE_CODE = {"ingroup": 1, "anyone": 2}
LABEL_ARM = {
    "high Misleading count": "high",
    "low Misleading count": "low",
    "official Twitter Misleading tag": "official",
    "none": "control",
}
SOURCE_LEVEL = {"tagged by in-group": "ingroup", "tagged by anyone": "anyone"}
INTRO_ANYONE = (
    "We would like to introduce you to a Twitter feature that allows you to flag Twitter posts "
    "as misleading.\n\nYou will be able to see how many people have flagged the post as "
    'Misleading next to the Retweets and Likes, as shown below:\n\n"108 Retweets 21 Quote '
    'Tweets 2.6K Likes 782 Misleading" <image>\n\nThis new feature is different from the '
    'Misleading labels added by Twitter, which look like this:\n\n"Misleading / Learn why '
    "health officials consider COVID-19 vaccines safe for most people. / Find out more / This "
    "Tweet can't be replied to, shared or liked.\" <image>\n\nNext, we will show you a series "
    "of posts on social media. We are interested in knowing how likely you would be to share "
    "each of them."
)


@pytest.fixture(scope="module")
def coded() -> pd.DataFrame:
    return pd.read_csv(gen.CODED, dtype={"participant_id": str})


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    d = pd.read_parquet(BUILT)
    d["pid"] = d["participant_id"].str.split(":").str[-1]
    d["arm"] = d["factors"].map(lambda f: LABEL_ARM[f["label"]])
    d["source"] = d["factors"].map(lambda f: SOURCE_LEVEL[f["source"]])
    d["party"] = d["factors"].map(lambda f: f["post"].split(" post ")[0])
    d["post"] = d["factors"].map(lambda f: int(f["post"].split(" post ")[1]))
    d["answer"] = d["response"].astype(int)
    assert (d["answer"].astype(str) == d["response"]).all()
    return d


def arm_means(coded: pd.DataFrame) -> pd.DataFrame:
    """Per person, the mean answer over the two posts in each arm (the authors' `sharing`)."""
    out = {}
    for arm, code in ARM_CODE.items():
        vals = np.zeros(len(coded))
        for i in range(1, 9):
            hit = (coded[f"arm_item{i}"] == code).to_numpy()
            vals += np.where(hit, coded[f"share_item{i}"].to_numpy(dtype=float), 0.0)
        out[arm] = vals / 2
    m = pd.DataFrame(out, index=coded["participant_id"])
    m["party"] = coded["party"].to_numpy()
    m["source"] = coded["source"].to_numpy()
    return m


def row_arm_means(rows: pd.DataFrame) -> pd.DataFrame:
    """The same, from the built rows alone: each row's arm, party and source from its factors."""
    m = rows.pivot_table(index="pid", columns="arm", values="answer", aggfunc="mean")
    who = rows.drop_duplicates("pid").set_index("pid")
    m["party"] = who["party"].map(PARTY_CODE).reindex(m.index)
    m["source"] = who["source"].map(SOURCE_CODE).reindex(m.index)
    return m


# ---------------------------------------------------------------------------
# The guard: no recipe without the author's materials
# ---------------------------------------------------------------------------


def _filled() -> dict[str, Any]:
    """Every MATERIALS entry filled with a test marker string. Never written anywhere."""
    m = gen._empty_materials()
    m["source_text"] = dict.fromkeys(m["source_text"], "TEST")
    m["tweets"] = {
        k: {"file": "TEST.png", "text_in_image": "TEST", "description": "TEST"} for k in m["tweets"]
    }
    m["sharing_question"] = {"general": "TEST", "official": "TEST"}
    m["scale_labels"] = ["T1", "T2", "T3", "T4", "T5", "T6"]
    return m


def test_materials_cover_the_whole_design() -> None:
    assert len(gen.MATERIALS["tweets"]) == 2 * 8 * 4 * 2
    assert set(gen.MATERIALS["source_text"]) == {(p, s) for p in PARTY_CODE for s in SOURCE_CODE}
    nums = {gen.condition_num(c) for c in gen.MATERIALS["tweets"]}
    assert nums == set(range(128))
    assert len({gen.image_id(p, i, a) for p, i, a, _ in gen.MATERIALS["tweets"]}) == 64


def test_empty_materials_are_all_missing() -> None:
    # 4 source texts + 128 x 3 picture fields + 2 questions + the scale
    assert len(gen.missing_materials(gen._empty_materials())) == 4 + 128 * 3 + 2 + 1


@pytest.mark.skipif(not gen.missing_materials(), reason="materials are on disk")
def test_recipe_refuses_while_materials_missing() -> None:
    with pytest.raises(gen.MaterialsMissingError):
        gen.recipe()


def test_guard_passes_only_when_everything_is_filled() -> None:
    full = _filled()
    assert gen.missing_materials(full) == []
    gen.require_materials(full)
    for mutate in (
        lambda m: m["source_text"].__setitem__(("Labour", "anyone"), None),
        lambda m: m["tweets"][("Conservative", 8, "control", "anyone")].__setitem__(
            "text_in_image", ""
        ),
        lambda m: m["sharing_question"].__setitem__("official", None),
        lambda m: m.__setitem__("scale_labels", ["only", "five", "labels", "are", "here"]),
        lambda m: m.__setitem__("tweets", {}),
    ):
        broken = copy.deepcopy(full)
        mutate(broken)
        assert gen.missing_materials(broken), mutate
        with pytest.raises(gen.MaterialsMissingError):
            gen.require_materials(broken)


# ---------------------------------------------------------------------------
# The instrument, the pictures and the recipe
# ---------------------------------------------------------------------------


@needs_materials
@needs_raw
def test_recipe_and_catalogue_match_generator() -> None:
    assert gen.RECIPE.exists() and gen.RECIPE.read_text() == gen.render()
    assert gen.catalogue_matches()


@needs_materials
def test_each_post_graphic_is_one_of_the_authors_pictures() -> None:
    files = gen.fielded_files()
    assert len(files) == 64 and len(set(files.values())) == 64
    for (party, item, arm), path in files.items():
        prefix = {"Conservative": "Con", "Labour": "Lab"}[party]
        word = {"high": "High", "low": "Low", "official": "Official", "control": "Ctr"}[arm]
        tail = "8b" if (party, item) == ("Labour", 8) else str(item)
        assert path.name == f"{prefix}_{word}_{tail}.png"
    # The same graphic in both conditions and every block; the in-group line only on counts.
    for party in PARTY_CODE:
        pages = gen.post_pages(party)
        assert len(pages) == 64
        for (source, _, item, arm), page in pages.items():
            assert page["graphic"] == gen.post_graphic(party, item, arm)
            assert (page["caption"] is not None) == (source == "ingroup" and arm in ("high", "low"))


@needs_materials
def test_picture_words_are_on_the_pictures() -> None:
    assert gen.ocr_problems() == []


@needs_materials
def test_ocr_check_catches_a_changed_word_and_a_dropped_sentence(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    key = ("Labour", 6)
    name, handle, body, *rest = gen.POSTS[key]
    for wrong in (
        body.replace("receive", "received"),  # the supplement's word, not the picture's
        body.split(" UK ")[0] + " UK.",  # most of the post dropped
    ):
        monkeypatch.setitem(gen.POSTS, key, (name, handle, wrong, *rest))
        assert any("labour6" in p for p in gen.ocr_problems()), wrong
    monkeypatch.setitem(gen.SHOWN_COUNT["Conservative"], "high", (371, *gen.RMD_COUNTS["high"][1:]))
    assert any("conservative1_high" in p for p in gen.ocr_problems())


@needs_materials
def test_picture_counts_are_the_authors_rmd_vectors() -> None:
    """The likes and Misleading counts, read off each picture's words, for both parties."""
    for party, item, arm in itertools.product(PARTY_CODE, range(1, 9), ARM_CODE):
        words = gen.text_in_image(party, item, arm)
        if arm == "official":
            assert " Likes" not in words and "Misleading / Learn" in words
            continue
        counts = words.split(" / ")[-1].split()
        likes = int(counts[counts.index("Likes") - 1])
        assert likes == gen.RMD_COUNTS["likes"][item - 1], (party, item, arm)
        if arm in ("high", "low"):
            shown = int(counts[counts.index("Misleading") - 1])
            assert shown == gen.RMD_COUNTS[arm][item - 1], (party, item, arm)
        else:
            assert "Misleading" not in counts


@needs_materials
@needs_raw
def test_published_list_differs_from_the_pictures_where_recorded() -> None:
    gaps = gen.published_discrepancies()
    assert len(gaps) == gen.PUBLISHED_DISCREPANCY_COUNT == 77
    text = {tuple(g.split(":")[0].split()[:2]) for g in gaps if ": text " in g}
    assert text == {
        ("Conservative", "4"), ("Conservative", "5"), ("Conservative", "6"),
        ("Conservative", "7"), ("Conservative", "8"), ("Labour", "1"), ("Labour", "6"),
        ("Labour", "7"),
    }  # fmt: skip
    counts = {tuple(g.split(":")[0].split()[:2]) for g in gaps if ": text " not in g}
    assert counts == {
        ("Conservative", "5"), ("Labour", "4"), ("Labour", "5"), ("Labour", "6"), ("Labour", "7"),
    }  # fmt: skip
    # The two odd control pictures, exactly
    assert any(g.startswith("Conservative 8 control: text") for g in gaps)
    assert not any(g.startswith("Conservative 8 high") for g in gaps)
    assert not any(g.startswith("Labour 1 control") for g in gaps)  # the supplement has 60,000


@needs_materials
def test_condition_text_is_the_instrument() -> None:
    recipe = yaml.safe_load(gen.RECIPE.read_text())
    arms = recipe["condition"]["arms"]
    assert len(arms) == 128
    official_q = (
        "If you were to see the above post on social media, how likely would you be to share "
        "it (e.g., taking a screenshot)?"
    )
    assert {o["question"] for o in recipe["outcomes"]} == {gen.SUPPLEMENT_SHARING_QUESTION}
    for a in arms:
        party, source, item, arm = (
            {1: "Conservative", 2: "Labour"}[a["raw_values"]["party"]],
            {1: "ingroup", 2: "anyone"}[a["raw_values"]["source"]],
            a["raw_values"]["tweet_item1"],
            {v: k for k, v in ARM_CODE.items()}[a["raw_values"]["arm_item1"]],
        )
        text = a["text"]
        red = f"This Misleading count reflects ONLY responses by other {party} voters.\n\n"
        if source == "anyone":
            assert text.startswith(INTRO_ANYONE + "\n\nYou were then shown this post:\n\n")
            assert "voters" not in text
        else:
            assert text.startswith(
                INTRO_ANYONE.replace("This new feature", red + "This new feature")
            )
        assert f'"{gen.text_in_image(party, item, arm)}" <image>' in text
        line = f"{gen.RMD_COUNTS[arm][item - 1] if arm in ('high', 'low') else 0} {party} voters"
        assert (line in text) == (source == "ingroup" and arm in ("high", "low")), (party, item)
        assert text.count("<image>") == len(a["images"]) == 3
        assert a["images"] == [
            "osf_dmxbt_intro_count",
            f"osf_dmxbt_intro_tag_{source}",
            gen.image_id(party, item, arm),
        ]
        if arm == "official":
            assert a["items"] == {item - 1: {"outcome_question": official_q}}
        else:
            assert "items" not in a
    # the two odd control pictures reach the rows as shown
    raab = "Because of Labour drug policy, drug crime in the UK has increased by 42%"
    assert raab in gen.text_in_image("Conservative", 8, "control")
    assert "almost 60,000 people" in gen.text_in_image("Labour", 1, "control")
    assert "almost 600,000 people" in gen.text_in_image("Labour", 1, "high")


# ---------------------------------------------------------------------------
# The coded file and the design
# ---------------------------------------------------------------------------


@needs_raw
@needs_coded
def test_coded_file_is_what_prep_writes(coded: pd.DataFrame) -> None:
    fresh = gen.prep()
    pd.testing.assert_frame_equal(
        coded.reset_index(drop=True),
        fresh.astype({"participant_id": str}).reset_index(drop=True),
        check_dtype=False,
    )


@needs_coded
def test_design(coded: pd.DataFrame) -> None:
    assert len(coded) == 804 and coded["participant_id"].is_unique
    party = coded["party"].map({v: k for k, v in PARTY_CODE.items()})
    source = coded["source"].map({v: k for k, v in SOURCE_CODE.items()})
    assert party.value_counts().to_dict() == {"Conservative": 402, "Labour": 402}
    assert source.value_counts().to_dict() == {"ingroup": 410, "anyone": 394}
    assert pd.crosstab(party, source).to_dict() == {
        "anyone": {"Conservative": 195, "Labour": 199},
        "ingroup": {"Conservative": 207, "Labour": 203},
    }
    assert (party == coded["vote_2019"]).all()
    arms = coded[[f"arm_item{i}" for i in range(1, 9)]].to_numpy()
    for code in ARM_CODE.values():  # two posts per arm, per person
        assert ((arms == code).sum(axis=1) == 2).all()
    for i in range(1, 9):
        assert (coded[f"tweet_item{i}"] == i).all()
        assert coded[f"share_item{i}"].between(1, 6).all()
    # Within a block everyone has the same assignment; across blocks each post takes each
    # arm exactly once (a Latin square).
    by_block = coded.groupby("block")[[f"arm_item{i}" for i in range(1, 9)]].nunique()
    assert (by_block == 1).all().all()
    square = coded.groupby("block")[[f"arm_item{i}" for i in range(1, 9)]].first()
    for i in range(1, 9):
        assert sorted(square[f"arm_item{i}"]) == [1, 2, 3, 4]
    assert coded.groupby(["source", "block"]).size().to_dict() == {
        (1, 1): 101, (1, 2): 102, (1, 3): 105, (1, 4): 102,
        (2, 1): 99, (2, 2): 98, (2, 3): 98, (2, 4): 99,
    }  # fmt: skip
    assert set(coded["education"]) == set(gen.EDUCATION_QSF.values())
    assert (
        coded["ideology"].str.split(" ").str[0].astype(int) == coded["political_orientation"]
    ).all()


# ---------------------------------------------------------------------------
# The built rows against the coded file, answer by answer
# ---------------------------------------------------------------------------


@needs_built
@needs_coded
def test_rows_give_back_every_answer_in_its_post_and_arm(
    rows: pd.DataFrame, coded: pd.DataFrame
) -> None:
    assert len(rows) == 804 * 8 and rows["pid"].nunique() == 804
    want = {}
    for r in coded.itertuples(index=False):
        for i in range(1, 9):
            arm = {v: k for k, v in ARM_CODE.items()}[getattr(r, f"arm_item{i}")]
            party = {v: k for k, v in PARTY_CODE.items()}[r.party]
            source = {v: k for k, v in SOURCE_CODE.items()}[r.source]
            want[(r.participant_id, i)] = (party, source, arm, getattr(r, f"share_item{i}"))
    got = {
        (r.pid, r.post): (r.party, r.source, r.arm, r.answer) for r in rows.itertuples(index=False)
    }
    assert got == want
    # the rows' pictures are their own post and arm's
    for r in rows.itertuples(index=False):
        assert list(r.condition_images)[-1] == gen.image_id(r.party, r.post, r.arm)
    # persona: party is the sampling frame, read from `group`
    persona = rows.drop_duplicates("pid").set_index("pid")["persona"].map(json.loads)
    party = coded.set_index("participant_id")["vote_2019"]
    assert (persona.map(lambda p: p["extra"]["vote_2019"]) == party.reindex(persona.index)).all()


# ---------------------------------------------------------------------------
# Table S1, Experiment 2, by party
# ---------------------------------------------------------------------------


@needs_coded
def test_table_s1(coded: pd.DataFrame) -> None:
    for party, (age_mean, age_sd, male, female, other, no_he, he, po_mean, po_sd) in {
        "Conservative": (47.5, 13.8, 202, 200, 0, 79, 323, 6.55, 1.42),
        "Labour": (38.3, 11.5, 196, 203, 3, 38, 364, 3.24, 1.45),
    }.items():
        g = coded[coded["vote_2019"] == party]
        assert len(g) == 402
        assert round(g["age"].mean(), 1) == age_mean and round(g["age"].std(), 1) == age_sd
        gender = g["gender"].value_counts().to_dict()
        assert (gender.get("Male", 0), gender.get("Female", 0), gender.get("Other", 0)) == (
            male,
            female,
            other,
        )
        no_higher = g["education"].isin(["Some secondary school", "Secondary school"]).sum()
        assert (no_higher, len(g) - no_higher) == (no_he, he)
        po = g["political_orientation"]
        assert round(po.mean(), 2) == po_mean and round(po.std(), 2) == po_sd


@needs_raw
def test_party_affiliation_would_have_been_wrong() -> None:
    """The deposit's partyAffiliation would give the Conservative group a Labour majority;
    Table S1's mean ages only fit `group`."""
    w = gen.wide()
    age = pd.to_numeric(w["age"])
    by_affil = age.groupby(w["partyAffiliation"]).mean()
    assert round(by_affil["Conservative"], 1) != 47.5
    assert round(age.groupby(w["group"]).mean()["Conservative voters"], 1) == 47.5


# ---------------------------------------------------------------------------
# Table S7 (preprint Table S4), Experiment 2: the authors' lmer models, from the coded file
# AND from the built rows. With every person answering every arm, the random-intercept REML
# fit equals the classical repeated-measures ANOVA: the arm effect is a mean paired
# difference, its SE sqrt(2 MSE / n), and an interaction with a between-subjects factor is the
# difference of those mean differences, with the split-plot error.
# ---------------------------------------------------------------------------


def _residual_ms(y: np.ndarray, groups: np.ndarray) -> tuple[float, int]:
    ss = 0.0
    for g in np.unique(groups):
        yg = y[groups == g]
        r = yg - yg.mean(axis=1, keepdims=True) - yg.mean(axis=0, keepdims=True) + yg.mean()
        ss += float((r**2).sum())
    df = (len(y) - len(np.unique(groups))) * (y.shape[1] - 1)
    return ss / df, df


def check_s4a(m: pd.DataFrame) -> None:
    y = m[["control", "high", "low", "official"]].to_numpy()
    mse, df = _residual_ms(y, np.zeros(len(y)))
    assert df == 2409
    n = len(y)
    for arm, (est, t, d) in {
        "official": (-0.46, -12.38, 0.30),
        "high": (-0.29, -7.77, 0.19),
        "low": (-0.12, -3.34, 0.08),
    }.items():
        diff = (m[arm] - m["control"]).mean()
        assert round(diff, 2) == est, arm
        assert round(diff / np.sqrt(2 * mse / n), 2) == t, arm
        # effsize::cohen.d, unpaired, pooled SD, on the long file's per-arm means
        a, c = m[arm], m["control"]
        sp = np.sqrt(((n - 1) * a.var() + (n - 1) * c.var()) / (2 * n - 2))
        assert round((c.mean() - a.mean()) / sp, 2) == d, arm


def check_s4bc(
    m: pd.DataFrame, factor: str, focal: int, ref: int, expected: dict[str, Any]
) -> None:
    g = m[factor].to_numpy()
    y = m[["control", "high", "low", "official"]].to_numpy()
    mse, df = _residual_ms(y, g)
    assert df == 2406
    n_f, n_r = int((g == focal).sum()), int((g == ref).sum())
    for arm, (est, t) in expected.items():
        d = (m[arm] - m["control"]).to_numpy()
        coef = d[g == focal].mean() - d[g == ref].mean()
        se = np.sqrt(2 * mse * (1 / n_f + 1 / n_r))
        assert round(coef, 2) == est, (factor, arm, coef)
        assert round(coef / se, 2) == t, (factor, arm, coef / se)


S4BC = [
    # (b) "in-group x": the in-group's arm effect minus the anyone condition's
    (
        "source",
        SOURCE_CODE["ingroup"],
        SOURCE_CODE["anyone"],
        {"official": (0.12, 1.62), "high": (-0.10, -1.30), "low": (0.01, 0.13)},
    ),
    # (c) "labour x": Labour's arm effect minus the Conservatives'
    (
        "party",
        PARTY_CODE["Labour"],
        PARTY_CODE["Conservative"],
        {"official": (-0.50, -6.84), "high": (-0.27, -3.75), "low": (-0.12, -1.67)},
    ),
]


@needs_coded
def test_table_s4a_effect_of_each_arm(coded: pd.DataFrame) -> None:
    check_s4a(arm_means(coded))


@needs_built
def test_table_s4a_from_the_built_rows(rows: pd.DataFrame) -> None:
    check_s4a(row_arm_means(rows))


@pytest.mark.parametrize(("factor", "focal", "ref", "expected"), S4BC)
@needs_coded
def test_table_s4bc_interactions(
    coded: pd.DataFrame, factor: str, focal: int, ref: int, expected: dict[str, Any]
) -> None:
    check_s4bc(arm_means(coded), factor, focal, ref, expected)


@pytest.mark.parametrize(("factor", "focal", "ref", "expected"), S4BC)
@needs_built
def test_table_s4bc_from_the_built_rows(
    rows: pd.DataFrame, factor: str, focal: int, ref: int, expected: dict[str, Any]
) -> None:
    check_s4bc(row_arm_means(rows), factor, focal, ref, expected)


@needs_coded
def test_answer_key_sees_the_coding(coded: pd.DataFrame) -> None:
    """Mutation: swap the high and official codes and Table S7(a) must fail."""
    bad = coded.copy()
    for i in range(1, 9):
        c = bad[f"arm_item{i}"]
        bad[f"arm_item{i}"] = c.where(~c.isin([1, 3]), 4 - c)
    with pytest.raises(AssertionError):
        check_s4a(arm_means(bad))


@needs_built
def test_row_answer_key_sees_the_labels_and_the_source(rows: pd.DataFrame) -> None:
    """Mutations on the rows: swap the high and official labels and (a) must fail; swap the
    source of the Labour rows and (b) must fail."""
    bad = rows.copy()
    bad["arm"] = bad["arm"].replace({"high": "official", "official": "high"})
    with pytest.raises(AssertionError):
        check_s4a(row_arm_means(bad))
    bad = rows.copy()
    lab = bad["party"] == "Labour"
    bad.loc[lab, "source"] = bad.loc[lab, "source"].map({"ingroup": "anyone", "anyone": "ingroup"})
    with pytest.raises(AssertionError):
        check_s4bc(row_arm_means(bad), *S4BC[0])


# ---------------------------------------------------------------------------
# The published list of posts against the authors' code
# ---------------------------------------------------------------------------


@needs_raw
def test_rmd_counts_and_published_differences() -> None:
    gen.check_rmd()
    pub = gen.published_items()
    assert len(pub) == 16
    assert pub[("Labour", 1)]["user"] == "Andy Burnham"
    assert pub[("Conservative", 8)]["user"] == "Sajid Javid"
    diffs = gen.published_vs_rmd()
    assert {(p, i) for p, i, *_ in diffs} == {
        ("Conservative", 5),
        ("Labour", 4),
        ("Labour", 5),
        ("Labour", 6),
        ("Labour", 7),
    }
    assert len(diffs) == 23
