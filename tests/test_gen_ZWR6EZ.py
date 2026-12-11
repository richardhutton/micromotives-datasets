"""The ZWR6EZ recipes (Hildebrandt, Bode & Ng 2019, BMJ Open: lifestyle stigma, PrEP/HPV/diabetes).

The generator reads the wording from the fielded .qsf and each person's three arms from the
deposit's .sav. These tests stop a hand edit drifting from it and check the facts the rows
rest on:

- the three recipes and the coded file are what the generator writes;
- Dataverse's .tab ingest equals the original .sav cell for cell;
- from the BUILT rows, each person's arm in each experiment equals the question column they
  answered in the .sav, and each arm's text holds that question's own words from the .qsf,
  both read here without the generator; swapping two arms breaks it;
- from the BUILT rows, the paper's Table 1 (means, SDs, t, p, N), its overall means, its
  girls-against-boys comparison, its arm ns, and its sample's age, gender and ideology
  shares; ethnicity, which is not in the persona, from the deposit.

Every published figure is transcribed below as printed and also found in the paper's text.
Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import html
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pyreadstat
import pytest
from scipy import stats

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_ZWR6EZ.py"
PROCESSED = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_ZWR6EZ", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_ZWR6EZ"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.SAV.exists(), reason="ZWR6EZ not fetched")

# Table 1, as printed: experiment -> (lifestyle mean, SD), (control mean, SD), t, p, N.
TABLE_1 = {
    "prep": ((3.73, 1.09), (3.86, 1.07), 0.88, 0.38, 220),
    "diabetes": ((3.53, 1.08), (4.03, 1.09), 6.22, 0.01, 723),
    "hpv": ((3.96, 1.18), (4.43, 0.90), 4.80, 0.01, 466),
}
# Which factor levels the paper's lifestyle and control rows are.
LIFESTYLE = {
    "prep": ("people_multiple_partners", "people"),
    "diabetes": ("present", "absent"),
    "hpv": ("sti", "cervical_cancer"),
}
FACTOR = {"prep": "trial_group", "diabetes": "lifestyle_clause", "hpv": "hpv_described_as"}
# Results, first paragraph: mean (SD) across the conditions analysed.
OVERALL = {"hpv": (4.21, 1.07), "diabetes": (3.78, 1.11), "prep": (3.80, 1.08)}
# Methods: the arm ns printed (the HPV lifestyle arm's "255" is discussed below).
ARM_N = {
    ("prep", "people"): 115,
    ("prep", "people_multiple_partners"): 105,
    ("hpv", "cervical_cancer"): 241,
    ("diabetes", "absent"): 367,
    ("diabetes", "present"): 356,
}
# Methods, sample: shares in percent.
AGE = {
    "18 - 24": 22.3,
    "25 - 34": 34.4,
    "35 - 44": 20.9,
    "45 - 54": 14.1,
    "55 - 64": 6.4,
    "65 or older": 1.8,
}
GENDER = {"Male": 40.7, "Female": 58.8, "Other or prefer not to say": 0.6}
ETHNICITY = {"Q19_1": 87.4, "Q19_2": 2.4, "Q19_3": 6.4, "Q19_4": 2.8, "Q19_5": 1.2}
IDEOLOGY = {"conservative": 24.5, "moderate": 28.3, "liberal": 47.2}
IDEOLOGY_POINTS = {
    "Very conservative": "conservative",
    "Conservative": "conservative",
    "Slightly conservative": "conservative",
    "Moderate": "moderate",
    "Slightly liberal": "liberal",
    "Liberal": "liberal",
    "Very liberal": "liberal",
}


def paper_text() -> str:
    raw = gen.PAPER_XML.read_text()
    return html.unescape(re.sub(r"<[^>]+>", " ", raw))


def built(experiment: str) -> pd.DataFrame:
    path = PROCESSED / f"ZWR6EZ_{experiment}.parquet"
    if not path.exists():
        pytest.skip(f"ZWR6EZ_{experiment} not built")
    df = pd.read_parquet(path)
    df = pd.concat([df.reset_index(drop=True), pd.json_normalize(df["factors"])], axis=1)
    df["pid"] = df["participant_id"].str.split(":").str[-1].astype(int)
    return df


def first_answers(experiment: str) -> pd.DataFrame:
    """Task 0, one line per person: pid, factor level, answer."""
    rows = built(experiment)
    t0 = rows[rows["task_num"] == 0]
    assert t0["pid"].is_unique
    return t0[["pid", FACTOR[experiment], "response_num"]].set_index("pid")


@needs_raw
@pytest.mark.parametrize("experiment", ["prep", "diabetes", "hpv"])
def test_recipe_is_what_the_generator_writes(experiment: str) -> None:
    path = gen.recipe_path(experiment)
    assert path.read_text() == gen.render(experiment)
    load(path)


@needs_raw
def test_coded_file_is_what_the_generator_writes() -> None:
    assert (gen.RAW / gen.DATA_FILE).read_text() == gen.prep().to_csv(index=False)


@needs_raw
def test_the_tab_ingest_equals_the_sav() -> None:
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    tab = pd.read_csv(gen.TAB, sep="\t", low_memory=False)
    assert list(tab.columns) == list(sav.columns)
    pd.testing.assert_frame_equal(
        tab.astype("float64"), sav.astype("float64"), check_exact=False, rtol=1e-9
    )


@needs_raw
def test_every_published_figure_is_in_the_paper() -> None:
    text = re.sub(r"\s+", " ", paper_text())
    for (lm, ls), (cm, cs), t, _, n in TABLE_1.values():
        assert f"{lm:.2f} ({ls:.2f})" in text and f"{cm:.2f} ({cs:.2f})" in text
        assert f"{t:.2f} (" in text and f" {n} " in text
    for mean, sd in OVERALL.values():
        assert f"mean={mean:.2f}, SD={sd:.2f}" in text
    for n in ARM_N.values():
        assert f"(n={n})" in text
    assert "(n=255)" in text  # the HPV lifestyle arm, which the deposit has as 225
    assert "4.08 vs 4.24" in text
    for share in [*AGE.values(), *GENDER.values(), *ETHNICITY.values(), *IDEOLOGY.values()]:
        assert f"{share}%" in text, share


# ---------------------------------------------------------------------------
# Arms, read without the generator
# ---------------------------------------------------------------------------

# Answer column -> (experiment, factor level), written here from the .qsf's block names.
COLUMN_LEVEL = {
    "Q25": ("prep", "people"),
    "Q29": ("prep", "people_multiple_partners"),
    "Q24": ("prep", "gay_men"),
    "Q3": ("prep", "gay_men_multiple_partners"),
    "Q26": ("prep", "high_risk_gay_men"),
    "Q28": ("prep", "pregnant_women"),
    "Q27": ("prep", "non_uk_born_people"),
    "Q31": ("diabetes", "absent"),
    "Q8": ("diabetes", "present"),
    "Q34": ("hpv", "cervical_cancer"),
    "Q6": ("hpv", "sti_and_cervical_cancer"),
    "Q33": ("hpv", "sti"),
}


def independent_levels(experiment: str) -> pd.Series:
    """pid -> level, from which of the experiment's columns the .sav has filled."""
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    cols = [c for c, (e, _) in COLUMN_LEVEL.items() if e == experiment]
    filled = sav[cols].notna()
    assert filled.sum(axis=1).le(1).all()
    col = filled.idxmax(axis=1)[filled.any(axis=1)]
    out = col.map(lambda c: COLUMN_LEVEL[c][1])
    out.index = out.index + 1
    return out.sort_index()


def qsf_text(tag: str) -> str:
    """A question's text straight from the .qsf, markup and typography removed."""
    data = json.loads(gen.QSF.read_text())
    bl = next(e for e in data["SurveyElements"] if e["Element"] == "BL")["Payload"]
    trash = {
        x["QuestionID"] for b in bl.values() if b["Type"] == "Trash" for x in b["BlockElements"]
    }
    qs = [
        e["Payload"]
        for e in data["SurveyElements"]
        if e["Element"] == "SQ"
        and e["Payload"].get("DataExportTag") == tag
        and e["Payload"]["QuestionID"] not in trash
    ]
    hits = [q for q in qs if q["QuestionType"] == "MC"]
    assert len(hits) == 1, tag
    s = html.unescape(re.sub(r"<[^>]+>", "", hits[0]["QuestionText"]))
    s = s.replace("‘", "'").replace("’", "'").replace("\xa0", " ")
    return re.sub(r"\s+", " ", s).strip()


@needs_raw
@pytest.mark.parametrize("experiment", ["prep", "diabetes", "hpv"])
def test_built_arms_equal_the_answered_columns(experiment: str) -> None:
    got = first_answers(experiment)[FACTOR[experiment]].sort_index()
    want = independent_levels(experiment)
    assert got.equals(want)
    # Each arm's condition holds its own question's words, and no other arm's.
    rows = built(experiment)
    t0 = rows[rows["task_num"] == 0]
    for col, (e, level) in COLUMN_LEVEL.items():
        if e != experiment:
            continue
        conditions = set(t0.loc[t0[FACTOR[experiment]] == level, "condition"])
        assert len(conditions) == 1
        condition = conditions.pop()
        body = condition.removeprefix('You were asked: "').removesuffix('"')
        assert body in qsf_text(col), (col, condition)
        assert qsf_text(col).startswith(body), col


@needs_raw
def test_swapping_two_arms_breaks_the_arm_check() -> None:
    got = first_answers("hpv")["hpv_described_as"].sort_index()
    swapped = got.replace({"sti": "cervical_cancer", "cervical_cancer": "sti"})
    assert not swapped.equals(independent_levels("hpv"))


@needs_raw
@pytest.mark.parametrize("experiment", ["prep", "diabetes", "hpv"])
def test_built_answers_equal_the_sav(experiment: str) -> None:
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    cols = [c for c, (e, _) in COLUMN_LEVEL.items() if e == experiment]
    answer = sav[cols].bfill(axis=1).iloc[:, 0]
    answer.index = answer.index + 1
    got = first_answers(experiment)["response_num"].sort_index()
    assert got.equals(answer.dropna().sort_index())


# ---------------------------------------------------------------------------
# The paper, from the built rows
# ---------------------------------------------------------------------------


@needs_raw
@pytest.mark.parametrize("experiment", ["prep", "diabetes", "hpv"])
def test_built_rows_reproduce_table_1(experiment: str) -> None:
    (lm, ls), (cm, cs), t_printed, p_printed, n = TABLE_1[experiment]
    a = first_answers(experiment)
    life_level, control_level = LIFESTYLE[experiment]
    life = a.loc[a[FACTOR[experiment]] == life_level, "response_num"]
    control = a.loc[a[FACTOR[experiment]] == control_level, "response_num"]
    assert len(life) + len(control) == n
    assert (round(life.mean(), 2), round(life.std(), 2)) == (lm, ls)
    assert (round(control.mean(), 2), round(control.std(), 2)) == (cm, cs)
    pooled = stats.ttest_ind(control, life)
    welch = stats.ttest_ind(control, life, equal_var=False)
    if experiment == "diabetes":
        assert round(pooled.statistic, 2) == round(welch.statistic, 2) == t_printed
    elif experiment == "hpv":
        # The printed 4.80 is the unequal-variance t; the equal-variance one is 4.84.
        assert round(welch.statistic, 2) == t_printed and round(pooled.statistic, 2) == 4.84
    else:
        # HIV: printed 0.88 (p 0.38). We get 0.8748 (0.8738 unequal-variance), which
        # rounds to 0.87; the p-value agrees to the places printed.
        assert round(pooled.statistic, 4) == 0.8748 and round(welch.statistic, 4) == 0.8738
        assert abs(pooled.statistic - t_printed) < 0.01
        assert round(pooled.pvalue, 2) == p_printed
    if experiment != "prep":
        # "(0.01)*" with "*P<0.01" under the table.
        assert pooled.pvalue < p_printed and welch.pvalue < p_printed


@needs_raw
def test_built_rows_reproduce_the_overall_means_and_arm_ns() -> None:
    for experiment, (mean, sd) in OVERALL.items():
        a = first_answers(experiment)
        if experiment != "diabetes":  # the two arms analysed
            a = a[a[FACTOR[experiment]].isin(LIFESTYLE[experiment])]
        assert (round(a["response_num"].mean(), 2), round(a["response_num"].std(), 2)) == (
            mean,
            sd,
        )
    for (experiment, level), n in ARM_N.items():
        a = first_answers(experiment)
        assert (a[FACTOR[experiment]] == level).sum() == n
    # The paper prints the HPV lifestyle arm as n=255; the deposit has 225, as Table 1's
    # N of 466 (= 241 + 225) requires.
    a = first_answers("hpv")
    assert (a["hpv_described_as"] == "sti").sum() == 225


@needs_raw
def test_built_rows_reproduce_girls_against_boys() -> None:
    rows = built("hpv")
    wide = rows.pivot(index="pid", columns="task_num", values="response_num")
    level = rows.drop_duplicates("pid").set_index("pid")["hpv_described_as"]
    girls, boys = wide[0].dropna(), wide[1].dropna()
    # "Mean support is lower compared with that of girls (4.08 vs 4.24, p<0.01 ...)"
    assert round(boys.mean(), 2) == 4.08 and round(girls.mean(), 2) == 4.24
    both = wide.dropna()
    assert stats.ttest_rel(both[0], both[1]).pvalue < 0.01
    # "... support is lower when sexual transmission is mentioned (p<0.01)."
    b = wide[1].dropna()
    cancer = b[level[b.index] == "cervical_cancer"]
    sti = b[level[b.index] == "sti"]
    assert cancer.mean() > sti.mean()
    assert stats.ttest_ind(cancer, sti).pvalue < 0.01


def built_people() -> pd.DataFrame:
    """One persona per person across the three recipes (the same pid is the same person)."""
    parts = []
    for experiment in ("prep", "diabetes", "hpv"):
        rows = built(experiment).drop_duplicates("pid")
        parts.append(rows[["pid", "persona"]])
    allp = pd.concat(parts).drop_duplicates("pid").set_index("pid")
    persona = pd.json_normalize(allp["persona"].map(json.loads)).set_index(allp.index)
    return persona


@needs_raw
def test_built_rows_reproduce_the_papers_sample() -> None:
    p = built_people()
    assert len(p) == 728  # every respondent with any answer; the other 10 rows are empty
    age = p["extra.age_band"].dropna()
    assert len(age) == 723
    shares = (100 * age.value_counts(normalize=True)).round(1)
    for band, share in AGE.items():
        if band == "65 or older":
            older = age.isin(["65 - 74", "75 - 84", "85 or older"]).mean()
            assert round(100 * older, 1) == share
        else:
            assert shares[band] == share, band
    # Gender: the paper's 0.6% is "other or prefer not to say"; prefer-not is blank here.
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    prefer_not = int((sav["Q17"] == 4).sum())
    assert prefer_not == 2
    g = p["gender"].value_counts()
    assert set(g.index) == {"Male", "Female", "Other"}
    answered = int(g.sum()) + prefer_not
    assert answered == 720
    assert round(100 * g["Male"] / answered, 1) == GENDER["Male"]
    assert round(100 * g["Female"] / answered, 1) == GENDER["Female"]
    rest = 100 * (g["Other"] + prefer_not) / answered
    assert round(rest, 1) == GENDER["Other or prefer not to say"]
    # Ideology, grouped as the paper does: the three conservative points, moderate, the
    # three liberal points.
    ideo = p["ideology"].dropna()
    assert set(ideo) == set(IDEOLOGY_POINTS)
    group = ideo.map(IDEOLOGY_POINTS)
    for g_name, share in IDEOLOGY.items():
        assert round(100 * (group == g_name).mean(), 1) == share, g_name


@needs_raw
def test_deposit_reproduces_the_ethnicity_shares() -> None:
    """Ethnicity is not in the persona (tick-all, two labels uncrosswalked): from the .sav."""
    sav, _ = pyreadstat.read_sav(str(gen.SAV))
    for var, share in ETHNICITY.items():
        assert round(100 * sav[var].notna().sum() / len(sav), 1) == share, var
