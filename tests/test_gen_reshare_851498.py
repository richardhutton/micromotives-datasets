"""The reshare_851498 recipe (inattentive consumers: four tariffs, a default never the best).

The generator reads the deposit's xlsx, the thesis's Appendix D and Table E2 (pdftotext), and
writes one recipe of 48 arms (four treatments x 12 four-tariff tasks). These tests stop a hand
edit drifting from it and check the facts the rows rest on:

- the recipe and the coded file are what the generator writes;
- the deposit-to-Table-E2 tariff numbering, written here a second way, is a bijection and
  reproduces the deposit's recorded spending (15,845 of 16,560 rows; every built row);
- from the BUILT rows, each row's arm, its four options (E2 numbers, in E2 order), its default
  and best options, and its answer are what the xlsx records for that person and task, read
  here without the generator; the excluded tasks and tariffs never appear;
- each row's condition TEXT lists its four tariffs as the screen formats them, in E2 order,
  with the default marked, and carries its own treatment's counting paragraph and no other;
- the thesis's Figure 2.2 screenshot shows deposit task 12's four tariffs and its default;
- the paper's Table 2, "4 Tariffs" and "Overall" columns, from the raw data, and the same rates
  from the built rows over the 12 built tasks.

Tests needing the gitignored deposit or build skip on a fresh clone. Assertion messages carry
counts only: this is End User Licence data.
"""

from __future__ import annotations

import functools
import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_851498.py"
RAW = REPO / "data" / "raw" / "reshare_851498"
BUILT = REPO / "data" / "processed" / "reshare_851498.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_851498", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_851498"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not gen.XLSX.exists(), reason="reshare_851498 not downloaded")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="reshare_851498 not built")

OURS = {5: "Baseline", 6: "Web", 7: "Grid", 3: "Salient"}
BUILT_TASKS = (7, 8, 9, 10, 11, 12, 19, 21, 22, 32, 33, 34)

# Table 2 of the paper (Theory and Decision 2015), "4 Tariffs" and "Overall" columns.
T2_DEFAULT_4 = {"Baseline": 0.146, "Web": 0.274, "Grid": 0.274, "Salient": 0.438}
T2_SUBOPT_4 = {"Baseline": 0.331, "Web": 0.428, "Grid": 0.392, "Salient": 0.538}
T2_DEFAULT_ALL = {"Baseline": 0.144, "Web": 0.261, "Grid": 0.286, "Salient": 0.458}
T2_SUBOPT_ALL = {"Baseline": 0.434, "Web": 0.499, "Grid": 0.496, "Salient": 0.631}


def _e2(deposit: int) -> int:
    """The numbering written a second way: Table E2's six blocks of 24, each split in halves;
    the deposit lists all first halves (1-72), then all second halves (73-144)."""
    half, pos = divmod(deposit - 1, 72)  # 0 = first halves, 1 = second halves
    block, j = divmod(pos, 12)
    return block * 24 + half * 12 + j + 1


@functools.cache
def _xlsx() -> pd.DataFrame:
    return pd.read_excel(gen.XLSX, sheet_name="Dataset")


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _cost(t: tuple[float | None, ...], q1: float, q2: float) -> float:
    total = 0.0
    for cells, q in ((t[:4], q1), (t[4:], q2)):
        sc, t1, ceil, t2 = cells
        if t1 is None:
            continue
        total += (sc or 0.0) + (
            t1 * q if ceil is None else t1 * min(q, ceil) + t2 * max(q - ceil, 0)
        )
    return total


def test_numbering_is_a_bijection_and_agrees_with_the_generator() -> None:
    assert sorted(_e2(d) for d in range(1, 145)) == list(range(1, 145))
    assert all(_e2(d) == gen.e2_number(d) for d in range(1, 145))
    assert [_e2(d) for d in (1, 12, 13, 24, 73, 84, 85, 39, 55, 144)] == [
        1,
        12,
        25,
        36,
        13,
        24,
        37,
        75,
        103,
        144,
    ]


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


@needs_raw
def test_coded_file_is_what_prep_writes() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = pd.read_csv(pd.io.common.StringIO(gen.prep().to_csv(index=False)))
    pd.testing.assert_frame_equal(on_disk, fresh)


@needs_raw
def test_numbering_reproduces_recorded_spending() -> None:
    df = _xlsx()
    e2 = gen.table_e2()
    spent = [
        _cost(e2[_e2(int(r.tariff_name))], r.consumption1, r.consumption2) for r in df.itertuples()
    ]
    ok = (df["expenditure"] - pd.Series(spent, index=df.index)).abs() < 0.5
    assert int(ok.sum()) == 15845, int(ok.sum())
    assert ok[df["task"].isin(BUILT_TASKS)].all(), int((~ok[df["task"].isin(BUILT_TASKS)]).sum())
    four = df["number_tariff"] == 4
    off = set(df.loc[~ok & four, "tariff_name"].astype(int))
    assert off == {39, 55}, off


def _expected() -> pd.DataFrame:
    """Per person and built task, read straight from the xlsx: the arm, the four E2 numbers in
    E2 order, the default, the best, and the answer's place in that order."""
    df = _xlsx()
    df = df[df["treatment"].isin(list(OURS)) & df["task"].isin(BUILT_TASKS)].copy()
    df["e2"] = df["tariff_name"].astype(int).map(_e2)
    menu: dict[int, list[int]] = {}
    for task, g in df.groupby("task"):
        menu[int(task)] = sorted(set(g["e2"]))
        assert len(menu[int(task)]) == 4, task  # every tariff in the menu was chosen
    dflt = df[df["default_tariff"] == 1].groupby("task")["e2"].agg(set)
    best = df[df["best_tariff"] == 1].groupby("task")["e2"].agg(set)
    rows = []
    t_order = list(OURS)
    for r in df.itertuples():
        task = int(r.task)
        (d,), (b,) = dflt[task], best[task]
        rows.append(
            {
                "participant_id": f"reshare_851498:reshare851498_{int(r.subject)}",
                "task_num": BUILT_TASKS.index(task),
                "condition_num": t_order.index(int(r.treatment)) * len(BUILT_TASKS)
                + BUILT_TASKS.index(task),
                "treatment": OURS[int(r.treatment)],
                "task": str(task),
                "options": [str(n) for n in menu[task]],
                "default_option": str(menu[task].index(d) + 1),
                "best_option": str(menu[task].index(b) + 1),
                "response": menu[task].index(int(r.e2)) + 1,
            }
        )
    return pd.DataFrame(rows)


@needs_raw
@needs_built
def test_rows_carry_the_xlsx_arm_menu_and_answer() -> None:
    built = _built()
    exp = _expected()
    assert len(built) == len(exp) == 1920 and built["participant_id"].nunique() == 160
    b = built.set_index(["participant_id", "task_num"]).sort_index()
    e = exp.set_index(["participant_id", "task_num"]).sort_index()
    assert list(b.index) == list(e.index), "row keys differ"
    assert (b["condition_num"] == e["condition_num"]).all()
    assert (b["response"].astype(int) == e["response"]).all(), int(
        (b["response"].astype(int) != e["response"]).sum()
    )
    f = b["factors"]
    for col in ("treatment", "task", "default_option", "best_option"):
        assert (f.map(lambda x, c=col: x[c]) == e[col]).all(), col
    opts = f.map(lambda x: [x[f"option_{k}"] for k in range(1, 5)])
    assert (opts == e["options"]).all()


@needs_built
def test_excluded_tasks_and_tariffs_never_appear() -> None:
    f = _built()["factors"]
    assert set(f.map(lambda x: int(x["task"]))) == set(BUILT_TASKS)
    shown = {x[f"option_{k}"] for x in f for k in range(1, 5)}
    assert not shown & {"75", "103"}, shown & {"75", "103"}


def _line(t: tuple[float | None, ...], dash: str) -> str:
    out = []
    for name, (sc, t1, ceil, t2) in (("A", t[:4]), ("B", t[4:])):
        if t1 is None:
            continue
        assert sc is None
        s = f"GOOD {name} {dash} Tier 1: {t1:.3f};"
        if ceil is not None:
            s += f" Ceiling: {int(ceil)}; Tier 2: {t2:.3f};"
        out.append(s)
    return " ".join(out)


@needs_built
def test_condition_text_lists_the_menu_and_its_treatment() -> None:
    e2 = gen.table_e2()
    counting = {
        "Salient": "At the beginning of each task you will have the chance to do a counting",
        "Grid": "use another computer to do a counting exercise",
        "Web": "use another computer to browse websites",
    }
    arms = _built().drop_duplicates("condition_num")
    assert len(arms) == 48
    for cond, f in zip(arms["condition"], arms["factors"], strict=True):
        opts = [int(f[f"option_{k}"]) for k in range(1, 5)]
        assert opts == sorted(opts)
        d = opts[int(f["default_option"]) - 1]
        listed = [
            f"Option {k}: {_line(e2[n], '–')}"
            + (" (your default tariff; shown in bold)" if n == d else "")
            for k, n in enumerate(opts, start=1)
        ]
        assert "\n".join(listed) in cond, f["task"]
        assert f"Your default tariff is:\n{_line(e2[d], '-')}" in cond
        assert cond.count("(your default tariff; shown in bold)") == 1
        assert gen.ORDER_CLAUSE in cond
        for t, words in counting.items():
            assert (words in cond) == (f["treatment"] == t), (f["treatment"], t)
        assert ("The Counting Exercise" in cond) == (f["treatment"] != "Baseline")
        assert ('"Choose among 4 tariffs task"' in cond) == (f["treatment"] == "Salient")
        assert "Tariff 1" not in cond.replace("Example Tariff 1", "")


@needs_raw
def test_figure_2_2_is_deposit_task_12() -> None:
    """The screenshot's four tariffs (Tier 1 16.325 with ceiling 900 and Tier 2 15.263; 10.726;
    15.740, bold; 21.940 with ceiling 900 and Tier 2 10.154) are E2 25, 2, 6 and 27."""
    e2 = gen.table_e2()
    assert e2[25][1:4] == (16.325, 900.0, 15.263) and e2[2][1] == 10.726
    assert e2[6][1] == 15.74 and e2[27][1:4] == (21.94, 900.0, 10.154)
    df = _xlsx()
    t12 = df[(df["task"] == 12) & df["treatment"].isin(list(OURS))]
    assert sorted(set(t12["tariff_name"].astype(int).map(_e2))) == [2, 6, 25, 27]
    assert set(t12.loc[t12["default_tariff"] == 1, "tariff_name"].astype(int).map(_e2)) == {6}


def _rates(df: pd.DataFrame) -> tuple[dict[str, float], dict[str, float]]:
    g = df[df["treatment"].isin(list(OURS))].groupby("treatment")
    dflt = {OURS[int(k)]: round(v, 3) for k, v in g["default_tariff"].mean().items()}
    sub = {OURS[int(k)]: round(1 - v, 3) for k, v in g["best_tariff"].mean().items()}
    return dflt, sub


@needs_raw
def test_answer_key_table2_from_raw() -> None:
    df = _xlsx()
    assert _rates(df[df["number_tariff"] == 4]) == (T2_DEFAULT_4, T2_SUBOPT_4)
    assert _rates(df) == (T2_DEFAULT_ALL, T2_SUBOPT_ALL)


@needs_raw
@needs_built
def test_built_rows_reproduce_the_raw_rates_over_built_tasks() -> None:
    b = _built()
    f = b["factors"]
    resp = b["response"].astype(int).astype(str)
    frame = pd.DataFrame(
        {
            "treatment": f.map(lambda x: x["treatment"]),
            "default": (resp == f.map(lambda x: x["default_option"])).astype(float),
            "best": (resp == f.map(lambda x: x["best_option"])).astype(float),
        }
    )
    g = frame.groupby("treatment")
    df = _xlsx()
    raw = df[df["task"].isin(BUILT_TASKS)]
    rd, rs = _rates(raw)
    assert {k: round(v, 3) for k, v in g["default"].mean().items()} == rd
    assert {k: round(1 - v, 3) for k, v in g["best"].mean().items()} == rs
    assert rd["Salient"] > rd["Grid"] > rd["Baseline"]  # the paper's ordering holds here too
