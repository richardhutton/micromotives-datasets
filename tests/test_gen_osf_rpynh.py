"""The osf_rpynh image recipe (Torrance et al., gambling inducement with or without a worked
example, UK bettors) and its checks.

- the recipe, derived data file and image-catalogue entries are what the generator writes;
- the generator's instrument check fails when the arm-to-picture map or a wording is wrong;
- the two arms differ only by the worked example, and each quotes its picture's words;
- every built answer and arm equals the .sav, read here independently of the generator;
- the paper's own numbers are reproduced from the BUILT rows: arm Ns, attractiveness means,
  SDs, CIs, ANOVA, Levene, the comprehension counts and nonparametric tests, the PGSI split,
  the ordinal logit, Table 1 and the randomisation checks. Coefficients cannot see the
  advert's words (ledger: EFXNLX); they check the assignment, the outcome mapping, the
  answer coding and the persona.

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
from scipy import optimize, stats

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_rpynh.py"
RECIPE = REPO / "recipes" / "images" / "osf_rpynh_offer.yaml"
BUILT = REPO / "data" / "processed" / "images" / "osf_rpynh_offer.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_rpynh", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not gen.SAV.exists(), reason="osf_rpynh not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and gen.SAV.exists()), reason="osf_rpynh not built"
)

# Written out here, not read from the generator.
ARM = {0: "typical", 1: "worked_example"}
CODE_OF_ARM = {0: 1, 1: 2}  # condition_num -> the .sav's Condition
PGSI = {"Never": 0, "Sometimes": 1, "Most of the time": 2, "Almost always": 3}
FORMS = ["Sports betting", "Slots", "Lottery", "Poker", "Blackjack", "Roulette"]
FORMS += ["Scratch cards", "Bingo", "Other"]
ONLINE = "forms_of_gambling_engaged_with_in_the_last_12_months_online"
IN_PERSON = "forms_of_gambling_engaged_with_in_the_last_12_months_in_person"


@pytest.fixture(scope="module")
def rows() -> pd.DataFrame:
    r = pd.read_parquet(BUILT)
    assert r["participant_id"].str.startswith("osf_rpynh:").all()
    r["pid"] = r["participant_id"].str.split(":").str[1].astype(int)
    r["p"] = r["persona"].map(json.loads)
    return r


@pytest.fixture(scope="module")
def sav() -> pd.DataFrame:
    import pyreadstat

    df, _ = pyreadstat.read_sav(str(gen.SAV), apply_value_formats=False)
    df.index = pd.RangeIndex(1, len(df) + 1)  # participant_id is the 1-based row position
    return df


def _people(rows: pd.DataFrame) -> pd.DataFrame:
    """One line per person: arm, attractiveness, estimate (NaN when not asked), PGSI total."""
    att = rows[rows["task_num"] == 0].set_index("pid")
    est = rows[rows["task_num"] == 1].set_index("pid")
    out = pd.DataFrame({"arm": att["condition_num"], "attract": att["response"].astype(int)})
    out["estimate"] = est["response"].astype(float).reindex(out.index)
    out["pgsi"] = att["p"].map(
        lambda p: sum(PGSI[v] for k, v in p["extra"].items() if k.startswith("in_the_previous"))
    )
    out["p"] = att["p"]
    return out


# ---------------------------------------------------------------------------
# The recipe as text, and the generator's own checks
# ---------------------------------------------------------------------------


@needs_raw
def test_generator_reproduces_recipe_data_and_catalogue() -> None:
    for path, text in gen.outputs().items():
        assert path.read_text() == text, path
    assert gen.catalogue_matches()


@needs_raw
def test_instrument_check_catches_swapped_pictures_and_changed_words(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Mutations of the generator's inputs that the .qsf check must refuse."""
    gen.check_instrument()  # the real thing passes
    (a, b) = gen.ARMS[1], gen.ARMS[2]
    swapped = {1: (*a[:4], b[4]), 2: (*b[:4], a[4])}
    monkeypatch.setattr(gen, "ARMS", swapped)
    with pytest.raises(AssertionError):
        gen.check_instrument()
    monkeypatch.undo()
    monkeypatch.setattr(gen, "INSTRUCTION", gen.INSTRUCTION.replace("truthfully", "honestly"))
    with pytest.raises(AssertionError):
        gen.check_instrument()
    monkeypatch.undo()
    monkeypatch.setattr(gen, "ATTRACT", [*gen.ATTRACT[:3], "Neither", *gen.ATTRACT[4:]])
    with pytest.raises(AssertionError):
        gen.check_instrument()


def test_arms_quote_their_pictures_and_differ_only_by_the_worked_example() -> None:
    rec = load(RECIPE)
    cat = images_mod.load()
    words = {}
    for arm in rec.condition.arms:
        (image,) = arm.images
        text = cat[image].text_in_image or ""
        assert arm.text == f'The offer: "{text}" {images_mod.IMAGE_MARKER}'
        assert arm.factors == {"offer": ARM[arm.condition_num]}
        assert arm.raw == CODE_OF_ARM[arm.condition_num]
        words[arm.condition_num] = text
    assert words[1].startswith(words[0] + " / Wagering Example: ")
    assert "£750" in words[1] and "750" not in words[0]
    assert "10x Wagering" in words[0]


def test_estimate_question_has_no_bound_hint() -> None:
    """The open box's scale must not be the answers' own range (1,500 is twice the truth)."""
    (est,) = [o for o in load(RECIPE).outcomes if o.var == "Offer_estimate"]
    assert est.scale.min == 0 and est.scale.max == 100_000_000
    assert est.scale.min_label is None and est.scale.max_label is None


@needs_raw
def test_catalogued_files_are_the_fielded_qualtrics_graphics() -> None:
    cat = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    for arm, im in (("typical", "IM_7R2FTwMLsZYr46W"), ("worked_example", "IM_8weYHqRjtQjQZrU")):
        entry = cat[f"osf_rpynh_{arm}"]
        path = REPO / "data" / entry["file"]
        assert path == gen.GRAPHICS / f"{im}.png"
        assert images_mod.sha256_of(path) == entry["sha256"]
        assert f"IM={im}" in entry["source"]


# ---------------------------------------------------------------------------
# Built rows against the .sav
# ---------------------------------------------------------------------------


@needs_built
def test_every_answer_and_arm_is_the_sav(rows: pd.DataFrame, sav: pd.DataFrame) -> None:
    assert len(rows) == 585 + 291
    att = rows[rows["task_num"] == 0]
    assert att["pid"].is_unique and len(att) == 585
    raw = sav.loc[att["pid"]]
    assert (att["condition_num"].map(CODE_OF_ARM).to_numpy() == raw["Condition"].to_numpy()).all()
    assert (att["response"].astype(int).to_numpy() == raw["Attractiveness"].to_numpy()).all()
    est = rows[rows["task_num"] == 1]
    assert (est["condition_num"] == 0).all()
    assert set(est["pid"]) == set(sav.index[sav["Offer_estimate"].notna()])
    want = sav.loc[est["pid"], "Offer_estimate"].to_numpy()
    assert (est["response"].astype(int).to_numpy() == want).all()


@needs_built
def test_persona_is_the_sav(rows: pd.DataFrame, sav: pd.DataFrame) -> None:
    people = _people(rows)
    raw = sav.loc[people.index]
    assert (people["p"].map(lambda p: p["age"]).to_numpy() == raw["age"].to_numpy()).all()
    gender = people["p"].map(lambda p: p.get("gender"))
    want = raw["gender"].map({1: "Male", 2: "Female", 3: "Non-binary / third gender"})
    assert (gender.fillna("-").to_numpy() == want.fillna("-").to_numpy()).all()
    assert (people["pgsi"].to_numpy() == raw["PGSI_Total"].to_numpy()).all()
    for key, prefix in ((ONLINE, "O"), (IN_PERSON, "IP")):
        stems = ["sports_betting", "slots", "lottery", "poker", "blackjack", "roulette"]
        stems += ["scratchcards", "bingo", "other"]
        got = people["p"].map(lambda p, k=key: p["extra"].get(k, ""))
        ticked = raw[[f"{prefix}_{s}" for s in stems]].eq(1).to_numpy()
        want_l = [", ".join(f for f, t in zip(FORMS, row, strict=True) if t) for row in ticked]
        assert got.tolist() == want_l


# ---------------------------------------------------------------------------
# The paper's numbers from the built rows
# ---------------------------------------------------------------------------


@needs_built
def test_attractiveness(rows: pd.DataFrame) -> None:
    """Results: M = 3.75 [3.58, 3.92] without, 2.39 (SD 1.46) [2.22, 2.56] with the example;
    F(1, 583) = 125.97, eta squared .18; Levene F(1, 583) = 0.032."""
    w = _people(rows)
    a = {c: w.loc[w["arm"] == c, "attract"] for c in (0, 1)}
    assert {c: len(x) for c, x in a.items()} == {0: 291, 1: 294}
    for c, (m, lo, hi) in {0: (3.75, 3.58, 3.92), 1: (2.39, 2.22, 2.56)}.items():
        x = a[c]
        half = stats.t.ppf(0.975, len(x) - 1) * x.std() / np.sqrt(len(x))
        assert (round(x.mean(), 2), round(x.mean() - half, 2), round(x.mean() + half, 2)) == (
            m,
            lo,
            hi,
        )
    assert round(a[1].std(), 2) == 1.46
    # The paper prints SD 1.48 for the control arm; the data give 1.4747. Asserted, not
    # swallowed: the mean and both CI ends match, so it is the printed SD that is off.
    assert round(a[0].std(), 4) == 1.4747
    f = stats.f_oneway(a[0], a[1]).statistic
    assert round(f, 2) == 125.97
    grand = w["attract"].mean()
    between = sum(len(x) * (x.mean() - grand) ** 2 for x in a.values())
    assert round(between / ((w["attract"] - grand) ** 2).sum(), 2) == 0.18
    assert round(stats.levene(a[0], a[1], center="mean").statistic, 3) == 0.032
    # Swapping the arms' labels must break it: the check sees the assignment.
    assert round(a[1].mean(), 2) != 3.75


@needs_built
def test_comprehension(rows: pd.DataFrame) -> None:
    """Results: 269 under, 16 correct, 6 over; median 500; range 0-1500; Wilcoxon against 750,
    W = 1317.00, z = -13.97; PGSI < 2 (175) and >= 2 (116) underestimate 92.6% and 92.2%,
    both median 500, Mann-Whitney U = 10,578.50 on absolute deviation; H(3) = 3.98."""
    w = _people(rows)
    e = w.loc[w["arm"] == 0, "estimate"]
    assert e.notna().all() and w.loc[w["arm"] == 1, "estimate"].isna().all()
    assert ((e < 750).sum(), (e == 750).sum(), (e > 750).sum()) == (269, 16, 6)
    assert (e.median(), e.min(), e.max()) == (500, 0, 1500)
    d = (e - 750)[e != 750]
    ranks = stats.rankdata(d.abs())
    w_plus = ranks[d.to_numpy() > 0].sum()
    assert w_plus == 1317.0
    n = len(d)
    _, ties = np.unique(d.abs(), return_counts=True)
    var = n * (n + 1) * (2 * n + 1) / 24 - (ties**3 - ties).sum() / 48
    z = (w_plus - n * (n + 1) / 4) / np.sqrt(var)
    # SPSS's tie-corrected normal approximation; ours is -13.965, printed -13.97.
    assert abs(z - (-13.97)) <= 0.01
    pg = w.loc[e.index, "pgsi"]
    low, high = e[pg < 2], e[pg >= 2]
    assert (len(low), len(high)) == (175, 116)
    assert (
        round((low < 750).mean() * 100, 1) == 92.6 and round((high < 750).mean() * 100, 1) == 92.2
    )
    assert low.median() == high.median() == 500
    u = stats.mannwhitneyu((low - 750).abs(), (high - 750).abs()).statistic
    assert u == 10_578.5
    band = pd.cut(pg, [-1, 0, 2, 7, 27], labels=False)
    h = stats.kruskal(*[(e - 750).abs()[band == k] for k in range(4)]).statistic
    assert round(h, 2) == 3.98


@needs_built
def test_pgsi_and_ordinal_logit(rows: pd.DataFrame) -> None:
    """PGSI M = 2.32 (SD 3.73); 275 / 141 / 108 / 61 no / low / moderate / high risk. Ordinal
    logit of attractiveness on control, PGSI and their product: B = 1.88, 0.073, -0.112."""
    w = _people(rows)
    assert (round(w["pgsi"].mean(), 2), round(w["pgsi"].std(), 2)) == (2.32, 3.73)
    band = pd.cut(w["pgsi"], [-1, 0, 2, 7, 27], labels=False)
    assert band.value_counts().sort_index().tolist() == [275, 141, 108, 61]
    ctrl = (w["arm"] == 0).to_numpy(dtype=float)
    pg = w["pgsi"].to_numpy(dtype=float)
    x = np.column_stack([ctrl, pg, ctrl * pg])
    y = w["attract"].to_numpy()

    def nll(theta: np.ndarray) -> float:
        cuts = np.r_[-np.inf, np.cumsum(np.r_[theta[0], np.exp(theta[1:5])]), np.inf]
        eta = x @ theta[5:]
        upper = 1 / (1 + np.exp(-(cuts[y] - eta)))
        lower = 1 / (1 + np.exp(-(cuts[y - 1] - eta)))
        return float(-np.log(upper - lower).sum())

    fit = optimize.minimize(nll, np.r_[-2.0, 0, 0, 0, 0, 0, 0, 0], method="BFGS")
    b = fit.x[5:]
    assert (round(b[0], 2), round(b[1], 3), round(b[2], 3)) == (1.88, 0.073, -0.112)


@needs_built
def test_table_1_and_randomisation_checks(rows: pd.DataFrame) -> None:
    """Table 1 by arm (control, worked example), and the Procedure's balance tests."""
    w = _people(rows)
    p = w["p"]

    def by_arm(values: pd.Series) -> dict[str, tuple[int, int]]:
        tab = pd.crosstab(values, w["arm"])
        return {k: (int(tab.loc[k, 0]), int(tab.loc[k, 1])) for k in tab.index}

    gender = p.map(lambda q: q.get("gender") or "Prefer not to say")
    assert by_arm(gender) == {
        "Male": (165, 183),
        "Female": (125, 110),
        "Prefer not to say": (1, 1),
    }
    assert by_arm(p.map(lambda q: q["ethnicity"])) == {
        "White": (258, 259),
        "Black, Black British, Caribbean or African": (12, 13),
        "Asian or Asian British": (8, 15),
        "Mixed or Multiple ethnic groups": (11, 6),
        "Other ethnic group": (2, 1),
    }
    freq = p.map(lambda q: q["extra"]["how_often_do_you_gamble"])
    assert by_arm(freq) == {
        "Hardly ever": (74, 79),
        "Monthly": (83, 93),
        "Weekly": (115, 99),
        "Everyday": (19, 23),
    }
    table = {
        ONLINE: [(209, 205), (135, 127), (156, 174), (47, 53), (68, 70), (67, 80), (91, 87)],
        IN_PERSON: [(49, 54), (62, 55), (88, 88), (52, 46), (42, 41), (42, 41), (114, 119)],
    }
    table[ONLINE] += [(84, 77), (41, 37)]
    table[IN_PERSON] += [(64, 56), (47, 42)]
    for key, want in table.items():
        ticked = p.map(lambda q, k=key: q["extra"].get(k, "").split(", "))
        got = [
            tuple(int(ticked[w["arm"] == c].map(lambda t, f=form: f in t).sum()) for c in (0, 1))
            for form in FORMS
        ]
        assert got == want, key
    age = p.map(lambda q: q["age"])
    assert (round(age.mean(), 1), round(age.std(), 1)) == (42.2, 12.1)
    # Table 1 prints the arms' ages as 42 (12.2) and 41.8 (11.8), which cannot both hold
    # beside its own total of 42.2 over 291 and 294 people; the data give 42.3 (12.3) and
    # 42.1 (11.8), and the Procedure's t(583) = 0.16 is 0.13 here. Asserted, not widened.
    assert (
        round(age[w["arm"] == 0].mean(), 1) == 42.3 and round(age[w["arm"] == 1].mean(), 1) == 42.1
    )
    assert round((291 * 42.0 + 294 * 41.8) / 585, 1) != 42.2
    # Randomisation checks (Procedure).
    chi = {
        "gender": (gender, 1.87),
        "ethnicity": (p.map(lambda q: q["ethnicity"]), 3.96),
        "frequency": (freq, 2.29),
    }
    for name, (values, want_chi) in chi.items():
        got_chi = stats.chi2_contingency(pd.crosstab(values, w["arm"]))[0]
        assert round(got_chi, 2) == want_chi, name
    t = stats.ttest_ind(w.loc[w["arm"] == 0, "pgsi"], w.loc[w["arm"] == 1, "pgsi"]).statistic
    assert round(t, 2) == 0.92
