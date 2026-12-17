"""The ewu2a recipes (TESS3 204, Scherer: a made-up cancer risk with a risk bar, then a
screening test that does not save lives, with or without its harms) and the answer key.

The generator reads every stimulus and outcome wording out of the fielded
questionnaire, and the four pictures out of the same document; these tests stop a hand
edit drifting from it and check the facts the rows rest on:

- each picture is the medium Q embeds directly under its own directive, byte for byte;
- each arm shows the banner of its cancer and the bar of its risk level, and its words
  say the same level (20% / 6%, higher / lower); the control shows neither;
- the harms list reaches exactly arms 1 and 3, and Display2b's false-positive sentence
  exactly the men in those arms, which is what the reweighted file's screen timers say
  each person saw;
- the reweighted file is the main file minus exactly the 144 people in arms 1-4 who
  failed the recall check Q12;
- with that exclusion applied to our Q10 rows, the published result: "51% wanted the
  test when harms were not described and 34% when they were" (TESS study page for
  Scherer et al., "A Bias for Action in Cancer Screening?").

Tests needing the gitignored deposit or build skip on a fresh clone.
"""

from __future__ import annotations

import importlib.util
import json
import re
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd
import pytest

from micromotives_datasets import images as images_mod
from micromotives_datasets.recipe import load
from micromotives_datasets.sources import read_any

REPO = Path(__file__).resolve().parents[1]
GEN = REPO / "scripts" / "gen_ewu2a.py"
RAW = REPO / "data" / "raw" / "ewu2a"
SAV = RAW / "TESS 204 Scherer_Client.sav"
BUILT = {w: REPO / "data" / "processed" / "images" / f"ewu2a_{w}.parquet" for w in ("risk", "test")}


def _gen() -> Any:
    spec = importlib.util.spec_from_file_location("gen_ewu2a", GEN)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


gen = _gen()
needs_raw = pytest.mark.skipif(not SAV.exists(), reason="ewu2a deposit not fetched")
needs_built = pytest.mark.skipif(
    not (SAV.exists() and all(p.exists() for p in BUILT.values())), reason="ewu2a not built"
)

FALSE_POSITIVE = (
    "The test may also say that you have cancer but follow-up tests show that you don’t."
)
HARMS = "Unnecessary treatment caused by this test can cause the following harms:"


@needs_raw
@pytest.mark.parametrize("which", ["risk", "test"])
def test_recipe_is_what_the_generator_writes(which: str) -> None:
    assert gen.RECIPES[which].read_text() == gen.render(which)


@needs_raw
def test_catalogue_entries_are_what_the_generator_derives() -> None:
    cat = images_mod.load()
    for image_id, entry in gen.catalogue_entries().items():
        assert cat[image_id].model_dump() == entry, image_id
        assert not images_mod.problems(image_id, cat), image_id


@needs_raw
def test_each_picture_is_the_one_q_embeds_under_its_directive() -> None:
    members = gen.picture_members()
    assert members == {
        "prostate_banner": "word/media/image1.png",
        "breast_banner": "word/media/image2.png",
        "graph_high": "word/media/image3.png",
        "graph_low": "word/media/image4.png",
    }
    with zipfile.ZipFile(gen.QUEX) as z:
        for key, member in members.items():
            assert (RAW / "images" / f"{key}.png").read_bytes() == z.read(member), key


@needs_raw
def test_the_screen_timers_confirm_the_routing() -> None:
    timers = gen.verify_routing()
    assert timers["t_display2a_condition_1_and_3"] == {1, 3}
    assert timers["t_display2b_condition_2_4_5"] == {2, 4, 5}
    assert timers["t_display1"] == {1, 2, 3, 4}


def _arms(which: str) -> list[Any]:
    return list(load(gen.RECIPES[which]).condition.arms)


@pytest.mark.parametrize("which", ["risk", "test"])
def test_each_arm_shows_its_banner_and_bar_and_says_its_level(which: str) -> None:
    for arm in _arms(which):
        f = arm.factors
        assert "[" not in arm.text and "]" not in arm.text
        assert arm.text.count(images_mod.IMAGE_MARKER) == len(arm.images)
        if f["risk_feedback"] == "none":
            assert arm.images == []
            assert "20%" not in arm.text and "6%" not in arm.text
            continue
        cancer, level = f["cancer"], f["risk_feedback"]
        assert arm.images == [f"ewu2a_{cancer}_banner", f"ewu2a_graph_{level}"]
        pct, word = ("20%", "higher") if level == "high" else ("6%", "lower")
        other = "6%" if level == "high" else "20%"
        assert f"is {pct}, or {'above' if level == 'high' else 'below'} average." in arm.text
        assert f"about {pct} will develop" in arm.text and other not in arm.text
        assert f"significantly {word} than" in arm.text
        assert f"lifetime {cancer} cancer risk" in arm.text
        assert ("prostate" if cancer == "breast" else "breast") not in arm.text


def test_arms_key_on_assignment_and_sex() -> None:
    risk = {a.condition_num: a.raw_values for a in _arms("risk")}
    assert risk[0] == {"XTESS204": [1, 2], "PPGENDER": 1}
    assert risk[3] == {"XTESS204": [3, 4], "PPGENDER": 2}
    assert risk[4] == {"XTESS204": 5, "PPGENDER": [1, 2]}
    for arm in _arms("test"):
        assert arm.raw_values is not None
        code, sex = arm.raw_values["XTESS204"], arm.raw_values["PPGENDER"]
        assert isinstance(code, int) and isinstance(sex, int)
        assert arm.condition_num == (code - 1) * 2 + sex - 1
        assert arm.factors["cancer"] == {1: "prostate", 2: "breast"}[sex]


def test_harms_reach_arms_1_and_3_and_the_false_positive_line_only_men() -> None:
    for arm in _arms("test"):
        assert arm.raw_values is not None
        code, sex = arm.raw_values["XTESS204"], arm.raw_values["PPGENDER"]
        present = code in (1, 3)
        assert arm.factors["harms_information"] == ("present" if present else "absent")
        assert (HARMS in arm.text) is present
        assert ("thousands of dollars in debt" in arm.text) is present
        assert (FALSE_POSITIVE in arm.text) is (present and sex == 1)
        assert "Now we would like you to evaluate the following cancer screening test:" in arm.text
    # The risk recipe ends before the test is described.
    for arm in _arms("risk"):
        assert "screening test" not in arm.text


def test_recall_check_is_not_an_outcome() -> None:
    for which, expected in (("risk", ["Q5", "Q6"]), ("test", ["Q9", "Q10", "Q13", "Q14", "Q15"])):
        assert [o.var for o in load(gen.RECIPES[which]).outcomes] == expected


@needs_raw
def test_the_reweighted_file_drops_exactly_the_arm_1_to_4_recall_failures() -> None:
    main = read_any(SAV).df
    rw = read_any(gen.REWEIGHTED).df
    failed = main[(main.XTESS204 < 5) & (main.Q12 == 1)]
    assert len(failed) == 144
    assert set(main.CaseID) - set(rw.CaseID) == set(failed.CaseID)
    assert set(rw.CaseID) <= set(main.CaseID)


def _factors(f: Any) -> dict[str, str]:
    return dict(json.loads(f) if isinstance(f, str) else f)


def _built(which: str) -> pd.DataFrame:
    d = pd.read_parquet(BUILT[which])
    d["case"] = d.participant_id.str.split(":").str[1].astype(float)
    return d


@needs_built
def test_rows_per_arm_match_the_data() -> None:
    main = read_any(SAV).df
    d = _built("test")
    q10 = d[d.task_num == 1]
    want = main[main.Q10 > 0].groupby(["XTESS204", "PPGENDER"]).size()
    got = q10.groupby("condition_num").size()
    for (code, sex), n in want.items():
        assert got[(int(code) - 1) * 2 + int(sex) - 1] == n
    assert d.participant_id.nunique() + 7 == len(main)  # 7 answered none of the five


@needs_built
def test_answer_key_published_q10_shares_with_the_authors_exclusion() -> None:
    main = read_any(SAV).df
    failed = set(main[(main.XTESS204 < 5) & (main.Q12 == 1)].CaseID)
    d = _built("test")
    q10 = d[(d.task_num == 1) & ~d.case.isin(failed)].copy()
    q10["harms"] = q10.factors.map(lambda f: _factors(f)["harms_information"])
    q10["risk"] = q10.factors.map(lambda f: _factors(f)["risk_feedback"])
    treated = q10[q10.risk != "none"]
    yes = treated.groupby("harms").response_num.apply(lambda r: (r == 1).mean())
    assert round(100 * yes["absent"]) == 51
    assert round(100 * yes["present"]) == 34
    assert len(treated) == 1577  # the reweighted file's Q10 answers in arms 1-4
    # "The risk manipulation did not affect desire for the test."
    by_risk = treated.groupby("risk").response_num.apply(lambda r: (r == 1).mean())
    assert abs(by_risk["high"] - by_risk["low"]) < 0.05


@needs_built
def test_risk_rows_follow_the_feedback() -> None:
    d = _built("risk")
    q5 = d[d.task_num == 0]
    risk = q5.factors.map(lambda f: _factors(f)["risk_feedback"])
    means = q5.groupby(risk).response_num.mean()
    assert means["high"] > means["low"]
    assert re.search(r"develop (prostate|breast) cancer one day\?", q5.outcome.iloc[0])
