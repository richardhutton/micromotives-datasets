"""The osf_s4kwv image recipes (Claassen and Papies 2023, bottled-water adverts, UK) and checks.

- the recipes, derived data files and image-catalogue entries are what the generator writes;
- the generator's instrument check fails when an arm's pictures, a prompt or a label is wrong;
- each arm quotes its own pictures' words, and the arms differ only by their adverts;
- every built answer and arm equals the Qualtrics export, read here independently;
- the paper's Table 1 is reproduced from the BUILT rows: arm Ns, means and SDs of
  attractiveness, desire, the anticipated reward and health composites and the drinking
  simulations, the Welch t statistics, and the Exp. 1 choice counts. Coefficients cannot see an
  advert's words (ledger: EFXNLX); they check the assignment, the outcome mapping and the coding.

Tests needing the gitignored deposit or the build skip without them.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

import pandas as pd
import pytest
from scipy import stats  # type: ignore[import-untyped]

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_s4kwv.py"
RAW = REPO / "data" / "raw" / "osf_s4kwv"
BUILT = REPO / "data" / "processed" / "images"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_s4kwv", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen_osf_s4kwv"] = mod  # dataclasses need the module registered
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not (RAW / "authors_rdata_csv").exists(), reason="not fetched")


def _built(name: str) -> Path:
    return BUILT / f"osf_s4kwv_{name}.parquet"


needs_built = pytest.mark.skipif(
    not all(_built(n).exists() for n in ("exp4", "exp4_choice", "exp5", "exp6"))
    or not (RAW / "authors_rdata_csv").exists(),
    reason="osf_s4kwv not built",
)

# Written out here, not read from the generator.
ARM = {0: "sim", 1: "health", 2: "control"}
BLOCK = {
    "exp4": {"Sim_Enhanced": 0, "Health_Focused": 1, "Control_Insurance": 2},
    "exp5": {"Sim_Enhanced": 0, "Health_Focused": 1, "Control_Insurance": 2},
    "exp6": {"Sim_Enhanced": 0, "Health_Focused": 1, "Control": 2},
}
EXPORT = {
    "exp4": "Experiment 1/Data and results/Raw_qualtrics_data_exp4_an.csv",
    "exp5": "Experiment 2/Data and results/Raw_qualtrics_data_exp5_an.csv",
    "exp6": "Experiment 3/Data and results/Raw_qualtrics_data_exp6_an.csv",
}
_REWARD = ["water_reward_1", "water_reward_2", "water_reward_4", "water_reward_5"]
_HEALTH = ["water_health_1", "water_health_2", "water_health_3"]
_SENS = ["water_sens _1", "water_sens _5", "water_sens _6"]
# task_num -> export column, in each experiment's page order.
VARS = {
    "exp4": [*_REWARD, "water_attr_1", "water_des_1", *_HEALTH],
    "exp5": ["water_des_1", *_SENS, *_REWARD, *_HEALTH],
    "exp6": [*_SENS, "water_des_1", *_REWARD, *_HEALTH],
}
N = {"exp4": 984, "exp5": 785, "exp6": 907}
ARM_N = {
    "exp4": {"control": 328, "health": 328, "sim": 328},
    "exp5": {"control": 261, "health": 259, "sim": 265},
    "exp6": {"control": 302, "health": 303, "sim": 302},
}

# Table 1 of the paper: M (SD) for control, health-focused, simulation-enhancing, and the Welch t
# for control vs sim, health vs sim, control vs health (absolute values; the paper's signs follow
# R's factor order). WTP is not built.
TABLE1: dict[str, dict[str, tuple[tuple[float, float], ...]]] = {
    "exp4": {
        "attractiveness": ((49.5, 28.3), (47.8, 27.5), (49.1, 26.4)),
        "reward": ((66.9, 21.3), (67.9, 20.1), (69.8, 20.4)),
        "health": ((86.5, 16.3), (80.2, 18.8), (82.5, 18.8)),
        "desire": ((56.6, 29.6), (54.1, 30.2), (56.3, 29.3)),
    },
    "exp5": {
        "reward": ((67.6, 21.7), (68.7, 19.9), (70.0, 20.8)),
        "health": ((86.3, 17.7), (81.0, 19.3), (84.5, 16.7)),
        "desire": ((57.6, 29.9), (57.1, 28.6), (58.5, 28.8)),
        "simulations": ((63.1, 26.4), (60.6, 26.0), (63.6, 27.5)),
    },
    "exp6": {
        # The paper prints SD 21.2 for the simulation-enhancing arm; the data, ours and the
        # authors' analysed file alike, give 21.14. Asserted as the data's value.
        "reward": ((67.1, 19.9), (68.5, 19.3), (69.2, 21.1)),
        "health": ((84.4, 17.4), (82.3, 18.2), (84.2, 17.5)),
        "desire": ((61.8, 28.8), (61.9, 28.0), (62.8, 29.0)),
        "simulations": ((62.9, 25.7), (63.4, 25.5), (63.0, 25.5)),
    },
}
WELCH: dict[str, dict[str, tuple[float, float, float]]] = {
    "exp4": {
        # The paper prints t = -0.80 for control vs health; the data, ours and the authors' own
        # analysed file alike, give 0.789. Asserted as the data's value, not widened to swallow it.
        "attractiveness": (0.20, 0.62, 0.79),
        "reward": (1.83, 1.20, 0.67),
        "health": (2.86, 1.62, 4.58),
        "desire": (0.15, 0.95, 1.09),
    },
    "exp5": {
        "reward": (1.25, 0.73, 0.56),
        "health": (1.20, 2.20, 3.24),
        "desire": (0.33, 0.56, 0.22),
        "simulations": (0.17, 1.28, 1.13),
    },
    "exp6": {
        "reward": (1.26, 0.45, 0.85),
        "health": (0.12, 1.32, 1.45),
        "desire": (0.40, 0.36, 0.05),
        "simulations": (0.05, 0.21, 0.26),
    },
}
CHOICE = {"control": (247, 81), "health": (250, 78), "sim": (247, 81)}  # water, Coca-Cola


@pytest.fixture(scope="module")
def built() -> dict[str, pd.DataFrame]:
    out = {}
    for name in ("exp4", "exp4_choice", "exp5", "exp6"):
        r = pd.read_parquet(_built(name))
        assert r["participant_id"].str.startswith("osf_s4kwv:").all()
        r["rid"] = r["participant_id"].str.split(":").str[1]
        r["value"] = r["response"].astype(float)
        out[name] = r
    return out


def _export(name: str) -> pd.DataFrame:
    df = pd.read_csv(RAW / EXPORT[name], skiprows=[1, 2], dtype=str)
    return df.set_index("ResponseId")


def _wide(r: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    wide = r.pivot(index="rid", columns="task_num", values="value")
    arm = r.groupby("rid")["condition_num"].first().map(ARM)
    return wide, arm


# ---------------------------------------------------------------------------
# The recipes as text, and the generator's own checks
# ---------------------------------------------------------------------------


@needs_raw
def test_generator_reproduces_recipes_data_and_catalogue() -> None:
    for path, text in gen.outputs().items():
        assert path.read_text() == text, path
    assert gen.catalogue_matches()


@needs_raw
def test_instrument_check_catches_swapped_pictures_and_changed_words(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Mutations of the generator's inputs that the .qsf check must refuse."""
    for e in gen.EXPERIMENTS:
        gen.check_instrument(e)  # the real thing passes
    e = gen.EXP4
    loops = {**e.loops, 1: [e.loops[2][0], *e.loops[1][1:]], 2: [e.loops[1][0], *e.loops[2][1:]]}
    with pytest.raises(AssertionError):
        gen.check_instrument(gen.Experiment(**{**e.__dict__, "loops": loops}))
    prompt = {**gen.PROMPT, "sim": gen.PROMPT["sim"].replace("mouth", "throat")}
    monkeypatch.setattr(gen, "PROMPT", prompt)
    with pytest.raises(AssertionError):
        gen.check_instrument(e)
    monkeypatch.undo()
    desire = gen.Outcome(**{**gen.DESIRE.__dict__, "labels": ("Not at all", "Extremely")})
    outcomes = [desire if o is gen.DESIRE else o for o in e.outcomes]
    with pytest.raises(AssertionError):
        gen.check_instrument(gen.Experiment(**{**e.__dict__, "outcomes": outcomes}))
    # A slider declared whole-number that took one decimal (the simulations) is refused.
    sens = [gen.Outcome(**{**o.__dict__, "decimals": 0}) for o in gen.SENS]
    outcomes = [*e.outcomes]
    e5 = gen.EXP5
    outcomes = [sens[gen.SENS.index(o)] if o in gen.SENS else o for o in e5.outcomes]
    with pytest.raises(AssertionError):
        gen.check_instrument(gen.Experiment(**{**e5.__dict__, "outcomes": outcomes}))


@needs_raw
def test_sample_rules_must_match_the_authors_file() -> None:
    """The re-derived exclusions equal the authors' analysed ids, and dropping a rule breaks it."""
    for e in gen.EXPERIMENTS:
        assert gen.rule_sample(e, gen.export(e)) == set(gen.authors_ids(e))
    df = gen.export(gen.EXP6)
    df.loc[df["ResponseId"] == "R_1hFhsY8fGcWIxHu", "Finished"] = "TRUE"
    assert gen.rule_sample(gen.EXP6, df) != set(gen.authors_ids(gen.EXP6))


def test_arms_quote_their_pictures_and_differ_only_by_their_adverts() -> None:
    cat = images_mod.load()
    for name, n_ads in (("exp4", 3), ("exp5", 3), ("exp6", 6), ("exp4_choice", 3)):
        rec = load(REPO / "recipes" / "images" / f"osf_s4kwv_{name}.yaml")
        tails = set()
        for arm in rec.condition.arms:
            assert arm.raw is not None
            assert arm.factors == {"advert": gen.ARM_NAMES[arm.raw]}
            assert arm.condition_num == arm.raw - 1
            quoted = arm.text.split('"')[1::2]
            words = [cat[i].text_in_image for i in arm.images]
            assert quoted == words, (name, arm.raw)
            assert arm.images[n_ads] == "osf_s4kwv_bottle"
            assert len(arm.images) == n_ads + 1 + (name == "exp4_choice")
            assert arm.text.count("<image>") == len(arm.images)
            assert arm.text.startswith(
                "(shown one per page, in a random order; the order was not recorded)\n\n- "
            )
            tails.add(arm.text.split("You have finished viewing all the advertisements.")[1])
        assert len(tails) == 1, "the pages after the adverts are the same in every arm"
        if name == "exp6":
            fillers = {tuple(a.images[:3]) for a in rec.condition.arms}
            assert fillers == {tuple(f"osf_s4kwv_exp6_filler{k}" for k in (1, 2, 3))}


def test_no_click_mechanics_and_no_willingness_to_pay() -> None:
    for name in ("exp4", "exp5", "exp6", "exp4_choice"):
        rec = load(REPO / "recipes" / "images" / f"osf_s4kwv_{name}.yaml")
        texts = [rec.condition.shared_context or ""] + [a.text for a in rec.condition.arms]
        assert not any("Click" in t or ">>" in t for t in texts)
        assert all(o.var != "water_WTP_1" for o in rec.outcomes)
        assert "water_WTP_1" in rec.condition.considered_and_rejected


@needs_raw
def test_catalogued_files_are_the_fielded_qualtrics_graphics() -> None:
    cat = json.loads((REPO / "data" / "catalog" / "images.json").read_text())
    mine = {k: v for k, v in cat.items() if k.startswith("osf_s4kwv_")}
    assert len(mine) == 32
    for entry in mine.values():
        path = REPO / "data" / entry["file"]
        im = path.stem
        assert path.parent == gen.GRAPHICS
        assert images_mod.sha256_of(path) == entry["sha256"] == gen.GRAPHIC_SHA256[im]
        assert f"IM={im}" in entry["source"]


# ---------------------------------------------------------------------------
# Built rows against the export
# ---------------------------------------------------------------------------


@needs_built
def test_every_answer_and_arm_is_the_export(built: dict[str, pd.DataFrame]) -> None:
    for name in ("exp4", "exp5", "exp6"):
        r = built[name]
        raw = _export(name)
        assert r["rid"].nunique() == N[name]
        assert len(r) == N[name] * len(VARS[name])
        sub = raw.loc[r["rid"]]
        want_arm = sub["FL_1259_DO"].map(BLOCK[name]).to_numpy()
        assert (r["condition_num"].to_numpy() == want_arm).all()
        for t, var in enumerate(VARS[name]):
            rows = r[r["task_num"] == t]
            want = pd.to_numeric(raw.loc[rows["rid"], var]).to_numpy()
            assert (rows["value"].to_numpy() == want).all(), (name, var)
    c = built["exp4_choice"]
    want = _export("exp4").loc[c["rid"], "choice"].map({"Aquaviva water": 1, "Coca Cola": 2})
    assert (c["value"].to_numpy() == want.to_numpy()).all()


@needs_built
def test_persona_is_the_export(built: dict[str, pd.DataFrame]) -> None:
    for name in ("exp4", "exp5", "exp6"):
        r = built[name]
        people = r.groupby("rid")["persona"].first().map(json.loads)
        raw = _export(name).loc[people.index]
        gender = people.map(lambda p: p.get("gender") or "-")
        want = raw["gender"].where(raw["gender"] != "Other/Prefer not to say", "-")
        assert (gender == want).all()
        assert (
            people.map(lambda p: p["extra"]["country_of_residence"]) == raw["currently_living"]
        ).all()
        thirst = people.map(lambda p: p["extra"]["thirst_before_the_adverts"].split(" ")[0])
        assert (thirst == raw["thirst_2"]).all()
        tap = people.map(lambda p: p["extra"]["usual_consumption_of_tap_water"].split(" ")[0])
        assert (tap == raw["frequency_2"]).all()
        assert people.map(lambda p: p.get("age") is None).sum() == (name == "exp4")


@needs_built
def test_composites_equal_the_authors_file(built: dict[str, pd.DataFrame]) -> None:
    """Reward and health are the means of their items in the authors' own analysed file too."""
    items = {
        "exp4": {"reward": [0, 1, 2, 3], "health": [6, 7, 8], "desire": [5], "attractiveness": [4]},
        "exp5": {"reward": [4, 5, 6, 7], "health": [8, 9, 10], "desire": [0]},
        "exp6": {"reward": [4, 5, 6, 7], "health": [8, 9, 10], "desire": [3]},
    }
    for name, measures in items.items():
        wide, _ = _wide(built[name])
        a = pd.read_csv(RAW / "authors_rdata_csv" / f"p3_{name}.csv").set_index("response_id")
        a = a.loc[wide.index]
        for m, cols in measures.items():
            assert (wide[cols].mean(axis=1) - a[m]).abs().max() < 1e-9, (name, m)


# ---------------------------------------------------------------------------
# The paper's Table 1 from the built rows
# ---------------------------------------------------------------------------


def _measures(name: str, wide: pd.DataFrame) -> dict[str, pd.Series]:
    if name == "exp4":
        return {
            "attractiveness": wide[4],
            "reward": wide[[0, 1, 2, 3]].mean(axis=1),
            "health": wide[[6, 7, 8]].mean(axis=1),
            "desire": wide[5],
        }
    s = [1, 2, 3] if name == "exp5" else [0, 1, 2]
    desire = 0 if name == "exp5" else 3
    return {
        "reward": wide[[4, 5, 6, 7]].mean(axis=1),
        "health": wide[[8, 9, 10]].mean(axis=1),
        "desire": wide[desire],
        # The authors' composite is (item 1 + item 5 + item 5) / 3: their Rmd (exp5 line 251,
        # exp6 line 432) adds "I imagine its taste" twice and leaves out "I Imagine what it
        # will feel like in my mouth". Their Table 1 is reproduced only by that formula, which
        # pins each built item to its column; the three-item mean is the correct composite.
        "simulations": (wide[s[0]] + 2 * wide[s[1]]) / 3,
    }


@needs_built
def test_paper_table1_means_sds_and_welch_t(built: dict[str, pd.DataFrame]) -> None:
    for name in ("exp4", "exp5", "exp6"):
        wide, arm = _wide(built[name])
        assert arm.value_counts().to_dict() == ARM_N[name]
        for m, v in _measures(name, wide).items():
            g = {a: v[arm == a] for a in ("control", "health", "sim")}
            for (want_m, want_sd), a in zip(
                TABLE1[name][m], ("control", "health", "sim"), strict=True
            ):
                assert abs(g[a].mean() - want_m) <= 0.05 + 1e-9, (name, m, a, g[a].mean())
                assert abs(g[a].std() - want_sd) <= 0.05 + 1e-9, (name, m, a, g[a].std())
            pairs = (("control", "sim"), ("health", "sim"), ("control", "health"))
            for (x, y), want_t in zip(pairs, WELCH[name][m], strict=True):
                t = stats.ttest_ind(g[x], g[y], equal_var=False).statistic
                assert abs(abs(t) - want_t) <= 0.005 + 1e-9, (name, m, x, y, t)


@needs_built
def test_the_three_item_simulations_mean_does_not_give_the_paper(
    built: dict[str, pd.DataFrame],
) -> None:
    """The other direction: the correct composite misses Table 1, so the test above has teeth."""
    wide, arm = _wide(built["exp5"])
    v = wide[[1, 2, 3]].mean(axis=1)
    assert abs(v[arm == "health"].mean() - 60.6) > 0.5


@needs_built
def test_paper_exp1_choice_counts(built: dict[str, pd.DataFrame]) -> None:
    c = built["exp4_choice"]
    arm = c["condition_num"].map(ARM)
    for a, (water, cola) in CHOICE.items():
        got = c.loc[arm == a, "value"].value_counts().to_dict()
        assert got == {1.0: water, 2.0: cola}, a
