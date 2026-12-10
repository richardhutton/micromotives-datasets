"""The researchbox4018 recipes (cash versus card and the pain of paying) and their answer key.

The generator reads each study's screens from its .qsf through the flow, puts in each arm's
embedded-data fills and codes the deposit. These tests stop a hand edit drifting from it, and
check the facts the rows rest on:

- each recipe and coded file is what the generator writes;
- N, and N by arm, are the deposit's (Study 1.3 loses 11 rows that met no arm);
- the checks the generator relies on fail when they should: a slider that is not the five-face
  graphic, a bid box validated differently, and a row whose recorded fill disagrees with its
  arm;
- recomputed from the BUILT rows, every figure the authors' own script prints for Studies 1.1
  and 1.3 (Other/Megareplication_Script.html, "RESULTS FOR STUDY#"): N, % female, mean and SD
  of age, pain of paying (6 - answer) by arm, its standardised B and t, and WTP by arm with
  its B and t on log(WTP + 1). Study 1.3's WTP is printed at three times each person's summed
  bids, because the script joins every bid to all three product rows (a many-to-many join);
  the test asserts that factor, and that the plain sum does NOT match;
- swapping the arms breaks the reproduction.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox4018.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox4018", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox4018"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW.exists(), reason="researchbox4018 deposit not fetched")
NAMES = ["study1_1", "study1_3"]


def experiment(name: str) -> Any:
    (e,) = [x for x in gen.experiments() if x.name == name]
    return e


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox4018_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox4018_{name} not built")
    return pd.read_parquet(path)


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert gen.recipe_path(e).read_text() == gen.render(e)
    load(gen.recipe_path(e))


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox4018_*.yaml")) == sorted(
        f"researchbox4018_{n}" for n in NAMES
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_coded_file_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert (gen.RAW / gen.data_file(name)).read_text() == gen.prep(e).to_csv(index=False)


@needs_raw
def test_n_and_arms_are_the_deposits() -> None:
    assert gen.prep(experiment("study1_1"))["arm"].value_counts().to_dict() == {1: 806, 2: 800}
    assert gen.prep(experiment("study1_3"))["arm"].value_counts().to_dict() == {1: 796, 2: 810}
    assert len(gen.read_deposit("1.3")) == 1617 and len(gen.deposit(experiment("study1_3"))) == 1606


@needs_raw
def test_each_arm_reads_its_own_payment() -> None:
    for name, card in (("study1_1", "credit card"), ("study1_3", "debit card")):
        cash, other = experiment(name).arms
        assert "cash" in cash.text and card not in cash.text, name
        assert card in other.text and "in cash" not in other.text, name
        assert cash.pop_question.endswith("spending cash?" + gen.POP_DESC), name
        assert other.pop_question.endswith(
            f"via {'your ' if name == 'study1_1' else ''}{card}?" + gen.POP_DESC
        )
        for a in (cash, other):
            assert a.pop_condition.startswith(a.text + "\n\nThank you for your ")
            assert "${" not in a.pop_condition + a.pop_question and "<" not in a.text


# --------------------------------------------------------------------------------------
# The checks the generator relies on, shown to fail
# --------------------------------------------------------------------------------------


@needs_raw
def test_the_pop_check_catches_a_different_slider() -> None:
    sv = gen.Survey("POP_11.qsf")
    gen.pop_scale(sv, "QID201")
    q = dict(sv.qs["QID201"])
    sv.qs["QID201"] = {**q, "Scale": "SmileVertical"}
    with pytest.raises(AssertionError):
        gen.pop_scale(sv, "QID201")
    sv.qs["QID201"] = {**q, "RecodeValues": {"1": "5", "5": "1"}}
    with pytest.raises(AssertionError):
        gen.pop_scale(sv, "QID201")


@needs_raw
def test_the_bid_check_reads_the_qsf_validation() -> None:
    sv = gen.Survey("POP_13.qsf")
    assert gen.bid_validation(sv, "QID182") == {"Min": "0", "Max": "10", "NumDecimals": "2"}
    assert gen.bid_validation(gen.Survey("POP_11.qsf"), "QID182")["Max"] == ""


@needs_raw
def test_prep_catches_a_fill_that_disagrees_with_the_arm() -> None:
    e = experiment("study1_3")
    gen.prep(e)  # passes as deposited
    e.arms[1].fills["payment2"] = "cash"  # the debit arm's screens would now say "$10 cash"
    with pytest.raises(AssertionError):
        gen.prep(e)


# --------------------------------------------------------------------------------------
# The authors' printed results, from the built rows
# --------------------------------------------------------------------------------------

# Other/Megareplication_Script.html, "RESULTS FOR STUDY#: 1.1" and "1.3".
PRINTED = {
    "study1_1": {
        "n": 1606,
        "female": 49.19,
        "age": (40.28, 13.6),
        "pop": {"cash": (3.24, 1.26), "card": (3.08, 1.33), "B": 0.12, "t": 2.43},
        "wtp": {"cash": (41.89, 41.43), "card": (39.31, 36.05), "B": 0.01, "t": 0.17},
    },
    "study1_3": {
        "n": 1606,
        "female": 54.79,
        "age": (41.1, 12.22),
        "pop": {"cash": (2.79, 1.2), "card": (2.52, 1.12), "B": 0.23, "t": 4.7},
        "wtp": {"cash": (45.98, 24.93), "card": (44.05, 25.12), "B": 0.07, "t": 1.38},
    },
}
# The script's WTP is each person's summed bids times the number of product rows it joins.
JOIN_FACTOR = {"study1_1": 1, "study1_3": 3}


def standardised_b_t(y: pd.Series, cash: pd.Series) -> tuple[float, float]:
    """lm(scale(y) ~ payment) with card as the reference: B, and its t (pooled)."""
    z = (y - y.mean()) / y.std(ddof=1)
    a, b = z[cash], z[~cash]
    n1, n2 = len(a), len(b)
    sp = math.sqrt(((n1 - 1) * a.var(ddof=1) + (n2 - 1) * b.var(ddof=1)) / (n1 + n2 - 2))
    diff = a.mean() - b.mean()
    return round(diff, 2), round(diff / (sp * math.sqrt(1 / n1 + 1 / n2)), 2)


def per_person(name: str, swap: bool = False, factor: int | None = None) -> pd.DataFrame:
    df = built(name)
    last = df["task_num"].max()
    pop = df[df["task_num"] == last].set_index("participant_id")
    out = pd.DataFrame(index=pop.index)
    out["cash"] = pop["condition_num"] == (1 if swap else 0)
    out["pop"] = 6 - pop["response_num"]
    k = JOIN_FACTOR[name] if factor is None else factor
    bids = df[df["task_num"] < last].groupby("participant_id")["response_num"].sum()
    out["wtp"] = k * bids.loc[out.index]
    persona = pop["persona"].map(json.loads)
    out["age"] = [p["age"] for p in persona]
    out["gender"] = [p["gender"] for p in persona]
    return out


def summary(d: pd.DataFrame) -> dict[str, Any]:
    age = d["age"].dropna().astype(float)
    res: dict[str, Any] = {
        "n": len(d),
        "female": round((d["gender"] == "Female").mean() * 100, 2),
        "age": (round(age.mean(), 2), round(age.std(ddof=1), 2)),
    }
    for col in ("pop", "wtp"):
        y = d[col].astype(float)
        cell = {
            lab: (round(y[m].mean(), 2), round(y[m].std(ddof=1), 2))
            for lab, m in (("cash", d["cash"]), ("card", ~d["cash"]))
        }
        on = np.log(y + 1) if col == "wtp" else y
        cell["B"], cell["t"] = standardised_b_t(on, d["cash"])
        res[col] = cell
    return res


@pytest.mark.parametrize("name", NAMES)
def test_built_rows_reproduce_the_printed_results(name: str) -> None:
    assert summary(per_person(name)) == PRINTED[name]


def test_study1_3_wtp_is_printed_at_three_times_the_summed_bids() -> None:
    plain = summary(per_person("study1_3", factor=1))["wtp"]
    assert (plain["B"], plain["t"]) == (0.07, 1.45)  # the plain sum does not match ...
    assert plain["cash"] == (15.33, 8.31)  # ... and its means are a third of the printed
    assert summary(per_person("study1_3"))["wtp"] == PRINTED["study1_3"]["wtp"]


@pytest.mark.parametrize("name", NAMES)
def test_swapping_the_arms_breaks_the_reproduction(name: str) -> None:
    assert summary(per_person(name, swap=True))["pop"] != PRINTED[name]["pop"]


def test_bids_keep_their_cents() -> None:
    for name, n in (("study1_1", 11), ("study1_3", 229)):
        df = built(name)
        bids = df[df["task_num"] < df["task_num"].max()]
        assert int((bids["response_num"] % 1 != 0).sum()) == n, name
        assert set(bids["scale_decimals"]) == {2}, name
