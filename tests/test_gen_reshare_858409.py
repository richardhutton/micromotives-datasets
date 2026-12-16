"""The reshare_858409 recipe (Sleiman, Grasso, Pattie et al., Political Studies 2026,
"Polarising punchlines": jokes about lefties or Tories, the same criticisms said seriously, or
weather content, and affective polarisation; UKDS ReShare 858409, safeguarded).

The generator takes the six screens from the stimuli file (one transcribed from its
screenshot), the questions from the questionnaire, and each person's arm, answers and persona
from Deltapoll's file. These tests stop a hand edit drifting from it and check the facts the
rows rest on:

- the recipe and the coded file are what the generator writes;
- from the BUILT rows, each person's arm is their `StimAllocation` and every answer is the
  deposit's, read here without the generator; the 26 who did not pledge are absent;
- each arm carries its own text;
- from the BUILT rows, the article's Table 1 cell Ns (side from the built persona);
- from the BUILT rows, the thermometer and trait-rating columns of its Table 2: all 22
  contrasts and standard errors to the printed three decimals (weighted least squares on the
  saturated tone x target model with the article's controls; the weight read from the deposit).

Nothing here prints a respondent's row: assertion messages carry only names and aggregates.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pyreadstat
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_reshare_858409.py"
BUILT = REPO / "data" / "processed" / "reshare_858409.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_reshare_858409", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_reshare_858409"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.DTA.exists(), reason="reshare_858409 not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="reshare_858409 not built")

# Table 1: (humorous, target) -> n, non-centrists of the 2,011.
TABLE_1 = {
    (True, "in"): 249,
    (True, "out"): 236,
    (True, "none"): 248,
    (False, "in"): 250,
    (False, "out"): 263,
    (False, "none"): 247,
}
# Table 2: contrast -> (thermometer, trait ratings), each (estimate, SE) as printed.
TABLE_2 = {
    "A in-control": ((0.035, 0.026), (0.059, 0.018)),
    "A out-control": ((0.008, 0.026), (0.014, 0.018)),
    "A in-out": ((0.027, 0.026), (0.045, 0.018)),
    "B in-control": ((-0.035, 0.025), (-0.011, 0.018)),
    "B out-control": ((0.002, 0.026), (0.013, 0.018)),
    "B in-out": ((-0.037, 0.026), (-0.024, 0.018)),
    "C control": ((0.024, 0.026), (0.026, 0.018)),
    "C in": ((-0.047, 0.026), (-0.044, 0.018)),
    "C out": ((0.017, 0.026), (0.025, 0.018)),
    "D in": ((-0.071, 0.036), (-0.070, 0.025)),
    "D out": ((-0.007, 0.037), (-0.001, 0.025)),
}
# Each contrast as weights on the saturated model's terms.
CONTRASTS = {
    "A in-control": {"in": 1},
    "A out-control": {"out": 1},
    "A in-out": {"in": 1, "out": -1},
    "B in-control": {"in": 1, "in_h": 1},
    "B out-control": {"out": 1, "out_h": 1},
    "B in-out": {"in": 1, "in_h": 1, "out": -1, "out_h": -1},
    "C control": {"hum": 1},
    "C in": {"hum": 1, "in_h": 1},
    "C out": {"hum": 1, "out_h": 1},
    "D in": {"in_h": 1},
    "D out": {"out_h": 1},
}
ARM_TARGET = {1: "left", 2: "right", 3: "none", 4: "left", 5: "right", 6: "none"}
TASK_OF = {o["var"]: k for k, o in enumerate(gen.outcomes())}


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    df = pd.read_parquet(BUILT)
    df["pid"] = df["participant_id"].str.split(":").str[-1].astype(int)
    return df


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    df, _ = pyreadstat.read_dta(gen.DTA)
    df["ID"] = df["ID"].astype(int)
    return df.set_index("ID")


def point(text: Any) -> float:
    """The scale point of a built '<n> on a scale from ...' persona value; NaN when blank."""
    if not isinstance(text, str):
        return np.nan
    m = re.match(r"(\d+) on a scale from ", text)
    assert m, "unexpected scale rendering"
    return float(m.group(1))


@pytest.fixture(scope="module")
def people(rows: pd.DataFrame, deposit: pd.DataFrame) -> pd.DataFrame:
    """One line per built person: arm, side, controls and the two indices, all from the BUILT
    rows except the weight."""
    first = rows.drop_duplicates("pid").set_index("pid")
    extra = first["persona"].map(lambda p: json.loads(p)["extra"])
    out = pd.DataFrame(index=first.index)
    out["arm"] = first["condition_num"].astype(int)
    lr = extra.map(lambda e: point(e.get("left_right_self_placement")))
    lean = extra.map(lambda e: e.get("left_or_right_if_had_to_pick"))
    lean = lean.map({"Left wing": "left", "Right wing": "right", "Neither": "centre"})
    out["side"] = np.where(lr <= 4, "left", np.where(lr >= 6, "right", lean))
    out["ethnic"] = extra.map(lambda e: e.get("ethnic_group"))
    out["attention"] = extra.map(lambda e: point(e.get("political_attention")))
    wide = rows.pivot(index="pid", columns="task_num", values="response_num")

    def fav(prefix: str) -> pd.Series:
        pos = [wide[TASK_OF[f"Trait_{prefix}_{k}"]] for k in range(1, 6)]
        neg = [6 - wide[TASK_OF[f"Trait_{prefix}_{k}"]] for k in range(6, 9)]
        return (pd.concat(pos + neg, axis=1).mean(axis=1) - 1) / 4

    out["trait"] = (fav("left") - fav("con")).abs()
    t1, t2 = wide[TASK_OF["Thermometer_1"]], wide[TASK_OF["Thermometer_2"]]
    out["therm"] = (t1 - t2).abs() / 100
    out["w8"] = deposit.loc[out.index, "w8"].to_numpy()
    return out


def classified(people: pd.DataFrame) -> pd.DataFrame:
    """The article's analysis sample: left and right only, with in / out / none and humour."""
    d = people[people["side"].isin(["left", "right"])].copy()
    target = d["arm"].map(ARM_TARGET)
    d["target"] = np.where(target == "none", "none", np.where(target == d["side"], "in", "out"))
    d["humour"] = d["arm"].isin([1, 2, 3]).astype(float)
    return d


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    tmp = gen.RAW / ".fresh_reshare_858409.csv"
    gen.prep().to_csv(tmp, index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


@needs_raw
@needs_built
def test_each_person_has_their_deposited_arm_and_answers(
    rows: pd.DataFrame, deposit: pd.DataFrame
) -> None:
    pids = rows["pid"].unique()
    assert len(pids) == 2011
    assert set(pids) == set(deposit.index[deposit["attcheck"].eq(2)])
    arm = deposit.loc[rows["pid"], "StimAllocation"].astype(int).to_numpy()
    assert (rows["condition_num"].to_numpy() == arm).all()
    for var, task in TASK_OF.items():
        sub = rows[rows["task_num"].eq(task)]
        want = deposit.loc[sub["pid"], var].to_numpy(dtype=float)
        assert (sub["response_num"].to_numpy() == want).all(), var
        # Every answer in range is built; every one out of range (a non-answer) is not.
        sc = gen.outcomes()[task]["scale"]
        kept = deposit.loc[pids, var].between(sc["min"], sc["max"]).sum()
        assert len(sub) == kept, var


@needs_built
def test_each_arm_carries_its_own_text(rows: pd.DataFrame) -> None:
    text = rows.groupby("condition_num")["condition"].agg(set)
    assert all(len(t) == 1 for t in text)
    t = {k: next(iter(v)) for k, v in text.items()}
    for k in range(1, 7):
        assert ("Please note that these statements" in t[k]) == (k in (1, 2, 4, 5)), k
        assert ("lefties" in t[k].lower()) == (k in (1, 4)), k
        assert ("Tories" in t[k]) == (k in (2, 5)), k
        assert ("weather" in t[k]) == (k in (3, 6)), k
        assert t[k].endswith("(the jokes were shown in a random order)") == (k in (1, 2, 3)), k
        assert t[k].endswith("(the statements were shown in a random order)") == (k in (4, 5))
    assert "political jokes" in t[1] and "political statements" in t[4]
    assert t[6].startswith("Please read the excerpt below carefully.")
    assert t[6].endswith("for an update of her book Watching the English.")


@needs_raw
@needs_built
def test_table_1_cells(people: pd.DataFrame) -> None:
    assert people["side"].notna().all()
    assert (people["side"] == "centre").sum() == 518  # the article's centrists
    d = classified(people)
    assert len(d) == 2011 - 518
    got = d.groupby([d["humour"].astype(bool), "target"]).size().to_dict()
    assert got == TABLE_1


def wls(d: pd.DataFrame, y: str) -> tuple[np.ndarray, np.ndarray, list[str], int]:
    """WLS of y on the saturated tone x target model and the article's controls, with the
    survey weight; classical (weighted) standard errors."""
    x = pd.DataFrame(index=d.index)
    x["const"] = 1.0
    x["in"] = (d["target"] == "in").astype(float)
    x["out"] = (d["target"] == "out").astype(float)
    x["hum"] = d["humour"]
    x["in_h"] = x["in"] * d["humour"]
    x["out_h"] = x["out"] * d["humour"]
    eth = pd.get_dummies(d["ethnic"], prefix="eth", drop_first=True).astype(float)
    x = pd.concat([x, eth.where(d["ethnic"].notna())], axis=1)
    x["attention"] = d["attention"]
    x["right"] = (d["side"] == "right").astype(float)
    ok = x.notna().all(axis=1) & d[y].notna()
    xm = x[ok].to_numpy(float)
    w = d.loc[ok, "w8"].to_numpy(float)
    w = w / w.mean()
    xw, yw = xm * np.sqrt(w)[:, None], d.loc[ok, y].to_numpy(float) * np.sqrt(w)
    beta, *_ = np.linalg.lstsq(xw, yw, rcond=None)
    e = yw - xw @ beta
    n, k = xm.shape
    cov = (e @ e / (n - k)) * np.linalg.inv(xw.T @ xw)
    return beta, cov, list(x.columns), n


@needs_raw
@needs_built
@pytest.mark.parametrize("column", ["therm", "trait"])
def test_table_2(people: pd.DataFrame, column: str) -> None:
    beta, cov, names, n = wls(classified(people), column)
    assert n == 1488  # the article's analytic sample
    which = 0 if column == "therm" else 1
    for name, weights in CONTRASTS.items():
        c = np.zeros(len(names))
        for term, s in weights.items():
            c[names.index(term)] = s
        est, se = float(c @ beta), float(np.sqrt(c @ cov @ c))
        want = TABLE_2[name][which]
        assert (round(est, 3), round(se, 3)) == want, (column, name, round(est, 4), round(se, 4))


@needs_built
def test_left_and_right_wording_matches_who_answers_warmly(
    rows: pd.DataFrame, people: pd.DataFrame
) -> None:
    """The text says left or right; the BUILT answers agree: people on the left are warmer
    towards the side a 'left' question names, and cooler towards the 'right' one. Ties each
    question's words to its column, which nothing else here checks."""
    side = people["side"]
    checked = 0
    for task in rows["task_num"].unique():
        sub = rows[rows["task_num"].eq(task)]
        q = sub["outcome"].iloc[0]
        says_left = "left of politics" in q or "identify as left-wing?" in q
        says_right = "right of politics" in q or "identify as right-wing?" in q
        if says_left == says_right:
            continue
        mean = sub.groupby(sub["pid"].map(side))["response_num"].mean()
        assert (mean["left"] > mean["right"]) == says_left, task
        checked += 1
    assert checked == 8  # two thermometers, six social-distance questions
