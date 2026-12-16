"""The Misleading count, UK Experiment 2 (IMG203, osf_dmxbt): prepared, not yet buildable.

- the generator refuses to write a recipe while any of the author's materials is missing,
  and the guard is shown to fail in both directions (it raises with one gap left, and passes
  once every entry is filled with test strings, which never leave this file);
- the coded file is what --prep derives, and its design is the deposit's: Ns by party and
  source condition, the Latin-square blocks, two posts per arm per person, answers 1-6;
- the paper's own numbers are reproduced from the CODED file (no row can be built yet): the
  supplement's Table S7 (preprint Table S4) rows for Experiment 2 (effect of each arm, by
  source condition, by party: estimate, t and df of the authors' lmer models; Cohen's d) and
  Table S1 for Experiment 2. Like any coefficient check, these see the assignment and the
  answers, never the condition text (ledger: EFXNLX);
- the published list of posts and the authors' code disagree on the counts; the list of
  differences is pinned, for the pictures to settle.

Tests needing the gitignored deposit or the coded file skip without them; tests needing the
recipe skip until the author's materials are entered.
"""

from __future__ import annotations

import copy
import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_IMG203.py"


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
    bool(gen.missing_materials()), reason="IMG203: author's materials not yet entered"
)

# Written out here, not read from the generator.
ARM_CODE = {"high": 1, "low": 2, "official": 3, "control": 4}
PARTY_CODE = {"Conservative": 1, "Labour": 2}
SOURCE_CODE = {"ingroup": 1, "anyone": 2}


@pytest.fixture(scope="module")
def coded() -> pd.DataFrame:
    return pd.read_csv(gen.CODED, dtype={"participant_id": str})


def arm_means(coded: pd.DataFrame) -> pd.DataFrame:
    """Per person, the mean answer over the two posts in each arm (the authors' `sharing`)."""
    out = {}
    for arm, code in ARM_CODE.items():
        vals = np.zeros(len(coded))
        for i in range(1, 9):
            hit = (coded[f"arm_item{i}"] == code).to_numpy()
            vals += np.where(hit, coded[f"share_item{i}"].to_numpy(dtype=float), 0.0)
        out[arm] = vals / 2
    return pd.DataFrame(out, index=coded["participant_id"])


# ---------------------------------------------------------------------------
# The guard: no recipe without the author's materials
# ---------------------------------------------------------------------------


def _filled() -> dict[str, Any]:
    """Every MATERIALS entry filled with a test marker string. Never written anywhere."""
    m = copy.deepcopy(gen.MATERIALS)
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
    assert len({gen.image_id(c) for c in gen.MATERIALS["tweets"]}) == 128


@pytest.mark.skipif(not gen.missing_materials(), reason="materials have been entered")
def test_recipe_refuses_while_materials_missing() -> None:
    with pytest.raises(gen.MaterialsMissingError):
        gen.recipe()
    with pytest.raises(gen.MaterialsMissingError):
        gen.render()
    # 4 source texts + 128 x 3 picture fields + 2 questions + the scale
    assert len(gen.missing_materials()) == 4 + 128 * 3 + 2 + 1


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


@needs_materials
def test_recipe_file_matches_generator() -> None:
    assert gen.RECIPE.exists() and gen.RECIPE.read_text() == gen.render()


@needs_materials
@needs_raw
def test_pictures_agree_with_published_list() -> None:
    assert gen.published_discrepancies() == []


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
# Table S7 (preprint Table S4), Experiment 2: the authors' lmer models, from the coded file.
# With every person answering every arm, the random-intercept REML fit equals the classical
# repeated-measures ANOVA: the arm effect is a mean paired difference, its SE sqrt(2 MSE / n),
# and an interaction with a between-subjects factor is the difference of those mean
# differences, with the split-plot error.
# ---------------------------------------------------------------------------


def _residual_ms(y: np.ndarray, groups: np.ndarray) -> tuple[float, int]:
    ss = 0.0
    for g in np.unique(groups):
        yg = y[groups == g]
        r = yg - yg.mean(axis=1, keepdims=True) - yg.mean(axis=0, keepdims=True) + yg.mean()
        ss += float((r**2).sum())
    df = (len(y) - len(np.unique(groups))) * (y.shape[1] - 1)
    return ss / df, df


@needs_coded
def test_table_s4a_effect_of_each_arm(coded: pd.DataFrame) -> None:
    m = arm_means(coded)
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


@pytest.mark.parametrize(
    ("factor", "focal", "ref", "expected"),
    [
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
    ],
)
@needs_coded
def test_table_s4bc_interactions(
    coded: pd.DataFrame, factor: str, focal: int, ref: int, expected: dict[str, Any]
) -> None:
    m = arm_means(coded)
    g = coded[factor].to_numpy()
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


@needs_coded
def test_answer_key_sees_the_coding(coded: pd.DataFrame) -> None:
    """Mutation: swap the high and official codes and Table S7(a) must fail."""
    bad = coded.copy()
    for i in range(1, 9):
        c = bad[f"arm_item{i}"]
        bad[f"arm_item{i}"] = c.where(~c.isin([1, 3]), 4 - c)
    with pytest.raises(AssertionError):
        test_table_s4a_effect_of_each_arm(bad)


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
