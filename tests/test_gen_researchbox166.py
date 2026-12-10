"""The researchbox166 recipes (money from a refund) and their answer key.

The generator transcribes each arm's words from the Qualtrics printouts (the box has no
.qsf), asserts them against the PDF's text, reads each question from the .sav's own labels
and codes the deposit. These tests stop a hand edit drifting from it, and check the facts the
rows rest on:

- each recipe and coded file is what the generator writes;
- N, and N by arm, are the deposit's (the post-test loses the 4 pre-registered attention
  failures);
- the checks the generator relies on fail when they should: a transcription not in the
  printout, a scale whose labels differ, a per-arm column answered by someone in another arm,
  and a recap shown out of place;
- recomputed from the BUILT rows, the analyses the pre-registrations specify (Study 1c: the
  buy rate by arm and its three pairwise chi-squares; the post-test: the three-item
  composite by arm and its t-test), with the means of 1c's exploratory ratings. No published
  figure is reachable (the JCR article is paywalled; the box has no script), so the reference
  is computed here straight from the .sav files, without the generator, and also fixed as
  numbers;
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
import pyreadstat
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox166.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox166", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox166"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.BOX.exists(), reason="researchbox166 deposit not fetched")
NAMES = ["study1c", "study2_posttest"]


def experiment(name: str) -> Any:
    (e,) = [x for x in gen.experiments() if x.name == name]
    return e


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox166_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox166_{name} not built")
    return pd.read_parquet(path)


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert gen.recipe_path(e).read_text() == gen.render(e)
    load(gen.recipe_path(e))


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox166_*.yaml")) == sorted(
        f"researchbox166_{n}" for n in NAMES
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_coded_file_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert (gen.RAW / gen.data_file(name)).read_text() == gen.prep(e).to_csv(index=False)


@needs_raw
def test_n_and_arms_are_the_deposits() -> None:
    assert gen.prep(experiment("study1c"))["arm"].value_counts().to_dict() == {
        1: 193,
        2: 198,
        3: 211,
    }
    assert gen.prep(experiment("study2_posttest"))["arm"].value_counts().to_dict() == {
        1: 185,
        2: 211,
    }


@needs_raw
def test_each_arm_reads_its_own_money() -> None:
    refund, lottery, payment = experiment("study1c").arms
    assert "refund" in refund.text and "lottery" not in refund.text
    assert "lottery" in lottery.text and "refund" not in lottery.text
    assert "pet sitter" in payment.text and "refund" not in payment.text
    for a, words in ((refund, "phone case"), (lottery, "lottery"), (payment, "pet-sitting")):
        assert all(words in q for v, q in a.questions.items() if v != "buy"), a.level
    pay, ref = experiment("study2_posttest").arms
    assert pay.text.endswith("as a payment.") and "refund" not in pay.text
    assert ref.text.endswith("as a refund.") and "T-shirt" in ref.text
    for e in (experiment(n) for n in NAMES):
        for a in e.arms:
            assert "Making Decisions" not in a.text and "<" not in a.text


# --------------------------------------------------------------------------------------
# The checks the generator relies on, shown to fail
# --------------------------------------------------------------------------------------


@needs_raw
def test_the_transcription_check_catches_words_not_in_the_printout() -> None:
    pdf = gen.STUDY1C_PDF
    text = gen.STUDY1C_TEXT["refund"]
    assert gen.in_pdf(pdf, text) == text
    with pytest.raises(AssertionError):
        gen.in_pdf(pdf, text.replace("nearby store", "nearby shop"))
    with pytest.raises(AssertionError):  # each paragraph is checked, not only the first
        gen.in_pdf(pdf, text + "\n\nYou were pleased.")
    # typography is not words: a curly apostrophe in the printout matches a straight one
    assert gen.flat("don’t ﬀ") == "don't ff"


@needs_raw
def test_the_scale_checks_read_the_sav_labels() -> None:
    _, meta = gen.read_sav("Study 1c.sav")
    gen.seven_point(meta, "effort_refund")
    gen.gain_scale(meta, "gain_refund")
    with pytest.raises(AssertionError):
        gen.seven_point(meta, "gain_refund")  # a bipolar item is not "Not at all".."Extremely"
    with pytest.raises(AssertionError):
        gen.gain_scale(meta, "effort_refund")
    assert gen.GAIN_RECODE[1] == -3 and gen.GAIN_RECODE[4] == 0 and gen.GAIN_RECODE[7] == 3


@needs_raw
def test_answers_catch_a_column_answered_from_another_arm() -> None:
    e = experiment("study1c")
    df = gen.kept(e)
    gen.answers(e, df)  # passes as deposited
    i = df.index[df["experiment"] == "payment"][0]
    df.loc[i, "buy_refund"] = 1  # a payment person with a refund answer
    with pytest.raises(AssertionError):
        gen.answers(e, df)


@needs_raw
def test_kept_counts_and_the_attention_rule() -> None:
    e = experiment("study2_posttest")
    assert len(gen.kept(e)) == 396
    e.arms.reverse()  # the arms' levels are unchanged, so the rule still reads per person
    assert len(gen.kept(e)) == 396
    gen.ATTENTION["study2_posttest"][1]["refund"] = 0  # the wrong right answer
    try:
        with pytest.raises(AssertionError):
            gen.kept(experiment("study2_posttest"))
    finally:
        gen.ATTENTION["study2_posttest"][1]["refund"] = 1


@needs_raw
def test_the_intro_pages_build_up_in_the_printout() -> None:
    assert len(gen.post_intro_pages("refund")) == 3
    gen.POST_PAGE_BREAKS["refund"] = [2, 4]  # a page that was not printed
    try:
        with pytest.raises(AssertionError):
            gen.post_intro_pages("refund")
    finally:
        gen.POST_PAGE_BREAKS["refund"] = [1, 2, 4]


# --------------------------------------------------------------------------------------
# The pre-registered analyses, from the built rows
# --------------------------------------------------------------------------------------

# Computed below from the .sav files directly; fixed here so a change to either side shows.
STUDY1C = {
    "buy": {"refund": (97, 193), "lottery": (98, 198), "payment": (67, 211)},
    "chi2": {"refund-payment": 14.31, "refund-lottery": 0.02, "lottery-payment": 13.36},
    "means": {
        "effort": {"refund": 2.87, "lottery": 2.03, "payment": 5.53},
        "expect": {"refund": 5.96, "lottery": 1.89, "payment": 5.23},
        "surprise": {"refund": 2.08, "lottery": 6.02, "payment": 2.72},
        "gain": {"refund": 0.58, "lottery": 2.08, "payment": 1.7},
    },
}
POSTTEST = {"refund": (211, 5.88, 1.27), "payment": (185, 4.68, 1.78), "t": 7.76}
LEVELS_1C = ["refund", "lottery", "payment"]
LEVELS_POST = ["payment", "refund"]
TASKS_1C = ["buy", "effort", "expect", "surprise", "gain"]


def chi2(a: tuple[int, int], b: tuple[int, int]) -> float:
    """Pearson's chi-square (no continuity correction) for two yes counts out of n."""
    (y1, n1), (y2, n2) = a, b
    n, yes = n1 + n2, y1 + y2
    obs = [[y1, n1 - y1], [y2, n2 - y2]]
    total = 0.0
    for i, ni in enumerate((n1, n2)):
        for j, cj in enumerate((yes, n - yes)):
            exp = ni * cj / n
            total += (obs[i][j] - exp) ** 2 / exp
    return round(total, 2)


def pooled_t(a: pd.Series, b: pd.Series) -> float:
    n1, n2 = len(a), len(b)
    sp = math.sqrt(((n1 - 1) * a.var() + (n2 - 1) * b.var()) / (n1 + n2 - 2))
    return round((a.mean() - b.mean()) / (sp * math.sqrt(1 / n1 + 1 / n2)), 2)


def summary_1c(
    buy: dict[str, tuple[int, int]], means: dict[str, dict[str, float]]
) -> dict[str, Any]:
    return {
        "buy": buy,
        "chi2": {
            "refund-payment": chi2(buy["refund"], buy["payment"]),
            "refund-lottery": chi2(buy["refund"], buy["lottery"]),
            "lottery-payment": chi2(buy["lottery"], buy["payment"]),
        },
        "means": means,
    }


def from_built_1c(swap: bool = False) -> dict[str, Any]:
    df = built("study1c")
    levels = LEVELS_1C[::-1] if swap else LEVELS_1C
    df["level"] = df["condition_num"].map(dict(enumerate(levels)))
    df["task"] = df["task_num"].map(dict(enumerate(TASKS_1C)))
    b = df[df["task"] == "buy"]
    buy = {lv: (int((g["response_num"] == 1).sum()), len(g)) for lv, g in b.groupby("level")}
    means: dict[str, dict[str, float]] = {}
    for t in TASKS_1C[1:]:
        g = df[df["task"] == t].groupby("level")["response_num"].mean()
        means[t] = {lv: round(float(g[lv]), 2) for lv in LEVELS_1C}
    return summary_1c({lv: buy[lv] for lv in LEVELS_1C}, means)


def from_sav_1c() -> dict[str, Any]:
    df, _ = pyreadstat.read_sav(str(gen.DATA / "Study 1c.sav"))
    buy = {
        lv: (int((df[f"buy_{lv}"] == 1).sum()), int(df[f"buy_{lv}"].notna().sum()))
        for lv in LEVELS_1C
    }
    shift = {"gain": 4}  # printed -3..3, stored 1..7
    means = {
        t: {lv: round(df[f"{t}_{lv}"].mean() - shift.get(t, 0), 2) for lv in LEVELS_1C}
        for t in TASKS_1C[1:]
    }
    return summary_1c(buy, means)


def post_summary(levels: pd.Series, composite: pd.Series) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for lv in ("refund", "payment"):
        c = composite[levels == lv]
        out[lv] = (len(c), round(c.mean(), 2), round(c.std(), 2))
    out["t"] = pooled_t(composite[levels == "refund"], composite[levels == "payment"])
    return out


def from_built_post(swap: bool = False) -> dict[str, Any]:
    df = built("study2_posttest")
    levels = LEVELS_POST[::-1] if swap else LEVELS_POST
    per = df.pivot(index="participant_id", columns="task_num", values="response_num")
    arm = df.groupby("participant_id")["condition_num"].first().map(dict(enumerate(levels)))
    return post_summary(arm, per.mean(axis=1))


def from_sav_post() -> dict[str, Any]:
    df, _ = pyreadstat.read_sav(str(gen.DATA / "Study 2 post-test.sav"))
    right = df["experiment"].map({"refund": 1.0, "payment": 0.0})
    df = df[df["QID47"] == right]
    c = df[["available_for_spend", "free_to_spend", "obligation"]].mean(axis=1)
    return post_summary(df["experiment"], c)


@needs_raw
def test_the_reference_is_the_sav_files() -> None:
    assert from_sav_1c() == STUDY1C
    assert from_sav_post() == POSTTEST


def test_built_rows_reproduce_study1c() -> None:
    assert from_built_1c() == STUDY1C


def test_built_rows_reproduce_the_posttest() -> None:
    assert from_built_post() == POSTTEST


def test_swapping_the_arms_breaks_the_reproduction() -> None:
    assert from_built_1c(swap=True) != STUDY1C
    assert from_built_post(swap=True) != POSTTEST


def test_gain_rows_carry_the_printed_numbers() -> None:
    df = built("study1c")
    gain = df[df["task_num"] == 4]
    assert gain["response_num"].between(-3, 3).all() and (gain["response_num"] < 0).any()
    assert set(gain["scale_min"]) == {-3} and set(gain["scale_max"]) == {3}


def test_persona_is_age_and_gender_only() -> None:
    for name in NAMES:
        persona = built(name)["persona"].map(json.loads)
        keys = {k for p in persona for k, v in p.items() if v not in (None, {})}
        assert keys == {"age", "gender"}, name
        assert {p["gender"] for p in persona} <= {"Male", "Female", "Other", None}
