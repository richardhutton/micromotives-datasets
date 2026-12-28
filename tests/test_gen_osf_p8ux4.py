"""The osf_p8ux4 recipe (Canfield group, greener electricity defaults, US Sawtooth CBC, Study 2).

The generator reads the words from the Sawtooth printout and each person's 15 tasks from the
design files and the deposit. These tests stop a hand edit drifting from it and check the
facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, every row's table states the levels the DESIGN FILE gives that
  person's design version and task, re-derived here from the deposit and the design files
  with this file's own code-to-label table, its default column is the version's, and its
  answer is the deposit's;
- the words carry no position, count, practice task or survey mechanics, and ccadefault's
  script error (PV box twice, no cost box) is rendered as fielded;
- from the BUILT rows, the authors' aggregate logit (Sawtooth LCA, one group) for each
  version: log-likelihood and raw utilities, pinned from their workbooks.

The logit cannot see the condition TEXT (ledger 114); the table test is what looks at that.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_p8ux4.py"
RAW = REPO / "data" / "raw" / "osf_p8ux4"
DEPOSIT = RAW / "Study2_Data.csv"
BUILT = REPO / "data" / "processed" / "osf_p8ux4.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_p8ux4", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_p8ux4"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not DEPOSIT.exists(), reason="osf_p8ux4 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="osf_p8ux4 not built")

# This file's own reading of the design codes, from the printout's tasks (pp. 21-35, 54-68).
RENEWABLE = {"basic15": {1: 30, 2: 60, 3: 100}, "ccadefault": {1: 15, 2: 60, 3: 100}}
PV = {1: "Yes", 2: "No"}
COST = {1: "No Change", 2: "20% Increase", 3: "40% Increase", 4: "60% Increase"}
ENGAGEMENT = {1: "Low", 2: "Medium", 3: "High"}
DURATION = {1: "3 days", 2: "10 days", 3: "30 days", 4: "60 days"}
HEADER = {
    "basic15": "| Option A | Option B | Default Option",
    "ccadefault": "| Option 1 | Option 2 | Default Option",
}
DEFAULT_RENEWABLE = {"basic15": 15, "ccadefault": 30}
FACTOR_ROWS = [
    "Renewable Content",
    "PV Installation",
    "Annual Electricity Cost",
    "Engagement Level",
    "Procurement Duration",
]


def bar(pct: int) -> str:
    return "100%" if pct == 100 else f"{pct}% / {100 - pct}%"


@functools.cache
def _deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, encoding="utf-8-sig", low_memory=False)


@functools.cache
def _design(v: str) -> pd.DataFrame:
    return pd.read_csv(RAW / f"Study_2_{v}_Design.csv").set_index(["Version", "Task", "Concept"])


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _column(v: str, concept_row: pd.Series) -> list[str]:
    return [
        bar(RENEWABLE[v][int(concept_row["Att 1 - Utility"])]),
        PV[int(concept_row["Att 2 - PV"])],
        COST[int(concept_row["Att 3 - Cost"])],
        ENGAGEMENT[int(concept_row["Att 4 - Engagement"])],
        DURATION[int(concept_row["Att 5 - Duration"])],
    ]


def _table(condition: str) -> tuple[str, list[list[str]]]:
    lines = condition.split("\n\n")[-1].split("\n")
    rows = [ln.split(" | ") for ln in lines[1:]]
    return lines[0], rows


def _expected_tasks() -> dict[tuple[int, int], tuple[str, str, list[list[str]], int]]:
    """(sys_RespNum, task 1-15) -> (version, header, five table rows, answer), from the deposit
    and the design files alone."""
    out = {}
    dep = _deposit()
    for v in ("basic15", "ccadefault"):
        d = _design(v)
        for rec in dep[dep[f"sys_CBCVersion_{v}"].notna()].to_dict("records"):
            dv = int(rec[f"sys_CBCVersion_{v}"])
            for t in range(1, 16):
                a, b = _column(v, d.loc[(dv, t, 1)]), _column(v, d.loc[(dv, t, 2)])
                default = [bar(DEFAULT_RENEWABLE[v]), "No", "No Change", "Low", "3 days"]
                rows = [[name, a[i], b[i], default[i]] for i, name in enumerate(FACTOR_ROWS)]
                out[(int(rec["sys_RespNum"]), t)] = (
                    v,
                    HEADER[v],
                    rows,
                    int(rec[f"{v}_Random{t}"]),
                )
    return out


# --- the recipe is what the generator writes ------------------------------------------------


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


# --- the words ------------------------------------------------------------------------------


def test_fixed_words_cite_no_position_count_practice_or_mechanics() -> None:
    for v in gen.VERSIONS:
        text = gen.introduction(v)
        for banned in (
            "16 sets",
            " of 16",
            "next page",
            "next four pages",
            "Click next",
            "hover",
            "guided example",
            "please select option",
            "Please take your time",
            "True or False",
            "NOT a factor",
            "community choice",
        ):
            assert banned.lower() not in text.lower(), (v, banned)
        assert text.startswith("Imagine you have moved to a new home")
        assert text.endswith("without considering the likelihood of the choice's occurence.")


def test_ccadefault_renders_its_tutorial_as_fielded() -> None:
    """The script error (ledger 156): PV box twice, no cost box; basic15 has each box once."""
    basic, cca = gen.introduction("basic15"), gen.introduction("ccadefault")
    for box in gen.BOX.values():
        assert basic.count(box) == 1
    assert cca.count(gen.BOX["pv"]) == 2
    assert gen.BOX["cost"] not in cca
    assert "- PV installation\n" in cca and "- PV Installation\n" in basic


@needs_raw
def test_the_printout_names_no_community_choice_aggregation() -> None:
    text = " ".join(gen.page_text(p) for p in range(1, gen.n_pages() + 1)).lower()
    assert "community choice" not in text and "aggregat" not in text
    assert "state-level requirements" in text  # the US wording that IS there, both versions


@needs_raw
def test_instrument_check_passes() -> None:
    gen.check_instrument()


# --- the rows: each states its own task -----------------------------------------------------


@needs_raw
@needs_built
def test_every_row_states_the_task_the_design_file_gives_that_person() -> None:
    built = _built()
    want = _expected_tasks()
    assert len(want) == 605 * 15
    seen = set()
    for r in built.itertuples(index=False):
        resp = int(r.participant_id.split(":", 1)[1])
        key = (resp, int(r.task_num) + 1)
        v, header, rows, answer = want[key]
        got_header, got_rows = _table(r.condition)
        assert got_header == header, key
        assert got_rows == rows, key
        assert r.condition.startswith(gen.introduction(v)), key
        assert int(r.response_num) == answer, key
        seen.add(key)
    # Every task is built once, bar the one table a person met twice (its second showing).
    missing = set(want) - seen
    assert len(missing) == 1 and len(built) == len(seen) == 605 * 15 - 1
    ((resp, t),) = missing
    first = next(k for k in want if k[0] == resp and k[1] < t and want[k][2] == want[(resp, t)][2])
    assert first in seen


@needs_built
def test_every_row_is_a_three_option_unordered_choice() -> None:
    built = _built()
    assert (built["n_options"] == 3).all()
    assert built["outcome"].str.startswith(gen.QUESTION).all()
    for header, labels in (
        (HEADER["basic15"], ["Option A", "Option B", "Default Option"]),
        (HEADER["ccadefault"], ["Option 1", "Option 2", "Default Option"]),
    ):
        rows = built[built["condition"].str.contains(header, regex=False)]
        assert len(rows) > 4000
        assert all(list(o) == labels for o in rows["options"])


# --- the answer key: the authors' aggregate logit -------------------------------------------

# The workbooks' "1 Group" sheet, Raw Utilities, and Summary log-likelihood (one group).
LCA = {
    "basic15": {
        "ll": -3907.364258,
        "n": 300 * 15,
        "utility": 0.153808,
        "pv_yes": 0.038546,
        "cost": -0.463507,
        "low": 0.125882,
        "medium": 0.05971,
        "duration": -0.102393,
        "none": 0.730917,
    },
    "ccadefault": {
        "ll": -3329.054934,
        "n": 304 * 15,
        "utility": 0.272829,
        "pv_yes": 0.076223,
        "cost": -0.474822,
        "low": 0.092434,
        "medium": 0.043464,
        "duration": -0.128795,
        "none": 1.671057,
    },
}
# Sawtooth's linear values (the workbooks' scenario sheet: Utility 10 for 100%): tens of
# percentage points or days, zero-centred over the version's levels.
LINEAR = {
    "utility": {"basic15": [3.0, 6.0, 10.0], "ccadefault": [1.5, 6.0, 10.0]},
    "cost": [0.0, 2.0, 4.0, 6.0],
    "duration": [0.3, 1.0, 3.0, 6.0],
}


def _mnl(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, float]:
    beta = np.zeros(x.shape[2])
    for _ in range(100):
        v = x @ beta
        p = np.exp(v - v.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        xm = (p[..., None] * x).sum(1)
        grad = (x[np.arange(len(y)), y] - xm).sum(0)
        dev = x - xm[:, None, :]
        hess = -np.einsum("na,nak,nal->kl", p, dev, dev)
        step = np.linalg.solve(hess, grad)
        beta -= step
        if np.abs(step).max() < 1e-12:
            break
    v = x @ beta
    ll = float((v[np.arange(len(y)), y] - np.log(np.exp(v).sum(1))).sum())
    return beta, ll


def _alternative(v: str, f: dict[str, str], side: str) -> list[float]:
    u = np.array(LINEAR["utility"][v])
    c, d = np.array(LINEAR["cost"]), np.array(LINEAR["duration"])
    rc = float(f[f"rc_{side}"].rstrip("%")) / 10
    cost = c[list(COST.values()).index(f[f"cost_{side}"])]
    dur = d[list(DURATION.values()).index(f[f"dur_{side}"])]
    eng = f[f"eng_{side}"]
    return [
        rc - u.mean(),
        1.0 if f[f"pv_{side}"] == "Yes" else -1.0,
        cost - c.mean(),
        {"Low": 1.0, "Medium": 0.0, "High": -1.0}[eng],
        {"Low": 0.0, "Medium": 1.0, "High": -1.0}[eng],
        dur - d.mean(),
        0.0,
    ]


@needs_raw
@needs_built
@pytest.mark.parametrize("version", ["basic15", "ccadefault"])
def test_built_rows_reproduce_the_authors_aggregate_logit(version: str) -> None:
    built = _built()
    dep = _deposit().set_index("sys_RespNum")
    level = {"basic15": "default_15_percent", "ccadefault": "default_30_percent"}[version]
    rows = built[built["factors"].map(lambda f: f["version"]) == level]
    if version == "basic15":  # the workbook's filter: completed records only
        done = set(dep.index[dep["sys_RespStatus"] == 5])
        rows = rows[rows["participant_id"].map(lambda p: int(p.split(":")[1]) in done)]
    tasks = [(dict(r.factors), int(r.response_num)) for r in rows.itertuples(index=False)]
    if version == "ccadefault":  # the workbook counts the repeated table's second showing too
        want = _expected_tasks()
        seen = {
            (int(p.split(":")[1]), int(t) + 1)
            for p, t in zip(rows["participant_id"], rows["task_num"], strict=True)
        }
        for key in [k for k, w in want.items() if w[0] == version and k not in seen]:
            first = next(
                r
                for r in rows.itertuples(index=False)
                if int(r.participant_id.split(":")[1]) == key[0]
                and _table(r.condition)[1] == want[key][2]
            )
            tasks.append((dict(first.factors), want[key][3]))
    assert len(tasks) == LCA[version]["n"]
    x = np.array(
        [
            [_alternative(version, f, "A"), _alternative(version, f, "B"), [0.0] * 6 + [1.0]]
            for f, _ in tasks
        ]
    )
    y = np.array([a - 1 for _, a in tasks])
    beta, ll = _mnl(x, y)
    ref = LCA[version]
    # Sawtooth stops at a log-likelihood change below 0.001 (Settings: convergence limit).
    assert ll == pytest.approx(ref["ll"], abs=1e-3)
    names = ["utility", "pv_yes", "cost", "low", "medium", "duration", "none"]
    for name, b in zip(names, beta, strict=True):
        assert b == pytest.approx(ref[name], abs=2e-6), name


# --- the persona ----------------------------------------------------------------------------


@needs_raw
@needs_built
def test_persona_is_the_demographics_and_nothing_from_the_outcome_domain() -> None:
    built = _built()
    people = built.drop_duplicates("participant_id")
    persona = people["persona"].map(json.loads)
    keys: set[str] = set()
    for d in persona:
        keys |= {k for k, val in d.items() if k != "extra" and val not in (None, "")}
        keys |= set(d["extra"])
    assert keys == {
        "gender",
        "education",
        "income",
        "ideology",
        "party_id",
        "region",
        "housing_type",
        "state",
        "year_of_birth",
        "homeowner",
        "race",
    }
    assert len(people) == 605
    dep = _deposit()
    dep = dep[dep["sys_CBCVersion_basic15"].notna() | dep["sys_CBCVersion_ccadefault"].notna()]
    want = dep["gender"].map({1: "Man", 2: "Woman", 3: "Non-binary or gender diverse"})
    got = persona.map(lambda d: d.get("gender"))
    assert got.dropna().value_counts().to_dict() == want.dropna().value_counts().to_dict()
    born = persona.map(lambda d: d["extra"].get("year_of_birth")).dropna().map(int)
    assert sorted(born) == sorted(dep["Age_year"].dropna().astype(int))
    # Region is the state's Census region; the state is kept beside it.
    pairs = {(d["extra"]["state"], d["region"]) for d in persona if "state" in d["extra"]}
    assert ("California", "West") in pairs and ("Texas", "South") in pairs
    assert ("New York", "Northeast") in pairs and ("Ohio", "Midwest") in pairs
    assert len({s for s, _ in pairs}) == len(pairs)
