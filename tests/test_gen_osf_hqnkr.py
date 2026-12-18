"""The osf_hqnkr recipe (Sudharsanan et al. 2022, eLife): a COVID-19 vaccine's blood-clot risk
with or without a 'very low risk' label and a road-death or COVID-death comparison, UK subset.

The generator reads each person's arm from the deposit's three factor columns and the texts
from the authors' screenshots of the UK arms. These tests stop a hand edit drifting from it and
check the article's numbers:

- from the DEPOSIT, both countries, as the article computes them: Figure 2 (average marginal
  effects on "Yes" and safety coefficients), Appendix 1 table 1 (no-covariate linear
  probability effects), Table 5 (both strategies against neither), Figure 3 (UK-vs-US
  interactions in log odds, the only UK-specific numbers printed) and Tables 2-4's counts;
- from the BUILT rows: Table 1's UK persona counts, the UK arm counts, and every UK answer
  equal to the deposit's.

The article's numbers are transcribed here, not imported from the generator, so a change there
cannot pass silently. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_hqnkr.py"
BUILT = REPO / "data" / "processed" / "osf_hqnkr.parquet"
DEPOSIT = REPO / "data" / "raw" / "osf_hqnkr" / "public_data.csv"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_hqnkr", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_hqnkr"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

# Figure 2, left: average marginal effects on "Yes", percentage points (logistic, covariates).
FIG2_AME = {"label": 3.0, "road": 2.4, "covid": 0.8, "relative": 1.3}
# Figure 2, right: OLS coefficients on safety (1-10), covariates.
FIG2_SAFETY = {"label": 0.11, "road": 0.14, "covid": -0.02, "relative": 0.03}
# Appendix 1 table 1, linear probability models without covariates.
LPM_NO_COV = {"label": 3.0, "road": 2.4, "covid": 0.7, "relative": 1.3}
# Figure 3, left: UK-vs-US interaction, log odds.
FIG3_UK = {"label": 0.10, "road": -0.06, "covid": 0.07, "relative": -0.03}
# Table 1, United Kingdom.
TABLE1_UK_GENDER = {"Female": 2216, "Male": 2236, "Other": 44}
TABLE1_UK_EDU = [498, 1217, 1014, 1182, 585]
TABLE1_UK_AGE = {"18-30": 1859, "30-45": 1531, "45-60": 776, "60+": 330}


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_coded_file_is_generated() -> None:
    if not DEPOSIT.exists():
        pytest.skip("osf_hqnkr not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def test_arm_texts() -> None:
    cond = gen.recipe()["condition"]
    assert cond["shared_context"].startswith(
        "The Medicines and Healthcare products Regulatory Agency (MHRA) has just approved"
    )
    assert cond["shared_context"].endswith("including against the Delta variant.")
    arms = {a["raw"]: a for a in cond["arms"]}
    assert sorted(arms) == list(range(1, 11))
    assert len({a["text"] for a in arms.values()}) == 10
    rate = "1 out of 100,000 vaccinated individuals may develop serious blood clots"
    for n, a in arms.items():
        t = a["text"]
        assert t.startswith(f"With regards to side effects, {rate}")
        labelled = a["factors"]["label"] == "very_low_risk"
        assert labelled == (n >= 6) == ("(very low risk)." in t), n
        assert (a["factors"]["comparison"] == "none") == ("As a reference" not in t), n
    # The one word the two relative road-death arms do not share, as the screenshots show.
    assert "this is almost 1/4th of the risk of dying" in arms[3]["text"]
    assert "this is nearly 1/4th of the risk of dying" in arms[8]["text"]
    assert "2.6 out of every 100,000 individuals in the UK" in arms[2]["text"]
    assert "108 out of every 100,000 unvaccinated individuals in the UK" in arms[9]["text"]
    assert "1/108th of the risk of COVID-19 mortality" in arms[5]["text"]
    assert arms[1]["text"].endswith("serious blood clots.")
    # Each factor level is what its words say.
    for a in arms.values():
        f, t = a["factors"], a["text"]
        assert (f["comparison"] == "motor_vehicle") == ("motor vehicle" in t)
        assert (f["comparison"] == "covid19") == (
            "died of COVID-19" in t or "COVID-19 mortality" in t
        )
        assert (f["framing"] == "relative") == ("this is " in t)


def test_outcome_wordings() -> None:
    out = gen.recipe()["outcomes"]
    assert [o["var"] for o in out] == ["willingness", "safety"]
    assert out[0]["question"].startswith(
        "Would you take this vaccine if it were made available to you (even if you have "
        "already been vaccinated, please answer as if you were not yet vaccinated)?"
    )
    assert out[0]["question"].endswith(
        "(1) Yes\n(2) Unsure - leaning towards yes\n(3) Unsure - leaning towards no\n(4) No"
    )
    assert out[0]["scale"] == {"min": 1, "max": 4, "min_label": "Yes", "max_label": "No"}
    assert out[1]["scale"] == {
        "min": 1, "max": 10, "min_label": "Extremely unsafe", "max_label": "Extremely safe"
    }  # fmt: skip


# --- the article's numbers, from the deposit -------------------------------------------------
def _logit(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    b = np.zeros(x.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-x @ b))
        b = b + np.linalg.solve(x.T @ (x * (p * (1 - p))[:, None]), x.T @ (y - p))
    return b


def _covariates(d: pd.DataFrame) -> pd.DataFrame:
    c = pd.DataFrame({"uk": d["country"].eq("UK"), "female": d["female"].eq(1)}, index=d.index)
    for e in (2, 3, 4, 5):
        c[f"edu{e}"] = d["education"].eq(e)
    c["age"] = d["age"]
    return c.astype(float)


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    if not DEPOSIT.exists():
        pytest.skip("osf_hqnkr not fetched")
    d = pd.read_csv(DEPOSIT)
    d["arm"] = gen.arm_of(d)
    d = d.assign(
        label=d["labeled"].eq(1).astype(float),
        road=d["comparison"].eq(1).astype(float),
        covid=d["comparison"].eq(2).astype(float),
        relative=d["relative_risk"].eq(1).astype(float),
    )
    return d


def _ame(d: pd.DataFrame, treat: list[str]) -> dict[str, float]:
    x = pd.concat([pd.Series(1.0, index=d.index, name="c"), d[treat], _covariates(d)], axis=1)
    b = _logit(x.to_numpy(), d["vaccine_yes"].to_numpy(float))
    out = {}
    for t in treat:
        x1, x0 = x.copy(), x.copy()
        x1[treat], x0[treat] = 0.0, 0.0
        x1[t] = 1.0
        p1 = 1 / (1 + np.exp(-x1.to_numpy() @ b))
        p0 = 1 / (1 + np.exp(-x0.to_numpy() @ b))
        out[t] = round(100 * float((p1 - p0).mean()), 1)
    return out


def _ols(d: pd.DataFrame, treat: list[str], y: str, covariates: bool = True) -> dict[str, float]:
    parts = [pd.Series(1.0, index=d.index, name="c"), d[treat]]
    if covariates:
        parts.append(_covariates(d))
    b = np.linalg.lstsq(pd.concat(parts, axis=1).to_numpy(), d[y].to_numpy(float), rcond=None)[0]
    return dict(zip(treat, b[1 : 1 + len(treat)], strict=True))


def test_counts_tables_2_to_4(deposit: pd.DataFrame) -> None:
    assert deposit["labeled"].value_counts().to_dict() == {0: 4496, 1: 4502}
    assert deposit["comparison"].value_counts().to_dict() == {0: 3000, 1: 3002, 2: 2996}
    assert deposit["relative_risk"].value_counts().to_dict() == {0.0: 2997, 1.0: 3001}


def test_figure2_and_appendix_table1(deposit: pd.DataFrame) -> None:
    with_comp = deposit[deposit["comparison"].gt(0)]
    got = {**_ame(deposit, ["label", "road", "covid"]), **_ame(with_comp, ["relative"])}
    assert got == FIG2_AME
    safety = {
        **_ols(deposit, ["label", "road", "covid"], "vaccine_safety"),
        **_ols(with_comp, ["relative"], "vaccine_safety"),
    }
    assert {k: round(v, 2) for k, v in safety.items()} == FIG2_SAFETY
    lpm = {
        **_ols(deposit, ["label", "road", "covid"], "vaccine_yes", covariates=False),
        **_ols(with_comp, ["relative"], "vaccine_yes", covariates=False),
    }
    assert {k: round(100 * v, 1) for k, v in lpm.items()} == LPM_NO_COV


def test_table5_both_strategies(deposit: pd.DataFrame) -> None:
    neither = deposit[deposit["arm"].eq(1)]
    both = deposit[deposit["label"].eq(1) & deposit["road"].eq(1)]
    assert len(neither) + len(both) == 3002
    assert round(100 * neither["vaccine_yes"].mean()) == 63
    assert round(100 * (both["vaccine_yes"].mean() - neither["vaccine_yes"].mean()), 1) == 6.1


def test_figure3_uk_interactions(deposit: pd.DataFrame) -> None:
    got = {}
    for treat, d in ((["label", "road", "covid"], deposit),
                     (["relative"], deposit[deposit["comparison"].gt(0)])):  # fmt: skip
        c = _covariates(d)
        x = pd.concat([pd.Series(1.0, index=d.index), d[treat], c], axis=1)
        for t in treat:
            x[f"{t}_uk"] = d[t] * c["uk"]
        b = _logit(x.to_numpy(), d["vaccine_yes"].to_numpy(float))
        got.update(dict(zip(treat, np.round(b[-len(treat) :], 2), strict=True)))
    assert got == FIG3_UK


def test_table1_uk_gender_merges_male_and_other(deposit: pd.DataFrame) -> None:
    uk = deposit[deposit["country"].eq("UK")]
    assert int(uk["female"].eq(1).sum()) == TABLE1_UK_GENDER["Female"]
    assert int(uk["female"].eq(0).sum()) == TABLE1_UK_GENDER["Male"] + TABLE1_UK_GENDER["Other"]


# --- the built rows --------------------------------------------------------------------------
@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_hqnkr not built")
    return pd.read_parquet(BUILT)


def test_built_rows_cover_the_uk_sample(built: pd.DataFrame) -> None:
    assert len(built) == 2 * 4496 and built["participant_id"].nunique() == 4496
    assert built.groupby("task_num").size().to_dict() == {0: 4496, 1: 4496}
    people = built[built["task_num"].eq(0)]
    assert people["condition_num"].value_counts().sort_index().to_dict() == {
        0: 751,
        1: 373,
        2: 375,
        3: 373,
        4: 373,
        5: 751,
        6: 376,
        7: 376,
        8: 374,
        9: 374,
    }


def test_built_persona_equals_table1(built: pd.DataFrame) -> None:
    people = built[built["task_num"].eq(0)]
    p = pd.json_normalize([dict(x) for x in people["persona"].map(_persona)])
    assert p["gender"].value_counts().to_dict() == {
        "Male or other": TABLE1_UK_GENDER["Male"] + TABLE1_UK_GENDER["Other"],
        "Female": TABLE1_UK_GENDER["Female"],
    }
    # A field outside the canonical set is carried under "extra".
    edu = people["persona"].map(lambda x: _persona(x)["extra"]["education_level"]).value_counts()
    assert [int(edu[gen.EDUCATION[c]]) for c in range(1, 6)] == TABLE1_UK_EDU
    age = pd.to_numeric(p["age"])
    assert int(age.isna().sum()) == 1  # the recorded 0
    bands = pd.cut(age, [17, 29, 44, 59, 200]).value_counts().sort_index().tolist()
    want = list(TABLE1_UK_AGE.values())
    assert bands == [want[0] - 1, *want[1:]]  # the blank age was counted in 18-30


def _persona(x: Any) -> dict[str, Any]:
    import json

    return json.loads(x) if isinstance(x, str) else dict(x)


def test_built_answers_equal_the_deposit(built: pd.DataFrame, deposit: pd.DataFrame) -> None:
    uk = deposit[deposit["country"].eq("UK")]
    order = {o: i for i, o in enumerate(gen.WILLING_OPTIONS, start=1)}
    want = pd.DataFrame(
        {
            "pid": "r" + uk.index.astype(str),
            "arm": uk["arm"].astype(int) - 1,
            "willing": uk["vaccine_willingness"].map(order),
            "safety": uk["vaccine_safety"],
        }
    ).set_index("pid")
    w = built.pivot_table(
        index="participant_id", columns="task_num", values="response_num", aggfunc="first"
    )
    w.index = w.index.str.split(":").str[-1]
    arm = built.groupby("participant_id")["condition_num"].first()
    arm.index = arm.index.str.split(":").str[-1]
    w = w.join(arm).loc[want.index]
    assert (w[0].to_numpy() == want["willing"].to_numpy()).all()
    assert (w[1].to_numpy() == want["safety"].to_numpy()).all()
    assert (w["condition_num"].to_numpy() == want["arm"].to_numpy()).all()
