"""The osf_p6xjs recipe (short user corrections on COVID-19 misinformation posts, UK) and its
checks.

- the recipe, derived data file and image-catalogue entries are what the generator writes;
- each arm's picture is the one uk.sav's loop labels name for its post and version, and its
  words carry a comment exactly when the version has one, a link exactly when it has one;
- every built row is a person's own answer, read here from uk.sav independently of the
  generator, under the arm whose block holds that person's answers;
- the answer key, written out here from the authors' rendered models (Data/Models.html,
  h1a_uk and h1b_uk), reproduced to three decimals from the BUILT rows.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_p6xjs.py"
RAW = REPO / "data" / "raw" / "osf_p6xjs"
SAV = RAW / "uk.sav"
RECIPE = REPO / "recipes" / "images" / "osf_p6xjs_posts.yaml"
BUILT = REPO / "data" / "processed" / "images" / "osf_p6xjs_posts.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_p6xjs", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not SAV.exists(), reason="osf_p6xjs not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and SAV.exists()), reason="osf_p6xjs not built"
)

# Written out here, not taken from the generator. uk.sav prefix -> (picture file stem per
# version, or one stem for all; the post's factor name).
VERSIONED = {
    "A1": "false_masks_co2",
    "A2": "false_mrna_dna",
    "A3": "false_not_airborne",
    "A4": "false_pcr_tests",
}
SHARED = {
    "A10": ("1_uncorrected", "false_legionnaires_mask"),
    "A11": ("2_uncorrected", "false_vaccine_operating_system"),
    "A7": ("1_real", "true_hospital_admissions"),
    "A8": ("2_real", "true_south_africa_variant"),
    "A9": ("3_real", "true_vaccine_trials"),
}
VERSION = {"control": "none", "nolink": "user_comment", "link": "user_comment_with_link"}

# Data/Models.html, h1a_uk and h1b_uk (summ(..., digits = 3)): Est. of each fixed effect.
H1A_UK = {
    "(Intercept)": 0.865,
    "correction": -0.010,
    "link": -0.071,
    "post2": -0.304,
    "post3": -0.078,
    "post4": 0.226,
}
H1B_UK = {
    "(Intercept)": 0.492,
    "correction": -0.009,
    "link": -0.041,
    "post2": -0.083,
    "post3": -0.006,
    "post4": -0.015,
}


@pytest.fixture(scope="module")
def deposit() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(SAV))
    df = df[(df["consent"] == 1) & df["debrief_1"].notna()].copy()
    blocks = {}
    for arm in VERSION:
        cols = [c for c in df.columns if c.startswith("A") and c.endswith(f"_{arm}")]
        blocks[arm] = df[cols].notna().sum(axis=1)
    b = pd.DataFrame(blocks)
    df["arm"] = b.idxmax(axis=1)
    assert ((b > 0).sum(axis=1) == 1).all()
    return df.set_index("ResponseId")


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    d = pd.read_parquet(BUILT)
    d["rid"] = d["participant_id"].str.split(":").str[-1]
    d["post"] = d["factors"].map(lambda f: f["post"])
    d["correction"] = d["factors"].map(lambda f: f["correction"])
    d["image"] = d["condition_images"].map(lambda ids: ids[-1].removeprefix("osf_p6xjs_"))
    return d


@needs_raw
def test_generator_reproduces_recipe_data_and_catalogue() -> None:
    for p, text in gen.outputs().items():
        assert p.read_text() == text, p
    assert gen.catalogue_matches()


@needs_raw
def test_each_arm_is_its_posts_picture_and_words() -> None:
    arms = load(RECIPE).condition.arms
    assert len(arms) == 17
    seen = set()
    for arm in arms:
        (image,) = arm.images
        stem = image.removeprefix("osf_p6xjs_")
        seen.add(stem)
        post, version = arm.factors["post"], arm.factors["correction"]
        if post in VERSIONED.values():
            k = next(p for p, n in VERSIONED.items() if n == post)[1:]
            arm_name = next(a for a, v in VERSION.items() if v == version)
            assert stem == f"{k}_{arm_name}2_uk"
        else:
            assert version == "none"
            assert (stem, post) in SHARED.values()
        assert arm.text.count("<image>") == 1 and arm.text.endswith("<image>")
        assert ("a comment from another user" in arm.text) == (version != "none")
        assert ("link preview" in arm.text) == (version == "user_comment_with_link")
        assert ("https://www.bbc.co.uk" in arm.text or "https://www.reuters.com" in arm.text) == (
            version == "user_comment_with_link"
        )
    assert len(seen) == 17
    # one picture file per catalogued stem, all present in the deposit
    for stem in seen:
        assert (RAW / "Materials" / "UK" / f"{stem}.png").exists()


@needs_raw
def test_the_loop_labels_name_the_same_pictures() -> None:
    import pyreadstat

    _, meta = pyreadstat.read_sav(str(SAV), metadataonly=True)
    labels = meta.column_names_to_labels
    for prefix in VERSIONED:
        k = prefix[1:]
        assert labels[f"{prefix}_dv_share_control"].startswith(f"{k}_control_uk - ")
        assert labels[f"{prefix}_dv_share_nolink"].startswith(f"{k}_nolink - ")
        assert labels[f"{prefix}_dv_share_link"].startswith(f"{k}_link - ")
    for prefix, (stem, _) in SHARED.items():
        for arm in VERSION:
            assert labels[f"{prefix}_dv_accurate_{arm}"].startswith(f"{stem} - ")


@needs_built
def test_rows_are_each_persons_own_answers(rows: pd.DataFrame, deposit: pd.DataFrame) -> None:
    assert len(rows) == 18000 and rows["rid"].nunique() == 1000
    assert set(rows["rid"]) == set(deposit.index)
    assert (rows.groupby("rid").size() == 18).all()
    name_to_prefix = {
        **{n: p for p, n in VERSIONED.items()},
        **{n: p for p, (_, n) in SHARED.items()},
    }
    dv = {0: "accurate", 1: "share"}
    for r in rows.itertuples():
        arm = deposit.at[r.rid, "arm"]
        prefix = name_to_prefix[r.post]
        if r.post in VERSIONED.values():
            assert r.correction == VERSION[arm]
            assert r.image == f"{prefix[1:]}_{arm}2_uk"
        raw = deposit.at[r.rid, f"{prefix}_dv_{dv[r.task_num]}_{arm}"]
        assert r.response_num == raw + 1, (r.rid, r.post, r.task_num)


@needs_built
def test_persona_non_answers_left_absent(rows: pd.DataFrame, deposit: pd.DataFrame) -> None:
    p = rows.drop_duplicates("rid").set_index("rid")["persona"].map(json.loads)
    g = p.map(lambda x: x["gender"])
    assert set(g.dropna()) == {"Male", "Female"}
    assert g.isna().sum() == (deposit["gender"] == 98).sum()
    inc = p.map(lambda x: x["income"])
    assert inc.isna().sum() == deposit["income"].isin([98, 99]).sum()
    assert not inc.dropna().str.contains("know|Prefer").any()
    ide = p.map(lambda x: x["ideology"])
    assert ide.isna().sum() == (deposit["ideology"] == 99).sum()
    lon = p[deposit.loc[p.index, "region"] == 12].map(lambda x: x["region"])
    assert set(lon) == {"London"}
    band = p.map(lambda x: x["extra"]["age_band"])
    assert set(band) == {"18-24", "25-34", "35-44", "45-55", "Over 55"}


def _ols(y: np.ndarray, x: np.ndarray) -> np.ndarray:
    beta, *_ = np.linalg.lstsq(x, y, rcond=None)
    return np.asarray(beta)


@needs_built
def test_answer_key_h1a_h1b_uk(rows: pd.DataFrame) -> None:
    """lmer(DV ~ condition + post + (1|ResponseId)) on the four corrected false posts. Every
    person answers all four, so the fixed effects are OLS's; the 0-3 coding is restored."""
    d = rows[rows["post"].isin(VERSIONED.values())].copy()
    assert len(d) == 8000
    arm = d.groupby("rid")["correction"].transform("first")
    order = list(VERSIONED.values())
    for task, key in ((0, H1A_UK), (1, H1B_UK)):
        s = d[d["task_num"] == task]
        a = arm.loc[s.index]
        k = s["post"].map(order.index)
        x = np.column_stack(
            [
                np.ones(len(s)),
                (a == "user_comment").to_numpy(float),
                (a == "user_comment_with_link").to_numpy(float),
                (k == 1).to_numpy(float),
                (k == 2).to_numpy(float),
                (k == 3).to_numpy(float),
            ]
        )
        assert len(s) == 4000
        beta = _ols(s["response_num"].to_numpy(float) - 1, x)
        got = [round(float(b), 3) for b in beta]
        assert got == list(key.values()), (task, got)
