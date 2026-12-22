"""The 5VJI8X recipe (Bolet, Gomm & Green, Environmental Politics 2026): populist anti-climate
frames, with or without a subsidies counter-frame, and support for net zero (UK).

The generator reads each person's arm from the deposit's `vignette` and the texts from the
appendix's questionnaire (A.12), which the first author sent as the exact wording. These tests
stop a hand edit drifting from it, check every text against A.12 word-for-word, and reproduce
the appendix's own numbers: A.9's per-arm outcome shares and persona means, and A.2's OLS
treatment coefficients with controls. The published numbers are transcribed here, not imported
from the generator. Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_5VJI8X.py"
RAW_DIR = REPO / "data" / "raw" / "5VJI8X"
BUILT = REPO / "data" / "processed" / "5VJI8X.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_5VJI8X", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_5VJI8X"] = mod
    spec.loader.exec_module(mod)
    return mod


gen = _gen()

ARM_NAMES = {
    1: "Control",
    2: "Socio-Cultural",
    3: "Economic",
    4: "Subsidies",
    5: "Socio-Cult. & Subs.",
    6: "Econ & Subs.",
}


def test_recipe_is_generated() -> None:
    assert gen.RECIPE.read_text() == gen.render()


def test_arms_follow_the_six_cells() -> None:
    arms = {a["raw"]: a for a in gen.recipe()["condition"]["arms"]}
    assert sorted(arms) == list(range(1, 7))
    assert [arms[k]["condition_num"] for k in range(1, 7)] == list(range(6))
    assert arms[1]["text"] == ""
    assert arms[4]["text"].startswith("Some say that “there will be subsidies")
    for k in (5, 6):
        assert arms[k]["text"].count("Others say that “there will be subsidies") == 1
    assert "woke" in arms[2]["text"] and "woke" in arms[5]["text"]
    assert "energy costs" in arms[3]["text"] and "energy costs" in arms[6]["text"]
    assert all("subsidies" not in arms[k]["text"] for k in (1, 2, 3))


def test_nothing_states_an_order_or_a_debrief() -> None:
    text = gen.render().lower()
    for phrase in ("next page", "previous", "sports report", "attention", "first question"):
        cond = " ".join(a["text"] for a in gen.recipe()["condition"]["arms"]).lower()
        assert phrase not in cond and phrase not in gen.SHARED.lower(), phrase
    assert "randomise the order" not in text


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip()


@pytest.fixture(scope="module")
def appendix() -> str:
    docx = RAW_DIR / "Appendix_final.docx"
    if not docx.exists() or not shutil.which("textutil"):
        pytest.skip("appendix not fetched, or no textutil")
    out = subprocess.run(
        ["textutil", "-convert", "txt", "-stdout", str(docx)],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    a12 = out[out.rindex("A.12 Questionnaire") : out.rindex("A.13 Consent and debriefing forms")]
    return _norm(a12)


def test_texts_are_a12_word_for_word(appendix: str) -> None:
    r = gen.recipe()
    paragraphs = r["condition"]["shared_context"].split("\n\n")
    for a in r["condition"]["arms"]:
        paragraphs += [p for p in a["text"].split("\n\n") if p]
    for o in r["outcomes"]:
        paragraphs += o["question"].replace("\n\n", "\n").split("\n")
        for key in ("min_label", "mid_label", "max_label"):
            if key in o["scale"] and o["scale"][key] not in ("No", "Yes"):
                paragraphs.append(o["scale"][key])
    for p in paragraphs:
        assert _norm(p).lower() in appendix.lower(), p
    # The control-plus-counter arm's "Some say" is A.12's own.
    assert _norm(gen.COUNTER_ALONE) in appendix


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    if not (RAW_DIR / gen.DATA).exists():
        pytest.skip("5VJI8X not fetched")
    df, _ = gen.raw()
    return df


def test_coded_file_is_generated(deposit: pd.DataFrame) -> None:
    import pyreadstat

    sav = RAW_DIR / gen.DATA_FILE
    if not sav.exists():
        pytest.skip("coded file not written")
    on_disk, meta = pyreadstat.read_sav(str(sav))
    fresh = gen.prep()
    assert list(on_disk.columns) == list(fresh.columns)
    for c in fresh.columns.drop("pid"):
        assert np.allclose(on_disk[c].astype(float), fresh[c].astype(float), equal_nan=True), c
    assert (on_disk["pid"] == fresh["pid"]).all()
    assert meta.variable_value_labels["party_id"][9] == "None"


def test_arm_sizes_and_balance_table_outcomes(deposit: pd.DataFrame) -> None:
    """A.9: N per arm, and the outcome shares per arm (in percent)."""
    v = deposit["vignette"]
    assert v.value_counts().sort_index().tolist() == [704, 719, 707, 719, 721, 712]
    out = gen.outcomes_frame()
    pct = lambda s: [round(x, 1) for x in (s.groupby(v).mean() * 100).tolist()]  # noqa: E731
    # NZ Opinion, A.9 rows "Strongly disagree" ... "Strongly agree": codes 1 ... 5.
    nz = pd.to_numeric(out["cc_pol_pos"])
    a9_nz = {
        1: [4.6, 5.6, 5.8, 5.1, 5.6, 5.1],
        2: [7.3, 9.4, 10.8, 10.3, 10.1, 10.6],
        3: [20.3, 24.1, 24.1, 20.6, 23.1, 25.8],
        4: [45.6, 44.6, 42.0, 44.4, 43.4, 41.1],
        5: [22.1, 16.3, 17.4, 19.7, 17.8, 17.4],
    }
    for code, shares in a9_nz.items():
        assert pct(nz.eq(code).where(nz.notna())) == shares, code
    ref = pd.to_numeric(out["cc_act_ref"])
    assert pct(ref) == [80.9, 76.6, 72.1, 73.6, 75.5, 70.8]
    sign = pd.to_numeric(out["petition_sign"])
    assert pct(sign) == [25.2, 29.6, 32.4, 29.9, 30.2, 34.8]
    party = pd.to_numeric(out["cc_act_party"])
    assert pct(party) == [77.4, 75.8, 72.3, 75.2, 73.9, 72.8]


def test_persona_reconstruction_matches_a9(deposit: pd.DataFrame) -> None:
    """Age, income and interest are rebuilt from z-scores; A.9's means and SDs pin them."""
    gen.check_persona()
    v = deposit["vignette"]
    p = gen.persona()
    assert gen._per_arm(p["age"], v) == [
        (47.05, 17.32), (46.56, 17.25), (46.90, 17.96), (47.41, 17.55), (47.37, 17.39),
        (47.52, 17.52),
    ]  # fmt: skip
    assert gen._per_arm(p["income"], v) == [
        (4.48, 2.31), (4.39, 2.22), (4.45, 2.27), (4.50, 2.27), (4.38, 2.20), (4.49, 2.34),
    ]  # fmt: skip
    # A.9 Education, Control column: No secondary 5.1, A-Levels 31.4, Vocational 20.3,
    # Bachelor's 30.0, Master's 13.2 (percent).
    edu = p.loc[v.eq(1), "education"].value_counts(normalize=True).sort_index() * 100
    assert [round(x, 1) for x in edu] == [5.1, 31.4, 20.3, 30.0, 13.2]
    # A.9 Urbanity, Control column: Rural 40.3, Suburb 35.1, Urban 24.6.
    urb = p.loc[v.eq(1), "urban_rural"].value_counts(normalize=True).sort_index() * 100
    assert [round(x, 1) for x in urb] == [40.3, 35.1, 24.6]


def test_a2_ols_coefficients(deposit: pd.DataFrame) -> None:
    """A.2: OLS with controls; treatment coefficients against Control, to four decimals."""
    ctrl = ["populism", "conservatism", "lr", "polint", "satisfaction", "trustmp", "gender",
            "age", "educ", "inc", "hhmembers"]  # fmt: skip
    a2 = {
        "cc_pol_pos": [-0.0344, -0.0457, -0.0196, -0.0364, -0.0342],
        "cc_act_ref": [-0.0310, -0.0717, -0.0536, -0.0470, -0.0706],
        "petition": [-0.0461, -0.0582, -0.0491, -0.0306, -0.0686],
    }
    for y, want in a2.items():
        d = deposit.copy()
        d["y"] = pd.to_numeric(d[y])
        if y == "cc_pol_pos":
            d["y"] = (d["y"] - 1) / 4
        d = d.dropna(subset=["y", *ctrl])
        cols = [np.ones(len(d))]
        cols += [(d["vignette"] == k).astype(float).to_numpy() for k in range(2, 7)]
        cols += [d[c].astype(float).to_numpy() for c in ctrl]
        b = np.linalg.lstsq(np.column_stack(cols), d["y"].to_numpy(), rcond=None)[0]
        assert [round(x, 4) for x in b[1:6]] == want, y


def test_built_rows_equal_the_coded_answers(deposit: pd.DataFrame) -> None:
    if not BUILT.exists():
        pytest.skip("5VJI8X not built")
    b = pd.read_parquet(BUILT)
    fresh = gen.prep()
    pid = "5VJI8X:" + fresh["pid"]
    arm = dict(zip(pid, fresh["vignette"].astype(int) - 1, strict=True))
    assert (b["participant_id"].map(arm) == b["condition_num"]).all()
    names = [o["var"] for o in gen.recipe()["outcomes"]]
    for t, var in enumerate(names):
        want = dict(zip(pid, fresh[var], strict=True))
        got = b[b["task_num"] == t]
        assert len(got) == int(fresh[var].notna().sum()), var
        assert (got["response_num"].astype(int) == got["participant_id"].map(want)).all(), var
    assert b["participant_id"].nunique() == 3999 and len(b) == 29226
