"""The unseen-studies split (scripts/make_splits.py, data/catalog/splits/)."""

from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SPLITS = ROOT / "data" / "catalog" / "splits"

_spec = importlib.util.spec_from_file_location("make_splits", ROOT / "scripts" / "make_splits.py")
assert _spec and _spec.loader
make_splits = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(make_splits)

# Three tests here load the whole corpus (about 4 GB each). One worker runs them all, one
# after another, under `--dist loadgroup` (pyproject.toml); make_splits.corpus_lock()
# keeps any other process (a builder, an export) from loading it at the same time.
pytestmark = pytest.mark.xdist_group("corpus")

MAPPING = json.loads((SPLITS / "studies_mapping.json").read_text())
STUDY_OF = json.loads((SPLITS / "study_of_recipe.json").read_text())


def test_committed_split_is_what_the_script_makes() -> None:
    for name, text in make_splits.outputs().items():
        assert (SPLITS / name).read_text() == text, f"{name} is stale: run scripts/make_splits.py"


def test_every_recipe_is_on_exactly_one_side() -> None:
    seen, unseen = set(MAPPING["seen"]), set(MAPPING["unseen"])
    excluded = set(make_splits.EXCLUDED)
    assert not seen & unseen
    assert not (seen | unseen) & excluded
    assert set(STUDY_OF.values()) == seen | unseen | excluded
    assert {p.stem for p in (ROOT / "recipes").glob("*.yaml")} == set(STUDY_OF)


def test_experiments_sharing_people_or_design_stay_together() -> None:
    together = [
        ("ukds_6849_vig_housework_w5", "ukds_6849_vig_housework_w6"),  # one IP expt, two waves
        ("ukds_6849_eq5d3l_w11", "ukds_6849_eq5d5l_w11"),  # one IP experiment, two arms
        ("del_panel_w4_cost_of_living", "del_panel_w4_east_africa_drought"),  # one DEL survey
        ("35M5CV_bbc", "35M5CV_lodger"),  # one deposit
    ]
    for a, b in together:
        assert STUDY_OF[a] == STUDY_OF[b], (a, b)
    assert STUDY_OF["del_panel_w4_cost_of_living"] != STUDY_OF["del_panel_w3_leadership"]


def test_socsci210_sides_are_kept_for_shared_tess_studies() -> None:
    ours = set(STUDY_OF.values())
    unseen = set(MAPPING["unseen"])
    shared_unseen = ours & make_splits.SOCSCI210_UNSEEN
    shared_seen = ours & make_splits.SOCSCI210_SEEN
    # The eight shared held-out studies built before the Eval build-out (25 Nov
    # 2026) must stay; every one built since joins them. Pinning only the old
    # eight keeps the regression guard without failing each new Eval build.
    assert {"3muqx", "5hqan", "7jt2f", "8ctbk", "a5v96", "c5r2f", "rpw4u", "xtvu5"} <= shared_unseen
    assert shared_unseen <= unseen
    assert not shared_seen & unseen


def test_every_source_is_in_the_test_set_at_about_the_set_share() -> None:
    studies = make_splits.experiments_by_study()

    def stratum(e: dict) -> str:
        return make_splits.STRATUM.get(str(e["source"]), str(e["source"]))

    for source in {stratum(e) for e in studies.values()}:
        ids = [s for s, e in studies.items() if stratum(e) == source]
        held = [s for s in ids if s in MAPPING["unseen"]]
        assert held, f"no {source} study is unseen"
        # A source with n studies can only hold back multiples of 1/n, so the
        # tolerance is never tighter than that step. Zenodo arrived with 3 studies
        # (16 Nov 2026), where the nearest possible share is 1/3, and a flat 0.1
        # failed every split there could be.
        tolerance = max(0.1, 1 / len(ids))
        # SocSci210's held-out studies are unseen whatever the share (they keep
        # SocSci210's side), and the script then draws no more from that source
        # once they fill its target. With the Eval set built (25 Nov 2026) TESS
        # sits above the share for that reason alone. The split is sticky (a
        # study drawn unseen earlier stays unseen, never redrawn), so beyond the
        # forced studies only earlier draws may be held out: the forced ones must
        # all be there, and the held-out count may exceed the share only by them.
        forced = [s for s in ids if s in make_splits.SOCSCI210_UNSEEN]
        target = round(make_splits.UNSEEN_SHARE * len(ids))
        if len(forced) >= target:
            assert set(forced) <= set(held), source
            assert len(set(held) - set(forced)) <= target, source
            continue
        assert abs(len(held) / len(ids) - make_splits.UNSEEN_SHARE) < tolerance, source


def test_excluding_a_study_moves_no_other_study() -> None:
    studies = make_splits.experiments_by_study()
    with_all = make_splits.split(studies)
    saved = dict(make_splits.EXCLUDED)
    make_splits.EXCLUDED.clear()
    try:
        without = make_splits.split(studies)
    finally:
        make_splits.EXCLUDED.update(saved)
    for side in ("seen", "unseen"):
        assert set(with_all[side]) == set(without[side]) - set(saved), side


def test_hidden_text_never_reaches_train() -> None:
    rows = make_splits.rows_by_experiment()
    for name, (number, text, _) in make_splits.HIDE.items():
        mapping = json.loads((SPLITS / name).read_text())
        for experiment, sides in mapping.items():
            df = make_splits.numbered_rows(rows[experiment])
            train = set(df.loc[sides["train"], text])
            held = set(df.loc[sides["eval"], text])
            assert not train & held, (name, experiment)  # the rule itself, on the text
            assert sorted(sides["train"] + sides["eval"]) == list(range(len(df))), experiment
            unit = make_splits.units(df, number, text)
            n = unit.nunique()
            assert n >= make_splits.MIN_GROUPS, (name, experiment)
            hidden = unit[sides["eval"]].nunique()
            assert hidden == max(1, int(make_splits.HIDDEN_SHARE * n + 0.5)), experiment
        eligible = {
            e
            for e, df in rows.items()
            if make_splits.units(df, number, text).nunique() >= make_splits.MIN_GROUPS
            and STUDY_OF[e] not in make_splits.EXCLUDED
        }
        assert set(mapping) == eligible, name


def test_same_screen_recipes_hide_the_same_texts() -> None:
    """A survey fielded twice hides one set of screens in both waves (SAME_SCREENS)."""
    rows = make_splits.rows_by_experiment()
    for name, (_, text, _) in make_splits.HIDE.items():
        mapping = json.loads((SPLITS / name).read_text())
        for follower, leader in make_splits.SAME_SCREENS.items():
            if follower not in mapping:
                continue
            texts = {}
            for e in (leader, follower):
                df = make_splits.numbered_rows(rows[e])
                texts[e] = {s: set(df.loc[mapping[e][s], text]) for s in ("train", "eval")}
            assert texts[follower]["eval"] == texts[leader]["eval"], (name, follower)
            assert not texts[follower]["train"] & texts[leader]["eval"], (name, follower)
            assert not texts[leader]["train"] & texts[follower]["eval"], (name, follower)


def test_numbers_sharing_text_are_one_unit() -> None:
    import pandas as pd

    df = pd.DataFrame({"n": [0, 1, 2, 3, 4], "t": ["a", "a", "b", "c", "b"]})
    assert make_splits.units(df, "n", "t").tolist() == [0, 0, 2, 3, 2]


def test_export_puts_each_study_on_its_split_side() -> None:
    import sys

    import pandas as pd

    sys.path.insert(0, str(ROOT / "scripts"))
    import export

    mapping = {"seen": ["a", "b"], "unseen": ["c"]}
    sides = export.side_of(pd.Series(["a", "c", "b", "x"]), mapping).tolist()
    assert sides[:3] == ["train", "eval", "train"]
    assert pd.isna(sides[3])  # in neither list (excluded): in neither file


def test_adding_a_study_moves_no_committed_study() -> None:
    """rich (19 Nov 2026): each open-archive build reshuffled which studies were held out,
    so CUPID went from test to train. A committed study keeps its side whatever is added."""
    studies = make_splits.experiments_by_study()
    before = make_splits.committed_sides()
    assert before, "no committed mapping; this test would pass vacuously"
    for source in ("zenodo", "researchbox", "tess"):
        grown = dict(studies)
        for i in range(7):
            grown[f"zz_new_{source}_{i}"] = {"source": source, "recipes": []}
        after = make_splits.split(grown)
        sides = {s: side for side in ("seen", "unseen") for s in after[side]}
        moved = sorted(s for s, side in before.items() if s in sides and sides[s] != side)
        assert not moved, (source, moved)


def test_v18_moves_only_studies_no_export_carried() -> None:
    """rich (18 Dec 2026, LEDGER 162): six studies built after v17 moved to unseen for v18.
    Each must be unseen now, and none may be a study an earlier export trained on."""
    for study in make_splits.V18_UNSEEN:
        assert study in MAPPING["unseen"], study
    v17 = json.loads(
        subprocess.run(
            ["git", "show", "015f0bc:data/catalog/dataset_membership.json"],
            cwd=make_splits.ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    )["recipes"]
    carried = {e["study"] for e in v17.values() if e.get("dataset") == "core"}
    assert not carried & make_splits.V18_UNSEEN, carried & make_splits.V18_UNSEEN
    # The moved set alone is not enough: a draft V18_UNSEEN listing manylabs2 was run once,
    # wrote it into studies_mapping.json, and the sticky rule then kept it unseen after it
    # was taken out of the set (18 Dec 2026). So also: every study v17 trained on is seen.
    trained = {e["study"] for e in v17.values() if e.get("side") == "train"}
    leaked = sorted(trained & set(MAPPING["unseen"]))
    assert not leaked, f"studies v17 trained on are now unseen: {leaked}"
