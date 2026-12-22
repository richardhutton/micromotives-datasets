"""The osf_6bjsn recipe (IMG225: consensus, inoculation and misinformation over a week).

The generator reshapes the deposit to one row per person per wave and writes each wave's
condition as everything that person had been shown by then; these tests stop a hand edit
drifting from it, and check the facts the rows rest on:

- T1 shows the cover story only, each T2 text extends T1's, each T3 text extends its own
  group's T2, and the pictures and inoculation text sit in exactly the arms that saw them;
- no row names "Part 1" or "Part 2", and the only time gap stated is the commitment item's;
- each person has one arm per wave, consistent with their group across waves;
- the built rows reproduce the Supplement's Tables 1-3 (perceived consensus by condition at
  T1, T2 and T3: n, mean, SD) and its Information S4 sample composition at T1 and T3.

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_osf_6bjsn.py"
RECIPE = REPO / "recipes" / "images" / "osf_6bjsn.yaml"
RAW = REPO / "data" / "raw" / "osf_6bjsn"
BUILT = REPO / "data" / "processed" / "images" / "osf_6bjsn.parquet"


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_osf_6bjsn", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not (RAW / "Part1.qsf").exists(), reason="osf_6bjsn not fetched")
needs_built = pytest.mark.skipif(
    not (BUILT.exists() and (RAW / "Part1.qsf").exists()), reason="osf_6bjsn not built"
)
GROUP_OF_T3_ARM = {4: "Control", 5: "Consensus", 6: "Balanced", 7: "Inoculation"}


@needs_raw
def test_recipe_is_what_the_generator_writes() -> None:
    assert RECIPE.read_text() == gen.render()


@needs_raw
def test_the_coded_spreadsheet_is_what_prep_derives() -> None:
    coded = pd.read_excel(RAW / gen.DATA_FILE)
    pd.testing.assert_frame_equal(gen.prep(), coded, check_dtype=False)


@needs_raw
def test_catalogue_entries_are_what_the_generator_derives() -> None:
    cat = images_mod.load()
    for image_id, entry in gen.catalogue_entries().items():
        assert cat[image_id].model_dump() == entry, image_id


@needs_raw
def test_every_quoted_word_was_read_by_ocr_or_by_eye() -> None:
    read = json.loads((RAW / "ocr.json").read_text())
    assert gen.ocr_problems(read) == []


@needs_raw
def test_ocr_check_fails_on_a_word_not_in_the_picture() -> None:
    read = json.loads((RAW / "ocr.json").read_text())
    words = gen.PICTURES["misinformation"]["words"]
    gen.PICTURES["misinformation"]["words"] = [*words, "CHEMISTRY"]
    try:
        assert any("'CHEMISTRY'" in p for p in gen.ocr_problems(read))
    finally:
        gen.PICTURES["misinformation"]["words"] = words
    assert gen.ocr_problems(read) == []


def test_each_wave_extends_what_came_before() -> None:
    arms = {a.condition_num: a for a in load(RECIPE).condition.arms}
    assert sorted(arms) == list(range(8))
    t1 = arms[0].text
    assert arms[0].images == [] and images_mod.IMAGE_MARKER not in t1
    for t2 in (1, 2, 3):
        assert arms[t2].text.startswith(t1 + "\n\n")
    for t3, t2 in ((4, 1), (5, 2), (6, 2), (7, 3)):
        assert arms[t3].text.startswith(arms[t2].text + "\n\n"), t3
        assert arms[t3].factors["first_session"] == arms[t2].factors["first_session"]


def test_pictures_and_inoculation_sit_where_they_were_shown() -> None:
    arms = {a.condition_num: a for a in load(RECIPE).condition.arms}
    cons, mis = "osf_6bjsn_consensus", "osf_6bjsn_misinformation"
    want = {0: [], 1: [], 2: [cons], 3: [cons], 4: [], 5: [cons], 6: [cons, mis], 7: [cons, mis]}
    for code, images in want.items():
        arm = arms[code]
        assert arm.images == images, code
        assert arm.text.count(images_mod.IMAGE_MARKER) == len(images), code
        assert ("Oregon Petition" in arm.text) == (code in (3, 7)), code
        assert ("A statement above a petition card" in arm.text) == (code in (6, 7)), code
        assert ("drag & drop" in arm.text) == (code in (1, 4)), code
        assert ("In the follow-up:" in arm.text) == (code >= 4), code
    cat = images_mod.load()
    for image_id, lead in ((cons, gen.CONSENSUS_LEAD), (mis, gen.MISINFO_LEAD)):
        quoted = f'{lead} "{cat[image_id].text_in_image}" {images_mod.IMAGE_MARKER}'
        assert all(quoted in a.text for a in arms.values() if image_id in a.images)


def test_no_row_names_a_part_and_the_gap_is_the_instruments() -> None:
    for arm in load(RECIPE).condition.arms:
        assert "Part 1" not in arm.text and "Part 2" not in arm.text
        for word in ("day", "days", "week later", "weeks"):
            assert f" {word} " not in arm.text, (arm.condition_num, word)
        if arm.condition_num >= 4:
            assert arm.text.count("in 1 week") == 1


@needs_raw
def test_the_commitment_item_and_thank_you_pages_are_the_instruments() -> None:
    gen.check_instrument()  # raises on any drift in the .qsf files
    assert "2) " + gen.COMMITMENT_ITEM in gen.qtext("part1", "QID1")


@needs_raw
def test_wave_wordings_are_each_waves_own() -> None:
    rec = load(RECIPE)
    arms = {a.condition_num: a for a in rec.condition.arms}
    belief = rec.outcomes[0]
    assert belief.question.startswith("What do you think: How strongly")
    assert rec.outcome_text_for(belief, arms[2]).startswith("How strongly")
    assert rec.outcome_text_for(belief, arms[6]).startswith("What do you think: How strongly")
    assert "I strongly believe that climate change is NOT" in rec.outcome_text_for(belief, arms[6])
    assert "I strongly believe that climate change" not in rec.outcome_text_for(belief, arms[0])
    psc = rec.outcomes[2]
    assert (psc.scale.min, psc.scale.max, psc.scale.mid_label) == (0, 100, None)


def _built() -> pd.DataFrame:
    rows = pd.read_parquet(BUILT)
    rows["pid"] = rows["participant_id"].str.removeprefix("osf_6bjsn:").astype(int)
    rows["wave"] = rows["condition_num"].map(lambda c: 1 if c == 0 else 2 if c <= 3 else 3)
    return rows


@needs_built
def test_one_arm_per_wave_consistent_with_the_group() -> None:
    rows = _built()
    per = rows.groupby(["pid", "wave"])["condition_num"].nunique()
    assert (per == 1).all()
    waves = rows.drop_duplicates(["pid", "wave"]).pivot(
        index="pid", columns="wave", values="condition_num"
    )
    assert len(waves) == 479 and waves[3].notna().sum() == 415
    assert (waves[1] == 0).all()
    t2_of_t3 = {4: 1, 5: 2, 6: 2, 7: 3}
    both = waves.dropna()
    assert (both[3].astype(int).map(t2_of_t3) == both[2]).all()
    # Each person's group is the deposit's Group.
    raw = gen.raw().set_index(gen.ID_VAR)
    expect = {
        "Control": 4,
        "Consensus": 5,
        "Consensus_Misinformation": 6,
        "Consensus_Inoculation_Misinformation": 7,
    }
    for pid, code in both[3].astype(int).items():
        assert expect[raw.loc[pid, "Group_T1T2"]] == code, pid


# Supplement Analysis S2, Tables 1-3: perceived scientific consensus, complete cases only
# (n per group as printed), M (SD) at T1, T2, T3.
TABLES = {
    "Control": (103, (83.40, 18.89), (84.08, 18.89), (83.32, 19.52)),
    "Consensus": (106, (85.04, 19.38), (94.09, 11.55), (89.31, 16.21)),
    "Balanced": (101, (84.75, 16.02), (94.57, 9.24), (82.97, 26.91)),
    "Inoculation": (105, (81.25, 19.01), (91.42, 15.64), (86.14, 22.52)),
}


def _psc_by_group(rows: pd.DataFrame, groups: dict[int, str]) -> pd.DataFrame:
    group = rows[rows["wave"] == 3].drop_duplicates("pid").set_index("pid")["condition_num"]
    psc = rows[(rows["task_num"] == 2) & rows["pid"].isin(group.index)].copy()
    psc["group"] = psc["pid"].map(group.map(groups))
    return psc.groupby(["group", "wave"])["response_num"].agg(["count", "mean", "std"])


@needs_built
def test_reproduces_supplement_tables_1_to_3() -> None:
    got = _psc_by_group(_built(), GROUP_OF_T3_ARM)
    for group, (n, *cells) in TABLES.items():
        for wave, (mean, sd) in enumerate(cells, start=1):
            c = got.loc[(group, wave)]
            assert c["count"] == n, (group, wave)
            assert np.allclose([c["mean"], c["std"]], [mean, sd], atol=0.005), (group, wave)


@needs_built
def test_the_tables_fail_when_two_groups_are_swapped() -> None:
    """Swapping Consensus and Balanced must break the T3 match: the test above can fail."""
    swapped = {**GROUP_OF_T3_ARM, 5: "Balanced", 6: "Consensus"}
    got = _psc_by_group(_built(), swapped)
    assert abs(got.loc[("Consensus", 3), "mean"] - TABLES["Consensus"][3][0]) > 1


@needs_built
def test_reproduces_supplement_s4_sample_composition() -> None:
    """Information S4: sex, party and education at T1 (479) and T3 (415)."""
    rows = _built()
    for wave, female, dem, rep, edu_low, edu_some in (
        (1, 244, 227, 65, 59, 159),
        (3, 212, 188, 60, 55, 134),
    ):
        people = rows[rows["wave"] == wave].drop_duplicates("pid")
        persona = people["persona"].map(json.loads)
        assert (persona.map(lambda p: p["sex"]) == "Female").sum() == female
        party = persona.map(lambda p: p["party_id"])
        assert ((party == "Democrat").sum(), (party == "Republican").sum()) == (dem, rep)
        edu = persona.map(lambda p: p["education"])
        low = edu.isin(["Less than high school", "High school"]).sum()
        assert (low, (edu == "Some college to associate").sum()) == (edu_low, edu_some)
