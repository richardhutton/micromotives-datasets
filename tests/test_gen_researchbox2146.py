"""The researchbox2146 recipe (Geiser, Lewis & Small 2020, coronavirus appeals for AMF).

The generator reads each donation screen from the .qsf and each person's arm from the
deposit. These tests stop a hand edit drifting from it, and check the facts the rows rest on:

- the recipe and coded file are what the generator writes;
- the authors' sample (their R script's rules) gives their published donation rates by
  message, to the percent the Wharton summary prints, and the photograph effect;
- recomputed from the BUILT rows, N and the number who donated in every message x source
  cell equal the deposit's photograph-free half, worked out here independently of the
  generator (from `group`, `authority` and R's coalesce of the donate columns);
- the same for the mean of every rating statement by message;
- relabelling two messages breaks that reproduction;
- every row prints the currency that person was shown, and no condition mentions a picture.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox2146.py"
BUILT = REPO / "data" / "processed" / "researchbox2146_donation.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox2146", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox2146"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DEPOSIT.exists(), reason="researchbox2146 not fetched")


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("researchbox2146_donation not built")
    df = pd.read_parquet(BUILT).drop(columns=["source"])  # the factor of that name wins
    return pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_authors_sample_gives_the_published_rates() -> None:
    gen.check_sample()  # 2,894 people; 49/55/52/56/52/56%; 829/1,448 against 693/1,446


def independent_half() -> pd.DataFrame:
    """The authors' R cleaning written again, without the generator, image = 0 only."""
    d = pd.read_csv(gen.DEPOSIT, low_memory=False)
    d = d[d["mobileexclude"].isna()]
    for key in ("id_masked", "ipaddress_masked"):
        d = d[d["StartDate"] == d.groupby(key, dropna=False)["StartDate"].transform("min")]
    d = d[
        (d["DistributionChannel"] == "anonymous")
        & d["id_masked"].fillna("").ne("")
        & d["consent"].eq(1)
        & d["Progress"].eq(100)
    ].copy()
    d["donate"] = d.filter(like="donate...").bfill(axis=1).iloc[:, 0]
    for tag in gen.RATING_TAGS:
        d[tag] = d.filter(like=f"{tag}...").bfill(axis=1).iloc[:, 0]
    d["source"] = d["authority"].map({1.0: "who", 0.0: "none"}).fillna("none")
    return d[d["image"] == 0.0].rename(columns={"group": "message"})


def _donation_cells(df: pd.DataFrame, yes: pd.Series) -> dict[tuple[str, str], tuple[int, int]]:
    g = df.assign(yes=yes.astype(int)).groupby(["message", "source"])["yes"]
    return {k: (int(v["sum"]), int(v["size"])) for k, v in g.agg(["sum", "size"]).iterrows()}


@needs_raw
def test_built_donations_equal_the_deposit_cell_by_cell() -> None:
    dep = independent_half()
    rows = built()
    rows = rows[rows["task_num"] == 0]
    assert len(rows) == len(dep) == 1446 and rows["participant_id"].is_unique
    want = _donation_cells(dep, dep["donate"] == 1)
    got = _donation_cells(rows, rows["response_num"] == 1)
    assert len(want) == 10 and got == want


@needs_raw
def test_built_ratings_equal_the_deposit_by_message() -> None:
    dep = independent_half()
    rows = built()
    for task, tag in enumerate(gen.RATING_TAGS, start=1):
        r = rows[rows["task_num"] == task]
        got = r.groupby("message")["response_num"].agg(["sum", "size"]).astype(int)
        want = dep.groupby("message")[tag].agg(["sum", "count"]).astype(int)
        assert got.to_numpy().tolist() == want.to_numpy().tolist(), tag


@needs_raw
def test_relabelling_two_messages_breaks_the_reproduction() -> None:
    dep = independent_half()
    rows = built()
    rows = rows[rows["task_num"] == 0].copy()
    rows["message"] = rows["message"].replace({"analogy": "link", "link": "analogy"})
    assert _donation_cells(rows, rows["response_num"] == 1) != _donation_cells(
        dep, dep["donate"] == 1
    )


@needs_raw
def test_each_row_prints_its_own_currency_and_no_picture() -> None:
    coded = pd.read_csv(gen.RAW / gen.DATA_FILE).set_index("pid")["currency"]
    rows = built()
    for cur, g in rows.groupby(rows["participant_id"].map(lambda p: coded[str(p).split(":")[-1]])):
        other = "$" if cur == "£" else "£"
        assert g["condition"].str.contains(f"{cur}1.00", regex=False).all()
        assert not g["condition"].str.contains(f"{other}1.00", regex=False).any()
    assert set(coded) == {"£", "$"}
    assert not rows["condition"].str.contains("image|photo|picture", case=False).any()
    assert rows["condition_images"].map(len).eq(0).all()
