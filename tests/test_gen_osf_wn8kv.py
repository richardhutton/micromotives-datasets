"""The osf_wn8kv recipe (Yeung, Mak et al., CUHK): a self-care message about mindfulness, gain
or non-loss framed, about physical or mental health; UK adults rate it and say whether they
will listen to a mindfulness recording now.

The generator reads each person's arm from the authors' Framing and Theme (checked against the
Qualtrics randomiser where the export has it) and the texts from the UK qsf. These tests stop a
hand edit drifting from it and check, from the BUILT rows, the one UK result the authors print:

- their knitted analysis's logistic model of the listening choice on the UK sample,
  glm(Mindful_YesNo ~ Framing + Theme + scale(prior_selfcare) + scale(lockwood_reg_focus) +
  Framing:scale(lockwood_reg_focus)), refitted from the built rows (frame, theme, answer) plus
  the deposit's 64 combined-arm people, who are not built: every coefficient and standard error
  to the five printed decimals, and both deviances.

The printed numbers are transcribed here, not imported from the generator. Tests needing the
gitignored deposit or build skip on a fresh clone.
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
GEN = REPO / "scripts" / "gen_osf_wn8kv.py"
BUILT = REPO / "data" / "processed" / "osf_wn8kv.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_wn8kv", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_wn8kv"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

# The authors' output, mindfulyesno_theme_frame_lockwoodlong_uk: (estimate, std. error).
# Order: intercept, FramingNonloss, ThemeMental, ThemePhysical, scale(prior_selfcare),
# scale(lockwood_reg_focus), FramingNonloss:scale(lockwood_reg_focus).
PRINTED = [
    (1.98359, 0.43742),
    (0.34198, 0.38983),
    (-0.24003, 0.52459),
    (-0.47124, 0.50649),
    (0.37133, 0.19761),
    (0.04140, 0.27191),
    (-0.09773, 0.39696),
]
NULL_DEVIANCE, RESIDUAL_DEVIANCE = 185.85, 180.13


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_coded_file_is_generated() -> None:
    if not (gen.RAW / gen.DATA).exists():
        pytest.skip("osf_wn8kv not fetched")
    on_disk = pd.read_csv(gen.RAW / gen.DATA_FILE)
    fresh = gen.prep()
    fresh.to_csv(tmp := gen.RAW / ".fresh.csv", index=False)
    try:
        assert on_disk.equals(pd.read_csv(tmp))
    finally:
        tmp.unlink()


def test_arm_texts() -> None:
    cond = gen.recipe()["condition"]
    assert "shared_context" not in cond
    arms = {(a["factors"]["frame"], a["factors"]["theme"]): a["text"] for a in cond["arms"]}
    assert len(arms) == 4 and len(set(arms.values())) == 4
    heads = {k: t.split("\n", 1)[0] for k, t in arms.items()}
    assert heads == {
        ("gain", "physical health"): "Taking Care of Yourself Can Boost Physical Health",
        ("gain", "mental health"): "Taking Care of Yourself Can Boost Mental Health",
        ("nonloss", "physical health"): "Taking Care of Yourself Can Prevent Physical Ailments",
        ("nonloss", "mental health"): "Taking Care of Yourself Can Prevent Psychological Distress",
    }
    for text in arms.values():
        assert "press Next" not in text and "following section" not in text
        assert "\nReference\n" in text and "Kabat-Zinn" in text
        assert "and Mental Health" not in text and "and Physical Health" not in text
        assert not any(c in text for c in "’‘“”–—\xa0")
    # The source's own slip is kept: the non-loss physical text says "for mental health".
    assert "practising mindfulness for mental health." in arms[("nonloss", "physical health")]
    assert "Gross et al., 2011" in arms[("gain", "physical health")]
    assert "Creswell et al., 2019" in arms[("gain", "mental health")]


def test_outcomes() -> None:
    outs = gen.recipe()["outcomes"]
    assert [o["task_num"] for o in outs] == list(range(16))
    assert all(o["scale"]["min"] == 1 and o["scale"]["max"] == 7 for o in outs[:15])
    assert outs[15]["var"] == "listen" and outs[15]["scale"]["min_label"] == "No"
    assert (outs[15]["scale"]["min"], outs[15]["scale"]["max"]) == (0, 1)
    assert outs[2]["question"].endswith(
        "were you... Attempting to analyze the issues in the message"
    )
    for o in outs:
        assert "[" not in o["question"]
        assert "selfcare" not in o["var"] and "reactance" not in o["var"]


@pytest.fixture(scope="module")
def built() -> pd.DataFrame:
    if not BUILT.exists():
        pytest.skip("osf_wn8kv not built")
    b = pd.read_parquet(BUILT)
    f = pd.json_normalize(b["factors"].tolist())
    return b.assign(frame=f["frame"].to_numpy(), theme=f["theme"].to_numpy())


def test_cells_and_no_combined_arm(built: pd.DataFrame) -> None:
    people = built.drop_duplicates("participant_id")
    assert len(people) == 167 and len(built) == 167 * 16
    n = people.groupby(["frame", "theme"]).size().to_dict()
    assert n == {
        ("gain", "mental health"): 37,
        ("gain", "physical health"): 41,
        ("nonloss", "mental health"): 46,
        ("nonloss", "physical health"): 43,
    }


def _logit(x: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray, float, float]:
    """Maximum-likelihood logistic regression by IRLS, as R's glm(family = binomial)."""
    b = np.zeros(x.shape[1])
    for _ in range(100):
        p = 1 / (1 + np.exp(-x @ b))
        step = np.linalg.solve(x.T @ (x * (p * (1 - p))[:, None]), x.T @ (y - p))
        b = b + step
        if np.abs(step).max() < 1e-12:
            break
    p = 1 / (1 + np.exp(-x @ b))
    se = np.sqrt(np.diag(np.linalg.inv(x.T @ (x * (p * (1 - p))[:, None]))))
    dev = -2 * float(np.sum(y * np.log(p) + (1 - y) * np.log(1 - p)))
    m = y.mean()
    null = -2 * float(np.sum(y * np.log(m) + (1 - y) * np.log(1 - m)))
    return b, se, null, dev


def test_authors_uk_logistic_model(built: pd.DataFrame) -> None:
    if not (gen.RAW / gen.DATA).exists():
        pytest.skip("osf_wn8kv not fetched")
    u = gen.uk().set_index("pid")
    # The built people: frame, theme and the listening answer from the BUILT rows.
    ours = built[built["task_num"] == 15].copy()
    ours["pid"] = ours["participant_id"].str.split(":").str[-1]
    assert ours["pid"].is_unique and set(ours["pid"]) <= set(u.index)
    ours = pd.DataFrame(
        {
            "Framing": ours["frame"].map({"gain": "Gain", "nonloss": "Nonloss"}).to_numpy(),
            "Theme": ours["theme"]
            .map({"physical health": "Physical", "mental health": "Mental"})
            .to_numpy(),
            "y": ours["response_num"].astype(float).to_numpy(),
        },
        index=ours["pid"].to_numpy(),
    )
    # The 64 combined-arm people, who are not built, from the deposit.
    combined = u[u["Theme"] == "Combined"]
    assert len(combined) == 64
    rest = pd.DataFrame(
        {"Framing": combined["Framing"], "Theme": "Combined", "y": combined["Mindful_YesNo"]},
        index=combined.index,
    )
    df = pd.concat([ours, rest])
    assert len(df) == 231 and df.index.is_unique
    df = df.join(u[["prior_selfcare", "lockwood_reg_focus"]])

    def z(s: pd.Series) -> np.ndarray:
        v = s.astype(float)
        return ((v - v.mean()) / v.std()).to_numpy()

    nonloss = (df["Framing"] == "Nonloss").astype(float).to_numpy()
    lw = z(df["lockwood_reg_focus"])
    x = np.column_stack(
        [
            np.ones(len(df)),
            nonloss,
            (df["Theme"] == "Mental").astype(float),
            (df["Theme"] == "Physical").astype(float),
            z(df["prior_selfcare"]),
            lw,
            nonloss * lw,
        ]
    )
    b, se, null, dev = _logit(x, df["y"].astype(float).to_numpy())
    for i, (est, err) in enumerate(PRINTED):
        assert round(float(b[i]), 5) == est, i
        assert round(float(se[i]), 5) == err, i
    assert (round(null, 2), round(dev, 2)) == (NULL_DEVIANCE, RESIDUAL_DEVIANCE)
