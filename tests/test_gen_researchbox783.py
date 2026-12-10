"""The researchbox783 recipes (rank position and list length) and their answer key.

The generator transcribes each study's screens from its printout (asserting every passage
occurs in it), codes the deposit and drops, with exact counts, the halves whose words or
answer codes the deposit cannot settle. These tests stop a hand edit drifting from it, and
check the facts the rows rest on:

- each recipe and coded file is what the generator writes;
- N, and N by arm, are the deposit's, less exactly the declared drops;
- the checks the generator relies on fail when they should: a transcription the printout
  does not contain, a "[a / b]" template resolved to the wrong side, a Study 6 salience word
  that disagrees with its cell, and a Study 7 rank that disagrees with its team size;
- recomputed from the BUILT rows, the paper's printed results (Barnea, Moon and Silverman
  2026, OBHDP 194, 104492): every Study 1 figure, and Study 6's five built cells. Where a
  half is not built (Studies 3, 7, Supp. 2, and Study 6's sixth cell), the built rows plus
  the deposit's undropped-but-unbuilt rows, coded as the authors' R script codes them,
  reproduce the printed figure, which shows the built half is the deposit's half unchanged;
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

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox783.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox783", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox783"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW.exists(), reason="researchbox783 deposit not fetched")
NAMES = ["study1", "study3", "study6", "study7", "supp2"]


def experiment(name: str) -> Any:
    (e,) = [x for x in gen.experiments() if x.name == name]
    return e


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox783_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox783_{name} not built")
    return pd.read_parquet(path)


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert gen.recipe_path(e).read_text() == gen.render(e)
    load(gen.recipe_path(e))


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox783_*.yaml")) == sorted(
        f"researchbox783_{n}" for n in NAMES
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_coded_file_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert (gen.RAW / gen.data_file(name)).read_text() == gen.prep(e).to_csv(index=False)


@needs_raw
def test_n_and_arms_are_the_deposits() -> None:
    counts = {n: gen.prep(experiment(n))["arm"].value_counts().to_dict() for n in NAMES}
    assert counts == {
        "study1": {1: 151, 2: 150},
        "study3": {1: 231},
        "study6": {1: 151, 2: 147, 3: 150, 4: 147, 5: 151},
        "study7": {1: 100, 2: 95},
        "supp2": {1: 325, 2: 324},
    }


@needs_raw
def test_the_studies_not_built_show_pictures_and_the_built_ones_none() -> None:
    pictures = {
        lab: gen.picture_count(lab)
        for lab in ("Study 2a", "Study 2b", "Study 5", "Supplemental Study 1")
    }
    assert all(n > 0 for n in pictures.values()), pictures
    for name in NAMES:
        assert gen.picture_count(experiment(name).label) == 0


@needs_raw
def test_each_arm_reads_its_own_rank() -> None:
    a, b = experiment("study1").arms
    assert "rank Monica #3 out of the 12 employees" in a.text and "#6" not in a.text
    assert "rank Monica #6 out of the 24 employees" in b.text and "#3" not in b.text
    assert "rank Jessica #6 out of the 24" in a.items[3]["condition_text"]
    assert (
        "Rank: #3 out of the 12 employees in her department | "
        "Rank: #6 out of the 24 employees in her department"
    ) in a.items[6]["condition_text"]
    assert '1 means "Monica, who is ranked #6 out of the 24' in b.items[6]["outcome_question"]
    texts = [x.text for x in experiment("study6").arms]
    assert ["2nd best out of 8" in t for t in texts] == [True, True, True, False, False]
    assert ["above six" in t for t in texts] == [False, True, False, False, False]
    assert ["behind one other restaurant" in t for t in texts] == [False, False, True, False, False]
    assert ["above twelve" in t for t in texts] == [False, False, False, False, True]
    for t in experiment("study7").arms:
        assert "/" not in t.text and "[" not in t.text


# --------------------------------------------------------------------------------------
# The checks the generator relies on, shown to fail
# --------------------------------------------------------------------------------------


@needs_raw
def test_the_printout_check_catches_a_changed_word() -> None:
    gen.check_in_printout("Study 6", gen.S6_LIST[0])
    with pytest.raises(AssertionError):
        gen.check_in_printout("Study 6", gen.S6_LIST[0].replace("positively", "favourably"))
    with pytest.raises(AssertionError):  # the plural the printout does not give
        gen.check_in_printout("Study 6", "ranked behind three other restaurants on Yelp's list")


def test_pick_resolves_each_side_and_refuses_leftovers() -> None:
    t = "rank Monica [#3 out of the 12 / #6 out of the 24] employees"
    assert gen.pick(t, 0) == "rank Monica #3 out of the 12 employees"
    assert gen.pick(t, 1) == "rank Monica #6 out of the 24 employees"
    with pytest.raises(AssertionError):
        gen.pick("an unclosed [bracket", 0)


@needs_raw
def test_prep_catches_a_salience_word_in_the_wrong_cell(monkeypatch: pytest.MonkeyPatch) -> None:
    e = experiment("study6")
    gen.prep(e)
    swapped = {**gen.S6_SALIENCE, ("2of8", "ahead"): "twelve"}
    monkeypatch.setattr(gen, "S6_SALIENCE", swapped)
    with pytest.raises(AssertionError):
        gen.prep(e)


@needs_raw
def test_prep_catches_a_rank_that_disagrees_with_its_team(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    e = experiment("study7")
    gen.prep(e)
    monkeypatch.setattr(gen, "S7_RANK", {8: 4, 16: 2})
    with pytest.raises(AssertionError):
        gen.prep(e)


# --------------------------------------------------------------------------------------
# The paper's printed results
# --------------------------------------------------------------------------------------


def chi2_half(k: int, n: int) -> float:
    """Pearson chi-square of k successes in n against 50-50 (R's chisq.test, 1 df: no
    continuity correction is applied to a goodness-of-fit test)."""
    e = n / 2
    return (k - e) ** 2 / e + (n - k - e) ** 2 / e


def pooled_t(a: pd.Series, b: pd.Series) -> float:
    n1, n2 = len(a), len(b)
    sp = math.sqrt(((n1 - 1) * a.var(ddof=1) + (n2 - 1) * b.var(ddof=1)) / (n1 + n2 - 2))
    return float((a.mean() - b.mean()) / (sp * math.sqrt(1 / n1 + 1 / n2)))


def one_t(x: pd.Series, mu: float) -> float:
    return float((x.mean() - mu) / (x.std(ddof=1) / math.sqrt(len(x))))


def ms(x: pd.Series) -> tuple[float, float]:
    return round(float(x.mean()), 2), round(float(x.std(ddof=1)), 2)


def wide(name: str, swap: bool = False) -> pd.DataFrame:
    """One row per person: arm (condition_num), each task's response, persona."""
    df = built(name)
    w = df.pivot(index="participant_id", columns="task_num", values="response_num")
    first = df[df["task_num"] == 0].set_index("participant_id")
    w["cond"] = first["condition_num"]
    if swap:
        w["cond"] = w["cond"].max() - w["cond"]
    persona = first["persona"].map(json.loads)
    w["age"] = [p["age"] for p in persona]
    w["gender"] = [p["gender"] for p in persona]
    return w


def study1_summary(w: pd.DataFrame) -> dict[str, Any]:
    c1 = w[[0, 1, 2]].mean(axis=1)
    c2 = w[[3, 4, 5]].mean(axis=1)
    short1 = w["cond"] == 0  # Monica #3 of 12
    shorter_chosen = ((w[6] == 1) & short1) | ((w[6] == 2) & ~short1)
    k = int(shorter_chosen.sum())
    age = w["age"].astype(float)
    return {
        "n": len(w),
        "age": ms(age),
        "female": round(float((w["gender"] == "Female").mean() * 100), 1),
        "first": (ms(c1[short1]), ms(c1[~short1]), round(pooled_t(c1[short1], c1[~short1]), 2)),
        # Jessica is on the shorter list when Monica is on the longer
        "second": (ms(c2[~short1]), ms(c2[short1]), round(pooled_t(c2[~short1], c2[short1]), 2)),
        "choice": (round(k / len(w) * 100, 2), round(chi2_half(k, len(w)), 2)),
    }


# Section 4.2 and 4.1.
PRINTED_S1 = {
    "n": 301,
    "age": (41.67, 11.89),
    "female": 46.8,
    "first": ((5.71, 0.73), (5.43, 0.72), 3.29),
    "second": ((5.46, 0.92), (4.71, 0.85), 7.34),
    "choice": (61.13, 14.91),
}


def test_study1_reproduces_the_paper() -> None:
    assert study1_summary(wide("study1")) == PRINTED_S1


def test_study1_swapped_arms_do_not() -> None:
    assert study1_summary(wide("study1", swap=True))["first"] != PRINTED_S1["first"]


@needs_raw
def test_study3_built_half_plus_the_other_order_reproduces_the_paper() -> None:
    w = wide("study3")
    built_short = int((w[0] == 1).sum())  # 1 = the 2nd of 8
    assert (len(w), built_short) == (231, 144)
    dep = gen.read_deposit("Study 3")
    other = dep["choice4of20"].dropna()  # the R script's coding: 1 = shorter list
    k, n = built_short + int((other == 1).sum()), len(w) + len(other)
    assert (n, round(k / n * 100, 2), round(chi2_half(k, n), 2)) == (439, 57.18, 9.04)  # 6.2


def s6_cells(name: str = "study6", swap: bool = False) -> pd.DataFrame:
    w = wide(name, swap)
    w["eval"] = w[[0, 1, 2]].mean(axis=1)
    arms = {a.code - 1: a.factors for a in experiment("study6").arms}
    w["list"] = w["cond"].map(lambda c: arms[c]["list_length"])
    w["framing"] = w["cond"].map(lambda c: arms[c]["framing"])
    return w.rename(columns={3: "listquality"})[["list", "framing", "eval", "listquality"]]


# Section 9.2: (shorter, longer) evaluation by framing.
PRINTED_S6 = {
    ("2of8", "control"): (5.89, 0.80),
    ("4of16", "control"): (5.57, 0.95),
    ("2of8", "ahead"): (5.75, 0.78),
    ("4of16", "ahead"): (5.69, 0.86),
    ("2of8", "behind"): (5.92, 0.83),
}


def test_study6_built_cells_reproduce_the_paper() -> None:
    w = s6_cells()
    got = {k: ms(g["eval"]) for k, g in w.groupby(["list", "framing"])}
    assert got == PRINTED_S6


def test_study6_swapped_arms_do_not() -> None:
    w = s6_cells(swap=True)
    got = {k: ms(g["eval"]) for k, g in w.groupby(["list", "framing"])}
    assert got != PRINTED_S6


@needs_raw
def test_study6_with_the_unbuilt_cell_reproduces_the_paper() -> None:
    dep = gen.read_deposit("Study 6")
    cell = dep[(dep["listcond"] == "4of16") & (dep["framingcond"] == "behind")]
    rest = pd.DataFrame(
        {
            "list": "4of16",
            "framing": "behind",
            "eval": cell[["quality", "enjoy", "likelyvisit"]].mean(axis=1),
            "listquality": cell["listquality"],
        }
    )
    assert ms(rest["eval"]) == (5.36, 1.01)
    w = pd.concat([s6_cells(), rest])
    by_list = {k: ms(g["eval"]) for k, g in w.groupby("list")}
    assert by_list == {"2of8": (5.85, 0.80), "4of16": (5.54, 0.95)}
    quality = {k: ms(g["listquality"]) for k, g in w.groupby("list")}
    assert quality == {"2of8": (5.15, 0.97), "4of16": (5.09, 0.98)}


@needs_raw
def test_study7_built_layout_plus_the_unbuilt_layouts_reproduces_the_paper() -> None:
    w = wide("study7")
    arms = {a.code - 1: a.factors for a in experiment("study7").arms}
    # Every built row is Dave first, in the team of 8 (emp1 = Dave, set1 = 8). The authors'
    # coding, in the R script's terms: shorter chosen when (1 and set1 8) or (2 and set1
    # 16); the employee scale reversed when set1 is 8 and the team scale always, so 6 =
    # smaller.
    ours = pd.DataFrame(
        {
            "fmt": w["cond"].map(lambda c: arms[c]["rank_format"]),
            "shorter": w[0] == 1,
            "employee": 7 - w[1],
            "team": 7 - w[2],
        }
    )
    dep = gen.read_deposit("Study 7")
    dep = dep[~((dep["emp1"] == "Dave") & (dep["set1"] == 8))]
    assert len(dep) == 605
    choice = dep["rank"].fillna(dep["percentile"])
    set8 = dep["set1"] == 8
    theirs = pd.DataFrame(
        {
            "fmt": dep["rank"].notna().map({True: "absolute", False: "percentile"}),
            "shorter": ((choice == 1) & set8) | ((choice == 2) & ~set8),
            "employee": dep["eval_employee"].where(~set8, 7 - dep["eval_employee"]),
            "team": 7 - dep["eval_department"],
        }
    )
    both = pd.concat([ours, theirs])
    a, p = both[both["fmt"] == "absolute"], both[both["fmt"] == "percentile"]
    assert (len(a), round(a["shorter"].mean() * 100, 2)) == (402, 54.73)
    assert (len(p), round((1 - p["shorter"].mean()) * 100, 2)) == (398, 66.58)
    assert (ms(a["employee"]), ms(p["employee"])) == ((3.75, 1.38), (3.26, 1.38))
    assert (ms(a["team"]), ms(p["team"])) == ((3.62, 1.47), (3.22, 1.42))
    assert round(one_t(a["employee"], 3.5), 2) == 3.58  # t(401)


@needs_raw
def test_supp2_built_half_plus_the_other_half_reproduces_the_paper() -> None:
    w = wide("supp2")
    # A is the 2nd of 8 in every built row: the R script's A2_B4 recode, 8 - answer.
    ours = pd.DataFrame({"cond": w["cond"], "pref": 8 - w[0]})
    dep = gen.read_deposit("Supplemental Study 2")
    dep = dep[dep["restA"] == "4of16"]
    theirs = pd.DataFrame(
        {
            "cond": dep["rankingcond"].map({"control": 0, "percent": 1}),
            "pref": dep["A4_B2_control"].fillna(dep["A4_B2_percent"]),  # as the R script
        }
    )
    both = pd.concat([ours, theirs])
    control, percent = both[both["cond"] == 0]["pref"], both[both["cond"] == 1]["pref"]
    # Section 10.2: t(650) = 10.97 and t(648) = 2.28 against the midpoint, 4.
    assert (len(control), round(one_t(control, 4), 2)) == (651, 10.97)
    assert (len(percent), round(one_t(percent, 4), 2)) == (649, 2.28)
