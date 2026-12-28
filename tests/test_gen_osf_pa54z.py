"""The osf_pa54z recipes (Koppel, Lindkvist & Tinghög, economic games under three payment schemes).

The generator reads every screen's words from the fielded .qsf files and codes the deposit's
two csv files. These tests stop a hand edit drifting from it, and check the facts the rows
rest on, each from the raw deposit and not through the generator's own coding:

- the recipes and coded files are what the generator writes;
- every built row's arm and answer equal the deposit's, re-derived here from the csv's own
  strings with maps written out in this file (cond, Option A/B, Accept/Reject, amounts as
  typed), and no answer in the deposit is missing from the build;
- each strategy-method row names the line its answer came from: the k-th responder column
  names the k-th offer band, the receiver columns name £0.3/£0.6/£0.9 (or £3/£6/£9), and
  the deposit's own README ties each column to its band;
- each arm's condition carries that scheme's introduction and reminder and no other's, and
  no outcome cites a task letter;
- the authors' printed per-scheme Ns and means for every game reproduce from the BUILT rows
  with their own transformations, and those printed numbers are read here from the knitted
  analysis output, not only from the generator's copy.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_pa54z.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_pa54z", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_pa54z"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.S1.csv.exists(), reason="osf_pa54z not fetched")
NAMES = ["study1", "study2"]

# Written out here, from the .qsf and the README, independently of the generator.
CONDITION = {"hyp": 0, "one_inc": 1, "all_inc": 2}
PD_CODE = {"Option A": 1, "Option B": 2}
UG_CODE = {"Accept": 1, "Reject": 2}
UG_COLS = [f"UG_responder_{k}" for k in range(1, 12)]
TG_COLS = ["TG_reciever_03", "TG_reciever_06", "TG_reciever_09"]
TASKS = ["DG", "PGG", "PD", "UG_proposer", *UG_COLS, "TG_sender", *TG_COLS]
BANDS = {
    "study1": [
        "0-9 pence",
        "10-19 pence",
        "20-29 pence",
        "30-39 pence",
        "40-49 pence",
        "50 pence",
        "51-60 pence",
        "61-70 pence",
        "71-80 pence",
        "81-90 pence",
        "91-100 pence",
    ],
    "study2": [
        "0-0.99 pounds",
        "1.00-1.99 pounds",
        "2.00-2.99 pounds",
        "3.00-3.99 pounds",
        "4.00-4.99 pounds",
        "5.00 pounds",
        "5.01-6.00 pounds",
        "6.01-7.00 pounds",
        "7.01-8.00 pounds",
        "8.01-9.00 pounds",
        "9.01-10 pounds",
    ],
}
TRANSFERS = {"study1": ["£0.3", "£0.6", "£0.9"], "study2": ["£3", "£6", "£9"]}
# Box maxima: the stake (DG, PGG, offer), the endowment (sender), and the receiver's boxes.
MAXIMA = {
    "study1": {"stake": 100, "send": 90, "rec": [180, 270, 360]},
    "study2": {"stake": 10, "send": 9, "rec": [9, 18, 27]},
}
# The authors' midpoints for the minimum acceptable offer, band by band (their Rmd).
MAO = {
    "study1": [5, 15, 25, 35, 45, 50, 55, 65, 75, 85, 95],
    "study2": [0.5, 1.5, 2.5, 3.5, 4.5, 5.0, 5.5, 6.5, 7.5, 8.5, 9.5],
}


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"osf_pa54z_{name}.parquet"
    if not path.exists():
        pytest.skip(f"osf_pa54z_{name} not built")
    df = pd.read_parquet(path)
    df["participant"] = df["participant_id"].str.split(":").str[-1]
    return df


def raw(name: str) -> pd.DataFrame:
    df = pd.read_csv(gen.STUDIES[name].csv)
    df.insert(0, "participant", [f"s{name[-1]}_{i}" for i in range(1, len(df) + 1)])
    return df


def test_one_recipe_per_experiment() -> None:
    got = sorted(p.stem for p in (REPO / "recipes").glob("osf_pa54z_*.yaml"))
    assert got == ["osf_pa54z_study1", "osf_pa54z_study2"]


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_and_coded_file_are_what_the_generator_writes(name: str) -> None:
    study = gen.STUDIES[name]
    assert gen.recipe_path(study).read_text() == gen.render(study)
    load(gen.recipe_path(study))
    assert (gen.RAW / study.data_file).read_text() == gen.prep(study).to_csv(index=False)


# ---------------------------------------------------------------------------
# Arm and answers, re-derived from the deposit
# ---------------------------------------------------------------------------


def expected(name: str) -> pd.DataFrame:
    """Every answer in the deposit, long: participant, condition_num, task_num, answer."""
    df = raw(name)
    coded = df[["participant"]].copy()
    coded["condition_num"] = df["cond"].map(CONDITION)
    for var in TASKS:
        col = df[var]
        if var == "PD":
            coded[var] = col.map(PD_CODE)
        elif var in UG_COLS:
            coded[var] = col.map(UG_CODE)
        else:
            coded[var] = col
    assert coded["condition_num"].notna().all()
    long = coded.melt(id_vars=["participant", "condition_num"], var_name="var", value_name="ans")
    long = long.dropna(subset=["ans"])
    long["task_num"] = long["var"].map({v: i for i, v in enumerate(TASKS)})
    return long


def compare(rows: pd.DataFrame, exp: pd.DataFrame) -> None:
    m = rows.merge(exp, on=["participant", "task_num"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts().to_dict()
    assert (m["condition_num_x"] == m["condition_num_y"]).all(), "arm differs"
    assert np.allclose(m["response_num"].astype(float), m["ans"].astype(float), atol=1e-9), (
        "answer differs"
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_every_built_answer_and_arm_equals_the_deposit(name: str) -> None:
    rows = built(name)
    exp = expected(name)
    assert len(rows) == len(exp)
    assert rows["participant"].nunique() == gen.STUDIES[name].n
    compare(rows, exp)


@needs_raw
def test_the_comparison_fails_when_arms_or_answers_are_swapped() -> None:
    rows = built("study1")
    exp = expected("study1")
    swapped = rows.copy()
    swapped["condition_num"] = swapped["condition_num"].map({0: 1, 1: 0, 2: 2})
    with pytest.raises(AssertionError, match="arm differs"):
        compare(swapped, exp)
    flipped = rows.copy()
    ug = flipped["task_num"].between(4, 14)
    flipped.loc[ug, "response_num"] = 3 - flipped.loc[ug, "response_num"]
    with pytest.raises(AssertionError, match="answer differs"):
        compare(flipped, exp)


@needs_raw
def test_study1_receivers_answer_beyond_the_tripled_transfer() -> None:
    """The scale is the box's range: 82 answers from 40 receivers exceed the tripled amount."""
    df = raw("study1")
    over = pd.DataFrame({c: df[c] > 3 * t for c, t in zip(TG_COLS, [30, 60, 90], strict=True)})
    assert int(over.to_numpy().sum()) == 82
    assert int(over.any(axis=1).sum()) == 40


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_study2_amounts_keep_their_pence(name: str) -> None:
    rows = built(name)
    amounts = rows[~rows["task_num"].isin([2, *range(4, 15)])]
    if name == "study1":
        assert (amounts["outcome_type"] == "wide_numeric").all()
        assert (amounts["response_num"] == amounts["response_num"].round()).all()
    else:
        assert (amounts["outcome_type"] == "decimal_amount").all()
        assert (amounts["scale_decimals"] == 2).all()
        assert (amounts["response_num"] != amounts["response_num"].round()).sum() > 100


# ---------------------------------------------------------------------------
# What each row says
# ---------------------------------------------------------------------------


def strategy_label(text: str) -> str:
    found = re.findall(r'Report only (?:your choice|the amount) for "([^"]*)"', text)
    assert len(found) == 1, text[-200:]
    return str(found[0])


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_each_strategy_row_names_its_own_line(name: str) -> None:
    rows = built(name)
    readme = re.sub(
        r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (gen.RAW / "README.html").read_text()))
    )
    readme = readme.replace("\u2013", "-")
    for k, (col, band) in enumerate(zip(UG_COLS, BANDS[name], strict=True)):
        texts = rows.loc[rows["task_num"] == 4 + k, "outcome"].unique()
        assert len(texts) == 1
        assert strategy_label(texts[0]) == f"The proposer offers {band}."
        # The README says which band each column holds (GBP in Study 2's README).
        lo = band.split(" ")[0]
        assert re.search(rf"{col} UG responder choice for offers of {re.escape(lo)}", readme)
    for col, amount in zip(TG_COLS, TRANSFERS[name], strict=True):
        texts = rows.loc[rows["task_num"] == TASKS.index(col), "outcome"].unique()
        assert len(texts) == 1
        assert strategy_label(texts[0]) == f"The sender transfers {amount} to you."
    others = rows.loc[~rows["task_num"].isin(range(4, 15)) & ~rows["task_num"].isin([16, 17, 18])]
    assert not others["outcome"].str.contains("Report only").any()


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_each_arm_carries_its_own_scheme_and_no_task_letter(name: str) -> None:
    rows = built(name)
    marks = {
        0: "imagine that you influence",
        1: "made in one, randomly drawn, task",
        2: "made in all tasks",
    }
    for arm, cond in rows.groupby("condition_num")["condition"]:
        texts = cond.unique()
        assert len(texts) == 1
        text = texts[0]
        assert text.count(marks[int(arm)]) == 2, "the introduction and the reminder"
        assert all(m not in text for a, m in marks.items() if a != arm)
        assert text.startswith("In this study, you are going to complete a series of tasks")
    assert not rows["outcome"].str.contains(r"\bTask [A-E]\b").any()
    assert not rows["outcome"].str.contains("following table").any()


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_persona_refusals_are_blank_and_bands_are_harmonised(name: str) -> None:
    rows = built(name).drop_duplicates("participant")
    persona = rows["persona"].map(json.loads)
    df = raw(name).set_index("participant").loc[rows["participant"]]
    gender = persona.map(lambda p: p["gender"]).to_numpy()
    refused = (df["gender"] == "Prefer not to say").to_numpy()
    assert all(pd.isna(g) for g in gender[refused])
    assert all(g == r for g, r in zip(gender[~refused], df["gender"][~refused], strict=True))
    income = persona.map(lambda p: p["income"])
    assert income.dropna().str.contains("£").all()
    assert income.isna().sum() == (df["income"] == "Prefer not to say").sum()
    prior = persona.map(lambda p: p["extra"].get(gen.PRIOR_FIELD))
    assert prior.isna().sum() == (df["previous_experience"] == "Unsure/Don't know").sum()


# ---------------------------------------------------------------------------
# The authors' printed numbers, from the BUILT rows
# ---------------------------------------------------------------------------


def knitted_reference(name: str) -> dict[str, dict[str, tuple[int, str]]]:
    """measure -> cond -> (n, mean as printed), read from the knitted analysis output."""
    path = gen.RAW / f"Study_{name[-1]}__Data_and_code__analysis_code_{name}.html"
    s = re.sub(
        r"<script.*?</script>|<style.*?</style>|<img[^>]*>", "", path.read_text(), flags=re.S
    )
    s = re.sub(r"</tr>|<br>|</p>|</pre>|</h\d>", "\n", s)
    s = re.sub(r"</t[dh]>", " | ", s)
    text = re.sub(r"\n\s*\n+", "\n", html.unescape(re.sub(r"<[^>]+>", "", s)))
    names = {
        "desc_dg": "DG_perc",
        "desc_pgg": "PGG_perc",
        "desc_trust_send": "TG_sent_perc",
        "desc_ug_prop": "UG_prop_perc",
        "desc_ultimatum_p2": "UG_res_mao",
        "desc_pd": "PD_A",
    }
    out: dict[str, dict[str, tuple[int, str]]] = {}
    rec_seen = 0
    for m in re.finditer(r"(desc_\w+)\[4:\d\] <- round", text):
        seg = text[m.end() : m.end() + 1500]
        found = re.findall(
            r"(hyp|one_inc|all_inc) \| \n(?:\w+ \| \n)?(\d+) \| \n(?:[\w ]+ \| \n)?(-?[\d.]+) \| ",
            seg,
        ) or re.findall(r"## \d (hyp|one_inc|all_inc)\s+\w+\s+(\d+)\s+(-?[\d.]+)", seg)
        key = m.group(1)
        if key == "desc_trust_rec":
            key = ["TG_rec_perc", "TG_rec_09_perc"][rec_seen]
            rec_seen += 1
        elif key in names:
            key = names[key]
        else:
            continue
        out[key] = {c: (int(n), v) for c, n, v in found}
    return out


def measures(name: str) -> dict[str, pd.DataFrame]:
    """Each measure per participant with its scheme, as the authors' Rmd computes it."""
    rows = built(name)
    wide = rows.pivot(index="participant", columns="task_num", values="response_num")
    cond = rows.groupby("participant")["condition_num"].first()
    scheme = cond.map({v: k for k, v in CONDITION.items()})
    mx = MAXIMA[name]
    stake, send = mx["stake"], mx["send"]

    def col(var: str) -> pd.Series:
        return wide[TASKS.index(var)]

    sent = col("TG_sender").dropna()
    step = send / 3
    sent_r = np.select(
        [sent <= step / 2, sent <= 3 * step / 2, sent <= 5 * step / 2], [0, step, 2 * step], send
    )
    rec = wide[[TASKS.index(c) for c in TG_COLS]].dropna()
    acc = (wide[[TASKS.index(c) for c in UG_COLS]].dropna() == 1).astype(int)
    first = acc.to_numpy().argmax(axis=1) + 1  # R's 1-based column of the first accept
    any_acc = acc.sum(axis=1) >= 1
    inconsistent = acc.sum(axis=1) < 11 - first
    mao = pd.Series(np.array(MAO[name])[first - 1], index=acc.index).where(any_acc & ~inconsistent)
    values = {
        "DG_perc": col("DG") / stake * 100,
        "PGG_perc": col("PGG") / stake * 100,
        "UG_prop_perc": col("UG_proposer").dropna() / stake * 100,
        "TG_sent_perc": pd.Series(sent_r / send * 100, index=sent.index),
        "TG_rec_perc": rec.sum(axis=1) / sum(mx["rec"]) * 100,
        "TG_rec_09_perc": rec[TASKS.index("TG_reciever_09")] / mx["rec"][2] * 100,
        "UG_res_mao": mao.dropna(),
        "PD_A": (col("PD") == 1).astype(float),
    }
    return {k: pd.DataFrame({"v": v, "scheme": scheme.loc[v.index]}) for k, v in values.items()}


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_the_generators_reference_is_the_knitted_output(name: str) -> None:
    printed = knitted_reference(name)
    ref = gen.REFERENCE[name]
    assert set(printed) == set(ref)
    for key, by_cond in ref.items():
        for cond, (n, mean) in by_cond.items():
            pn, pv = printed[key][cond]
            assert (pn, float(pv)) == (n, mean), (key, cond)


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_the_authors_numbers_reproduce_from_the_built_rows(name: str) -> None:
    printed = knitted_reference(name)
    got = measures(name)
    for key, by_cond in printed.items():
        for cond, (n, shown) in by_cond.items():
            places = len(shown.split(".")[1]) if "." in shown else 0
            d = got[key]
            v = d.loc[d["scheme"] == cond, "v"]
            assert len(v) == n, (key, cond, len(v), n)
            assert abs(v.mean() - float(shown)) <= 0.5 * 10**-places + 1e-9, (
                key,
                cond,
                v.mean(),
                shown,
            )
