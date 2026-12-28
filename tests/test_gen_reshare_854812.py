"""The reshare_854812 recipes (Auerbach & Fonseca 2020, contract enforcement, Exeter lab).

The generator reads the rules from the three deposited instruction PDFs and codes the first paid
round of data.xlsx. These tests stop a hand edit drifting from it, and check the facts the rows
rest on from the raw deposit, without going through the generator's coding:

- the two recipes and two coded files are what the generator writes;
- every built row's treatment and Player A label are parsed back out of its own condition text
  and its answer re-derived from data.xlsx (round 1, that person's role), for every person kept,
  and no round-1 decision is missing;
- the paper's published round-1 caseload (Keeps per economy: SeqServe 3.33, PreOrder 2.17) is
  reproduced from the built Player B rows, and its all-round caseload ("just over 57" and "just
  over 32") from the raw data with the same coding;
- each check is shown to fail on a broken input.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_854812.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_854812", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_854812"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DATA.exists(), reason="reshare_854812 not fetched")
ROLES = ("player_a", "player_b")
CODE = {"None": 5, "SeqServe": 6, "PreOrder": 4}


@pytest.fixture(scope="module")
def raw() -> pd.DataFrame:
    d = pd.read_excel(gen.DATA)
    d["pid"] = d["sessioncode"].astype(str) + "_" + d["subject"].astype(int).astype(str)
    return d


def built(role: str) -> pd.DataFrame:
    path = PROCESSED / f"reshare_854812_{role}.parquet"
    if not path.exists():
        pytest.skip("reshare_854812 not built")
    rows = pd.read_parquet(path)
    return rows.assign(pid=rows["participant_id"].str.split(":", n=1).str[1])


def treatment_of(condition: str) -> str:
    """The treatment a row's rules stand for, read from its text."""
    random_ = "The computer will select 1 pair from the list at random." in condition
    ranked = "select the pair that has the Player A with the highest label" in condition
    none = (
        "If Player B chooses Keep, then Player A gets 0 ECU and Player B gets 4 ECU." in condition
    )
    assert random_ + ranked + none == 1, condition[-400:]
    return "SeqServe" if random_ else "PreOrder" if ranked else "None"


def label_of(condition: str) -> int:
    m = re.search(r"(?:Your label is|the Player A whose label is) A(\d)\.", condition)
    assert m, condition[-200:]
    return int(m.group(1))


def compare(rows: pd.DataFrame, raw: pd.DataFrame, role: str) -> None:
    """Every built row equals that person's round-1 decision, and every decision is built."""
    r1 = raw[raw["period"] == 1]
    if role == "player_a":
        exp = r1[r1["player"] == 1].assign(ans=lambda x: x["senddecision"].map({0: 1, 1: 2}))
    else:
        exp = r1[(r1["player"] == 2) & (r1["returndecision"] >= 0)]
        exp = exp.assign(ans=exp["returndecision"].map({0: 1, 1: 2}))
    exp = exp.assign(label=exp["labela"].astype(int), treatment=exp["treatment"].astype(int))
    got = rows.assign(
        treatment=rows["condition"].map(treatment_of).map(CODE),
        label=rows["condition"].map(label_of),
    )
    m = got.merge(
        exp[["pid", "treatment", "label", "ans"]],
        on=["pid", "treatment", "label"],
        how="outer",
        indicator=True,
    )
    assert (m["_merge"] == "both").all(), "rows differ: " + str(m["_merge"].value_counts())
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


@needs_raw
def test_recipes_and_coded_files_are_what_the_generator_writes() -> None:
    names = sorted(p.stem for p in (REPO / "recipes").glob("reshare_854812*.yaml"))
    assert names == [f"reshare_854812_{r}" for r in ROLES]
    for role in ROLES:
        path = gen.recipe_path(role)
        assert path.read_text() == gen.render(role), path.name
        load(path)
        coded = gen.RAW / f"reshare_854812_{role}.csv"
        assert coded.read_text() == gen.prep(role).to_csv(index=False), coded.name


@needs_raw
@pytest.mark.parametrize("role", ROLES)
def test_built_rows_equal_the_deposit(raw: pd.DataFrame, role: str) -> None:
    rows = built(role)
    assert len(rows) == (gen.A_ROWS if role == "player_a" else gen.B_ROWS)
    assert rows["pid"].is_unique and rows["condition_num"].nunique() == 24
    compare(rows, raw, role)


@needs_raw
def test_the_answer_check_catches_a_swapped_treatment_label_or_answer(raw: pd.DataFrame) -> None:
    rows = built("player_b")
    seq = rows["condition"].map(treatment_of) == "SeqServe"
    pre = rows.loc[rows["condition"].map(treatment_of) == "PreOrder", "condition"].iloc[0]
    swapped = rows.copy()
    i = seq.idxmax()
    k = label_of(rows.loc[i, "condition"])
    swapped.loc[i, "condition"] = (
        re.sub(r"whose label is A\d\.$", f"whose label is A{k}.", pre[: pre.rindex("\n")])
        + pre[pre.rindex("\n") :]
    )
    with pytest.raises(AssertionError, match="rows differ"):
        compare(swapped, raw, "player_b")
    relabelled = rows.copy()
    c = relabelled.loc[relabelled.index[0], "condition"]
    k = label_of(c)
    relabelled.loc[relabelled.index[0], "condition"] = c.replace(
        f"whose label is A{k}.", f"whose label is A{k % 8 + 1}."
    )
    with pytest.raises(AssertionError, match="rows differ"):
        compare(relabelled, raw, "player_b")
    changed = built("player_a").copy()
    changed.loc[changed.index[0], "response_num"] = (
        3 - changed.loc[changed.index[0], "response_num"]
    )
    with pytest.raises(AssertionError, match="answer differs"):
        compare(changed, raw, "player_a")


def round_one_caseload(rows: pd.DataFrame) -> dict[str, float]:
    """Player Bs choosing Keep (code 1) per economy, by treatment (6 economies each)."""
    t = rows["condition"].map(treatment_of)
    return ((rows["response_num"] == 1).groupby(t).sum() / 6).to_dict()


@needs_raw
def test_the_papers_round_one_caseload_reproduces() -> None:
    # Paper s.4.3.1: "In the first round, 3.33 cases were filed on average in SeqServe and 2.17
    # in PreOrder".
    got = round_one_caseload(built("player_b"))
    assert round(got["SeqServe"], 2) == 3.33 and round(got["PreOrder"], 2) == 2.17, got
    # The same count with the answer codes flipped does not.
    flipped = built("player_b").assign(response_num=lambda x: 3 - x["response_num"])
    bad = round_one_caseload(flipped)
    assert round(bad["SeqServe"], 2) != 3.33 and round(bad["PreOrder"], 2) != 2.17


@needs_raw
def test_the_papers_all_round_caseload_reproduces_from_the_raw_coding(raw: pd.DataFrame) -> None:
    # Paper s.4.3.1: "just over 32 cases filed on average in PreOrder and just over 57 in
    # SeqServe" over 20 rounds; a case is a B row with returndecision 0.
    keeps = (raw["player"] == 2) & (raw["returndecision"] == 0)
    per = raw[keeps].groupby(["treatment", "sessioncode"]).size().groupby("treatment").mean()
    assert 57 < per[6] < 58 and 32 < per[4] < 33, per.to_dict()
    # Counting honoured contracts (returndecision 1) instead would not.
    honour = (raw["player"] == 2) & (raw["returndecision"] == 1)
    wrong = raw[honour].groupby(["treatment", "sessioncode"]).size().groupby("treatment").mean()
    assert not (57 < wrong[6] < 58 and 32 < wrong[4] < 33)


@needs_raw
def test_no_row_names_its_round_or_a_b_label() -> None:
    for role in ROLES:
        text = built(role)["condition"]
        assert not text.str.contains(r"Round \d|of 20|\bB\d\b", regex=True).any()
        assert text.str.contains("you played the practice rounds", regex=False).all()
        if role == "player_b":
            assert text.str.endswith("Player A has chosen Enter.").all()
