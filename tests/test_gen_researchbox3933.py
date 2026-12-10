"""The researchbox3933 recipes (algorithmic vs human evaluation of applications) and their
answer key.

The generator reads each scenario from the study's .qsf through its survey flow and each
person's arm from the _DO columns. These tests stop a hand edit drifting from it, and check
the facts the rows rest on:

- each recipe and coded file is what the generator writes;
- N kept, and N by arm, follow the authors' own filters;
- the unused "Velvet" question is in the files but never reached by the flow;
- Study 7's answers cannot be tied to its .qsf scale (the reason it is not built);
- the scale check fails on a reversed recode;
- recomputed from the BUILT rows, the figures base R prints for the authors' R scripts
  (likelihood.R, belief.R, mechanism.R; dplyr filters transcribed line for line, run on the
  deposit 10 Dec 2026): every cell's N, mean and SD, Study 2A's three ANOVA F values,
  Study 2B's and Study 5's t statistics, and all fourteen of Study 5's item means;
- swapping the case factor breaks the reproduction.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox3933.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox3933", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox3933"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW.exists(), reason="researchbox3933 deposit not fetched")
NAMES = ["study2a", "study2b", "study5"]


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox3933_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox3933_{name} not built")
    df = pd.read_parquet(path)
    return pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_is_what_the_generator_writes(name: str) -> None:
    (e,) = [x for x in gen.experiments() if x.name == name]
    assert gen.recipe_path(e).read_text() == gen.render(e)
    load(gen.recipe_path(e))


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox3933_*.yaml")) == sorted(
        f"researchbox3933_{n}" for n in NAMES
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_coded_file_is_what_the_generator_writes(name: str) -> None:
    assert (gen.RAW / gen.data_file(name)).read_text() == gen.prep(name).to_csv(index=False)


@needs_raw
def test_n_and_arms_follow_the_authors_filters() -> None:
    want = {
        "study2a": {1: 278, 2: 313, 3: 316, 4: 280},
        "study2b": {1: 198, 2: 202},
        "study5": {1: 163, 2: 163},
    }
    for name, arms in want.items():
        assert gen.prep(name)["arm"].value_counts().to_dict() == arms, name


@needs_raw
def test_velvet_is_in_the_files_but_never_shown() -> None:
    for name in ("study2a", "study5"):
        raw = (gen.MATERIALS / gen.QSF[name]).read_text()
        assert "Velvet" in raw
        sv = gen.Survey(name)  # asserts no reached question mentions it
        assert all("Velvet" not in json.dumps(q) for q in sv.qs.values())


@needs_raw
def test_study7_answers_do_not_fit_its_qsf_scale() -> None:
    qsf = json.loads((gen.MATERIALS / "s7 applicant_strength_-_hybrid_option.qsf").read_text())
    (q,) = [
        e["Payload"]
        for e in qsf["SurveyElements"]
        if e["Element"] == "SQ" and e["Payload"]["DataExportTag"] == "Likelihood"
    ]
    codes = sorted(int(v) for v in q["RecodeValues"].values())
    assert codes == list(range(7))  # the .qsf: seven points, 0-6
    got = pd.read_excel(gen.DATA / "Hybrid_masked.xlsx")["Likelihood_1"].dropna()
    assert set(got) == {0, 1, 2, 3, 4, 8}  # no 5 or 6 among 607, and an 8


@needs_raw
def test_the_scale_check_catches_a_reversed_recode() -> None:
    sv = gen.Survey("study2a")
    assert gen.bipolar(sv, "Likelihood")[1] == (0, 10, "not likely at all", "very likely")
    q = dict(sv.qs["Likelihood"])
    q["RecodeValues"] = {k: str(10 - int(v)) for k, v in q["RecodeValues"].items()}
    sv.qs["Likelihood"] = q
    with pytest.raises(AssertionError):
        gen.bipolar(sv, "Likelihood")


@needs_raw
def test_conditions_are_the_qsf_screens() -> None:
    sv = gen.Survey("study5")
    (e,) = [x for x in gen.experiments() if x.name == "study5"]
    for a in e.arms:
        assert a.text.endswith(
            "You learn that:\nA uses human employees to determine who gets approved for a "
            "loan\nB uses a computer algorithm to determine who gets approved for a loan"
        )
        assert sv.text("low" if a.factors["case"] == "weak" else "high") in a.text
    for e in gen.experiments():
        for a in e.arms:
            assert "<" not in a.text and "&" not in a.text and "Velvet" not in a.text


# --------------------------------------------------------------------------------------
# The R scripts' figures, from the built rows
# --------------------------------------------------------------------------------------

# (case, evaluator) -> (n, mean, sd), base R on likelihood.R's filtered data
R_2A = {
    ("strong", "algorithms"): (280, 7.1750000000, 2.2499900438),
    ("weak", "algorithms"): (313, 5.4057507987, 2.8953264998),
    ("strong", "employees"): (316, 7.3386075949, 2.1783705774),
    ("weak", "employees"): (278, 6.4316546763, 2.7938828479),
}
R_2A_F = (86.16647232934, 16.00472338491, 8.46112398037)  # Strength, Evaluator, interaction
R_2B = {"strong": (202, 4.2623762376, 0.7567081741), "weak": (198, 2.6060606061, 1.0974653014)}
R_2B_T = 17.5395081479  # Welch, high vs low
R_5 = {"strong": (163, 2.9815950920, 2.9470059982), "weak": (163, 1.7239263804, 2.2090955178)}
R_5_T = 4.35964375282
R_5_ITEMS = {
    "flexibility": 7.3588957055,
    "consistency": 6.9877300613,
    "subjectivity": 6.6441717791,
    "objectivity": 6.0858895706,
    "fairness": 8.1717791411,
    "leniency": 7.3190184049,
    "randomness": 2.0490797546,
    "freedom_from_bias": 8.1472392638,
    "empathy": 7.4539877301,
    "accountability": 7.6901840491,
    "selfesteem_satisfied": 7.1748466258,
    "selfesteem_worth": 8.3466257669,
    "selfesteem_proud": 2.5122699387,
    "selfesteem_good": 2.8190184049,
}


def _cells_match(
    df: pd.DataFrame, by: list[str], want: dict[Any, tuple[int, float, float]]
) -> bool:
    got = df.groupby(by)["response_num"].agg(["size", "mean", "std"])
    for key, (n, m, s) in want.items():
        k = key if isinstance(key, tuple) else (key,)
        row = got.loc[k if len(by) > 1 else k[0]]
        if not (row["size"] == n and abs(row["mean"] - m) < 1e-9 and abs(row["std"] - s) < 1e-9):
            return False
    return True


def welch_t(a: pd.Series, b: pd.Series) -> float:
    return float((a.mean() - b.mean()) / np.sqrt(a.var() / len(a) + b.var() / len(b)))


def type1_f(df: pd.DataFrame, a: str, b: str) -> tuple[float, float, float]:
    """aov(y ~ a * b): sequential sums of squares, as R's summary(aov) prints them."""
    y = df["response_num"].to_numpy(float)
    xa = (df[a] == df[a].iloc[0]).to_numpy(float)
    xb = (df[b] == df[b].iloc[0]).to_numpy(float)
    one = np.ones_like(y)
    designs = [
        np.c_[one],
        np.c_[one, xa],
        np.c_[one, xa, xb],
        np.c_[one, xa, xb, xa * xb],
    ]
    rss = [float(np.sum((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2)) for X in designs]
    mse = rss[3] / (len(y) - 4)
    return (rss[0] - rss[1]) / mse, (rss[1] - rss[2]) / mse, (rss[2] - rss[3]) / mse


def test_built_rows_reproduce_study2a() -> None:
    df = built("study2a")
    assert len(df) == 1187 and df["participant_id"].is_unique
    assert _cells_match(df, ["case", "evaluator"], R_2A)
    assert np.allclose(type1_f(df, "case", "evaluator"), R_2A_F, rtol=0, atol=1e-8)


def test_built_rows_reproduce_study2b() -> None:
    df = built("study2b")
    assert _cells_match(df, ["case"], R_2B)
    t = welch_t(
        df.loc[df["case"] == "strong", "response_num"], df.loc[df["case"] == "weak", "response_num"]
    )
    assert abs(t - R_2B_T) < 1e-9


def test_built_rows_reproduce_study5() -> None:
    df = built("study5")
    bank = df[df["task_num"] == 0]
    assert _cells_match(bank, ["case"], R_5)
    t = welch_t(
        bank.loc[bank["case"] == "strong", "response_num"],
        bank.loc[bank["case"] == "weak", "response_num"],
    )
    assert abs(t - R_5_T) < 1e-9
    (e,) = [x for x in gen.experiments() if x.name == "study5"]
    var_of = {i: o.var for i, o in enumerate(e.outcomes)}
    items = df[df["task_num"] > 0].groupby("task_num")["response_num"].agg(["mean", "size"])
    got = {var_of[int(str(k))]: v for k, v in items["mean"].items()}
    assert set(items["size"]) == {326}
    assert got.keys() == R_5_ITEMS.keys()
    assert all(abs(got[k] - R_5_ITEMS[k]) < 1e-9 for k in R_5_ITEMS)
    # each item's row asks that item's own question
    for i, o in enumerate(e.outcomes):
        assert df.loc[df["task_num"] == i, "outcome"].str.startswith(o.question).all()


def test_swapping_the_case_factor_breaks_the_reproduction() -> None:
    df = built("study2a")
    df["case"] = df["case"].map({"weak": "strong", "strong": "weak"})
    assert not _cells_match(df, ["case", "evaluator"], R_2A)
    df = built("study5")
    df = df[df["task_num"] == 0].copy()
    df["case"] = df["case"].map({"weak": "strong", "strong": "weak"})
    assert not _cells_match(df, ["case"], R_5)
