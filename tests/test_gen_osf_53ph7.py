"""The osf_53ph7 recipe (Schilke & Reimann, OSF 53ph7): a job applicant's letter with or without
a note that generative AI prepared it, read after writing a letter with or without Gen AI.

The generator reads each person's arm from GenAIused x Disclosure and the texts from the fielded
Qualtrics print. These tests stop a hand edit drifting from it and check the authors' own
numbers, transcribed from their Stata log on OSF (main.log):

- from the DEPOSIT and from the BUILT rows: the trust index (Trust_1-3 and reversed Trust_4) by
  cell and by disclosure, the disclosure F, and Cronbach's alpha;
- from the BUILT rows: the log's persona counts and every answer equal to the deposit's.

The log's numbers are written out here, not imported from the generator. Tests needing the
gitignored deposit or build skip on a fresh clone.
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

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_53ph7.py"
BUILT = REPO / "data" / "processed" / "osf_53ph7.parquet"
DEPOSIT = REPO / "data" / "raw" / "osf_53ph7" / "data.csv"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_53ph7", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_53ph7"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

# main.log, "tabulate Disclosure GenAIused, summarize(trust)": (Disclosure, GenAIused) -> mean, n.
LOG_CELLS = {
    (0, 0): (4.402027, 74),
    (0, 1): (4.3066038, 106),
    (1, 0): (3.1394737, 95),
    (1, 1): (3.1588235, 85),
}
LOG_DISCLOSURE = {0: 4.3458333, 1: 3.1486111}  # "tabulate Disclosure, summarize(trust)"
LOG_F = 99.64  # "anova trust Disclosure"
LOG_ALPHA = 0.7979  # "alpha ..., std": test scale
LOG_FEMALE = 219
LOG_EDUCATION = [1, 36, 90, 140, 93]
LOG_INCOME = [17, 20, 23, 29, 37, 41, 31, 27, 14, 15, 100]


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_coded_file_is_generated() -> None:
    if not DEPOSIT.exists():
        pytest.skip("osf_53ph7 not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def test_arm_texts() -> None:
    cond = gen.recipe()["condition"]
    assert cond["shared_context"].startswith("To get started, please spend 8 minutes")
    assert cond["shared_context"].endswith("Next, write your motivation letter.")
    arms = {a["raw"]: a for a in cond["arms"]}
    assert sorted(arms) == [1, 2, 3, 4] and len({a["text"] for a in arms.values()}) == 4
    disclosure = (
        "This letter was prepared and processed by ChatGTP, generative artificial intelligence."
    )
    for a in arms.values():
        f, t = a["factors"], a["text"]
        assert (f["ai_use"] == "instructed") == ("please use a free Gen AI" in t)
        assert (f["disclosure"] == "disclosed") == t.endswith(disclosure)
        assert (f["disclosure"] == "none") == t.endswith("when the 15 seconds have expired.")
        assert "Vacaville, California 94032" in t and "Sincerely,\nTyler Jamison" in t
        # Source wording kept, typos included.
        assert "With a twelve years of experience" in t and "the restaurants's commitment" in t
        assert "a restaurant your hometown." in t
        assert "Instructions" not in t and "Your Task" not in t


def test_outcome_wordings() -> None:
    out = gen.recipe()["outcomes"]
    assert [o["var"] for o in out] == ["Trust_1", "Trust_2", "Trust_3", "Trust_4"]
    assert out[0]["question"].endswith("in the job applicant:\nI trust Tyler.")
    assert out[3]["question"].endswith(
        "If I had my way, I wouldn't let Tyler have any influence over issues that are "
        "important to me."
    )
    for o in out:
        assert o["scale"] == {
            "min": 1, "max": 7, "min_label": "Strongly disagree", "max_label": "Strongly agree",
            "mid_label": "Neither agree nor disagree",
        }  # fmt: skip


# --- the authors' numbers ---------------------------------------------------------------------
def _index(t: pd.DataFrame) -> pd.Series:
    return (t["Trust_1"] + t["Trust_2"] + t["Trust_3"] + (8 - t["Trust_4"])) / 4


def _check_log(t: pd.DataFrame, disclosure: pd.Series, ai: pd.Series) -> None:
    trust = _index(t)
    for (disc, use), (mean, n) in LOG_CELLS.items():
        cell = trust[disclosure.eq(disc) & ai.eq(use)]
        assert len(cell) == n and round(float(cell.mean()), 6) == round(mean, 6)
    for disc, mean in LOG_DISCLOSURE.items():
        assert round(float(trust[disclosure.eq(disc)].mean()), 6) == round(mean, 6)
    grand = trust.mean()
    between = sum(len(g) * (g.mean() - grand) ** 2 for _, g in trust.groupby(disclosure))
    within = sum(((g - g.mean()) ** 2).sum() for _, g in trust.groupby(disclosure))
    assert round(between / (within / (len(trust) - 2)), 2) == LOG_F
    items = pd.concat([t["Trust_1"], t["Trust_2"], t["Trust_3"], 8 - t["Trust_4"]], axis=1)
    r = np.corrcoef(items.to_numpy(float).T)
    rbar = (r.sum() - 4) / 12
    assert round(4 * rbar / (1 + 3 * rbar), 4) == LOG_ALPHA


def test_log_from_the_deposit() -> None:
    if not DEPOSIT.exists():
        pytest.skip("osf_53ph7 not fetched")
    d = gen.raw()
    _check_log(d, d["Disclosure"], d["GenAIused"])


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_53ph7 not built")
    return pd.read_parquet(BUILT)


def _wide(built: pd.DataFrame) -> pd.DataFrame:
    w = built.pivot_table(
        index="participant_id", columns="task_num", values="response_num", aggfunc="first"
    )
    w.columns = [f"Trust_{c + 1}" for c in w.columns]
    arm = built.groupby("participant_id")["condition_num"].first()
    w = w.join(arm)
    w.index = w.index.str.split(":").str[-1]
    return w


def test_log_from_the_built_rows(built: pd.DataFrame) -> None:
    assert len(built) == 4 * 360 and built["participant_id"].nunique() == 360
    w = _wide(built)
    disclosure = w["condition_num"].isin([1, 3]).astype(int)
    ai = w["condition_num"].isin([2, 3]).astype(int)
    _check_log(w, disclosure, ai)


def test_built_answers_equal_the_deposit(built: pd.DataFrame) -> None:
    if not DEPOSIT.exists():
        pytest.skip("osf_53ph7 not fetched")
    d = gen.raw().set_index("ResponseId")
    w = _wide(built).loc[d.index]
    for c in ("Trust_1", "Trust_2", "Trust_3", "Trust_4"):
        assert (w[c].to_numpy() == d[c].to_numpy()).all(), c
    want = 2 * d["GenAIused"] + d["Disclosure"]
    assert (w["condition_num"].to_numpy() == want.to_numpy()).all()


def test_built_persona_equals_the_log(built: pd.DataFrame) -> None:
    people = built.drop_duplicates("participant_id")
    p = pd.json_normalize(
        [json.loads(x) if isinstance(x, str) else dict(x) for x in people["persona"]]
    )
    assert int(p["sex"].eq("Female").sum()) == LOG_FEMALE
    assert int(p["age"].isna().sum()) == 1  # the one typed 6
    assert int(p["income"].isna().sum()) == 6  # "Refuse to answer"
    assert p["income"].value_counts().sum() == sum(LOG_INCOME)
    assert int(p["income"].eq("$100,000 or more").sum()) == LOG_INCOME[-1]
    edu = p["education"].value_counts().to_dict()
    assert edu["Less than high school"] == LOG_EDUCATION[0]
    assert edu["High school"] == LOG_EDUCATION[1]
    assert edu["Some college to associate"] == LOG_EDUCATION[2]
    assert edu["Some college to bachelors (not further distinguished)"] == LOG_EDUCATION[3]
    assert edu["Bachelors to postgraduate"] == LOG_EDUCATION[4]
    # main.log "tab Race_1, missing": 250 ticked White; the other 110 ticked only non-White boxes.
    eth = p["ethnicity"].value_counts().to_dict()
    assert eth == {
        "White": 232,
        "Not White (not further distinguished)": 110,
        "White and another group (not further distinguished)": 18,
    }
