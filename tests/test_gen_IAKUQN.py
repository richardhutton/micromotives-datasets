"""The IAKUQN recipe (Lee et al. 2021, BMJ Open: 36 price-policy messages, UK and US).

The generator reads the 36 messages from the deposit's Messages document and each person's
arm from the original .sav. These tests stop a hand edit drifting from it and check the
facts the rows rest on:

- the recipe and coded file are what the generator writes;
- Dataverse's .tab differs from the .sav on exactly one row, shifted by a quote in a text
  cell, which is the only "two messages" person; every other arm agrees;
- every message's words appear, in order, in the Messages PDF too;
- from the BUILT rows, each person's frame, product and policy equal the .sav's own
  display-order column, read here without the generator; swapping two products breaks it;
- from the BUILT rows, the paper's sample description (N, age mean and SD, 50.1% UK, 50.2%
  female) and its per-product means and SDs of every outcome (within 0.03 and 0.01; the
  paper's means are model-based), and the orderings it reports by product and country.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_IAKUQN.py"
BUILT = REPO / "data" / "processed" / "IAKUQN_messages.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_IAKUQN", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_IAKUQN"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.SAV.exists(), reason="IAKUQN not fetched")

# The paper (Results): per product, mean and SD on 1-5, for the three support items and the
# reactance scale (mean of the six items). Its Dependent variable 2 is the discounts item
# (Q9B) and 3 the low-cost item (Q9C).
PAPER_BY_PRODUCT = {
    "Q9A": {"sugar": (2.76, 1.26), "alcohol": (3.07, 1.30), "tobacco": (3.47, 1.37)},
    "Q9B": {"sugar": (2.85, 1.28), "alcohol": (3.05, 1.34), "tobacco": (3.59, 1.35)},
    "Q9C": {"sugar": (2.82, 1.26), "alcohol": (3.08, 1.29), "tobacco": (3.60, 1.34)},
    "react": {"sugar": (3.14, 0.93), "alcohol": (2.92, 0.95), "tobacco": (2.72, 0.99)},
}
PAPER_BY_COUNTRY = {"Q9A": {"UK": 3.26, "USA": 2.94}, "react": {"UK": 2.87, "USA": 2.99}}


def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("IAKUQN_messages not built")
    df = pd.read_parquet(BUILT)
    df = pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)
    df["pid"] = df["participant_id"].str.split(":").str[-1].astype(int)
    return df


def people(rows: pd.DataFrame) -> pd.DataFrame:
    """One line per person: persona and the nine answers on 1-5, from the built rows."""
    first = rows.drop_duplicates("pid").set_index("pid")
    persona = pd.json_normalize(first["persona"].map(json.loads)).set_index(first.index)
    wide = rows.pivot(index="pid", columns="task_num", values="response_num") + 3
    wide.columns = [(gen.SUPPORT + gen.REACTANCE)[t] for t in wide.columns]
    wide["react"] = wide[gen.REACTANCE].mean(axis=1)
    out = pd.concat([persona, first[["product"]], wide], axis=1)
    out["country"] = out["extra.country_of_residence"]
    return out


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.render()
    load(gen.RECIPE)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_the_tab_ingest_shifts_one_row_and_no_one_saw_two_messages() -> None:
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    tab = pd.read_csv(gen.TAB, sep="\t", low_memory=False)
    do = [c for c in sav.columns if c.startswith(gen.DO_PREFIX)]
    n_tab = tab[do].notna().sum(axis=1)
    assert n_tab[n_tab != 1].index.tolist() == [1839]
    assert sav[do].notna().sum(axis=1).eq(1).all()
    assert sav.loc[1839, do].dropna().index.tolist() == ["Messages_DO_TxF1AP"]
    # The shift starts at the height answer holding a double quote.
    assert sav.loc[1839, "Q35_1"] == "5'9\""
    # From there on each .tab cell holds the next column's value.
    assert tab.loc[1839, "Q45"] == sav.loc[1839, "Q46"] == 2
    assert tab.loc[1839, "Q47"] == sav.loc[1839, "Q36"] == -1
    others = sav.index != 1839
    assert (sav.loc[others, do].notna().to_numpy() == tab.loc[others, do].notna().to_numpy()).all()


@needs_raw
@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="pdftotext not installed")
def test_every_message_is_in_the_pdf_too() -> None:
    text = subprocess.run(
        ["pdftotext", str(gen.MESSAGES_PDF), "-"], capture_output=True, text=True, check=True
    ).stdout
    words = re.findall(r"[a-z]+", gen.norm(text).lower())
    joined = " ".join(words)
    for cell, msg in gen.messages().items():
        want = " ".join(re.findall(r"[a-z]+", msg.lower()))
        assert want in joined or _in_order(re.findall(r"[a-z]+", msg.lower()), words), cell


def _in_order(needle: list[str], hay: list[str]) -> bool:
    it = iter(hay)
    return all(w in it for w in needle)


def independent_cells() -> pd.Series:
    """Each .sav row's (frame, product, policy), read here without the generator."""
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    do = [c for c in sav.columns if c.startswith("Messages_DO_TxF")]
    code = sav[do].notna().idxmax(axis=1).str.extract(r"TxF(\d)([AST])([TDP])$")
    names = {"A": "alcohol", "S": "sugar", "T": "tobacco"}
    pol = {"T": "tax", "D": "discount_ban", "P": "minimum_price"}
    cells = code[0] + "|" + code[1].map(names) + "|" + code[2].map(pol)
    cells.index = range(1, len(sav) + 1)
    return cells


def _row_cells(rows: pd.DataFrame) -> pd.Series:
    frame_no = {v: k for k, v in gen.FRAMES.items()}
    first = rows.drop_duplicates("pid").set_index("pid").sort_index()
    return first["frame"].map(frame_no) + "|" + first["product"] + "|" + first["policy"]


@needs_raw
def test_built_arms_equal_the_display_order_columns() -> None:
    rows = built()
    got = _row_cells(rows)
    want = independent_cells()
    assert len(got) == len(want) == 1850
    assert got.equals(want)
    # and each arm's text is that cell's message
    for (f, p, q), g in rows.groupby(["frame", "product", "policy"]):
        frame = {v: k for k, v in gen.FRAMES.items()}[f]
        product = {v: k for k, v in gen.PRODUCTS.items()}[p]
        cell = frame + product + {v: k for k, v in gen.POLICIES.items()}[q]
        assert set(g["condition"]) == {gen.messages()[cell]}


@needs_raw
def test_swapping_two_products_breaks_the_arm_check() -> None:
    rows = built()
    rows["product"] = rows["product"].replace({"sugar": "tobacco", "tobacco": "sugar"})
    assert not _row_cells(rows).equals(independent_cells())


@needs_raw
def test_built_rows_reproduce_the_papers_sample() -> None:
    p = people(built())
    assert len(p) == 1850 and len(built()) == 16644
    assert p["age"].min() == 18 and p["age"].max() == 86
    assert round(p["age"].mean(), 2) == 38.56 and round(p["age"].std(), 2) == 13.56
    assert round(100 * (p["country"] == "UK").mean(), 1) == 50.1
    assert p["sex"].notna().sum() == 1843
    assert round(100 * (p["sex"] == "Female").sum() / p["sex"].notna().sum(), 1) == 50.2


@needs_raw
def test_built_rows_reproduce_the_papers_means_by_product_and_country() -> None:
    p = people(built())
    p = p[p["sex"].notna()]  # the paper's models adjust for sex: 1,843 people
    for var, by_product in PAPER_BY_PRODUCT.items():
        stats = p.groupby("product")[var].agg(["mean", "std"])
        for product, (mean, sd) in by_product.items():
            assert abs(stats.loc[product, "mean"] - mean) <= 0.03, (var, product)
            assert abs(stats.loc[product, "std"] - sd) <= 0.01, (var, product)
        order = stats["mean"].sort_values().index.tolist()
        want = (
            ["tobacco", "alcohol", "sugar"] if var == "react" else ["sugar", "alcohol", "tobacco"]
        )
        assert order == want, var
    for var, by_country in PAPER_BY_COUNTRY.items():
        means = p.groupby("country")[var].mean()
        for country, mean in by_country.items():
            assert abs(means[country] - mean) <= 0.03, (var, country)
    for var in gen.SUPPORT:
        means = p.groupby("country")[var].mean()
        assert means["UK"] > means["USA"], var
