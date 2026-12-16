"""The osf_nwxtq recipe (Newall, Walasek & Ludvig: return-to-player or house-edge gambling
messages, with or without a volatility statement) and its checks.

- the recipe and the coded data file are what the generator writes;
- every built row's arm and answer equal the deposit's own columns, read here from the CSV
  without the generator;
- each row's condition says what was true at its question: the first-asked question sits
  under the message alone, the second under the message and the first question;
- from the BUILT rows (2,025 past-year gamblers, the authors' preregistered exclusion), the
  paper's Table 1 (16 shares and 4 Ns), its logistic model (odds ratios, AIC with and without
  the interaction), its ordered-logit main effects (odds ratios, AIC) and in-text means, and
  the sample's age and share female; and swapping the format arms breaks Table 1.
  Coefficients cannot see the message's words (ledger: EFXNLX); they check the assignment,
  the answer codes and the persona.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
from scipy import optimize, special

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_nwxtq.py"
BUILT = REPO / "data" / "processed" / "osf_nwxtq_warning_label.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_nwxtq", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.CSV.exists(), reason="osf_nwxtq not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="osf_nwxtq not built")

# Table 1, as printed: (he, length) -> (N, shares of answers 1..4 in %).
TABLE_1 = {
    (0, 0): (505, (32.9, 21.8, 5.0, 40.4)),
    (0, 1): (502, (29.1, 21.9, 4.0, 45.0)),
    (1, 0): (505, (14.5, 9.7, 5.5, 70.3)),
    (1, 1): (513, (18.3, 11.1, 4.3, 66.3)),
}


@pytest.fixture(scope="module")
def wide() -> pd.DataFrame:
    """One row per person from the BUILT rows: arm factors, both answers, persona."""
    b = pd.read_parquet(BUILT)
    f = b["factors"].apply(pd.Series)
    b["he"] = (f["message_format"] == "house_edge").astype(int)
    b["length"] = (f["volatility_statement"] == "present").astype(int)
    b["flip"] = (f["question_order"] == "understanding_first").astype(int)
    b["answer"] = b["response"].astype(int)  # the row stores the answer as text
    per = b.pivot(index="participant_id", columns="task_num", values="answer")
    per.columns = ["perception", "understanding"]
    arm = b.groupby("participant_id")[["he", "length", "flip", "condition_num"]].first()
    pers = b.groupby("participant_id")["persona"].first().apply(json.loads)
    out = arm.join(per)
    out["age"] = pers.apply(lambda p: p["age"])
    out["sex"] = pers.apply(lambda p: p["sex"])
    out["cs1"] = pers.apply(lambda p: p["extra"].get(gen.CSPG["cs1"]))
    out["pid"] = [int(i.split(":")[1]) for i in out.index]
    return out.set_index("pid").sort_index()


@pytest.fixture(scope="module")
def gamblers(wide: pd.DataFrame) -> pd.DataFrame:
    never = gen.cspg()["cs1"][0]
    return wide[wide["cs1"] != never]


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_is_generated() -> None:
    assert gen.same_csv(gen.prep())


@needs_raw
@needs_built
def test_every_row_matches_the_deposit(wide: pd.DataFrame) -> None:
    dep = pd.read_csv(gen.CSV)
    dep.index = range(1, len(dep) + 1)
    assert list(wide.index) == list(dep.index)
    for c in ("he", "length", "flip", "perception", "understanding"):
        assert (wide[c].astype(int) == dep[c]).all(), c


@needs_built
def test_condition_says_what_was_true_at_each_question() -> None:
    b = pd.read_parquet(BUILT)
    narr = "You had already been asked about this message:"
    for _, r in b.iterrows():
        order = r["factors"]["question_order"]
        first = 0 if order == "perception_first" else 1
        if r["task_num"] == first:
            assert narr not in r["condition"]
        else:
            assert narr in r["condition"]
            other = "Which of the following" if first == 1 else "How does the above message"
            assert f'{narr} "{other}' in r["condition"]
        fmt = r["factors"]["message_format"]
        assert ("keeps 10%" in r["condition"]) == (fmt == "house_edge")
        assert ("payout of 90%" in r["condition"]) == (fmt == "return_to_player")
        vol = r["factors"]["volatility_statement"] == "present"
        assert ("It takes millions of plays" in r["condition"]) == vol


def _table_1(g: pd.DataFrame) -> dict[tuple[int, int], tuple[int, tuple[float, ...]]]:
    out = {}
    for (he, length), cell in g.groupby(["he", "length"]):
        shares = tuple(
            round(100 * float((cell["understanding"] == k).mean()) + 1e-9, 1) for k in range(1, 5)
        )
        out[(int(he), int(length))] = (len(cell), shares)
    return out


@needs_built
def test_reproduces_table_1(gamblers: pd.DataFrame) -> None:
    assert len(gamblers) == 2025
    assert _table_1(gamblers) == TABLE_1


@needs_built
def test_swapping_the_format_breaks_table_1(gamblers: pd.DataFrame) -> None:
    swapped = gamblers.assign(he=1 - gamblers["he"])
    assert _table_1(swapped) != TABLE_1


def _logit_saturated(g: pd.DataFrame) -> tuple[dict[str, float], float]:
    """undbin ~ he * length, closed form for a saturated 2x2 logit: ORs and AIC."""
    y = g["understanding"] == 4
    lo, ll = {}, 0.0
    for (he, length), cell in g.groupby(["he", "length"]):
        p = float(y[cell.index].mean())
        lo[(int(he), int(length))] = math.log(p / (1 - p))
        k, n = int(y[cell.index].sum()), len(cell)
        ll += k * math.log(p) + (n - k) * math.log(1 - p)
    ors = {
        "he": math.exp(lo[(1, 0)] - lo[(0, 0)]),
        "length": math.exp(lo[(0, 1)] - lo[(0, 0)]),
        "he:length": math.exp(lo[(1, 1)] - lo[(1, 0)] - lo[(0, 1)] + lo[(0, 0)]),
    }
    return ors, -2 * ll + 2 * 4


def _logit_main(g: pd.DataFrame) -> float:
    """AIC of undbin ~ he + length, by maximum likelihood."""
    x = np.column_stack([np.ones(len(g)), g["he"], g["length"]]).astype(float)
    y = (g["understanding"] == 4).to_numpy(float)

    def nll(b: np.ndarray) -> float:
        z = x @ b
        return float(-(y * z - np.logaddexp(0, z)).sum())

    res = optimize.minimize(nll, np.zeros(3), method="BFGS")
    return float(2 * res.fun + 2 * 3)


@needs_built
def test_reproduces_the_understanding_model(gamblers: pd.DataFrame) -> None:
    ors, aic = _logit_saturated(gamblers)
    assert round(ors["he"], 2) == 3.49
    assert round(ors["length"], 2) == 1.21
    assert round(ors["he:length"], 2) == 0.69
    assert round(aic, 2) == 2650.47
    assert round(_logit_main(gamblers), 2) == 2652.56


def _polr(g: pd.DataFrame) -> tuple[np.ndarray, float]:
    """perception ~ he + length, proportional odds (R's MASS::polr): exp(beta) and AIC."""
    x = g[["he", "length"]].to_numpy(float)
    y = g["perception"].to_numpy(int)

    def nll(theta: np.ndarray) -> float:
        cuts = np.cumsum(np.r_[theta[0], np.exp(theta[1:6])])
        eta = x @ theta[6:]
        upper = np.r_[cuts, np.inf][y - 1]
        lower = np.r_[-np.inf, cuts][y - 1]
        p = special.expit(upper - eta) - special.expit(lower - eta)
        return float(-np.log(np.clip(p, 1e-300, None)).sum())

    # Start at the marginal cumulative logits, so the optimiser only has to move the betas.
    cum = np.cumsum(np.bincount(y, minlength=8)[1:7]) / len(y)
    start_cuts = special.logit(cum)
    start = np.r_[start_cuts[0], np.log(np.diff(start_cuts)), 0.0, 0.0]
    res = optimize.minimize(nll, start, method="BFGS", options={"gtol": 1e-6})
    # BFGS may stop with "precision loss" at the optimum; what matters is a flat gradient.
    grad = optimize.approx_fprime(res.x, nll, 1e-7)
    assert np.abs(grad).max() < 1e-2, grad
    return np.exp(res.x[6:]), float(2 * res.fun + 2 * 8)


@needs_built
def test_reproduces_the_perception_model_and_means(gamblers: pd.DataFrame) -> None:
    ors, aic = _polr(gamblers)
    assert [round(float(o), 2) for o in ors] == [0.42, 0.29]
    assert round(aic, 2) == 7413.15
    p = gamblers["perception"]
    assert round(p[gamblers["he"] == 0].mean(), 2) == 4.30
    assert round(p[gamblers["he"] == 1].mean(), 2) == 3.47
    assert round(p[gamblers["length"] == 0].mean(), 2) == 4.47
    assert round(p[gamblers["length"] == 1].mean(), 2) == 3.29
    both = (gamblers["he"] == 1) & (gamblers["length"] == 1)
    assert round(p[both].mean(), 2) == 2.86


@needs_built
def test_reproduces_the_sample(gamblers: pd.DataFrame) -> None:
    age = gamblers["age"].dropna().astype(float)
    assert int(gamblers["age"].isna().sum()) == 5
    assert round(age.mean(), 1) == 32.8
    assert round(age.std(), 1) == 10.4
    assert round(100 * float((gamblers["sex"] == "Female").mean()), 1) == 43.8
