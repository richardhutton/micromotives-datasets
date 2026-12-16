"""The osf_yu4cg recipe (Foxe, Dolšak & Prakash, Varieties of climate activism, UK conjoint).

The generator reads the words from the fielded .qsf and each person's five tables and choices
from the authors' long file. These tests stop a hand edit drifting from it and check the facts
the rows rest on:

- the recipe and the coded file are what the generator writes;
- the template's attribute names and levels are the .qsf's `featurearray`, parsed here with
  this file's own code, and its fixed words carry no position, count or survey mechanics;
- from the BUILT rows, every row's table states, line by line, the levels the DEPOSIT records
  for that person's task (Group A = Profile 1), read here without the generator, and the
  answer is the profile the deposit marks chosen;
- from the BUILT rows, the authors' estimator (VOC_analytic_code.R, formula f2: cregg::mm and
  cregg::amce) reproduces their marginal means and AMCEs, run once in R (cregg) on the deposit
  and pinned below to 15 decimals.

The estimator checks cannot see the condition TEXT (ledger 114: AMCEs ignore display order);
the table test is what looks at that. Tests needing the gitignored deposit or build skip on a
fresh clone.
"""

from __future__ import annotations

import functools
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_yu4cg.py"
RAW = REPO / "data" / "raw" / "osf_yu4cg"
DEPOSIT = RAW / "VOC_data_long.csv"
QSF = RAW / "fielded" / "Varieties_of_Climate_Advocacy_UK_Survey.qsf"
BUILT = REPO / "data" / "processed" / "osf_yu4cg.parquet"


def _load() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_yu4cg", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_yu4cg"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _load()
needs_raw = pytest.mark.skipif(not DEPOSIT.exists(), reason="osf_yu4cg not fetched")
needs_built = pytest.mark.skipif(not BUILT.exists(), reason="osf_yu4cg not built")

N = 1_023
ORDER_CLAUSE = "(The rows of this table were shown in a random order that was not recorded.)"


@functools.cache
def _featurearray() -> list[tuple[str, list[str]]]:
    """`featurearray` from Q1's JavaScript, read without the generator."""
    survey = json.loads(QSF.read_text())
    js = next(
        e["Payload"]["QuestionJS"]
        for e in survey["SurveyElements"]
        if e["Element"] == "SQ" and e["Payload"]["DataExportTag"] == "Q1"
    )
    m = re.search(r"var featurearray = (\{.*?\});", js)
    assert m
    return list(json.loads(m.group(1)).items())


@functools.cache
def _deposit() -> pd.DataFrame:
    return pd.read_csv(DEPOSIT, dtype={"ID": str})


@functools.cache
def _built() -> pd.DataFrame:
    return pd.read_parquet(BUILT)


# --- the recipe is what the generator writes ------------------------------------------------


@needs_raw
def test_coded_file_is_generated() -> None:
    on_disk = pd.read_csv(RAW / gen.DATA_FILE, dtype={"ID": str})
    fresh = gen.prep()
    fresh.to_csv(tmp := RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp, dtype={"ID": str}))
    finally:
        tmp.unlink()


@needs_raw
def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.dump()


# --- the words ------------------------------------------------------------------------------


@needs_raw
def test_template_levels_are_the_fielded_featurearray() -> None:
    dims = gen.dimensions()
    fa = _featurearray()
    for side in ("A", "B"):
        for (key, name, _), (fa_name, fa_levels) in zip(gen.FEATURES, fa, strict=True):
            assert name == fa_name
            levels = dims[f"{key}_{side}"]["levels"]
            assert [levels[i]["text"] for i in sorted(levels)] == fa_levels
    # The table lists the attributes in the script's order, A's placeholder before B's.
    lines = gen.template_text().split("\n\n")[2].split("\n")
    assert lines[0] == "| Group A | Group B"
    assert [ln.split(" | ")[0] for ln in lines[1:]] == [n for n, _ in fa]


def test_fixed_words_cite_no_position_count_or_mechanics() -> None:
    text = gen.template_text()
    for banned in ("Task ", " of 5", "5 times", "five tables", "In total", "first", "next table"):
        assert banned not in text, banned
    assert text.endswith(ORDER_CLAUSE)
    assert text.startswith("There are many ways in which environmental groups advocate")
    assert "hypothetical environmental organizations" in text
    assert "Please read the descriptions of the two groups carefully." in text


# --- the rows: each states its own table ---------------------------------------------------


def _table(condition: str) -> list[list[str]]:
    blocks = condition.split("\n\n")
    assert blocks[-1] == ORDER_CLAUSE
    lines = blocks[-2].split("\n")
    assert lines[0] == "| Group A | Group B"
    return [ln.split(" | ") for ln in lines[1:]]


@needs_raw
@needs_built
def test_every_row_states_the_table_the_deposit_records() -> None:
    built = _built()
    fa = _featurearray()
    names = [n for n, _ in fa]
    dep = _deposit()
    by_cell = dep.set_index(["ID", "Task", "Profile"])
    assert len(built) == N * 5 and built["participant_id"].nunique() == N
    for r in built.itertuples(index=False):
        pid = r.participant_id.split(":", 1)[1]
        task = int(r.task_num) + 1
        rows = _table(r.condition)
        assert [row[0] for row in rows] == names
        a, b = by_cell.loc[(pid, task, 1)], by_cell.loc[(pid, task, 2)]
        assert [row[1] for row in rows] == [a[n] for n in names]
        assert [row[2] for row in rows] == [b[n] for n in names]
        chosen = 1 if a["Outcome"] == 1 else 2
        assert int(r.response_num) == chosen
        assert (b["Outcome"] == 1) == (chosen == 2)


@needs_built
def test_every_row_is_a_two_option_unordered_choice() -> None:
    built = _built()
    assert (built["outcome_type"] == "binary_unordered").all()
    assert (built["n_options"] == 2).all()
    assert (
        built["outcome"]
        .str.startswith(
            "Which of the organizations described above would you be willing to donate £25 to?"
        )
        .all()
    )
    assert set(built["task_num"]) == {0, 1, 2, 3, 4}


# --- the answer key ---------------------------------------------------------------------------

# The authors' reference levels (VOC_analytic_code.R: factor() with these orders; the other
# three are as.factor(), so alphabetical). cregg's AMCE omits the first level.
REFERENCE = {
    "Primary Advocacy Tactic": "Litigation to stop fossil fuel projects",
    "Percentage of Funds Going Directly to Programs": "25% of funds",
    "Organization Size (No. of Employees)": "10 Employees",
    "Age of Organization": "0-5 Years",
    "No. of Weekly Volunteers": "5 Volunteers",
    "Percentage of Women on Organization's Board of Directors": "0% Women",
    "Share of Revenue from Citizen Donations": "10% from donations",
}

# cregg::mm(df, f2, id = ~ID, h0 = 0.5)$estimate on VOC_data_long.csv (R, cregg).
MM = {
    "Litigation to stop fossil fuel projects": 0.561983471074380,
    "Lobbying policymakers on specific policies": 0.547826086956522,
    "Research and Education of the Public": 0.594220349187237,
    "Museum and Art Gallery Protests": 0.423875432525952,
    "Sporting Event Disruptions": 0.432273262661971,
    "Traffic Stoppages": 0.443538998835883,
    "25% of funds": 0.379707916986933,
    "50% of funds": 0.468968192397207,
    "75% of funds": 0.540848389630783,
    "95% of funds": 0.615415335463259,
    "10 Employees": 0.514722753346080,
    "50 Employees": 0.494676494676495,
    "100 Employees": 0.499222395023328,
    "1000 Employees": 0.490965013456354,
    "0-5 Years": 0.495854717726017,
    "5-10 Years": 0.500190041809180,
    "10-15 Years": 0.502615694164990,
    "15+ Years": 0.501356063541263,
    "5 Volunteers": 0.464244298415153,
    "10 Volunteers": 0.504543658632951,
    "50 Volunteers": 0.517120622568080,
    "100 Volunteers": 0.514555468135327,
    "0% Women": 0.420129622569577,
    "20% Women": 0.483753046303818,
    "50% Women": 0.543048973143794,
    "80% Women": 0.553769613471099,
    "10% from donations": 0.461569910057236,
    "20% from donations": 0.482067103740818,
    "50% from donations": 0.526761648055449,
    "80% from donations": 0.527370855821126,
}

# cregg::amce(df, f2, id = ~ID)$estimate, non-reference levels. Run with the attributes renamed
# to the authors' own short names (Tactic, Size, ...): under the long names cregg returns 0 for
# every Size level (it cannot match the brackets in "Organization Size (No. of Employees)"),
# while every other estimate is identical to 15 decimals either way.
AMCE = {
    "Lobbying policymakers on specific policies": -0.012596904070702,
    "Research and Education of the Public": 0.034438571284418,
    "Museum and Art Gallery Protests": -0.134878327632396,
    "Sporting Event Disruptions": -0.128512203364565,
    "Traffic Stoppages": -0.116334017173524,
    "50% of funds": 0.091882225449810,
    "75% of funds": 0.163589423270430,
    "95% of funds": 0.238026852053584,
    "50 Employees": -0.019414749985580,
    "100 Employees": -0.012203542469674,
    "1000 Employees": -0.023004697061142,
    "5-10 Years": 0.007240411836828,
    "10-15 Years": 0.007306873148965,
    "15+ Years": 0.004567709229716,
    "10 Volunteers": 0.040459890808360,
    "50 Volunteers": 0.050627742546896,
    "100 Volunteers": 0.047416862537463,
    "20% Women": 0.065159078192130,
    "50% Women": 0.124287240509011,
    "80% Women": 0.135430140990265,
    "20% from donations": 0.024525830005608,
    "50% from donations": 0.061521337196771,
    "80% from donations": 0.060878562699509,
}


@functools.cache
def _profiles() -> pd.DataFrame:
    """The authors' profile-level data (one row per profile, Outcome = chosen), rebuilt from
    the built rows' factors and answers alone."""
    built = _built()
    names = {key: name for key, name, _ in gen.FEATURES}
    recs = []
    for r in built.itertuples(index=False):
        for k, side in ((1, "A"), (2, "B")):
            rec: dict[str, Any] = {"ID": r.participant_id, "Task": int(r.task_num) + 1}
            for key, name in names.items():
                rec[name] = r.factors[f"{key}_{side}"]
            rec["Outcome"] = int(int(r.response_num) == k)
            recs.append(rec)
    return pd.DataFrame(recs)


@needs_built
def test_built_rows_hold_every_profile_once() -> None:
    p = _profiles()
    assert len(p) == N * 10 and p["ID"].nunique() == N
    assert (p.groupby(["ID", "Task"])["Outcome"].sum() == 1).all()


@needs_built
def test_built_rows_reproduce_the_authors_marginal_means() -> None:
    p = _profiles()
    ours = {
        level: p.loc[p[name] == level, "Outcome"].mean()
        for name in REFERENCE
        for level in p[name].unique()
    }
    assert set(ours) == set(MM)
    for level, ref in MM.items():
        assert ours[level] == pytest.approx(ref, abs=1e-12), level


@needs_built
def test_built_rows_reproduce_the_authors_amces() -> None:
    p = _profiles()
    cols, terms = [np.ones(len(p))], ["(Intercept)"]
    for name, ref in REFERENCE.items():
        for level in sorted(set(p[name]) - {ref}):
            cols.append((p[name] == level).to_numpy(float))
            terms.append(level)
    beta, *_ = np.linalg.lstsq(np.column_stack(cols), p["Outcome"].to_numpy(float), rcond=None)
    ours = dict(zip(terms, beta.tolist(), strict=True))
    assert set(ours) - {"(Intercept)"} == set(AMCE)
    for level, ref in AMCE.items():
        assert ours[level] == pytest.approx(ref, abs=1e-12), level


# --- the persona ------------------------------------------------------------------------------


@needs_raw
@needs_built
def test_persona_is_the_demographics_and_nothing_from_the_outcome_domain() -> None:
    built = _built()
    people = built.drop_duplicates("participant_id")
    persona = people["persona"].map(json.loads)
    keys = set()
    for d in persona:
        keys |= {k for k, v in d.items() if k != "extra" and v not in (None, "")}
        keys |= set(d["extra"])
    assert keys == {
        "gender",
        "ethnicity",
        "urban_rural",
        "marital_status_detail",
        "employment_status",
        "education_level",
        "personal_income_per_year_before_tax",
        "number_of_children",
        "year_of_birth",
        "left_right_self_placement",
        "general_election_vote_intention",
    }
    assert "religion" not in keys and "age" not in keys
    # Counts against the deposit, read here: gender as answered, "Prefer not to say" blank.
    dep = _deposit().drop_duplicates("ID")
    want = dep["Q15"][dep["Q15"] != "Prefer not to say"].value_counts().to_dict()
    assert persona.map(lambda d: d.get("gender")).dropna().value_counts().to_dict() == want
    born = persona.map(lambda d: int(d["extra"]["year_of_birth"]))
    assert sorted(born) == sorted(dep["Q23"])


@needs_raw
def test_the_deposit_records_no_attribute_order() -> None:
    """The clause says the row order was not recorded: pin the columns that say so."""
    cols = list(_deposit().columns)
    assert len(cols) == 78
    assert not [c for c in cols if re.match(r"F-\d", c) or "order" in c.lower()]
