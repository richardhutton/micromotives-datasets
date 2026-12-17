"""The manylabs2 recipes (Many Labs 2) and their answer key: Slate 2's Tversky & Kahneman
drive-to-save and Hsee less-is-better (the first batch), then fourteen more effects from
both slates, ten as text recipes and four as image recipes (the second batch, below).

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

import functools
import importlib.util
import io
import json
import re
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


# ===========================================================================
# The second batch (17 Dec 2026): ten text recipes and four image recipes.
#
# The answer key, per KeyTable analysis: the authors' own definitions (the KeyTable's
# study.vars and study.cases.include, the varfun.* of manylabRs_SOURCE.R) applied to
#   (a) the BUILT English rows, which must equal the authors' Global CLEAN_CASE file's
#       English cases site by site, value by value (the stated differences asserted
#       exactly: typed decimals we drop, the paper Critcher sites we do not build);
#   (b) the built English rows plus the deposit's own non-English answers, which must
#       reproduce the published Global RESULTS.csv: N, the cell sizes and the test.
# ===========================================================================

NEW = list(gen.NEW)


def _new_built_path(effect: str) -> Path:
    sub = "images/" if "image" in gen.NEW[effect] else ""
    return BUILT / f"{sub}manylabs2_{effect}.parquet"


def needs_new(effect: str) -> Any:
    return pytest.mark.skipif(
        not (_new_built_path(effect).exists() and gen.OSF_ZIP.exists()),
        reason=f"manylabs2_{effect} not built",
    )


@functools.cache
def _deposit(slate: int) -> pd.DataFrame:
    df = pd.read_csv(gen.SLATES[slate]["data"], dtype=str)
    return df.set_index("ResponseID", drop=False)


def _num(s: pd.Series) -> pd.Series:
    """R's as.numeric on a typed answer: '100,000' and 'twice' are NA."""
    return pd.to_numeric(s, errors="coerce")


@functools.cache
def _english_frame(effect: str) -> pd.DataFrame:
    """One row per built person: the deposit's tag names holding the BUILT answers, the
    level, the site, and every other deposit column (timings, SubjectPool) by person."""
    e = gen.NEW[effect]
    built = pd.read_parquet(_new_built_path(effect))
    coded = pd.read_csv(gen.RAW / gen.data_file(effect), keep_default_na=False)
    level = dict(zip(coded["pid"], coded["level"], strict=True))
    out: dict[str, dict[str, float]] = {}
    for pid, task, x in zip(
        built["participant_id"], built["task_num"], built["response_num"], strict=True
    ):
        pid = pid.removeprefix("manylabs2:")
        out.setdefault(pid, {})[e["answers"][level[pid]][int(task)]] = float(x)
    tags = sorted({t for lv in e["answers"].values() for t in lv.values()})
    dep = _deposit(e["slate"]).loc[list(out)].drop(columns=tags)
    frame = pd.DataFrame.from_dict(out, orient="index").reindex(columns=tags)
    frame = pd.concat([frame, dep], axis=1)
    frame["level"] = frame.index.map(level)
    return frame


@functools.cache
def _other_frame(effect: str) -> pd.DataFrame:
    """The deposit's non-English people, answers as R's as.numeric would read them."""
    e = gen.NEW[effect]
    dep = _deposit(e["slate"])
    rest = dep[dep["Language"] != "English"].copy()
    tags = sorted({t for lv in e["answers"].values() for t in lv.values()})
    for t in tags:
        rest[t] = _num(rest[t])
    met = {lv: rest[cols].notna().any(axis=1) for lv, cols in e["assign"].items()}
    rest["level"] = None
    for lv, m in met.items():
        rest.loc[m, "level"] = lv
    return rest[rest["level"].notna()]


@functools.cache
def _clean_new(analysis: str) -> pd.DataFrame:
    with zipfile.ZipFile(gen.OSF_ZIP) as z:
        (name,) = [
            n
            for n in z.namelist()
            if f"/{analysis}/Global/Data/" in n
            and n.endswith("CLEAN_CASE.csv")
            and not n.startswith("__MACOSX")
        ]
        return pd.read_csv(io.BytesIO(z.read(name)), low_memory=False)


@functools.cache
def _results_new(analysis: str) -> pd.Series:
    with zipfile.ZipFile(gen.OSF_ZIP) as z:
        (name,) = [
            n
            for n in z.namelist()
            if f"/{analysis}/Global/Results/" in n
            and n.endswith("RESULTS.csv")
            and not n.startswith("__MACOSX")
        ]
        return pd.read_csv(io.BytesIO(z.read(name))).iloc[0]


# --- the authors' definitions, one per analysis -------------------------------------------
# Each returns {their condition name: per-person values} from a frame of people, applying
# the KeyTable's inclusion rule. `cells` maps their condition name to our level.


def _single(tag_of: dict[str, str], keep: Any) -> Any:
    def f(frame: pd.DataFrame, cells: dict[str, str]) -> dict[str, np.ndarray]:
        out = {}
        for name, level in cells.items():
            sub = frame[frame["level"] == level]
            x = sub[tag_of[level]]
            out[name] = x[keep(sub, x)].to_numpy(dtype=float)
        return out

    return f


def _gt0(sub: pd.DataFrame, x: pd.Series) -> pd.Series:
    return x.notna() & (x > 0)


def _pct(sub: pd.DataFrame, x: pd.Series) -> pd.Series:
    return x.notna() & (x >= 0) & (x <= 100)


def _timed(col_of: dict[str, str], rule: Any) -> Any:
    def keep(sub: pd.DataFrame, x: pd.Series) -> pd.Series:
        (level,) = set(sub["level"]) or {None}
        t = _num(sub[col_of[level]]) if level else x
        return x.notna() & rule(t)

    return keep


def _mean_of(tags_of: dict[str, list[str]], need: int) -> Any:
    """A per-person mean of several items, kept only with `need` of them answered."""

    def f(frame: pd.DataFrame, cells: dict[str, str]) -> dict[str, np.ndarray]:
        out = {}
        for name, level in cells.items():
            sub = frame.loc[frame["level"] == level, tags_of[level]].astype(float)
            ok = sub.notna().sum(axis=1) >= need
            out[name] = sub[ok].mean(axis=1).to_numpy()
        return out

    return f


def _kay(frame: pd.DataFrame, cells: dict[str, str]) -> dict[str, np.ndarray]:
    """varfun.Kay.1: within each condition, the mean of the work and temptation items plus
    the residual of the centred happiness item regressed on that mean."""
    out = {}
    for name, level in cells.items():
        k = "kay1" if level == "orderly" else "kay2"
        sub = frame.loc[frame["level"] == level, [f"{k}.4", f"{k}.5", f"{k}.6"]].astype(float)
        sub = sub[(sub > 0).all(axis=1)]
        m = sub[[f"{k}.5", f"{k}.6"]].mean(axis=1).to_numpy()
        y = sub[f"{k}.4"].to_numpy() - sub[f"{k}.4"].mean()
        slope, icept = np.polyfit(m, y, 1)
        out[name] = y - (icept + slope * m) + m
    return out


def _ross(peers: str, you: str, labels: tuple[str, str]) -> Any:
    def f(frame: pd.DataFrame, cells: dict[str, str]) -> dict[str, np.ndarray]:
        x, y = frame[peers].astype(float), frame[you].astype(float)
        ok = x.notna() & (x >= 0) & (x <= 100) & y.notna() & (y >= 0)
        return {labels[c - 1]: x[ok & (y == c)].to_numpy() for c in (1, 2)}

    return f


# name -> (effect, {their condition: our level}, definition, test)
AK: dict[str, tuple[str, dict[str, str], Any, str]] = {
    "Rottenstreich.1": (
        "rottenstreich",
        {"Low": "lottery", "Certain": "certain"},
        _single({"certain": "rott1.1", "lottery": "rott2.1"}, _gt0),
        "fisher",
    ),
    **{
        f"Bauer.{i}": (
            "bauer",
            {"Consumer": "consumer", "Individual": "individual"},
            _single(dict.fromkeys(("consumer", "individual"), f"baudv.{dv}"), _gt0),
            "t_rev",
        )
        for i, dv in ((1, 4), (2, 2), (3, 3), (4, 5), (5, 6))
    },
    "Hauser.1": (
        "hauser",
        {"SideEffect": "switch", "GreaterGood": "footbridge"},
        _single(
            {"switch": "haus1.1", "footbridge": "haus2.1"},
            _timed({"switch": "haus1.1t_1", "footbridge": "haus2.1t_1"}, lambda t: t > 4),
        ),
        "fisher",
    ),
    "Kay.1": ("kay", {"Order": "orderly", "DisOrder": "random"}, _kay, "t"),
    "Ross.1": (
        "ross_supermarket",
        {"Sign": "", "Refuse": ""},
        _ross("ross.s1.1_1_TEXT", "ross.s1.2", ("Sign", "Refuse")),
        "t",
    ),
    "Ross.2": (
        "ross_speeding",
        {"Pay": "", "Court": ""},
        _ross("ross.s2.1_1_TEXT", "ross.s2.2", ("Pay", "Court")),
        "t",
    ),
    "Risen.3": (
        "risen",
        {"Unprepared": "not_done", "Prepared": "done"},
        _single({"not_done": "rise1.3", "done": "rise2.3"}, _gt0),
        "t",
    ),
    "Knobe.1": (
        "knobe",
        {"Harm": "harm", "Help": "help"},
        _single({"help": "knob1.3", "harm": "knob2.3"}, _gt0),
        "t",
    ),
    "Knobe.2": (
        "knobe",
        {"Blame": "harm", "Praise": "help"},
        _single({"help": "knob1.4", "harm": "knob2.4"}, _gt0),
        "t",
    ),
    **{
        f"Gray.{i}": (
            "gray",
            {"adultHbaby": "adult_harms_child", "babyHadult": "child_harms_adult"},
            _single(
                {"adult_harms_child": f"gray1.{i + 1}", "child_harms_adult": f"gray2.{i + 1}"}, _gt0
            ),
            "t",
        )
        for i in (1, 2, 3)
    },
    "Giessner.1": (
        "giessner",
        {"Long": "long", "Short": "short"},
        _mean_of({lv: [f"geis.dv_{k}" for k in range(1, 6)] for lv in ("long", "short")}, 5),
        "t",
    ),
    "Critcher.1": (
        "critcher",
        {"P97": "p97", "P17": "p17"},
        _single({"p97": "crit1.1", "p17": "crit2.1"}, _pct),
        "t",
    ),
    "Hauser.4": (
        "hauser_diagram",
        {"SideEffect": "man_before_the_object", "GreaterGood": "man_is_the_object"},
        _single(
            {"man_before_the_object": "haus4.1", "man_is_the_object": "haus3.1"},
            _timed(
                {"man_before_the_object": "haus4.1t_3", "man_is_the_object": "haus3.1t_3"},
                lambda t: t.notna(),
            ),
        ),
        "fisher",
    ),
}


def _cells(analysis: str, frame: pd.DataFrame) -> dict[str, np.ndarray]:
    _, cells, f, _ = AK[analysis]
    return f(frame, cells)


# English answers these rows leave out on purpose, which the authors' analysis kept: typed
# decimals (R's as.numeric reads "97.7"; we keep whole numbers only). Added back from the
# deposit, for the global check only, and counted exactly.
DECLARED_LEFT_OUT = {"ross_supermarket": 3, "ross_speeding": 8}


@functools.cache
def _english_with_declared(effect: str) -> pd.DataFrame:
    e = gen.NEW[effect]
    frame = _english_frame(effect).copy()
    dep = _deposit(e["slate"])
    added = 0
    pct = [t for lv in e["answers"].values() for k, t in lv.items() if e["kind"][k] == "percent"]
    for t in pct:
        raw = _num(dep.loc[frame.index, t])
        back = frame[t].isna() & raw.notna() & (raw % 1 != 0) & (raw >= 0) & (raw <= 100)
        frame.loc[back, t] = raw[back]
        added += int(back.sum())
    assert added == DECLARED_LEFT_OUT.get(effect, 0), (effect, added)
    return frame


def _global_cells(analysis: str) -> dict[str, np.ndarray]:
    effect = AK[analysis][0]
    if effect == "critcher":
        # Critcher's paper sites (whose data the merged file stores inconsistently) and
        # its six typed decimals are taken from the authors' own analysis file; every
        # other English answer is a built row (the site test shows the split is exact).
        mine = _cells(analysis, _english_frame(effect))
        clean = _clean_new(analysis)
        ours_part = (clean["Language"] == "English") & ~clean[".id"].str.contains("pencilpaper")
        whole = clean["variable"].astype(float) % 1 == 0
        rest = clean[~ours_part | ~whole]
        assert (ours_part & ~whole).sum() == DECIMALS_KEPT_BY_AUTHORS[analysis]
        return {
            n: np.concatenate([mine[n], rest.loc[rest["factor"] == n, "variable"].to_numpy(float)])
            for n in mine
        }
    both = pd.concat([_english_with_declared(effect), _other_frame(effect)])
    return _cells(analysis, both)


def _check_stat(analysis: str, cells: dict[str, np.ndarray]) -> None:
    res = _results_new(analysis)
    kind = AK[analysis][3]
    names = list(cells)
    assert sum(len(v) for v in cells.values()) == res["stat.N"]
    if kind == "fisher":
        # rows: their two conditions in KeyTable order; columns: answer 1, answer 2
        table = [[int((cells[n] == 1).sum()), int((cells[n] == 2).sum())] for n in names]
        or_ = stats.contingency.odds_ratio(table, kind="conditional").statistic
        assert or_ == pytest.approx(res["test.estimate"], abs=5e-4)
        return
    welch = "Welch" in str(res["test.method"])
    a, b = (
        (cells[names[1]], cells[names[0]])
        if kind == "t_rev"
        else (cells[names[0]], cells[names[1]])
    )
    t = stats.ttest_ind(a, b, equal_var=not welch)
    assert t.statistic == pytest.approx(res["test.statistic"], abs=1e-6)
    assert {len(a), len(b)} == {res["stat.n1"], res["stat.n2"]}


@pytest.mark.parametrize("analysis", [a for a in AK if a != "Giessner.1"])
def test_new_reproduces_the_published_global_result(analysis: str) -> None:
    effect = AK[analysis][0]
    if not (_new_built_path(effect).exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    _check_stat(analysis, _global_cells(analysis))


def test_giessner_reproduces_the_published_ns_not_its_t() -> None:
    """Giessner.1's published t (0.18) is computed on a per-person 'mean' that is not the
    mean of the five items: varfun.Giessner.1 indexes rows where it means columns
    (`Long[-1, ]`), and its CLEAN_CASE values correlate -0.02 with the items' own mean,
    some running past 1,000. The people it keeps (all five answered) and its cell sizes
    are reproduced; the t is not, by design. The items themselves are the authors', per
    person (see the composite test)."""
    if not (_new_built_path("giessner").exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    cells = _global_cells("Giessner.1")
    res = _results_new("Giessner.1")
    assert (len(cells["Long"]), len(cells["Short"])) == (res["stat.n1"], res["stat.n2"])
    clean = _clean_new("Giessner.1")
    items = clean[[f"geis.dv_{k}" for k in range(1, 6)]].astype(float)
    assert np.corrcoef(clean["variable"], items.mean(axis=1))[0, 1] < 0.1
    assert t_english("Giessner.1") == pytest.approx(ENGLISH_T["Giessner.1"], abs=1e-4)


def _site_values(analysis: str, frame: pd.DataFrame) -> Counter[tuple[str, str, float]]:
    out: Counter[tuple[str, str, float]] = Counter()
    _, cells, f, _ = AK[analysis]
    for name, level in cells.items():
        part = frame[frame["level"] == level] if analysis[:4] != "Ross" else frame
        for site in sorted(set(part["source"])):
            vals = f(part[part["source"] == site], {name: level})[name]
            for v in vals:
                out[(site, name, round(float(v), 9))] += 1
    return out


# Typed answers the authors kept (R's as.numeric reads decimals) and these rows drop: the
# only differences between the built rows and the authors' English cases.
DECIMALS_KEPT_BY_AUTHORS = {"Critcher.1": 6, "Ross.1": 3, "Ross.2": 8}


@pytest.mark.parametrize("analysis", [a for a in AK if a not in ("Kay.1", "Giessner.1")])
def test_new_built_rows_are_the_authors_english_cases(analysis: str) -> None:
    effect = AK[analysis][0]
    if not (_new_built_path(effect).exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    clean = _clean_new(analysis)
    clean = clean[clean["Language"] == "English"]
    if effect == "critcher":  # the paper sites are not built
        clean = clean[~clean[".id"].str.contains("pencilpaper")]
    theirs: Counter[tuple[str, str, float]] = Counter()
    if "variable1" in clean:  # Ross: (peers estimate, own choice)
        for s, v, c in zip(clean["source"], clean["variable1"], clean["variable2"], strict=True):
            theirs[(s, c, round(float(v), 9))] += 1
    else:
        resp = {"Yes": 1.0, "No": 2.0, "MovieStar": 1.0, "Money": 2.0}
        alias = {"Adult harms Baby": "adultHbaby", "Baby harms Adult": "babyHadult"}
        for s, f, v in zip(clean["source"], clean["factor"], clean["variable"], strict=True):
            theirs[(s, alias.get(f, f), round(float(resp.get(v, v)), 9))] += 1
    ours = _site_values(analysis, _english_frame(effect))
    assert not ours - theirs
    extra = theirs - ours
    assert sum(extra.values()) == DECIMALS_KEPT_BY_AUTHORS.get(analysis, 0)
    assert all(not float(v).is_integer() for _, _, v in extra)


def test_kay_and_giessner_items_are_the_authors_english_cases() -> None:
    """Per person, the built items equal the authors' English cases: Giessner's five
    ratings (the cases its analysis kept), and Kay's index, recomputed over every site as
    varfun.Kay.1 does, equals theirs for every English case."""
    if (
        not all(_new_built_path(e).exists() for e in ("kay", "giessner"))
        or not gen.OSF_ZIP.exists()
    ):
        pytest.skip("not built")
    clean = _clean_new("Giessner.1")
    clean = clean[clean["Language"] == "English"]
    tags = [f"geis.dv_{k}" for k in range(1, 6)]
    theirs = Counter(
        (s, f, *map(float, v))
        for s, f, *v in zip(
            clean["source"], clean["factor"], *(clean[t] for t in tags), strict=True
        )
    )
    eng = _english_frame("giessner")
    eng = eng[eng[tags].notna().all(axis=1)]
    name = {"long": "Long", "short": "Short"}
    ours = Counter(
        (s, name[lv], *map(float, v))
        for s, lv, *v in zip(eng["source"], eng["level"], *(eng[t] for t in tags), strict=True)
    )
    assert ours == theirs
    # Kay: the index over every site, then the English people's values.
    both = pd.concat([_english_frame("kay"), _other_frame("kay")])
    cells = _cells("Kay.1", both)
    kay = _clean_new("Kay.1")
    # The index is a residual from one regression per condition over every site, so it is
    # recomputed from the built English rows plus the deposit's other answers and compared,
    # value by value, with every case in the authors' file.
    ours_all = Counter(round(float(v), 6) for vs in cells.values() for v in vs)
    theirs_all = Counter(round(float(v), 6) for v in kay["variable"])
    assert ours_all == theirs_all


def test_schwarz_reproduces_the_published_correlations() -> None:
    """Schwarz.1b/1c: the correlation of the two satisfaction items within each order,
    over every site (built English rows plus the deposit's other answers, X > 0)."""
    if not (_new_built_path("schwarz").exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    eng = _english_frame("schwarz")
    rest = _other_frame("schwarz")
    for t in ("schw1.1", "schw1.2", "schw2.1", "schw2.2"):
        rest[t] = rest[t].astype(float)
    both = pd.concat([eng, rest])
    r = {}
    for name, level, cols in (
        ("SpecificFirst", "relationship_first", ["schw2.1", "schw2.2"]),
        ("GlobalFirst", "life_first", ["schw1.1", "schw1.2"]),
    ):
        x = both.loc[both["level"] == level, cols].astype(float)
        x = x[(x > 0).all(axis=1)]
        r[name] = (np.corrcoef(x[cols[0]], x[cols[1]])[0, 1], len(x))
    assert r["SpecificFirst"][0] == pytest.approx(_results_new("Schwarz.1b")["ESCI.r"], abs=1e-5)
    assert r["GlobalFirst"][0] == pytest.approx(_results_new("Schwarz.1c")["ESCI.r"], abs=1e-5)
    assert r["SpecificFirst"][1] + r["GlobalFirst"][1] == _results_new("Schwarz.1a")["stat.N"]
    # Per person: the built English answers are the authors' English cases (their file's
    # uID column is misaligned with its values, so the check is on the multiset).
    clean = _clean_new("Schwarz.1a")
    order = {"life_first": "GlobalFirst", "relationship_first": "SpecificFirst"}
    ours = Counter()
    for _, p in eng.iterrows():
        k = "schw1" if p["level"] == "life_first" else "schw2"
        a, b = p[f"{k}.1"], p[f"{k}.2"]
        if pd.notna(a) and pd.notna(b):
            ours[(order[p["level"]], float(a), float(b))] += 1
    allc = Counter(
        zip(
            clean["factor"],
            clean["variable1"].astype(float),
            clean["variable2"].astype(float),
            strict=True,
        )
    )
    assert not ours - allc and sum(ours.values()) == ENGLISH_N["schwarz_pairs"]


def test_shafir_reproduces_the_published_z() -> None:
    """Shafir.1: the mean of the two arms' share choosing Parent B, against one half."""
    if not (_new_built_path("shafir").exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    eng = _english_frame("shafir")
    rest = _other_frame("shafir")
    both = pd.concat([eng[["shaf1.1", "shaf2.1"]], rest[["shaf1.1", "shaf2.1"]]]).astype(float)
    award = both["shaf1.1"][both["shaf1.1"] > 0]
    deny = both["shaf2.1"][both["shaf2.1"] > 0]
    n = len(award) + len(deny)
    p_b = ((award == 2).mean() + (deny == 2).mean()) / 2
    z = (p_b - 0.5) / np.sqrt(0.25 / n)
    res = _results_new("Shafir.1")
    assert n == res["stat.N"] and (len(award), len(deny)) == (res["stat.n1"], res["stat.n2"])
    assert p_b - 0.5 == pytest.approx(res["test.estimate"], abs=1e-12)
    assert z == pytest.approx(res["test.statistic"], abs=1e-9)
    # The English cases, per site and arm.
    clean = _clean_new("Shafir.1")
    clean = clean[clean["Language"] == "English"]
    theirs = Counter(zip(clean["source"], clean["variable2"], clean["variable1"], strict=True))
    ours: Counter[tuple[str, str, str]] = Counter()
    lab = {1.0: "parent A", 2.0: "Parent B"}
    for s, a, d in zip(eng["source"], eng["shaf1.1"], eng["shaf2.1"], strict=True):
        if pd.notna(a):
            ours[(s, "Award", lab[a])] += 1
        if pd.notna(d):
            ours[(s, "Deny", lab[d])] += 1
    assert ours == theirs


# The English-only effect in the built rows, under the authors' definitions (computed
# here, pinned so drift shows): the t (or the conditional odds ratio) on the English
# subset alone.
ENGLISH_N = {"schwarz_pairs": 5368}
ENGLISH_T: dict[str, float] = {
    "Rottenstreich.1": 0.8498,  # conditional odds ratio
    "Bauer.1": 4.5656,
    "Bauer.2": 4.3008,
    "Bauer.3": 3.6868,
    "Bauer.4": 3.6401,
    "Bauer.5": -0.1710,
    "Hauser.1": 10.7857,  # conditional odds ratio
    "Kay.1": -0.2937,
    "Ross.1": 33.5056,
    "Ross.2": 35.1906,
    "Risen.3": 5.3977,
    "Knobe.1": 61.4494,
    "Knobe.2": 85.0819,
    "Gray.1": 36.7756,
    "Gray.2": 23.5858,
    "Gray.3": 22.3752,
    "Giessner.1": 1.4741,
    "Critcher.1": 1.5470,
    "Hauser.4": 1.7058,  # conditional odds ratio
}


def t_english(analysis: str) -> float:
    effect, _cells_map, _f, kind = AK[analysis]
    cells = _cells(analysis, _english_frame(effect))
    names = list(cells)
    if kind == "fisher":
        table = [[int((cells[n] == 1).sum()), int((cells[n] == 2).sum())] for n in names]
        return float(stats.contingency.odds_ratio(table, kind="conditional").statistic)
    a, b = (
        (cells[names[1]], cells[names[0]])
        if kind == "t_rev"
        else (cells[names[0]], cells[names[1]])
    )
    return float(stats.ttest_ind(a, b).statistic)


@pytest.mark.parametrize("analysis", list(AK))
def test_new_english_effect(analysis: str) -> None:
    effect = AK[analysis][0]
    if not (_new_built_path(effect).exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    assert t_english(analysis) == pytest.approx(ENGLISH_T[analysis], abs=1e-4)


@pytest.mark.parametrize("analysis", ["Risen.3", "Knobe.1", "Gray.1", "Hauser.1"])
def test_swapping_the_arms_breaks_the_published_result(analysis: str) -> None:
    effect, cells, f, _ = AK[analysis]
    if not (_new_built_path(effect).exists() and gen.OSF_ZIP.exists()):
        pytest.skip("not built")
    eng = _english_frame(effect).copy()
    a, b = list(cells.values())
    eng["level"] = eng["level"].map({a: b, b: a})
    mine = f(eng, cells)
    rest = f(_other_frame(effect), cells)
    swapped = {k: np.concatenate([mine[k], rest[k]]) for k in mine}
    with pytest.raises(AssertionError):
        _check_stat(analysis, swapped)


# --- generator and instrument, second batch ---------------------------------------------


@needs_raw
@pytest.mark.parametrize("effect", NEW)
def test_new_recipe_is_what_the_generator_writes(effect: str) -> None:
    assert gen.new_recipe_path(effect).read_text() == gen.new_render(effect)


@needs_raw
@pytest.mark.parametrize("effect", NEW)
def test_new_derived_file_is_what_the_generator_writes(effect: str) -> None:
    on_disk = pd.read_csv(gen.RAW / gen.data_file(effect), keep_default_na=False)
    fresh, _ = gen.new_prep(effect)
    assert list(on_disk.columns) == list(fresh.columns)
    for col in fresh.columns:
        want = ["" if pd.isna(v) else str(v) for v in fresh[col]]
        assert on_disk[col].astype(str).tolist() == want, col


@needs_raw
def test_the_standard_versions_are_the_deposits_own_qsf() -> None:
    """The deposit ships one .qsf per slate; it is the zip's standard version, byte for
    byte, so every 'standard' wording is the deposit's own."""
    assert (gen.QSF_DIR / gen.STANDARD_QSF_S1).read_bytes() == gen.QSF_US1.read_bytes()
    assert (gen.QSF_DIR / gen.STANDARD_QSF).read_bytes() == gen.QSF_US.read_bytes()


@needs_raw
def test_text_of_keeps_words_and_adds_none() -> None:
    # Navarra's euro amount is split across tags with a zero-width space.
    nav = "ML2_Slate1_Eng-Spain_In-lab_execution_illegal_-_navarra_r.qsf"
    assert "receive €40 in cash." in gen.screen(nav, "rott1.1")
    # Inline tags vanish without a space before punctuation; <br> breaks the line.
    assert (
        gen.text_of("in <u><strong>cash</strong></u><strong>.</strong><br>Next") == "in cash.\nNext"
    )
    # A one-row table is layout, a many-row table is data.
    one = "<table><tr><td><img src='x'></td><td>Words here</td></tr></table>"
    assert gen.text_of(one) == "<image>\nWords here"
    two = "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>"
    assert gen.text_of(two) == "A | B\n1 | 2"


# The export tags of the screens each effect's text is read from.
SCREENS = {
    "rottenstreich": ("rott",),
    "bauer": ("bau",),
    "hauser": ("haus1", "haus2"),
    "kay": ("kay",),
    "ross_supermarket": ("ross.s1",),
    "ross_speeding": ("ross.s2",),
    "risen": ("rise",),
    "schwarz": ("schw",),
    "shafir": ("shaf",),
    "knobe": ("knob",),
    "giessner": ("geis",),
    "gray": ("gray",),
    "critcher": ("crit1", "crit2"),
    "hauser_diagram": ("haus3", "haus4"),
}


@needs_raw
def test_every_word_of_each_arm_is_on_its_versions_screen() -> None:
    """Every word of every arm, outcome and override is the .qsf's, except the stated
    additions of ours (the joins, the fill clause, the enumerations, the field sentence)."""
    ours = re.compile(
        r"You then read:|You were asked:|You were then asked:|\(here the screen repeated the "
        r"goal you had typed\)|Report only your answer for this statement\.|"
        r'\d means "|"; | and "|<image>'
    )
    for effect in NEW:
        for _w, qsfs in gen.built_new_wordings(effect).items():
            words_on_screen = set()
            for tag, p in gen.payloads(qsfs[0]).items():
                if not tag or not tag.startswith(SCREENS[effect]):
                    continue
                if "QuestionText" in p:
                    words_on_screen |= set(
                        re.findall(r"[\w'%$€-]+", gen.text_of(p["QuestionText"]))
                    )
                for key in ("Choices", "Answers"):
                    if isinstance(p.get(key), dict):
                        for v in p[key].values():
                            shown = gen.text_of(str(v.get("Display", "")))
                            words_on_screen |= set(re.findall(r"[\w'%$€-]+", shown))
            for view in gen.new_views(effect)[qsfs[0]].values():
                texts = [view["text"]] + [
                    t
                    for it in view["items"].values()
                    for t in (it["question"], it["condition"] or "")
                ]
                for text in texts:
                    stripped = ours.sub(" ", text)
                    missing = set(re.findall(r"[\w'%$€-]+", stripped)) - words_on_screen
                    assert not missing, (effect, qsfs[0], sorted(missing)[:10])


@needs_raw
def test_versions_that_share_a_wording_render_identically() -> None:
    for effect in NEW:
        for _w, qsfs in gen.new_wordings(effect).items():
            views = {json.dumps(gen.new_views(effect)[q], sort_keys=True) for q in qsfs}
            assert len(views) == 1, effect
        names = list(gen.new_wordings(effect))
        assert names[0] == "standard" and len(set(names)) == len(names)


@needs_raw
def test_typed_answers_are_kept_only_as_whole_numbers_0_to_100() -> None:
    assert gen.parse_percent("70") == (70, "")
    assert gen.parse_percent(" 100 ") == (100, "")
    assert gen.parse_percent("0") == (0, "")
    assert gen.parse_percent("101") == (None, "over 100")
    assert gen.parse_percent("100,000") == (None, "not a number")
    assert gen.parse_percent("5.2") == (None, "decimal")
    assert gen.parse_percent(".4") == (None, "decimal")
    assert gen.parse_percent("50%") == (None, "not a number")
    _, dropped = gen.new_prep("critcher")
    assert dropped == Counter(
        {
            "no kept answer": 73,
            "task 0: over 100": 52,
            "task 0: not a number": 12,
            "task 0: decimal": 9,
        }
    )


@needs_raw
def test_the_paper_critcher_sites_have_no_screen_wording() -> None:
    for qsf in gen.PENCIL_CRITCHER:
        text = gen.screen(qsf, "crit1.1")
        assert "Sony Ericsson" not in text and "experimenter" in text
    assert not set(gen.versions("critcher")) & gen.PENCIL_CRITCHER


@needs_raw
def test_image_catalogue_matches_the_fetched_graphics() -> None:
    cat = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    for key, entry in gen.image_catalogue().items():
        assert cat[key] == entry
        assert gen._sha(REPO / "data" / entry["file"]) == entry["sha256"]
