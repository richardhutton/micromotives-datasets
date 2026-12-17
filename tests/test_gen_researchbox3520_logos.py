"""The researchbox3520_logos recipe (Edenbrandt & Häsler, UK beef mince choices, logo arms).

The generator decodes every product card from the survey PDF, ties each card to its design
choice set and alternative by what the picture shows (its logos by pixels, its fat and price
by OCR), and builds the two logo arms from the authors' analysis sample. These tests hold
the recipe, coded file, pictures and catalogue to the generator, and check the facts the rows
rest on:

- the recipe, coded file, pictures and images.json entries are what the generator writes;
- every card ties to exactly its design alternative, and the tie fails when the screens are
  taken in another order or a read level is altered;
- a V-C card names all four logos and a V-L card only those present;
- N by arm is the analysis file's (496 V-C, 491 V-L);
- the answer key: the authors' MNL in WTP space (Code/wMNL_VC.R and its V-A twin), estimated
  on the BUILT rows from their factors and responses, equals the same model on
  Beef_CE_Survey.txt; opt-outs per person by arm equal the do-file's all_SQ; and the
  published mixed-logit means' ordering (V-C above V-A on all four labels) holds;
- swapping the two products' answers, or the label_display factor, breaks it.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
from scipy.optimize import minimize

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox3520_logos.py"


def _gen() -> Any:
    sys.path.insert(0, str(GEN.parent))
    spec = importlib.util.spec_from_file_location("gen_researchbox3520_logos", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox3520_logos"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(
    not gen.text.BOX.exists()
    or not gen.OCR_FILE.exists()
    or shutil.which("pdftotext") is None
    or shutil.which("pdfimages") is None,
    reason="researchbox3520 deposit or OCR not present, or poppler not installed",
)
BUILT = REPO / "data" / "processed" / "images" / "researchbox3520_logos.parquet"
needs_build = pytest.mark.skipif(not BUILT.exists(), reason="researchbox3520_logos not built")


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_pictures_and_catalogue_are_what_the_generator_writes() -> None:
    for c in gen.all_cards():
        assert c.file.read_bytes() == gen.png_bytes(c.pic.rgb), c.image_id
    for col, pic in zip(gen.INTRO_ORDER, gen.intro_logos("vc"), strict=True):
        assert gen.logo_file(col).read_bytes() == gen.png_bytes(pic.rgb)
    catalog = json.loads(gen.CATALOG.read_text())
    entries = gen.catalogue_entries()
    assert len(entries) == 100
    for k, v in entries.items():
        assert catalog[k] == v, k
        assert hashlib.sha256((REPO / "data" / v["file"]).read_bytes()).hexdigest() == v["sha256"]


@needs_raw
def test_instrument_structure() -> None:
    gen.screen_check()
    gen.check_intro_logos()
    gen.intro()


@needs_raw
def test_every_card_ties_to_its_design_alternative() -> None:
    for prefix in gen.ARMS:
        sets = gen.choice_cards(prefix)
        assert sorted(sets) == list(range(1, 25))
        nums = sorted(c.pic.num for s in sets.values() for c in s)
        assert nums == sorted(p.num for p in gen.cards(prefix))  # each picture used once
        for s, (c1, c2) in sets.items():
            assert c1.levels == gen.text.alt(s, 1) and c2.levels == gen.text.alt(s, 2)
            for c in (c1, c2):
                named = sum(w in c.words for _, w, _, _ in gen.LOGOS)
                labels = sum(c.level(col) for col, _, _, _ in gen.LOGOS)
                assert named == (4 if prefix == "vc" else labels), c.image_id


@needs_raw
def test_the_tie_fails_when_screens_are_reordered(monkeypatch: Any) -> None:
    real = gen.screen_sets

    def rotated(block: int) -> list[int]:
        s = real(block)
        return s[1:] + s[:1] if block == 2 else s

    gen.choice_cards.cache_clear()
    monkeypatch.setattr(gen, "screen_sets", rotated)
    with pytest.raises(AssertionError):
        gen.choice_cards("vc")
    monkeypatch.setattr(gen, "screen_sets", real)
    gen.choice_cards.cache_clear()


@needs_raw
def test_the_tie_fails_when_a_read_price_is_altered(monkeypatch: Any) -> None:
    real = gen.fat_price
    target = gen.cards("vl")[30].num

    def wrong(pic: Any) -> tuple[float, float]:
        fat, price = real(pic)
        return (fat, price + 0.5) if pic.num == target else (fat, price)

    gen.choice_cards.cache_clear()
    monkeypatch.setattr(gen, "fat_price", wrong)
    with pytest.raises(AssertionError):
        gen.choice_cards("vl")
    monkeypatch.setattr(gen, "fat_price", real)
    gen.choice_cards.cache_clear()


# ---------------------------------------------------------------------------
# The answer key
# ---------------------------------------------------------------------------

ATTRS = ["rspca", "fat", "ftn", "quality", "cl"]
FNAME = {
    "rspca": "rspca",
    "fat": "fat",
    "ftn": "fair_to_nature",
    "quality": "premium_quality_angus",
    "cl": "low_climate_impact",
}


def wmnl(x1: np.ndarray, p1: np.ndarray, x2: np.ndarray, p2: np.ndarray, y: np.ndarray) -> Any:
    """Code/wMNL_VC.R: V_k = -mu_price * (w . x_k - price_k), V_3 = mu_sq."""

    def nll(b: np.ndarray) -> float:
        w, mu_price, mu_sq = b[:5], b[5], b[6]
        v = np.c_[-mu_price * (x1 @ w - p1), -mu_price * (x2 @ w - p2), np.full(len(y), mu_sq)]
        v -= v.max(axis=1, keepdims=True)
        lp = v - np.log(np.exp(v).sum(axis=1, keepdims=True))
        return float(-lp[np.arange(len(y)), y - 1].sum())

    start = np.array([0.96, -0.14, 0.58, 0.64, 0.30, -0.43, -3.57])  # the script's own
    return minimize(nll, start, method="BFGS", options={"gtol": 1e-8}).x


def from_authors(group: str) -> np.ndarray:
    ce = pd.read_csv(gen.text.CE, sep="\t")
    ce = ce[ce[group] == 1]
    return np.asarray(
        wmnl(
            ce[[f"{a}1" for a in ATTRS]].to_numpy(float),
            ce["price1"].to_numpy(float),
            ce[[f"{a}2" for a in ATTRS]].to_numpy(float),
            ce["price2"].to_numpy(float),
            ce["choice"].to_numpy(int),
        )
    )


def _level(v: str) -> float:
    if v in ("yes", "no"):
        return 1.0 if v == "yes" else 0.0
    return float(re.sub(r"[£%]", "", v))


def from_rows(rows: pd.DataFrame, level: str) -> np.ndarray:
    rows = rows[rows.factors.map(lambda f: f["label_display"]) == level]
    f = rows.factors

    def x(k: int) -> np.ndarray:
        return np.array([[_level(d[f"option_{k}_{FNAME[a]}"]) for a in ATTRS] for d in f])

    def p(k: int) -> np.ndarray:
        return np.array([_level(d[f"option_{k}_price"]) for d in f])

    return np.asarray(wmnl(x(1), p(1), x(2), p(2), rows.response_num.to_numpy(int)))


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    return pd.read_parquet(BUILT, columns=["participant_id", "factors", "response_num"])


@needs_raw
@needs_build
def test_n_by_arm_is_the_analysis_files(rows: pd.DataFrame) -> None:
    per = rows.groupby("participant_id").factors.first().map(lambda f: f["label_display"])
    assert len(rows) == 7896 and per.value_counts().to_dict() == {
        "comprehensive": 496,
        "affirmative": 491,
    }


@needs_raw
@needs_build
@pytest.mark.parametrize(
    ("level", "group"), [("comprehensive", "Group_VC"), ("affirmative", "Group_VA")]
)
def test_built_rows_reproduce_the_authors_wtp_mnl(
    rows: pd.DataFrame, level: str, group: str
) -> None:
    ours, theirs = from_rows(rows, level), from_authors(group)
    assert np.allclose(ours, theirs, atol=1e-5), (ours, theirs)
    w = dict(zip(ATTRS, ours[:5], strict=True))
    # The published MXL means' signs: every label worth paying for, fat a cost.
    assert w["fat"] < 0 and min(w["rspca"], w["ftn"], w["quality"], w["cl"]) > 0


@needs_raw
@needs_build
def test_comprehensive_values_every_label_more_as_published(rows: pd.DataFrame) -> None:
    # wMLec_b_estimates_short.xlsx: V-C's mean WTP exceeds V-A's for all four labels.
    vc, va = from_rows(rows, "comprehensive"), from_rows(rows, "affirmative")
    for i in (0, 2, 3, 4):
        assert vc[i] > va[i]


@needs_raw
@needs_build
def test_opt_outs_per_person_by_arm_are_the_do_files(rows: pd.DataFrame) -> None:
    ce = pd.read_csv(gen.text.CE, sep="\t").groupby("id").first()
    theirs = ce.groupby("treatment").all_SQ.mean()
    per = rows.assign(
        sq=rows.response_num == 3, arm=rows.factors.map(lambda f: f["label_display"])
    ).groupby("participant_id")
    ours = per.agg(sq=("sq", "sum"), arm=("arm", "first")).groupby("arm").sq.mean()
    assert ours["comprehensive"] == pytest.approx(theirs[1], abs=1e-12)
    assert ours["affirmative"] == pytest.approx(theirs[2], abs=1e-12)


@needs_raw
@needs_build
def test_swapping_the_products_or_the_arm_breaks_the_reproduction(rows: pd.DataFrame) -> None:
    swapped = rows.assign(response_num=rows.response_num.replace({1: 2, 2: 1}))
    assert not np.allclose(from_rows(swapped, "comprehensive"), from_authors("Group_VC"), atol=1e-3)
    flip = {"comprehensive": "affirmative", "affirmative": "comprehensive"}
    relabelled = rows.assign(
        factors=rows.factors.map(lambda f: {**f, "label_display": flip[f["label_display"]]})
    )
    assert not np.allclose(
        from_rows(relabelled, "comprehensive"), from_authors("Group_VC"), atol=1e-3
    )
