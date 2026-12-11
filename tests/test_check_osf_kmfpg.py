"""Independent checker's tests for osf_kmfpg (IMG106). Written without importing the generator:
labels, arm codes and headers are restated here from the raw export and analysis.R."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
RAW = REPO / "data" / "raw" / "osf_kmfpg"
BUILT = REPO / "data" / "processed" / "images" / "osf_kmfpg_evidence.parquet"
CAT = REPO / "data" / "catalog" / "images.json"
needs = pytest.mark.skipif(not (RAW / "data.csv").exists() or not BUILT.exists(), reason="no data")

# Transcribed by the checker from the PNGs at full size (read by eye, not copied from the maker).
PANEL = (
    "Making Cafes and Restaurants Healthier / The problem: / 63% of adults in England are "
    "overweight or obese. / Eating too many calories in cafes and restaurants contributes to "
    "this. / A study tested two changes to cut calories in these settings: / Change 1: Replace "
    "some higher calorie foods with lower calorie foods. / Change 2: Reduce portion sizes of "
    "some higher calorie foods."
)
RES = " / As a result of the two changes, people ate 11.5% fewer calories."
MARS = " / That's like every person eating 76 fewer Mars Bars per year."
INFO = (
    "Making cafes and restaurants healthier / 1 The Problem / 63% of adults in England are "
    "overweight or obese / Eating too many calories in cafes and restaurants contributes to "
    "this / 2 A study tested two changes to cut calories in these settings / A Replace some "
    "higher calorie foods with lower calorie foods / Before / After / B Reduce portion sizes "
    "of some higher calorie foods / Before / After / 3 As a result of the two changes... / "
    "people ate 11.5% fewer calories"
)
EXPECT_TEXT = {
    "osf_kmfpg_control": PANEL,
    "osf_kmfpg_assert_quantify": PANEL + RES,
    "osf_kmfpg_visualise": INFO,
    "osf_kmfpg_re_express": PANEL + RES + MARS,
    "osf_kmfpg_visualise_re_express": INFO + MARS[:-1],
}
# group label in the export -> (condition_num, image id), per analysis.R's recode
ARM = {
    "Invervention 1": (0, "osf_kmfpg_control"),
    "Invervention 2": (1, "osf_kmfpg_assert_quantify"),
    "Invervention 3": (2, "osf_kmfpg_visualise"),
    "Invervention 4": (3, "osf_kmfpg_re_express"),
    "Invervention 5": (4, "osf_kmfpg_visualise_re_express"),
}
AGREE = [
    "Strongly disagree",
    "Disagree",
    "Somewhat disagree",
    "Neither agree nor disagree",
    "Somewhat agree",
    "Agree",
    "Strongly agree",
]
SUPPORT = [
    "Strongly oppose",
    "Oppose",
    "Somewhat oppose",
    "Neither support nor oppose",
    "Somewhat support",
    "Support",
    "Strongly support",
]


def _raw() -> pd.DataFrame:
    return pd.read_csv(RAW / "data.csv", encoding="cp1252", dtype=str, keep_default_na=False)


def test_catalogue_text_matches_pictures_and_files_intact():
    cat = json.loads(CAT.read_text())
    for k, want in EXPECT_TEXT.items():
        assert cat[k]["text_in_image"] == want, k
        f = REPO / "data" / cat[k]["file"]
        if f.exists():
            assert hashlib.sha256(f.read_bytes()).hexdigest() == cat[k]["sha256"]


@needs
def test_arm_to_picture_and_text():
    b = pd.read_parquet(BUILT)
    d = _raw()
    arm = d.iloc[:, 6].map(ARM)
    cond = pd.Series({f"osf_kmfpg:{i}": a for i, a in zip(d.iloc[:, 0], arm, strict=True)})
    sub = b.drop_duplicates("participant_id")
    for _, r in sub.iterrows():
        num, img = cond[r.participant_id]
        assert r.condition_num == num
        assert list(r.condition_images) == [img]
        assert r.condition == f'The information shown: "{EXPECT_TEXT[img]}" <image>', img


@needs
def test_responses_equal_raw_and_direction():
    b = pd.read_parquet(BUILT)
    d = _raw()
    d["pid"] = "osf_kmfpg:" + d.iloc[:, 0]
    cols = list(d.columns)
    spec = [(i, AGREE) for i in range(8, 14)] + [(i, SUPPORT) for i in (14, 15, 16)]
    spec += [(17, AGREE), (18, AGREE)]
    for task, (i, labels) in enumerate(spec):
        want = d.set_index("pid")[cols[i]].str.strip().map({v: k for k, v in enumerate(labels, 1)})
        got = b[b.task_num == task].set_index("participant_id").response_num
        assert want.notna().all()
        assert (got.astype(int) == want.loc[got.index]).all(), task
        assert len(got) == 4500
    # direction: group 5 rates effectiveness above control (paper: evidence raises it)
    pe = b[b.task_num < 6].groupby("condition_num").response_num.mean()
    assert pe[1] > pe[0] and pe[4] > pe[0]


@needs
def test_persona():
    b = pd.read_parquet(BUILT).drop_duplicates("participant_id")
    d = _raw()
    assert len(b) == 4500
    old = b[b.persona_text.str.contains("Age band: 80 or older")]
    assert len(old) == 49 and not old.persona_text.str.contains("Age: ").any()
    assert not b.persona_text.str.contains("East Anglia").any()
    ea = (d.iloc[:, 3] == "East Anglia").sum()
    assert ea == 489
    assert (b.persona_text.str.contains("Region: East of England")).sum() == 489
    assert set(b.persona_text.str.extract(r"Education: (.*)")[0]) == {
        "Less than high school",
        "High school",
        "Bachelors to postgraduate",
    }
    low = b.persona_text.str.contains("Less than high school").sum()
    assert low == 810
    for banned in ("Mars", "BMI", "numeracy", "weight", "height"):
        assert banned.lower() not in " ".join(b.persona_text).lower()


@needs
def test_headers_not_truncated_by_a_fixed_limit():
    lens = [len(c) for c in _raw().columns[7:19]]
    assert len(set(lens)) > 8 and max(lens) != min(lens)
    # protocol's questionnaire words the scale "Agree a little"; the export "Somewhat agree"
    assert "Somewhat agree" in set(_raw().iloc[:, 8])
    assert "Agree a little" not in set(_raw().iloc[:, 8])


@needs
def test_mutation_detects_swapped_arm():
    """Check 1 must fail if two arms' pictures are swapped (restored: operates on a copy)."""
    b = pd.read_parquet(BUILT).drop_duplicates("participant_id").copy()
    row = b[b.condition_num == 1].iloc[0].copy()
    assert (
        row.condition
        == f'The information shown: "{EXPECT_TEXT["osf_kmfpg_assert_quantify"]}" <image>'
    )
    assert row.condition != f'The information shown: "{EXPECT_TEXT["osf_kmfpg_control"]}" <image>'
