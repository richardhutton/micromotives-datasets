"""The 8LXNQK recipes (Barnes, Blumenau & Lauderdale, multivariate tax summary experiment, UK).

The generator reads the words from the deposit's screenshots and every piped value from the
authors' pre-drawn allocation file. These tests stop a hand edit drifting from it and check the
facts the rows rest on:

- the recipes and the coded files are what the generator writes;
- the task screen the template renders for treat_no 1466 is the screenshot, and the fixed
  words carry no task number or count;
- from the BUILT rows, every row's task table and bullet list state, line by line, the
  allocation strings for the treat_no the DEPOSIT records for that person's task, read here
  without the generator, and the answer is the deposit's;
- from the BUILT rows, the quantities the authors' analysis.R derives before its Stan model
  (the answer table per task and its chi-squared test, the "not sure" counts per respondent,
  and per category the sum of the change in pounds by answer, the count of tasks changing it
  and the SD of its nonzero changes) equal their values from analysis.R's own data steps, run
  once in R on the deposit and pinned below. The changes are parsed from the CONDITION TEXT, so
  a row whose table belongs to another task, or whose answer belongs to another table, fails;
- the validation survey's built rows give the manuscript's weighted shares.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_8LXNQK.py"
RAW = REPO / "data" / "raw" / "8LXNQK"
MAIN = RAW / "main_experiment_data.orig"
VALIDATION = RAW / "validation_experiment_data.orig"
ALLOC = RAW / "yg_allocations.orig"
BUILT = REPO / "data" / "processed" / "8LXNQK_proposals.parquet"
BUILT_V = REPO / "data" / "processed" / "8LXNQK_validation.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_8LXNQK", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_8LXNQK"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not MAIN.exists(), reason="8LXNQK not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and BUILT_V.exists()), reason="8LXNQK not built"
)

# --- pinned: analysis.R's data steps (lines 52-75, 96-97, 166-258), run in R 4 on the deposit,
# 16 Dec 2026, with car::recode replaced by the same mapping in base R. ----------------------
N = 3_533
ANSWER_TABLE = {  # task -> (current, proposed, not sure): apply(Y, 2, table)
    1: (1655, 824, 1054),
    2: (1664, 917, 952),
    3: (1676, 904, 953),
    4: (1713, 838, 982),
    5: (1706, 886, 941),
}
CHISQ = 5.993263164264  # chisq.test(apply(Y[,-1],2,table)), df 6
NS_COUNT = {0: 1846, 1: 565, 2: 305, 3: 126, 4: 126, 5: 565}  # table(ns_count)
# Xmat: per area, sum of the change in £ by the authors' Y (1 current, 2 not sure, 3
# proposed), the number of nonzero changes, and sd of the nonzero changes (Treatment_sd).
XMAT: dict[str, tuple[tuple[int, int, int], int, float]] = {
    "Total tax": ((-18314, 7894, 16034), 11718, 40.895062157456),
    "Defence": ((3239, 489, -1413), 4014, 30.966819323388),
    "Welfare": ((4334, 1273, -6512), 4129, 59.528364031215),
    "Education": ((-10974, 4997, 7699), 4132, 45.881511909446),
    "Health": ((-23333, 610, 22265), 4093, 57.251880303419),
    "UK contributions to the EU budget": ((5165, -171, -4419), 4134, 11.522949916731),
    "Business and Industry": ((5396, -1449, -3342), 4083, 22.235165514886),
    "State Pensions": ((-10422, 920, 9884), 4029, 45.430435547960),
    "Criminal Justice": ((809, 423, 1080), 4030, 28.748857388933),
    "Environment": ((-1757, 175, 1860), 4033, 17.632370947540),
    "Transport": ((949, 137, -838), 4065, 28.653839827781),
    "Culture": ((2693, -785, -4534), 4065, 17.245874189499),
    "Housing and Utilities": ((-595, 1290, 959), 4036, 17.254104778624),
    "Overseas Aid": ((5747, -206, -6927), 4152, 13.812536179655),
}
AUTHORS_Y = {1: 1, 3: 2, 2: 3}  # our code (deposit's) -> analysis.R's factor level
# Validation: prop.table(xtabs(W8 ~ experiment1)), current / proposed / not sure.
VALIDATION_WEIGHTED = (0.246057016044, 0.394978422962, 0.358964560994)
VALIDATION_COUNTS = {1: 868, 2: 1488, 3: 1231}

TASK_SCREENSHOT_BULLETS = [  # exp_1_p_2.png, typed again here: the three spending bullets
    "The total tax paid would stay the same.",  # have no full stop on the screen
    "Spending on Welfare would decrease",
    "Spending on Health would increase",
    "Spending on Overseas Aid would decrease",
    "Spending on all other categories would stay the same.",
]


@functools.cache
def _main() -> pd.DataFrame:
    df, _ = pyreadstat.read_sav(str(MAIN))
    return df


@functools.cache
def _alloc() -> pd.DataFrame:
    return pd.read_csv(ALLOC, dtype=str, keep_default_na=False).set_index("treat_no")


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


def _task_part(condition: str) -> tuple[list[str], list[str]]:
    """(the four table lines, the five bullets) of a row's task screen."""
    task = condition.split(gen.INTRO_PURPOSE + "\n\n", 1)[1]
    heading, table, bullets = task.split("\n\n")
    assert heading == gen.TASK_HEADING
    lines = table.split("\n")
    assert lines[0] == gen.TASK_HEADER
    blines = bullets.split("\n")
    assert blines[0] == gen.SUMMARY_LEAD
    return lines[1:], [b.removeprefix("- ") for b in blines[1:]]


def _pounds(s: str) -> int:
    m = re.fullmatch(r"([+-]?)£(\d+)", s)
    assert m, s
    return int(m.group(2)) * (-1 if m.group(1) == "-" else 1)


# --- the recipes are what the generator writes -----------------------------------------------


@needs_raw
@pytest.mark.parametrize("experiment", ["proposals", "validation"])
def test_coded_file_is_generated(experiment: str) -> None:
    path = RAW / gen.DATA_FILE[experiment]
    fresh = gen.prep(experiment)
    tmp = RAW / f".fresh_{experiment}.csv"
    fresh.to_csv(tmp, index=False)
    try:
        assert path.read_text() == tmp.read_text()
    finally:
        tmp.unlink()


@needs_raw
@pytest.mark.parametrize("experiment", ["proposals", "validation"])
def test_recipe_is_generated(experiment: str) -> None:
    assert gen.RECIPE[experiment].read_text() == gen.dump(experiment)


# --- the words -------------------------------------------------------------------------------


@needs_raw
def test_task_screen_is_the_screenshot() -> None:
    rec = _alloc().loc["1466"].to_dict()
    rec["treat_no"] = "1466"
    # The generator's own rendering of treat_no 1466, against the screenshot typed here.
    rendered = gen.task_screen(gen.levels_of(rec))
    assert rendered == gen.TASK_SCREENSHOT
    lines, bullets = _task_part(gen.INTRO_PURPOSE + "\n\n" + rendered)
    assert lines == [
        "Welfare | 991 | 981 | -£10 | -1%",
        "Health | 828 | 864 | +£36 | +4.3%",
        "Overseas Aid | 45 | 19 | -£26 | -57%",
        "Total tax | 4078 | 4078 | £0 | 0%",
    ]
    assert bullets == TASK_SCREENSHOT_BULLETS
    assert rec["policy_1"] == "Welfare" and rec["policy_3_proposed"] == "19"
    gen.check_screenshot()  # and the template renders treat_no 1466 to exactly that


def test_fixed_words_carry_no_position_or_count() -> None:
    text = gen.template_text() + "\n" + gen.VALIDATION_TEXT
    assert not re.search(r"\b(task|question|page|screen)\s*#?\d", text, re.I)
    assert not re.search(r"\b\d+\s+of\s+\d+\b|\bfive\b|\bfirst\b|\bnext\b", text, re.I)
    assert "Task" not in text and "{" not in gen.VALIDATION_TEXT


def test_template_places_every_dimension_and_its_bullet() -> None:
    t = gen.template_text()
    for d in gen.DIMS:
        assert t.count(f"{{{d}}}") == 1 and t.count(f"{{{d}.bullet}}") == 1


# --- the built rows against the deposit -----------------------------------------------------


@needs_raw
@needs_built
@pytest.mark.slow
def test_every_row_prints_its_own_proposal_and_answer() -> None:
    df = _main().set_index("ID")
    alloc = _alloc()
    built = _built()
    assert len(built) == N * 5 and built["participant_id"].nunique() == N
    for row in built.itertuples(index=False):
        pid = int(str(row.participant_id).split(":")[1])
        t = int(row.task_num) + 1
        rec = alloc.loc[str(int(df.loc[pid, f"exp{t}"]))]
        lines, bullets = _task_part(str(row.condition))
        want = [
            " | ".join(
                rec[f"policy_{k}{s}"]
                for s in ("", "_current", "_proposed", "_change_pound", "_change_pct")
            )
            for k in (1, 2, 3)
        ] + [
            " | ".join(
                ["Total tax", "4078"]
                + [
                    rec[c]
                    for c in (
                        "total_tax_proposed",
                        "total_tax_change_pounds",
                        "total_tax_change_pct",
                    )
                ]
            )
        ]
        assert lines == want
        assert bullets == [f"The total tax paid would {rec['total_tax_text']}."] + [
            f"Spending on {rec[f'policy_{k}']} would {rec[f'policy_{k}_text']}" for k in (1, 2, 3)
        ] + ["Spending on all other categories would stay the same."]
        assert int(row.response_num) == int(df.loc[pid, f"experiment{t}"])
        assert str(row.condition).startswith(gen.INTRO + "\n\n")


# --- the answer key: analysis.R's data steps, from the built rows ----------------------------


@needs_built
@pytest.mark.slow
def test_answer_table_and_not_sure_counts() -> None:
    b = _built()
    for t, (cur, prop, ns) in ANSWER_TABLE.items():
        counts = b.loc[b["task_num"] == t - 1, "response_num"].value_counts()
        assert (counts.get(1.0), counts.get(2.0), counts.get(3.0)) == (cur, prop, ns)
    table = np.array([ANSWER_TABLE[t] for t in (2, 3, 4, 5)]).T
    built_table = np.array(
        [
            [int((b.loc[b["task_num"] == t - 1, "response_num"] == c).sum()) for c in (1, 2, 3)]
            for t in (2, 3, 4, 5)
        ]
    ).T
    assert (built_table == table).all()
    expected = (
        built_table.sum(1, keepdims=True) * built_table.sum(0, keepdims=True) / built_table.sum()
    )
    assert abs(((built_table - expected) ** 2 / expected).sum() - CHISQ) < 1e-9
    ns = b.assign(ns=b["response_num"] == 3).groupby("participant_id")["ns"].sum()
    assert ns.value_counts().to_dict() == NS_COUNT


@needs_built
@pytest.mark.slow
def test_changes_by_answer_reproduce_the_authors_design_matrix() -> None:
    b = _built()
    areas = list(XMAT)
    change = {a: np.zeros(len(b), dtype=int) for a in areas}
    for i, cond in enumerate(b["condition"]):
        lines, _ = _task_part(cond)
        for line in lines:
            name, cur, prop, chg, _pct = line.split(" | ")
            change[name][i] = _pounds(chg)
            assert int(prop) - int(cur) == _pounds(chg)
    y = b["response_num"].astype(int).map(AUTHORS_Y).to_numpy()
    for a, (sums, nonzero, sd) in XMAT.items():
        c = change[a]
        assert tuple(int(c[y == k].sum()) for k in (1, 2, 3)) == sums, a
        assert int((c != 0).sum()) == nonzero, a
        assert abs(float(np.std(c[c != 0], ddof=1)) - sd) < 1e-9, a


@needs_raw
@needs_built
def test_validation_rows_reproduce_the_manuscripts_shares() -> None:
    v = pd.read_parquet(BUILT_V)
    assert v["condition"].nunique() == 1 and v["condition"].iloc[0] == gen.VALIDATION_TEXT
    assert v["outcome"].str.startswith(gen.VALIDATION_QUESTION + " 1 means").all()
    assert v["response_num"].value_counts().to_dict() == VALIDATION_COUNTS
    dep, _ = pyreadstat.read_sav(str(VALIDATION))
    w = dep.set_index("ID")["W8"]
    ids = v["participant_id"].str.removeprefix("8LXNQK:validation-").astype(int)
    weights = w.loc[ids].to_numpy()
    shares = [weights[v["response_num"].to_numpy() == k].sum() / weights.sum() for k in (1, 2, 3)]
    assert np.allclose(shares, VALIDATION_WEIGHTED, atol=1e-12)
    # The manuscript's rounded figures: 39% support, 25% current, 36% not sure.
    assert [round(100 * s) for s in shares] == [25, 39, 36]
