"""The osf_euw9d recipes (Isler, Gächter, Maule & Starmer 2021: give or take public goods game
under time limits, UK Prolific, two studies).

The generator transcribes the printouts' screens and codes the deposit's xlsx. These tests stop a
hand edit drifting from it, and check the facts the rows rest on without going through the
generator's own coding:

- the recipes and coded files are what the generator writes;
- every built row's dilemma, time limit and answer equal the deposit's, re-derived here from the
  xlsx with the Readme's rules (Maintenance answers stored as tokens left in the project, so the
  withdrawal is 10 minus it; the table and appropriateness columns indexed by contribution);
- every screen constant sits in its own named block of the printout (the generator asserts it;
  here a changed word is shown to stop it);
- the article's and supplement's numbers come out of the BUILT rows: per-condition mean
  contributions and expectations, appropriateness means, manipulation-check means, the shares of
  free riders and conditional cooperators (the authors' do-file definition), N, female share,
  mean age, and the share with no prior public goods experience;
- each check is shown to fail on a broken input (a swapped arm, a changed answer, Maintenance
  answers left in the deposit's terms, the strategy table read without its index flip).

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_euw9d.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_euw9d", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_euw9d"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.XLSX.exists(), reason="osf_euw9d not fetched")
DILEMMA = {"P": "provision", "M": "maintenance"}
LIMIT = {
    (1, "N"): "none",
    (1, "P"): "pressure_10s",
    (1, "D"): "delay_10s",
    (2, "P"): "pressure_5s",
    (2, "D"): "delay_10s",
}
# task_num of the first strategy-table line, per study.
TABLE_FIRST = {1: 2, 2: 4}
SCORE = {1: -1, 2: -2 / 3, 3: -1 / 3, 4: 1 / 3, 5: 2 / 3, 6: 1}


def half_up(x: float, places: int) -> float:
    """Round as the article prints (half up), not as Python's round does (6.135 -> 6.13)."""
    q = Decimal(1).scaleb(-places)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def _obj(v: Any) -> dict[str, Any]:
    return json.loads(v) if isinstance(v, str) else dict(v)


def built(study: int) -> pd.DataFrame:
    path = PROCESSED / f"osf_euw9d_study{study}.parquet"
    if not path.exists():
        pytest.skip("osf_euw9d not built")
    rows = pd.read_parquet(path)
    f = pd.DataFrame([_obj(v) for v in rows["factors"]])
    return rows.assign(
        pid=rows["participant_id"].str.split(":").str[-1],
        dilemma=f["dilemma"].values,
        time_limit=f["time_limit"].values,
    )


def raw(study: int) -> pd.DataFrame:
    df = pd.read_excel(gen.XLSX, sheet_name="Data")
    return df[df["Study"] == study].reset_index(drop=True)


def expected(study: int) -> pd.DataFrame:
    """(pid, task_num) -> dilemma, time limit and answer, from the xlsx and the Readme alone."""
    df = raw(study)
    out = []
    for _, r in df.iterrows():
        m = r["Dilemma"] == "M"
        pid = f"s{study}_{r['ID']}"

        def own(v: float, m: bool = m) -> int:
            return int(10 - v) if m else int(v)

        answers = [own(r["Cooperation"]), own(r["Expectation"])]
        table = [own(r[f"Attitude_{10 - j if m else j}"]) for j in range(11)]
        if study == 1:
            appr = [
                {-3: 1, -2: 2, -1: 3, 1: 4, 2: 5, 3: 6}[
                    round(3 * r[f"appropriateness_{10 - j if m else j}N"])
                ]
                for j in (0, 5, 10)
            ]
            answers += table + appr + [int(r["Study1_ManCheck"])]
        else:
            answers += [int(r["Study2_ManCheck_Q2_Gut"]), int(r["Study2_ManCheck_Q1_Time"])]
            answers += table
        for t, a in enumerate(answers):
            out.append(
                {
                    "pid": pid,
                    "task_num": t,
                    "dilemma": DILEMMA[r["Dilemma"]],
                    "time_limit": LIMIT[(study, r["Tlimit"])],
                    "ans": a,
                }
            )
    return pd.DataFrame(out)


def compare(rows: pd.DataFrame, exp: pd.DataFrame) -> None:
    m = rows.merge(exp, on=["pid", "task_num"], how="outer", indicator=True)
    assert (m["_merge"] == "both").all(), m["_merge"].value_counts()
    same_arm = (m["dilemma_x"] == m["dilemma_y"]) & (m["time_limit_x"] == m["time_limit_y"])
    assert same_arm.all(), "arm differs"
    assert (m["response_num"] == m["ans"]).all(), "answer differs"


def test_two_recipes() -> None:
    names = sorted(p.stem for p in (REPO / "recipes").glob("osf_euw9d*.yaml"))
    assert names == ["osf_euw9d_study1", "osf_euw9d_study2"]


@needs_raw
@pytest.mark.parametrize("name", ["study1", "study2"])
def test_recipe_and_coded_file_are_what_the_generator_writes(name: str) -> None:
    study = gen.STUDIES[name]
    assert gen.recipe_path(study).read_text() == gen.render(study)
    load(gen.recipe_path(study))
    assert (gen.RAW / study.data_file).read_text() == gen.prep(study).to_csv(index=False)


@needs_raw
@pytest.mark.parametrize("study", [1, 2])
def test_built_rows_equal_the_deposit(study: int) -> None:
    rows, exp = built(study), expected(study)
    assert len(rows) == len(exp) == {1: 2056 * 17, 2: 1597 * 15}[study]
    compare(rows, exp)


@needs_raw
def test_the_answer_check_catches_a_swapped_arm_and_a_changed_answer() -> None:
    rows, exp = built(2), expected(2)
    swapped = rows.copy()
    first = swapped["pid"] == swapped["pid"].iloc[0]
    swapped.loc[first, "time_limit"] = swapped.loc[first, "time_limit"].map(
        {"pressure_5s": "delay_10s", "delay_10s": "pressure_5s"}
    )
    with pytest.raises(AssertionError, match="arm differs"):
        compare(swapped, exp)
    changed = rows.copy()
    changed.loc[changed.index[5], "response_num"] = (changed["response_num"].iloc[5] + 1) % 11
    with pytest.raises(AssertionError, match="answer differs"):
        compare(changed, exp)


@needs_raw
def test_the_instrument_check_catches_a_changed_word(monkeypatch: pytest.MonkeyPatch) -> None:
    gen.check_instrument(gen.S1)
    gen.check_instrument(gen.S2)
    edited = dict(gen.INST_REST)
    edited["M"] = [p.replace("withdraw for yourself", "take for yourself") for p in edited["M"]]
    monkeypatch.setattr(gen, "INST_REST", edited)
    with pytest.raises(AssertionError):
        gen.check_instrument(gen.S1)
    monkeypatch.undo()
    monkeypatch.setattr(gen, "LINES", [*gen.LINES[:3], gen.LINES[4], gen.LINES[3], *gen.LINES[5:]])
    with pytest.raises(AssertionError):
        gen.check_instrument(gen.S2)


# ---------------------------------------------------------------------------
# The published numbers, from the built rows
# ---------------------------------------------------------------------------


def coop(rows: pd.DataFrame) -> pd.Series:
    """The authors' contribution terms: a Maintenance answer is 10 minus the tokens withdrawn."""
    return rows["response_num"].where(rows["dilemma"] == "provision", 10 - rows["response_num"])


def mean2(s: pd.Series) -> float:
    return half_up(float(s.mean()), 2)


def contribution_reference(rows: pd.DataFrame, study: int) -> dict[str, float]:
    dec = rows[rows["task_num"] == 0].assign(c=lambda d: coop(d))
    bel = rows[rows["task_num"] == 1].assign(c=lambda d: coop(d))
    out: dict[str, float] = {}
    if study == 1:
        for name, frame in (("NTL", dec), ("NTL_belief", bel)):
            nt = frame[frame["time_limit"] == "none"]
            out[f"{name} P"] = mean2(nt[nt["dilemma"] == "provision"]["c"])
            out[f"{name} M"] = mean2(nt[nt["dilemma"] == "maintenance"]["c"])
        dec, bel = dec[dec["time_limit"] != "none"], bel[bel["time_limit"] != "none"]
    for name, frame in (("TL", dec), ("TL_belief", bel)):
        for level, part in frame.groupby("dilemma"):
            out[f"{name} {level}"] = mean2(part["c"])
        for level, part in frame.groupby("time_limit"):
            out[f"{name} {level}"] = mean2(part["c"])
    if study == 2:
        for (d, t), part in dec.groupby(["dilemma", "time_limit"]):
            out[f"{d} {t}"] = mean2(part["c"])
    return out


# Supplementary Information, "Contributions" and "Expectations" (Study 1 and Study 2).
CONTRIBUTIONS = {
    1: {
        "NTL P": 6.58,
        "NTL M": 6.12,
        "NTL_belief P": 5.78,
        "NTL_belief M": 4.93,
        "TL provision": 6.73,
        "TL maintenance": 6.01,
        "TL pressure_10s": 6.31,
        "TL delay_10s": 6.43,
        "TL_belief provision": 6.01,
        "TL_belief maintenance": 5.08,
        "TL_belief pressure_10s": 5.61,
        "TL_belief delay_10s": 5.49,
    },
    2: {
        "TL provision": 6.56,
        "TL maintenance": 6.14,
        "TL pressure_5s": 6.20,
        "TL delay_10s": 6.50,
        "TL_belief provision": 6.00,
        "TL_belief maintenance": 5.08,
        "TL_belief pressure_5s": 5.50,
        "TL_belief delay_10s": 5.58,
        "provision pressure_5s": 6.56,
        "provision delay_10s": 6.56,
        "maintenance pressure_5s": 5.84,
        "maintenance delay_10s": 6.43,
    },
}


@needs_raw
@pytest.mark.parametrize("study", [1, 2])
def test_contributions_and_expectations_match_the_supplement(study: int) -> None:
    assert contribution_reference(built(study), study) == CONTRIBUTIONS[study]


@needs_raw
def test_the_reference_catches_maintenance_left_in_the_deposits_terms() -> None:
    rows = built(2)
    wrong = rows.assign(
        response_num=rows["response_num"].where(
            (rows["dilemma"] == "provision") | (rows["task_num"] != 0),
            10 - rows["response_num"],
        )
    )
    assert contribution_reference(wrong, 2) != CONTRIBUTIONS[2]


def schedules(rows: pd.DataFrame, study: int, flip: bool = True) -> tuple[np.ndarray, pd.Series]:
    """Each person's conditional contributions indexed by others' contribution 0-10."""
    first = TABLE_FIRST[study]
    tab = rows[rows["task_num"].between(first, first + 10)].copy()
    m = tab["dilemma"] == "maintenance"
    line = tab["task_num"] - first
    tab["k"] = line.where(~m, 10 - line) if flip else line
    tab["c"] = coop(tab)
    wide = tab.pivot(index="pid", columns="k", values="c").sort_index(axis=1)
    dilemma = tab.groupby("pid")["dilemma"].first().reindex(wide.index)
    return wide.to_numpy(), dilemma


def type_shares(rows: pd.DataFrame, study: int, flip: bool = True) -> dict[str, float]:
    """The do-file's types: free riders (all 0) and conditional cooperators (weakly rising and
    not constant, or else a Spearman rho > 0 with p < 0.01)."""
    from scipy.stats import spearmanr

    v, dilemma = schedules(rows, study, flip)
    const = (v == v[:, :1]).all(axis=1)
    mono = (np.diff(v, axis=1) >= 0).all(axis=1) & ~const
    sig = np.zeros(len(v), dtype=bool)
    for i in np.flatnonzero(~const & ~mono):
        rho, p = spearmanr(np.arange(11), v[i])
        sig[i] = rho > 0 and p < 0.01
    cc = pd.Series(mono | sig, index=dilemma.index)
    return {
        "free riders": half_up(float((v == 0).all(axis=1).mean()) * 100, 1),
        "cc": half_up(float(cc.mean()) * 100, 1),
        "cc provision": half_up(float(cc[dilemma == "provision"].mean()) * 100, 1),
        "cc maintenance": half_up(float(cc[dilemma == "maintenance"].mean()) * 100, 1),
    }


# The article's Methods (free riders, conditional cooperators) and the supplement (by dilemma).
TYPES = {
    1: {"free riders": 3.1, "cc": 54.1},
    2: {"free riders": 3.0, "cc": 61.7, "cc provision": 66.2, "cc maintenance": 57.3},
}
# Supplement, Study 1 "Conditional Cooperation": no time limit P 57.4%, M 46.9%; time limits
# P 60.7%, M 49.5%.
TYPES_1 = {"none": (57.4, 46.9), "limit": (60.7, 49.5)}


@needs_raw
@pytest.mark.parametrize("study", [1, 2])
def test_preference_types_match_the_article(study: int) -> None:
    rows = built(study)
    got = type_shares(rows, study)
    want = TYPES[study]
    assert {k: got[k] for k in want} == want
    if study == 1:
        for part, (p, m) in TYPES_1.items():
            sub = rows[(rows["time_limit"] == "none") == (part == "none")]
            shares = type_shares(sub, 1)
            assert (shares["cc provision"], shares["cc maintenance"]) == (p, m), part


@needs_raw
def test_the_types_catch_a_table_read_without_its_index_flip() -> None:
    assert type_shares(built(2), 2, flip=False) != TYPES[2]


@needs_raw
def test_study1_appropriateness_and_intuition_match() -> None:
    rows = built(1)
    got = {}
    for task, j in ((13, 0), (14, 5), (15, 10)):
        part = rows[rows["task_num"] == task]
        for d, g in part.groupby("dilemma"):
            got[(d, j)] = half_up(float(g["response_num"].map(SCORE).mean()), 3)
    # Supplement, "Social Appropriateness": P contributing 0 / 5 / 10; M withdrawing 10 / 5 / 0.
    assert got == {
        ("provision", 0): -0.733,
        ("maintenance", 10): -0.496,
        ("provision", 5): 0.386,
        ("maintenance", 5): 0.318,
        ("provision", 10): 0.724,
        ("maintenance", 0): 0.622,
    }
    intuitive = rows[rows["task_num"] == 16].groupby("time_limit")["response_num"].mean()
    # Article, Methods: TP 2.23, TD 2.32, NTL 2.29.
    got_i = {k: half_up(v, 2) for k, v in intuitive.items()}
    assert got_i == {"pressure_10s": 2.23, "delay_10s": 2.32, "none": 2.29}


@needs_raw
def test_study2_manipulation_check_matches() -> None:
    rows = built(2)
    got = {
        (t, lim): half_up(float(g["response_num"].mean()), 2)
        for (t, lim), g in rows[rows["task_num"].isin([2, 3])].groupby(["task_num", "time_limit"])
    }
    # Article, Methods: "did not have time" TP 3.37, TD 1.55; "gut reaction" TP 4.06, TD 3.76.
    assert got == {
        (2, "pressure_5s"): 4.06,
        (2, "delay_10s"): 3.76,
        (3, "pressure_5s"): 3.37,
        (3, "delay_10s"): 1.55,
    }


@needs_raw
@pytest.mark.parametrize(
    ("study", "n", "female", "age", "no_experience"),
    [(1, 2056, 75.2, 36.6, 89.9), (2, 1597, 65.0, 34.2, 89.2)],
)
def test_sample_matches_the_article(
    study: int, n: int, female: float, age: float, no_experience: float
) -> None:
    rows = built(study)
    people = rows[rows["task_num"] == 0]
    persona = pd.DataFrame([_obj(p) for p in people["persona"]])
    extra = pd.DataFrame(list(persona["extra"]))
    assert len(people) == people["pid"].nunique() == n
    # Study 1 is 1,545 of 2,056 = 75.146%, which the article prints as 75.2 (rounded twice, by
    # way of 75.15); the authors' own analysis file (.dta) has the same 1,545. Hence 0.06.
    assert abs(float((persona["gender"] == "Female").mean()) * 100 - female) < 0.06
    assert half_up(float(persona["age"].mean()), 1) == age
    none = (extra[gen.PRIOR_LAB] == "No") & (extra[gen.PRIOR_COURSE] == "No")
    assert half_up(float(none.mean()) * 100, 1) == no_experience
