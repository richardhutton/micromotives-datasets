"""The osf_vb2s8 recipes (Aldoh, Sparks & Harris, Registered Report, RSOS 2024): a dynamic or
static norm about British people eating less meat, as text, with outcomes straight after (t1)
and a week later (t2).

The generator reads each person's arm from the deposit's `condition` and the texts from the
fielded surveys' print previews. These tests stop a hand edit drifting from it and check the
Registered Report's numbers:

- from the BUILT rows: Table 4's n and T1 means for the two text arms, and the post hoc
  text-only simple effects in the Results (b = -4.69, -5.29, -7.88);
- from the DEPOSIT with the preregistered exclusions: Table 3's n (1,294; 1,098 at T2; 1,092
  for the FFQ meat change) and its means, which differ from Table 4's own weighted means in the
  second decimal (asserted, below);
- every built arm and answer re-derived from 01_merged.csv with mappings written out here, not
  imported from the generator.

The paper's numbers are transcribed here, so a change in the generator cannot pass silently.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_vb2s8.py"
RAW = REPO / "data" / "raw" / "osf_vb2s8"
MERGED = RAW / "github" / "data" / "01_merged.csv"
FINAL = RAW / "authors_final_sample.csv"
BUILT = {w: REPO / "data" / "processed" / f"osf_vb2s8_{w}.parquet" for w in ("t1", "t2")}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_vb2s8", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_vb2s8"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

# Table 4 (T1, text arms): n, then M for attitude, interest, intention.
TABLE4 = {"dy_text": (260, 52.13, 42.52, 43.56), "st_text": (259, 56.82, 47.81, 51.44)}
# Results, H2 post hoc, visual cue absent: dynamic minus static, b.
SIMPLE_TEXT = {"attitude": -4.69, "interest": -5.29, "intention": -7.88}
# Table 3: n, M (whole final sample, all five arms).
TABLE3 = {
    "interest_T1_1": (1294, 46.76),
    "attitude_T1_1": (1294, 56.02),
    "intentionuni_T1_1": (1294, 48.36),
    "intentionbi_T1_1": (1294, 50.16),
    "interest_T2_1": (1098, 48.24),
    "attitude_T2_1": (1098, 57.33),
    "intentionuni_T2_1": (1098, 50.49),
    "intentionbi_T2_1": (1098, 49.76),
}
TABLE3_PROJECTED = 41.22
TABLE3_FFQ_CHANGE = (1092, -1.30)

# Written out here, independently of the generator.
ARM = {"dy_text": 0, "st_text": 1}
FFQ_CODE = {
    "Never": 1,
    "Once (during those 7 days)": 2,
    "Twice": 3,
    "Three times": 4,
    "Four times": 5,
    "Five times": 6,
    "Six times": 7,
    "Seven times": 8,
    "2 times per day": 9,
    "3 times per day": 10,
    "4 or more times per day": 11,
}
# main_analysis.R's servings per week, for Table 3's FFQ meat change.
SERVINGS = {
    "Never": 0,
    "Once (during those 7 days)": 1,
    "Twice": 2,
    "Three times": 3,
    "Four times": 4,
    "Five times": 5,
    "Six times": 6,
    "Seven times": 7,
    "2 times per day": 14,
    "3 times per day": 21,
    "4 or more times per day": 28,
}
T1_TASKS = [
    "interest_T1_1",
    "attitude_T1_1",
    "intentionuni_T1_1",
    "intentionbi_T1_1",
    "cons_now_perc_1",
    "cons_next_perc_1",
    "cons_six_perc_1",
]
T2_TASKS = [
    "interest_T2_1",
    "attitude_T2_1",
    "intentionuni_T2_1",
    "intentionbi_T2_1",
    *[f"FFQ_T2_{i}" for i in range(1, 16)],
    "think_reduce",
    "active_reduce",
]


# --- the recipes -----------------------------------------------------------------------------
def test_recipes_are_generated() -> None:
    for wave, path in gen.RECIPES.items():
        assert path.read_text() == gen.render(wave), path.name


def test_coded_files_are_generated() -> None:
    if not FINAL.exists():
        pytest.skip("osf_vb2s8 not fetched")
    for wave, fresh in gen.prep().items():
        on_disk = pd.read_csv(RAW / gen.DATA_FILES[wave])
        fresh.to_csv(tmp := RAW / ".fresh.csv", index=False)
        try:
            assert on_disk.equals(pd.read_csv(tmp)), wave
        finally:
            tmp.unlink()


def test_arm_texts() -> None:
    for wave in (1, 2):
        cond = gen.recipe(wave)["condition"]
        assert cond["shared_context"] == (
            "Please read the following carefully.\n\nThis survey is about meat consumption. "
            "We are defining meat as any animal flesh (pork, chicken, beef, fish, etc.)."
        )
        arms = {a["condition_num"]: a for a in cond["arms"]}
        assert [arms[n]["factors"]["norm"] for n in (0, 1)] == ["dynamic", "static"]
        assert "a number increasing every year over the previous 5 years" in arms[0]["text"]
        assert "essentially the same number as in each of the previous 5 years" in arms[1]["text"]
        for a in arms.values():
            assert a["text"].count("\n- ") == 4
            assert "Veganuary-style events" in a["text"]
            week = "\"In a week's time, you will be invited to participate in a 2 minute survey"
            assert (week in a["text"]) == (wave == 2)
            assert a["text"].endswith("In that survey:") == (wave == 2)
            # no numbered survey or part (QC 15)
            for word in ("first", "second", "Part 2", "T2", "Time 2"):
                assert word not in a["text"]


def test_outcome_wordings() -> None:
    t1, t2 = gen.recipe(1)["outcomes"], gen.recipe(2)["outcomes"]
    assert [o["var"] for o in t1] == [
        "interest", "attitude", "intention", "change", "pct_now", "pct_next", "pct_six"
    ]  # fmt: skip
    assert [o["var"] for o in t2] == [
        "interest", "attitude", "intention", "change",
        *[f"ffq_{i}" for i in range(1, 16)], "reduced", "trying",
    ]  # fmt: skip
    legend = (
        "(The slider's labels, from left to right: Greatly decrease, Decrease, Somewhat "
        "decrease, Maintain current level, Somewhat increase, Increase, Greatly Increase.)"
    )
    assert t1[3]["question"] == (
        "Do you intend to increase or to decrease your meat consumption over the next week "
        f"(7 days)?\n{legend}"
    )
    assert t2[3]["question"] == (
        "Do you intend to increase or to decrease your meat consumption over the week "
        f"(7 days)?\n{legend}"
    )
    assert t1[1]["question"] == '"My attitude towards eating less meat is..."'
    assert t1[0]["scale"] == {
        "min": 0, "max": 100, "min_label": "Not at all interested",
        "mid_label": "Somewhat interested", "max_label": "Extremely interested",
    }  # fmt: skip
    assert t1[4]["scale"] == {"min": 0, "max": 100}
    assert t1[6]["question"].endswith("SIX years from now?\nPercentage of people (%)")
    chicken = t2[5]
    assert 'Report only the answer for "Chicken (fried chicken, in soup' in chicken["question"]
    assert chicken["question"].endswith("(1) Never\n(2) Once (during those 7 days)\n(3) Twice\n"
        "(4) Three times\n(5) Four times\n(6) Five times\n(7) Six times\n(8) Seven times\n"
        "(9) 2 times per day\n(10) 3 times per day\n(11) 4 or more times per day")  # fmt: skip
    assert t2[19]["question"].startswith("Do you think you reduced your meat consumption")
    assert t2[20]["scale"] == {"min": 1, "max": 2, "min_label": "Yes", "max_label": "No"}
    assert [o["task_num"] for o in t2] == list(range(21))


# --- the deposit -----------------------------------------------------------------------------
@pytest.fixture(scope="module")
def final() -> pd.DataFrame:
    if not (MERGED.exists() and FINAL.exists()):
        pytest.skip("osf_vb2s8 not fetched")
    m = pd.read_csv(MERGED)
    m = m[~m["PROLIFIC_ID"].duplicated(keep=False)].set_index("PROLIFIC_ID")
    ids = pd.read_csv(FINAL)["PROLIFIC_ID"]
    return m.loc[ids]


def test_table3_from_the_deposit(final: pd.DataFrame) -> None:
    assert len(final) == 1294
    for col, (n, mean) in TABLE3.items():
        s = final[col].dropna()
        assert len(s) == n, col
        # Table 3 is 0.01-0.05 off Table 4's own weighted means on the same people (T1
        # interest: Table 4 gives 46.75; Table 3 prints 46.76), so it is checked to 0.06.
        assert abs(s.mean() - mean) < 0.06, (col, s.mean())
    proj = final[["cons_now_perc_1", "cons_next_perc_1", "cons_six_perc_1"]].mean(axis=1)
    assert abs(proj.mean() - TABLE3_PROJECTED) < 0.06
    meat = range(2, 8)
    t1 = sum(final[f"FFQ_{i}"].map(SERVINGS) for i in meat)
    t2 = sum(final[f"FFQ_T2_{i}"].map(SERVINGS) for i in meat)
    change = (t2 - t1).dropna()
    assert len(change) == TABLE3_FFQ_CHANGE[0]
    assert abs(change.mean() - TABLE3_FFQ_CHANGE[1]) < 0.03


def test_table3_t1_disagrees_with_table4_weighted() -> None:
    """The reason for the tolerance above, from the paper alone: Table 4's five cells, weighted
    by their n, give 46.75 for T1 interest, not Table 3's 46.76."""
    cells = [(262, 49.43), (260, 42.52), (261, 47.22), (259, 47.81), (252, 46.76)]
    weighted = sum(n * m for n, m in cells) / sum(n for n, _ in cells)
    assert round(weighted, 2) == 46.75 != TABLE3["interest_T1_1"][1]


# --- the built rows --------------------------------------------------------------------------
@pytest.fixture(scope="module")
def built() -> dict[str, pd.DataFrame]:
    if not all(p.exists() for p in BUILT.values()):
        pytest.skip("osf_vb2s8 not built")
    out = {}
    for w, p in BUILT.items():
        d = pd.read_parquet(p)
        d["pid"] = d["participant_id"].str.split(":").str[-1]
        out[w] = d
    return out


def test_table4_from_the_built_rows(built: dict[str, pd.DataFrame]) -> None:
    t1 = built["t1"]
    means: dict[str, dict[str, float]] = {}
    for cond, (n, att, intr, inten) in TABLE4.items():
        rows = t1[t1["condition_num"].eq(ARM[cond])]
        assert rows["pid"].nunique() == n
        got = rows.groupby("task_num")["response_num"].mean()
        assert [round(got[1], 2), round(got[0], 2), round(got[2], 2)] == [att, intr, inten]
        means[cond] = {"attitude": got[1], "interest": got[0], "intention": got[2]}
    for k, b in SIMPLE_TEXT.items():
        assert round(means["dy_text"][k] - means["st_text"][k], 2) == b, k


def _expected(final: pd.DataFrame, cols: list[str]) -> pd.DataFrame:
    text = final[final["condition"].isin(list(ARM))]
    want = pd.DataFrame(index=text.index)
    want["arm"] = text["condition"].map(ARM)
    for task, col in enumerate(cols):
        s = text[col]
        if col.startswith("FFQ_"):
            s = s.map(FFQ_CODE)
        elif col in ("think_reduce", "active_reduce"):
            s = s.map({"Yes": 1, "No": 2})
        want[task] = s
    return want


def test_built_arms_and_answers_equal_the_deposit(
    built: dict[str, pd.DataFrame], final: pd.DataFrame
) -> None:
    for wave, cols in (("t1", T1_TASKS), ("t2", T2_TASKS)):
        want = _expected(final, cols)
        b = built[wave]
        arm = b.groupby("pid")["condition_num"].agg(["min", "max"])
        assert (arm["min"] == arm["max"]).all()
        got = b.pivot_table(index="pid", columns="task_num", values="response_num", aggfunc="first")
        got["arm"] = arm["min"]
        if wave == "t2":
            want = want[want[list(range(len(cols)))].notna().any(axis=1)]
        assert sorted(got.index) == sorted(want.index), wave
        got = got.loc[want.index]
        assert (got["arm"].to_numpy() == want["arm"].to_numpy()).all(), wave
        for task in range(len(cols)):
            g, w = got[task], want[task]
            assert g.isna().equals(w.isna()), (wave, task)
            assert (g[w.notna()].to_numpy() == w[w.notna()].to_numpy()).all(), (wave, task)
    assert len(built["t1"]) == 519 * 7
    assert built["t2"]["pid"].nunique() == 459 and len(built["t2"]) == 459 * 4 + 455 * 17


def test_built_persona(built: dict[str, pd.DataFrame], final: pd.DataFrame) -> None:
    import json

    left_right = ["Very left wing", "Left wing", "Somewhat left wing", "Centre",
                  "Somewhat right wing", "Right wing", "Very right wing"]  # fmt: skip
    for b in built.values():
        people = b.drop_duplicates("pid").set_index("pid")
        p = people["persona"].map(lambda x: json.loads(x) if isinstance(x, str) else dict(x))
        src = final.loc[people.index]
        assert (p.map(lambda x: x["age"]).to_numpy() == src["age"].to_numpy()).all()
        assert (p.map(lambda x: x["gender"]).to_numpy() == src["gender"].to_numpy()).all()
        lr = p.map(lambda x: x["extra"]["left_right_self_placement"])
        assert (lr.to_numpy() == src["politics_1"].map(lambda v: left_right[int(v) - 1])).all()
        ident = p.map(lambda x: x["extra"].get("national_identity"))
        assert (ident.fillna("-").to_numpy() == src["country"].fillna("-").to_numpy()).all()
