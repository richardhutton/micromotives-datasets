"""The manylabs2 recipes (Many Labs 2, Slate 2: Tversky & Kahneman's drive-to-save and
Hsee's less-is-better) and their answer key.

The generator reads every wording from each English site's own fielded .qsf, each person's
version from the data file their row came from, and the arm from which answer column is
filled; these tests stop a hand edit drifting from it and check the facts the rows rest on:

- the recipes and the derived files are what the generator writes;
- every version's wording, choices and codes agree with the recipe, and the standard
  version's parse is the hand transcription;
- every built row's condition is its own site version's wording for its own arm;
- per site and arm, the built answers are the authors' own cleaned analysis file
  (OSFdata.zip, Global CLEAN_CASE), with hsee's 0 answers the one stated difference;
- the built English rows, together with the non-English answers the recipes leave out,
  reproduce the published global results (Global RESULTS.csv, KeyTable Tversky.1 and
  Hsee.1): the Ns, the cell counts and means, Fisher's conditional odds ratio and the
  Welch t. Swapping the arms breaks them.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import io
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest
from scipy import stats

from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_manylabs2.py"
BUILT = REPO / "data" / "processed"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_manylabs2", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
EFFECTS = list(gen.EFFECTS)
needs_raw = pytest.mark.skipif(
    not (gen.DATA_S2.exists() and gen.QSF_ZIP.exists()), reason="manylabs2 deposit not fetched"
)


def _built_path(effect: str) -> Path:
    return BUILT / f"manylabs2_{effect}.parquet"


def needs_built(effect: str) -> Any:
    return pytest.mark.skipif(
        not (_built_path(effect).exists() and gen.DATA_S2.exists() and gen.OSF_ZIP.exists()),
        reason=f"manylabs2_{effect} not built",
    )


def _built(effect: str) -> pd.DataFrame:
    """Built rows joined to the derived file's site and arm (by participant)."""
    built = pd.read_parquet(_built_path(effect))
    coded = pd.read_csv(gen.RAW / gen.data_file(effect))
    pid = built["participant_id"].str.removeprefix("manylabs2:")
    site = dict(zip(coded["pid"], coded["site"], strict=True))
    return built.assign(pid=pid, site=pid.map(site), answer=built["response"].astype(int))


# Global RESULTS.csv (OSFdata.zip), the published global analyses, as printed there.
TVERSKY_RESULTS = {
    "N": 7228,
    "cheap": (3609, 1782),  # n, said Yes
    "expensive": (3619, 1162),
    "OR": 2.06217956569899,
    "OR_ci": (1.8739, 2.2716),
}
HSEE_RESULTS = {
    "N": 7646,
    "scarf": (3850, 5.50493506493507, 0.886726435147186),  # n, mean, sd
    "coat": (3796, 4.61459430979979, 1.34067328917607),
    "t": 34.2001600001852,
    "df": 6569.67076058692,
}
# Real "0 = not generous at all" answers the KeyTable's "X > 0" rule drops, all sites.
HSEE_ZEROS_ALL_SITES = {"scarf": 9, "coat": 36}

# The English-only effect in the built rows (computed here, pinned so drift shows).
TVERSKY_ENGLISH = {"cheap": (2492, 1149), "expensive": (2433, 670), "OR": 2.2509}
HSEE_ENGLISH = {"scarf": (2846, 5.4930), "coat": (2842, 4.5707)}


def _clean_case(effect: str) -> pd.DataFrame:
    folder = {
        "tversky": "Framing (Tversky & Kahneman, 1981)/Tversky.1",
        "hsee": "Less is Better (Hsee, 1998)/Hsee.1",
    }[effect]
    stem = {"tversky": "Tversky_1", "hsee": "Hsee_1"}[effect]
    name = f"OSFdata/{folder}/Global/Data/{stem}_study_global_include_all_CLEAN_CASE.csv"
    with zipfile.ZipFile(gen.OSF_ZIP) as z:
        return pd.read_csv(io.BytesIO(z.read(name)), low_memory=False)


# ---------------------------------------------------------------------------
# Generator and instrument
# ---------------------------------------------------------------------------


@needs_raw
@pytest.mark.parametrize("effect", EFFECTS)
def test_recipe_is_what_the_generator_writes(effect: str) -> None:
    assert gen.recipe_path(effect).read_text() == gen.render(effect)


@needs_raw
@pytest.mark.parametrize("effect", EFFECTS)
def test_derived_file_is_what_the_generator_writes(effect: str) -> None:
    on_disk = pd.read_csv(gen.RAW / gen.data_file(effect), keep_default_na=False)
    fresh = gen.prep(effect)
    assert list(on_disk.columns) == list(fresh.columns)
    for col in fresh.columns:
        assert on_disk[col].astype(str).tolist() == fresh[col].astype(str).tolist(), col


@needs_raw
@pytest.mark.parametrize("effect", EFFECTS)
def test_every_version_offers_what_the_recipe_says(effect: str) -> None:
    gen.check_instrument(effect)
    gen.check_flow()


@needs_raw
def test_the_versions_and_their_wordings() -> None:
    assert list(gen.wordings("tversky")) == list(gen.CURRENCY_MARK)
    assert "dirhams" not in gen.wordings("hsee") and len(gen.wordings("hsee")) == 7
    # The UK versions print dollars, the UAE localised tversky only.
    uk = "ML2_Slate2_UK-Eng_In-lab_DEPLOY_r.qsf"
    uae = "ML2_Slate2_Eng-UAE_r.qsf"
    assert gen.version_currency("tversky", uk) == gen.version_currency("hsee", uk) == "dollars"
    assert gen.version_currency("tversky", uae) == "dirhams"
    assert gen.version_currency("hsee", uae) == "dollars"


@needs_raw
def test_india_answered_no_tversky_question() -> None:
    df = gen.read_s2()
    india = df[df["Country"] == "India"]
    assert len(india) == 758
    assert india[["tver1.1", "tver2.1"]].notna().sum().sum() == 0
    assert india[["hsee1.1", "hsee2.1"]].notna().any(axis=1).sum() == 751


def test_each_arm_text_is_distinct_and_every_factor_changes_it() -> None:
    for effect in EFFECTS:
        rec = load(gen.recipe_path(effect))
        texts = [a.text for a in rec.condition.arms]
        assert len(set(texts)) == len(texts)
        nums = [a.condition_num for a in rec.condition.arms]
        assert nums == list(range(len(nums)))


# ---------------------------------------------------------------------------
# Built rows
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("effect", EFFECTS)
def test_each_row_shows_its_own_versions_wording(effect: str) -> None:
    if not _built_path(effect).exists() or not gen.DATA_S2.exists():
        pytest.skip("not built")
    built = _built(effect)
    coded = pd.read_csv(gen.RAW / gen.data_file(effect)).set_index("pid")
    factor = gen.EFFECTS[effect]["factor"]
    want = []
    for pid in built["pid"]:
        qsf = coded.at[pid, "version"]
        level = coded.at[pid, factor]
        tag = gen.EFFECTS[effect]["arms"][level]
        want.append(gen.scenario(qsf, tag, effect))
    assert built["condition"].tolist() == want
    raw = gen.english(gen.read_s2()).set_index("ResponseID")
    for level, tag in gen.EFFECTS[effect]["arms"].items():
        mine = built[[f[factor] == level for f in built["factors"]]]
        assert mine["answer"].tolist() == raw.loc[mine["pid"], tag].astype(int).tolist()


@pytest.mark.parametrize("effect", EFFECTS)
def test_built_rows_are_the_authors_clean_file_per_site(effect: str) -> None:
    if not (_built_path(effect).exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    built = _built(effect)
    clean = _clean_case(effect)
    clean = clean[clean["Language"] == "English"]
    factor = gen.EFFECTS[effect]["factor"]
    ours: Counter[tuple[str, str, int]] = Counter()
    for site, f, ans in zip(built["site"], built["factors"], built["answer"], strict=True):
        ours[(site, f[factor], ans)] += 1
    theirs: Counter[tuple[str, str, int]] = Counter()
    for level, tag in gen.EFFECTS[effect]["arms"].items():
        got = clean[clean[tag].notna()]
        for site, ans in zip(got["source"], got[tag].astype(int), strict=True):
            theirs[(site, level, ans)] += 1
    if effect == "hsee":
        # The KeyTable's "X > 0" removed every real 0 answer from their file; we keep them.
        zeros = {k: v for k, v in ours.items() if k[2] == 0}
        assert sum(zeros.values()) == 40
        ours = Counter({k: v for k, v in ours.items() if k[2] != 0})
    assert ours == theirs


def _deposit_non_english() -> pd.DataFrame:
    df = gen.read_s2()
    return df[df["Language"] != "English"]


@needs_built("tversky")
def test_tversky_reproduces_the_published_global_result() -> None:
    built = _built("tversky")
    rest = _deposit_non_english()
    cells = {}
    for level, tag in gen.EFFECTS["tversky"]["arms"].items():
        mine = built.loc[[f["discount_on"] == level for f in built["factors"]], "answer"]
        theirs = rest[tag].dropna().astype(int)
        n = len(mine) + len(theirs)
        yes = int((mine == 1).sum() + (theirs == 1).sum())
        cells[level] = (n, yes)
    assert cells["cheap_item"] == TVERSKY_RESULTS["cheap"]
    assert cells["expensive_item"] == TVERSKY_RESULTS["expensive"]
    assert sum(n for n, _ in cells.values()) == TVERSKY_RESULTS["N"]
    table = [[y, n - y] for n, y in (cells["cheap_item"], cells["expensive_item"])]
    res = stats.contingency.odds_ratio(table, kind="conditional")
    # R's fisher.test and scipy solve the conditional MLE to different tolerances
    # (they differ by 1.3e-5 here); the counts above are exact.
    assert res.statistic == pytest.approx(TVERSKY_RESULTS["OR"], abs=5e-5)
    lo, hi = res.confidence_interval(0.95)
    # The interval is computed differently by R (1.8739, 2.2716) and scipy (1.8723,
    # 2.2718 here), so only to within 0.002.
    assert (lo, hi) == pytest.approx(TVERSKY_RESULTS["OR_ci"], abs=2e-3)


def _hsee_cells(built: pd.DataFrame, rest: pd.DataFrame, x_gt_0: bool) -> dict[str, np.ndarray]:
    out = {}
    for level, tag in gen.EFFECTS["hsee"]["arms"].items():
        mine = built.loc[[f["gift"] == level for f in built["factors"]], "answer"].to_numpy()
        theirs = rest[tag].dropna().astype(int).to_numpy()
        both = np.concatenate([mine, theirs])
        out[level] = both[both > 0] if x_gt_0 else both
    return out


@needs_built("hsee")
def test_hsee_reproduces_the_published_global_result() -> None:
    built = _built("hsee")
    rest = _deposit_non_english()
    cells = _hsee_cells(built, rest, x_gt_0=True)
    for level in ("scarf", "coat"):
        n, mean, sd = HSEE_RESULTS[level]
        x = cells[level]
        assert len(x) == n
        assert x.mean() == pytest.approx(mean, abs=1e-12)
        assert x.std(ddof=1) == pytest.approx(sd, abs=1e-12)
    assert sum(len(x) for x in cells.values()) == HSEE_RESULTS["N"]
    t = stats.ttest_ind(cells["scarf"], cells["coat"], equal_var=False)
    assert t.statistic == pytest.approx(HSEE_RESULTS["t"], abs=1e-9)
    assert t.df == pytest.approx(HSEE_RESULTS["df"], abs=1e-6)
    # The difference the rule makes is exactly the real 0 answers.
    every = _hsee_cells(built, rest, x_gt_0=False)
    for level in ("scarf", "coat"):
        assert len(every[level]) - len(cells[level]) == HSEE_ZEROS_ALL_SITES[level]


@needs_built("tversky")
def test_tversky_english_effect() -> None:
    built = _built("tversky")
    cells = {}
    for level in gen.EFFECTS["tversky"]["arms"]:
        a = built.loc[[f["discount_on"] == level for f in built["factors"]], "answer"]
        cells[level] = (len(a), int((a == 1).sum()))
    assert cells["cheap_item"] == TVERSKY_ENGLISH["cheap"]
    assert cells["expensive_item"] == TVERSKY_ENGLISH["expensive"]
    table = [[y, n - y] for n, y in (cells["cheap_item"], cells["expensive_item"])]
    res = stats.contingency.odds_ratio(table, kind="conditional")
    assert res.statistic == pytest.approx(TVERSKY_ENGLISH["OR"], abs=1e-4)


@needs_built("hsee")
def test_hsee_english_effect() -> None:
    built = _built("hsee")
    for level in gen.EFFECTS["hsee"]["arms"]:
        a = built.loc[[f["gift"] == level for f in built["factors"]], "answer"]
        n, mean = HSEE_ENGLISH[level]
        assert len(a) == n
        assert a.mean() == pytest.approx(mean, abs=1e-4)


@needs_built("tversky")
def test_swapping_the_arms_breaks_the_tversky_result() -> None:
    built = _built("tversky")
    swap = {"cheap_item": "expensive_item", "expensive_item": "cheap_item"}
    built["factors"] = [{**f, "discount_on": swap[f["discount_on"]]} for f in built["factors"]]
    rest = _deposit_non_english()
    mine = built.loc[[f["discount_on"] == "cheap_item" for f in built["factors"]], "answer"]
    yes = int((mine == 1).sum() + (rest["tver2.1"] == 1).sum())
    assert yes != TVERSKY_RESULTS["cheap"][1]


@needs_built("hsee")
def test_swapping_the_arms_breaks_the_hsee_result() -> None:
    built = _built("hsee")
    swap = {"scarf": "coat", "coat": "scarf"}
    built["factors"] = [{**f, "gift": swap[f["gift"]]} for f in built["factors"]]
    cells = _hsee_cells(built, _deposit_non_english(), x_gt_0=True)
    assert cells["scarf"].mean() != pytest.approx(HSEE_RESULTS["scarf"][1], abs=0.05)
