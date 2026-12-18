"""The osf_3gahc_study2 recipe (Kristal, Nicks, Gloor & Hauser, Nature Human Behaviour 2023,
Study 2): a CV for an HR manager or software engineer job, from a man or a woman, with each
job's calendar dates or only its length in years.

The generator renders each arm's job description and CV from the .qsf with the arm's piped
Name, Dates1 and Dates2, and reads each person's arm from the recorded Job and Cond. These tests
stop a hand edit drifting from it and check the paper's numbers:

- from the BUILT rows: the Study 2 regressions of hireability on treatment and applicant
  gender, with and without their interaction (n = 761), and the sample's mean age;
- from the DEPOSIT: the 26 who failed the gender manipulation check, and the intention-to-treat
  p value on all 787 (Supplementary Table 4D's 0.054).

The paper's numbers are transcribed here, not imported from the generator, so a change there
cannot pass silently. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
from scipy import stats

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_3gahc.py"
BUILT = REPO / "data" / "processed" / "osf_3gahc_study2.parquet"
DEPOSIT = REPO / "data" / "raw" / "osf_3gahc" / "CV_Study2_OSF.csv"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_3gahc", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_3gahc"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

# The paper, Study 2 Results: hire ~ treat + gender (male = 1), then with treat x gender.
MAIN = {"treat": (2.13, 0.94), "male": (-1.31, 0.94)}
INTERACTION = {"treat": (3.29, 1.33), "male": (-0.12, 1.35), "treat:male": (-2.34, 1.89)}
N_ANALYSED = 761
AGE_MEAN, AGE_SD = 36.15, 10.68  # "M_age = 36.15, SD_age = 10.68", age = 2020 - birth year
ITT_P = 0.054  # Supplementary Table 4D, baseline model, no exclusions


def _need(path: Path) -> None:
    if not path.exists():
        pytest.skip(f"{path.name} not present")


def ols(y: np.ndarray, cols: dict[str, np.ndarray]) -> dict[str, tuple[float, float, float]]:
    """Coefficient, SE and two-sided p for each column (an intercept is added)."""
    x = np.column_stack([np.ones(len(y)), *cols.values()])
    b, *_ = np.linalg.lstsq(x, y, rcond=None)
    resid = y - x @ b
    dof = len(y) - x.shape[1]
    se = np.sqrt(np.diag(resid @ resid / dof * np.linalg.inv(x.T @ x)))
    p = 2 * stats.t.sf(np.abs(b / se), dof)
    return {k: (b[i + 1], se[i + 1], p[i + 1]) for i, k in enumerate(cols)}


def test_recipe_is_generated() -> None:
    _need(DEPOSIT)
    assert gen.RECIPE.read_text() == gen.render()


def test_coded_file_is_generated() -> None:
    _need(DEPOSIT)
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()
    assert not any("prolific" in c.lower() for c in on_disk.columns)


def test_qsf_is_study2_instrument() -> None:
    """The flow's embedded-data sets are the deposit's, person by person."""
    _need(DEPOSIT)
    assert gen.flow_sets() == gen.FLOW_SETS
    gen.randomised()  # asserts every person's Name, Dates1, Dates2 match their (Job, Cond)


def test_arm_texts() -> None:
    _need(DEPOSIT)
    arms = gen.recipe()["condition"]["arms"]
    assert [a["raw"] for a in arms] == list(range(1, 9))
    assert len({a["text"] for a in arms}) == 8
    for a in arms:
        f, t = a["factors"], a["text"]
        hr = f["job"] == "hr_manager"
        assert t.startswith(
            "Below is a job description for an HR Manager.\nOur client is looking"
            if hr
            else "Below is a job description for a software engineer. Followed by the CV of an "
            "application.\nWe are looking for"
        )
        names = ("Samuel Brown", "Sarah Brown") if hr else ("James Smith", "Jessica Smith")
        name = names[0] if f["applicant_gender"] == "male" else names[1]
        assert f"\n\n{name}\nPassionate " in t, a["raw"]
        assert (
            sum(n in t for n in ("Samuel Brown", "Sarah Brown", "James Smith", "Jessica Smith"))
            == 1
        )
        if hr:
            first = "Experian - Senior HR Business Partner"
            second = "Nottingham University Hospitals NHS Trust - HR Advisor"
        else:
            first = "Lockwood Publishing - Senior Software Engineer"
            second = "Capital One - Software Engineer"
        if f["cv_format"] == "dates":
            assert f"{first}\nJan 2015 - Present.\nNottingham" in t
            assert f"{second}\nJan 2011 - Jan 2015.\nNottingham" in t
            assert "years\nNottingham" not in t
        else:
            assert f"{first}\n6 years\nNottingham" in t
            assert f"{second}\n4 years\nNottingham" in t
            assert "Jan 20" not in t
        assert "${" not in t and "[" not in t and "Contact details" not in t
        assert "─" not in t and "–" not in t and "&amp;" not in t and "\xa0" not in t
        assert "PTA" not in t and "daughter" not in t  # Study 2 has no gap CV
    hr_dates = arms[0]["text"]
    assert (
        "\n- Reducing absence rates (7% to 4%) through a robust absence management policy\n"
        in hr_dates
    )
    assert "training programme - this reduced staff turnover" in hr_dates
    assert hr_dates.endswith(
        "- 8 GCSEs A-C including Maths and English Language at West Bridgford School"
    )
    sw = arms[4]["text"]
    assert "- Proven knowledge of Algorithms & Data Structures." in sw
    assert "- Enterprise architect experience (5 years)\n" in sw
    assert "key to the stack." in sw


def test_outcomes() -> None:
    out = gen.recipe()["outcomes"]
    assert [o["var"] for o in out] == ["hire", "app_age", "app_race"]
    assert out[0]["question"] == (
        "How likely are you to advance this candidate to the next stage in the process?"
    )
    assert out[0]["scale"] == {
        "min": 0, "max": 100, "min_label": "Definitely not", "max_label": "Definitely yes",
    }  # fmt: skip
    assert out[1]["scale"] == {"min": 18, "max": 61, "min_label": "18", "max_label": "Over 60"}
    assert out[2]["question"] == (
        "What ethnicity do you think this applicant is?\n"
        "(1) Asian\n(2) Black\n(3) Mixed\n(4) White\n(5) Other"
    )
    assert out[2]["response_recode"] == {4: 1, 5: 2, 6: 3, 7: 4, 8: 5}
    assert out[2]["scale"]["nominal"] is True


def test_exclusions_and_itt() -> None:
    """26 fail the gender check; on all 787 the treatment p is the supplement's 0.054."""
    _need(DEPOSIT)
    d = gen.randomised()
    assert int(gen.fails_check(d).sum()) == 26
    hire = gen.by_job(d, gen.HIRE_VAR).to_numpy(float)
    treat = d["Cond"].str.endswith("Treat").to_numpy(float)
    male = d["Cond"].str.startswith("Male").to_numpy(float)
    fit = ols(hire, {"treat": treat, "male": male})
    # 0.0548 here: the printed 0.054 is its first three decimals (cut, not rounded), and the
    # coefficient itself (1.82, SE 0.94) is not printed in the article.
    assert ITT_P <= fit["treat"][2] < ITT_P + 0.001
    assert round(fit["treat"][0], 2) == 1.82


def _built() -> pd.DataFrame:
    _need(BUILT)
    rows = pd.read_parquet(BUILT)
    assert len(rows) == 3 * N_ANALYSED and rows["participant_id"].nunique() == N_ANALYSED
    return rows


def test_paper_regressions_from_built_rows() -> None:
    rows = _built()
    hire = rows[rows["task_num"] == 0]
    assert len(hire) == N_ANALYSED
    y = hire["response"].astype(float).to_numpy()
    treat = hire["factors"].map(lambda f: f["cv_format"] == "years").to_numpy(float)
    male = hire["factors"].map(lambda f: f["applicant_gender"] == "male").to_numpy(float)
    main = ols(y, {"treat": treat, "male": male})
    for k, (b, se) in MAIN.items():
        assert round(main[k][0], 2) == b and round(main[k][1], 2) == se, k
    inter = ols(y, {"treat": treat, "male": male, "treat:male": treat * male})
    for k, (b, se) in INTERACTION.items():
        assert round(inter[k][0], 2) == b and round(inter[k][1], 2) == se, k


def test_sample_age_from_built_rows() -> None:
    rows = _built()
    one = rows[rows["task_num"] == 0]
    yob = one["persona"].map(lambda p: json.loads(p)["extra"].get("year_of_birth"))
    age = 2020 - pd.to_numeric(yob, errors="coerce")
    assert age.isna().sum() == 1  # one "Prefer not to answer"
    assert round(age.mean(), 2) == AGE_MEAN and round(age.std(), 2) == AGE_SD


def test_answers_equal_deposit() -> None:
    """Every built answer is the deposit's, person by person (the coded file is the bridge)."""
    rows = _built()
    coded = pd.read_csv(gen.RAW / gen.DATA_FILE)
    want: dict[tuple[str, int], int] = {}
    for _, r in coded.iterrows():
        pid = str(r["pid"])
        want[(pid, 0)] = int(r["hire"])
        want[(pid, 1)] = int(r["app_age"])
        want[(pid, 2)] = gen.recipe()["outcomes"][2]["response_recode"][int(r["app_race"])]
    got = {
        (pid.split(":", 1)[1], int(t)): int(v)
        for pid, t, v in zip(
            rows["participant_id"], rows["task_num"], rows["response"], strict=True
        )
    }
    assert len(got) == len(want)
    assert got == want
