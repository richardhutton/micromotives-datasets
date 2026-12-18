"""The osf_huz4q recipes (COVID-19 myth-busting, three correction formats) and their checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes, and
  every poster's words are the paper's Table SI.M.1 (the generator's check_instrument);
- each arm shows its own format's eleven graphics and no other format's words;
- the deposit's item numbers follow Table SI.M.1's order, as far as the data can show it;
- every built answer is the deposit's, for the right person, timepoint, format and myth;
- the answer key: the preprint's RQ1 bounds (each format lowers agreement immediately and
  after the delay, with a partial return) and its RQ2 format-by-baseline effects at each
  timepoint, main and replication, from the BUILT rows.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_huz4q.py"
RAW = REPO / "data" / "raw" / "osf_huz4q"
RECIPES = {
    "main_before": REPO / "recipes" / "osf_huz4q_main_before.yaml",
    "replication_before": REPO / "recipes" / "osf_huz4q_replication_before.yaml",
    "main_corrected": REPO / "recipes" / "images" / "osf_huz4q_main_corrected.yaml",
    "replication_corrected": REPO / "recipes" / "images" / "osf_huz4q_replication_corrected.yaml",
}
BUILT = {
    "main_before": REPO / "data" / "processed" / "osf_huz4q_main_before.parquet",
    "replication_before": REPO / "data" / "processed" / "osf_huz4q_replication_before.parquet",
    "main_corrected": REPO / "data" / "processed" / "images" / "osf_huz4q_main_corrected.parquet",
    "replication_corrected": REPO
    / "data"
    / "processed"
    / "images"
    / "osf_huz4q_replication_corrected.parquet",
}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_huz4q", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not (RAW / "myth_data.csv").exists(), reason="osf_huz4q not fetched")
needs_built = pytest.mark.skipif(
    not (all(p.exists() for p in BUILT.values()) and (RAW / "myth_data.csv").exists()),
    reason="osf_huz4q not built",
)

# Read off the paper's Table SI.M.1 by eye: myth 3 (lockdowns) as each format shows it.
OWN = {
    "fact_myth": "Some people wrongly believe that lockdowns don't work.",
    "fact_only": "Lockdowns can slow COVID-19 transmission.\nLockdowns limit contact",
    "question_answer": "Do lockdowns slow COVID-19 transmission?\nYes. Lockdowns limit contact",
}
# ... and two agreement questions, word-for-word
QUESTION = {
    2: "I do not believe that lockdowns are effective.",
    5: "It is mandatory for me to have my COVID-19 vaccination",
}
FORMAT_NAME = {
    "fact-myth": "fact_myth",
    "fact-only": "fact_only",
    "question-answer": "question_answer",
}


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    for p, text in gen.outputs().items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


def test_each_arm_shows_its_own_format() -> None:
    for name in ("main_corrected", "replication_corrected"):
        for arm in load(RECIPES[name]).condition.arms:
            fmt = arm.factors["format"]
            assert OWN[fmt] in arm.text, (name, fmt)
            # no other format's distinctive words (fact-only's are inside fact-myth's)
            if fmt != "fact_myth":
                assert OWN["fact_myth"] not in arm.text
            if fmt != "question_answer":
                assert OWN["question_answer"] not in arm.text
                assert "?\n" not in arm.text  # no question ends a line
            assert arm.text.count("<image>") == len(arm.images) == 11
            assert all(i.endswith(fmt) for i in arm.images)
            later = arm.factors.get("timing") == "6_to_20_days_later"
            assert arm.text.startswith(gen.LEAD_LATER if later else gen.LEAD_NOW)
    for name in ("main_before", "replication_before"):
        (arm,) = load(RECIPES[name]).condition.arms
        assert arm.raws == [1, 2, 3] and arm.text == gen.SENTINEL
    for name, path in RECIPES.items():
        r = load(path)
        for k, q in QUESTION.items():
            assert r.outcomes[k].question == q, name
        assert all(o.scale.min == 1 and o.scale.max == 6 for o in r.outcomes)


@pytest.fixture(scope="module")
def rows() -> dict[str, pd.DataFrame]:
    out = {}
    for name, p in BUILT.items():
        d = pd.read_parquet(p)
        d["subject"] = d["participant_id"].str.split("_").str[-1]
        d["format"] = d["factors"].map(lambda f: (f or {}).get("format"))
        d["timing"] = d["factors"].map(lambda f: (f or {}).get("timing"))
        out[name] = d
    return out


def _raw(name: str) -> pd.DataFrame:
    """The deposit, read here independently of the generator."""
    d = pd.read_csv(RAW / name, dtype={"subject": str, "pid": str})
    d["subject"] = d["subject"].str.strip()
    return d[d["claim"] == "myth"]


@needs_built
def test_item_order_matches_the_table(rows: dict[str, pd.DataFrame]) -> None:
    for name in ("main_before", "replication_before"):
        w = rows[name].pivot(index="subject", columns="task_num", values="response_num")
        c = w.corr()
        # the two vaccine statements (items 6 and 11)
        assert c[5].drop(5).idxmax() == 10, name
        # lockdowns (3) correlates most with masks reduce spread (9); flu deaths (5) has
        # both among its three strongest correlates
        assert c[2].drop(2).idxmax() == 8, name
        assert {2, 8} <= set(c[4].drop(4).sort_values(ascending=False).index[:3]), name


@needs_built
def test_every_answer_is_the_deposits(rows: dict[str, pd.DataFrame]) -> None:
    main = _raw("myth_data.csv")
    main = main[main["pid"] != "1491575400"]
    main = main[~((main["subject"] == "1571") & (main["time"] == 3))]
    rep = _raw("partial_data.csv")
    rep_name = {1: "fact-myth", 2: "fact-only", 3: "question-answer"}
    for name, raw, times in (
        ("main_before", main, {1: None}),
        ("main_corrected", main, {2: "immediately", 3: "6_to_20_days_later"}),
        ("replication_before", rep, {1: None}),
        ("replication_corrected", rep, {2: None}),
    ):
        d = rows[name]
        r = raw[raw["time"].isin(times) & raw["agreement"].notna()].copy()
        if "correction.name" not in r:
            r["correction.name"] = r["correction"].map(rep_name)
        key = ["subject", "task_num", "timing"]
        r["task_num"] = r["item"] - 1
        r["timing"] = r["time"].map(times)
        m = d.merge(r, on=key, how="outer", indicator=True, validate="one_to_one")
        assert (m["_merge"] == "both").all(), (name, m["_merge"].value_counts())
        assert (m["response_num"] == m["agreement"]).all(), name
        if name.endswith("corrected"):
            assert (m["format"] == m["correction.name"].map(FORMAT_NAME)).all(), name
    assert len(rows["main_before"]) == 22232 and len(rows["main_corrected"]) == 36383
    assert len(rows["replication_before"]) == 22906
    assert len(rows["replication_corrected"]) == 22876


def _change(before: pd.DataFrame, after: pd.DataFrame, people: set[str]) -> pd.Series:
    """Mean agreement before minus after, by format, over the given people."""
    fmt = after.drop_duplicates("subject").set_index("subject")["format"]
    b = before[before["subject"].isin(people)].copy()
    b["format"] = b["subject"].map(fmt)
    a = after[after["subject"].isin(people)]
    out: pd.Series = (
        b.groupby("format")["response_num"].mean() - a.groupby("format")["response_num"].mean()
    )
    return out


def _slopes(before: pd.DataFrame, after: pd.DataFrame, people: set[str]) -> dict[str, float]:
    """OLS agreement ~ format x baseline (question-answer the reference): the slope differences."""
    b = before[["subject", "task_num", "response_num"]].rename(columns={"response_num": "base"})
    t = after[after["subject"].isin(people)].merge(b, on=["subject", "task_num"])
    base = t["base"].to_numpy(dtype=float)
    x = [np.ones(len(t)), base]
    for f in ("fact_only", "fact_myth"):
        on = (t["format"] == f).to_numpy(dtype=float)
        x += [on, on * base]
    y = t["response_num"].to_numpy(dtype=float)
    beta = np.linalg.lstsq(np.column_stack(x), y, rcond=None)[0]
    fo, fm = float(beta[3]), float(beta[5])
    # the preprint's contrasts: QA vs FO and QA vs FM (QA reference), FO vs FM (FO reference)
    return {"qa_fo": fo, "qa_fm": fm, "fo_fm": fm - fo}


@needs_built
def test_answer_key_rq1_each_format_corrects(rows: dict[str, pd.DataFrame]) -> None:
    mb, mc = rows["main_before"], rows["main_corrected"]
    t1, t2 = mc[mc["timing"] == "immediately"], mc[mc["timing"] == "6_to_20_days_later"]
    done = set(t2["subject"])
    assert len(done) == 1288
    assert t2.drop_duplicates("subject")["format"].value_counts().to_dict() == {
        "question_answer": 441,
        "fact_only": 431,
        "fact_myth": 416,
    }
    drop1, drop2 = _change(mb, t1, done), _change(mb, t2, done)
    rise = drop1 - drop2
    # preprint: baseline vs timepoints 1 and 2, all beta > 0.30; timepoint 1 to 2, all > 0.18
    assert (drop1.round(2) >= 0.30).all() and (drop2.round(2) >= 0.30).all(), (drop1, drop2)
    assert (rise > 0.18).all(), rise
    rep = _change(rows["replication_before"], rows["replication_corrected"],
                  set(rows["replication_corrected"]["subject"]))  # fmt: skip
    assert (rep.round(2) >= 0.43).all(), rep  # replication: all |beta| > 0.43


@needs_built
def test_answer_key_rq2_formats_differ_at_high_baseline(rows: dict[str, pd.DataFrame]) -> None:
    mb, mc = rows["main_before"], rows["main_corrected"]
    t1, t2 = mc[mc["timing"] == "immediately"], mc[mc["timing"] == "6_to_20_days_later"]
    done = set(t2["subject"])
    s1, s2 = _slopes(mb, t1, done), _slopes(mb, t2, done)
    # timepoint 1: QA vs FO 0.040 (p .022); QA vs FM < .001 (p .97); FO vs FM -0.051 (p .0059)
    assert abs(s1["qa_fo"] - 0.040) < 0.005, s1
    assert abs(s1["qa_fm"]) < 0.01, s1
    assert s1["fo_fm"] < -0.02, s1
    # timepoint 2: QA vs FM 0.040 (p .031); QA vs FO 0.0075 (p .70); FO vs FM 0.025 (p .10)
    assert abs(s2["qa_fm"] - 0.040) < 0.006, s2
    assert abs(s2["qa_fo"]) < 0.02, s2
    assert s2["fo_fm"] > 0.02, s2
    rb, rc = rows["replication_before"], rows["replication_corrected"]
    sr = _slopes(rb, rc, set(rc["subject"]))
    # replication: QA vs FO 0.053 (p .0075); QA vs FM -0.0028 (p .84); FO vs FM -0.061 (p < .001)
    assert sr["qa_fo"] > 0.02 and abs(sr["qa_fm"]) < 0.01 and sr["fo_fm"] < -0.02, sr
