"""The reshare_856403 recipes (Fell, Schneiders and Shipworth, Energies 2019: peer-to-peer
electricity trading, four experiments in a row; UKDS ReShare 856403, End User Licence).

The generator takes every screen from the fielded questionnaire and each person's four arms,
four answers and persona from the deposit. These tests stop a hand edit drifting from it and
check the facts the rows rest on:

- the four recipes and the coded file are what the generator writes;
- from the BUILT rows, each person's arms are their deposited assignments and each answer is the
  deposit's, read here without the generator;
- each arm's text carries exactly its own offer, operator, technology and name, and nothing of
  another arm's;
- from the BUILT rows (factors and answers), the article's Figure 4 (nine uptake percentages),
  Table 4 (models 1a and 2a, odds ratios; 1a's p-values) and Table 5 (full-sample odds ratios
  for Experiments 2-4, "more likely" and "less likely"), all unweighted as the authors' SPSS
  outputs are, and the article's "over 40%" less likely under the Bitcoin name.

Nothing here prints a respondent's row: assertion messages carry only names and aggregates.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_856403.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_856403", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_856403"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
EXPS = gen.EXPERIMENTS
BUILT = {e: PROCESSED / f"reshare_856403_{e}.parquet" for e in EXPS}
needs_raw = pytest.mark.skipif(not gen.XLSX.exists(), reason="reshare_856403 not fetched")
needs_built = pytest.mark.skipif(
    not all(p.exists() for p in BUILT.values()), reason="reshare_856403 not built"
)

# Figure 4: (share, sellers) -> stated participation, %.
FIGURE_4 = {
    ("25%", "neighbourhood"): 57.2,
    ("50%", "neighbourhood"): 61.8,
    ("75%", "neighbourhood"): 56.7,
    ("25%", "town, city or region"): 60.5,
    ("50%", "town, city or region"): 63.5,
    ("75%", "town, city or region"): 66.8,
    ("25%", "whole country"): 52.0,
    ("50%", "whole country"): 59.7,
    ("75%", "whole country"): 63.3,
}
# Table 4, full sample: term -> (OR, p) for model 1a; term -> OR for model 2a.
TABLE_4_1A = {
    "25%": (0.809, 0.054),
    "75%": (1.024, 0.831),
    "street": (0.808, 0.054),
    "national": (0.801, 0.046),
}
TABLE_4_2A = {
    "25%": 0.882,
    "75%": 1.158,
    "street": 0.932,
    "national": 0.854,
    "street*25%": 0.935,
    "street*75%": 0.696,
    "national*25%": 0.827,
    "national*75%": 1.004,
}
# Table 5, full sample: experiment -> (factor, reference, {level: (OR more, OR less)}).
TABLE_5 = {
    "operator": (
        "operator",
        "energy supplier",
        {
            "local council": (1.331, 0.906),
            "community energy group": (0.769, 2.245),
            "social media company": (0.343, 5.557),
        },
    ),
    "technology": (
        "technology",
        "immutability",
        {
            "anonymity": (1.429, 0.326),
            "transparency": (0.929, 0.845),
            "decentralisation": (1.252, 1.049),
        },
    ),
    "name": (
        "name",
        "blockchain",
        {
            "distributed ledger technology": (0.757, 0.756),
            "blockchain, as used to run Bitcoin": (0.797, 4.068),
        },
    ),
}


@pytest.fixture(scope="module")
def built() -> dict[str, pd.DataFrame]:
    out = {}
    for e, path in BUILT.items():
        df = pd.read_parquet(path)
        df["pid"] = df["participant_id"].str.split(":").str[-1].astype(int)
        out[e] = df
    return out


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    df, _ = gen.read()
    df = df.copy()
    df["serial"] = df["serial"].astype(int)
    return df.set_index("serial")


def logit(y: np.ndarray, x: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Maximum-likelihood logistic regression (Newton); coefficients and their Wald p-values."""
    beta = np.zeros(x.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-x @ beta))
        hess = x.T @ (x * (p * (1 - p))[:, None])
        step = np.linalg.solve(hess, x.T @ (y - p))
        beta += step
        if np.abs(step).max() < 1e-12:
            break
    p = 1 / (1 + np.exp(-x @ beta))
    se = np.sqrt(np.diag(np.linalg.inv(x.T @ (x * (p * (1 - p))[:, None]))))
    pval = np.array([math.erfc(abs(b / s) / math.sqrt(2)) for b, s in zip(beta, se, strict=True)])
    return beta, pval


def factor(rows: pd.DataFrame, name: str) -> pd.Series:
    return rows["factors"].map(lambda f: f[name])


def test_recipes_are_generated() -> None:
    for e in EXPS:
        assert gen.recipe_path(e).read_text() == gen.render(e), e


@needs_raw
def test_coded_file_is_generated(tmp_path: Path) -> None:
    on_disk, meta = pyreadstat.read_sav(gen.RAW / gen.DATA_FILE)
    fresh = tmp_path / "fresh.sav"
    gen.write_sav(gen.prep(), fresh)
    again, meta2 = pyreadstat.read_sav(fresh)
    assert on_disk.equals(again)
    assert meta.variable_value_labels == meta2.variable_value_labels
    # "None" is a real answer here, and survives as a value label.
    assert "None" in meta.variable_value_labels["religion_group"].values()


@needs_raw
@needs_built
def test_each_person_has_their_deposited_arms_and_answers(
    built: dict[str, pd.DataFrame], deposit: pd.DataFrame
) -> None:
    tech = (deposit["q5scenario"] - 1) % 4 + 1
    assign = [deposit["q2scenario"], deposit["q3scenario"], tech, deposit["q6scenario"]]
    answers = {
        "offer": deposit["q2"].map({1: 1, 2: 0}),
        "operator": deposit["q3"].map({1: 3, 2: 2, 3: 1}),
        "technology": deposit["q5"].map({1: 3, 2: 2, 3: 1}),
        "name": deposit["q6"].map({1: 3, 2: 2, 3: 1}),
    }
    for k, e in enumerate(EXPS):
        rows = built[e]
        assert len(rows) == gen.N and rows["pid"].is_unique, e
        assert set(rows["pid"]) == set(deposit.index), e
        want = pd.Series("", index=deposit.index)
        for a in assign[: k + 1]:
            want = want + a.astype(int).astype(str)
        got = rows.set_index("pid")["condition_num"].astype(int).astype(str)
        assert (got == want.loc[got.index]).all(), e
        resp = rows.set_index("pid")["response_num"]
        assert (resp == answers[e].loc[resp.index]).all(), e
        assert (rows["source"] == "ukds_reshare").all()


@needs_built
def test_each_arm_carries_its_own_text(built: dict[str, pd.DataFrame]) -> None:
    rows = built["name"]
    for _, r in rows.drop_duplicates("condition_num").iterrows():
        f, text = r["factors"], r["condition"]
        for share, sentence in gen.SHARES.items():
            assert (sentence in text) == (share == f["share"])
        for sellers, sentence in gen.SELLERS.items():
            assert (sentence in text) == (sellers == f["sellers"])
        for table, key in (
            (gen.OPERATORS, "operator"),
            (gen.TECHNOLOGIES, "technology"),
            (gen.NAMES, "name"),
        ):
            for label, sentence in table.values():
                # NAMES 2 is a prefix of NAMES 3; compare whole paragraphs.
                assert (sentence in text.split("\n\n")) == (label == f[key]), (key, label)
        assert text.startswith(gen.INSTRUCTION)
        assert text.count("You were asked:") == 3
    # The earlier recipes stop at their own screen.
    for k, e in enumerate(EXPS):
        text = built[e]["condition"].iloc[0]
        assert text.count("You were asked:") == k, e
    assert "Bitcoin" not in " ".join(set(built["technology"]["condition"]))


@needs_built
def test_figure_4(built: dict[str, pd.DataFrame]) -> None:
    rows = built["offer"]
    got = rows.groupby([factor(rows, "share"), factor(rows, "sellers")])["response_num"].mean()
    assert {k: round(100 * v, 1) for k, v in got.items()} == FIGURE_4


@needs_built
def test_table_4(built: dict[str, pd.DataFrame]) -> None:
    rows = built["offer"]
    y = rows["response_num"].to_numpy(float)
    s, a = factor(rows, "share"), factor(rows, "sellers")
    terms = {
        "25%": (s == "25%").to_numpy(float),
        "75%": (s == "75%").to_numpy(float),
        "street": (a == "neighbourhood").to_numpy(float),
        "national": (a == "whole country").to_numpy(float),
    }
    x = np.column_stack([np.ones(len(y)), *terms.values()])
    beta, p = logit(y, x)
    for j, name in enumerate(terms, 1):
        got = (round(math.exp(beta[j]), 3), round(float(p[j]), 3))
        assert got == TABLE_4_1A[name], (name, got)
    for place in ("street", "national"):
        for lvl in ("25%", "75%"):
            terms[f"{place}*{lvl}"] = terms[place] * terms[lvl]
    x = np.column_stack([np.ones(len(y)), *terms.values()])
    beta, _ = logit(y, x)
    for j, name in enumerate(terms, 1):
        assert round(math.exp(beta[j]), 3) == TABLE_4_2A[name], name


@needs_built
@pytest.mark.parametrize("exp", ["operator", "technology", "name"])
def test_table_5(built: dict[str, pd.DataFrame], exp: str) -> None:
    rows = built[exp]
    key, ref, levels = TABLE_5[exp]
    f = factor(rows, key)
    assert set(f) == {ref, *levels}
    x = np.column_stack([np.ones(len(rows)), *[(f == lv).to_numpy(float) for lv in levels]])
    for side, code in ((0, 3), (1, 1)):  # more likely, less likely
        y = (rows["response_num"] == code).to_numpy(float)
        beta, _ = logit(y, x)
        for j, lv in enumerate(levels, 1):
            assert round(math.exp(beta[j]), 3) == levels[lv][side], (exp, lv, side)


@needs_built
def test_bitcoin_over_40_percent_less_likely(built: dict[str, pd.DataFrame]) -> None:
    rows = built["name"]
    less = rows["response_num"].eq(1).groupby(factor(rows, "name")).mean()
    assert less["blockchain, as used to run Bitcoin"] > 0.40
    assert less.drop("blockchain, as used to run Bitcoin").max() < 0.25
