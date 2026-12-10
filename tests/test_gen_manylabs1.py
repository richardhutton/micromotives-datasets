"""The manylabs1 recipes (six Many Labs 1 effects) and their answer key.

The generator reads each person's arm from the page they were served, the wording from
every English version's own pages, and the answers from the de-identified full dataset;
these tests stop a hand edit drifting from it and check the facts the rows rest on:

- the recipes and coded files are what the generator writes, and every quoted word is on
  the page each version served;
- every built row carries its own site's version (country in the framing problem, feet
  or meters for Everest);
- the typed-number reader keeps whole numbers in digits and nothing else;
- the BUILT rows, grouped by what their condition TEXT says (never by condition_num,
  which a swapped arm leaves intact), reproduce the authors' own per-site table
  (ML-_Summary_Statistics.xlsx, OSF component rn4ue) at all 29 kept sites: sunk cost,
  framing, category scales and imagined contact exactly, as built; the gambler's fallacy
  and Everest once the authors' own cleaning is applied to our rows, plus the few answers
  they read and we do not.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_manylabs1.py"
PROCESSED = REPO / "data" / "processed"
SUMMARY = REPO / "data" / "raw" / "manylabs1" / "paper" / "ML-_Summary_Statistics.xlsx"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_manylabs1", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_manylabs1"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
TAGS = [e.tag for e in gen.EFFECTS]
needs_raw = pytest.mark.skipif(not gen.FULL.exists(), reason="manylabs1 deposit not fetched")
needs_built = pytest.mark.skipif(
    not (gen.FULL.exists() and SUMMARY.exists())
    or not all((PROCESSED / f"manylabs1_{t}.parquet").exists() for t in TAGS),
    reason="manylabs1 not built",
)

N_SITES = 29
FEET_PER_METER = 3.2808  # the authors' conversion, recovered from their cleaned file


# ---------------------------------------------------------------------------
# Generator output and wording
# ---------------------------------------------------------------------------


@needs_raw
@pytest.mark.parametrize("tag", TAGS)
def test_recipe_and_coded_file_are_what_the_generator_writes(tag: str) -> None:
    coded = gen.prep(tag)
    assert gen.recipe_path(tag).read_text() == gen.render(tag, coded)
    assert gen.data_path(tag).read_text() == coded.frame.to_csv(index=False)


@needs_raw
def test_every_quoted_word_is_on_each_versions_page() -> None:
    gen.check_wording()
    gen.check_persona_pages()


def test_typed_numbers_are_read_only_when_written_as_whole_numbers() -> None:
    keep = {"0": 0, "12": 12, "5,000": 5000, "29,029": 29029, "1,250,000": 1250000}
    for raw, value in keep.items():
        assert gen.typed_number(raw) == value, raw
    # Each of these is a real answer in the deposit; none may be read as a number.
    for raw in ("twice", "2,000+", "29,029 feet", "8.000", "26, 411", "40,0000", "25,00",
                "20 - 30", "3 000", "1.2", "6`", ".", "", "~200", "2x"):  # fmt: skip
        assert gen.typed_number(raw) is None, raw


# ---------------------------------------------------------------------------
# Built rows
# ---------------------------------------------------------------------------


def _built(tag: str) -> pd.DataFrame:
    df = pd.read_parquet(PROCESSED / f"manylabs1_{tag}.parquet")
    df["pid"] = df["participant_id"].str.split(":").str[1].astype(int)
    people = gen.deposit()
    df["site"] = df["pid"].map(people["referrer"])
    df["version"] = df["pid"].map(people["version"])
    assert df["site"].notna().all()
    return df


def _sheet(name: str) -> dict[str, dict[str, Any]]:
    """The authors' per-site rows of one sheet of their summary workbook."""
    import openpyxl

    wb = openpyxl.load_workbook(SUMMARY, read_only=True, data_only=True)
    rows = list(wb[name].iter_rows(values_only=True))
    head = rows[0]
    out = {}
    for r in rows[1:]:
        if isinstance(r[0], str) and not r[0].startswith(("Overall", "Mean", "Sum")):
            out[r[0].strip()] = dict(zip(head, r, strict=False))
    return out


@needs_built
def test_every_row_carries_its_own_versions_wording() -> None:
    framing = _built("gain_loss_framing")
    for _, row in framing.drop_duplicates("condition_num").iterrows():
        country = gen.COUNTRY[row["factors"]["country"]]
        assert f"Imagine that {country} is preparing" in row["condition"]
    got = framing["factors"].map(lambda f: f["country"])
    assert (got == framing["version"].map(gen.COUNTRY_OF)).all()
    everest = _built("anchoring_everest")
    units = everest["factors"].map(lambda f: f["units"])
    assert (units == everest["version"].map(gen.UNITS_OF)).all()
    assert everest.apply(
        lambda r: f'labelled "{gen.UNITS_OF[r["version"]]}"' in r["outcome"], axis=1
    ).all()
    for tag in TAGS:
        built = _built(tag)
        assert set(built["version"]) == set(gen.ENGLISH), tag
        assert built["site"].nunique() == N_SITES, tag


@needs_built
def test_sunk_cost_reproduces_every_sites_n_mean_and_sd() -> None:
    built, paper = _built("sunk_cost"), _sheet("Sunk Costs")
    for site, g in built.groupby("site"):
        paid_text = g["condition"].str.contains("paid handsomely for")
        paid = g.loc[paid_text, "response_num"]
        free = g.loc[~paid_text, "response_num"]
        x = paper[site]
        assert (len(paid), len(free)) == (x["N (Paid)"], x["N (Free)"]), site
        assert paid.mean() == pytest.approx(x["Mean (Paid)"], abs=1e-9), site
        assert free.mean() == pytest.approx(x["Mean (Free)"], abs=1e-9), site
        assert paid.std() == pytest.approx(x["SD (Paid)"], abs=1e-9), site
        assert free.std() == pytest.approx(x["SD (Free)"], abs=1e-9), site


@needs_built
def test_framing_reproduces_every_sites_four_counts() -> None:
    built, paper = _built("gain_loss_framing"), _sheet("Gain_Loss")
    for site, g in built.groupby("site"):
        gain = g["condition"].str.contains("200 people will be saved")
        assert (gain == (g["factors"].map(lambda f: f["frame"]) == "gain")).all(), site
        certain = g["response_num"] == 1  # Program A or C, the certain one
        x = paper[site]
        assert ((~gain & certain).sum(), (gain & certain).sum()) == (
            x["Count (Loss - Exact outcome)"],
            x["Count (Gain - Exact outcome)"],
        ), site
        assert ((~gain & ~certain).sum(), (gain & ~certain).sum()) == (
            x["Count (Loss - Probability outcome)"],
            x["Count (Gain - Probability outcome)"],
        ), site


@needs_built
def test_category_scales_reproduce_every_sites_four_counts() -> None:
    built, paper = _built("category_scales"), _sheet("Scales")
    for site, g in built.groupby("site"):
        low, r = g["condition"].str.contains('"Up to a half hour"'), g["response_num"]
        assert (low == g["outcome"].str.contains('1 means "Up to a half hour"')).all(), site
        # The paper's split: low scale option 6, high scale options 2-6, are > 2.5 hours.
        more = (low & (r == 6)) | (~low & (r >= 2))
        x = paper[site]
        assert (
            (low & ~more).sum(),
            (~low & ~more).sum(),
            (low & more).sum(),
            (~low & more).sum(),
        ) == (
            x["Count (Less than 2 1/2 hrs - Low category scale)"],
            x["Count (Less than 2 1/2 hrs - High category scale)"],
            x["Count (More than 2 1/2 hrs - Low category scale)"],
            x["Count (More than 2 1/2 hrs - High category scale)"],
        ), site


@needs_built
def test_imagined_contact_reproduces_every_sites_n_and_mean() -> None:
    built, paper = _built("imagined_contact"), _sheet("Imagined Contact")
    # The paper's measure: each person's mean of the four items they answered.
    built["contact"] = built["condition"].str.contains("meeting a Muslim stranger")
    person = built.groupby(["pid", "site", "contact"])["response_num"].mean().reset_index()
    for site, g in person.groupby("site"):
        contact = g.loc[g["contact"], "response_num"]
        control = g.loc[~g["contact"], "response_num"]
        x = paper[site]
        assert (len(contact), len(control)) == (x["N (Contact)"], x["N (Control)"]), site
        assert contact.mean() == pytest.approx(x["Mean (Contact)"], abs=1e-9), site
        assert control.mean() == pytest.approx(x["Mean (Control)"], abs=1e-9), site


def _authors_extra(tag: str, var_of_arm: dict[int, str]) -> pd.DataFrame:
    """People with no built row whose typed answer the authors read anyway (their value)."""
    coded = pd.read_csv(gen.data_path(tag)).set_index("pid")
    people = gen.deposit()
    rows = []
    for pid, row in coded[coded["answer"].isna()].iterrows():
        value = people.loc[float(pid), f"clean_{var_of_arm[int(row['arm'])]}"]
        if pd.notna(value):
            rows.append({"pid": pid, "site": row["site"], "arm": int(row["arm"]), "value": value})
    return pd.DataFrame(rows)


@needs_built
def test_gamblers_fallacy_reproduces_every_site_under_the_authors_own_rules() -> None:
    """Their table, from our rows: square root, answers above 600 dropped (their 3 SD), and
    their grouping, which puts a 0 typed on the three-sixes page in the two-sixes group
    (their condition code was derived from the cleaned answer). Ours keeps the page served,
    so the rule is applied here to reproduce them, not in the build."""
    built, paper = _built("gamblers_fallacy"), _sheet("Gambler's Fallacy")
    ours = pd.DataFrame(
        {
            "site": built["site"],
            "arm": np.where(built["condition"].str.contains("all three come up 6's"), 1, 2),
            "sq": np.sqrt(built["response_num"].astype(float)),
            "raw": built["response_num"],
        }
    )
    ours = ours[ours["raw"] <= 600]
    extra = _authors_extra("gamblers_fallacy", {1: "gamblerfallacya", 2: "gamblerfallacyb"})
    # Three answers we do not read as numbers ("5-10", "0-100", "1.2"); they did.
    assert len(extra) == 3
    extra = extra.rename(columns={"value": "sq"})
    rows = pd.concat([ours, extra[["site", "arm", "sq"]]], ignore_index=True)
    rows["three"] = (rows["arm"] == 1) & (rows["sq"] > 1e-3)
    for site, g in rows.groupby("site"):
        t = g.loc[g["three"], "sq"]
        w = g.loc[~g["three"], "sq"]
        x = paper[site]
        assert (len(t), len(w)) == (x["N (Three6)"], x["N (Two6)"]), site
        assert t.mean() == pytest.approx(x["Mean (Three6)"], abs=1e-9), site
        assert w.mean() == pytest.approx(x["Mean (Two6)"], abs=1e-9), site
        assert t.std() == pytest.approx(x["SD (Three6)"], abs=1e-9), site
        assert w.std() == pytest.approx(x["SD (Two6)"], abs=1e-9), site


@needs_built
def test_everest_reproduces_every_feet_sites_n_and_every_value_the_authors_kept() -> None:
    """Feet sites: answers strictly between the anchors, plus the 19 they read and we do
    not ("26, 411", "29000.00" ...), give their N in each arm. Meter sites: their trimming
    follows no rule we can recover (some 12,500 m answers kept, others not), so we check
    their kept N against their own cleaned file, and every value they kept against ours."""
    built, paper = _built("anchoring_everest"), _sheet("Anchoring3")
    built["units"] = built["factors"].map(lambda f: f["units"])
    built["high"] = built["condition"].str.contains("Mount Everest is shorter than")
    assert (built["high"] == (built["factors"].map(lambda f: f["anchor"]) == "high")).all()
    extra = _authors_extra("anchoring_everest", {1: "anchoring3a", 2: "anchoring3b"})
    feet_sites = sorted(built.loc[built["units"] == "feet", "site"].unique())
    assert len(feet_sites) == 26
    assert len(extra[extra["site"].isin(feet_sites)]) == 19
    for site in feet_sites:
        g = built[built["site"] == site]
        inside = g[(g["response_num"] > 2000) & (g["response_num"] < 45500)]
        e = extra[extra["site"] == site]
        high = int(inside["high"].sum()) + int((e["arm"] == 2).sum())
        low = int((~inside["high"]).sum()) + int((e["arm"] == 1).sum())
        x = paper[site]
        assert (high, low) == (x["N (High)"], x["N (Low)"]), site
    people = gen.deposit()
    for site in sorted(set(built["site"]) - set(feet_sites)):
        here = people[people["referrer"] == site]
        x = paper[site]
        n_high = int(here["clean_anchoring3b"].notna().sum())
        n_low = int(here["clean_anchoring3a"].notna().sum())
        assert (n_high, n_low) == (x["N (High)"], x["N (Low)"]), site
    for _, row in built.iterrows():
        var = "clean_anchoring3b" if row["high"] else "clean_anchoring3a"
        theirs = people.loc[float(row["pid"]), var]
        if pd.notna(theirs):
            factor = 1.0 if row["units"] == "feet" else FEET_PER_METER
            assert row["response_num"] * factor == pytest.approx(theirs, rel=1e-9), row["pid"]


@needs_raw
def test_typed_answers_above_the_cap_are_dropped_and_counted() -> None:
    """rich, 10 Dec 2026: cap the typed answers so joke numbers do not set the range."""
    g = gen.prep("gamblers_fallacy")
    assert sum(g.dropped_over_cap.values()) == 19
    assert g.frame["answer"].max() <= gen.CAP["gamblers_fallacy"]
    a = gen.prep("anchoring_everest")
    assert sum(a.dropped_over_cap.values()) == 65
    feet = a.frame.loc[a.frame["units"] == 1, "answer"]
    meters = a.frame.loc[a.frame["units"] == 2, "answer"]
    assert feet.max() <= gen.CAP["feet"] and meters.max() <= gen.CAP["meters"]
