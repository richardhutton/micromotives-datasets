"""The abeler_truthtelling recipes (Abeler, Nosenzo & Raymond, Econometrica 2019).

The generator reads the instructions from the online appendix's Appendix G and codes the
lab deposit (.dta). These tests stop a hand edit drifting from it, and check the facts the
rows rest on from the raw deposit, not through the generator's coding:

- the recipes and coded files are what the generator writes;
- every built row's arm and report equal the deposit's `treatment` and `report`, re-derived
  here from the participant id (the deposit's row number); the G belief equals `belief`;
- OBSERVABLE's condition prints the deposit's own `draw` for that person, and no
  UNOBSERVABLE row carries a draw;
- the F rows are Nottingham's only, and each arm's text states its own envelope or imagined
  outcome (swapping two arms' codes fails);
- the appendix's own figures reproduce: F_LOW's share reporting 10 was 0.45 (H.1, pooled over
  labs, from the deposit), and the G manipulation moved the mean belief from 0.41 to 0.62
  (H.1), from the BUILT rows.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_abeler_truthtelling.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_abeler_truthtelling", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_abeler_truthtelling"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="abeler_truthtelling not fetched")
NAMES = ["f", "g", "obs"]
ARMS = {
    "f": ["F_LOW", "F_HIGH"],
    "g": ["G_LOW", "G_HIGH"],
    "obs": ["UNOBSERVABLE", "OBSERVABLE"],
}
REPORT = {"f": {1: 4, 2: 10}, "g": {1: 4, 2: 10}, "obs": {k: k for k in range(1, 11)}}


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"abeler_truthtelling_{name}.parquet"
    if not path.exists():
        pytest.skip(f"abeler_truthtelling_{name} not built")
    return pd.read_parquet(path)


def raw() -> pd.DataFrame:
    """The deposit as shipped, indexed by its 1-based row number."""
    df, _ = pyreadstat.read_dta(str(gen.DTA))
    df.index = range(1, len(df) + 1)
    return df


DRAW = re.compile(r"\(Here the chip that fell out of the envelope showed the number (\d+)\.\)")


def _row(pid: str) -> int:
    m = re.fullmatch(r"r(\d+)", pid.split(":")[-1])
    assert m, pid
    return int(m.group(1))


def test_three_recipes_and_no_others() -> None:
    got = sorted(p.stem for p in (REPO / "recipes").glob("abeler_truthtelling*.yaml"))
    assert got == [f"abeler_truthtelling_{n}" for n in sorted(NAMES)]


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_and_coded_file_are_what_the_generator_writes(name: str) -> None:
    design = gen.DESIGNS[name]
    assert gen.recipe_path(design).read_text() == gen.render(design)
    on_disk = pd.read_csv(gen.RAW / gen.data_file(design))
    fresh = gen.prep(design)
    fresh.to_csv(tmp := gen.RAW / f".check_{name}.csv", index=False)
    try:
        pd.testing.assert_frame_equal(on_disk, pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_every_row_has_its_deposit_arm_and_report(name: str) -> None:
    rows, dep = built(name), raw()
    report = rows[rows["outcome"].str.contains("number of your chip|coins", regex=True)]
    report = report[~report["outcome"].str.startswith("Last year")]
    assert len(report) == gen.DESIGNS[name].n_kept
    for pid, arm, resp in zip(
        report["participant_id"], report["condition_num"], report["response_num"], strict=True
    ):
        r = dep.loc[_row(pid)]
        assert r["treatment"] == ARMS[name][int(arm)], pid
        assert int(r["report"]) == REPORT[name][int(resp)], pid


@needs_raw
def test_belief_is_the_deposits_belief() -> None:
    rows, dep = built("g"), raw()
    belief = rows[rows["task_num"] == 0]
    assert belief["outcome"].str.startswith("Last year we actually ran").all()
    for pid, resp in zip(belief["participant_id"], belief["response_num"], strict=True):
        assert float(dep.loc[_row(pid), "belief"]) == resp, pid
    # 340 people, one decimal answer (11.1) dropped rather than rounded
    assert len(belief) == 339


@needs_raw
def test_observable_rows_print_the_recorded_draw() -> None:
    rows, dep = built("obs"), raw()
    for pid, arm, cond in zip(
        rows["participant_id"], rows["condition_num"], rows["condition"], strict=True
    ):
        m = DRAW.search(cond)
        if arm == 1:
            assert m, pid
            assert int(m.group(1)) == int(float(dep.loc[_row(pid), "draw"])), pid
        else:
            assert m is None and "{{" not in cond, pid


@needs_raw
def test_f_rows_are_nottingham_only() -> None:
    rows, dep = built("f"), raw()
    labs = {dep.loc[_row(p), "lab"] for p in rows["participant_id"]}
    assert labs == {"Nottingham"}
    # Every Nottingham F person is in, and only they
    want = dep[dep["treatment"].isin(ARMS["f"]) & (dep["lab"] == "Nottingham")]
    assert sorted(_row(p) for p in rows["participant_id"]) == sorted(want.index)


@needs_raw
def test_each_arm_text_states_its_own_design() -> None:
    texts = {}
    for name in NAMES:
        first = built(name).groupby("condition_num")["condition"].first()
        texts[name] = {int(k): v for k, v in first.items()}
    assert "45 chips with the number 4; and 5 chips with the number 10" in texts["f"][0]
    assert "20 chips with the number 4; and 30 chips with the number 10" in texts["f"][1]
    assert "35 report to have drawn a 4 and 15 report to have drawn a 10" in texts["g"][0]
    assert "15 report to have drawn a 4 and 35 report to have drawn a 10" in texts["g"][1]
    assert "Take as many coins" not in texts["obs"][0]
    assert "Take as many coins" in texts["obs"][1]
    for by_arm in texts.values():
        for t in by_arm.values():
            assert "figure below" not in t and "[" not in t
            assert "on-screen instructions about how" not in t


@needs_raw
def test_appendix_figures_reproduce() -> None:
    dep = raw()
    # H.1: "the proportion of high reports was 0.45 in the F_LOW treatment" (pooled labs)
    f_low = dep[dep["treatment"] == "F_LOW"]
    assert round((f_low["report"] == 10).mean(), 2) == 0.45
    # Built rows (Nottingham only): 52 of 114 in F_LOW, 241 of 277 in F_HIGH
    f = built("f")
    counts = f.groupby("condition_num")["response_num"].apply(lambda s: int((s == 2).sum()))
    assert counts.to_dict() == {0: 52, 1: 241}
    # H.1: "our treatment shifted beliefs about the proportion of high reports from 0.41 to 0.62"
    g = built("g")
    means = g[g["task_num"] == 0].groupby("condition_num")["response_num"].mean() / 100
    assert round(means[0], 2) == 0.41 and round(means[1], 2) == 0.62


@needs_raw
def test_g_report_rows_hold_the_question_above() -> None:
    """The report screen's "the question above" is the belief question: it must be in the row."""
    rows = built("g")
    belief_q = rows[rows["task_num"] == 0]["outcome"].iloc[0].split(" Only return")[0]
    report = rows[rows["task_num"] == 1]
    assert report["outcome"].str.contains("the question above").all()
    assert report["condition"].str.endswith(belief_q).all()
    belief_rows = rows[rows["task_num"] == 0]
    assert not belief_rows["condition"].str.contains("Please estimate the fraction").any()
