"""The researchbox1265 recipes (spend time to save money, or money to save time) and their key.

The generator reads each study's screens from its survey PDF, codes the deposit and writes one
recipe per study. These tests stop a hand edit drifting from it, and check the facts the rows
rest on:

- each recipe and coded file is what the generator writes;
- N is the paper's for Studies 1-6, and every kept person answered only their own arm's
  columns (the generator's check, shown here to fail when a column is moved to another arm);
- the PDF option parser does not read "o" inside a word as an option bullet;
- recomputed from the BUILT rows, the paper's printed numbers (Trupia & Shaddy 2024, J Consum
  Psychol, doi:10.1002/jcpy.1444): N, % female, age mean and SD, and the condition means and
  SDs (Table 1 and the text) for Studies 1-6, Study 2's gift-card choice shares, Study 5's
  profit-seeking means and its control-over-time difference, and WA7's choice shares and
  revenue per customer (General Discussion). The supplemental studies WA1-WA5 and WA8 have no
  printed numbers we hold (Appendix S1 was not available): for them the authors' own scripts
  are re-implemented here on the raw deposit, independently of the generator, and their means
  by condition compared with the built rows;
- swapping the arms breaks the reproduction.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_researchbox1265.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_researchbox1265", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_researchbox1265"] = mod  # dataclasses look their module up here
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.RAW.exists(), reason="researchbox1265 deposit not fetched")
NAMES = [
    "study1",
    "study2",
    "study3",
    "study4",
    "study5",
    "study6",
    "wa1",
    "wa2",
    "wa3",
    "wa4",
    "wa5",
    "wa7",
    "wa8",
]


def experiment(name: str) -> Any:
    """As the generator writes it: built, then given the PDF's paragraph breaks."""
    return gen.with_paragraphs(getattr(gen, name)())


def built(name: str) -> pd.DataFrame:
    path = PROCESSED / f"researchbox1265_{name}.parquet"
    if not path.exists():
        pytest.skip(f"researchbox1265_{name} not built")
    df = pd.read_parquet(path)
    return df


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_recipe_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert gen.recipe_path(e).read_text() == gen.render(e)
    load(gen.recipe_path(e))


def test_every_experiment_has_a_recipe() -> None:
    assert sorted(p.stem for p in (REPO / "recipes").glob("researchbox1265_*.yaml")) == sorted(
        f"researchbox1265_{n}" for n in NAMES
    )


@needs_raw
@pytest.mark.parametrize("name", NAMES)
def test_coded_file_is_what_the_generator_writes(name: str) -> None:
    e = experiment(name)
    assert (gen.RAW / gen.data_file(name)).read_text() == gen.prep(e).to_csv(index=False)


# --------------------------------------------------------------------------------------
# The checks the generator relies on, shown to fail
# --------------------------------------------------------------------------------------


@needs_raw
def test_prep_catches_an_answer_in_another_arms_column() -> None:
    e = experiment("study4")
    gen.prep(e)  # passes as deposited
    e.arms[0].cols["fairness"], e.arms[1].cols["fairness"] = (
        e.arms[1].cols["fairness"],
        e.arms[0].cols["fairness"],
    )
    with pytest.raises(AssertionError):
        gen.prep(e)


@needs_raw
def test_study3_arm_must_agree_with_tradeoff_condition() -> None:
    e = experiment("study3")
    df = gen.read_deposit(e)
    df = df[e.keep(df).fillna(False).astype(bool)].copy()
    e.arm_of(df)  # passes as deposited
    df.loc[df.index[0], "tradeoff_condition"] = (
        "baseline" if (df.iloc[0]["tradeoff_condition"] != "baseline") else "spend_time"
    )
    with pytest.raises(AssertionError):
        e.arm_of(df)


def test_option_bullet_is_a_lone_o() -> None:
    text = "Would you prefer to have a card? o I would prefer one (1) o Not (0)"
    assert [(m.group(1), int(m.group(2))) for m in gen.OPTION.finditer(text)] == [
        ("I would prefer one", 1),
        ("Not", 0),
    ]
    assert not list(gen.OPTION.finditer("to have a card (1)"))


@needs_raw
def test_each_arm_reads_its_own_policy() -> None:
    for name in NAMES:
        for a in experiment(name).arms:
            assert "<" not in a.text and "${" not in a.text and " o " not in a.text, name
            tr = a.factors.get("tradeoff")
            if name in ("study1", "wa3"):
                assert a.text.endswith(
                    f"option to {tr.replace('_', ' ')} to save "
                    f"{'money' if tr == 'spend_time' else 'time'}."
                )


# --------------------------------------------------------------------------------------
# The paper's printed numbers, from the built rows
# --------------------------------------------------------------------------------------


def per_person(name: str, task: int = 0) -> pd.DataFrame:
    df = built(name)
    d = df[df["task_num"] == task].set_index("participant_id")
    out = pd.DataFrame(index=d.index)
    out["y"] = d["response_num"].astype(float)
    out["cond"] = d["condition_num"]
    for f in (
        json.loads(d.iloc[0]["factors"])
        if isinstance(d.iloc[0]["factors"], str)
        else d.iloc[0]["factors"]
    ):
        out[f] = [x[f] for x in d["factors"]]
    persona = d["persona"].map(json.loads)
    out["age"] = [p["age"] for p in persona]
    out["gender"] = [p["gender"] for p in persona]
    return out


def twice(x: float) -> float:
    """The paper's rounding: to three places, then to two, halves up (11.2247 -> 11.23)."""
    three = Decimal(str(round(x, 3)))
    return float(three.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def demo(d: pd.DataFrame) -> tuple[int, int, float, float]:
    age = d["age"].dropna().astype(float)
    return (
        len(d),
        round((d["gender"] == "Female").mean() * 100),
        twice(age.mean()),
        twice(age.std(ddof=1)),
    )


def cell(y: pd.Series) -> tuple[float, float]:
    return round(y.mean(), 2), round(y.std(ddof=1), 2)


# N, % female, age mean and SD: each study's Participants paragraph.
DEMOGRAPHICS = {
    "study1": (351, 48, 41.63, 11.23),
    "study2": (390, 48, 43.87, 13.29),
    "study3": (976, 47, 43.57, 12.90),
    "study4": (769, 50, 41.19, 11.52),
    "study5": (358, 50, 38.36, 13.36),
    "study6": (787, 50, 39.09, 13.99),  # the paper prints 49%: see below
}


@pytest.mark.parametrize("name", list(DEMOGRAPHICS))
def test_demographics_are_the_papers(name: str) -> None:
    assert demo(per_person(name)) == DEMOGRAPHICS[name]


def test_age_sd_is_printed_rounded_twice() -> None:
    # Plain rounding gives 0.01 less for Studies 1 and 4 (11.2247, 11.5145).
    for name, plain in (("study1", 11.22), ("study4", 11.51)):
        assert round(per_person(name)["age"].dropna().astype(float).std(ddof=1), 2) == plain


@needs_raw
def test_study6_female_share_is_over_the_filtered_803() -> None:
    # The paper's 49% female is over the 803 rows its filters keep, 16 of whom have no
    # condition and no answer; over the 787 with a condition (the paper's N, and ours) it
    # is 49.7%.
    df = deposit("Study 5 - Moderation - dataset.xlsx")
    df = df[(df.Finished == 1) & (df.numbers_entry == "THIRTY")]
    assert len(df) == 803 and df.condition.isna().sum() == 16
    assert round((df.gender == 2).mean() * 100) == 49


def test_study1_fairness() -> None:
    # Table 1: 5.51 (1.37) against 4.99 (1.59); the mean of the three items, alpha 0.97.
    df = built("study1")
    by = df.groupby("participant_id").agg(y=("response_num", "mean"), c=("condition_num", "first"))
    assert cell(by.y[by.c == 0]) == (5.51, 1.37)
    assert cell(by.y[by.c == 1]) == (4.99, 1.59)
    # t(349) = 3.26, pooled
    a, b = by.y[by.c == 0], by.y[by.c == 1]
    sp = math.sqrt(((len(a) - 1) * a.var() + (len(b) - 1) * b.var()) / (len(a) + len(b) - 2))
    assert round((a.mean() - b.mean()) / (sp * math.sqrt(1 / len(a) + 1 / len(b))), 2) == 3.26


def test_study2_fairness_and_choice() -> None:
    d = per_person("study2")
    time = d["tradeoff"] == "spend_time"
    assert cell(d.y[time]) == (5.69, 1.30) and cell(d.y[~time]) == (4.17, 1.83)
    c = per_person("study2", task=1)
    t2 = c["tradeoff"] == "spend_time"
    # Table 1 prints "40%" and "26%"; they are the COUNTS who chose the company's $50 card
    # (code 1), 40 of 196 and 26 of 194 (20% and 13%). Their odds ratio is the text's 1.66.
    n_t, n_m = int((c.y[t2] == 1).sum()), int((c.y[~t2] == 1).sum())
    assert (n_t, int(t2.sum()), n_m, int((~t2).sum())) == (40, 196, 26, 194)
    assert round((40 / 156) / (26 / 168), 2) == 1.66


def emm(d: pd.DataFrame, other: str) -> dict[str, float]:
    """SPSS EMMEANS for trade-off: the unweighted mean of its cell means."""
    cells = d.groupby(["tradeoff", other])["y"].mean()
    return {k: round(float(v), 2) for k, v in cells.groupby(level=0).mean().items()}


def test_study3_fairness() -> None:
    # Table 1: 5.51 (1.50) and 4.11 (1.99), plain means and SDs; the text's baseline 4.18 is
    # the ANOVA's estimated marginal mean (the plain mean is 4.17).
    d = per_person("study3")
    assert cell(d.y[d.tradeoff == "spend_time"]) == (5.51, 1.50)
    assert cell(d.y[d.tradeoff == "spend_money"]) == (4.11, 1.99)
    assert emm(d, "scenario")["baseline"] == 4.18
    assert round(d.y[d.tradeoff == "baseline"].mean(), 2) == 4.17


def test_study4_fairness() -> None:
    # Table 1: 4.84 (1.68) and 4.41 (1.81); the means are the ANOVA's estimated marginal
    # means (the plain spend-money mean is 4.42), the SDs plain.
    d = per_person("study4")
    assert emm(d, "opportunity_cost") == {"spend_time": 4.84, "spend_money": 4.41}
    assert cell(d.y[d.tradeoff == "spend_time"])[1] == 1.68
    assert cell(d.y[d.tradeoff == "spend_money"]) == (4.42, 1.81)


def test_study5_fairness_profit_and_control() -> None:
    d = per_person("study5")
    t = d["tradeoff"] == "spend_time"
    assert cell(d.y[t]) == (5.89, 1.09) and cell(d.y[~t]) == (4.39, 1.72)
    df = built("study5")
    # task numbers: the generator's outcome order (asserted in test_study5_task_order)
    task = STUDY5_TASKS
    wide = df.pivot(index="participant_id", columns="task_num", values="response_num")
    cond = df.groupby("participant_id")["condition_num"].first()
    profit = wide[task["profit_motive"]]
    # the text: 2.39 (spend time) against 2.64 (spend money)
    assert round(profit[cond == 0].mean(), 2) == 2.39 and round(profit[cond == 1].mean(), 2) == 2.64
    control = (wide[task["time_control_1"]] + wide[task["time_control_2"]]) / 2 - (
        wide[task["money_control_1"]] + wide[task["money_control_2"]]
    ) / 2
    # "Control over time (vs. money)": 0.78 against 0.54
    assert (
        round(control[cond == 0].mean(), 2) == 0.78 and round(control[cond == 1].mean(), 2) == 0.54
    )


STUDY5_TASKS = {
    "profit_motive": 1,
    "money_control_1": 6,
    "money_control_2": 7,
    "time_control_1": 8,
    "time_control_2": 9,
}


@needs_raw
def test_study5_task_order() -> None:
    order = {o.var: i for i, o in enumerate(experiment("study5").outcomes)}
    assert {k: order[k] for k in STUDY5_TASKS} == STUDY5_TASKS


def test_study6_fairness() -> None:
    d = per_person("study6")
    means = {(t, o): round(g.y.mean(), 2) for (t, o), g in d.groupby(["tradeoff", "organisation"])}
    assert means == {
        ("spend_time", "baseline"): 4.94,
        ("spend_money", "baseline"): 3.34,
        ("spend_time", "nonprofit"): 5.11,
        ("spend_money", "nonprofit"): 4.29,
    }


def test_wa7_choice_and_revenue() -> None:
    d = per_person("wa7")
    t = d["tradeoff"] == "spend_time"
    # "39% elected to pay $180 for delivery in one month" (spend time: No, code 2);
    # "only 28% did so" (spend money: Yes, code 1)
    assert round((d.y[t] == 2).mean() * 100) == 39 and round((d.y[~t] == 1).mean() * 100) == 28
    rev_t = (d.y[t] == 2) * 180 + (d.y[t] == 1) * 160
    rev_m = (d.y[~t] == 1) * 180 + (d.y[~t] == 2) * 160
    assert (round(rev_t.mean()), round(rev_m.mean())) == (168, 166)


@pytest.mark.parametrize("name", ["study3", "study4", "study6"])
def test_swapping_the_arms_breaks_the_reproduction(name: str) -> None:
    d = per_person(name)
    swapped = d["tradeoff"].map({"spend_time": "spend_money", "spend_money": "spend_time"})
    t = swapped == "spend_time"
    real = d["tradeoff"] == "spend_time"
    assert cell(d.y[t]) != cell(d.y[real])


# --------------------------------------------------------------------------------------
# Supplemental studies: the authors' scripts, re-implemented on the raw deposit
# --------------------------------------------------------------------------------------


def deposit(xlsx: str) -> pd.DataFrame:
    return pd.read_excel(gen.DATA / xlsx)


def ok4(df: pd.DataFrame) -> pd.Series:
    return (
        (df.att_check_4 == 2)
        & (df.att_check_5 == 1)
        & (df.att_check_6 == 2)
        & (df.att_check_7 == 2)
    )


def means(series: pd.Series, by: pd.Series) -> dict[Any, float]:
    return {k: round(float(v), 4) for k, v in series.groupby(by).mean().items()}


@needs_raw
def test_wa1_from_the_stata_script() -> None:
    df = deposit("Pilot Study 1 - Pilot Study 1 - dataset.xlsx")
    df = df[df.Finished.eq(True) & (df["numbers-entry"] == "THIRTY") & df.political_leanings.isna()]
    codes = {
        "Option A is most fair": 1,
        "Options A and B are equally fair": 4,
        "Option B is most fair": 7,
    }
    shoes = df[df.condition.isin([1, 4])]
    y = [
        codes.get(r.p_tm_first_fairness if r.condition == 1 else r.p_mt_first_fairness)
        or int(r.p_tm_first_fairness if r.condition == 1 else r.p_mt_first_fairness)
        for r in shoes.itertuples()
    ]
    want = means(pd.Series(y, index=shoes.index, dtype=float), shoes.condition.map({1: 0, 4: 1}))
    d = per_person("wa1")
    assert means(d.y, d.cond) == want


@needs_raw
def test_wa2_from_the_stata_script() -> None:
    df = deposit("Pilot Study 2 - Pilot Study 2 - dataset.xlsx")
    df = df[(df.Finished == 1) & (df["numbers-entry"] == "THIRTY") & df.political_leanings.isna()]
    time_share = means(df.fairness.astype(float), df.Condition.map({1: 0, 2: 1}))  # 1 = spend time
    d = per_person("wa2")
    first_is_time = {0: True, 1: False}  # product lists the spend-time policy first
    got = {
        c: round(float(((g.y == 1) if first_is_time[c] else (g.y == 2)).mean()), 4)
        for c, g in d.groupby("cond")
    }
    assert got == time_share


@needs_raw
def test_wa3_from_the_spss() -> None:
    df = deposit("Study 1B - dataset.xlsx")
    passed = ((df.condition == "spend_money") & (df.comprehension_check == 1)) | (
        (df.condition == "spend_time") & (df.comprehension_check == 2)
    )  # SPSS: failed_comp missing (no answer) is not selected
    df = df[(df.Finished == 1) & (df.numbers_entry == "THIRTY") & ok4(df) & passed]
    b = built("wa3")
    for task, (m, t) in enumerate((("rec", "rec.0"), ("purch", "purch.0"), ("wtp", "wtp.0"))):
        y = df[m].where(df.condition == "spend_money", df[t])
        want = means(y, df.condition.map({"spend_time": 0, "spend_money": 1}))
        g = b[b.task_num == task]
        assert means(g.response_num, g.condition_num) == want, m


@needs_raw
def test_wa4_from_the_spss() -> None:
    df = deposit("Study 3 - Consequential - dataset.xlsx")
    stsm = df.Condition.map({1: "list1_lyft", 2: "list2_uber", 3: "list3_lyft", 4: "list4_uber"})
    smst = df.Condition.map({1: "list1_uber", 2: "list2_lyft", 3: "list3_uber", 4: "list4_lyft"})
    diff = pd.Series(
        [
            r[f"{a}_fairness"] - r[f"{b}_fairness"] if isinstance(a, str) else float("nan")
            for (_, r), a, b in zip(df.iterrows(), stsm, smst, strict=True)
        ]
    ).dropna()
    b = built("wa4")
    w = b.pivot(index="participant_id", columns="task_num", values="response_num")
    lyft_time = (
        b.groupby("participant_id")["factors"]
        .first()
        .map(lambda f: f["lyft_policy"] == "spend_time")
    )
    ours = (w[0] - w[1]).where(lyft_time, w[1] - w[0])
    assert len(ours) == len(diff) == 195
    assert round(ours.mean(), 6) == round(diff.mean(), 6)
    # the spend-time company's card: the data's 1 in every list
    choice = df[[f"list{k}_choice" for k in range(1, 5)]].bfill(axis=1).iloc[:, 0].dropna()
    ours_choice = ((w[2] == 1) & lyft_time) | ((w[2] == 2) & ~lyft_time)
    assert round(ours_choice.mean(), 6) == round(choice.mean(), 6)


@needs_raw
def test_wa5_and_wa8_from_the_spss() -> None:
    df = deposit("Study 8 - dataset.xlsx")
    df = df[(df.screen == "TWENTY") & ok4(df)]
    col = {
        "money_time": "s_m_shoe",
        "time_money": "s_t_shoe",
        "money_quality": "m_q_shoe",
        "quality_money": "q_m_shoe",
    }
    y = pd.Series([r[col[r.tradeoff_condition]] for _, r in df.iterrows()], index=df.index)
    want = means(y, df.tradeoff_condition)
    d = per_person("wa5")
    key = {
        ("save_money", "time"): "time_money",
        ("save_money", "quality"): "quality_money",
        ("spend_money", "time"): "money_time",
        ("spend_money", "quality"): "money_quality",
    }
    assert (
        means(
            d.y,
            pd.Series(
                [key[(t, b)] for t, b in zip(d.tradeoff, d.benefit, strict=True)], index=d.index
            ),
        )
        == want
    )

    df = deposit("Study WA8 - dataset.xlsx")
    df = df[(df.Finished == 1) & (df.numbers_entry == "THIRTY") & ok4(df)]
    col8 = {1: "s_t_b_fairness", 2: "s_m_b_fairness", 3: "s_t_t_fairness", 4: "s_m_t_fairness"}
    y = pd.Series([r[col8[int(r.condition)]] for _, r in df.iterrows()], index=df.index)
    want = means(y, df.condition.astype(int) - 1)
    d = per_person("wa8")
    assert means(d.y, d.cond) == want


# --------------------------------------------------------------------------------------
# Paragraphs, factors and narration (the checker's fixes, 10 Dec 2026)
# --------------------------------------------------------------------------------------


@needs_raw
def test_paragraphs_follow_the_pdf() -> None:
    lyft_money = experiment("study2").arms[1].text
    paras = lyft_money.split("\n\n")
    assert [x[:30] for x in paras] == [
        "Lyft is a ride-hailing service",
        "Lyft now allows customers to s",
        "Specifically, if customers are",
    ]
    # the third paragraph runs over a page break and stays whole
    assert paras[2].endswith(
        "(instead of 20 minutes). In other words, they can pay $5 more to save 5 minutes."
    )
    for a in experiment("study5").arms:
        assert (
            "\n\nThe company has recently decided to update its policy.\n\nThis company now"
            in a.text
        )
        assert "\n\nSpecifically," in a.text
    for a in experiment("study4").arms:  # every arm breaks alike
        assert a.text.count("\n\n") == 2 and "\n\nSpecifically," in a.text
    assert "\n\nNote that the 24th" in experiment("study6").arms[1].text
    assert "\n\nYou are planning" in experiment("wa7").arms[0].text


@needs_raw
def test_paragraphs_refuse_a_text_that_breaks_differently_where_it_repeats(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    p = gen.pdf("Study 5B - Qualtrics Survey.pdf")
    flat, starts = p.layout
    part = "Lyft now allows customers to spend time to save money. Specifically,"
    assert p.paragraphs(part).count("\n\n") == 1
    # a second copy, appended with no break in it, must stop the build
    monkeypatch.setattr(gen.Pdf, "layout", property(lambda self: (flat + " " + part, starts)))
    with pytest.raises(AssertionError):
        p.paragraphs(part)


@needs_raw
def test_wa1_option_order_names_option_a() -> None:
    arms = {a.code: a for a in experiment("wa1").arms}
    assert arms[1].factors == {"option_order": "spend_money_first"}
    assert arms[4].factors == {"option_order": "spend_time_first"}
    a1 = arms[1].text
    assert "pay $80 more" in a1[a1.index("Option A.") : a1.index("Option B.")]


@needs_raw
def test_wa2_first_option_is_the_listed_order() -> None:
    for a in experiment("wa2").arms:
        q = a.questions["choice"]
        first = "spend_time" if '1 means "Allow customers to spend time' in q else "spend_money"
        assert a.factors["first_option"] == first


def test_study5_narrates_fairness_as_asked_never_answered() -> None:
    df = built("study5")
    said = 'You were asked "How fair is this policy?"'
    fair = df[df.task_num == 0]
    rest = df[df.task_num > 0]
    assert not fair.condition.str.contains(said, regex=False).any()
    assert rest.condition.str.endswith("\n\n" + said).all()
    assert len(rest) == 11 * 358
