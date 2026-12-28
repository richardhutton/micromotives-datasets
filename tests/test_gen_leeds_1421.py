"""The leeds_1421 recipe (valence framing: which of two Leeds-London trains UK adults choose).

The generator reads eight SurveyEngine version files (each a `data` and a `dictionary` sheet)
and the covariates file, and writes one recipe with one arm per distinct table. These tests stop
a hand edit drifting from it and check the facts the rows rest on, without the generator:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, each row's version and design row are re-derived from the covariates
  file (treatment_choice, design_k_offset) and the task's place, its answer is the version
  file's pref1, and its condition is re-rendered here from that version's dictionary and the
  row's codes, word for word;
- between two versions that differ in one frame, on the same design row, the table changes in
  that frame's lines and nowhere else (the version files' own spellings set aside);
- the persona is the covariates' labels;
- a sanity check, not a reference (none exists): from the built rows, the cheaper train and the
  quicker train are each chosen more often than not.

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
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_leeds_1421.py"
RAW = REPO / "data" / "raw" / "leeds_1421"
COV = RAW / "valence_frame_survey_covariates.xlsx"
BUILT = REPO / "data" / "processed" / "leeds_1421.parquet"
FRAMES = {  # README, section 4
    1: ("loss", "negative", "loss"),
    2: ("loss", "negative", "gain"),
    3: ("loss", "positive", "loss"),
    4: ("loss", "positive", "gain"),
    5: ("gain", "negative", "loss"),
    6: ("gain", "negative", "gain"),
    7: ("gain", "positive", "loss"),
    8: ("gain", "positive", "gain"),
}


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_leeds_1421", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_leeds_1421"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not COV.exists(), reason="leeds_1421 not downloaded")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="leeds_1421 not built")


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


@functools.cache
def _data(v: int) -> pd.DataFrame:
    return pd.read_excel(RAW / f"valence_frame_survey_v{v}.xlsx", sheet_name="data")


@functools.cache
def _labels(v: int) -> dict[str, tuple[str, dict[int, str]]]:
    """variable -> (name, {code: label, HTML stripped}), read here without the generator."""
    import openpyxl

    ws = openpyxl.load_workbook(RAW / f"valence_frame_survey_v{v}.xlsx")["dictionary"]
    out: dict[str, tuple[str, dict[int, str]]] = {}
    var = ""
    for row in ws.iter_rows(values_only=True):
        if row[1] is not None and row[1] != "variable":
            var = str(row[1])
            out[var] = (str(row[2]), {})
        elif var and row[2] is not None and row[3] is not None:
            text = " ".join(re.sub(r"<[^>]*>", "", str(row[3])).split())
            out[var][1][int(row[2])] = text
    return out


def _table(v: int, codes: dict[str, int]) -> str:
    """The two trains as the recipe lays them out, from the dictionary and the codes."""
    lab = _labels(v)
    parts = []
    for side, train in (("a1", "Train 1"), ("a2", "Train 2")):
        lines = [train]
        for x in ("x1", "x2", "x3", "x4", "x5", "x6"):
            code = codes[f"{side}_{x}"]
            if code == 6 and x in ("x3", "x4", "x6"):
                continue
            name = lab[f"{side}_x3" if x == "x4" else f"{side}_{x}"][0]
            lines.append(f"{name}: {lab[f'{side}_{x}'][1][code]}")
            if x == "x6" and codes[f"{side}_x7"] in (2, 3):
                cap = lab[f"{side}_x7"][1][codes[f"{side}_x7"]]
                lines.append(
                    "(here the screen showed a tree icon diagram, which is not in the deposit) "
                    + cap
                )
        parts.append("\n".join(lines))
    return "\n\n".join(parts)


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


@needs_raw
def test_coded_file_is_what_prep_writes() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE)
    fresh = pd.read_csv(pd.io.common.StringIO(gen.prep().to_csv(index=False)))
    pd.testing.assert_frame_equal(on_disk, fresh)


@needs_raw
def test_arm_count_and_sharing() -> None:
    arms = gen.arm_list()
    assert len(arms) == 446
    shared = [a["factors"]["versions"] for a in arms if "," in a["factors"]["versions"]]
    assert sorted(set(shared)) == ["V1, V2", "V3, V4", "V5, V6"] and len(shared) == 34
    assert all(
        a["factors"]["goal_frame"] == gen.NOT_SHOWN for a in arms if "," in a["factors"]["versions"]
    )


@needs_raw
@needs_built
def test_rows_are_the_deposits_tasks_and_answers() -> None:
    rows = _built()
    assert len(rows) == 410 * 16 and rows["participant_id"].nunique() == 410
    cov = pd.read_excel(COV, sheet_name="covariates_data").set_index("RID")
    tasks = pd.concat([_data(v).assign(version=v) for v in FRAMES]).set_index(["RID", "SCENARIO"])
    cols = [f"{s}_x{i}" for s in ("a1", "a2") for i in range(1, 8)]
    wrong_answer = wrong_text = wrong_assign = 0
    for r in rows.itertuples():
        rid = int(re.search(r"leeds1421_(\d+)$", str(r.participant_id)).group(1))  # type: ignore[union-attr]
        k, seq = divmod(int(r.task_num), 4)  # task_num = SCENARIO - 1
        t = tasks.loc[(rid, int(r.task_num) + 1)]
        c = cov.loc[rid]
        version = int(str(c["treatment_choice"]).split(",")[k])
        block = str(c["block_choice"]).split(",")[k]
        design_row = 4 * (ord(block) - ord("a")) + seq + 1
        wrong_assign += int(t["version"]) != version or int(t["DESIGN_ROW"]) != design_row
        wrong_answer += int(r.response_num) != int(t["pref1"])
        codes = {col: int(t[col]) for col in cols}
        wrong_text += r.condition.split("\n\nWhich would")[0] != _table(version, codes)
    assert wrong_assign == 0, f"{wrong_assign} rows' version or design row differ"
    assert wrong_answer == 0, f"{wrong_answer} answers differ from pref1"
    assert wrong_text == 0, f"{wrong_text} tables differ from the dictionary"


@needs_raw
@needs_built
def test_condition_is_the_table_alone() -> None:
    rows = _built().drop_duplicates("condition_num")
    assert len(rows) == 446
    for cond in rows["condition"]:
        assert cond.startswith("Train 1\nTravel Cost: £")
        assert "\n\nTrain 2\nTravel Cost: £" in cond
        assert "<" not in cond and "opt1" not in cond and "Seat Availability2" not in cond
    q = _built()["outcome"].unique()
    assert len(q) == 1 and q[0].startswith('Which would you choose? 1 means "Train 1"; 2 means')


def _framed_lines(text: str) -> dict[str, str]:
    """attribute line -> value, spellings that differ between files set aside."""
    out = {}
    for train in text.split("\n\n"):
        name, *lines = train.split("\n")
        for i, ln in enumerate(lines):
            key = ln.split(": ", 1)[0] if ": " in ln else f"caption{i}"
            key = "service" if key.startswith("Service Quality") else key
            value = ln.split(": ", 1)[-1].replace("minutes", "mins")
            value = value.replace("seats of the 200 seats", "of the 200 seats")
            out[f"{name}|{key}"] = value
    return out


FRAMED_KEYS = {0: ("Seat Availability",), 1: ("service",), 2: ("CO2 Emissions",)}


@needs_raw
@pytest.mark.parametrize("frame", [0, 1, 2])
def test_each_frame_changes_its_lines_only(frame: int) -> None:
    pairs = [
        (v, w)
        for v in FRAMES
        for w in FRAMES
        if v < w
        and [FRAMES[v][i] != FRAMES[w][i] for i in range(3)].count(True) == 1
        and FRAMES[v][frame] != FRAMES[w][frame]
    ]
    assert len(pairs) == 4
    changed = 0
    for v, w in pairs:
        for row in range(1, 61):
            a = _framed_lines(gen.render(v, row))
            b = _framed_lines(gen.render(w, row))
            assert a.keys() == b.keys(), (v, w, row)
            diff = {k.split("|")[1] for k in a if a[k] != b[k]}
            assert diff <= set(FRAMED_KEYS[frame]), (v, w, row, diff)
            changed += bool(diff)
    # Every row shows the seat and service frames; the goal frame only where emissions differ.
    assert changed == (4 * 60 if frame < 2 else 4 * 48)


@needs_raw
@needs_built
def test_persona_is_the_covariates_labels() -> None:
    import json

    cov = pd.read_excel(COV, sheet_name="covariates_data").set_index("RID")
    people = _built().drop_duplicates("participant_id")
    ages = {2: "18-24", 3: "25-34", 4: "35-44", 5: "45-54", 6: "55-64", 7: "65+"}
    wrong = 0
    for r in people.itertuples():
        rid = int(re.search(r"leeds1421_(\d+)$", str(r.participant_id)).group(1))  # type: ignore[union-attr]
        p = json.loads(r.persona)
        extra = p.get("extra", {})
        wrong += extra.get("age_band") != ages[int(cov.at[rid, "Age"])]
        wrong += p.get("gender") != {1: "Male", 2: "Female"}[int(cov.at[rid, "Gender"])]
        n = int(cov.at[rid, "risk_preference"]) - 1
        wrong += not str(extra.get("willingness_to_take_risks", "")).startswith(f"{n} on a scale")
        wrong += p.get("income_personal") is None
    assert wrong == 0, f"{wrong} persona values differ from the covariates"


def _seat_chance(level: str) -> float:
    """The chance of a seat: free seats over 200 if certain, the stated chance if risky."""
    if level.startswith("certain"):
        return int(re.search(r"\((\d+) free\)", level).group(1)) / 200  # type: ignore[union-attr]
    return int(re.search(r"(\d+)% chance", level).group(1)) / 100  # type: ignore[union-attr]


@needs_built
def test_logit_signs_are_sensible() -> None:
    """A sanity check, not a reference (none exists): a binary logit of choosing Train 1 on the
    two trains' differences. Fare and time lower the chance; satisfaction, a better chance of a
    seat and lower emissions raise it."""
    rows = _built()
    f = pd.DataFrame(list(rows["factors"]))
    mins = {"2 hours": 0, "2 hours 10 mins": 10, "2 hours 20 mins": 20, "2 hours 30 mins": 30}
    mins["2 hours 40 mins"] = 40

    def diff(col: str, fn: Any) -> np.ndarray:
        return np.asarray(f[f"t1_{col}"].map(fn) - f[f"t2_{col}"].map(fn), dtype=float)

    def less(x: str) -> float:
        if x == "equal":
            return 0.0
        kg = float(re.search(r"(\d+)kg", x).group(1))  # type: ignore[union-attr]
        return kg if x.startswith("Train 1") else -kg

    x = np.column_stack(
        [
            np.ones(len(f)),
            diff("cost", lambda v: int(v.lstrip("£"))) / 10,
            diff("time", mins.__getitem__) / 10,
            diff("service", lambda v: int(v.split("%")[0])) / 10,
            diff("seat", _seat_chance),
            f["co2_difference"].map(less).to_numpy(dtype=float),
        ]
    )
    y = (rows["response_num"].to_numpy() == 1).astype(float)
    b = np.zeros(x.shape[1])
    for _ in range(30):
        p = 1 / (1 + np.exp(-x @ b))
        b -= np.linalg.solve(-(x * (p * (1 - p))[:, None]).T @ x, x.T @ (y - p))
    _, cost, time, sat, seat, co2 = b
    assert cost < -0.5 and time < 0 and sat > 0 and seat > 0 and co2 > 0, b
